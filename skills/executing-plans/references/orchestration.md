# Orchestration

## Before launch

Read the spec and plan, confirm the checkout and phase, and review the plan for critical gaps or conflicts. Check project instructions and memory for branch naming, commit style, review and merge policy, and any explicit exceptions. Ask the user about decisions or actions only they can resolve. The orchestrator must be at high effort before launching high-effort workers. If the harness blocks a required full-session launch pending user approval, ask the user and wait. If they are away, follow `pro-skills:away-mode`.

## Session settings and briefs

The orchestrator alone launches and resumes sessions for the stage. In Codex, follow the **Codex worker chats** reference in `pro-skills:working-standards`. Name the Codex worker models from the table in the execution handoff so desktop tools can set them. In Claude Code, pass each worker's model and effort from the table to `start_session` explicitly. Honor explicitly requested settings. If the default model is retired or unavailable, use a current equivalent when permitted by the host and report the substitution while preserving the role's effort on that harness.

| Role | Claude Code model | Claude Code effort | Codex model | Codex effort |
|---|---|---|---|---|
| Orchestrator | `claude-sonnet-5-6` | `medium` | `gpt-6.2-sol` | `medium` |
| Executor | `claude-opus-5-6` | `low` | `gpt-6.2-sol` | `medium` |
| Verifier | `claude-sonnet-5-6` | `low`, or `medium` for fragile setup, ambiguous checks, or checks spanning multiple environments | `gpt-6.3-astra` | `medium` |
| Verification fixer | `claude-opus-5-6` | `low` | `gpt-6.2-sol` | `medium` |
| Review fixer | `claude-sonnet-5-6` | `medium` for CodeRabbit-Plus findings, `low` for human polish | `gpt-6.2-sol` | `medium` |

Use the orchestrator settings when starting the handoff session. In Claude Code, consider Opus 5.6 `low` for orchestration that requires a material design or release decision, and Sonnet 5.6 `medium` for an executor on a tightly specified, low-risk stage.

**Premium mode.** When the handoff or plan says premium mode, run every Claude Code session on `claude-opus-5-6` at `low`, the orchestrator included, in place of the table and the suggestions above. Keep one level for all of them, because the desktop app asks the user to approve any worker above the orchestrator's model or effort. If a role needs more effort, ask the user to raise the orchestrator first. On Codex, run the orchestrator and every worker on `gpt-6.3-astra` at `medium`, and name that model in the handoff. Everything else in the workflow stays the same.

Use the shared checkout by default. For Claude Code launches in that checkout, pass `use_worktree: false` and omit `branch_name`. The executor sets up the stage branch and later sessions continue in the same checkout on that branch. When isolation is explicitly requested, use one isolated checkout for the stage and pass its location to every worker.

For each worker except the verifier, open with “Before any work, load `pro-skills:executing-plans`. You are the **<role>**.” Name the role's objective, spec and plan paths, checkout, temporary heading, handoff artifacts, and stop condition. Keep the brief short. Use [Verification](verification.md) to brief the verifier.

## Run the stage

Track two manual rounds per stage and two CodeRabbit-Plus reviews per PR in the handoff, counting automatic reviews. Respect stricter user limits and mandatory project checks. After two, allow an extra round only for a serious defect such as an authorization bypass, data loss or a broken core flow. Record why and limit it to the affected work. Polish, new commits and session changes never reset the counts.

1. **Implementation.** Start the executor and confirm its tested revision.
2. **Start together.** As soon as the build is ready, invite polish (below), launch the clean-context verifier for round one and have the review fixer open the PR and collect findings against the same revision. Follow [Verification](verification.md) and [Review](review.md). Continue independent work while awaiting user feedback or PR access.
3. **Batch fixes.** Keep the build stable during checks. Let workers investigate concurrently, then give one fixer at a time write access to the shared checkout. Pass report paths and triage decisions directly. Have the review fixer apply review fixes and available polish, then the verification fixer address remaining failures and prepare round two covering all changes. Deduplicate overlapping findings. When automatic review covers only the latest commit, have both fixers leave their changes for the review fixer to commit together. Check the combined revision and push once for the follow-up.
4. **Retest and finish.** Run selected manual retests and follow-up review concurrently on that revision. Coordinate remaining fixes and late feedback the same way. After final fixes, run affected automated checks and replay only the steps those fixes affect, including backend evidence and refreshed captures where applicable. Do not restart the checklists.
5. **Consolidation.** Reconcile all four temporary `Differences` headings against the final implementation. Fold changes into the spec and plan so both describe the implementation as built and the plan can replay it. Remove temporary headings and continuation notes. Apply Documentation sync from `pro-skills:working-standards`, put the rewrite and affected tracked docs in one docs commit, and push as authorized. Report the checklist outcome. Repeat only affected updates for late changes.
6. **Merge.** Confirm required checks and reviews are complete and blockers are resolved or explicitly accepted. Silence never grants approval. Follow project instructions and the user's authorization. The default is to squash-merge and delete the remote branch in the same `gh` command, delete the local stage branch, and fast-forward the local default branch.

## Early polish

Give the user the running build or shortest preview steps immediately. For GUI apps, have the verifier capture changed screens first and share links as they arrive, before slow checks finish. Link the latest valid screenshot for each screen and step, retaining round-one links for skipped retests. Check links open, flag gaps and describe where to look, what to trigger and what motion to watch live.

Assign feedback to the review fixer at the polish settings. Resume it if context and effort settings permit, otherwise start a fresh session in that role. Send changed screens back for re-check with updated links. If feedback arrives after the retest brief, add only affected checks or replay them directly after round two.
