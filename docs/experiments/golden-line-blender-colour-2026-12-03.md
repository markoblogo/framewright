# Golden Line: native Blender SDR colour handoff
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["blender","ffmpeg"],"case_id":"golden-line-blender-colour-20261203"} -->

3 December 2026. Native Blender 4.5.15 LTS / OpenColorIO-backed default-config follow-up to the existing colour-handoff family. Unlike the earlier analytic NumPy branch, this actually renders Blender Standard and AgX output. It does not qualify arbitrary ACES/HDR configurations or the standalone PyOpenColorIO API.

## Input and fixed checks

The same six seconds of supplied display-referred footage, 180 frames at 960×540/30 fps, passes through the native sequencer. Settings: sRGB input/working space and display, look None, exposure 0, gamma 1. Only the view transform changes. A saved .blend records each branch; no new model or configuration download.

The predetermined Standard threshold was a worst per-frame mean RGB difference of at most 4 codes against the same source-decoder RGB. Across all 180 frames, Standard's mean error was 1.788/255 and worst-frame mean 1.920. AgX measured 6.934 and 9.674 respectively. Standard passes this bounded roundtrip requirement. Ordinary codec/decoder differences are included. These are source-pixel differences, not perceptual quality or calibrated-display scores.

The main review reuses Standard output at the sunset beat. A separate six-second A/B retains both continuously populated panes. This avoids an unintended second view transform on an already rendered picture; it does not imply AgX is unsuitable for original scene-linear rendering.

## Observations and limits

- Readability: labels and encoded comparison were inspected.
- Motion: both panes use the same moving 180-frame source.
- Stability: native view settings are fixed and saved.
- Artifacts: Standard remains closer to this reference; AgX changes its appearance.
- Control: separate saved states and explicit SDR output tags are retained.

The first comparison package attempted unavailable FFmpeg drawtext. Its failure was retained and labels replaced with authored Pillow artwork. No installation or threshold relaxation. Owner judgement remains pending; local compute/labour are unpriced. Rankings remain unchanged. HDR, calibrated displays and agreement between independent players remain untested.

[Blender colour management](https://docs.blender.org/manual/en/4.5/render/color_management.html) · [Earlier analytic branch](linear-sdr-handoff-2026-12-02.md) · [Production](../productions/golden-line.md).
