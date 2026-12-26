# Open Maker and Blender · pivot latch
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["open-maker","blender"],"case_id":"open-maker-latch"} -->

26 December 2026 · Studio pilot. One paired trial with a STEP follow-up. Owner approved the v2 episode for YouTube packaging. [Radar v2 on YouTube](https://youtu.be/hdlZutdBkNY).

[Open Maker 0.1.6](https://github.com/afterlight-engineering/open-maker/tree/1c65f69d103ffdc5134aac39b61fc2a0c84b7d9c) ran locally on macOS using its supplied web assets, Python 3.12 and native sandbox. The operator wrote build123d code for Open Maker and a separate mesh/Boolean recipe for Blender 5.3.0. No in-app prompt provider was evaluated.

| Check | Open Maker | Blender |
|---|---|---|
| Lever 50 → 66 mm | Parameter slider, keeper linked | Rebuild via bpy, keeper linked |
| Assembly bounds in mm | 59 × 38 × 13 → 75 × 38 × 13 | Same |
| Lever motion | Named part, 90° turn | Keyframed rotation and exploded view |
| Part isolation | Downloaded ZIP with four named STLs | Four independent objects in native scene |
| Review at 320 × 180 | Travel clear, fine UI text needs a crop | Part colours distinguish pin and lever |

Blender reimported both combined STL variants with one unit per mm. Each separated into four loose components. Per-component bounding dimensions agreed within 0.01 mm. Matching bounds do not establish identical surfaces. The print ZIP put the lever bottom at Z=0 instead of Z=4.5 mm. The imported meshes had no animation. Restored the height, pivot, colours and keyframes in a separate hybrid file. Both native and hybrid projects reopened at frames 1/70/115/180 with the expected angles 0/90/90/0 and lever bottom heights 4.5/4.5/17.5/4.5 mm.

Use Open Maker for parameter changes, early assembly views and export. Use Blender for shot timing, staging and finished motion. The initial and repeat runs had different startup and export boundaries, so no speed ranking. The app flagged 0.5 mm keeper play. No physical print, durability or mechanical safety validation.

Private studio folder `experiments/open-maker` contains models, recordings, measurements and a silent 17.8-second retimed comparison. Browser recording and frame-by-frame Blender UI capture have different time bases.

### Follow-up · STEP placement and names

Read the same 66 mm STEP export independently with Open CASCADE via cadquery-ocp-novtk 8.0.1.1.0 and STEPCAFControl. Four named top-level shapes survived. Z bounds in mm were Base 0–4, Pin 0–12, Lever 4.5–9.5 and Keeper 0–13. The lever in the print ZIP spans 0–5. Keep STEP alongside the print files for placement reference. This checks positions and names only, without testing Blender STEP support, joints or animation transfer.

Private production evidence in `productions/maker` includes step.py, edit/step.json, capture/Step.webm and a narrated English review. Three.js reads the actual ZIP meshes for explanatory shots. The STL-to-Blender fix was performed separately.

### Production decision · Radar v2

The side view of the actual ZIP geometry exposes an overlap that overall dimensions miss. Show the common datum and part heights when comparing exports. UI captures were retimed, so they do not measure execution speed.

Owner found AI-logic distracting in v1. The accepted v2 uses the quieter instrumental layers from the Cyberfirm studio arrangement without percussion or cues, about 19 dB below dry narration by full-program RMS. The Blender loop now has more space above the second line and no underline. These are editorial revisions within the pilot.

Private package `productions/maker/youtube` contains the accepted 81.33 s MP4, English SRT, cover and publication copy with the Open Maker repository link. No physical prototype was tested.
