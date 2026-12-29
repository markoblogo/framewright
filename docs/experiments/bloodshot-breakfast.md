# Does a sevenfold speedup survive higher sampling?
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["bloodshot", "blender"], "case_id": "bloodshot-breakfast"} -->

28 December 2026 · [Film](../productions/bloodshot-squad.md) · [Bloodshot source](https://github.com/anomalyco/bloodshot/tree/7f54693729d23112d949bbf793a5e8ee5e88b43f) · [Blender](https://www.blender.org/) 5.3.0

A 68 mm cup slide uses 16 meshes, a 52 mm lens and three rectangular lights. Each renderer produced 48 frames at 960 × 540 and 24 fps on an Apple M4. Both used three bounces and native noise reduction. The first warm run at 12 samples per pixel took 9.995 s for Bloodshot and 69.998 s for Blender Cycles.

An earlier one-frame probe suggested that 96 samples reduced grain. We extended it to the full move and repeated both controls. In execution order the new times were 67.94 s for Bloodshot at 96, 9.49 s for Bloodshot at 12 and 89.49 s for Cycles at 12. Timers include startup, PNG writes and exit, excluding builds and first shader compilation. Cycles logged its final frame around 77 seconds on the repeat. Process time and the renderer’s internal clock differ.

For each decoded grayscale frame we cropped x 54–153 and y 415–505, subtracted a 5 × 5 Gaussian blur with sigma 1 and averaged the per-frame standard deviations. The residual fell from 0.868 to 0.437 for Bloodshot. Cycles measured 0.401. The measure includes texture. The close-up showed less grain at 96. This does not establish perceptual equality.

Use Bloodshot for quick scripted variations and Blender for interactive adjustment. In the isolated shot the cup slides without a hand. Starting on frame 24 removes that distraction.

One machine and one full repeat per setting. Native shading, denoising and tone mapping differ. No timed artist labour or audience result.
