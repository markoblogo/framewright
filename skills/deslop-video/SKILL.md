---
name: deslop-video
description: Review and recut repetitive or hard-to-read video scenes using existing footage and matched before/after playback. Use for generic AI-looking edits, competing overlays, repetitive visual grammar or unclear evidence. Excludes product UI redesign, prose-only cleanup and publishing.
---

# Deslop Video

## Decide what the viewer should notice

Watch the sequence once at normal speed with audio, then muted. Write one question a viewer should be able to answer after one pass. Find the first frame that actually supports the answer. Look at the adjacent cuts and two recent pieces for reused layouts, footage and gestures. Keep recurring series cues, intentional silence and useful repetition.

Use a short decision record per scene.

- **Source** — revision, half-open frame range, frame rate, spoken cue, stock or project asset.
- **Problem** — what competes with the evidence, when and at what viewing size? If nothing does, keep the shot.
- **Lock** — exact words, numbers, units, denominator, attribution, identities, chronology, caption space and accessibility constraints. Mark any unresolved rights.
- **Change** — choose a single visual hypothesis and predict an observable gain. Record what the alternative might lose.

## Choose a treatment from the material

Start with the unflattened source, existing stock and experiment logs. Check the project's arsenal and recent-use record before selecting an approach. Never invent missing frames, interactions or measurements. If source evidence cannot be recovered, narrow the claim or flag the gap.

- For a fleeting physical detail, keep the spatial relationship visible. Lead the eye from the cause to the consequence. Label a hold or replay when duration could mislead.
- For a count, reconstruct the relevant population from the data. Keep groups and exclusions legible. Mark membership by shape as well as color. Avoid changing the denominator during a reveal.
- For an image comparison, register the views to the same moment and scale. Point out the measured region. Distinguish an illustrative overlay from raw data and a multi-frame average from a single frame.
- For a stalled sequence, try a change in viewpoint, practical insert, purposeful silence or timing before adding decoration. Reusing the same new trick in every shot defeats the purpose.

These are options. A working title, graphic, pause or brand device stays when it helps. Never extend a UI style ban to a film by default. Keep original screenshots intact as evidence, and distinguish editorial graphics from captured controls.

## Compare and decide

Work on copies. Extract a constant-frame-rate excerpt with the original sound. Render a picture-only alternative at the same size, rate and frame count. With Python 3, FFmpeg and ffprobe available, run:

    python3 scripts/pair.py original.mov revision.mp4 comparison.mov

The helper plays the original then the revision at full size with the same decoded sound repeated. It inserts no labels or pauses. Keep the order clear in the viewing note. Use a fresh output path outside the repository. If the experiment changes pacing, define a common in/out point first. Never stretch audio to force a match.

Inspect the transition, first and last frames, the spoken cue and the smallest intended player with captions enabled. Recheck all values and source labels. Compare at full size in sequence before using a split view. Ask the original question without giving the answer. Log lost context, timing or fidelity alongside any gain. Keep, revise or revert each change separately. Technical parity cannot establish comprehension or owner approval.

Preserve recipes, edit decisions, source ranges and real screen recordings when requested. Do not overwrite an accepted master or publish a test. In Framewright link the test to the existing trial and separate technical checks, operator observations and viewer decisions.
