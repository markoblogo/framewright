# Ten portraits, one radio

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"radar-ten"} -->

An internal Radar follow-up to [Treg](treg-radar.md) and [CCM-01](character-continuity-manager.md). [AI Video School](https://www.tiktok.com/@aivideoschool/video/7714192921024630029) asked about ten characters over thirty seconds. [Sand AI](https://sand.ai/blog/magi-2) specifies reference capacity and output length. The published examples illustrate transitions. We did not generate footage with MAGI-2 or evaluate its accuracy.

## Would counting catch a substitution?

We staged three shuffles of ten archive portraits in a 30-second local H.264 file. Each portrait occupies a known slot. Compare the upper crop of each decoded tile against the ten source crops by minimum pixel distance. Check the orange receiver patch separately. A red-channel threshold falsely flagged a bright mask. Comparing the mean colour of a patch across three channels removed that extra hit in the four sampled frames.

| Zero-based frame | Occupied slots | Distinct images | Receiver ID |
| --- | --- | --- | --- |
| 51, starting lineup | 10 | 10 | 00 |
| 182, shuffle | 10 | 10 | 00 |
| 422, duplicate | 10 | 9 | 00 |
| 662, role swap | 10 | 10 | 01 |

Slot count is fixed by construction. The duplicate displaced 08. Checking the roster alone missed the misplaced radio. Keep a prop or role check alongside the roster when cutting across an obstruction. Exact reused crops only. New poses, costume changes and generated identities remain untested.

A 125-frame matched replay at 24 fps compared a held reference to the moving reveal. The still makes the original location easy to inspect but cannot show the handoff. Keep the reveal with the outlined destination. The small receiver label is harder to read than its colour. A short two-tone cue carried over a cut offers a second way to follow the operator. Audience comprehension pending.
