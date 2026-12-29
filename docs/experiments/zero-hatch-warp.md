# WARP-CPU-01 · Dust at the market gate
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["nvidia-warp","blender"],"case_id":"zero-hatch-warp"} -->

29 December 2026. [NVIDIA Warp](https://github.com/NVIDIA/warp) · [Original gate study](bloodshot-doors.md).

A common compositor rebuilt five layers from the ZERO gate study. Two independent CPU implementations advanced 2,400 particles from seed 42 over 72 frames at 24 fps. Each used the same initial conditions, staggered emission, drag, gravity and damped floor bounce. A shared mask follows the opening. This is a stylized screen-space effect.

| Solver | First call (ms) | Three warm calls (ms) | Median warm (ms) |
| --- | ---: | --- | ---: |
| Warp 1.20.1 CPU | 3234.721 | 1.274, 1.712, 1.291 | 1.291 |
| Blender 5.3.0 Python mathutils loop | 72.039 | 70.422, 70.684, 71.206 | 70.684 |

Warp compilation took 3219.58 ms within the first call. Both timings include array handling and exclude host launch, compositing and encoding. The Python reference is a simple loop, with no native physics solver, Geometry Nodes or GPU in the comparison. The largest XY displacement between outputs was 0.0001220703125 pixels. The two H.264 files matched byte for byte.

Retain the warm kernel for repeated variations on grit or condensation near thresholds. Use a simple precomputed pass for one short insert. Keep the particles below the subjects’ faces and review the stroller at half travel. No blanket performance conclusion. The owner accepted the [comparison film](../productions/zero-gui-warp.md). No separate dust preference was recorded.

## How much of the isolated pass survives downscaling?

Before encoding, area-resize each isolated dust frame to 390 × 219. Count frames with at least ten pixels whose red channel reaches 16 on an 8-bit scale. At 1280 × 720, 62 of 72 frames cleared the threshold. At the smaller size, 55 did. The same absolute pixel count is a stricter area requirement at lower resolution. This checks signal survival only. It cannot establish what viewers saw. Keep the wide shot for context and show the isolated close-up during the explanation.
