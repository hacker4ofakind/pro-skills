---
name: session-handoff
description: Use when the user asks for a pasteable handoff for a fresh session or orchestrator, including before a usage limit, a break, or a change of session. Capture the state and remaining workflow so the next session can continue without rereading the old conversation.
---

# Session Handoff

Write the handoff as a prompt addressed to the next session. By default, return it in one Markdown code block in chat. Use a longer outer fence if the handoff contains fenced examples. Write a file only if the user asks for one or the active workflow already calls for an on-disk handoff.

## Decide when to write

- If the user says to write it after a report or other milestone, wait for that evidence. Then write from the actual result.
- If the user needs the handoff now and a session is still running, write it now. Put the completion check before any dependent action. Include the session's assignment, where to look for its report or edits, and what would show that each expected item finished. If the work finished, proceed to the following phase. If the session is still active, check its status and let it finish before taking over. If it stopped partway, continue from the first unfinished item.
- Use the current conversation and relevant artifacts. Check the live state when it matters and is available. Label expected outcomes and reported results according to what you actually know. Preparing the handoff by itself gives no authority to start sessions, commit, merge, or deploy.

## Size it for the remaining work

Use the user's requested length as the target. Without one, around 50 lines usually covers a straightforward closeout such as a merge and deployment. Around 150–250 lines is a starting point for a multi-phase handoff with sessions, verification, or later stages still to coordinate. Go longer if the next session would otherwise have to recover important decisions, exceptions, or prerequisites from the old conversation. A large source conversation alone is no reason to make the handoff longer.

Spend the detail on decisions that constrain the next steps, checks that change what happens next, and facts the new session cannot cheaply recover. Point to the exact section of an existing spec or plan for detail already maintained there. Include the settled decision and its rationale in the handoff when it overrides or clarifies that artifact.

## Write for a cold start

Put the recipient's role and first action at the top. Include what they need from the following, in the order they'll use it.

In the handoff's opening, tell the recipient to load `pro-skills:working-standards` along with any other skills the handoff names.

- **Goal and scope** — the outcome the user wants, the phase the recipient owns, and what counts as finished. Name the applicable skills and the spec, plan, and report paths and sections.
- **Current state** — the repository, checkout or worktree, branch, relevant commits or PRs, and where work or reports live. Mark each relevant phase or session as done, in progress, blocked, or pending. Include approved actions and any approvals still needed.
- **Decisions and deviations** — user decisions and implementation decisions that were adopted, with the reasons a new session needs to preserve them. Note any still-open decision and identify any spec or plan sections that need updating.
- **Verification** — the checks already run, their results and evidence, and any failures or gaps that matter. For an in-flight session, include a concrete completion checklist and say where its results should appear.
- **Remaining actions** — ordered by dependency, with exact next steps, success conditions, and recovery steps where a partial result is plausible. For separate sessions, include the role and known model, effort, and scope, or point to the workflow that sets them. If the next session is an orchestrator using `pro-skills:executor-verifier-workflow`, name the phase to start and carry forward the workflow's role boundaries and stop conditions.

Before sending, read the prompt as the next session. Resolve every ambiguous reference to a session, stage, report, or decision that affects the remaining work. Preserve a specific condition the user gave, such as checking that an in-flight session finished before starting review. The recipient should be able to continue or identify the precise blocker using the handoff and the artifacts it names.
