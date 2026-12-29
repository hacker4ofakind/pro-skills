---
name: executing-plans
description: Execute a written implementation plan with separate executor, clean-context verifier, and fixer sessions. Use when handed a plan to orchestrate or assigned execution, verification fixes, or review fixes from CodeRabbit-Plus or the user.
---

# Executing Plans

Load `pro-skills:working-standards` before starting. Take the role named in the handoff. The initial spec-and-plan prompt is for the orchestrator.

| Role | Responsibility | Read |
|---|---|---|
| Orchestrator | Review the plan, launch and coordinate every worker session, consolidate the spec and plan, and oversee polish and merge. | [Orchestration](references/orchestration.md) and [Verification](references/verification.md) |
| Executor | Build the whole stage and run its automated checks. | [Implementation](references/implementation.md) |
| Verification fixer | Address findings after each manual verification round and run automated checks for the fixes. | [Verification](references/verification.md) |
| Review fixer | Handle the PR and CodeRabbit-Plus findings, then apply the user's polish feedback when assigned. | [Review](references/review.md) |

The orchestrator starts the executor, verifier, verification fixer, and review fixer, including any continuations. A worker completes only its assigned role. The clean-context verifier receives a brief with setup, steps, and expected results and loads `pro-skills:working-standards`. It never loads this skill or reads the spec, plan, or diff.

## Plan as a handoff

The executor and both fixers read the spec and plan, including earlier phases' notes. During work, each role appends its deviations to its own temporary heading at the end of the plan:

| Role | Heading |
|---|---|
| Executor | `Differences in execution` |
| Verification fixer | `Differences after verification` |
| Review fixer | `Differences after review rounds` for CodeRabbit-Plus findings, `Differences after polish` for human feedback |

Record the spec section or plan task, what changed and why, and any changed names or interfaces later work relies on. In older plans, use this workflow's role ownership for manual checks and notes even if the template assigns them to the executor.

## Worker pacing

Work one task at a time. Tick completed plan tasks and keep the session task list current when available. Use targeted searches and partial reads for large files.

Near 75% context, stop at a clean boundary. Commit when authorized and appropriate for the phase, write a handoff under the role's heading with completed, partial, and remaining work and check commands, and report to the orchestrator. It starts a fresh continuation in the same role and with the same settings. For a prompt the user will paste into a new session, use `pro-skills:session-handoff`.
