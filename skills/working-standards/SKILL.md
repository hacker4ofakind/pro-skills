---
name: working-standards
description: Apply shared standards when planning or implementing software, running CodeRabbit-Plus PR reviews, changing dependencies, maintaining agent memory, delegating work, or creating or cleaning up a worktree.
---

# Working Standards

Apply each section to the work it governs. For creative projects, sync affected repository documentation (including rendering instructions) and test changes to software behavior or tooling. Editing media alone requires no software test suite or repository checklist in the delivery message. Follow the production workflow for review of the creative output.

## Sessions and checkouts

- Only spawn subagents for an approved `pro-skills:stress-testing-plans` review or when the user explicitly permits subagents. Full sessions give the user a prompt box and control over model, effort, and permissions. Use the current session for ordinary work, including searches and self-review. If a workflow calls for a full session, keep it a full session even if launching it is blocked.
- Work in the current checkout by default, including when it is already a linked worktree. Naming a branch alone gives no instruction to create a worktree. Use a separate checkout when the user, project instructions, or an agreed workflow calls for isolation.
- On Codex, use [Codex worker chats](references/codex-worker-chats.md) when a workflow calls for separate full sessions.

### Worktree cleanup

- If you work in a linked worktree, you must clean it up once its changes are merged into the branch the task started from. Verify the merge and check for local changes, untracked files, or commits the merge did not include. If another task still uses the worktree or it contains work to preserve, leave it in place and report what blocks cleanup.
- Run `git worktree remove <path>` without force from another checkout of the same repository. After removal, delete the local task branch if it was created for this work and is no longer needed. Prefer `git branch -d <branch>`. If a squash or rebase merge makes Git reject `-d`, use `-D` only after confirming the merge included everything on that branch.
- A session can keep its worktree directory open even after it finishes, especially on Windows. From a separate orchestrator session, archive a finished worker that is holding its merged worktree (`set_thread_archived` in Codex, `archive_session` in Claude Code) before deleting anything in it, then finish cleanup from outside that worktree. If cleanup requires the user to archive your own session, ask them to archive it and paste a short cleanup prompt into a new session outside that worktree. Fill in the actual values in this prompt. “In `<repository checkout>`, load `pro-skills:working-standards` and finish cleaning up worktree `<absolute path>` and its local task branch `<branch>`. Verify that `<merged PR or revision>` landed in `<starting branch>` and that no local work would be lost.”

## Dependencies

- Let the project's configured package manager and version regenerate its lockfiles, including `package-lock.json`, `pnpm-lock.yaml`, and `Cargo.lock`. Never hand-edit lockfiles or change them with text filters.
- Update only the requested packages. Avoid broad `pnpm update`, `npm update`, or equivalent commands. Check the resulting manifest and lockfile diff for unrelated upgrades, and verify the updated versions' peer requirements. For example, check the required `react-is` version when bumping Recharts. Ask before changing an additional direct dependency for compatibility.

## Memory

- Delete obsolete or redundant memory files and remove their index entries. A note that merely repeats a skill, project instructions, or an obvious fact can go. If it contains a durable project-specific exception, keep only that exception and keep the index accurate.
- When queued work ships, delete the queue entry and its index entry if it had its own file. If a file contains other pending items, remove only the completed item and update the index if needed. Keep implementation history in the project's normal records. Save a durable, non-obvious fact separately only if it will guide future work.
- Never stack a second source on top of an original to override it. When an instruction, document or config is wrong or outdated, change the original itself. Do not record a correction or exception to it in a memory file or a separate note. If the original cannot be changed yet (an open PR, missing access), wait until it can, then edit it.

## Finding scope

For manual verification and PR review, fix regressions and other problems the change introduces. Check suspected older bugs against the base revision. Keep a confirmed pre-existing bug in scope only if it blocks the agreed work, required verification or safe shipment to the current destination. Touching the same feature alone is insufficient.

Queue other older bugs in project memory for a separate fix or PR, including reproduction steps, durable evidence and the PR link when available. Keep sensitive details private. If memory writes need approval, retain the entry in the handoff pending approval. This applies equally to local projects and open-source PRs without deployment stages.

For staged releases, also record the next environment each deferred issue blocks. Proceed to the intermediate environment as authorized. Before each promotion, check project memory and verify all issues blocking the destination are fixed.

## CodeRabbit-Plus PR reviews

When the task calls for a CodeRabbit-Plus review, check project memory for whether automatic reviews are enabled. Automatic reviews are off by default. CodeRabbit-Plus posts its review on the GitHub pull request.

