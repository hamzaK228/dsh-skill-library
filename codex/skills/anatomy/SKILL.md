---
name: anatomy
description: "Create an interactive isometric SVG explanation with Anatomy when the user asks for a physical or technical explainer."
disable-model-invocation: true
---

# Anatomy

Use when the user wants an isometric technical illustration. Establish the mechanism and facts the picture should explain. Use the user's dimensions where known. Label assumptions clearly, and keep units consistent. All labels, controls and moving parts should derive from one model. Use a generic or nonfunctional representation if a precise design would enable construction or use of a weapon.

Use [the renderer](kit/iso-kit.mjs) and [the dial example](examples/dial-indicator/build.mjs) for a 2D build. Copy the example, `kit/iso-kit.mjs`, `kit/iso.css` and `scripts/inline-kit.mjs` into a local work directory with the same relative structure. Build from that copy with `node examples/dial-indicator/build.mjs` and, if useful, repeat with `--light`. It writes HTML next to the copied example. Replace the example content and geometry with an original model. This subset needs Node but uses no package installs for the dial build.

Draw static faces in depth order and give moving parts stable depth slots. Use a local preview to check mid-motion occlusion, contrast, clipping, keyboard controls, touch, and reduced-motion behavior. Provide a static view of the mechanism for users who cannot use motion or script. For optional WebGL, React integration or other upstream checks, consult the pinned repository and use a separately prepared runtime.

[Source notice](SOURCE-NOTICE.md)
