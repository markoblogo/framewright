# Does background music change the caption errors?
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["tinyasr", "whisper"], "case_id": "tinyasr-whisper"} -->

28 December 2026 · [Film](../productions/tinyasr-review.md)

ASR-PARAKEET-01 follow-up. Four English passages from one synthetic voice, each with and without music. TinyASR needed 18 edits and Whisper Large v3 six per 239 words in both conditions.

## Paired audio

We used the [TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) file decoder at [revision 39021c5](https://github.com/dkaraush/tinyasr/tree/39021c5372df3d311c9968583c60331e03ab097b) with beam 4 and [whisper.cpp](https://github.com/ggml-org/whisper.cpp) 1.9.6 with beam 5. Both ran locally on an Apple silicon Mac with English selected and no contextual hints. Eight mono 16 kHz WAVs paired solo Kokoro narration with its production mixes.

The compressed English/Russian/Ukrainian INT4 pack was 33,400,935 bytes. The multilingual Large v3 F16 file was 3,095,033,483 bytes. The roughly 93× file ratio excludes runtimes and the separate voice detector. It does not measure memory.

| Passage | Words | TinyASR solo / mix | Whisper solo / mix |
|---|---:|---:|---:|
| Robot introduction | 52 | 9 / 9 | 2 / 2 |
| Proprioception | 50 | 1 / 1 | 0 / 0 |
| Trick and score | 71 | 7 / 7 | 4 / 4 |
| Render times | 66 | 1 / 1 | 0 / 0 |
| Pooled WER | 239 | 7.5% / 7.5% | 2.5% / 2.5% |

## Scoring sensitivity

We summed word-level Levenshtein distances across the four passages per condition. We lowercased, removed apostrophes, split on punctuation and normalized selected number and G1 forms. A second scoring pass accepted “shove it” and “shove-it” for “shuvit”, including plurals. The totals fell to 16 and two respectively. This was a post-hoc check on the same transcripts.

TinyASR dropped a researcher’s name and converted a score into hours. Whisper joined the model number and the next word into G18. For similar English drafts, prefer Whisper when accuracy matters. Consider TinyASR for search when storage matters. Check names and numbers against audio before publication.

One synthetic voice and two mixes. No handset, browser inference, speed, energy, human speech or multilingual accuracy test.
