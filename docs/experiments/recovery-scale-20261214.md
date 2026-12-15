# A fixed camera move and three scene scales

<!-- framewright-accounting: {"kind": "executed_trial", "case_id": "recovery-scale-20261214", "tool_ids": ["three-js"]} -->

14 December 2026 · [Radar 03](../productions/radar-scale.md)

Three matched 192-frame passes on the Recovery set at 1280 × 720. Three identical first JPEG hashes. Projected relative travel of the headrest against a jamb was about 380, 95 and 24 pixels.

[Atlas scale anchors](https://worldlabs.ai/blog/atlas-paper) inspired the experiment. The published illustration uses 0.3 scene units. Our local Three.js r187 demonstration uses a nominal 0.30 m leftward move, a 23 mm lens and 36 mm sensor width. For room factors 0.25, 1 and 4, dividing camera translation by the factor reproduces the projection of uniform scaling about the starting camera. Distances are measured in the full render before shrinking the comparison panels. Preserve a known size before a deliberate change in scale. This is neither an Atlas run nor a perception study.
