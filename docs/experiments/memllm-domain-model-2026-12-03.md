# MemLLM — source-bound domain-modeling probe

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["domain-modeling"],"case_id":"memllm-domain-model-20261203"} -->

3 December 2026. Owner-selected DEFT-DOMAIN-MODEL-01. The upstream [domain-modeling method](https://github.com/mattpocock/skills/blob/d80fa0f4ebe0c5714af0adf8670336065233ecc6/skills/engineering/domain-modeling/SKILL.md) and its glossary format were read at revision d80fa0f4ebe0c5714af0adf8670336065233ecc6; MIT licence retained. No global installation or automated model/backend run. The manual method actively sharpens terms and tests concrete scenarios rather than merely reading a glossary.

## Comparison and result

Baseline is the earlier short production brief: identify which operation moves closer to data and what stays on the host. It does not answer all five placement questions; it is not fabricated as an erroneous answer. Candidate contains a five-term glossary, a separate role/edge map and five constructed counterexamples. Definitions remain definitions; source-specific implementation placement is kept in the separate map. No ADR or schema migration was warranted.

Exact passages were checked against [MemLLM, arXiv:2610.22579v1](https://arxiv.org/abs/2610.22579), sections IV-A, IV-B, V-E and VI-A, plus Table IV. Host model weights/projection/FFN remain distinct from storage-side attention over KV pages. The host still participates in selective KV recomputation. KV cache is not model weights; attention offload is not proof of vector-search offload. The end-to-end result uses simulation informed by hardware prototypes and host measurements, not a verified retail SSD running the whole model.

Three constructed claims contradict the source and two are not established by it. Each verdict retains a supporting exact excerpt; unknowns were not forced into false/true claims. This is operator source reading of constructed edge cases, not independent factual validation, a blinded study or an accuracy/improvement score. Owner comprehension remains pending.

## Retained scope

An English reference diagram, glossary and readable comparison accompany the private trial card. The diagram is an authored explanatory map, not an actual chip layout or scientific simulation. Arrow direction and the return connection were corrected during operator inspection. Only the original diagram and MIT-method integration are admitted at this scope; no general renderer/provider promotion.

Readability: the role map was inspected at 1280×720. Motion and drawing stability are not applicable evidence for the text method. Artifacts: simplification and operator-authored labels remain explicit. Controllability: definitions, implementation map and exact source evidence are separated. Processing time is not total research labour; no efficiency or viewer result inferred. No paid call, model download, publication or full-film assembly. One counted case, not five trials for the edge cases.


## Owner acceptance and full-film reuse —3December2026

The owner reviewed both retained probes: “обе вышли не плохо на самом деле — можешь и то и другое использовать”,then authorised full-film assembly. This is creative acceptance of the retained scope;the earlier pending/failed observations above describe the pre-decision state. The original role map supports the full story with illustrative moving signal markers;no new factual benchmark or method-accuracy score. [Full MemLLM review film](../productions/memllm.md) is127.167seconds. Full-film viewing/listening acceptance remains pending. One existing trial reused,zero new trials,no global ranking promotion.
