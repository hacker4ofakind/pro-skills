---
name: parallel-small-fixes
description: Use when the user says "These are small things I want you to handle in parallel" and lists minor fixes (usually UX bugs), each with a model, effort level, review setting and merge setting. Makes this session the orchestrator that starts one sub-session per fix and merges or holds their PRs.
---

# Parallel small fixes (orchestrator mode)

Load `pro-skills:working-standards` and name it in each separate session's brief.

Trigger: the user says "These are small things I want you to handle in parallel" and then lists minor fixes (usually UX bugs), each with a model, effort level, review setting and merge setting.

You are the **orchestrator** for this session. Your only jobs are to start the sub-sessions and then merge or hold their PRs.

## Per fix

1. Start one sub-session per fix, each in **its own worktree and branch**, with the model and effort the user specified for that fix (set both explicitly).
2. The sub-session fixes the bug and opens a PR.
3. **Review:** if the user said to use a CodeRabbit-Plus round for that fix, the sub-session runs **one** round itself using the CodeRabbit-Plus PR reviews section in `pro-skills:working-standards`. If they didn't, it runs none. This overrides any saved memory saying two rounds are needed.
4. The sub-session only reports back to you once everything it needed to do is finished (fix, PR, review round if requested).
5. **Merge:** if the user said you may merge that fix, merge the PR when the sub-session reports back. If they didn't, or said they need to verify it in their browser, **hold off** and leave the PR open for them to review.

6. **Clean up:** once a fix's PR is merged (by you, or later by the user), first archive the sub-session that used the worktree (`archive_session`); a finished session still holds its folder open on Windows, so removing the worktree before archiving fails with "Permission denied" / "being used by another process". Then remove its worktree and delete its local branch (`git worktree remove <path>`, then `git branch -D <branch>`; `-D` because squash merges leave the branch looking unmerged). Only touch the worktrees and branches of sessions you started for these fixes. Leave PRs that are still held open alone.

## Notes

- You do nothing else: no reviews, no extra fixes, no merging PRs the user didn't clear.
- The user is usually away (see the away-mode rule). Make reasonable calls and record them in "Decisions made while you were away".
- In the final report, say per fix: merged, or held waiting for the user's check.

**Why:** these are small bugs, so heavy review isn't worth it. The user only wants to personally check the ones where the UX matters.
