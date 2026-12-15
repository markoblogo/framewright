# Radar 07 · Corridor conversion and Recovery
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["gsbox","reall3dviewer","blender","ffmpeg"],"case_id":"recovery-splat-20261215"} -->

The owner accepted the landscape and TikTok cuts. One story, one trial with several arms. The [developer’s historical viewer](https://github.com/TimDev-r/TimDev-r.github.io/commit/968a370c11acbe7ac5f934c19046212d81d712f2) contains 34,667 splats and 1,110,048 bytes. The developer reported 8.6 MB for the original PLY. No matched source was available for that hallway.

## RECON-01 · export and display only
[gsbox 4.10.0](https://github.com/gotoeasy/gsbox/releases/tag/v4.10.0) converted an original synthetic clinic PLY with 44,788 isotropic splats from 11,108,954 to 1,433,216 bytes, a reduction of 87.1%. Reopening returned the same count. The tool reported 116 ms forward and 55 ms reverse. Extra directional coefficients were zero. Keep the PLY for editing, use SPLAT for compact preview after a moving check. This test did not cover scan reconstruction or reflections.

[Reall3dViewer 3.3.0](https://github.com/reall3d-com/Reall3dViewer/releases/tag/v3.3.0) rendered after settling on localhost with external service blocked and optional metadata missing. This adds a visible case alongside the [earlier blank result](reall3d-own-splat-negative-2026-12-02.md). The distant door varied on orbit and the outline disappeared on zoom after reopening. Do not rely on this playback for story continuity.

## Matched frames
Our WebGL 2 renderer compared the original and packed attributes before encoding. Mean absolute RGB errors at 640 × 360 were 0.49095, 0.49511 and 0.49458 out of 255. Maximum channel error was two. This isolates conversion in that renderer. Switching to Blender 5.3 Cycles changed the ceiling lights visibly. The camera orientation was corrected before this comparison.

Cycles CPU at 32 samples and four threads took 2.80, 2.13 and 2.22 seconds to render and save. Peak process RSS was 271 MiB. Browser draw and PNG readback after upload took 17, 14 and 18 ms on a repeat run. The Chrome process sum was about 801 MiB at one snapshot including shared pages. Scope and blending differ. These figures cannot rank engines.

## Recovery
The owner preferred A, Digital Decay. A ten-second forward move dissolves foreground and distance together. B retains near geometry. C rebuilds a shifted door. These changes were intentional in the original WebGL animation. FFmpeg 9.1 encoded the three versions. Keep A for subjective loss of space. Reserve C for a deliberate continuity change. Episode placement remains open.

Owner reported publication on [YouTube](https://youtu.be/Jl4hwTrZNTE) and [TikTok](https://vt.tiktok.com/ZSGP6p6xk/).
