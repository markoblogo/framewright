# Snapback on three ZERO shots
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["minimax-h3-image-edit-toolkit"],"case_id":"snapback-squad"} -->

Internal pilot on existing Zopia takes from [The Squad](https://youtu.be/riRFRXn_eD8). We ran the original [AdaptiveSnapback node](https://github.com/EfimPetelin/MiniMax-H3-Image-Edit-Toolkit/blob/a2db0d08da/snapback/adaptive.py) with local PyTorch and OpenCV, with placeholders for unused ComfyUI services. SAM was off. No inference, weights, host integration or new generation. This checks the change detector and compositor only. No upstream code is included here.

## What changes when the background matches?

For each take, run 48 consecutive 1280 × 720 frames at 24 fps twice. A uses the tunnel key frame or the first tile of the supplied nine-image storyboard. B uses frame zero of the corresponding generated take. Use identical frames, working size, masks and default cutoff 0.05, alignment enabled, dilate 10 and feather 20. The unchanged input control returned an empty mask and identical pixels.

Local control: adapt the V27 smoothstep matte to a fixed 40-pixel soft boundary, using the same aligned input. This is a new comparison, not a reconstruction of the published edit. The hybrid takes the greater of the two alpha values per pixel. The approved cut is shown separately for editorial context.

| Shot and zero-based take frames | Mean alpha outside local window, A | B | Mean alpha across whole frame, B |
| --- | ---: | ---: | ---: |
| Tunnel 17–64 | 1.203% | 0.675% | 14.443% |
| Trays 10–57 | 38.548% | 15.501% | 28.750% |
| Arcade 17–64 | 71.005% | 0.033% | 16.485% |

Measure the mean weight of the aligned generation where local alpha is zero, averaged over all 48 frames. This is not an error rate. The local mask preserves that area exactly by construction. A changed reflection there can be desirable. Replacing the plate with frame zero preserves the generated environment rather than recovering the original artwork.

## Reuse decision

- Tunnel: a reasonable automatic first pass with the original key frame. Check hands, reflected legs and isolated mask spots. The local window is preferable when the background must be exact.
- Arcade: start with a matching plate. The first tile changes the framing enough to select most of the scene. The matched mask has gaps inside the figures. Use a protected local core when movement must survive.
- Trays: retain the approved editorial cut. No mask repairs the merged tray rims. Mean absolute frame-to-frame alpha change rose from 0.80 to 4.15 percentage points when switching plates. This measures mask motion, not perceived flicker.

At the arcade F41, raising the cutoff from 0.025 to 0.15 reduced outside weight from 96.0% to 14.6% on the storyboard plate, but also discarded more interior changes. Test the reference before adjusting the threshold. No temporal tracking or viewer preference test. The next useful check is on a genuinely localized edit with a separate moving shadow.

## Street control for the [comparison film](../productions/snapback-film.md)

Would a difference mask isolate pedestrians when the camera also sees changing lights? We reused the arcade window and detector settings on a wet Times Square shot (Mixkit 4332). The reference was the frame at 4 seconds. At 30 fps we sampled offsets +1, +3, …, +47, giving 24 masks. Mean mask weight outside the window was 34.01%. Bright signs and their reflections appeared alongside pedestrians. We had no ground-truth pedestrian labels. The number describes coverage, not segmentation accuracy.

Use the mask to locate changes. For an actor-only edit, review signage and wet surfaces separately. For a sign replacement, retain the corresponding reflection if the light should change with it. This control extends the same comparison suite. It adds no separate tool qualification or counted trial.
