# Framewright 0.16.0 · Creative Production Engine

[Experimental prerelease published 18 December 2026](https://github.com/markoblogo/framewright/releases/tag/v0.16.0) · [Readiness](release-readiness-0.16.0-2026-12-18.md) · [Published builds](https://github.com/markoblogo/framewright/releases)

A part turns into its line drawing while the camera moves closer. If the two crops drift apart, a single rim briefly becomes two. This release documents how a transition from [Keytremor](experiments/keytremor-match-20261215.md) survived a change of subject on [Radar 15](audits/studio-2026-12-16.md).

## Try the transfer

1. Choose an image and a drawing made from the same view. Record their source dimensions, usage rights and the point that must stay fixed. If the viewpoints differ, align them first and check several edges.
2. Keep the crop, easing and blend functions together. Express the anchor as fractions of image width and height. The second production moved it from (0.65, 0.695) to (0.54, 0.42).
3. Make two 143-frame edits at 24 fps. Use the same travel, zoom from 1.18 to 1.83 and blend timing. In A shift the drawing crop horizontally by 4.6% of source width. In B apply the same transform to both layers.
4. Decode both exports. Compare frames 0, 28 and 49 before the difference is visible. Inspect the rim at frame 71 and sample the end of the move from frame 96 through 142. In the reviewed shot A split the rim and B kept it continuous.
5. Keep the new anchor, source identifiers, dependencies and review decision with the shot. Use fresh controls for geometry changes. The measured displacement belongs to this control.

## Other changes since 0.15.0

- [Titanic](experiments/titanic-astra-20261218.md) preserves the floor sequence while cutting eight seconds from a recorded lift ride. Confirm capture readiness and inspect the decoded dimensions.
- [Portrait captions](experiments/robot-dogs-20261218.md) move clear of the wheels. [Cybercab](experiments/cybercab-20261218.md) times a reversal to a foreground obstruction.
- The [delivery builder](../skills/video-production-router/scripts/delivery.py) checks Shorts titles and records TikTok copy issues. Radar tests isolate temporary paths on macOS.
- The [catalogue](public-evidence.json) contains 331 film records and 334 trial records. The review ledger covers 418 tools. Discovery alone does not qualify a production route.

## Distribution

The standalone router ZIP contains the skill, its scripts and references. The example media, external tools, models and TONFELD are separate. The [MIT licence](../LICENSE) covers the project code. Check each input and dependency separately. Current model evaluation has not been performed. No general timing, cost or quality gain is claimed.
