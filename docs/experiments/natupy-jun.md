# Does the shirt follow the body?

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["natupy","blender","ffmpeg"],"case_id":"natupy-jun"} -->

[Film](../productions/natupy-jun.md) · [NatuPy source](https://github.com/mino-minomushi/NatuPy/tree/1a670c3200bfa291daf37f8d082a164c81fd90ea)

The adult Jun03 Blender proxy has separate body and top meshes. We repeated a synthetic 68 mm vertical stride with lateral sway. Rotation and arm inputs to the solver were zero. We held the model setting at 400 mL and measured the final cycle of eight. N3 is a solver point. The orange marker tracks a projected garment vertex.

Moving only the body gave little visible change under the top. Applying weighted offsets from 19 points per side to both meshes made the fold move. Influence tapers at the waist and shoulders. The supported preset gave a left N3 vertical range of 20.71 mm at 120 Hz versus 58.58 mm without support. At 30 Hz the supported range was 20.04 mm. This comparison concerns a simulation preset, with no garment validation or cloth collision test.

Keep the supported 20-frame shape-key bake for blocking. Blender 5.3 reopened with body and garment keys verified at frames 1, 6 and 11. The sleeves, hands and center seam need work. FFmpeg assembled the two cuts and decoded both. Compare at quarter speed with the chest locked, then return to full speed before choosing a take.

## When to use this setup

Use it for secondary motion on an editable adult avatar with a visible soft garment. Animate the primary action first. Transfer the supported preset to body and garment, hold straps and hard props outside the influence area, then inspect the result at delivery speed. Keep the simpler take when the change does not read. A stop or load transfer still needs its own test. The running trial did not cover breathing, contact, rigid armor, cloth collisions or motion recovery from finished footage.
