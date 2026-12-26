# Jun · GNM Head versus Humanoit
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["google-gnm","blender"],"case_id":"jun-gnm"} -->

Can a neutral head preserve the character across different shots? [GNM Prediction](https://github.com/google/GNM/tree/69a73d4e70c0daacdb2af9e71cc8e52260868781/gnm/prediction) ran locally on macOS arm64 with Python 3.12. V4 Head, ViT Large landmarks and GMR found one face in each of three ZERO frames. Each mesh had 17,821 vertices and 35,324 triangles. We averaged the identity vectors for a fourth mesh and reset pose and expression. That average is a studio experiment. Inputs are related shots, not independent ground truth.

Blender 5.3 rendered 0°, 35° and 90° views of three estimates, their mean and the [prior builds](jun-blender-fit.md) with common lighting, material and orthographic camera. Initial shoulder-based scaling made GNM look small. Adjusted the display scale for similar crown-to-chin height. Hair and textures hidden. Eyes lack iris detail. The two Humanoit bases look similar. Manual fitting changes lip width and chin. GNM gives a fuller jaw and less prominent nasal bridge in profile. The third input changes lower-face length. Keep separate meshes for review. No likeness score, owner preference, animation test or rights clearance. Timing and cost unknown.

## Portrait follow-up

Can the mean head carry the character’s look under the same hair and lights as the hand-adjusted Humanoit 03? Project frame 13 onto the face with a feathered mask. Assign separate eye materials. Retain the previous armature, fit the bob once and use that geometry on both heads. Inspect 0°, 35° and 80° at 720 square in Cycles. The initial transfer lost hair and eyes after the armature was removed. The next profile exposed scalp. A wider bob and dark underlayer improved coverage. The projected portrait retains the brow shape and mouth contrast, but also brings the source shadows into the render. Review other frames before attributing resemblance to geometry. Keep this as a static look study. Motion remains untested.

### Portrait review

The owner rejected both finished portrait studies for Jun. GNM looked closer to the reference than Humanoit 03. Neither likeness was accepted for ZERO. This judgment covers these renders only.

### Matched camera follow-up

For the [accepted comparison film](../productions/jun-gnm.md), render 80 frames per head along the same camera arc from −18° to 80.75° in 1.25° steps. The hair and camera match. Only GNM uses the projected portrait. The near-front likeness benefits from the source image, while the turn exposes differences in the lower face. Keep the setup for shot planning. This is camera movement around static heads. Reserve a separate scene before any future likeness study.
