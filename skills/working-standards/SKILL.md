---
name: working-standards
description: Apply shared standards when planning or implementing software, changing dependencies, maintaining agent memory, or deciding whether to delegate work or isolate a checkout.
---

# Working Standards

## Sessions and checkouts

- Only spawn subagents for an approved `pro-skills:stress-testing-plans` review or when the user explicitly permits subagents. Full sessions give the user a prompt box and control over model, effort, and permissions. Use the current session for ordinary work, including searches and self-review. If a workflow calls for a full session, keep it a full session even if launching it is blocked.
- Work in the current checkout by default, including when it is already a linked worktree. Naming a branch alone gives no instruction to create a worktree. Use a separate checkout when the user, project instructions, or an agreed workflow calls for isolation.

## Dependencies

- Let the project's configured package manager and version regenerate its lockfiles, including `package-lock.json`, `pnpm-lock.yaml`, and `Cargo.lock`. Never hand-edit lockfiles or change them with text filters.
- Update only the requested packages. Avoid broad `pnpm update`, `npm update`, or equivalent commands. Check the resulting manifest and lockfile diff for unrelated upgrades, and verify the updated versions' peer requirements. For example, check the required `react-is` version when bumping Recharts. Ask before changing an additional direct dependency for compatibility.

## Memory

- Delete obsolete or redundant memory files and remove their index entries. A note that merely repeats a skill, project instructions, or an obvious fact can go. If it contains a durable project-specific exception, keep only that exception and keep the index accurate.
- When queued work ships, delete the queue entry and its index entry if it had its own file. If a file contains other pending items, remove only the completed item and update the index if needed. Keep implementation history in the project's normal records. Save a durable, non-obvious fact separately only if it will guide future work.

## Documentation sync

Before committing a standalone change or finalizing a larger workflow, review the final implementation diff and inspect the relevant material in each category below. Update anything the change makes inaccurate or incomplete. Apply this check to fixes and tweaks as well as features.

- README files and relevant material under `docs/`.
- Applicable `AGENTS.md` and `CLAUDE.md`. Follow references to the file that owns the guidance and check that the references still resolve.
- Project memory and its index. Apply the Memory rules above to stale facts, superseded decisions, completed work, and durable new facts. Handle local memory through the harness's normal permissions.
- Examples, sample configuration, API and CLI references, migration and deployment instructions, and release notes the project maintains.
- Screenshots, diagrams, and retained design artifacts used as references, including Claude Design, Clots Clapboards, and HTML mockups. Update affected artifacts or mark them superseded.

Include affected tracked updates in the implementation commit for a standalone change or in the docs commit when the workflow calls for one. In the completion report, briefly name what changed or state that the check found no affected material. Flag affected material you could not verify or update.

## Implementation

- Use the smallest scratch prototype that answers the open question. Carry its approved behavior and design into production using the project's existing components, conventions, and the idioms of its installed stack. Inspect nearby code and project guidance before choosing an implementation. Prefer shared components and framework primitives over recreating their behavior locally.
- For concrete implementation examples in Rust, Next.js, SvelteKit, Go, and Python, read the matching section of [Stack examples](references/stack-examples.md).
