# Facade tracking with Blender Anything

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["blender-anything"],"case_id":"line-blender-anything"} -->

[Blender Anything](https://github.com/TiElixir/blender-anything) 04adc9f, Blender 5.3.0. Does solving a camera improve a facade insert over chaining planar homographies? No measured scale. No production edit changed.

Use frames.py at 8 Hz on stock 40 and 15. The seated shot has moving heads across the window area. Retain for lighting only. On the bridge, restrict SIFT matches to the upper 228 rows to avoid crossing actors. Use track.py and solve.py to initialize a vertical plane and relative motion. Run solve_scene.py scene.json solution.json. Place the sign via evalcam.py, render sign.py with kit.add_cameras, remap radial distortion and soften in comp.py. Review 37 frames from the opening at 24 fps. Kit uses 30 fps internally, so camera key spacing is adjusted to three frames at 24 fps.

36 fitted tracks across 13 samples. Eight withheld tracks with 61 later observations. Project the first observation onto the wall and compare subsequent positions against chained homographies on the same fit tracks. Median / p90 in pixels at 1254 × 720 were 0.88 / 1.99 versus 0.97 / 2.22. Shared motion filtering and initialization. These are point residuals on sampled frames, not measured error of the rendered sign. 27 fitted points have large spatial uncertainty. Keep planar tracking for simple labels. Use Blender when editable depth, brackets or changing surfaces matter. Validate scale independently before any metric use.

## Depth and foreground follow-up

Reused the same 13 camera samples for a suspended truss with two scanner pods. At frame 37 the sign centre projected about 330 pixels farther left than a point on the facade aligned at frame one. This describes the chosen virtual depth. Physical distances remain unknown.

Lowering the pods increased total overlap from 20,297 to 41,934 pixel samples across 37 frames, counting intersections of rendered alpha above 0.5 and RVM foreground above 0.5 before feathering. Both runners pass in front. The matte misses legs behind the rail, so retain the overhead placement. The result supports a short insert. Longer takes and full-body occlusion need separate checks. The owner preferred B, the suspended scanner, over A, the facade sign, in the v2 comparison. This preference covers the chase insert only.
