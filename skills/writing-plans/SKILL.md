---
name: writing-plans
description: Use when you have a spec or requirements for a multi-step task, before touching code
---

# Writing Plans

Load `pro-skills:working-standards` before starting.

## Overview

The spec says **what** to build and **why**. The plan says **how it fits together**: the file layout, task order, the interfaces between tasks, and the key implementation decisions and gotchas a capable engineer might not think of right away. The executor writes the code. The plan does not.

Write for a skilled engineer in a fresh session. They have full access to the codebase plus the spec(s) and this plan, but none of this conversation's context. Give them the decisions they couldn't reconstruct by themselves. Leave out anything they'd do correctly without being told.

If the spec came from a throwaway prototype, carry the approved behavior and design into the affected tasks. Name the production components and conventions those tasks should use, especially where they differ from the prototype.

**Announce at start:** "I'm using the writing-plans skill to create the implementation plan."

**Save plans to:** `.pro-skills/plans/YYYY-MM-DD-<feature-name>.md`
- (User preferences for plan location override this default)

## Planning Is Not Implementing (hard rule)

Do **not** write implementation code while planning: not in the plan, not in a scratchpad, not in temp files, not "just to check it works". The executor runs in a fresh session and will never see it, so it's wasted tokens and it fills up this session's context. This session needs to stay light, because your human partner comes back to it to plan the next stage.

Allowed and expected:
- **Targeted reading** of existing code to ground decisions (where things live, existing patterns, current signatures). Read what you need, not whole subsystems.
- **A minimal probe** only when a real unknown blocks a decision (e.g. "does this library version support X?"). Keep it to a few lines, record the conclusion in the plan in one sentence, and move on.

If you notice you're writing function bodies, stop. Write down the decision behind them instead.

## Size Budget

The executor must be able to read the whole plan in **one** Read. Aim for roughly 200–500 lines. If you go over, you're writing code the executor would write anyway, so cut it. If it's still too long, the stage is too big. Suggest splitting it.

## Scope Check

If the spec covers multiple independent subsystems, plan one stage at a time. When `pro-skills:starting-projects` produced a consolidated v1 spec, reference the relevant stage heading and apply the project-wide requirements from that same spec. Each plan should produce working, testable software on its own.

## What Code Belongs in a Plan

Only these, and kept short:
- **Interfaces that cross task boundaries**: signatures, types, data shapes, schema. These are the contracts that let tasks fit together.
- **Exact values**: config keys, env vars, CLI flags, file formats, user-facing strings and error messages the spec fixes.
- **A short sketch (≤ ~15 lines)** for a genuinely non-obvious algorithm or tricky API usage, when prose would be ambiguous.

Not in a plan: function bodies, full test code, boilerplate, imports, anything the executor would write the same way unprompted. Describe tests as **behaviours to verify**, not as test code.

## Task Right-Sizing

A task is the smallest unit that carries its own test cycle and is worth a reviewer's gate. Fold setup, configuration, scaffolding and docs into the task whose deliverable needs them. Split only where a reviewer could meaningfully reject one task while approving its neighbour. Each task ends with an independently testable deliverable.

## Commit Strategy

Do not commit after every task. Commit once, at the end, when everything is implemented and passing. Exception: if the plan bundles genuinely distinct features, each feature gets its own commit at the end of its final task, so at most two commits.

## Plan Document Template

````markdown
# [Feature / Stage Name] Implementation Plan

> **Execution workflow** — Use `pro-skills:executing-plans` for session roles, manual verification, and recording deviations. The executor implements the tasks with TDD and tracks them with the checkboxes.

**Mode:** premium [only in premium mode, otherwise omit this line]
**Goal:** [One sentence]
**Specs:** [Spec path and stage heading, or paths to the separate stage and parent specs]
**Architecture:** [2–4 sentences on the approach]
**Tech Stack:** [Key technologies/libraries]

## Global Constraints
[Project-wide requirements from the spec, exact values verbatim, one line each. Every task includes them.]

## File Map
[Each file created/modified, one line on its responsibility.]

## Key Decisions & Gotchas
[The core of the plan, as bullets: non-obvious choices and why, traps in existing code, ordering constraints, edge cases the spec implies, probe results.]

## Tasks

### Task N: [Component Name]
**Files:** `path/a.py` (create), `path/b.py` (modify: the X handler), `tests/test_a.py`
**Interfaces:**
- Consumes: [exact signatures from earlier tasks]
- Produces: [exact signatures later tasks rely on]

**Build:** [2–6 bullets: what this task does, including any decision specific to it]

**Tests (behaviours):**
- [given/when/then style, one line each, including key edge cases]

**Done when:** [command(s) to run and the expected outcome]

