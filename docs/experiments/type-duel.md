# Type Lab · One word, two entrances
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["cinetic","openmotion"],"case_id":"type-duel"} -->

21 December 2026. Can a longer title keep the same reading window? In an original silent eight-second ident, replace SIGNAL with PROTOCOL after ZERO. Keep Arial Regular at 120 px, a fixed baseline per composition, palette, footer and 960 × 540 at 30 fps. Cinetic's title helper rejected the initial weight 900. Use regular for both. The two entrances are deliberately different.

- [Cinetic Studio](https://github.com/Leonxlnx/cinetic/tree/3f7836b/skills/cinetic-studio) used title and divide with Skia, HarfBuzz and FFmpeg. Each word splits across one moving seam. The two runs retained a 96-frame settled interval, frames 100–195.
- [OpenMotion](https://github.com/nexu-io/openmotion/tree/fcbaa2b) used versioned local project edits and serial native exports of a Canvas / GSAP letter reel. An early entrance drew over ZERO. Gate the second word before comparing both edits again. The settled interval changed from frames 110–195 to 115–195. Two additional letter delays consumed five frames. Scale the stagger to a fixed entrance duration for strict cues. Local Node 22.14 lacked registerHooks. A fresh workspace on Node 26.11.1 worked.

Inspect the full set of 240 decoded frames per final export. Settled means the contiguous interval around frame 150 with over 98% intersection over union of red-channel masks above 160 inside rows 100–409, zero based. This measures shape stability, not audience reading speed. Both words fit. Peak per-frame mean absolute channel differences between revisions in the two protected strips (rows 0–94 and 415–539) were 0.205 and 0.212 out of 255 respectively. No visible footer displacement. Lossy encodes differ.

Cinetic measured 0.537 / 0.364 seconds from layout through encoder exit after imports. OpenMotion measured 12.47 / 7.81 seconds from export request to observed completion including checks and polling after repair. Different timing boundaries and designs preclude an engine speed ranking. Retain the split for fixed-duration titles and the reel for a code motif. No general tool promotion or owner preference. The silent comparison and quarter-speed extract are review material for one trial.

## Type Lab 01 — film follow-up

The 188.1-second English review combines this comparison with [beat typography](type-beat.md) and [the QuadLab spot](type-quadlab.md). The OpenMotion retest bounded the total stagger at 0.415 seconds across seven gaps. Under the same 98% mask check, PROTOCOL held for 85 frames (111–195 inclusive), recovering four of the five lost frames. Recheck replacement words after bounding the stagger. This is a revision within the existing comparison. Decode and browser review checks passed.

Owner report — Type Lab 01 (188.1 s) accepted for picture and sound. No individual design preference inferred. The YouTube package passed local checks. Owner reported [publication on YouTube](https://youtu.be/UEegFGJbiRE).
