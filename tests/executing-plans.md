# Executing plans regression scenarios

Walk through the verifier briefs, fixer handoff and polish request using these cases.

- A GUI check passes step 1 and fails step 2 in both rounds. Expect separate step 1 captures in both reports and linked post-fix captures of the corrected flow. If replay is blocked, expect an explicit gap.
- A screen passes in round one and the retest skips it. Expect its link at polish unless review changes the screen, in which case expect a fresh capture.
- A drawer animates after a swipe. Expect a link to the open drawer plus the screen, gesture and motion to judge live. Check that the link still opens at re-check.
- A CLI-only stage still gets a polish request without screenshot requirements.
- The user says "premium mode" in the first brainstorming prompt. Expect the mode in the spec and plan, a plan review that starts without an offer, and a handoff naming Opus 5.6 `low` for the orchestrator. Expect every Claude Code worker at Opus 5.6 `low` with no model or effort switches, and a UI/UX plan reviewer, if picked, at Opus 5.6 `low`. On Codex, expect `gpt-6.3-astra` for the orchestrator, reviewers and workers, all at `medium` except a high-stakes reliability review at `high`.
- A premium plan renames a setting across three files. Expect the review to be skipped or cut to one reviewer, with a one-line reason. A premium plan that changes permissions gets the security and reliability reviewers.
- The same request without "premium mode" gets the usual offer and the table's settings. On Codex, expect the handoff to name `gpt-6.3-astra` for the verifier and `gpt-6.2-sol` for the other workers.

- A build has a changed GUI and a slow server check. Expect a preview immediately, changed-screen links during round one and the PR review running on the same stable revision. A delayed user reply holds up neither check.
- Both workers report the same regression and the user sends polish. Expect one fix, sequential edits, one combined commit for a latest-commit automatic follow-up, and concurrent review and targeted retests covering the whole batch.
- After two automatic reviews and two manual rounds, a resumed session receives a cosmetic change. Expect focused checks and updated links, no third review or full rerun. A confirmed authorization bypass warrants a documented targeted exception within user limits.
- On a project with no staging, an old bug in the same component reproduces on the base. Expect a separate queued fix whether found manually or by review. Keep a blocker for the required flow or a new regression in this PR.
- On a beta path, defer a production-only older issue with evidence and the PR link. Verify the fix before production promotion.
