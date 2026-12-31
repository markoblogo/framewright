# A checkpoint in motion on a 16 GB Mac
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["unsloth-creative-studio", "blender-anything"], "case_id": "unsloth-motion-04"} -->

[Still image trial](unsloth-image-03.md) · [Tracked gate](line-blender-anything.md)

Can a local video model preserve a chase from one frame, and can it modify an existing clip? The reference was the original Blender composite A selected in the preceding comparison.

- Studio 2026.12.18, Apple M4, Wan 2.2 TI2V 5B Q4_K_M, 896 × 512, nine frames at 24 fps, eight steps, guidance 5, seed 711. Started via the local API after loading in the UI. Denoising finished in about 137 seconds. VAE decoding logged multiple memory failures and reduced tiles to 224 × 128. Cancelled at 342 seconds during decode. No video in the gallery. The progress display reaching 100% was insufficient evidence of completion.
- A 17-frame continuation request returned HTTP 400 because this Wan family takes no input video. Restyle is separate. Its local readiness check reported missing PyTorch and Cosmos3-Nano-Sim-Transfer weights. The installed setup code requires at least 31 GiB GPU working set for Q8 on Mac. No Restyle output was obtained.
- Studio rejected 320 × 192 with HTTP 422 (minimum area 450,560 pixels). Two separate calls to the bundled sd-cli outside Studio used the same weights, prompt and seed. Both were below the supported area. At 320 × 192 and eight steps the image broke into color bands by frame 3 (48 seconds for nine frames). At 384 × 224 and twenty steps legibility degraded early and bands overtook the scene by frame 6 (132 seconds for nine frames). Both size and step count changed, so neither effect can be isolated. Selected abstract frames became a six-second silent loop with eased blends and displacement.
- Local edit control. Projected two red warning pulses with the existing camera solution and protected foreground. Exact equality within the nonzero holdout was checked across 37 lossless frames before encoding. This edit retains source motion and solves a different task from prediction.

Keep the tracked plate for continuity. No general video quality ranking follows from this short probe. Review of the new light pass is pending.
