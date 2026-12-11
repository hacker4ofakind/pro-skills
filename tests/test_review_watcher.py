from contextlib import redirect_stdout
from io import BytesIO, StringIO
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/working-standards/scripts"))
import wait_for_review as watcher


class ReviewWatcherTests(unittest.TestCase):
    def setUp(self):
        self.options = SimpleNamespace(
            repo="owner/repo", pr=7, base="a" * 40, head="b" * 40, mode="full",
            reviewer="reviewer[bot]", thread="dca5db4e-153b-4923-9eb3-07e10581c0e8",
            installation_id=987, automatic_push=False, timeout=10, interval=1,
        )
        self.pull = {"state": "open", "base": {"sha": self.options.base, "ref": "main", "repo": {"id": 432}},
                     "head": {"sha": self.options.head}}
        self.marker = watcher.hosted_job_marker(self.options, self.pull)
        self.range_base = "c" * 40
        self.review = {
            "id": 123,
            "commit_id": self.options.head,
            "state": "COMMENTED",
            "submitted_at": "2026-12-11T12:00:00Z",
            "user": {"type": "Bot", "login": self.options.reviewer},
            "body": f"{self.marker}\n**CodeRabbit Plus • Full PR review**\n\n"
                    f"Reviewed `{self.range_base}` → `{self.options.head}`. Review preset `low`.\n\nReport",
        }

    def test_submitted_review_matches_resolved_range(self):
        self.assertTrue(watcher.matches_review(self.review, self.options, self.range_base, self.marker))
        self.assertFalse(watcher.matches_review(self.review, self.options, self.options.base, self.marker))

    def test_marker_matches_the_hosted_job_encoding(self):
        self.assertEqual("<!-- coderabbit-plus:adad2758f8192d90f88c39cdf5518d3425d4fc37cbf3984aededef2631f5fc8f -->", self.marker)

    def test_same_head_and_merge_base_from_old_pr_base_is_ignored(self):
        old_options = SimpleNamespace(**(vars(self.options) | {"base": "e" * 40}))
        old_marker = watcher.hosted_job_marker(old_options, self.pull)
        old_review = self.review | {"body": self.review["body"].replace(self.marker, old_marker)}
        self.assertFalse(watcher.matches_review(old_review, self.options, self.range_base, self.marker))

    def test_pending_old_wrong_bot_and_malformed_reviews_are_ignored(self):
        for fields in (
            {"state": "PENDING"}, {"submitted_at": None}, {"commit_id": "e" * 40},
            {"user": {"type": "Bot", "login": "another[bot]"}},
            {"body": self.review["body"].split("\n\n")[0]},
        ):
            with self.subTest(fields=fields):
                self.assertFalse(watcher.matches_review(self.review | fields, self.options, self.range_base, self.marker))

    def test_latest_commit_review_uses_first_parent(self):
        self.options.mode = "commit"
        with patch.object(watcher, "gh_api", return_value={"parents": [{"sha": self.range_base}]}) as api:
            self.assertEqual(self.range_base, watcher.review_range_base(self.options, 10))
        api.assert_called_once_with(f"repos/{self.options.repo}/commits/{self.options.head}", deadline=10)
        commit_marker = watcher.hosted_job_marker(self.options, self.pull)
        self.assertFalse(watcher.matches_review(self.review, self.options, self.range_base, commit_marker))
        body = self.review["body"].replace("Full PR", "Latest commit").replace(self.marker, commit_marker)
        self.assertTrue(watcher.matches_review(self.review | {"body": body}, self.options, self.range_base, commit_marker))

    def test_full_review_uses_the_merge_base(self):
        with patch.object(watcher, "gh_api", return_value={"merge_base_commit": {"sha": self.range_base}}) as api:
            self.assertEqual(self.range_base, watcher.review_range_base(self.options, 10))
        api.assert_called_once_with(f"repos/{self.options.repo}/compare/{self.options.base}...{self.options.head}", deadline=10)

    def test_changed_snapshot_after_review_read_prevents_success(self):
        with (
            patch.object(watcher, "snapshot_problem", return_value="PR changed"),
            patch.object(watcher, "gh_api", side_effect=[[self.review], self.pull]),
        ):
            outcome = watcher.check_review(self.options, self.range_base, self.marker, "", 10)
        self.assertEqual(("changed", "PR changed"), outcome)

    def test_live_snapshot_returns_review_id(self):
        with patch.object(watcher, "gh_api", side_effect=[[self.review], self.pull]):
            outcome = watcher.check_review(self.options, self.range_base, self.marker, "2026-12-11T12:01:00Z", 10)
        self.assertEqual(("review", 123), outcome)

    def test_only_a_fresh_failure_notice_for_the_expected_head_stops_waiting(self):
        notice = {
            "user": self.review["user"], "updated_at": "2026-12-11T12:00:00Z",
            "body": f"{watcher.STATUS_MARKER}{self.marker}\n"
                    f"**CodeRabbit Plus · Review failed** for commit `{self.options.head[:12]}`.",
        }
        commit_options = SimpleNamespace(**(vars(self.options) | {"mode": "commit"}))
        commit_marker = watcher.hosted_job_marker(commit_options, self.pull)
        other_notice = notice | {"body": notice["body"].replace(self.marker, commit_marker)}
        with patch.object(watcher, "gh_api", side_effect=[[], [notice], [], [other_notice], [], [notice]]):
            self.assertIsNone(watcher.check_review(self.options, self.range_base, self.marker, "2026-12-11T12:00:01Z", 10))
            self.assertIsNone(watcher.check_review(self.options, self.range_base, self.marker, "2026-12-11T11:59:59Z", 10))
            result = watcher.check_review(self.options, self.range_base, self.marker, "2026-12-11T11:59:59Z", 10)
            self.assertEqual("failed", result[0])

    def test_automatic_push_promoted_to_full_does_not_consume_failure_notices(self):
        self.options.automatic_push = True
        with patch.object(watcher, "gh_api", return_value=[]) as api:
            self.assertIsNone(watcher.check_review(self.options, self.range_base, self.marker, "", 10))
        self.assertEqual(1, api.call_count)

    def test_requests_share_deadline_and_late_review_is_not_returned(self):
        times = iter((0, 0, 2, 2, 6, 6, 9, 9, 10))
        replies = [self.pull, {"merge_base_commit": {"sha": self.range_base}}, [[self.review]], self.pull]
        with (
            patch.object(watcher.time, "monotonic", side_effect=lambda: next(times)),
            patch.object(watcher.subprocess, "run", side_effect=[
                subprocess.CompletedProcess([], 0, json.dumps(reply), "") for reply in replies
            ]) as run,
        ):
            self.assertEqual("timeout", watcher.wait_for_review(self.options)[0])
        self.assertEqual([10, 8, 4, 1], [call.kwargs["timeout"] for call in run.call_args_list])

    def test_expired_budget_prevents_launching_a_github_request(self):
        with patch.object(watcher.time, "monotonic", return_value=10), patch.object(watcher.subprocess, "run") as run:
            with self.assertRaises(watcher.WatchDeadline):
                watcher.gh_api("repos/owner/repo/pulls/7", deadline=10)
        run.assert_not_called()

    def test_wake_requires_owning_daemon(self):
        proxy = Mock()
        proxy.check_owner.side_effect = watcher.WatchError("wrong daemon")
        with self.assertRaises(watcher.WatchError):
            watcher.notify(proxy, self.options, "review", 123)
        proxy.request.assert_not_called()

    def test_control_connection_handles_ping_between_fragments(self):
        socket = Mock()
        frames = b'\x01\x05{"id"\x89\x01a\x80\x03:1}'
        client = watcher.CodexConnection(socket, BytesIO(frames))
        self.assertEqual({"id": 1}, client.receive())
        pong = socket.sendall.call_args.args[0]
        self.assertEqual(b"\x8a\x81", pong[:2])
        self.assertEqual(ord("a"), pong[6] ^ pong[2])

    def test_control_connection_rejects_closed_socket(self):
        client = watcher.CodexConnection(Mock(), BytesIO(b"\x88\x00"))
        with self.assertRaises(watcher.WatchError):
            client.receive()

    def test_wake_queues_fixed_message_to_same_chat_with_stable_identity(self):
        proxy = Mock()
        proxy.request.return_value = {"queuedSubmission": {"id": "queue-id"}}
        with redirect_stdout(StringIO()):
            watcher.notify(proxy, self.options, "review", 123)
            watcher.notify(proxy, self.options, "review", 123)
        first, second = proxy.request.call_args_list
        self.assertEqual(first, second)
        method, payload = first.args
        self.assertEqual("thread/queue/add", method)
        self.assertEqual(self.options.thread, payload["threadId"])
        self.assertIn("Submitted review ID 123", payload["input"][0]["text"])
        self.assertNotIn("Report", payload["input"][0]["text"])


if __name__ == "__main__":
    unittest.main()
