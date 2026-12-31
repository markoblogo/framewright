# Deslop Video — three matched recuts
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"deslop-video"} -->

[Skill](../../skills/deslop-video/SKILL.md) · [Shot choice](../visual-brief.md) · [0.20 work](../plan-0.20.md)

Can a different treatment make the intended observation easier to find on a small screen? This internal replay targets three different sources of confusion in existing YouTube cuts. The published masters stay unchanged. The starting reference was [deslop-ui](https://github.com/gwevans/skills/tree/2eed0ee47cc1e4589e5b97510f3ddd85b7001b61/skills/deslop-ui). No upstream code or rules were imported.

## Viewing record

Each original plays before its revision. Source intervals are half-open, zero-based frames at 30 fps. Times below refer to the 42.4-second comparison. The observations are editorial. The owner accepted the assembled film. No per-cut preference or audience comprehension study was recorded.

| Source | A / B start | Viewer question | Change and cost |
| --- | --- | --- | --- |
| [Spawn](https://youtu.be/JuN4cw_beA0) [3494,3713) | 0 / 7.3 s | Where are the feet when the torso resets? | The other window becomes a brief inset. The first view remains large with separate body and feet pointers on the held frame. The inset covers part of the sign. Keep the two-up when comparing routes. |
| [Treg](https://youtu.be/9EkExngEi5Q) [3605,3755) | 14.6 / 19.6 s | Four matches out of how many posts? | Recomputed membership from saved post IDs. Show seven recent video posts and fifteen privacy posts, with two checks in each row. This exposes the denominator without relying on color. The previous cut also showed older posts. Keep that context in the preceding filter explanation. |
| [Snapback](https://youtu.be/hkeq4JxkFPE) [3598,3865) | 24.6 / 33.5 s | What changed outside the local window? | Registered 48 mask frames per arm, enlarged each from 359 to 596 pixels wide and outlined the window. A thin boundary vanished over white. A dark stroke under cyan retained the edge. Numeric labels preserve 71% and 0.033% as mean weights, not error rates. Removing bars loses the length comparison. |

## Technical result

The [pair helper](../../skills/deslop-video/scripts/pair.py) produced 219, 150 and 267 frames per arm respectively. Decoded stereo PCM in both halves matched each original excerpt byte for byte before final AAC encoding. A deliberately crossed pair with different frame counts failed before output. Combined picture and audio both ran 42.4 seconds, 1,272 frames. Preserve normal-size successive playback for judgment. A still wipe is useful only for checking layout. In the next new production, ask the question before revealing the hypothesis and rotate order to reduce familiarity bias.

## Full mix in the [accepted film](../productions/deslop-video-film.md)

Would a continuous music bed change the comparison? The added bed fades out before each pair and returns after it. In the 48 kHz stereo mix before AAC encoding, the pairs start at frames 1399, 2461 and 3733. Comparing both channels over 350,400, 240,000 and 427,200 sample frames per arm gave zero differing samples in each pair. Keep this check after mixing as well as at source. The encoded file can differ at sample level.

The 0.033% mask value corresponds to 0.24156 pixels on the original 732-pixel scale. Preserve the numeric label when the plotted length drops below one pixel. Use a dark under-stroke on the cyan boundary over white. These decisions address visibility only.

## Production integration · 30 December

The [visual brief](../visual-brief.md#before-first-review) supplies a question before editing and records an editorial decision with the rendered cut. A retrospective replay on a temporary copy of the pre-film history detected a cutaway from the Snapback edit by digest. Without a note the check reported missing evidence. With the note it recorded the decision and still returned the stock warning. An isolated control with no stock and an explicit keep decision passed. These checks cover bookkeeping. The next ordinary production must test whether the warning changes the choice before a viewer sees it.
