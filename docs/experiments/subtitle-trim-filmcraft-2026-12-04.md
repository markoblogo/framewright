# FilmCraft: caption sync after a middle cut
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["filmcraft","ffmpeg"],"case_id":"subtitle-filmcraft-20261204"} -->

4 December 2026. One owner-selected extension of FILMCRAFT-01: actual native caption retiming, not a repeat of the earlier title edit. Two pilots only; full production and owner acceptance remain pending.

Official retained FilmCraft CLI0.20.1 on Apple M4/macOS, native CPU H264/AAC export. Owned20s1280×72030fps picture and English synthetic voice, five known SRT cues. Two identical native projects differ in caption sync/lock setting: stale negative control versus unlocked sync-enabled candidate. Extract frames180–203 inclusive removes24frames/0.8s from6.0–6.8s; native save, separate-process reopen, native MP4/SRT export follow. FFmpeg only prepares inputs, checks outputs and packages the paired review; it does not repair the native result.

Candidate576frames/19.2s. Later cues shift exactly0.8s; the crossing red cue ends6.4s instead of7.2s. Five captions survive fresh reopen. Native A/V track arrays match across arms, decoded PCM hashes match, and nativePNG regions above captions match at4.5/8.3/12.8s. Encoded lossy MP4 pictures have mean absolute difference0.000293/255, not a claim of lossless encoded identity. Original0.65s cue imports at0.633s due30fps quantisation; unchanged by cut.

First Out=6.8s removed25frames because Out is inclusive; corrected explicitly to frame203, not hidden. Initial export frameRate numeric override was rejected before rendering; sequence30fps used instead. A first harness assertion expected identical lossy encoded pictures; replaced by semantic track equality and nativePNG exact checks while retaining the encoded difference metric. Stale locked captions extend that project's length to19.5s, so both native exports explicitly use0–19.2s; stale export sidecar clips its final cue to19.2s. No black tail is disguised as a pass.

Readability: encoded comparison samples inspected with separate top/bottom explanatory zones and native captions in panes. Motion: common source clock and colour markers retained. Drawing stability: exact native noncaptionPNG/track checks at three samples, not all-frame identity. Artifacts: inclusive-boundary and invocation/harness corrections retained. Controllability: exact frame selection, sync setting, save/reopen and native SRT change.12s landscape paired pilot uses source4–16s, one shared voice, no music masking the timing issue. Native caption text is the demonstration subject, not a YouTube narration subtitle policy change.

Native export wrapper observations58.73s control/8.59s candidate include different cold/cache states; no speed ranking. Total authoring labour and local compute cost unknown; provider charge0EUR. Technical retiming passes at this fixture; owner creative/listening review pending. Does not qualify arbitrary edits, desktop/MCP, multi-language ASR or long-form courses. Private retained production subtitle-trim-20261204 contains commands, native projects/exports, SRT, raw errors, reports and fixed-template review. One trial, not a finished-film count.

## Owner acceptance and full-film reuse

Owner4December2026 viewed and accepted both exact12s pilots:«ок,просмотрел — тесты зафиксированы,собирай полный ролик». They are reused in the [204.967s complete English film](../productions/subtitle-trim.md). Full-film creative/listening review remains separate;Parakeet failed timing gate/raw hold limitations are not superseded. No new trial.
