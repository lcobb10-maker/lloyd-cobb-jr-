# Path & Proof — Spatial navigation engineering

![Original spatial-state engineering diagram with 29 recorded local browser checks](evidence.svg)

**Playable clean-room sample · CPU raycast · original fictional layout**

An interactive environment should not confuse a changed menu with actual movement. This sample models three fictional gallery rooms using one grid as the source of truth for rendering, collision, room membership and the live minimap.

### Try the exhibit

1. Download this folder or clone the repository.
2. Open [index.html](index.html) in a modern desktop or mobile browser. No build step, external assets or services.
3. Use **Forward**, **Back**, **Turn left/right** or the keyboard arrows/WASD. Walk through the openings; select an illuminated diamond on the canvas or use **Inspect**.
4. Continue to the boundary to see motion rejected, then reset.

[Read the implementation](navigation.js) · [Recorded browser qualification](browser-receipt.json)

### Engineering decisions

| Requirement | Implementation | Recorded qualification |
|---|---|---|
| Room location changes only with actual traversal | Shared grid and position-derived room membership | Arrival → Workshop → Review |
| Movement cannot cross a solid boundary | Endpoint checks for the bounded 0.5-unit steps, checking the footprint at the destination | Boundary motion rejected; coordinate retained |
| An exhibit must be visible in the current view | Perspective projection, distance limit and line-of-sight check; canvas pointer conversion | Signal, Form and Proof selected; actual canvas tap exercised |
| Navigation should remain approachable | Keyboard and touch-friendly buttons, responsive layout, minimap | Desktop mouse/keyboard and emulated mobile touch |
| Recover a known starting state | Reset position, rotation and selection | Starting room and selection restored |

The first browser run found an initial target framing/inspection issue. The next found a keyboard event ignored when a button had focus. Both were corrected; the final visual pass removed unsupported glyphs and overlapping distant labels. The final CPU Chrome run passed **29/29** recorded checks, including the responsive layouts, changed camera pixels, no runtime exceptions and no HTTP(S) page requests. The elapsed test run is not a frame-time or game-performance benchmark.

### Scope and limitations

This original AI-assisted sample is a **2.5D canvas raycast prototype**, not a photorealistic reconstruction, native 3D physics engine, real business interior, or production service. Browser emulation is not a physical-device test. The illustrated grid above is an explanatory vector, not a generated or actual game screenshot. Recorded qualification is bounded to the published source and browser checks; it is not a claim of independent review or authorship of a proprietary system.

A full application would need actual room geometry, richer materials, accessibility beyond keyboard controls, swept geometry collision, continuous movement, and independent visual/mobile qualification before release.
