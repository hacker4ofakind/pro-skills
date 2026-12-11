"""Wait locally for a posted CodeRabbit Plus review and optionally wake Codex."""

import argparse
import base64
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
from queue import Empty, Queue
import re
import shutil
import struct
import subprocess
import sys
from threading import Thread
import time
from uuid import UUID, NAMESPACE_URL, uuid5


STATUS_MARKER = "<!-- coderabbit-plus-review-status -->\n"
REVIEW_MODES = {"full": "Full PR", "commit": "Latest commit"}


class WatchError(RuntimeError):
    pass


class WatchDeadline(Exception):
    pass


def remaining_budget(deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise WatchDeadline
    return remaining


def gh_api(endpoint, *, deadline, paginate=False):
    command = ["gh", "api", "--hostname", "github.com", endpoint]
    if paginate:
        command.extend(("--paginate", "--slurp"))
    result = subprocess.run(
        command, capture_output=True, encoding="utf-8", timeout=min(60, remaining_budget(deadline)),
    )
    remaining_budget(deadline)
    if result.returncode:
        raise WatchError(result.stderr.strip() or f"gh api exited {result.returncode}")
    payload = json.loads(result.stdout)
    if paginate:
        return [item for page in payload for item in page]
    return payload


def is_reviewer(item, options):
    user = item.get("user") or {}
    return user.get("type") == "Bot" and (
        not options.reviewer or user.get("login", "").casefold() == options.reviewer.casefold()
    )


def hosted_job_marker(options, pull):
    # Match reviewJobSpec.marker in the hosted service. Go marshals these ASCII
    # fields in declaration order and omits Automatic and DepthOverride.
    job = {
        "InstallationID": options.installation_id,
        "RepositoryID": pull["base"]["repo"]["id"],
        "Repo": options.repo,
        "PR": options.pr,
        "BaseRef": pull["base"]["ref"],
        "Base": options.base,
        "Head": options.head,
        "Mode": options.mode,
    }
    digest = hashlib.sha256(json.dumps(job, separators=(",", ":")).encode("ascii")).hexdigest()
    return f"<!-- coderabbit-plus:{digest} -->"


def matches_review(review, options, review_base, marker):
    body = review.get("body") or ""
    header = body.split("\n\n", 2)
    return (
        is_reviewer(review, options)
        and review.get("commit_id") == options.head
        and review.get("state") == "COMMENTED"
        and bool(review.get("submitted_at"))
        and len(header) > 1
        and header[0] == f"{marker}\n**CodeRabbit Plus • {REVIEW_MODES[options.mode]} review**"
        and header[1].startswith(f"Reviewed `{review_base}` → `{options.head}`.")
    )


def snapshot_problem(options, pull, marker):
    if pull["state"] != "open" or pull.get("draft"):
        return "The PR closed or became a draft."
    if ((pull["base"]["sha"], pull["head"]["sha"]) != (options.base, options.head)
            or (marker and hosted_job_marker(options, pull) != marker)):
        return "The PR base or head changed. Check whether a review is scheduled for the new revision."
    return None


def review_range_base(options, deadline):
    repo = f"repos/{options.repo}"
    if options.mode == "commit":
        return gh_api(f"{repo}/commits/{options.head}", deadline=deadline)["parents"][0]["sha"]
    return gh_api(f"{repo}/compare/{options.base}...{options.head}", deadline=deadline)["merge_base_commit"]["sha"]


def check_review(options, review_base, marker, started, deadline):
    repo = f"repos/{options.repo}"
    endpoint = f"{repo}/pulls/{options.pr}"
    reviews = gh_api(f"{endpoint}/reviews?per_page=100", deadline=deadline, paginate=True)
    for review in reversed(reviews):
        if matches_review(review, options, review_base, marker):
            problem = snapshot_problem(options, gh_api(endpoint, deadline=deadline), marker)
            return ("changed", problem) if problem else ("review", review["id"])

    if options.automatic_push and options.mode == "full":
        # A promoted push has a commit-mode status marker, indistinguishable
        # from a separately triggered commit review of the same snapshot.
        return None

    comments = gh_api(f"{repo}/issues/{options.pr}/comments?per_page=100", deadline=deadline, paginate=True)
    failure = STATUS_MARKER + marker + f"\n**CodeRabbit Plus · Review failed** for commit `{options.head[:12]}`."
    for comment in reversed(comments):
        if (is_reviewer(comment, options) and comment.get("body") == failure
                and comment.get("updated_at", "") >= started):
            return "failed", "CodeRabbit Plus reported that the review failed. Check the PR status."
    return None


def wait_for_review(options):
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    deadline = time.monotonic() + options.timeout
    errors = 0
    review_base = None
    marker = None
    endpoint = f"repos/{options.repo}/pulls/{options.pr}"
    while True:
        try:
            pull = gh_api(endpoint, deadline=deadline)
            problem = snapshot_problem(options, pull, marker)
            if problem:
                remaining_budget(deadline)
                return "changed", problem
            if review_base is None:
                marker = hosted_job_marker(options, pull)
                review_base = review_range_base(options, deadline)
            result = check_review(options, review_base, marker, started, deadline)
            remaining_budget(deadline)
            if result:
                return result
            errors = 0
        except WatchDeadline:
            break
        except (WatchError, subprocess.TimeoutExpired, json.JSONDecodeError) as error:
            if time.monotonic() >= deadline:
                break
            errors += 1
            print(f"GitHub check failed ({errors}/3): {error}", file=sys.stderr, flush=True)
            if errors == 3:
                return "failed", "The local review watcher could not read GitHub. Check gh access and the watcher log."

        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        time.sleep(min(options.interval * 2**errors, remaining))
    return "timeout", "The local watcher timed out waiting for the review. Check the PR status."


class ProxyTransport:
    """Bridge the daemon's raw control socket without platform-specific sockets."""

    def __init__(self, process):
        self.process = process
        self.chunks = Queue()
        self.buffer = bytearray()
        self.settimeout(8)
        Thread(target=self.read_stdout, daemon=True).start()

    def settimeout(self, seconds):
        self.deadline = time.monotonic() + seconds

    def sendall(self, data):
        self.process.stdin.write(data)
        self.process.stdin.flush()

    def read_stdout(self):
        try:
            while chunk := self.process.stdout.read1(65536):
                self.chunks.put(chunk)
        finally:
            self.chunks.put(b"")

    def fill(self):
        remaining = self.deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("The Codex control socket timed out.")
        try:
            chunk = self.chunks.get(timeout=remaining)
        except Empty as error:
            raise TimeoutError("The Codex control socket timed out.") from error
        if not chunk:
            raise WatchError("The Codex control socket closed.")
        self.buffer.extend(chunk)

    def read(self, size):
        while len(self.buffer) < size:
            self.fill()
        data = bytes(self.buffer[:size])
        del self.buffer[:size]
        return data

    def readline(self, limit):
        while True:
            newline = self.buffer.find(b"\n", 0, limit)
            if newline != -1:
                return self.read(newline + 1)
            if len(self.buffer) >= limit:
                raise WatchError("The Codex control socket sent an oversized HTTP header.")
            self.fill()


class CodexConnection:
    def __init__(self, connection, reader):
        self.connection = connection
        self.reader = reader
        self.request_id = 0

    def read_exact(self, size):
        data = self.reader.read(size)
        if len(data) != size:
            raise WatchError("The Codex control socket closed.")
        return data

    def send_frame(self, opcode, data):
        size = len(data)
        if size < 126:
            length = bytes([0x80 | size])
        elif size <= 65535:
            length = bytes([0x80 | 126]) + struct.pack("!H", size)
        else:
            length = bytes([0x80 | 127]) + struct.pack("!Q", size)
        mask = os.urandom(4)
        payload = bytes(byte ^ mask[index % 4] for index, byte in enumerate(data))
        self.connection.sendall(bytes([0x80 | opcode]) + length + mask + payload)

    def receive(self):
        message = bytearray()
        while True:
            header, size = self.read_exact(2)
            opcode = header & 0x0F
            if header & 0x70 or size & 0x80:
                raise WatchError("The Codex server sent an invalid WebSocket frame.")
            if size == 126:
                size = struct.unpack("!H", self.read_exact(2))[0]
            elif size == 127:
                size = struct.unpack("!Q", self.read_exact(8))[0]
            if size + len(message) > 8 * 1024 * 1024:
                raise WatchError("The Codex server response exceeded the size limit.")
            payload = self.read_exact(size)
            if opcode == 8:
                raise WatchError("The Codex control socket closed.")
            if opcode == 9:
                self.send_frame(10, payload)
            elif opcode in {0, 1}:
                message.extend(payload)
                if header & 0x80:
                    return json.loads(message)

    def send(self, message):
        self.send_frame(1, json.dumps(message).encode("utf-8"))

    def request(self, method, params):
        self.request_id += 1
        self.send({"id": self.request_id, "method": method, "params": params})
        deadline = time.monotonic() + 15
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise WatchError(f"Codex did not answer {method}.")
            self.connection.settimeout(remaining)
            try:
                message = self.receive()
            except TimeoutError as error:
                raise WatchError(f"Codex did not answer {method}.") from error
            if message.get("id") == self.request_id and "method" not in message:
                if "error" in message:
                    raise WatchError(message["error"]["message"])
                return message["result"]

    def check_owner(self, thread_id):
        thread = self.request("thread/read", {"threadId": thread_id, "includeTurns": False})["thread"]
        if thread["id"] != thread_id or thread["status"]["type"] not in {"active", "idle"}:
            raise WatchError("The local Codex daemon does not have the requested chat loaded. Use foreground waiting.")


@contextmanager
def codex_proxy():
    executable = shutil.which("codex.exe" if os.name == "nt" else "codex")
    if not executable:
        raise WatchError("A native Codex CLI executable is required for background wake-up.")
    with subprocess.Popen(
        [executable, "app-server", "proxy"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as process:
        try:
            connection = ProxyTransport(process)
            key = base64.b64encode(os.urandom(16)).decode("ascii")
            expected = base64.b64encode(hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest())
            connection.sendall((
                f"GET / HTTP/1.1\r\nHost: localhost\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
            ).encode("ascii"))
            if connection.readline(8192).split()[1:2] != [b"101"]:
                raise WatchError("The Codex daemon rejected the local WebSocket connection.")
            accepted = False
            for line in iter(lambda: connection.readline(8192), b"\r\n"):
                name, _, value = line.partition(b":")
                if name.lower() == b"sec-websocket-accept" and value.strip() == expected:
                    accepted = True
            if not accepted:
                raise WatchError("The Codex daemon did not confirm the WebSocket handshake.")

            proxy = CodexConnection(connection, connection)
            proxy.request("initialize", {
                "clientInfo": {"name": "pro-skills-review-watcher", "version": "1.0"},
                "capabilities": {"experimentalApi": True},
            })
            proxy.send({"method": "initialized"})
            yield proxy
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=5)


def notify(proxy, options, outcome, value):
    proxy.check_owner(options.thread)
    prompt = f"The local CodeRabbit Plus watcher finished for {options.repo} PR #{options.pr} at {options.head}. "
    if outcome == "review":
        prompt += f"Submitted review ID {value} is ready. Fetch it with gh, verify the revision, and continue the existing review workflow."
    else:
        prompt += value
    identity = f"{options.thread}/{options.repo}/{options.pr}/{options.base}/{options.head}/{options.mode}/{outcome}/{value}"
    message_id = str(uuid5(NAMESPACE_URL, identity))
    submission = proxy.request("thread/queue/add", {
        "threadId": options.thread,
        "clientUserMessageId": message_id,
        "input": [{"type": "text", "text": prompt, "text_elements": []}],
    })["queuedSubmission"]
    # The daemon drains this persistent queue when the chat is idle. Adding an
    # item via the owning server never steers or interrupts the active turn.
    print(json.dumps({"status": "queued", "submission_id": submission["id"]}), flush=True)


def start_background(options):
    log = options.background.resolve()
    child_args = [
        "--wake", "--repo", options.repo, "--pr", str(options.pr), "--base", options.base,
        "--head", options.head, "--mode", options.mode, "--interval", str(options.interval),
        "--timeout", str(options.timeout), "--thread", options.thread,
        "--installation-id", str(options.installation_id),
    ]
    if options.reviewer:
        child_args.extend(("--reviewer", options.reviewer))
    if options.automatic_push:
        child_args.append("--automatic-push")
    process_options = (
        {"creationflags": subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP}
        if os.name == "nt" else {"start_new_session": True}
    )
    with log.open("x", encoding="utf-8") as output:
        process = subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), *child_args], stdin=subprocess.DEVNULL,
            stdout=output, stderr=output, **process_options,
        )
    deadline = time.monotonic() + 25
    while time.monotonic() < deadline:
        if '{"status": "armed"}' in log.read_text(encoding="utf-8", errors="replace"):
            print(json.dumps({"status": "armed", "pid": process.pid, "log": str(log)}))
            return
        if process.poll() is not None:
            raise WatchError(f"Could not arm the Codex review watcher. See {log}.")
        time.sleep(0.2)
    process.terminate()
    raise WatchError(f"The Codex review watcher did not start. See {log}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--repo", required=True, help="GitHub OWNER/REPO")
    parser.add_argument("--pr", required=True, type=int)
    parser.add_argument("--base", required=True, type=str.lower, help="Full base SHA")
    parser.add_argument("--head", required=True, type=str.lower, help="Full head SHA")
    parser.add_argument("--mode", required=True, choices=REVIEW_MODES)
    parser.add_argument("--installation-id", required=True, type=int, help="CodeRabbit Plus GitHub App installation ID")
    parser.add_argument("--automatic-push", action="store_true", help="The automatic round was triggered by a push")
    parser.add_argument("--reviewer", help="Exact CodeRabbit Plus bot login, if known")
    parser.add_argument("--interval", type=int, default=30, help="Seconds between checks")
    parser.add_argument("--timeout", type=int, default=5400, help="Maximum wait in seconds")
    parser.add_argument("--thread", default=os.environ.get("CODEX_THREAD_ID"), help="Exact Codex chat UUID")
    operation = parser.add_mutually_exclusive_group()
    operation.add_argument("--background", type=Path, help="Detach and wake Codex. Use a new log path.")
    operation.add_argument("--wake", action="store_true", help=argparse.SUPPRESS)
    options = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", options.repo):
        parser.error("--repo must be OWNER/REPO")
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (options.base, options.head)):
        parser.error("--base and --head must be full commit SHAs")
    if min(options.pr, options.interval, options.timeout, options.installation_id) <= 0:
        parser.error("--pr, --interval, --timeout and --installation-id must be positive")

    try:
        if not shutil.which("gh"):
            raise WatchError("Install and authenticate the GitHub CLI before watching reviews.")
        if options.background or options.wake:
            if not options.thread:
                raise WatchError("Set --thread to the exact Codex chat UUID or use foreground waiting.")
            options.thread = str(UUID(options.thread))
        if options.background:
            start_background(options)
            return 0
        if options.wake:
            with codex_proxy() as proxy:
                proxy.check_owner(options.thread)
                proxy.request("thread/queue/list", {"threadId": options.thread})
            print(json.dumps({"status": "armed"}), flush=True)
        outcome, value = wait_for_review(options)
        print(json.dumps({"status": outcome, "result": value}), flush=True)
        if options.wake:
            with codex_proxy() as proxy:
                notify(proxy, options, outcome, value)
        return 0 if outcome == "review" else 1
    except (OSError, ValueError, WatchError, subprocess.TimeoutExpired) as error:
        print(f"Review watcher: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
