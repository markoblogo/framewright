# InfraShield illustration — camera-height parameter

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["blender"],"case_id":"infrashield-camera-height-20261202"} -->

2 December 2026. One owner-selected PARAM-SHOT-01 case supports the InfraShield review. Native Blender4.5.15 LTS,original opaque van/bicycle/rider/street geometry,8s/192frames24fps per arm,960×540 Workbench export. Independent camera height changes2m→6m;target stays fixed. Camera orientation is derived from height and fixed target. Vehicle/rider geometry,actor timeline,studio lighting,lens and cameraXY remain the same.

## Checks and actual outcome

All rider/bicycle object matrices sampled at every frame hash identically in the two branches. Full actor projected bounding boxes remain inside both views. Native first-hit ray to rider-head centre becomes unobstructed at3.708s in the low branch and1.542s in the high branch. Higher view first visibility is2.167s earlier for this exact fixture. This is a geometric target-point measure,not whole-body visibility or calibrated sensing. Original camera positions and saved .blend retained. Both8second exports fully decode;side-by-side comparison has two continuously populated views.

The first report implementation incorrectly added a t=0high-visibility assertion that was not in the declared earlier-visibility requirement. It failed. That initial diagnostic is retained;the corrected report applies the original requirement and reports the actual nonzero visibility times. Factory-empty initial build also required an explicit World object. These corrections and four camera exports count as one case,not multiple tests.

Readability:complete cyclist/bicycle in both views;comparison labels at720p. Motion:cyclist translates with articulated leg movement;camera is deliberately locked to isolate viewpoint. Drawing stability:same native scene/materials and per-frame actor matrices. Artifacts:schematic faceted geometry,small actor in the wider views;global freeze detector flags the largely static background despite moving rider. Control:one independent parameter,fixed target,retained scene and frame-range exports. No physical traffic simulation,radar/lidar performance or InfraShield validation. Technical scoped pass;owner picture/comprehension pending. No new runtime,model,paid service or public upload.
