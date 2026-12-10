# Sand3D: wave-phase field in an ecological cutaway

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["sand3d"],"case_id":"sand3d-reef-wave-phase-20261209"} -->

9 December 2026. One bounded follow-up to SAND3D-01, using the previously untested native `waves` height function in a selected science explainer. Retries, stills, cold checks and the completed film are not additional trials.

## Executed question

Sand3D 1.7.0 at revision 07f0e41d9c1cba1edd36e9cd4c76e27f11541e5d, with existing Blender 5.3.0 on Apple Silicon. Native phase field controls a 161×81 water grid (13,041 vertices). A retained Python adapter advances phase and updates mesh vertices; Blender renders the authored island, birds, fish and illustrative nutrient markers. This is a geometric water surface, not fluid physics, geographic reconstruction or nutrient-transport simulation. The adapter owns animation; a saved .blend pose alone is not the full motion recipe.

Phase 0/360 maximum difference: 0. Phase 90 mean height difference: 0.4913584. Wavelength revision changes the field (mean difference 0.4223246). Values are finite and bounded. Frame 73 repeats exactly; a cold .blend reopen preserves the 13,041 water vertices and their retained hash. Native 12-second render: 960×540/24 fps; final film adapts it to 1280×720/30 fps. This does not qualify native 720p30 export, hydrodynamics or comparative performance.

## Observations

- Readability: the island/reef cutaway and gold path were inspected in sampled native and encoded frames. Explanatory captions stay outside player controls.
- Motion: native wave-phase motion, authored wing beats, swimming fish and moving nutrient markers; the latter are independent explanatory animation, not Sand3D simulation.
- Drawing stability: deterministic mesh and repeat/cold-reopen checks passed in this scope.
- Artifacts: an initial water box occluded the island; replaced with a closed wavy surface and smooth normals. Initial palm-like tubes were replaced with stylised broadleaf crowns. Explicit child visibility corrected the rat group. Blender emitted an SRNA cleanup warning at exit; output/checks completed with exit 0. No broad stability claim.
- Controllability: phase and wavelength are explicit inputs; repeated frame hash and cold mesh preservation checked. Native scene and complete time adapter retained privately.

Owner creative/listening evaluation is not recorded. No ranking promotion or family closure. Existing editorial-graphics and editable-montage profiles reviewed; ordering unchanged. No paid calls, installation or model download; compute and active labour unpriced. [Film case](../productions/ai-rats-reefs.md).

[Official repository](https://github.com/Sandflow-ai/sand3d) · [API](https://sand3d.sandflow.ai/api.html)
