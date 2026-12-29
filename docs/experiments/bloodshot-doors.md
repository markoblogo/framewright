# Can a clean clipping check still hide the subject?
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["bloodshot", "blender"], "case_id": "bloodshot-doors"} -->

28 December 2026 · [Film](../productions/bloodshot-squad.md) · [Bloodshot source](https://github.com/anomalyco/bloodshot/tree/7f54693729d23112d949bbf793a5e8ee5e88b43f) · [Blender](https://www.blender.org/) 5.3.0

Two archive panels supplied five layers. Bloodshot Metal 2D and Blender’s Video Sequence Editor used the same easing, seam light and 319 px travel per door over 48 frames. Both delivered 59 PNGs at 1280 × 720, 24 fps. The camera crop and audio were added afterwards.

Bloodshot flagged 25 frames starting at frame 34. Explicit clipping cleared the warning. At frame 24 the door still hid the woman pushing a stroller. Scaling down the rear plate in both versions made her face visible sooner. Check the face at half travel before approving a reveal.

Warm PNG runs in ABBA order took 2.395, 2.529, 1.701 and 2.339 s. The medians were 2.367 s for Bloodshot and 2.115 s for Blender. The ranges overlapped and compression differed. Average absolute RGB difference between engines was 1.138 on a 255 scale. Repeats matched decoded pixels within each arm.

Use explicit clipping and inspect the midpoint separately. Two repeats cannot establish a general speed ranking.
