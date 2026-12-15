# Recovery · three lighting pipelines on the same intercom

<!-- framewright-accounting: {"kind":"executed_trial","case_id":"recovery-lighting-20261213","tool_ids":["three-js","metal-compute","blender"]} -->

13 December 2026. One study. [Published review](https://youtu.be/BaEAvh-BLqQ) · [Production record](../productions/recovery-render.md). Start with the [matched shader control](cpp-three-20261213.md). Here the room is fixed and the rendering algorithms vary.

Export the evaluated Recovery set (37,612 triangles), five materials, lights and 48 camera poses. Keep the 36 mm sensor and 960 × 540 source raster. Two 24-pose moves use 22–26 mm and 33–36 mm lenses. Use a cool 68 W key, warm 58 W edge and rear 145 W source. Check the speaker and the rim at pose 36.

| Path | Configuration | Observed median after first frame |
|---|---|---|
| Three.js r187 | WebGL 2, four-sample AA, static 1024 cube shadows, point lights and ambient fill | 4.1 ms for browser draw through one-pixel readback |
| Metal Compute on M4 | Objective-C++ host, triangle acceleration structure, one secondary ray per sample, radius 0.18 m, no denoise | 23.4 ms at 8 samples and 483.3 ms at 128, GPU commands only |
| Blender 5.3 Cycles | Six CPU threads, ten samples, four bounces maximum, 0.18 m radius, denoising | 4.49 s including render and PNG write |

These timers cover different work under concurrent load. Do not divide them to claim a speedup. Nominal light power and positions match. The surface models, world illumination, sampling strategies and light integration differ. The browser has a crisp shadow and weak spill. For camera blocking use Three.js. For custom light transport use Metal and budget for noise control. For this close-up prefer Cycles provisionally and inspect grille softness in motion.

At pose 36 subtract a 9 × 9 Gaussian blur (sigma 2) from the 8-bit grayscale patch x 395–539, y 201–251. Residual standard deviation fell from 14.88 to 4.86 in Metal. Cycles with denoising off and on measured 12.58 and 0.44 respectively. This local high-frequency measure also responds to detail. It is not a fidelity score.

First implementation replies in one GPT-6.3 Astra Codex session used 1,104 output tokens for Three.js, 1,272 for Blender including shared setup and mesh export, and 972 + 1,074 for the Metal host and shader. This excludes input, planning, later changes, tests, and editing. Existing assets and reusable code make this a workflow observation only. The test did not use CUDA.
