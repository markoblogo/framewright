# Low Orbit · what survives a browser synth take?
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ppk-play","ffmpeg"],"case_id":"low-orbit"} -->

28 December 2026 · [Music Lab film](../productions/low-orbit.md) · [PPK Play](https://ppk.ru/play/) · [Earlier alignment study](glasshouse.md).

**Sound.** Play B–E–F♯–G–D–B through Pure Tone, Arp Pluck and Haze. Match excerpt levels for audition. Keep Arp Pluck for the echo between attacks. Replay with a saved VST3 preset read back into the browser. At equal gain the two cutoff positions were 87% and 28.4%. These are normalized controls, with no frequency calibration.

**Settings.** Decode AU and VST3 factory presets in pairs. Check patch index, eight controls and volume. All 20 pairs matched within floating-point precision, as did the edited patch. The Mac 0.1.2 binaries were arm64 with ad hoc signatures. No installation, DAW playback or plug-in audio equivalence test.

**Timing.** Compare exported MIDI note-ons against the browser event log. All 86 notes matched in order with a maximum relative onset difference of 3.382 ms. This measures file timing against logged events. Hardware input latency remains unknown.

**Arrangement.** FFmpeg decoded the three recordings at 48 kHz. First audible events were at 0.569, 10.622 and 10.719 seconds for synth, violin and piano. Preserve the ten-second solo when compensating for lead-in. Keep the WAV, MIDI and preset together and record separate parts against the same score. The four-bar entrance is intentional. Aligning all first notes to zero would erase it.
