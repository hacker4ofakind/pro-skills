---
name: session-handoff
description: Use when the user asks for a pasteable handoff to continue work in a fresh session or orchestrator, typically near a context or usage limit. Capture progress and decisions so fresh sessions can continue from local artifacts without loading old conversations.
---

# Session Handoff

Write the handoff as a prompt addressed to the next session. By default, return it in one Markdown code block in chat. Use a longer outer fence if the handoff contains fenced examples. Write a file only if the user asks for one or the active workflow already calls for an on-disk handoff.

## Prepare the handoff

- If the user says to write it after a report or other milestone, wait for that evidence. Then write from the actual result.
- If the user needs the handoff now and a worker is still running, write it now. Put a status or artifact check before any dependent action. Record the assignment, report location, and completion criteria. Let work that is still running finish. If it stopped partway, start a fresh worker at the first unfinished item.
- Use the current conversation and relevant artifacts. Check the live state when it matters and is available. Label expected outcomes and reported results according to what you actually know. Preparing the handoff by itself gives no authority to start sessions, commit, merge, or deploy.

## Write for a cold start

Put the recipient's role and first action at the top. After checking any live state that matters, direct the recipient to continue the next authorized step. Treat context and usage readings from the outgoing session as expired for planning purposes. Omit them from the prompt and carry forward only explicit user holds, required approvals, and actual blockers. If a limit interrupted a check, record the unfinished check.

Use fresh sessions for unfinished work assigned to previous workers. Carry forward each worker's role, settings, and remaining brief. Recover results from files, commits, or status metadata without opening, resuming, or messaging old sessions. If an essential result exists only in the outgoing conversation, capture it in the prompt before leaving. Include a session ID only when needed to check work still in flight without waking it.

Size the handoff yourself: roughly 50 lines can cover a straightforward closeout, such as a final merge and deploy, and 150–250 lines is a reasonable starting point when several phases or workers remain. Use the same sizing whether a context or usage limit prompted the handoff. Give fresh sessions enough detail to continue reliably.

Spend detail on decisions, evidence, and prerequisites the recipient cannot cheaply recover. Point to exact files and sections for maintained details. Include a decision and its rationale when it overrides or clarifies an artifact.

In the handoff's opening, tell the recipient to load `pro-skills:working-standards` along with any other skills the handoff names.

- **Goal and scope** — the outcome the user wants, the phase the recipient owns, and what counts as finished. Name the applicable skills and the spec, plan, and report paths and sections.
- **Current state** — the repository, checkout or worktree, branch, relevant commits or PRs, and where work or reports live. Mark each relevant phase or session as done, in progress, blocked, or pending. Include approved actions and any approvals still needed.
- **Decisions and deviations** — user decisions and implementation decisions that were adopted, with the reasons a new session needs to preserve them. Note any still-open decision and identify any spec or plan sections that need updating.
- **Verification** — the checks already run, their results and evidence, and any failures or gaps that matter. For an in-flight session, include a concrete completion checklist and say where its results should appear.
- **Remaining actions** — ordered by dependency, with exact next steps, success conditions, and recovery steps where a partial result is plausible. For separate sessions, include the role and known model, effort, and scope, or point to the workflow that sets them. For an orchestrator resuming `pro-skills:executing-plans`, name the phase, carry forward its role boundaries and stop conditions, and link any current verification briefs, reports, and fixer handoffs.

Before sending, check that a fresh recipient and its fresh workers can continue or identify the precise blocker using the prompt and the artifacts it names.
