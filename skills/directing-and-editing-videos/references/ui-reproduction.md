# Filming interfaces

Choose per shot. Favor cinematic treatment for promotion and faithful reproduction for explicit demonstrations. Preserve product identity, truthful behavior and approved copy in both. Use safe demo data and mask private details.

## Build from the real design

Inspect the running product and source where available. Use Playwright when helpful to collect reference states, computed styles, dimensions, breakpoints and interaction sequences. Include focus, hover, loading and success states that explain the action.

1. Reuse isolated presentation components, fonts, icons, CSS and tokens. Supply deterministic fixtures. Drive state from composition time, isolating network calls, wall clocks and randomness without changing production behavior.
2. Where coupling or creative control warrants it, rebuild the visible layers as an animated mockup. Match real geometry, line wraps, font weights, spacing, radii, shadows and interaction order. Keep text, pointer and moving controls independently editable. For promotional shots simplify peripheral chrome and enlarge the focal action.
3. Capture the running app when actual interaction is the strongest proof or rebuilding it adds little. Prepare repeatable state and explicit capture dimensions. System video capture, browser recording and device-scale screenshots can yield different pixel sizes. For controlled frame sequences advance the scene clock per frame where supported.

Mix methods by matching the outgoing and incoming composition at a stable state. Hand off reference states and approved deviations to independent review.

## Budget detail for the closest view

Distinguish layout width in CSS pixels from raster width. Changing the viewport can move breakpoints. Increasing device density can preserve layout while adding detail to scalable elements. Specify recorder dimensions separately. Raster images, video and fixed-resolution canvases still need adequate source pixels.

For a full-frame raster, multiply delivery dimensions by maximum linear zoom. A 2× push into a 3840 × 2160 master needs 7680 × 4320 source detail to avoid enlargement. Prefer a high-density crop or redraw at final magnification over capturing an enormous desktop. Keep vector text and borders live through the closest shot. Avoid scaling a flattened low-resolution preview into the master.
