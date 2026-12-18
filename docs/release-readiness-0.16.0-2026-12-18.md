# Framewright 0.16.0 · readiness review · 18 December 2026

[Candidate notes](release-notes-0.16.0.md) · [Published baseline](release-notes-0.15.0.md)

| Gate | Evidence | Limit |
|---|---|---|
| Different production | [Keytremor](experiments/keytremor-match-20261215.md) moved from a photograph to an illustration. [Radar 15](audits/studio-2026-12-16.md) used a newly shaded part and a line drawing. | Transfer applies to the registered dissolve. |
| Editable setup | The audit retains the source SHA-256, anchor change, frame indices, zoom and control. | The original geometry and matched view matter. |
| Inputs and dependencies | Both layers were studio originals. The separate OpenAI demo stayed outside the transition. Python, NumPy, OpenCV 4.14, a native C++ rasterizer and FFmpeg 9.1 were used. | Check rights again for replacement inputs. |
| Review | The owner accepted the film and confirmed the transfer. The frame 71 comparison supports that decision. | No general quality ranking or model qualification follows. |
| Evidence counts | v0.15.0 had 285 film, 282 trial and 379 tool records. The candidate has 331, 334 and 418 respectively. | Includes reconciliations. Multiple delivery formats count once. |

Keep candidate checks bound to their commit. Before publication verify the final commit, CI, archive and SHA-256. After publication check the tag, downloaded bytes and site fallback. The prior published release remains the download target until then.
