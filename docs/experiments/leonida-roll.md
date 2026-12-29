# Fast roll and portrait score retention
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"leonida-roll"} -->

[Film](../productions/leonida-fpv.md) · [DeraFPV source clip](https://derafpv.com/assets/leonidafpv/leonidafpv-hero-bg.mp4)

**Can an editor estimate a roll without flight data?** We used frames 590–624 of the 30 fps demo. Both passes fitted a partial affine transform to consecutive images using OpenCV. FFmpeg handled media preparation, encoding and output checks.

| Method | Input | Observation |
| --- | --- | --- |
| Lucas–Kanade patch tracking | 640 × 360 | Only five inliers at frame 600. At 603 the estimated change was +1.5° while the ground continued in the opposite direction. |
| ORB feature matching | central 960 × 520 | −340.42° summed over 34 transitions, minimum 249 inliers |
| ORB sensitivity check | central 1080 × 580 | −342.25° over the same interval, minimum 187 inliers |

The methods used different resolutions, regions and matching criteria. The two ORB estimates agree within two degrees on this excerpt. This does not establish accuracy against telemetry. Inspect the ground, exclude fixed overlays and repeat with a second crop before using a number in narration.

**Will the combo survive a vertical cut?** A central 405 × 720 crop retained the dive but removed the upper-right multiplier. The revised 720 × 1280 composition places the score from the same decoded frame above the captions when the reveal starts. The x1 to x2 change remains visible. Reuse for peripheral game information when the action needs the center of the frame. No handset or audience test.
