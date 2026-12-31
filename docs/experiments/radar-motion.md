# Can nine frames hide a camera move?

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["blender"],"case_id":"radar-motion"} -->

Radar internal trial. A [filmmaker’s post](https://www.reddit.com/r/StableDiffusion/comments/1yu9iwt/minimaxh3_best_video_yet_3d_blockout_to_video/) led to the [I Missed Me workflow](https://github.com/vrgamegirl19/VRGDG_CustomNodePack/blob/main/demos/i-missed-me-3d/README.md). The author describes a grey motion reference and separate appearance references for MiniMax H3. This trial tests what the inputs preserve locally. No model invocation, upload, price or output-quality assessment.

## PARAM-SHOT-01 and PREVIS-01

Reuse the [breakfast geometry](bloodshot-breakfast.md) from [The Squad](https://youtu.be/riRFRXn_eD8). Freeze the cup. Render 97 positions from −60° through +60° in 1.25° increments with a 52 mm camera in Blender 5.3.0. Use Cycles and a separate Workbench clay pass at 960 × 540. The 96 frame intervals span four seconds at 24 fps.

Path A takes each rendered position in order. B uses the same frames, reversing from index 12 to 8 over four intervals, then advancing two positions per frame until it rejoins A at index 24. This deliberate retiming isolates the route from lighting or sampling noise. Only indices 13 through 23 differ. Maximum angular separation is 10° at index 16.

Compare decoded RGB before video encoding. Nine panels at indices 0, 12, 24, 36, 48, 60, 72, 84 and 96 differ in zero pixels. Replace the sixth panel (60) with index 16 in both grids and 397,171 pixel locations change. The largest interval between represented instants doubles to one second. This choice used prior knowledge of the reversal. Keep the moving reference for timing and the contact sheet for composition. A provider test would need independent outputs.

## Review

Matched 108-frame edits at 24 fps share 216,000 stereo PCM sample frames per arm. At 390 px the angles alone require mental subtraction. Direction markers on the flask and an explicit gap make the difference visible while covering a small part of the background. Keep the plain view first. The owner accepted the assembled [Radar v1](../productions/radar-motion.md) at first review. No independent preference between the two treatments was recorded. The previous three edits and retired inventory showed no recorded overlap with the three live inserts. No audience inference.