- **Automatic reviews on.** Opening a PR ready for review triggers a full review. Pushing fixes after the full review triggers one follow-up. Automatic reviews stop after round two. Request any required later round manually using the labels below before waiting for it.
- **Automatic reviews off.** Only two reviews are routine: one when the PR opens and one for the first push after it. Apply the GitHub label `coderabbit-plus:full` to the PR for the first review, and `coderabbit-plus:commit` for the follow-up. Use `coderabbit-plus:full` for the follow-up instead if the fixes span multiple commits and need to be reviewed together. Later rounds are optional and mostly not needed: apply `coderabbit-plus:commit` again only if you are unsure about the second round's result, or another commit added new code. If the desired label is already on the PR, remove it and reapply it after the push.
- **Wait for the review.** In Codex, use the [local review watcher](references/codex-review-watcher.md). Clots receives a webhook notification when the review is posted. In Claude Code desktop, auto-fix provides that notification when enabled. If a notification or the watcher is unavailable, keep checking the PR through the authenticated `gh` CLI with backoff until the relevant review posts, the review fails, or the branch head changes. If the head changes, check whether a review is scheduled for the new head.
- **Read the completed review.** Open the PR and read the review for the relevant commit. If the status comment says the review is queued or running, keep waiting. A clean review explicitly says no issues were found.
- Verify findings against the code. Apply **Finding scope** above and explain any findings you decline.
- **Failing CI during review fixes.** If you learn that CI is failing while working through review findings, finish the review fixes first, then fix CI. Put both sets of fixes in a single commit and push once so the next review can evaluate them together.

Use the applicable workflow and project guidance, including project memory and the harness's instructions file (`AGENTS.md` in Codex or `CLAUDE.md` in Claude Code), for the number of rounds and when to stop.

## Documentation sync

Before committing a standalone change or finalizing a larger workflow, review the final implementation diff and inspect the relevant material in each category below. Update anything the change makes inaccurate or incomplete. Apply this check to fixes and tweaks as well as features.

Syncing means making the edit, not noticing that one is needed. Finding affected material and listing it as "not updated" or "would need updating" in the report is a failure to do the work. Do the update yourself, with the tools you have, before reporting. Only when an update is truly impossible (the tool or access is missing, or the user must decide something) leave it, say why, and say exactly what remains.

- README files and relevant material under `docs/`.
- Applicable `AGENTS.md` and `CLAUDE.md`. These are a directory to the project: where the essential parts are and how they interlink, plus the commands, conventions and gotchas that code reading will not reveal. Do not record individual features, components, routes or fixes there, since reading the code finds those. Edit them only when the change alters that map (a new area, a moved or renamed part, a changed command or convention) or makes a statement in them wrong, and then keep the edit to the corrected statement. Follow references to the file that owns the guidance and check that the references still resolve.
- Project memory and its index. Apply the Memory rules above to stale facts, superseded decisions, completed work, and durable new facts. Handle local memory through the harness's normal permissions.
- Examples, sample configuration, API and CLI references, migration and deployment instructions, and release notes the project maintains.
- Marketing pages.
- Screenshots, diagrams, and retained design artifacts used as references, including Claude Design, Clots Clapboards, and HTML mockups. Every new or changed user-facing screen or control belongs in them, so update the artifact to show it. This is required for small UI changes too, and project instructions that name an artifact (a design canvas, a design system) are the list of what to update. Mark an artifact superseded only when it cannot be updated.

Include affected tracked updates in the implementation commit for a standalone change or in the docs commit when the workflow calls for one. In the completion report, briefly name what changed in each category or state that the check found no affected material.

## Test sync

Whenever a change adds, changes, or removes behavior, including in fixes and tweaks, review the final implementation diff and check every affected test suite. Update tests in the same change so their assertions, fixtures, and snapshots match the current behavior. Replace or remove assertions for superseded behavior while preserving coverage of supported behavior.

- **New features.** Add tests that fully cover the new behavior, including supported paths, relevant edge cases, and failure cases.
- **Existing features.** Update every affected test to assert the current behavior and add regression tests for changed behavior that existing tests do not cover.

Before committing a standalone change or finalizing a larger workflow, run the affected test suites and fix any failures caused by the change. In the completion report, summarize the coverage added or updated, the checks run, and anything you could not verify.

## Implementation

- Use the smallest scratch prototype that answers the open question. Carry its approved behavior and design into production using the project's existing components, conventions, and the idioms of its installed stack. Inspect nearby code and project guidance before choosing an implementation. Prefer shared components and framework primitives over recreating their behavior locally.
- For concrete implementation examples in Rust, Next.js, SvelteKit, Go, and Python, read the matching section of [Stack examples](references/stack-examples.md).
- Reuse shared code. Use existing components and utilities wherever they fit. Put new logic shared across files in a common component or utility, and consolidate identical or near-identical code that serves the same purpose. Use parameters or configuration for minor differences. Check every file you touched for any duplicated code and remove it.
