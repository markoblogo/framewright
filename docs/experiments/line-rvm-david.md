# Human mattes and directional fill on four clips

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["robust-video-matting","microsoft-david"],"case_id":"line-rvm-david"} -->

Internal compositing pilot. Compare [RVM MobileNetV3](https://github.com/PeterL1n/RobustVideoMatting) recurrent alpha with [DAViD](https://github.com/microsoft/DAViD) multi-task segmentation. Test a new still background, a cool directional fill shaped by relative depth and surface normals, and a gentler fill on the original plate. The last variant gates the light by both masks and blends 22% of the previous light field. No camera solve, physical light recovery or generated frames.

Four 1280 × 720 excerpts, 48 samples each at 24 fps. Nearest source frames, state reset between clips. RVM uses a 0.375 downsample ratio. DAViD uses replicated square padding and the model's actual 512 × 512 input. Fixed depth range per shot. Compare binary masks at 0.5 by mean per-frame intersection over union. Agreement is not accuracy. There are no labelled masks.

- Hand near face — separate fingers survive the move. Try a short replacement shot.
- Relay — the second face becomes translucent and segmentation cuts into the tablet. Preserve the source plate.
- Group — the people survive but the table disappears. A keyed table edge and a local cyan holdout restore the tabletop and glasses. Check wrists at contact.
- Smoke — both masks lose distant silhouettes. Keep atmospheric occlusion intact. No reliable individual crowd layers.

Mean mask agreement in the order above was 98.8%, 85.6%, 93.7% and 66.6%. The missing table shows why agreement alone cannot approve a composite.

Local ONNX Runtime CPU run, five intra-op threads, concurrent screen capture. Median timed call including input conversion was 47 ms for RVM and 1,039 ms for DAViD across 192 samples. No GPU benchmark. Recheck hair edges, prop occlusion and light stability before editorial use. No owner decision recorded.
