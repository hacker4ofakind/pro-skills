# Executor

Read the full spec and plan, especially **Key Decisions & Gotchas**. Review the plan critically before building and raise any critical gap with the orchestrator. The spec supplies intent and the plan supplies decisions and interfaces. Implement the code in the executor session.

## Branch and workspace

Use the checkout identified in the brief. If a branch is named, create or check out that branch there. Otherwise use the current authorized stage branch or create one using the project's branch convention if the current checkout is on the default branch. Implement on the default branch only with the user's explicit consent. If an isolated checkout was requested and has yet to be set up, coordinate its creation with the orchestrator so all phases use the same location.

## Build and check

For each task:

1. Mark it in progress.
2. Write the planned behavior tests first and observe them fail before implementing.
3. Implement to the specified **Interfaces** and run the task's **Done when** verification.
4. Tick the checkbox in the plan and update the task list.

Adapt small local discrepancies and record them under `Differences in execution`. Stop and raise material changes with the orchestrator when they affect an interface later tasks depend on, contradict the spec, or invalidate a key decision. Diagnose and resolve routine blockers within scope. Escalate a blocker when work cannot proceed without a decision or external action.

Run the automated checks named by the tasks and plan, the project unit tests, and the typecheck where applicable. Leave browser, visual, and other manual checklist checks to the verifier. Keep long end-to-end runs to the suites the plan names.

Commit on the stage branch when authorized and report the revision, checks, and any blockers to the orchestrator. End the executor phase there. PR and review work belongs to the review fixer.
