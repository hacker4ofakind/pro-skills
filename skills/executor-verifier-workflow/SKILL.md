---
name: executor-verifier-workflow
description: Use for big changes that go brainstorming → spec → plan → execute, in every project. Load when offering the execution choice after writing-plans or the stress-test review, when starting an executor, verification fixer, review fixer or clean-context verifier session, or when consolidating what was done differently from the spec and plan after the review rounds.
---

# Executor, fixer and verifier sessions

Load `pro-skills:working-standards` before starting.

Applies to big changes that start with `pro-skills:brainstorming` (spec → plan → execute), in every project.

The work is split across separate sessions so that no single session carries the whole stage in its context. I (the orchestrator) start each one in turn with a short brief and hand work from one to the next through the plan file.

| Session | Job | Model and effort |
|---|---|---|
| Executor | Implements the whole spec and plan | Sonnet 5.5, high |
| Verification fixer | Starts the verifier, fixes what it finds, two rounds | Sonnet 5.5, high |
| Verifier | Clean-context manual checks | Sonnet 5.5, medium (small or medium change) or high (big change) |
| Review fixer | Opens the PR, reads the CodeRabbit Plus reviews, fixes them, up to two rounds | Sonnet 5.5, medium |

The executor, verification fixer and review fixer all read the full spec and plan, so they know what was built and why. The verifier never does.

## Rule 0: Every session reads this skill, and I say so in its brief

Sessions only know the workflow if they read it. So the first lines of every executor, verification fixer and review fixer brief are:

> Before any work, load `pro-skills:executor-verifier-workflow` (in addition to any skill this brief names). You are the **<role>**. Your steps are: <that role's steps from "The full workflow", in a few lines>. Everything before and after your steps belongs to other sessions: do not do it.

- The brief names the role and its steps, but does not paste the workflow: the skill is where the bigger picture lives (who builds, who verifies, who reviews, what the orchestrator does between them).
- The **verifier** is the exception: it never reads this skill, the plan or the spec (Rule 2). Its brief stays minimal.
- Roles and who starts whom: I start the executor and the verification fixer and the review fixer. The verification fixer starts the verifier. Nobody else starts sessions for the plan's work.

## Rule 1: Model and effort are set explicitly

- Whenever I start any of these sessions with `start_session`, I always pass `model` (`claude-sonnet-5-5`) and `effort` from the table. Never let a session inherit model or effort from me.
- There's a bug: a session that isn't at high effort or above can't start one at high. So before starting an executor or a verification fixer, I must be at high effort myself.
- When I offer the execution choice (after writing-plans, or the stress-test review), the button for a fresh session reads exactly **`Fresh session, I've turned you to high effort`**, to remind the user to raise my effort first. Skip the reminder only when I'm already on high (big features usually are).

## Rule 2: A fresh verifier does the manual checks, not the executor

- A **separate, fresh verifier session** does all the manual verification. The verification fixer starts it, with `model` and `effort` set explicitly.
- The verifier gets **minimal context**. The verification fixer (or I) relays only what the verifier needs to run the checks:
  - a direction to load `pro-skills:working-standards`,
  - the setup (commands, servers, accounts, seed data, ports),
  - the exact steps,
  - the expected result of each check.
- The verifier must **not** read the plan, the spec or the diff, and the brief carries little or no code. A model that reviews its own work with the full context tends to see what it intended and calls everything fine. A clean-context verifier sees what is actually there. This also saves usage.
- The verifier uses the Claude Desktop built-in browser for UI checks, and reports back to the verification fixer with pass, fail or couldn't-set-up per check, plus evidence.

**Why:** the executor reviewing its own work with full context misses flaws that a clean-context verifier catches, and a minimal-context verifier on Sonnet costs far less.

## Rule 3: Session approvals

If a permission check blocks a required session launch, ask the user in chat and wait for their yes. If the user is away, follow `pro-skills:away-mode`.

## Rule 4: Pace the work, one task at a time

Every executor and fixer brief says this:

