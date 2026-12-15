# Orchestration

## Before launch

Read the spec and plan, confirm the checkout and phase, and review the plan for critical gaps or conflicts. Check project instructions and memory for branch naming, commit style, review and merge policy, and any explicit exceptions. Ask the user about decisions or actions only they can resolve. The orchestrator must be at high effort before launching high-effort workers. If the harness blocks a required full-session launch pending user approval, ask the user and wait. If they are away, follow `pro-skills:away-mode`.

## Session settings and briefs

The orchestrator alone launches and resumes sessions for the stage. In Codex, follow the **Codex worker chats** reference in `pro-skills:working-standards`. Specify the Codex worker default, `gpt-6.2-sol`, in the execution handoff so desktop tools can set it. Pass the Claude Code worker default, `claude-sonnet-5-5`, to `start_session`. Honor an explicitly requested worker model. If the default is retired or unavailable, use a current equivalent when permitted by the host and report the substitution while preserving the role's effort on that harness.

| Role | Claude Code effort | Codex effort |
|---|---|---|
| Executor | `high` | `medium` |
| Verifier | `medium` for a small or medium change, `high` for a big change | `low` for a small or medium change, `medium` for a big change |
| Verification fixer | `high` | `medium` |
| Review fixer or polish worker | `medium` | `low` |

Use the shared checkout by default. For Claude Code launches in that checkout, pass `use_worktree: false` and omit `branch_name`. The executor sets up the stage branch and later sessions continue in the same checkout on that branch. When isolation is explicitly requested, use one isolated checkout for the stage and pass its location to every worker.

For each worker except the verifier, open with “Before any work, load `pro-skills:executing-plans`. You are the **<role>**.” Name the role's objective, spec and plan paths, checkout, temporary heading, handoff artifacts, and stop condition. Keep the brief short. Use [Verification](verification.md) to brief the verifier.

## Run the stage

1. **Implementation.** Start the executor. Wait for its completion report and confirm the implemented revision before starting manual verification.
2. **Manual verification.** Start the clean-context verifier for round one, then the verification fixer. Resume those sessions in the order defined in [Verification](verification.md). The verifier's short updates point to the written reports. Give the fixer the report paths so it can read the evidence directly.
3. **PR review.** Start the review fixer when verification is complete and any remaining blockers have been resolved or explicitly accepted by the user. It opens the PR and handles reviews according to [Review](review.md).
4. **Consolidation.** Read the three temporary `Differences` headings. If they disagree, the later phase wins. Fold the changes into the spec and plan so both describe the implementation as built and the plan can replay it. Remove the temporary headings and continuation notes. Apply the Documentation sync checklist from `pro-skills:working-standards`, put the spec and plan rewrite and affected tracked docs in one docs commit, and push it to the PR branch as authorized. Report the checklist outcome.
5. **Polish.** Hand the user the stage for a polish pass. Assign their feedback to the review fixer if it has enough context or start a fresh review fixer at the same settings. Fold `Differences after polish` into the spec and plan, remove the heading, apply the documentation checklist to the polish changes, and send the result back to the user to re-check.
6. **Merge.** Follow project instructions and the user's authorization. The default is to squash-merge and delete the remote branch in the same `gh` command, delete the local stage branch, and fast-forward the local default branch.
