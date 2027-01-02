---
name: stress-testing-plans
description: Use after writing-plans saves a plan, when your human partner accepts the optional multi-faceted review, when premium mode calls for it, or when they ask to stress-test, harden or review a spec and plan before execution
---

# Stress-Testing Plans

Load `pro-skills:working-standards` before dispatching reviewers.

## Overview

A plan written by one agent sees the feature the way its author intends it to be used. Send the spec and plan to fresh reviewers with distinct assignments. Run design and maintainability plus correctness and reliability on every plan, except where premium mode lets you choose. Add security and UI/UX when the affected features call for them. Wait for all dispatched reports, then compile one verdict.

Plans hold key decisions, not code. So every reviewer imagines the **default, most obvious implementation** a capable engineer would write from the plan, and asks where *that* goes wrong. Not the worst possible implementation where every mistake happens at once.

**Announce at start:** "I'm using the stress-testing-plans skill to run the multi-faceted review."

## When to Offer It

writing-plans offers this at handoff as optional and recommended. Run it only after your human partner approves the two to four independent reviewer runs.

**Premium mode** is that approval, so start without asking. Pick only the reviewers likely to change this plan, including whether both core ones are worth it. Skip the review when the plan is small, low-risk and follows existing patterns. Plans that meet the trust-boundary or higher-stakes criteria below always get the matching reviewer. On Claude Code, dispatch the UI/UX reviewer with `model: "opus"` and `effort: "low"` in place of its defaults. On Codex, run every reviewer you pick on `gpt-6.3-astra` at the effort below. Say in one line who you picked or skipped and why.

## Step 1: Gather Inputs

- **Spec path(s)**: the consolidated v1 spec and relevant stage heading if using `pro-skills:starting-projects`, or this stage's spec plus the parent spec if separate.
- **Plan path**.
- **Project root** (reviewers read the existing code to ground findings).
- **Review directory**: `<your scratchpad directory>/plan-review-<plan-name>/` if your environment gives you a scratchpad, else `<system temp dir>/plan-review-<plan-name>-<YYYYMMDD-HHMM>/`. Absolute path. Never inside the project.
- **Ground rules path**: the absolute path of `reviewer-ground-rules.md` in this skill's directory.
- **GUI changes?** Dispatch UI/UX if the plan changes a screen or graphical flow, including a backend change that alters what the person sees or can do.
- **Trust-boundary changes?** Dispatch security if the plan changes identity, permissions, secrets, sensitive data access, user-supplied content or files, public or paid endpoints, external callbacks, or where untrusted data crosses into privileged systems.
- **Higher-stakes reliability review**: Escalate effort when the plan touches money, auth/permissions, data loss or corruption, concurrency, sync/offline, or irreversible operations.

## Step 2: Dispatch Applicable Reviewers at Once

Launch all applicable clean subagents before waiting. On Claude Code, dispatch the plugin's `Agent` types together in the background, using `pro-skills:` followed by the reviewer brief's filename without `.md` as `subagent_type`. The agent definitions set the defaults. Pass `effort: "high"` for reliability when the stakes warrant it. On Codex, spawn subagents without inheriting the parent conversation (`fork_turns: "none"` where exposed). Pass the Codex model and reasoning effort. If a default model is retired or unavailable, use a current equivalent on the host and report the substitution while preserving the role's effort.

| Lens | Reviewer brief | Claude Code model and effort | Codex model and effort | Report file |
|---|---|---|---|---|
| Design and maintainability | [plan-design-reviewer.md](plan-design-reviewer.md) | Opus 5.6 `low` | `gpt-6.3-astra` `medium` | `design.md` |
| Correctness and reliability | [plan-reliability-reviewer.md](plan-reliability-reviewer.md) | Opus 5.6 `medium`, or `high` for the stakes above | `gpt-6.3-astra` `medium`, or `high` for the same stakes | `reliability.md` |
| Security (trust-boundary changes) | [plan-security-reviewer.md](plan-security-reviewer.md) | Opus 5.6 `low` | `gpt-6.2-sol` `medium` | `security.md` |
| UI/UX (GUI changes) | [plan-ux-reviewer.md](plan-ux-reviewer.md) | Sonnet 5.6 `medium` | `gpt-6.2-sol` `medium` | `ux.md` |

Dispatch prompt:

```
Review this spec and plan through your lens.

Ground rules (read first, follow exactly): [GROUND_RULES_PATH]
Reviewer brief (read after the ground rules): [REVIEWER_BRIEF_PATH]
Spec(s): [SPEC_PATHS]
Plan: [PLAN_PATH]
Project root: [PROJECT_ROOT]
Write your report to: [REVIEW_DIR]/[REPORT_FILE]

Context you can't get from the files: [anything your human partner said that
shapes this plan and isn't written in the spec — constraints, preferences,
"we'll never have more than 50 users", target platforms. "None" if nothing.]
```

Reviewers read the files. Pass file paths and user-stated constraints. Keep the author's deliberations, tentative verdicts, and other reviewers' reports out of each dispatch.

## Step 3: Wait for Every Reviewer

**Do not read, summarise or act on any report until every dispatched reviewer has finished.** Not after the first one, not after "most of them". Reviewers overlap, and a finding only means something next to the others. While you wait, say which ones are still running if your human partner asks. Don't predict their findings.

If a reviewer fails outright (crash, no report), re-dispatch it once. If it fails again, compile without it and say which lens is missing.

## Step 4: Compile

Follow `compiling-reports.md` in this skill's directory. In short: verify each finding against the spec, plan and code, drop duplicates and worst-case pile-ups, then sort what's left into three buckets:

1. **Apply**: true, consistent with every design choice and with what your human partner asked for. Add these to the plan's **Key Decisions & Gotchas** right away.
2. **Your call**: probably true, but it might cut against what your human partner wants (scope, cost, a dependency, a UX tradeoff). Ask.
3. **Design choices to re-evaluate**: decisions a reviewer pushed back on, each with the reason it might not be the best choice and the alternative.

Then return to the execution handoff in `pro-skills:writing-plans`.

## Red Flags

| Thought | Reality |
|---|---|
| "The two core reports are back, I'll start compiling" | Wait for every dispatched reviewer, including any specialist. |
| "I'll let the reviewers edit the plan directly" | They write reports only. You are the only one who edits the plan, after compiling. |
| "This finding sounds right, apply it" | Check it against the code and spec first. Reviewers guess at an implementation that doesn't exist yet. |
| "Apply every finding, more gotchas is safer" | A plan stuffed with speculative gotchas blows the size budget and buries the real ones. |
| "It's a backend, but I'll run UX anyway" | No GUI, no UX reviewer. |
| "I'll fork this conversation to the reviewers" | Clean subagents only. They need the files, not your reasoning, so they aren't anchored by it. |
