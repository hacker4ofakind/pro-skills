# Motion

- Use motion when it gives feedback, explains where something came from, or directs attention at a meaningful moment. Let frequent actions respond immediately and allow a new input to interrupt an existing transition.
- Watch for decorative pulses, blinking cursors, floating loops, gratuitous overshoot, stacked entrance effects, repeated scroll reveals, count-up effects on static figures, and movement on elements that do nothing. Keep content visible when motion is idle or unavailable.
- Honor reduced-motion preferences. Avoid moving the reading position or hit area during routine use. Specify the properties that need to transition so unrelated UI changes remain predictable.
- **Hover flickers because the hovered control moves out from under the pointer.** Keep the hit area steady and check rapid movement between siblings.
- **A tooltip delay repeats across adjacent controls or a popover appears to open from the wrong place.** Check repeated hover and keyboard use, and confirm the popover visually relates to its trigger.
- **The next input queues behind an animation or a theme switch animates unrelated surfaces.** Check rapid repeat, reversal and keyboard navigation. Preserve immediate interaction and meaningful feedback with reduced motion enabled.

## Follow the viewer’s eye

- For a significant transition, identify the focus before, during and after. Keep a useful anchor in place or show the path between targets. Check for arbitrary scattering, abrupt preview swaps, flickering depth changes and motion that forces the eye to search again.
- Judge the whole sequence. Inspect entry, handoff, rest, exit and reversal at normal speed. When timing is unclear, compare a short recording or successive frames. Try crossing sibling targets quickly, scrolling slowly and quickly, opening then immediately closing, and returning from detail. Verify the destination, focus and scroll position.
- A coordinated response can involve several properties. Check whether each change supports the same cue, the target remains stable and secondary detail settles promptly. Watch for unrelated parts competing, sharp cuts inside otherwise fluid interactions, uniform staggering and long waits before content becomes usable.
- Preserve the meaning when a pointer, audio, animation or heavy asset is unavailable. Keep destinations discoverable without a cursor label. Check contrast against changing media, a usable fallback during slow loads and a clear way out of immersive navigation. Avoid forcing an intro on repeat visits.
