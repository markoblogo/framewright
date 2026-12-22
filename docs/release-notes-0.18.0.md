# Framewright 0.18.0 · Studio Assets

Experimental prerelease · 22 December 2026. [Music Lab](https://youtu.be/ZQU316EukGs) compares two sounds on the same cut, then two edits of the same music. The [internal pilot](plan-0.18.md) asks what an editor can rebuild when a sound library is unavailable.

## One transition, two delivery choices

At three seconds in [QuadLab](quadlab.md), the level selector gives way to the puzzle. The library cue needs 209 ms of lead time. We kept it on the accepted master and tested a generated sweep on a ten-second copy. Both versions use the same encoded picture and matching RMS levels around the edit. The measured peak moved from 3.396 ms after the cut to the cut itself. The library sound has more weight. The replacement makes later pitch changes possible without fetching the original.

| Material | Reuse decision |
|---|---|
| SFX Kit whoosh, click, chime and separate explanatory tick | The [pinned catalogue and README](https://github.com/wyzowl/sfx-kit/tree/92780e7ab0cdfb557497a988089c47f46e8c7412) cover sounds and data under CC0. Source bytes were checked. No account was required. |
| Studio sweep | Retain the recipe, raw cue, sample offset, instructions and hashes for an editable handoff under agreed terms. |
| Other picture, music, voices and branding | Exclude from the isolated package. Review rights separately for each delivery. |

The [clean rebuild](experiments/fw-sync.md) stopped when the WAV was missing. Explicit regeneration reproduced the isolated audio byte for byte. The downloadable router contains the methods and references. The production files and sound bundle remain private.

## Repeat the check on another edit

1. Record the exact source revision, file digest, acquisition date and terms for the recording. Flag unknown permissions separately for finished work, raw files and editable projects.
2. Keep the original master. Compare level-matched copies, check the timing by ear and measure the decoded output.
3. Extract the proposed handoff into an empty directory. Test missing inputs, rebuild with the documented dependencies and compare hashes. Document every exclusion.

## Other evidence

The catalogue adds four films, five trial records and one reviewed tool since 0.17.0. [Jun DJ](experiments/jun-drum-cuts.md) used the drum analysis functions of pdoom-video. The editor chose the cuts. A [listening test](experiments/music-lab-cut.md) isolated the drum break. [Beyond the Render](experiments/btr-04-click.md) tested an audible reference tick. [Sacrament](experiments/horror-house-fit.md) and [The Open House](experiments/open-house-inset.md) compared portrait framing choices.

The synthesis follow-up extends the existing sound case. No new model evaluation or general provider qualification is claimed.
