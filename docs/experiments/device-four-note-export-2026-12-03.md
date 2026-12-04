# Device — four-note native export preflight

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["device-daw"],"case_id":"device-four-note-export-20261203"} -->

3December2026. Owner selected Radar E09 launch/playback/WAV/MIDI preflight before editor probes. Actual official [Device0.5.0 universal release](https://github.com/devicedaw/device/releases/tag/v0.5.0);notarized Developer ID verified. External installation,existing Apple Silicon Mac,no model,paid call,account integration or publication.

## Original input and native result

Original four-note project fixture was authored using Device’s public native JSON schema,not entered by hand and not imported as a pre-rendered song. Pitches64,67,71,74;onsets0,1440,2880,4320ticks;length1000ticks each;velocity86;960PPQ and100BPM. Native app loads and saves it;four-note identity/timing are unchanged. Expected save-name change and float32 gain normalisation are retained,not called byte identity. A prepared B JSON changes pitch71→72 but was not auditioned/exported;no A/B sound claim.

Live transport advanced to00:00.461 with a nonzero−19.41dBmeter after Play;this observes playback state/audio generation,not physical listening. Native File→Export Audio produced an actual6.8s48kHz/stereo24-bit WAV on the external disk. It fully decodes and contains a non-clipping signal. Native clip context menu→Export MIDI produced a95-byte format0/one-track MIDI. Independent standard-library parsing matches all four pitches/onsets and960PPQ. Export tail is included in WAV duration;it is not a6.8sperformance benchmark.

Initial unattended CLI lacked graphics access;explicit permitted Metal access rendered the native window and save round trip. A later attempted built-in self-test ended with exit138 and produced no retained log;it is not counted as passed. Unstable window capture and a high-load audition process were retained as limitations;only owned preflight processes were stopped. Native CLI image is an actual app rendering,not a hand-drawn interface. A reliable moving Device screencast remains missing.

## Reuse and qualification

One executed export case,not separate cases for each note,format or retry. Native launch/load/save/WAV/MIDI scope is useful for E09. No whole-DAW,MCP,plugin,live recording or arbitrary project qualification. Readability:native window inspected;motion:capture not qualified;drawing stability:note data preserved,not pixel replay;artifacts:name/float normalisation and capture issues explicit;controllability:exact notes/ranges plus actual native menu exports. Human timbre/listening,full film and owner acceptance remain pending. Large sources,signature evidence,native files and exact parsed events are retained privately on the canonical external studio.
