# FrameLens: exposure pulses versus a hard crop edit
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["framelens-ai","ffmpeg"],"case_id":"deflicker-framelens-20261204"} -->

4 December 2026. One prospective REVERSE-VIDEO-02 follow-up;fixtures,dependency preparation and retries count once. Technical execution is separate from pending owner review. No completed film,paid call,cloud inference,model weights or publication.

## Sources and native method

A continuous real editing-workspace shot by Jakub Zerdzicki,[Pexels source](https://www.pexels.com/video/modern-photo-editing-workspace-setup-36512046/),is reused under the retained [Pexels licence](https://www.pexels.com/license/). It is illustrative stock,not our filming or evidence of faulty equipment. Original audio omitted. Two 12-second,288-frame24fps controls share the source clock. Before analysis,the authored schedule fixes2Hz brightness pulses at frames72–143,a hard wide-to-detail crop edit at144,and a dissolve at216–239. The edit is two crops of one shot,not two physical cameras. Raw frame mean brightness is not calibrated camera exposure.

Unmodified FrameLens0.1.0.dev0,commit cf9dc8c0a46aea49940dd3ff34520ddd0371fcac,native AnalysisPipeline/default ContentDetector27. No threshold tuning. A new isolated Python3.12 core runtime has one opencv-python-headless4.14 wheel;SceneDetect is installed without its extra second OpenCV package. This resolves the earlier mixed-wheel setup only for this environment. No API/server/LLM layer ran.

## Actual result and limitations

Clean control:one shot,no boundaries. Authored control:two shots,only boundary144,exactly6.00s. No false cuts during pulses. The gradual transition is **not reported**. Processing16.89s/6.06s respectively excludes installation/import preparation;baseline authoring time unknown. No production-efficiency or general accuracy claim. The older digital-zoom miss remains unresolved.

The12s silent pilot replays synchronized clean/authored footage in two continuously populated panes. Readability:operator sampled English labels/event states. Motion:both panes move throughout;brightness phases and crop edit sampled in encoded output. Drawing stability:not an applicable model-generation test. Artifacts:dissolve omission retained rather than hidden. Control:authored truth frozen before native analysis,source hashes/default threshold retained. Owner usefulness/creative acceptance pending. All three review MP4s decode,have exact frame counts,709tags and no detected black intervals;four source times per pane checked against source frames. These are bounded technical checks,not full human motion assessment.

Local CPU,zero provider charge;electricity/labour unpriced. Apache2upstream code;assets/dependencies keep separate terms. Native result,environment,prospective trial card,formal comparison and encoded QA retained privately with the project. Comparison records the missing dissolve and unknown baseline timing explicitly;no automatic adoption. Reviewed analysis/insight profiles without ranking promotion.

## Owner acceptance and full-film reuse

Owner4December2026:«хорошо. давай полный». Exact preparation insert accepted and reused in the [complete English guide](../productions/flicker-vs-cut.md). Earlier pending statements above describe the initial trial closeout. Full-film creative/listening review remains pending. Technical limitations and unknown baseline timing stay retained;this is no new trial.
