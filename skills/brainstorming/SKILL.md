---
name: brainstorming
description: "Recommended before creative work - creating features, building components, adding functionality, or modifying behavior. Explores user intent, requirements and design before implementation. Skip for fixes/small changes when told to work directly on master/main: no spec or plan."
---

# Brainstorming Ideas Into Designs

Load `pro-skills:working-standards` before starting.

When brainstorming a new software project, load `pro-skills:starting-projects` if it is not already loaded. Follow its project-specific rules for the architecture discussion, required graphical mockups, the consolidated v1 spec, and planning and reviewing the first stage.

## Small Changes: No Spec or Plan

When your human partner tells you to work directly on master/main (whichever the repo uses) for a fix or small change, do not write a spec or a plan, and do not update existing ones. Specs and plans are only for new features, or when they explicitly invoke this skill. The same applies to a change that is plainly a fix or tweak. It overrides the habit of keeping `.pro-skills/` specs and plans in step with the build for such changes. A new feature, a stage, or an explicit brainstorming request still gets the full pipeline.

For these small changes, follow the Documentation sync checklist in `pro-skills:working-standards` and include affected tracked updates in the same commit as the fix.

**Why:** For small changes the spec/plan overhead is wasted; the code and git history are the record (stated 2026-11-22, after a small change to how Clots learn about each other).

Help turn ideas into fully formed designs and specs through natural collaborative dialogue.

Start by understanding the current project context, then ask questions one at a time to refine the idea. Once you understand what you're building, present the design and get user approval before writing production code. Use the optional prototype step to settle open design decisions.

## Fast Path: Well-Diagnosed, Localized Bugs

Skip brainstorming (and the rest of the spec → plan → execute pipeline) entirely when your human partner hands you a bug report that already contains the diagnosis — what happens, when it happens, when it doesn't, and their suspected cause — and the fix is confined to one part of the codebase rather than rippling across many subsystems. Just fix it. Brainstorming exists to surface unknowns; if your human partner already did that work and the blast radius is small, the full pipeline adds delay without adding insight.

This does NOT apply to: new features, bugs whose cause is unclear or unconfirmed, bugs that touch multiple areas of the app, or reports that describe only symptoms without a suspected cause. When in doubt, treat it as needing brainstorming.

## Premium Mode

When your human partner says "premium mode", write `**Mode:** premium` under the spec's title so the choice survives into planning. It changes the plan review and the execution settings, as `pro-skills:writing-plans` describes. It doesn't change the brainstorming itself.

## Checklist

Create a task for each of these items and complete them in order:

1. **Explore project context** — check files, docs, recent commits
2. **Check the bug fast path** — if this is a well-diagnosed, localized bug (see above), skip the rest of this checklist and just fix it
3. **Ask clarifying questions** — one at a time, understand purpose/constraints/success criteria
4. **Explore approaches and prototype if useful** — propose 2-3 approaches with your recommendation when they have meaningful trade-offs. Skip the alternatives when the direction is settled. Use a scratch prototype if an open decision would be easier to make by seeing or trying it.
5. **Present design** — as a single message covering all sections at once; only walk through it section-by-section, pausing after each, if your human partner explicitly asks for that
6. **Write design doc** — save to `.pro-skills/specs/YYYY-MM-DD-<topic>-design.md` and commit
7. **Spec self-review** — quick inline check for placeholders, contradictions, ambiguity, scope (see below)
8. **Transition to implementation** — once self-review passes, invoke writing-plans directly to create the implementation plan

**The terminal state is invoking writing-plans.** Do NOT invoke frontend-design, mcp-builder, or any other implementation skill. The ONLY skill you invoke after brainstorming is writing-plans.

## The Process

**Understanding the idea:**

