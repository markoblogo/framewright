# Inworld: quiet location audio and matched recognition

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["inworld-voice-isolator"],"case_id":"inworld-location-asr-20261206"} -->

INWORLD-ISOLATE-01 follow-up,6December2026. Existing1.0.0 offlinev1 cached model ran on Apple MPS with HF offline for one owner-supplied10.347s quiet location recording. Native CLI reported32s processing;total wall time and peak RAM unmeasured. Both48kHzmono streams contain496640samples. This is a real location sample,rather than the earlier synthetic noisy fixture;its low speech level makes it a limited case.

The raw and isolated sources were separately passed to MacWhisper16.1,Small WhisperKit,auto language,no speaker recognition. Both exports detect French;their actual wording differs. Recognition calls took1.48s and1.40s respectively,after the app/model warm-up. These observations do not prove accuracy improved:there is no independently checked verbatim reference for the field utterance,no known negation target,and no dry clean reference from the same recording. Noise attenuation and transcript change must not be reported as better recognition.

A14.20s1280×72030fps private pilot compares the same2.4–6.9s source excerpt before/after,with an explicit A→B introduction and actual recognition wording. Playback RMS is matched over the union of recognised cue intervals3.36–4.54s,then a common headroom gain is applied. This interval is not a verified voice-only mask. Full decode and sampled encoded frames passed;owner listening,intelligibility,timbre and missing-word appraisal pending. No score/music masks the comparison. The field audio is for private review;public reuse awaits owner selection.

Earlier [controlled-fixture preference](inworld-voice-isolation-2026-11-23.md) remains scoped. This follow-up adds one distinct real-input case with partial outcome;A/B arms,exports and the shorter pilot are not additional trials. No new model,paid call,upload,default adoption or ranking promotion. [Official upstream](https://github.com/inworld-ai/voice-isolator) documents denoising rather than restoration or speaker selection. Exact private inputs,exports,settings,levels and recipe retained on external Work.

## Owner acceptance and full-film reuse —6December2026

Owner accepted both exact preparation pilots and authorised their use in the [full English review](../productions/transcript-checks.md). This is reuse of the same case,not another trial or general quality verdict. Full-film creative/listening review remains separate;the field-sample accuracy limitation is unchanged.
