# FrameLens: uncut app transitions versus an edited control

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["framelens-ai"],"case_id":"framelens-quest-drop-20261209"} -->

9 December 2026,one bounded REVERSE-VIDEO-02 follow-up suite. Native AnalysisPipeline,FrameLens0.1.0.dev0,commit cf9dc8c0a46aea49940dd3ff34520ddd0371fcac,existing external Python3.12/OpenCV4.14 runtime. Default threshold27,no tuning,LLM,weights or paid API. The question and ground truth were retained before analysis:does continuous UI/map switching produce spurious edit boundaries,and is a declared hard edit detected?

## Inputs and result

A:8seconds of continuously captured Quest Drop UI/map transitions,constant app crop and scale,no editor cuts. Native result:one0–8second shot,static label. No false edit boundary in this sample. The static label is not a claim that every UI element remained still.

B:first4seconds ofA followed by4seconds of admitted Pexels street footage,one authored hard cut at4. Native boundaries:4.000and7.833seconds. The intended cut was found;the extra boundary produced a final0.167second shot. It occurs in the street segment,not the app transition. Cause is unassigned;not a general false-positive rate or claim about every street clip.

One initial concat failed because of sample-aspect-ratio mismatch;setting square SAR allowed the declared control to encode. That preparation failure/retry is not another trial. Exact encoded inputs,hashes,native reports and source mapping retained privately. Final film cuts were selected manually. Findings support retaining a manual boundary check,not a global accuracy or camera-motion claim.

Readability:structured native timings retained;motion:single dominant native labels do not explain all screen content;stability:exact8second/30fps controls;artifacts:extra endpoint-adjacent boundary retained;control:predeclared truth/default settings unchanged. Owner evaluation not recorded;comparative speed,labour,cost not measured. No rank promotion,family remains partial. [Production](../productions/quest-drop-review.md) · [Earlier camera controls](horizon-framelens-2026-12-05.md) · [Upstream](https://github.com/suqivision/framelens-ai).