- [ ] Task N complete

[...repeat...]

## Manual Verification Checklist
[End-to-end checks of the finished stage as a user would exercise it. See below.]

**Shared setup:** [exact commands from a clean checkout to a running system]

#### MV-1: [What this check proves]
- **Setup:** [state needed beyond shared setup, or "none"]
- **Steps:**
  1. [Exact action: URL, element, request, command]
  2. [...]
- **Expected:** [Exact text, status, fields, log line. Also what must NOT happen]
- **Method:** [Browser / HTTP / CLI / script], or `[user-only]` with the reason

[...repeat...]

## Out of Scope
[What belongs to a later stage or not at all.]

````

## Manual Verification Checklist

Every plan includes one. Write each end-to-end check so the orchestrator can give it to the clean-context verifier without sharing the spec or plan. Include any setup and prerequisites needed to run it. The orchestrator hands off `[user-only]` checks to your human partner.

Be thorough:
- **Cover every user-facing behaviour in the spec:** the main flows, then the edge cases and failure paths (bad input, empty states, permissions, interrupted operations, persistence across restarts, whatever applies).
- **Check integration points unit tests can't reach:** real config, real database, the real browser, interaction with the previous stage's features (regressions).
- **Be exact:** literal URLs, selectors or visible button labels, request bodies, commands, expected text and values. "Check that it works" or "verify the page looks right" are failures.
- **One behaviour per item,** so a failure points at one thing.
- **Mark `[user-only]`** on anything that genuinely can't be automated, and say why.

The checklist doesn't count toward the size budget, but keep each item tight. Thorough means complete coverage, not long prose.

## No Vagueness

A plan with little code still has to be precise. Plan failures: "TBD"/"TODO"; "handle errors" or "add validation" without saying which; tests listed as "test the above"; interfaces used but never defined; a decision the spec left open that the plan leaves open too.

## Self-Review

After writing the plan, check it against the spec yourself.

1. **Spec coverage:** every applicable project-wide requirement and every requirement for this stage maps to a task. Add tasks for gaps.
2. **Interface consistency:** names and types in "Consumes" match the earlier "Produces".
3. **Vagueness scan:** fix anything under No Vagueness.
4. **Over-specification scan:** delete any code the executor would write the same way unprompted. Check the size budget.
5. **Checklist coverage:** every user-facing behaviour and failure path in scope for the plan has a Manual Verification item, and every item has exact steps and an exact expected result.

Fix inline and move on.

## Execution Handoff

For the first stage of a project started with `pro-skills:starting-projects`, follow its required review of the v1 spec and stage 1 plan before giving the handoff below.

**Premium mode.** It applies when your human partner said "premium mode" at any point or the spec says `**Mode:** premium`, and it covers later stages until they say otherwise. Mark the plan, then run `pro-skills:stress-testing-plans` without offering it first. Choose the reviewers by its premium mode rule. Findings that need a decision still go to your human partner before the handoff.

For other plans, offer the optional review after saving when it would help and the user has left the decision open:

**"Plan saved to `.pro-skills/plans/<filename>.md`. Before executing, I recommend a review by fresh subagents. Two reviewers check design and maintainability plus correctness and reliability. Security and UI/UX join when the plan changes trust boundaries or graphical flows. Confirmed gotchas go into the plan, and choices about scope or design come back to you. Want me to run it?"**

If accepted, use `pro-skills:stress-testing-plans` and return here when the review is complete. If the review is skipped, go straight to the handoff.

The handoff is a single copyable Markdown code block for the user to paste into a fresh session. Start the block with a Markdown comment giving the user the orchestrator settings to select for their harness from [Execution orchestration](../executing-plans/references/orchestration.md#session-settings-and-briefs). In premium mode use the premium orchestrator settings and Codex model there, and write “orchestrate in premium mode” in the block. Fill in the actual repo-relative paths. If multiple specs are required, list each path. On Codex, append “Use `<verifier model ID>` for the verifier chats and `<worker model ID>` for the other worker chats, with each role's effort.” If they are the same model, name it once for all worker chats. Use the models from the execution orchestration reference unless the user has specified others. End the planning session with just the block:

```md
<!-- Start a fresh session with <orchestrator settings for the target harness>. -->
Load `pro-skills:executing-plans` and orchestrate `<spec relative path>` using `<plan relative path>`. Start the separate worker sessions required by the workflow and send follow-up briefs to those workers as needed. Ask me about decisions or actions only I can resolve.
```

## Returning After Execution (multi-stage work)

When your human partner comes back after a stage is merged, read its consolidated spec and plan, then check `git log` and `git diff --stat` for the merged range. Use those to identify the specific files the next stage touches.
