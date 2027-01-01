---
name: de-ui-slop
description: Prevent or remove recognizable AI-generated UI patterns when building, redesigning, or reviewing websites, landing pages, dashboards, app screens, and components. Use for visual hierarchy, layout, styling, visible UI copy, responsive behavior, and interaction polish.
---

# De-UI-slop

Apply this skill to the interface in scope. Use the brief and the project's existing design system and conventions. Treat the recurring patterns below as signs to investigate when their use is incidental, repetitive, or unrelated to the product. Follow explicit user requirements.

Always read and apply [shared visual principles](references/visual-principles.md) for layout, hierarchy, surfaces, typography, icons and visible copy.

## Actions and states

- Keep actions and destinations real. Avoid placeholder controls and false click cues on inert content. Coordinate hover changes around one legible response. Avoid jumps that move a control while the user is reading or aiming at it.
- Keep links recognizable at rest. Avoid adding an underline on hover, including on button-like links. Prefer a color change or movement of an existing icon. Preserve persistent inline underlines and keyboard focus. A custom display link can transform its existing stroke if its label, target and affordance stay clear throughout.
- Use skeletons for loading data and spinners for running actions. Distinguish first use, filtered-empty, and failure states. Give an actionable next step when one exists.
- Give controls meaningful labels, preserve visible keyboard focus, and make selected, error, and status states recognizable without relying on color alone.
- Check rendered colors in each shipped theme and relevant state against [WCAG 2.2 AA text contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum) and [non-text contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast). Use at least 4.5:1 for normal text and 3:1 for large text and relevant controls and graphical information.
- Keep core journeys usable on phones. A feature that genuinely requires desktop can show “Open on desktop to use this feature.”
- Look at the changed screen at narrow and wide sizes with realistic content and relevant states. Hover a representative link and check lists and spec rows for redundant rules.

## References

- Read [visual design](references/visual-design.md) when choosing or changing composition, typography, palette, or depth.
- Read [user flows](references/user-flows.md) when designing or reviewing a journey, form, navigation change or action with feedback. During plan review trace likely behavior from the artifacts and identify checks that require a running UI.
- Read [app screens](references/app-screens.md) for product UI, dashboards, or data-heavy screens.
- Read [landing pages](references/landing-pages.md) for marketing pages.
- Read [mobile](references/mobile.md) for phone and touch behavior.
- Read [motion](references/motion.md) when adding, modifying, or reviewing animation.

## Design judgment

Ground visual decisions in the task, audience, content and existing identity. When a reference is provided, identify what the viewer notices or learns, what carries attention to the next state, and what breaks if the effect is removed. Compare a simpler treatment. Keep the one that best serves the brief. Familiarity, novelty and the number of animations are weak evidence on their own.

## New design systems

When a new interface needs a visual system and the brief leaves it open, offer three starting token sets from `python "<skill-dir>/scripts/generate_design_systems.py"`. The script needs internet access to read the public Google Fonts catalog and Analytics feeds. It prints JSON with eligible Latin font families, OKLCH colors, and CSS radius values. Use `--seed` with an integer to reproduce options while the eligible font pools stay the same.

Use `on-primary` for text on primary fills. Each theme includes `accent-strong` for meaningful graphics and `border` for boundaries that need to be visible. See [visual design](references/visual-design.md) for how to use these tokens.
