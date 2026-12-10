# Mobile

- Look for desktop layouts squeezed into a narrow viewport, clipped text, accidental horizontal scrolling, sticky chrome that eats the screen, and navigation with no mobile trigger. Choose breakpoints where the content needs to reflow. Keep intentionally wide content, such as a comparison table, scrollable within its own area.
- Keep touch targets easy to hit and well spaced. Keep actions available without a hover. Avoid persistent hover effects after taps.
- Check pinned controls against safe areas, browser chrome, and the on-screen keyboard. Let people zoom and avoid undersized inputs that cause automatic zoom. Keep form controls and submit actions reachable with the keyboard open.
- **A sheet scrolls the page behind it or cannot be dismissed without a gesture.** Check reachable content, scroll containment and an explicit close action on a real device.
- **The input opens the wrong keyboard or loses the chance to autofill.** Verify email, numeric and one-time code entry, and make the keyboard action match the task. Recheck after switching apps and at larger system text sizes.
- **A tap leaves a persistent hover state or a tiny icon is the entire hit area.** Test touch feedback, hit-area size and spacing independently of the visible glyph.
- Check that the core journey still works on a phone. Keep a desktop fallback local to the individual feature when it truly cannot fit.
