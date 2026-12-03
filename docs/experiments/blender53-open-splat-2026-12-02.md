# Blender 5.3: native splat import and offline reopen

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["blender"], "case_id": "blender53-open-splat-20261202"} -->

2 December 2026. Existing family **BLENDER53-COMPAT-01**, selected for the [Marble review](../productions/marble-portability.md).

The official Blender HQ DOGWALK PLY sample imported as a POINTCLOUD with 151,256 Gaussian splats. Position, scale, rotation, base radiance and spherical harmonic attributes were retained. Isolated Blender 5.3.0, build `02f0899d78e3`, ran on macOS arm64; the existing 4.5 installation was preserved.

The native scene was saved, independently reopened with Blender offline mode, and rendered as 48 frames at 6 fps: eight seconds, 480×270, CPU Cycles, eight samples. Exact frame counts, nonblank/motion samples and full video decode pass. A minimal relocated scene package also opens and renders frame 24. No external images are referenced. Native render wall time was 61.83 seconds; this is not a speed benchmark.

Initial sideways/upside-down previews exposed a source-axis mismatch. The final object rotates −90° about X. The low-sample picture retains grain, partial capture and edge cropping; this is a compatibility diagnostic, not final quality or calibrated colour/opacity validation. No actual Marble export, SPZ, USD, collision mesh, API or GPU path was tested.

The DMG mount was denied; the official verified bundle was extracted without mounting. Initial first-launch timeout and an indentation error are retained. Blender returned zero for that script failure, so the final driver uses `--python-exit-code 3` and verifies actual outputs. The initial slow Linux run was stopped; both final arms were amended to matching 6 fps/eight-sample settings before the final comparison. The 20-minute preparation cap was missed. Retries count as one case.

[Official sample and explanation](https://code.blender.org/2026/10/splatting-the-gaussians-into-blender/). This is a physical photo scan, not a Marble world. The ZIP contains no separate licence notice. DOGWALK project assets are published CC BY 4.0, but a scan-specific grant was not established. Rendered excerpts serve attributed technical commentary; the raw scan is excluded from delivery.

Five observations: labels distinguish the source; the camera visibly moves; saved geometry is stable; grain/crop remain visible; the camera and native scene remain editable. Owner creative/listening judgement is pending. Existing rankings and provider qualifications are unchanged. No paid calls, account upgrade, new ML weights or global stack replacement.


### Production revision 2

The owner returned the film for a clipped figure top and unsuitable presentation. The native camera now uses complete point-cloud bounds;both OS diagnostic passes were rerendered at 16 samples. All 288 native frames (including a separate 960×540 presentation pass) keep the coloured silhouette inside the image. Both 48-frame comparison panes retain signal. Earlier native-state comparison remains its original evidence;this revision adds image-space framing checks using the same revised scene file in both environments. Same case ID;no new trial or broader qualification. Owner acceptance pending. See the [film revision](../productions/marble-portability.md#owner-directed-picture-revision--v2).
