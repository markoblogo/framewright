# Blender: isolated roll change and the source-window cost of levelling
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["blender", "ffmpeg"], "case_id": "horizon-blender-roll-20261205"} -->

5 December 2026. PARAM-SHOT-01 extension; one prospective original-scene case on retained Blender4.5.15LTS Workbench,build5afeabba6097. Four8s1280x72024fps native renders and saved scenes: A translated level camera,B same camera path with0–18degree roll,C fixed camera/moving object,D roll-only0–36degrees. Digital zoom controls for the separate analysis case derive from these renders.

Native scene checks preserve A/B camera translations,lens,actor world matrices and mesh digest. Out-of-order reset frames1,97,30,192,60,97 reproduce native poses;fresh independent reopen of saved A/B reproduces stored poses. Actual render elapsed148.07s,sampled parent RSS688521216B,under the predeclared1600MB/600s cap. Child/GPU/aggregate peaks and labour unmeasured. An initial monitoring-script syntax error occurred before rendering and was corrected;not an extra case.

Eight-second comparison analytically undoes known roll and scales enough to exclude empty corners. Source-window mask has zero invalid pixels across192frames. Five sampled alignments to the unrolled control favour the correct inverse sign over the opposite rotation. Lossy encoded/resampled comparisons are not exact pixel identity. At18degrees the chosen16:9 transform plus1.005overscan requires1.50792xzoom and retains43.9787percent source-frame area. This is specific 2D geometry,not a universal stabilization loss or measured Gyroflow performance. The source window is outlined and excluded edges dimmed;both panes move continuously.

Real-source admission is separate:official Gyroflow demo links supplied a34.005sGoProHero6original,2704x2028,with gpmd telemetry. GPMF parsing found33GYROblocks/6567samples and33ACCLblocks/6567samples. Container/samples are present;sync offset,lens profile and rolling shutter were not calibrated. The800x450web preview has no gpmd stream and is not interchangeable with the full34soriginal. Native Gyroflow was not installed or run;no measured stabilization claim is made.

Readability: English captions,source window and live numbers inspected. Motion: original city camera/actor motion in both panes. Drawing stability: sampled native reset/reopen and state invariants pass. Artifacts: simplified Workbench look,resampling and crop are explicit. Controllability: isolated roll edit,saved scenes and bounded render. Owner creative review pending. Zero provider spend;no physics/physical-camera qualification,ranking or provider promotion.

Sources: https://www.blender.org/ ; https://github.com/gyroflow/gyroflow ; https://gyroflow.xyz/demo/ ; https://docs.gyroflow.xyz/app/getting-started/basic-usage/stabilization .
## Owner acceptance and full-film reuse

Owner5December2026 accepts both exact8s preparation pilots and authorises the [full English film](../productions/horizon-crop.md). Earlier pending statements describe the initial trial closeout. Full-film creative/listening review remains separate;limits and trial counts unchanged.
