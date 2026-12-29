# Copper Rain · What survived the edit?
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"btr-05-null"} -->

29 December 2026 · [Episode V](../productions/btr-05.md) · [Retake session](https://youtu.be/MWbL2B3ZaUo) · [Original duet](https://youtu.be/WyWtOtXY0b4).

**Question.** When two sustained cello notes became eight shorter notes, did either untouched instrument change in the rendered audio?

**Comparison.** Read the two sets of aligned stereo 48 kHz float stems before lossy encoding. Test piano and violin arrays for exact equality. With fixed per-instrument gains, subtract mix A from B and compare the result against the scaled cello difference. The two seven-second listening excerpts begin at 8.75 seconds in the score and share one gain. The isolated examples have separate listening levels. Only the original arrays support the numerical claim.

**Result.** Piano and violin matched sample for sample. The cello differed in 149,022 stereo frames, first at 10.451 s and last at 14.403 s in the piece. Maximum absolute residual after removing the expected cello difference was 5.96 × 10⁻⁸. The final three seconds of the six-second piano demonstration contain 144,000 silent frames. A visual countdown identifies the intentional silence. The comparison used local array arithmetic. FFmpeg handled audio preparation, mixing inputs and delivery encoding.

**Reuse.** Check untouched stems when both renders share timing, gain and a deterministic source. Keep the question blind during the matched A/B, then let the listener hear the difference and the two isolated parts. A different performance or encoder can leave a residual. No preference or detection rate was measured.

**Picture revision.** The owner found the first 5:22 edit visually sparse. Cut 02 runs 432.875 s, including 20 s of the ward dialogue and 26 s of Ivo Vale introducing Air Keys. About 53 s use the listening graphics. Most screen time now goes to the original footage, instrument captures and filmed work. The owner accepted this revision. Duration, narration and picture changed together, so the review cannot isolate their effects. The tray and calculator examples reuse earlier trials and receive no new count.
