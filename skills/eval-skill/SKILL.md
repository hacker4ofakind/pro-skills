---
name: eval-skill
description: Use when asked to evaluate whether an agent skill improves behavior or to compare two versions of a skill on a realistic task.
---

# Evaluate a Skill

As the evaluator, load `pro-skills:working-standards` before setting up the comparison. On Codex, use its **Codex worker chats** reference when launching the full test sessions. Keep the test sessions' instructions matched as described below.

1. Pick a realistic user request and define a few observable success criteria before running it.
2. Run the same request in fresh, isolated sessions with equivalent starting artifacts. Keep the model, effort, tools, and other instructions fixed. Change only the skill's presence or version. Give each session the ordinary task prompt and keep the comparison and criteria out of it. For a discovery check, let the candidate find the skill through its normal trigger.
3. Score the actual outputs and available tool evidence against the same criteria, with variant labels hidden during scoring where practical. If a difference could be run-to-run noise, repeat the comparison before drawing a firm conclusion, but stop and ask the user whether to do so beforehand. Do not immediately repeat the comparison without asking, as the user may get surprised by how much of their usage gets drawn.
4. Report what changed, the evidence, and any limits of the comparison. If a matched run was unavailable, say what differed and what that leaves unresolved.
