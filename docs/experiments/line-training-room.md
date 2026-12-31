# A camera move and two lighting treatments in Blender

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["blender","robust-video-matting","microsoft-david"],"case_id":"line-training-room"} -->

Internal follow-up to the [human matte test](line-rvm-david.md). A four-seat training room, task lighting and three skyline layers in Blender 5.3 Cycles replace the still plate. Original tabletop and glasses pass through a separate holdout.

Compare Lucas–Kanade tracks against frame zero with adjacent-frame tracking on the masked background. Only four inliers remained for the direct fit at frame 47. Adjacent fits retained at least 82 per step. Thresholds differ and chained transforms may drift. Map fitted centre and scale to camera translation at an assumed seven-metre wall distance. No metric solve. Inspect the wide camera separately with proxy furniture enabled.

Compare a neutral composite with a warm window and cool ceiling mix, then a cooler dusk treatment. Both use the same poses, RVM alpha, DAViD surface cues and a local cyan spill near the visors. The lights on the people are compositing approximations. Camera motion is rendered in 3D. Dusk uses a colour grade of the same background pass. Avoid clipping the tabletops and check visor contact and hair against bright windows. Source and edit duration are two seconds at 24 fps. The owner accepted both lighting treatments for the episode. The daylight cut is the editorial choice for the demonstration.

## Demonstration edit

For the film, render a separate 84-frame camera move in the furnished set. The monitor recording shows the early noisy pass. The composite uses the later denoised render. Graphic markers show representative points moved by the estimated transform.

Compare a moving close crop against the full frame over 107 frames at 24 fps with 214,000 identical stereo sample frames per version. Can we follow all four visors down to the table? The close crop clarifies the centre pair but loses the outside faces and part of the hand movement. Keep the wide view here and show contact in an earlier insert. This is an editorial observation. No viewer study.
