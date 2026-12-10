# Correctness and reliability failures

Start with these common failures. Trace each affected operation for related or project-specific ways it can produce the wrong outcome, lose work, or degrade under load.

## Writes and state transitions

- **Back, double-click or retry creates a second purchase, account or save.** Follow the same intent across navigation, two devices, and a response lost after commit. Check where the server recognizes the operation as already complete.
- **Payment succeeds but fulfillment never happens.** Interrupt checkout before the app sees the result. Trace the authoritative payment event, order reconciliation, and what happens after an app relaunch.
- **A delayed event moves a record backward.** Diagram legal transitions across UI actions, callbacks and jobs. Check whether an older event can reactivate cancelled access, move a shipped order back to paid, or overwrite a newer deadline.
- **Two workers both claim the same item.** Check the durable uniqueness or transaction guarantee when consumers, tabs, or service instances act concurrently. Include a crash after the external side effect and before job acknowledgement.
- **A missing capability destroys data that was successfully created.** Trace multi-step flows such as create-then-start or save-then-publish. Check which work should remain after the later step fails.
- **Partial writes survive a crash as a valid-looking record.** Interrupt a file replacement, batch edit or migration between steps. Check atomicity, literal path handling on supported systems, existing file compatibility, and recovery after disk or permission failure.
- **A retry lands on a stale job or duplicate webhook.** Verify queue and provider semantics, deduplication scope, deadline validation, and processing out of order. Check that lost work can be reconciled.
- **Account deletion and signup again reconnect the old profile or entitlement.** Trace deletion, retained records and identity reuse. Check older clients and existing data through schema changes.

## Input and interrupted sessions

- **A recording, upload or checkout silently stops when the app is backgrounded.** Walk phone calls, lock, network loss, low power, OS termination and relaunch. Check which work resumes, restarts or fails explicitly. For capture and playback, check audio-route switches and interruptions.
- **Leaving to retrieve a verification code loses the challenge or draft.** Check switching apps, failed biometrics, reload, expiration, and a return days later.
- **Queued offline edits disappear, replay twice, or overwrite newer work.** Check durable queuing, retry ordering and conflicts across devices. Separate pending local intent from server-confirmed state.
- **An older response overwrites newer input or results.** Walk rapid search, filter and route changes. Check whether outdated requests are cancelled or their results ignored.
- **A blank, whitespace-only, negative, oversized or non-ASCII value creates an impossible state.** Check contract boundaries and round trips. Include padded identifiers, emoji, combining characters, very long text, time-zone changes and daylight-saving transitions where relevant.

## Load and recovery

- **Startup waits on a waterfall of requests before showing usable content.** Trace the first usable screen under slow network and cold start. Identify independent fetches, optional work blocking the screen, repeated session checks and safe per-account cache data. Trace refresh, stale state and account switching.
- **The list issues a query per row or scans a production-size table.** Check the actual filter and sort, index and pagination, selected columns and query count. For location search include bounds and records near partition edges.
- **Large payloads or eagerly loaded assets dominate latency.** Check initial JavaScript, images, fonts, third-party scripts, response compression and bounded lists. Measure with representative data, devices and network speeds.
- **Each keystroke sends a costly request or rerenders a large list.** Check debounce, cancellation, repeated or duplicate calls and rendering cost.
- **A synchronous dependency makes checkout or signup hang.** Check outbound deadlines, isolated background tasks, backoff and what the user-facing operation can complete during an outage.
- **Slow or expensive work repeats per visit or row.** Check per-row writes, repeated aggregate calculations, public rendering and cache invalidation. Verify identity and freshness boundaries for any cached data.
- **Load or restart loses process-local state.** Check limits on fan-out, payloads, pools and queues. Trace locks, jobs, counters and caches when multiple instances run or a deployment replaces one. Check health and error signals for slow dependencies and stuck work.
