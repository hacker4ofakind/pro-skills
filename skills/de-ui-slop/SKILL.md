---
name: de-ui-slop
description: Prevent or remove recognizable AI-generated UI patterns when building, redesigning, or reviewing websites, landing pages, dashboards, app screens, and components. Use for visual hierarchy, layout, styling, visible UI copy, responsive behavior, and interaction polish.
---

# De-UI-slop

Apply this skill to the interface in scope. Use the brief and the project's existing design system and conventions. Treat the recurring patterns below as signs to investigate when their use is incidental, repetitive, or unrelated to the product. Follow explicit user requirements.

## Layout and hierarchy

- Remove filler before or after a heading. This includes redundant eyebrows, labels, chips, decorative horizontal rules centered before the heading, and descriptions that repeat what the heading or control already makes clear. Keep semantic heading levels in order.
- Avoid defaulting to bento grids, boxed sections, or rows of interchangeable tiles. Use spacing, headings, and alignment to show relationships. Reserve a distinct container for content that needs one.
- Avoid nesting cards when a simpler grouping works. Inspect each layer on its own. An outer panel and individual item cards can both serve a purpose while a framed wrapper around the items is redundant. Drop that middle frame and keep the layout.
- Use spacing, alignment, and headings to separate sections within a card. Omit horizontal dividers between those sections.
- Use spacing and alignment for simple lists and label-value rows such as technical specifications. Leave those rows unruled when they already scan clearly. Use a table for comparing multiple fields across items. Add dividers only between rows that are otherwise hard to track, and leave the top and bottom edges clear.
- Avoid identical section rhythm, interchangeable compositions, and inconsistent alignment or padding among peers. Make groups visible through proximity and give the main task or message the strongest emphasis.

## Surfaces, type, and icons

- Watch for stock gradient palettes, cream with serif and terracotta by default, neon-on-black chosen to look premium, gradient or shimmering text, ornamental grid backgrounds, blurred blobs, spotlights, glows, and glass over flat fills. Each treatment needs a reason tied to the interface. Check accent saturation, repeated pills, oversized radii, and deep shadows stacked with borders.
- Keep one-sided borders off cards, callouts, and other enclosed surfaces.
- Watch for widely tracked uppercase labels, monospace used as a technical costume, cramped or tiny body text, inconsistent number formats, and too many type sizes or weights competing for attention.
- Use the project's icon library. Drop Unicode or emoji stand-ins, scattered sparkles, identical icon tiles above every feature, decorative status dots, and arrows on every button or link. Reserve badges for status and use them sparingly.

## Actions and states

- Keep actions and destinations real. Avoid placeholder controls, hover effects on inert content, and hover effects that change more than two things. Avoid jumps that move a control while the user is reading or aiming at it.
- Keep links recognizable at rest. Never add, reveal, or draw an underline on link hover, including on an anchor styled as a button. Change the link color or animate an existing icon. Keep any persistent inline text underline and visible keyboard focus.
- Use skeletons for loading data and spinners for running actions. Distinguish first use, filtered-empty, and failure states. Give an actionable next step when one exists.
- Give controls meaningful labels, preserve visible keyboard focus, and make selected, error, and status states recognizable without relying on color alone.
- Check rendered colors in each shipped theme and relevant state against [WCAG 2.2 AA text contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum) and [non-text contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast). Use at least 4.5:1 for normal text and 3:1 for large text and relevant controls and graphical information.
- Keep core journeys usable on phones. A feature that genuinely requires desktop can show “Open on desktop to use this feature.”
- Look at the changed screen at narrow and wide sizes with realistic content and relevant states. Hover a representative link and check lists and spec rows for redundant rules.

## Visible UI copy

- Remove filler claims, vague hype, chatbot residue, and text that could describe any product. Use supported facts. Avoid made-up social proof, metrics, and details presented as real.
- Avoid em dashes and middle dots as separators in authored UI copy. Drop canned contrast slogans, including the “it's not just X, it's Y” and “stop X-ing, start Y-ing” patterns.
- Use “quiet,” “real,” “actual,” and “actually” only when they carry meaning. Avoid closing lines, calls to action, and notes made of two or three short fragments of two to four words each. Avoid the formula “Do X once. Then one Y does Z.”

## References

- Read [visual design](references/visual-design.md) when choosing or changing composition, typography, palette, or depth.
- Read [app screens](references/app-screens.md) for product UI, dashboards, or data-heavy screens.
- Read [landing pages](references/landing-pages.md) for marketing pages.
- Read [mobile](references/mobile.md) for phone and touch behavior.
- Read [motion](references/motion.md) when adding, modifying, or reviewing animation.

## New design systems

When a new interface needs a visual system and the brief leaves it open, offer three starting token sets from `python "<skill-dir>/scripts/generate_design_systems.py"`. The script needs internet access to read the public Google Fonts catalog and Analytics feeds. It prints JSON with eligible Latin font families, OKLCH colors, and CSS radius values. Use `--seed` with an integer to reproduce options while the eligible font pools stay the same.

Use `on-primary` for text on primary fills. Each theme includes `accent-strong` for meaningful graphics and `border` for boundaries that need to be visible. See [visual design](references/visual-design.md) for how to use these tokens.
