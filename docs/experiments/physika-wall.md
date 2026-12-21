# Blender Lab · The 90-block drop
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["physika","blender"],"case_id":"physika-wall"} -->

21 December 2026 · One paired experiment and one accepted landscape film. The owner accepted picture and sound on the first review. The owner reported [publication on YouTube](https://youtu.be/Ns_p8FI8r5s).

## Question and control

Which simulation gives a higher rebound, and which sends a loose block farther from its start? Compare Blender 5.3 Rigid Body World against [Physika](https://github.com/voyager-so/physika) 0.3.0 standalone on Apple Silicon. Replay the exported positions and rotations as Blender keys under identical lighting and a 35 mm camera. The two Blender viewport recordings show staged assembly and playback. The add-on and bonded fracture were outside scope.

Stack ten rows of nine 1 kg boxes measuring 0.80 × 0.42 × 0.40 m. Use 0.802 m column spacing, alternate row offsets of ±0.20 m and no mortar. Drop a 65 kg sphere of radius 0.75 m from (0.14, −0.095, 7.30) m. Match gravity −9.81 m/s², friction 0.5, restitution 0, linear and angular damping 0.04 and 0.10, ten substeps and ten iterations. Record 120 frames at 24 fps.

| Observation | Blender | Physika |
| --- | ---: | ---: |
| Largest displacement from start through frame 18 | 54.2 mm | 15.9 mm |
| First sampled sphere overlap | 19 | 19 |
| Peak sampled sphere versus box overlap | 41.7 mm | 32.1 mm |
| Peak sampled box versus floor overlap | 41.3 mm | 18.5 mm |
| First rebound peak, sphere center above floor | 6.10 m | 5.53 m |
| Blocks over 0.40 m from start at frame 120 | 15 | 13 |
| Largest final 3D displacement | 6.14 m | 9.41 m |

Transform the sphere center into each box's local coordinates and subtract the distance to the nearest point from the radius. Check saved frames only. Continuous contacts and full block-pair intersections were not measured. The overhead view plots XY, while the final numbers include Z and measure displacement rather than path length.

Three repeat runs per engine reproduced rounded drift, maximum final displacement and block count. Bake calls took 0.504, 0.021 and 0.018 s in Blender and 0.526, 0.293 and 0.295 s in Physika. Warm state, concurrent renders and different cache writes prevent a speed ranking. Reopened caches matched. Reopened Blender playback positions matched the retained transforms for all 92 objects across 120 frames.

## Reuse

Select Blender for the higher rebound or Physika for a longer throw in this setup. Inspect the unsupported top corner before impact. Keep a second overhead view because the front wall hides debris. Retest after changing mass, support or bonding. The original timing and geometry are editable. A wider camera fixed clipping at the release point. No universal accuracy or speed winner.

The 1280 × 720 master passed full decode, separate caption delivery, browser playback and download hash checks. Creative acceptance covers the film only. No additional paid operations were recorded. Active labour, power and shared costs remain unknown. A future commercial pilot needs start and stop records for each active operation, separate from concurrent machine work. Check third-party asset and software terms before external redistribution.
