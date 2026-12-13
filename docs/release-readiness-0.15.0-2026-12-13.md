# Framewright 0.15.0 · review record · 13 December 2026

[Candidate scope](release-notes-0.15.0.md) · [Previous release](release-notes-0.14.0.md)

| Question | Evidence | Limit |
| --- | --- | --- |
| Did the studio use the local capability on real work? | Agent 0.1.1 returned eight frames and a sheet for each of two [Glass Transit](productions/glass-transit.md) edits. Independent controls and recovery are described in the [method](methods/tonfeld-local-review.md). | The sampled frames establish inspection, not causation for every revision. |
| Did a preflight change the edit? | The [cadence film](productions/frame-cadence-pilot.md) caught a two-pixel overflow before delivery. The caption moved up and 658 frames of 3D were checked. The accepted master matches the retained candidate. | The owner still found hand anatomy problems in [another film](productions/radar-handles.md). Retain that rejection. |
| Did a failed route matter? | [The proxy study](productions/radar-proxy.md) showed why frame dimensions alone cannot identify the original. [The transparency test](productions/radar-alpha.md) kept a fallback after the browser results differed. | Both conclusions apply to the tested configurations. |
| Can we account for production effort? | [One frame-counted timeline](audits/radar-2026-12-13.md) separates local work, reused material and unknown costs. | No labour savings, hourly rate or universal cost per minute inferred. |
| Is the selection reader ready for its scoped use? | A packaged Preview 0.20.0 test verified import, replay, restart and removal of the selected source. | New-film selection adoption, the full browser and a TONFELD release remain separate. |

## Candidate checks

The initial offline run exposed stale catalogue example counts, an outdated
current-source manifest and a reproducible 45-second media fixture timeout.
We compared the same 16 kHz mono test at 32, 48, 56 and 64 kb/s. On the test
Mac with FFmpeg 9.1, the 64 kb/s path timed out. The 48 kb/s case took under
one second in the isolated comparison and all 19 media tests then passed.
The comparison covers synthetic cues only.

Run the full offline suite, standalone archive smoke and exact-head CI before
merging. Treat a review decision, a merged commit and a published tag as separate
events. Verify downloads and the Pages fallback after publication. Do not copy
historical model results to this revision.
