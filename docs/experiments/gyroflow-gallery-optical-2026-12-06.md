# Handheld gallery correction and Gyroflow optical trial
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["gyroflow"],"case_id":"gyroflow-gallery-optical-20261206"} -->

One bounded native Gyroflow1.7.1 trial on two short real gallery extracts; the original smoke test, CLI/UI startup retries, saved-project test and comparison arms are one case. Other OpenCV/vid.stab comparisons are corrections of the existing Les Folies Douces production,not additional films or tool trials.

## Problem and research

Owner rejected V2 picture despite corrected roll:the image breathes/vibrates forward and backward like a sail,especially inside the gallery. Owner reports the same impression after InShot AI. Capture is Motorola g15,basic video,0.5x;in-camera stabilisation setting and sensor readout are unknown. This does not establish an OIS/EIS or rolling-shutter diagnosis.

V2 applies whole-frame translation/rotation with constant per-shot crop;it does not animate scale or use a local mesh. Eliminating X/Y shake does not eliminate perspective/scale changes. Motion blur is visibly present in some raw frames;sharpness statistics across changing compositions are not an isolated blur measurement. Neither a low tracking residual nor static contact sheets prove natural-looking motion.

Primary references:

- [Adobe tracking/stabilisation](https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html):simpler models can avoid warping introduced by Subspace Warp/Perspective;Preserve Scale avoids trying to compensate forward/backward motion by scale.
- [Adobe Rolling Shutter Repair](https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/rolling-shutter-repair.html):sensor readout distortion is a separate correction problem.
- [Adobe Camera-Shake Deblur](https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/blur-sharpen-effects.html):stabilisation may leave blur;the separate effect uses neighbouring sharp frames. Not executed here.
- [Boris planar stabilisation](https://borisfx.com/videos/mocha-pro-stabilize-module/):tracking a selected plane can compensate translation,rotation,scale,shear and perspective. Mocha itself was not installed/tested.
- [Gyroflow optical correction](https://docs.gyroflow.xyz/app/advanced-usage/input-data):since1.7.0 can estimate motion without gyro;per-frame is appropriate when readout timing is unknown. A matching lens model matters. Optical correction does not magically reconstruct lost detail.
- [GoPro low-light exposure](https://gopro.github.io/labs/control/maxshut/):longer exposure increases motion blur;this describes the general exposure trade-off,not a measurement of this Motorola.
- [Motorola g15 capture instructions](https://help.motorola.com/hc/3515/15/global/en-us/CGd0e1041.html) and [specification](https://motorola-global-en-uk--dev2.custhelp.com/app/answers/detail/a_id/183973):main/ultrawide FHD30 supported;ultrawide5MP f/2.4. No guarantee about this owner's selected stabilisation state.

## Matched correction arms

Two gallery windows from the same raw clip,6.633s and5.167s output,199+155frames. Common per-shot colour and playback timing;source/translation/similarity/plane use the same constant crop within each scene. The returned V2 has its own retained fixed crop. Translation-only,smoothed similarity and one projective transform for a tracked wall are compared. No local mesh or generated in-between frames. Native-resolution source is sampled in one warp into720p. Planar corner paths are smoothed over time to retain slow camera movement;it is not a frozen still.

The plane candidate has fixed display zoom1.275/1.175. All354frame inverse-corner checks stay inside source;positive sampled Jacobians show no foldovers. This is geometry QA,not a perceptual pass. Two other close/compound-motion windows required destructive crop for the projective model and were excluded;do not apply it blindly to every shot,people,hands or multiple depths.

Whole-frame640px tracking diagnostic,not a quality benchmark:

| Gallery scene | V2 centre jitter px | Plane centre jitter px | V2 scale jitter % | Plane scale jitter % |
| --- | ---: | ---: | ---: | ---: |
| Paintings on wall |0.214|0.038|0.247|0.019|
| Room corner |0.223|0.039|0.288|0.024|

Jitter is RMS of frame-to-frame motion minus a15-frame local mean. These are fitted image-motion diagnostics,not held-out ground truth. Cropping,tracking and scene content affect values. Scale fluctuations are roughly12–13times lower on these two samples;this does not establish universal performance or the physical origin of the source wobble. Similarity reduced scale jitter less;translation-only scarcely did. Prefer reviewing the planar candidate for these wall-dominated shots,while keeping milder methods or another source window for mixed-depth shots.

## Native Gyroflow result

Official signed macOS universal1.7.1 build copied to external studio,signature verified. Initial startup/help and native file-picker attempts timed out;subsequent version/help,CLI optical analysis and H264 exports succeeded. No Gatekeeper/security override. Existing FFmpeg and OpenCV4.14 runtime provided controls;no new model,paid call or private upload.

Per-frame optical KLT,ignore-file-motion,constant FOV0.88,adaptive zoom off,lens correction off. Two original-timebase inputs are then retimed to the exact film windows and colour matched. Up to one end-frame hold reconciles the short CFR derivative with the source-window boundary. Full export/project/logs retained. Reopening the saved project reanalysed and rendered to its stored output path;the requested separate CLI output destination was not honoured. The wrapper reported a missing new filename. Reopen/output-path control remains partial;no deterministic parity is claimed. The official lens database search had no exact g15 profile;the exported calibration object has zero dimensions and no measured camera matrix. Thus these are explicitly **uncalibrated diagnostics**,not a calibrated g15 solution or a production qualification. Readout time was not invented;per-row rolling-shutter compensation was not qualified.

Gyroflow did not beat the planar candidate on these particular scale-jitter diagnostics:0.229/0.297%,versus plane0.019/0.024%. No negative general verdict follows from uncalibrated inputs.

Readability:encoded comparison labels/selected frames inspected;full-size candidates retained. Motion:tracking/scale differences measured,owner moving-image verdict pending. Drawing stability:not a drawing test;sampled projective Jacobians/corners pass,depth/parallax limits remain. Artifacts:source blur and uncalibrated optical geometry remain;no claim to restore lost texture. Controllability:exact sources,trim/speed,matrices,look,version,CLI projects and fixed-crop flags retained. Technical export/decode is separate from picture acceptance. Active labour/peak memory/local compute cost are UNKNOWN;no paid usage.

## Reuse for device filming

Treat main-camera1x1080p30 as the first controlled alternative to0.5x,not a proven winner before an A/B. Support the phone,add light,record short stable takes with lead-in/out,move hands/device within a stable frame,and avoid walking toward a close screen while zooming. If manual exposure/focus lock is available,test it;check screen flicker and text readability on a short actual-device take. Before adopting Gyroflow for repeated phone work,obtain a matching video-mode calibration and verify export on another scene. No new camera/app purchase is necessary for this preflight.

Owner accepted B in the two gallery comparisons and authorised shot-specific full-film reuse. This does not approve the Gyroflow diagnostic. [V3 production](../productions/folies-douces.md#v3--accepted-b-applied-by-shot) retains the full-film candidate and its checks;owner review of that complete film remains pending. No ranking/provider promotion,upload,PR or release.
