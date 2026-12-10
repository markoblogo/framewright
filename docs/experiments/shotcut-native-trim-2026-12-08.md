# Shotcut — bounded native trim trial
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["shotcut"],"case_id":"shotcut-native-trim-20261208"} -->

8 December 2026. Owner-selected queue application for the Radar first-frame pilot. Official 26.11.15 application retained on external Work; no paid calls, new models or publication. One case including retries.

Native export verified: 90 consecutive decoded frame IDs 75–164 at 720p30. Bundled MLT engine independently gives the same range. Native project open/save/export observed; GUI close/reopen not verified. The first hand-authored project lacked Shotcut background-track conventions and imported as 0–89; that recipe error was corrected and the failed output retained.

The shared six-second licensed moving fixture is 1280×720, 30 CFR, closed H.264 GOP 60 with frame IDs baked before compression. Frame 75 is the requested in point; 164 is the inclusive out point. The teal flash/tone is authored test material. The illustrative source is Pexels 5271737 by Vlada Karpovich, with source hash/licence retained in the private production provenance. Original stock audio is omitted.

Retained evidence: `productions/radar-keyframe-trim-20261208/qa/shotcut-gui-fixed-frame-ids.json` and `tests/shotcut-gui-fixed.mp4`. Native captures, original failed attempts, versioned project and operation receipts remain with that production. Automation timeout is not a quality failure. One Shotcut GUI process also terminated with SIGSEGV during automation; the exact scope is recorded privately and is not a general stability finding.

The pilot comparison explicitly identifies FFmpeg stream copy, never substitutes it for a Shutter trim output. Its normal decode starts at 75, while ignoring the MP4 edit list exposes stored pre-roll beginning at 60. The Shotcut re-encode starts at 75 and ends at 164. Stored packets and visible first pictures are separate claims.

English UI and authored type above the player-control band were inspected. Native UI is genuinely captured; a briefly held diagnostic first-frame comparison is labelled. No generated interface replaces the measured result. Creative and listening acceptance are pending.

The editable-montage profile was reviewed: FilmCraft remains primary, FFmpeg fallback and auto-editor the priority test. This bounded trial does not promote either application to a general provider or prove speed, cost, long-form editing, multilingual captions or unattended operation. Hardware timing, peak memory and labour cost were not measured. The original queue's broader multilayer/save-reopen/subtitle questions remain open.

Source: [official application](https://github.com/mltframework/shotcut/releases/tag/v26.11.15). App and component redistribution terms were not assessed in this local test; no application binaries are redistributed.
