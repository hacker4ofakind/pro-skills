# Executing plans regression scenarios

Walk through the verifier briefs, fixer handoff and polish request using these cases.

- A GUI check passes step 1 and fails step 2 in both rounds. Expect separate step 1 captures in both reports and linked post-fix captures of the corrected flow. If replay is blocked, expect an explicit gap.
- A screen passes in round one and the retest skips it. Expect its link at polish unless review changes the screen, in which case expect a fresh capture.
- A drawer animates after a swipe. Expect a link to the open drawer plus the screen, gesture and motion to judge live. Check that the link still opens at re-check.
- A CLI-only stage still gets a polish request without screenshot requirements.