- Check out the current project state first (files, docs, recent commits)
- Before asking detailed questions, assess scope: if the request describes multiple independent subsystems (e.g., "build a platform with chat, file storage, billing, and analytics"), flag this immediately. Don't spend questions refining details of a project that needs to be decomposed first.
- If the project is too large for a single spec, help the user decompose into sub-projects: what are the independent pieces, how do they relate, what order should they be built? Then brainstorm the first sub-project through the normal design flow. Each sub-project gets its own spec → plan → implementation cycle.
- For appropriately-scoped projects, ask questions one at a time to refine the idea
- Only one question per message - if a topic needs more exploration, break it into multiple questions
- Focus on understanding: purpose, constraints, success criteria

**Interpreting `(choice)` in a user prompt:**

- If the bullet discusses options, make the decision yourself. Pick one of the user's options or choose an unlisted option if you think it fits better. Briefly explain your reasoning.
- If the bullet asks a question without offering options, use the harness's question-asking tool to present options for the user to choose from. Give a brief rationale or trade-off for each option.

**Exploring approaches:**

- Only propose multiple approaches when they'd genuinely lead to different outcomes — different architectures, different trade-offs, different user experiences. If your human partner already told you how they want it built, or there's really only one reasonable way to do it, skip straight to that approach. Presenting fake alternatives just to check a box wastes their time.
- When there are real alternatives, propose 2-3 with trade-offs, present them conversationally, lead with your recommendation, and explain why
- YAGNI ruthlessly - remove unnecessary features from every approach and design

**Optional prototyping**

Name the open decision and what you'd need to see or observe to make it. Build the smallest throwaway artifact that can answer it, in a scratch location outside production source. Choose the lightest tool that can demonstrate it. If comparing variants, make them easy to try side by side or switch between.

- **Functionality or layout.** Use minimal styling and implement only the behavior needed to try the flow or judge the layout.
- **Visual impact or motion.** Make simple mockups with enough fidelity to judge the intended look or effect. Stub unrelated behavior.

Try the variants on the relevant surface and bring the observations and your recommendation back to the design discussion. Resume the usual design approval and planning flow once the decision is made.

Record the chosen behavior, layout, or visual details in the spec, with the prototype as a reference if useful. Mark it as throwaway and state which shortcuts were for exploration. Name the production components and conventions the plan needs to carry forward.

**Presenting the design:**

- Once you believe you understand what you're building, present the whole design in a single message — all sections at once, not doled out one at a time
- Scale each section to its complexity: a few sentences if straightforward, up to 200-300 words if nuanced
- Cover: architecture, components, data flow, error handling, testing
- Ask for approval once, at the end, covering the whole design
- Only walk through it section-by-section, pausing for approval after each, if your human partner explicitly asks for that instead
- Be ready to go back and clarify if something doesn't make sense

## After the Design

**Documentation:**

- Write the validated design (spec) to `.pro-skills/specs/YYYY-MM-DD-<topic>-design.md`
  - (User preferences for spec location override this default)
- Commit the design document to git

**Spec Self-Review:**
After writing the spec document, look at it with fresh eyes:

1. **Placeholder scan:** Any "TBD", "TODO", incomplete sections, or vague requirements? Fix them.
2. **Internal consistency:** Do any sections contradict each other? Does the architecture match the feature descriptions?
3. **Scope check:** Is this focused enough for a single implementation plan, or does it need decomposition?
4. **Ambiguity check:** Could any requirement be interpreted two different ways? If so, pick one and make it explicit.

Fix any issues inline. No need to re-review — just fix and move on.

**Implementation:**

- Your human partner already approved the design content in the previous step — there's no need to ask them to separately review the file you just wrote it to. Once self-review passes, go straight to invoking the writing-plans skill to create the implementation plan.
- Do NOT invoke any other skill. writing-plans is the next step.

## Visual Companion

Whenever something would be hard to explain in words (a website redesign, a mobile design, an app designed from scratch), prefer showing it. Use a served HTML mockup or a tool that suits the current harness. In Codex, preview the served mockup with `@Browser` when available. In Claude Code, Claude Design is another option.
