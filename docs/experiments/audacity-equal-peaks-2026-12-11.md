# Audacity — equal peaks, different loudness

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["audacity"],"case_id":"audacity-equal-peaks-20261211"} -->

11 December2026. One bounded test from Radar8December topic07, not two cases for two normalisation modes or versions.

Two owned synthetic speech controls: native Audacity3.7.9 Normalize exports at −3.00dBFS differ7.58LU; native LoudnessNormalization target−26 produces −26.04LUFS for both, with peaks−5.02/−12.60dBFS. SavedAUP3files pass SQLite quick_check. Reopen command failed; GUI save/reopen and4.0.2 processed exports are unverified.

A and B use identical owned Kokoro synthetic words. A deliberately includes a brief90Hz pop and lower speech gain;B does not. These are authored controls, not microphone recordings or a hearing study. Both receive native Normalize at−3dBFS, DCremovaloff, channelsindependentoff;then native LoudnessNormalization at−26LUFS. FFmpeg separately measures encodedWAVs, not an analytical replacement for native effects. Full command responses, settings, WAVs and projects retained in productions/radar-equal-peaks-20261211/trial; measurements inqa/audio-measurements.json.

Owner installed/openedAudacity4.0.2 during work and reported pressingApply. Its modulepipe is absent;GUI parameter setters/clicks did not independently verify the processed result. No4.0success is inferred from3.7.9. CUA session failed;the4.0Normalize dialog screenshot is real,but not a successful export receipt. Setup retries and the failed reopen remain part of the same case.

Readability: Englishnative effect parameters/logs and large editorialreadouts;motion: audio-reactive authored3D is illustrative;drawingstability:not a generativevisual test;artifacts: no clipping in retainedWAVs,transient is intentional;controllability: two exactnativeeffectcommands andWAVexports pass,GUI/reopenunverified. Ownerlistening andpilotpictureacceptance pending. No primary/fallback/rankpromotion.

[Normalize manual](https://www.audacityteam.org/manual/effects/volume-and-compression/normalize/) · [Loudness manual](https://www.audacityteam.org/manual/effects/volume-and-compression/loudness-normalisation/) · [Pinned native version](https://github.com/audacity/audacity/releases/tag/Audacity-3.7.9).