- Work task by task. When a task is finished, tick its checkbox in the plan, update the task list (`mcp__ccd_turn__update_plan` where the app has it), then start the next one. Don't carry one long unbroken stretch of thinking across several tasks, and don't leave the task list stale until the end.
- Use targeted searches and partial reads for large files.
- **Self-checks stay cheap.** The executor runs only what its tasks name (the tests it wrote or the plan lists, plus the typecheck and the project's unit test run). It does not drive a browser, take screenshots by hand, run the manual verification checklist, or start long end-to-end loops beyond the e2e specs the plan names. Everything manual or visual belongs to the verification fixer's verifier. This keeps the executor's context for building.
- If context nears about 75%, stop at a clean boundary: commit, write a handoff, and report. I start a continuation session (same role, same settings, fresh context) that reads the plan and the handoff and carries on.
- When the user asks for a handoff to paste into a fresh session or orchestrator, use `pro-skills:session-handoff`.

## Rule 5: Checkouts and scope

- With the shared checkout default, pass `use_worktree: false` and no `branch_name`. The executor creates the stage branch in the shared checkout, and every later session continues on it.
- Each session does its own job only: the executor builds, the verification fixer verifies and fixes, the review fixer handles the PR and reviews. A session never starts the next phase itself; I do.
- A session's brief does not repeat the whole workflow: it opens with the Rule 0 lines, then names its job, the plan file, the heading it writes to, and its stop conditions.

## The "Differences" headings

Whatever a session does differently from the spec or plan is written down as it happens, under its own temporary heading at the end of the plan file. Each session appends only to its own heading and reads the earlier ones.

| Session | Heading |
|---|---|
| Executor (and its continuations) | `Differences in execution` |
| Verification fixer | `Differences after verification` |
| Review fixer | `Differences after review rounds` |

Each entry says: which spec section or plan task, what it said, what was done instead, and why. Include changed names and interfaces that later tasks or sessions depend on. A handoff from an executor that ran low on context (done, partial, not started, test commands) goes under its heading too, and is deleted when I consolidate.

These headings are temporary. They never survive into the final spec and plan.

## The full workflow for big changes

1. Brainstorm and plan with the user (usually Opus 5.5 medium). At execution time, remind the user to turn me to high effort, unless it's a big feature and I'm already on high.
2. **Executor.** I start it with a brief to implement the entire spec and plan, pacing per Rule 4, and recording every deviation under `Differences in execution`. It does not run the verifier, open a PR or start any review. It commits its work on the branch (no push) and reports.
3. **Verification fixer.** I start it. It reads the spec, plan and `Differences in execution`, then:
   1. Starts a verifier (Rule 2) to run the plan's manual verification checklist and reports per check.
   2. Fixes the failures, then starts a verifier again (round two) to redo every non-passing check (failed, couldn't set up, etc.) plus a few passing ones for regression.
   3. Stops after round two. Whatever still fails is not fixed in a loop: it is reported to me as a list of check, evidence and suspected cause, and it stays out of the PR until I decide with the user. Every change made because of failing verification is logged under `Differences after verification`. It commits and reports.
4. **Review fixer.** I start it. It opens the PR ready for review and follows [CodeRabbit Plus PR reviews](#coderabbit-plus-pr-reviews): evaluates the findings, fixes the valid ones, pushes, and does a second round if there were more than two findings in the first. It logs changes under `Differences after review rounds`, commits and reports.
5. **Consolidation (me).** I read the three headings and merge them into one list of what was done differently. When the same task or section appears in more than one heading, the later phase wins (review rounds over verification over execution).
6. **Spec and plan rewrite (me).** I apply that list to the spec and the plan in place, so they describe only the way it was built and read as if that had been the design from the very start. No "changed from", "removed" or changelog notes. Then I delete the three `Differences` headings and any handoff notes. The plan should replay to the code as built.
7. **One docs commit (me).** Before committing the spec and plan change, I apply the Documentation sync checklist in `pro-skills:working-standards` against the reviewed implementation. Then I commit the tracked updates together with the spec and plan rewrite as a single docs commit and push it to the PR branch. I report the result of the checklist to the user in chat.
8. The user checks for polish and tells me what to improve. I relay it to a fresh session at the review fixer's settings (or the review fixer if its context allows). It logs deviations under a new temporary `Differences after polish` heading, I fold them into the spec and plan the same way as step 6, and the user re-checks. Before merge, I apply the same checklist to the polish changes and fold any further documentation updates into the spec and plan follow-up.
9. Merge. Unless the project has explicit instructions that say something different, the rule is to
    - Squash-merge it and delete the branch remotely in the same `gh` command
    - Delete the branch locally.
    - Fast-forward the local default branch.

## CodeRabbit Plus PR reviews

CodeRabbit Plus posts its review on the GitHub pull request. Check project memory for whether automatic reviews are enabled. Automatic reviews are off by default.

- **Automatic reviews on.** Opening a PR ready for review triggers a full review. Pushing fixes to the PR branch triggers a follow-up review.
- **Automatic reviews off.** Apply the GitHub label `coderabbit-plus:full` to the PR for the first review. After pushing fixes, apply `coderabbit-plus:commit` to review the latest commit. Use `coderabbit-plus:full` if the fixes span multiple commits and need to be reviewed together. If the desired label is already on the PR, remove it and reapply it after the push.
- **Wait for the review.** Clots receive a webhook notification when the review is posted. In the Claude Code desktop app, auto-fix provides that notification when enabled. If this session receives automatic notifications, tell the user you’ll resume when notified. Otherwise, check the PR yourself for the posted review.
- **Read the completed review.** Open the PR and read the review for the relevant commit. If the status comment says the review is queued or running, keep waiting. A clean review explicitly says no issues were found.
- Apply findings that hold up against the code and explain any you decline.
- **Failing CI during review fixes.** If the review fixer is notified of failing CI while working through review findings, finish the review fixes first, then fix CI. Put both sets of fixes in a single commit and push once so the next review can evaluate them together.

Project-specific details (branch naming, commit style, how many rounds, when to stop, which findings to skip) still come from that project's memory and CLAUDE.md.
