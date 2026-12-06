# FreeDJ-3000 / OpenDeck — browser music workflow
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["freedj-3000"],"case_id":"freedj-browser-music-20261206"} -->

One bounded trial on two tracks from the owner’s existing music stock. Retries, skin changes and the external crossfade are components of this case, not additional trials.

## Sources and route

[Primary project](https://github.com/audiodestrukt/freedj-3000), pinned `253690eddbe78b878867563a8b3899406fb18ad6`; [published browser demo](https://audiodestrukt.github.io/freedj-3000/), build `253690e`. GPL-2.0-or-later code does not license source music. The owner authorises stock reuse and reports creation/download during Suno Premium; this provenance is not independent rights certification.

The tested UI offered no local file chooser and default BROWSE was empty. A byte-identical local mirror of the published files used the source-documented `track` URL parameter. AI Logic and Techno Viking stayed local. No native desktop installation, new model, paid call, music upload or hardware connection. AppleSilicon/macOS; cross-origin-isolated browser, native AudioWorklet at 44.1 kHz.

## Executed observations

- AI Logic: displayed 129.1 BPM; +4% displayed 134.3 BPM. Master Tempo switched off/on, tempo reset to 0.00%, hot cue A stored and recalled. These are observed control states, not calibrated BPM/pitch-quality measurements.
- Quantised loop changed 4 → 2 → 1 → 2 beats. SLIP exit rejoined the advancing counter; slip reverse was also recorded. Readable native screenshots and audio retained.
- Techno Viking: displayed 89.0 BPM; loop exit, two jog drags, reverse and forward. Actual continuous output recorded until intentional CUE/pause. No independent acoustic scratch-quality verdict.
- CDJ/XDJ screen switch and XDJ playback worked. This browser test does not qualify Pro DJ Link, physical CDJ/XDJ, MIDI, mobile app, stems or a native two-channel mixer.

## Recording, editing and failures

A separate AudioNode recording branch preserved the native DSP/output path and wrote Opus. Native recording export was not found in the tested UI. Timestamped native screenshots recorded about 4.5–4.9 fps, held in a 30 fps review; this is not a native frame-rate benchmark. Direct WebGPU canvas capture was sparse; 2D copy was black. Device-metric override broke geometry and was removed. An early mostly-paused take was excluded; selected takes used verified physical PLAY/CUE actions. Some raw Opus captures produced a parsing warning; derived PCM/AAC deliverables are checked separately.

A 23.25-second loop/slip edit from AI Logic was saved in the existing music-bank derivative section with parent hash, recipe and `candidate_pending_owner_listening` status. It is decoded from Opus, not lossless native export. A 44.45-second external equal-power crossfade combines the two captured performances with a deliberate tempo change; it is not beatmatched sync and is only a listening candidate. Raw stock originals/index remain unchanged.

## Quality, resources and disposition

Readability: native time, loop and tempo states inspected at enlarged detail. Motion: actual controls, counters and waveforms; screenshot sampling limits smoothness. Drawing stability: native UI stable after restoring its viewport. Artifacts: failed capture paths and raw audio warnings retained, not hidden. Controllability: cue, tempo, loop, SLIP, reverse and layout actions observed; native recording/export and hardware paths remain outside successful scope. Human listening and creative acceptance are pending.

Useful scoped manual arsenal route for short cue/loop/reverse edits and DJ demonstrations. It complements an editor; it does not replace a DAW or prove stems quality. No new ranking/provider promotion. Existing MUSIC-CUE-01 remains closed; this owner-selected DJ question is a distinct executed case. No paid provider charge; local compute, labour, memory peak and usable-result economics UNKNOWN. Private source hashes, timestamped takes, adapters, recipes and QA are retained on external studio storage.
