# Clipstral: real CPU video retrieval on selected studio clips
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["mistral-multimodal-embed","ffmpeg"],"case_id":"clipstral-cpu-retrieval-20261204"} -->

4 December 2026. Owner-selected SOURCE-01 visual-media extension for Radar E02. One case includes prerequisite preparation,stopped initial loading,staged CPU adaptation and actual retrieval;they are not separate trial counts. No complete-film case or provider ranking promotion. No paid call,external source-media upload or publication.

## Fixed input and method

Official Mistral-Multimodal-Embed-1B revision bfdaf7bd6fd65a1c3c5cbb3cecf884ce153751ff,Apache2.0. The2,483,290,508-byte weights pass the Hub LFS SHA256. Existing PyTorch2.15 is reused read-only from the studio runtime;an isolated shared Python3.14 environment adds Transformers5.23.0,torchvision0.29.2 and Pillow13.0.0. This Python version is a locally executed extension of the publisher's documented setup,not a claim about their test matrix.

12 four-second clips have generic VID names. They combine actual browser recordings of Erosion/GoldenLine with owner-supplied real robot footage. They are selected related examples,not12 independent benchmark samples. VID_004 is a deliberately frozen canyon frame;VID_012 crops out the ball. Seven queries and expected sets were frozen before inference;source contact review corrected a humanoid/robot-dog label before model output. Assessment labels,filenames and transcripts are not passed to the encoders. Original burned source text can remain visible;this does not isolate OCR from visual semantics.

Native unmodified feature methods run on CPU float32,16 evenly sampled frames,decoded448×252 then224px keep_ratio,torchvision resize rather than publisher-default OpenCV448px. Returned1024-dimensional vectors are finite and unit-normalized. Cosine ranks clips;it is not confidence or a calibrated absence decision. A query whose subject is absent still returns nearest neighbours.

## Readiness and actual result

The ordinary all-towers loader stopped at the predeclared1.5GiB system-swap-growth guard,after81.5s,without completing inference. This is an observed host resource limit,not a model-quality failure or proof that this process alone caused every swap change. The correction creates the native model on meta,checks all required state keys,and materialises text then visual/temporal weights in separate CPU processes. No pruning,quantisation or algorithm change;unused towers remain meta and are never called. This qualifies the staged adapter,not the failed ordinary AutoModel full-load route.

Text stage:7queries in6.36s after import/load,peak sampled process RSS2.41GiB,system swap growth0.83GiB. Vision stage:peak sampled process RSS2.04GiB,swap growth0.00GiB. These are bounded resident-process observations;compressed memory,other applications and subsecond peaks are not fully attributed. Video-stage elapsed247.6s includes setup and repeated control,not a general GPU/CPU throughput benchmark. Repeated first-video vector max absolute difference0.

Four positive queries:top1 4/4,top3 4/4. Do not generalise this tiny curated result to model accuracy.

| Query | First result | Expected top1 | Expected in top3 |
| --- | --- | --- | --- |
| q-ball | VID_001 | yes | yes |
| q-train | VID_002 | yes | yes |
| q-raincoat | VID_010 | yes | yes |
| q-robot | VID_006 | yes | yes |
| q-static | VID_007 | no | no |
| q-ru | VID_002 | yes | yes |
| q-absent | VID_003 | not applicable | not applicable |

The12s pilot presents actual train/raincoat and still-versus-moving-control top results,including a miss if present. All ranked results and expected sets remain in the private report;the film does not silently replace misses with selected winners. Filename-only matching on generic identifiers supplies no semantic action information;this is an illustrative baseline,not an independent model competitor.

Readability:query,source ID and raw cosine labelled. Motion:actual clips;the explicitly labelled still control is intentionally static. Drawing stability:repeat-vector check retained. Artifacts:low-resolution/source-text/selected-world biases and absent-query limitation remain. Control:input windows,queries,resize,weights and staged loader pinned. Owner accepts the exact pilot for production reuse;full-film creative/listening review remains separate. Existing media-index/narration/editorial profiles reviewed without promotion;full-stock scale,identity and subtle action recognition remain unqualified. Local compute/labour unpriced.

[Official model card](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) · [Publisher](https://mistral.ai/news/mistral-multimodal-embed/) · [Pilot package](../productions/clipstral-pilots.md).


## Owner acceptance and production reuse —4December2026

Owner accepts both12s pilots and authorises the [complete English YouTube review](../productions/clipstral.md). This exact case is reused;no additional trial or broad model/renderer qualification. Full-film creative/listening judgement and publication remain separate.
