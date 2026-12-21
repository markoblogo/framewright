# Music Lab · Android and Mac by ear
<!-- framewright-accounting: {"kind": "executed_trial", "case_id": "music-lab-ai-logic", "tool_ids": ["korg-kaossilator-android", "bandlab-android", "groovebox-android", "remixlive-android", "roland-zenbeats", "koala-sampler", "garageband", "ffmpeg"]} -->

[Film](../productions/music-lab-ai-logic.md) · 20 December 2026 · One comparison suite.

## Does the delay change the backing?

Use the same 7.5 s stereo excerpt beginning at 43.9 s. First process the full stereo mix in BandLab with Vocal Ping Pong Delay. Then isolate the vocal with HTDemucs on Mac, capture the same preset on the isolated voice and align the result to the dry vocal by cross-correlation. Restore the backing locally using 0.77 times the difference between the original and the isolated vocal. Compare aligned 48 kHz signals over the original duration, excluding the extra tail.

For each channel pair compute 10 log10 of the sum of squared L−R samples divided by the sum of squared L+R samples. This describes the relative energy of the side channel. A common gain change cancels.

| Signal | Full excerpt | 1.60–3.55 s |
| --- | ---: | ---: |
| Original | −24.72 dB | −24.79 dB |
| Full mix through delay | −19.12 dB | −18.94 dB |
| Processed voice plus dry backing | −23.51 dB | −23.20 dB |

The shifts were +5.60 and +1.21 dB over the full excerpt. Separation residue, the backing gain and phone capture are part of the second treatment. The numbers describe the two workflows on this clip. They cannot establish preference or isolate a device effect. Use vocal-only processing when the drum timing and dry backing matter. Use a whole-mix sweep for a transition.

## Capture and reuse

| Tool | Observation | Next use |
| --- | --- | --- |
| [Kaossilator](https://play.google.com/store/apps/details?id=jp.co.korg.kaossilator.android) | User Loops accepted a WAV on Moto G15. Two opposing XY sweeps changed the sound. An early edit muted the return sweep because the fade ran on source timestamps. | Trim, reset timestamps, then fade. Verify every second of the return in the master. |
| [BandLab](https://play.google.com/store/apps/details?id=com.bandlab.bandlab) | Both delay routes were captured from playback. A short vocal preset check also exposed near-full-scale peaks. | Leave headroom and compare the same phrase. |
| [Groovebox](https://play.google.com/store/apps/details?id=co.seqvence.seqvence2.pad.free) | Kick pitch control worked. My Samples showed Premium. | Keep for factory sound demonstrations. |
| [Remixlive](https://play.google.com/store/apps/details?id=com.mixvibes.remixlive) | The import action opened a purchase prompt. Duplicated playback was silent. Output capture retained a brief clap at −43.8 dBFS peak. | Check audio before recording a full take. Import remains unverified. |
| [Zenbeats](https://www.roland.com/global/products/rc_zenbeats/) | Android 3.1.12 guest ZR1 pads produced distinct hits. The Mac process became unresponsive with sustained high CPU. | Defer a paired run until a short Mac stability check passes. |
| [Koala](https://www.koalasampler.com/) | The Mac sample browser auditioned the mix and isolated vocal. Automated dragging did not populate pads. | Browser preview only. Verify assignment manually before relying on performance capture. |
| [GarageBand](https://www.apple.com/mac/garageband/) | 60s Vocal Phaser, Telephone Vocal and Dance Vocal measured −28.4, −16.7 and −16.8 LUFS in the raw takes. Two captures exceeded 0 dBTP. | Lower the input before effects. Level matching to roughly −23 LUFS cannot repair prior clipping. |
| [FFmpeg](https://ffmpeg.org/) | Whole-track playback at 80% lengthened the excerpt. A vocal at 75% sample rate with compensating tempo and echo retained backing timing. | Keep the dry backing for picture sync. |

Use [scrcpy](https://github.com/Genymobile/scrcpy) for Android internal audio and ScreenCaptureKit for an isolated Mac window. One interrupted Mac recording was excluded. Keep a short local capture buffer when an external write stalls. Retain the checked take externally. Screen audio does not establish native export capability.

The 1280×720, 24 fps master decoded in full at −19.6 LUFS and −1.7 dBTP. The corrected KORG passage passed per-second checks. The owner accepted the film. No separate preference for an app or device was recorded.
