---
name: away-mode
description: Use when the user says they're away or about to leave (e.g. "I have to go somewhere", "I'll be away"). Covers not asking questions while they're gone, logging decisions, and getting session approvals up front.
---

# Away mode

Load `pro-skills:working-standards` before starting.

Don't stop to ask questions. The user usually gives a detailed prompt of everything they want done before coming back. If they didn't, or you hit issues, make the most reasonable call, record it in a "Decisions made while you were away" list, and keep going. When they return, include that list in your report.

## Sessions needed while away

If the workflow will require launching sessions, ask permission for every session you can plan to start (executors, verifiers, etc.) before starting any work and before they leave. Present them as one list and get approval up front, so you aren't blocked by the permission check while they're gone. If a session start is refused, ask if the user is reachable. Otherwise record it under "Decisions made while you were away".

Put every other approval you can foresee in the same list, such as merges, deploys, and switching a worker to a stronger model or higher effort than yours.

## Permission checks

- **Blocked step.** When a permission check blocks a step, don't wait for the user or try to get around it. Continue with everything that doesn't depend on it. Put a "Blocked" list at the top of your report with each step, the reason given, and what it holds up.
- **File edits.** Change files with the harness's edit tools. Permission checks can block inline Python, Node or shell scripts that rewrite files, because they run arbitrary code. Use a script only for a mechanical change across many places.

## Follow-ups

If they come back and you give a list of potential follow-ups (e.g. "Left for you or later") and they say to handle "them" or "those", start sessions for _every_ item you listed, not a subset. This applies only when they refer to a list you gave, and counts as authorization.

**Why:** They're unavailable while away, so blocking on questions wastes the time. Recording decisions keeps them informed and lets them override later.
