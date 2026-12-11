---
name: starting-projects
description: Use when starting a new software project and choosing its initial architecture, stack, CI, and v1 scope. Guides the work from brainstorming and any graphical mockup through one staged v1 spec and a reviewed first-stage plan.
---

# Starting Projects

Use the most capable planning model available. Load `pro-skills:brainstorming` and `pro-skills:working-standards` if they are not already loaded. Follow brainstorming for the design discussion and apply the project-specific requirements below.

## Evaluate the Architecture

- Bring your engineering knowledge to the decision. You may know more about the available technologies and their trade-offs than your human partner, who knows the project's goals and constraints. Treat technologies they suggest as candidates unless they make them requirements. Challenge a weak choice with evidence and recommend a better one when it exists. For every viable approach you seriously considered, explain what it gains, what it costs, and why your recommendation fits this project. Record the decisions and their rationale in the spec.
- Find where operations will actually run before choosing a language, framework, or dependency. For example, if only the server-side TypeScript code in a frontend framework accesses the database, evaluate Drizzle for that code. A separate Rust service is no reason to adopt Diesel for data access it never performs.
- If the project itself uses AI models, research in depth which current models best fit its tasks and constraints using the internet. For self-hosted AI, assess the models against the intended hardware, primarily referring to HuggingFace. Do not rely on your memory; AI progress is advancing rapidly. Even a 3-month difference can impact the perforance of the project's AI features. If the user has not supplied the hardware details, ask what they plan to run it on, starting with the most important factors such as GPU and available VRAM.
- Verify consequential assumptions in current primary docs for the versions you plan to use. Check the interfaces and features the design depends on, including compatibility, auth, migrations, deployment, and operating limits where relevant. Use the available documentation tools and run a small probe when a consequential answer remains uncertain. Record sources and unresolved assumptions that affect the design.
- Look for existing libraries or open-source projects before designing a replacement. Prefer a close fit and build the missing pieces. For example, evaluate adapting Nextcloud for a personal cloud drive. Check whether extension, theming, or a frontend replacement can deliver the desired experience, and account for licensing and the cost of maintaining upstream updates before choosing a fork.
- Start with the latest stable releases of the libraries and open-source projects you choose. Verify versions against official release sources and check current docs and release notes for breaking changes that affect the design or setup. Do not rely on pretraining memory for versions or APIs.
- Keep data access private by default, with the application server enforcing user authorization and holding database credentials. Exclude Supabase and Firebase from new-project shortlists. Avoid relying on custom policies for direct client access to the data store as the primary security boundary. Favor PostgreSQL with an ORM suited to the server runtime, such as Drizzle for TypeScript, or PocketBase where it fits. PostgreSQL supports optional RLS. PocketBase collection API rules start locked to superusers, and opening them to ordinary clients requires explicit access rules. Keep unneeded endpoints locked and test denied access as well as allowed access.
- Design boundaries for foreseeable changes so later stages can extend the foundation through local changes. Define ownership and contracts where they matter, such as authentication, data access, and migrations. Let concrete project needs determine where an abstraction pays for itself.

## Put CI in Stage 1

Set up CI in the remote repository regardless of its visibility or plan. Put the workflows and runnable checks in place with the first code commit. The first stage must include a working end-to-end smoke test through the project's normal entry point. Document the CI policy, check commands, and feature coverage requirement in `CONTRIBUTING.md` and link to it from the agent instructions so these carry forward to later stages and versions.

- Run typecheck, unit tests, lint, and a production build on code-bearing pushes and pull requests. Run end-to-end tests on pull request creation and updates, and nightly. Exercise backend services through real API calls and graphical frontends through Playwright or an equivalent. Use the normal public entry point for other project types. Add automated end-to-end coverage for every documented feature in the same change that builds it.
- Skip test and build jobs on docs-only pushes and pull requests. Keep build inputs, tests, configuration, and CI changes eligible for checks. Where a PR check is required, have it report success on a confirmed docs-only change and fail if any required job fails, is cancelled, or unexpectedly skips. On GitHub, skipping the whole required workflow with a path filter can leave its check pending.
- Confirm the remote's visibility and the repository owner's plan before configuring it. Treat an intent to monetize as a signal to plan for a private repo unless the user describes an open-source model, such as charging for hosting.
- For a **private repo on GitHub Free**, run the same checks locally before pushing code, fix failures, and rerun until they pass to conserve the hosted allowance. Keep remote CI enabled. Document this pre-push routine with the other CI checks.
- For a **public GitHub repo or a private repo covered by an eligible paid GitHub plan** held by the user or owning organization, protect the default branch. Require pull requests and passing checks, including end-to-end, before merging. Verify the protection once the required check names are available.

## Set Up Turborepo in Stage 1

If the v1 architecture has more than one app component, set up a working Turborepo monorepo with CI in the first code commit. Put each component under `apps/`, such as `apps/web` for the frontend and `apps/backend` for the API, database schema, and migrations. Put shared libraries and configuration under `packages/` as needed.

