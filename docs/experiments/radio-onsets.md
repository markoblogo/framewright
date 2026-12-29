# Radio names and first-word timing
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["whisper"],"case_id":"radio-onsets"} -->

27 December 2026 · Follow-up to [single letters under music](downhill-speech.md). ASR-PARAKEET-01 remains open because the local model weights were absent. This is a separate Whisper Small control.

Can a correct transcript drive the first graphic cue? A 19-second English radio audition used four known speech entries. Compare dry narration with two identical music excerpts set to RMS 0.045 and 0.021 against per-line voice RMS 0.105 before global peak scaling. Whisper Small, CPU, English, temperature zero, word timestamps, no supplied script.

| Seconds | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| Placed | 0.70 | 4.35 | 8.85 | 13.40 |
| Dry | 0.00 | 4.46 | 8.80 | 13.36 |
| Higher bed | 0.00 | 4.48 | 8.80 | 13.42 |
| Lower bed | 0.00 | 4.48 | 8.78 | 13.38 |

All three passes recovered 36 of 36 words after case and punctuation normalization. Each placed the first word at zero, 700 ms early. The other nine onsets were within 130 ms.

Keep the authored onset for graphics and captions. Use recognition as a spelling check against the script. Neither mix won a listening test. The pilot measures one excerpt only.
