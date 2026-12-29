# Manual verification and fixes

The orchestrator owns launching and resuming both sessions using the [orchestration workflow](orchestration.md). The verification fixer owns the fixes and writes the retest selection. The verifier performs the manual checks with only the context required to run them.

## Brief the verifier

Start a fresh session. Tell it to load `pro-skills:working-standards` and give it only the checkout or running target, setup commands and prerequisites, exact steps and expected results by check ID, the exploration instruction below, and the output path. Include a way to confirm the revision or running build under test. Keep the spec, plan, diff, and implementation reasoning out of the brief. For UI checks use the built-in browser in Claude Code desktop or `@Browser` in Codex desktop. On Codex CLI, use an available browser test tool that can perform the assigned checks and report any check it cannot perform.

Use separate files for each round's instructions and report plus a fixer-to-orchestrator handoff, in a writable local scratch directory shared across the sessions and outside tracked changes. Use paths specific to the stage and run, and keep them available for continuations. Point the verifier only to its input and output files. Put no credentials or other secrets in these files.

Tell the verifier to perform each assigned check and compare the observed and expected results. Each written report records the round, revision or build, and check IDs with `pass`, `fail`, or `couldn't set up`. Include actual observations and supporting evidence. For failures and setup blockers, include where the check stopped, reproduction steps if they differ from the brief, relevant output or local artifact paths, and what would be needed to continue. Write the report before signaling completion.

In the round-one brief, ask the verifier to complete the assigned checks and independently explore additional workflows or app areas equivalent to roughly 5–15% beyond the scope covered by the brief. Choose the amount based on app size, using the lower end for larger apps. Let the verifier choose where to explore. Have it list the areas explored and report every unexpected finding outside the assigned checks to the orchestrator in a separate section of the written report, with reproduction steps, expected and observed behavior, and available evidence. In round two, report incidental findings the same way.

The return message is at most two short lines. Give the round, report path, and pass/fail/blocked counts. Add a short note only when the orchestrator has an immediate action, such as a user-only setup blocker. Keep per-check results, logs, screenshots, and diagnostics in the written report.

## Triage findings outside the assigned checks

The orchestrator reviews these findings before handing each round to the verification fixer:

- **Caused by this change.** Assign the finding to the verification fixer.
- **Pre-existing and closely interlinked with this change.** Assign the finding to the verification fixer.
- **Pre-existing and safe to defer.** Queue the finding in project memory for later, with a description, reproduction steps, and a durable evidence reference. Follow project and harness permissions for memory writes. If a write requires authorization, keep the entry in the round handoff pending authorization.

For round-one findings assigned to the fixer, require a check for each fix in the round-two brief. Apply the same triage to new incidental findings in round two and verify any resulting fixes through the existing final checks. Use judgment on whether a pre-existing issue is closely interlinked or safe to defer. Ask the user about individual borderline findings sparingly, when their answer would materially change the work for this stage.

## Run two rounds

1. **Orchestrator, round one.** Once execution is complete, brief the verifier with all checks in the plan's Manual Verification Checklist except those the user will run, plus the exploration instruction above. Collect any user results and record them in the round handoff. Pass the written report, triage decisions, and any user results to a fresh verification fixer with the spec, plan, and `Differences in execution`.
2. **Verification fixer, round one.** Read the results, fix failures, and resolve setup blockers where possible. If the checklist itself is stale, record the mismatch and correct the retest instructions to match the spec. Write a handoff for the orchestrator with the target after fixes, every non-passing check to rerun, checks for the exploratory fixes, and selected passing checks that the fixes could affect. Include a verifier-facing retest brief with setup, steps, and expected results, and list any user retests in the handoff. Report that round two is ready with the handoff path, then pause or return control.
3. **Orchestrator, round two.** Resume the same verifier with the retest brief and a new report path once the revised target is ready. Collect any user retest results and give the fixer the paths and triage decisions for this round. Avoid relaying report contents through chat.
4. **Verification fixer, round two.** Fix the failures found in round two, including regressions, and run relevant automated checks after the final fixes. Record deviations from both rounds under `Differences after verification`, commit when authorized, and report fixes, final checks, and any remaining blockers with their evidence path and suspected cause.

For `[user-only]` checks or checks the user explicitly takes on, the orchestrator gives the user the exact setup, steps, and expected results in chat. Start long-running setup when possible. The fixer treats user-reported failures like verifier findings. Keep a check open if it is still awaiting the user's result.

When resuming after a context or permission interruption, recover the current round and tested revision from the written artifacts. If the original verifier cannot be resumed, the orchestrator may start a fresh clean-context session for the remaining checks using only the applicable check brief.
