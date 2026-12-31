# Can a generated checkpoint survive a moving shot?
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["unsloth-creative-studio", "blender-anything", "minimax-h3-image-edit-toolkit"], "case_id": "unsloth-image-03"} -->

[Studio](unsloth-speech-01.md) · [Tracked gate](line-blender-anything.md) · [Snapback](snapback-squad.md)

One local image trial on a bridge chase. The target was a readable MASS LINE 07 sign with the two runners and railings intact.

- Studio on an M4 with 16 GB ran FLUX.3 Klein GGUF UD-Q4_K_XL. The two completed runs used seed 1938044099 and 16 steps. Text to image at 896 × 512 took 305 seconds excluding download. It produced legible lettering but looked along the bridge instead of across it.
- Stopped the larger UI edit at step 1 after about 294 seconds. A separate 512 × 288 edit via the local Studio API took 207 seconds. It spelled the sign correctly but shifted both runners and rebuilt the rails. Different sizes and workflows prevent a speed comparison.
- Adaptive Snapback without SAM aligned the background on the small still. Below row 156 the share of pixels with mean absolute RGB error above 10 on an 8-bit scale fell from 55.3% to 13.0%. Inside the foreground mask it fell from 89.8% to 83.6%. This measures change from the input, not identity or aesthetic quality.
- A is the existing Blender gate. B uses the text-generated sign and C uses the edited sign with digital numerals. Projected each texture onto the existing camera solve with foreground protection. Across 37 frames per variant the lossless composites preserved the baseline outside the feathered matte exactly. Only the local projection was tested in motion.

Keep the tracked gate for continuity. Reuse Studio for lettering candidates. The owner preferred A, the original tracked sign, over both generated variants. No full-resolution edit or generated video was evaluated.
