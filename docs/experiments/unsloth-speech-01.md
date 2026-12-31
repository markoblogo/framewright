# Can one word be replaced without moving a cut?

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["unsloth-creative-studio"], "case_id": "unsloth-speech-01"} -->

[Studio review](../research/unsloth-creative-studio-2026-12-30.md) · [Source episode](https://youtu.be/pmFpKKLPeDw)

Three clean narration stems joined with 150 ms after each line. These are comparison clips, without the episode mix. The source uses Kokoro ONNX Heart at 1.07×. The Mac trial used the external Studio web interface and local API, with native audio.cpp and no PyTorch.

* Baseline 11.661 s. Kokoro Q8 Heart at the same speed produced 12.550 s via the local API. The second sentence group took 4.65 s through both UI and API against 4.351 s originally. The two outputs correlated at 0.9956 but differed sample by sample. Three warm requests took 0.288–0.673 s each. Match timings explicitly.
* Whisper Base requested PyTorch in this configuration. Qwen3-ASR 0.6B Q8 matched 32/32 words ignoring punctuation and case, losing a question mark. This single clean clip gives no estimate for noisy speech or subtitle timing.
* DotTTS Edit Q8 changed “little” to “tiny” in 27.86 s excluding loading. Back-transcription recovered the requested wording. Output was 11.680 s at 48 kHz versus 24 kHz input. After resampling to 24 kHz the best match for the 7–8 s source window shifted about 232 ms within a search from −100 to +1000 ms. Similar duration does not guarantee unchanged surroundings. Check joins and sync by ear and against picture before use.

Keep for auditions. No production replacement or owner preference recorded. No other media workflows qualified.

## Follow-up inside the [review](../productions/unsloth-film.md)

Does total duration predict alignment at other cuts? We repeated the normalized correlation search at six starting points on the same pair of recordings. One-second windows beginning at 0, 3, 5, 7, 9 and 10 seconds matched best 178.5, 238.2, 252.4, 232.0, 232.0 and 240.9 ms later, respectively. Peak correlations ranged from 0.34 to 0.571. The search used 24 kHz mono samples and clipped the −100 to +1,000 ms range to available audio. Treat these as approximate waveform matches. Check local sync before replacing a word in a locked cut. This extends the original trial.
