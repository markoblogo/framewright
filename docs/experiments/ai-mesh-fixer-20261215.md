# AI Mesh Fixer 1.3.1 · Repair and slicer checks
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ai-mesh-fixer","prusaslicer","blender"],"case_id":"mesh-preflight-20261215"} -->

[Published review](https://youtu.be/0kKTOuxO86U) · 15 December 2026 · [AI Mesh Fixer](https://superhivemarket.com/products/ai-mesh-fixer) · [PrusaSlicer](https://github.com/prusa3d/PrusaSlicer/releases/tag/version_2.9.8)

We ran the Blender 5.3 add-on locally in 3D Print mode, then compared three pairs of STL files in PrusaSlicer 2.9.8. Each pair kept its orientation and 100 mm longest side. We used a 0.4 mm nozzle, 0.2 mm layers, 15% infill and no supports. Times below are single-run slicer estimates. No physical prints were made.

| Case | Repair result | Slicer result |
| --- | --- | --- |
| [Slot gauge](https://youtu.be/0kKTOuxO86U?t=49) | One missing face closed in 2.7 s. Four boundary edges fell to zero. All six centre rays passed through the 0.4–8 mm slots. | Bridging warnings cleared. 2 h 08 min to 1 h 31 min. |
| [Suzanne](https://youtu.be/0kKTOuxO86U?t=144) | Four openings closed. | 317 to 360 distinct heights. A path returned at Z = 42 mm. Overhang and adhesion warnings remained. 2 h 16 min to 2 h 22 min. |
| [Jun’s early arm study](https://youtu.be/0kKTOuxO86U?t=216) | 4,915 duplicate vertices merged. The report said watertight. Connected STL components counted by shared coordinates fell from seven to two. | A separate 6.24 mm piece began 24.18 mm above the bed. The slicer flagged a floating part. 54 min 43 s to 54 min 35 s. |

## Reuse
Keep the source asset and repair a copy. In Blender, use Analyze, Fix Selected and Compare with Keep Original enabled. The original appears on the right. Export and reopen the STL. Inspect each disconnected shell against the design before deleting anything. Compare G-code paths at equal Z heights because missing layers shift the indices. The review uses Framewright’s path viewer. Restore Original worked on the demonstration plate.

Treat animation and print preparation separately. This trial established neither rig, texture or UV preservation nor physical tolerances or strength. The review used different models from the earlier Hi3D film. The owner accepted the technical content and published the revised review. No episode shot was approved by this test.
