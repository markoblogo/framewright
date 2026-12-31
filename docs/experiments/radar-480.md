# Can a 480p draft survive enlargement?

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"radar-480"} -->

Internal Radar pilot from the [Treg research queue](treg-radar.md). [ZERO CENSUS II](https://youtu.be/QoESXOrgWMc) supplied the retained 1920 × 1080 reference at 24 fps. This is a comparison with an existing master, not camera ground truth. Only the image was sampled. The source film is unchanged.

## Upscaling and motion

Use area averaging to reduce each decoded frame to 854 × 480. B uses OpenCV 4.14 Lanczos4 to scale back. A applies a linear correction to B. Fit a 9 × 9 ridge filter on 240,000 patches from 15 separate frames of the same episode (0, 76, 144, 192, 204 seconds plus 0, 12 and 24 frames each). Predict missing grayscale brightness from neighbors relative to the center. Add the prediction to each BGR channel, round and clip. No intermediate video compression, generative model or commercial upscaler. No comparison of compute costs.

For fixed 512 × 288 crops, average absolute deviations from the reference on the 0–255 grayscale scale. Compare signed consecutive-frame changes the same way, without motion compensation. Lower is closer. Preselected practical tie margin 0.1. No perceptual threshold was measured.

| Region | Source frames [start,end) | Top left | Image A / B | Change A / B |
| --- | --- | --- | --- | --- |
| Eye | [9294,9318) | 560,142 | 0.525 / 0.512 | 0.679 / 0.635 |
| Jacket | [5984,6008) | 1270,520 | 0.876 / 1.120 | 1.100 / 1.113 |
| Lettering | [9128,9152) | 145,292 | 3.111 / 3.091 | 0.715 / 0.642 |

The first 48-frame jacket sample included a dissolve starting on shelves. Its change errors were 0.924 / 0.900. After inspecting transitions we shortened all three samples to 24 frames. The sign of the jacket difference reversed inside the tie margin. Retain the initial result. Only the jacket image comparison cleared the margin. A change score alone cannot identify visible flicker. Rebuild titles at final resolution when possible. Two opposite 2 × 2 black and white diagonals both averaged to 128 in the one-pixel control.

## Edit decision

[Visual briefing](../visual-brief.md) proposed charts for the data beat. Use registered pixel crops first and simple numbers after the reveal. Check the three previous Radar edits and retired stock before filming. No inventory collisions on the three cutaways. This check covers recent recorded uses, not lifetime uniqueness.

[Deslop Video](../../skills/deslop-video/SKILL.md) with FFmpeg paired the focused treatment first and the wider control second. Each had 131 frames at 24 fps with 262,000 matching stereo sample frames before AAC. At 390 pixels wide the wider comparison preserved the whole word but the individual dots were hard to distinguish. Keep the wide introduction and enlarge the dots for the cue. Operator observation only. The operator knew the labels. The owner accepted the assembled [v1 film](../productions/radar-480.md) at first review. Independent viewer choices and preference between filters remain unknown.
