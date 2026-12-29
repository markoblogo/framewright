# USTM-1 · What changes when you add a question mark?
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ustm-1","ffmpeg","whisper"],"case_id":"casio-ustm"} -->

29 December 2026 · [Film](../productions/casio-ustm.md) · [Pinned source](https://github.com/Mingaycat/USTM-1/tree/5ea206ad0f45ee0e7c388cf046e7c05294b2fce6) · [Model](https://huggingface.co/Mingay/USTM-1) · [Training goals](https://github.com/Mingaycat/USTM-1/blob/main/docs/POSTTRAINING_TSUNDERE_PLAN.md).

## Local inference

Compiled the upstream C engine and native arrays on Apple Silicon. All four reference tokenizations and greedy output sequences matched. Numerical scores differed. A fresh chat per prompt used seed 42, user and assistant delimiters, 128 tokens of context, greedy selection and a 48-token reply cap. Only spaces and punctuation varied.

| Input | Response group | Output tokens |
| --- | --- | ---: |
| `2+2` | A | 29 |
| `2 + 2` | B | 23 |
| `2+2?` | C | 13 |
| `2 + 2?` | C | 13 |
| `2+2=?` | C | 13 |
| `2 + 2 = ?` | D | 8 |

A and B scolded the user about nonsense. C and D asked why the user was asking. Across six inputs we saw four distinct strings and zero direct arithmetic answers. The training goals explicitly encourage deflection. Keep this as a prompt sensitivity example. No general arithmetic, latency or Casio hardware conclusion follows.

## REVERSE-VIDEO-02 · Screencast transitions

Compared FFmpeg 9.1 scene scores against six logged resets in a 25 fps browser recording. Excluding the opening frame, a 0.3 threshold found none. At 0.020 the six hits at 5.40, 11.48, 18.24, 24.08, 29.16 and 36.60 seconds fell within 0.24 s of the events. The highest unrelated score was 0.016820. Keep timestamps as ground truth. This threshold was tuned on the same recording.

## Speech check

Local Parakeet weights unavailable. Whisper small on CPU in English FP32 compared the dry narration and the pre-AAC music mix. Lowercase word tokenization yielded 305 and 306 tokens. The mix preserved the possessive in “project’s” and both transcripts rendered Casio as CASEO. Both retained the parameter count and closing joke. Use script captions for names. This is a paired transcript comparison, with no listener study or word error rate.
