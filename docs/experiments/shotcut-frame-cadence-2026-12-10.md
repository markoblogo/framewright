# Shotcut — 30 CFR export does not reconstruct missing samples

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["shotcut"],"case_id":"shotcut-frame-cadence-20261210"} -->

10 December 2026. One Radar 06 follow-up, distinct from the earlier first-frame trim trial. Two native bundled MLT exports use Shotcut 26.11.15, 1280×720, 30 CFR, eight seconds / 240 frames and H.264/AAC. Original source barcode IDs and four authored timing pulses establish the comparison. No paid calls, models or installation.

The held source and exported file have identical decoded ID sequences: frame 59 appears at output positions 59–71, thirteen consecutive pictures and twelve extra duplicates. Regular 33.333 ms timestamps did not reconstruct missing motion. Maximum timing-pulse peak difference is under 0.001 seconds, below one frame; this is a narrow alignment check, not listening or universal sync proof.

The legitimate VFR control contains 210 unique samples, with 15 fps during seconds 2–4 and 30 fps elsewhere. The native 30 CFR export contains 240 pictures and thirty repeated samples. This is rate conformance, not evidence that VFR is inherently broken. No interpolation or motion-repair capability was selected.

The first ordinary raw-decode audit let FFmpeg normalise the VFR output; this was corrected with `fps_mode passthrough` and checked against source timestamps and sample count. Restricted MLT startup failed Qt NEON detection; normal native access succeeded. CUA app access timed out and no usable new GUI capture was established. The pilot explicitly identifies bundled-engine exports; it does not claim GUI clicks, save/reopen, playback performance or general unattended editor control.

Visual QA strengthened the original source's motion phase before final reruns; frame IDs, timing and settings stayed fixed. Recipes, source hashes, actual exports and decoded audits remain in the private production. Native IDs and output motion are observable; generative drawing quality is not assessed. Local compute, peak memory and active effort remain unpriced/unmeasured. Owner pilot review is pending. FilmCraft remains the editable-montage primary and FFmpeg the fallback.

[Pilot](../productions/frame-cadence-pilot.md) · [Official FAQ](https://shotcut.org/FAQ/)
