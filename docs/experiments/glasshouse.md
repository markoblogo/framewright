# Glasshouse · one browser ensemble study
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"glasshouse-ensemble"} -->

Can the updated violin support a repeatable comparison and a four-part arrangement? One bounded study for [Glasshouse](../productions/glasshouse.md). FFmpeg decoded and resampled the browser captures. The timing and spectral measurements used the resulting audio or the original 44.1 kHz PCM as specified below.

**Camera and stand.** Ordinary drag left the stand target yaw at 58.75°. Shift-drag changed it to −11.25°. Use the room as a fixed reference for this demonstration. The keyboard pass crossed all four strings. The hand model constrains reach using unseen shoulders and elbows. Wrist motion is visible, anatomical accuracy was not measured.

**Listening comparison.** Discarded a pluck window contaminated by the previous note. Captured isolated 1.8 s gestures on the open A and matched excerpt RMS for listening. For each raw stereo recording, average the channels at 44.1 kHz, locate the first absolute amplitude above 0.002, take samples 8000 through 40999 after that onset, apply a Hann window and use a 44100-point FFT. The strongest bins for the archived and current bowed A were both 439 Hz. The current second harmonic peaked at 878 Hz. Preserve clean lead-in and compare articulation by ear. This single window cannot verify every engine fix or establish a preferred version.

**Ensemble timing.** 24 bars, 3/4, 90 BPM. Measure first attacks after conversion to 48 kHz at the first channel magnitude over 0.002. Times include capture lead-in.

| Part | First attack (s) | Intended entry (s) | Lead-in (ms) |
| --- | ---: | ---: | ---: |
| Violin I | 0.625 | 0 | 625 |
| Violin II | 8.666 | 8.040 | 626 |
| Violin III | 16.630 | 16 | 630 |
| Piano | 0.735 | 0 | 735 |

Align by measured lead-in and preserve the rests, including the second player's 40 ms offset. Matching file starts alone would leave the piano 110 ms late relative to violin I. Keep 120 ms before the first beat. The four takes were mixed offline. This measures recording offsets, not device latency or live synchronization. The owner accepted the film and mix, without rating individual tools.
