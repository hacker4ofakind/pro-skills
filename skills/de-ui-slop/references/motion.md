# Motion

- Use motion when it gives feedback, explains where something came from, or directs attention at a meaningful moment. Let frequent actions respond immediately and allow a new input to interrupt an existing transition.
- Watch for decorative pulses, blinking cursors, floating loops, gratuitous overshoot, stacked entrance effects, repeated scroll reveals, count-up effects on static figures, and movement on elements that do nothing. Keep content visible when motion is idle or unavailable.
- Honor reduced-motion preferences. Avoid moving the reading position or hit area during routine use. Specify the properties that need to transition so unrelated UI changes remain predictable.
- **Hover flickers because the hovered control moves out from under the pointer.** Keep the hit area steady and check rapid movement between siblings.
- **A tooltip delay repeats across adjacent controls or a popover appears to open from the wrong place.** Check repeated hover and keyboard use, and confirm the popover visually relates to its trigger.
- **The next input queues behind an animation or a theme switch animates unrelated surfaces.** Check rapid repeat, reversal and keyboard navigation. Preserve immediate interaction and meaningful feedback with reduced motion enabled.
