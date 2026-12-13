# Framewright 0.15.0 · Local Production Intelligence

Experimental prerelease scope. [Published builds](https://github.com/markoblogo/framewright/releases) · [Readiness](release-readiness-0.15.0-2026-12-13.md)

## Follow a shot from source to delivery

1. **Find the source.** The new [selection reader](../skills/video-production-router/scripts/tonfeld_selections.py) verifies local TONFELD selections against the chosen directory, file hash, frame numbers and source timestamps. A portable packet without a local binding stays unresolved. Repeating an unchanged import reuses the recorded input.
2. **Inspect an exact moment.** The [TONFELD method](methods/tonfeld-local-review.md) records how sampled frames were checked against an independent decoder and used on two working edits. The operator decides what needs changing.
3. **Check the exported sequence.** In [One Frame Too Late](productions/radar-redaction.md) the late cover exposed a fictional message on one frame. A separate corrected file covered the message across all 144 decoded frames. The tutorial intentionally shows the code.
4. **Review the package.** Video, cover, captions and publication copy open together. Keep the existing local review page as a fallback. Check publication identity and playback separately.

The [Radar report](audits/radar-2026-12-13.md) connects 15 published films to 32 trials, including failed approaches and corrections. It shows how to count overlapping techniques without double-counting finished seconds.

The synthetic media test now encodes its 16 kHz mono cues at 48 kb/s to avoid a reproduced FFmpeg 9.1 timeout. The 45-second deadline and decoded timing checks remain. Film export settings are unchanged.

## Distribution

Install the router from the versioned ZIP after checking the accompanying SHA-256. Keep the previous router available for rollback. Existing review formats remain available. A checkpoint with new selection inputs needs the retained local manifest and matching source files. Back up the checkpoint before import.

TONFELD is distributed separately. This package contains no studio masters, private profiles or new model weights. Historical router scores apply to their original snapshot only.
