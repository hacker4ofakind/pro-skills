# pro-skills

A small set of skills for Claude Code and Codex that take a big change from idea to verified result: brainstorm, spec, plan, stress-test the plan, execute, verify.

## Skills

| Skill | Use it when |
| --- | --- |
| `working-standards` | Shared rules for delegation, checkout setup and cleanup, dependency updates, memory cleanup, CodeRabbit-Plus reviews, finding scope with or without staging, documentation and test sync, and idiomatic production code. |
| `starting-projects` | You are starting a software project. Guides architecture decisions, initial project docs, day-one CI and Turborepo for multi-component apps, graphical mockups, a staged v1 spec, and review of the first implementation plan. |
| `brainstorming` | Before creative work: new features, components, or behavior changes. Explores intent and design, with optional scratch prototypes for open decisions. Skipped for small fixes when you say to work directly on master/main. |
| `writing-plans` | You have a spec for a multi-step task. Produces a decision-focused plan with a manual verification checklist. |
| `stress-testing-plans` | After a plan is saved. Two fresh reviewers check design and maintainability plus correctness and reliability. Security joins for trust-boundary changes and UI/UX joins for graphical changes. Runs without asking in premium mode, with the reviewers the plan needs. |
| `executing-plans` | You have a written spec and plan ready to hand to a fresh orchestrator session. After the build it invites polish and runs clean-context manual checks alongside PR review. It budgets two manual rounds per stage and two reviews per PR, with focused retests covering fixes and polish. Checks include exploration and real backends in isolated non-production environments. GUI previews include screenshot links and live interaction notes. One review fixer role handles both CodeRabbit-Plus findings and human polish feedback. |
| `session-handoff` | You want a pasteable prompt for a fresh session or orchestrator. Sizes the handoff to the work left and explains how to resume, including how to check work still in flight. |
| `eval-skill` | You want to see whether a skill changes agent behavior on a realistic task. Runs a matched comparison and scores the results against observable criteria. |
| `de-ui-slop` | You want to avoid recognizable AI-generated UI patterns or generate three starting design systems. |
| [`directing-and-editing-videos`](skills/directing-and-editing-videos/SKILL.md) | Direct a launch film, edit a Reel, storyboard a concept or revise a cut. Production requires FFmpeg with ffprobe. Substantial motion graphics get a combined storyboard, animatic and music approval. An optional pre-production critique covers all drafts together. A fresh final critic assesses the film before seeing the board. |

Say "premium mode" when you start brainstorming to spend more usage on quality. The plan gets stress-tested without an offer, and every Claude Code execution session runs on Opus 5.6 at low effort. Codex sessions and reviewers run on GPT-6.3-Astra.

`stress-testing-plans` ships [reviewer briefs](skills/stress-testing-plans/SKILL.md#step-2-dispatch-applicable-reviewers-at-once) for both harnesses. Claude Code dispatches the plugin agent types in [`agents/`](agents). Codex dispatches fresh subagents with the same briefs and needs no separate reviewer installation. The UI/UX reviewer uses the shared [user flow checks](skills/de-ui-slop/references/user-flows.md) and relevant visual and motion guidance in [`de-ui-slop`](skills/de-ui-slop/SKILL.md).

Pro Skills workflows that use these standards reference `working-standards` directly. To apply them to other work without repeating the rules in prompts, add the following line to `CLAUDE.md` for Claude Code or `AGENTS.md` for Codex. Use your user-level instructions to cover all projects or your project instructions to cover one.

> Load `pro-skills:working-standards` before planning or implementing software, changing dependencies, maintaining agent memory, delegating work, or creating or cleaning up a worktree.

## Install

### Claude Code

Add this repo as a marketplace, then install the plugin:

```
/plugin marketplace add hacker4ofakind/pro-skills
/plugin install pro-skills@pro-skills-dev
```

For local development, point the marketplace at your checkout instead:

```
/plugin marketplace add /path/to/pro-skills
```

### Codex

From the root of this checkout, run these commands to register the marketplace and install Pro Skills.

```sh
codex plugin marketplace add .
codex plugin add pro-skills@pro-skills-dev
```

If the Codex desktop app is open, restart it after installation.

Invoke a skill with a mention such as `$pro-skills:executing-plans`. Execution and parallel fixes use [separate Codex chats](skills/working-standards/references/codex-worker-chats.md) so the orchestrator can launch workers, wait for their reports and send the next brief. Plan stress-testing uses clean subagents. The [local review watcher](skills/working-standards/references/codex-review-watcher.md) uses `gh` to watch for CodeRabbit Plus reviews and queues a wake-up to the waiting chat when its Codex daemon supports it.

## Where files go

Skills write specs and plans into the project you're working in, under `.pro-skills/specs/` and `.pro-skills/plans/`.

## License

MIT, see [LICENSE](LICENSE).