- Use npm workspaces or an equivalent supported workspace manager. Pin the package manager at the root, commit one root lockfile, and declare workspace dependencies in each package's manifest.
- Configure the root `turbo.json` with task dependencies and the actual build outputs for each app and package. Include any build-affecting files and environment variables in the cache inputs. Disable caching for tasks with side effects, such as applying database migrations.
- Run the same Turbo build and check tasks locally and in CI. Reuse build artifacts across CI runs with a persisted or remote cache. Include cache verification in the Stage 1 acceptance criteria. Confirm that an unchanged build restores its outputs and a changed build input invalidates the affected task.

## Structure the Starting Docs

Include the initial docs in the Stage 1 plan. Give each section a reason to exist: it should answer a reader's question or help them take their next step. Use the structure below for public projects. When the project is private, scale the polish and depth to the people who will actually use it. Create the agent instructions during setup without waiting for a separate request.

- **`README.md`** helps a newcomer decide whether the project is for them and get it working. Open with a custom header containing the project name, its icon or logo, and a few badges that matter, such as supported platforms or GitHub stars. Skip the bare Markdown `# Project Title`. Explain what the project does in concrete terms, then give the shortest working quickstart with its essential prerequisites. Explain why someone would choose this project and include its motivation, background, or philosophy where they help. Put any essential implementation context after the introduction and quickstart. Link to longer user guides or `CONTRIBUTING.md` where relevant. Leave out stage histories, exhaustive feature inventories, and prose that mirrors the code and goes stale with routine changes. Use plain language, bold sparingly, use HTML where it makes the presentation clearer, and avoid en and em dashes.
- **`CLAUDE.md` or `AGENTS.md`** gives agents a compact map of the repository directories and what they contain. Keep only durable, shared instructions that agents need in every session and cannot infer from the code or existing docs. Each session pays for this context, so omit prose copies of the implementation. Put task-specific guidance in a separate doc and link to it from the agent instructions. Keep personal preferences in local project memory. As Claude Code, create `CLAUDE.md` and an `AGENTS.md` containing exactly one line, `CLAUDE.md`. As any other agent, use `AGENTS.md` and ignore `CLAUDE.md`.
- **`CONTRIBUTING.md`** is a lean guide for people working on the repo. Use it for rules shared by humans and agents, development setup, standard commands including how to run tests, and how maintainers want changes submitted and reviewed. Put enforceable agent workflows in repo-local skills under `.claude/skills/` or `.agents/skills/` as appropriate, and link to them from `CONTRIBUTING.md`. Keep the instructions in one place and link to them where another reader needs them.

## Approve the Design and Write the v1 Spec

For a graphical frontend, create scratch mockups before writing the spec. Use `pro-skills:de-ui-slop` and the tool for the current harness:

| Harness | Mockup tool |
| --- | --- |
| Claude | Claude Design |
| Codex | React + Vite |
| Clots | Clapboards |

Include mobile support in the v1 mockups and spec. Follow `pro-skills:de-ui-slop` to make the essential workflows usable in a layout that reflows on phones. Full desktop feature parity is optional. Hide individual features that are too complex to use on mobile and provide a clear desktop fallback where needed. This is not to be skipped for v1.

Iterate the mockups with your human partner until they approve the design. Keep the approved artifact as a visual reference and carry its decisions into the spec. For a headless project, get approval of the design through brainstorming.

Use design approval to settle the scope of v1. Choose the few essential workflows that define the project and specify what a polished result means for each. Defer extra features to later versions. Capture approval for the independent review of the spec and first-stage plan during the design discussion.

Write one spec for all of v1 in the usual brainstorming location. Give it the space needed for a project-wide overview followed by detailed stage sections. Include the intended end result, scope, architecture and decision rationale, cross-stage contracts, testing and CI, and the approved visual reference when applicable. Define each stage's outcome, boundaries, dependencies, and testable acceptance criteria. Use at most eight stages. Each stage should deliver a working, verifiable increment and contain enough detail for its own implementation plan. Self-review the entire spec for consistency and check that the stages together deliver the stated v1.

## Plan and Stress-Test Stage 1

Invoke `pro-skills:writing-plans` for stage 1 only. Give it the v1 spec path and the heading for stage 1. Later stages get their own plans when reached and use the same spec.

Before handing off for implementation, use `pro-skills:stress-testing-plans` with the full v1 spec and the stage 1 plan. Ask reviewers to test assumptions across the whole spec, including whether the architecture and stage dependencies hold up, and check the stage 1 plan against its acceptance criteria. If reviewer runs were already approved, proceed. Otherwise, obtain approval before dispatch and defer the implementation handoff until the review is complete. Resolve supported findings in the spec and plan where they apply, bring material design changes back to your human partner, and use the normal writing-plans execution handoff.
