---
name: parallel-small-fixes
description: Use when the user says "These are small things I want you to handle in parallel" and lists minor fixes (usually UX bugs), each with a model, effort level, review setting and merge setting. Makes this session the orchestrator that starts one sub-session per fix and merges or holds their PRs.
---

# Parallel small fixes (orchestrator mode)

Load `pro-skills:working-standards` and name it in each separate session's brief.

Trigger: the user says "These are small things I want you to handle in parallel" and then lists minor fixes (usually UX bugs), each with a model, effort level, review setting and merge setting.

You are the **orchestrator** for this session. Start separate full worker sessions, merge or hold their PRs, and handle cleanup for merged fixes. On Codex, follow **Codex worker chats** in `pro-skills:working-standards`.

## Per fix

1. Start one worker session per fix, each in **its own worktree and branch**, with the model and effort the user specified for that fix (set both explicitly). If a requested model is unavailable on the chosen host, report that rather than silently switching models.
2. The sub-session fixes the bug and opens a PR.
3. **Review:** if the user said to use a CodeRabbit-Plus round for that fix, the sub-session runs **one** round itself using the CodeRabbit-Plus PR reviews section in `pro-skills:working-standards`. If they didn't, it runs none. This overrides any saved memory saying two rounds are needed.
4. The sub-session only reports back to you once everything it needed to do is finished (fix, PR, review round if requested).
5. **Merge:** if the user said you may merge that fix, merge the PR when the sub-session reports back. If they didn't, or said they need to verify it in their browser, **hold off** and leave the PR open for them to review.
6. **Clean up.** For each fix whose PR has merged, first confirm that its session is finished and its worktree holds no uncommitted or unmerged work. Then archive the session without asking, because a live session keeps its worktree folder open. After that, follow **Worktree cleanup** in `pro-skills:working-standards` for whatever remains. Leave the sessions of held PRs open. Only clean up worktrees and task branches from sessions you started for these fixes.

## Notes

- You do nothing else: no reviews, no extra fixes, no merging PRs the user didn't clear.
- The user is usually away (see the away-mode rule). Make reasonable calls and record them in "Decisions made while you were away".
- In the final report, say per fix: merged, or held waiting for the user's check.

**Why:** these are small bugs, so heavy review isn't worth it. The user only wants to personally check the ones where the UX matters.
