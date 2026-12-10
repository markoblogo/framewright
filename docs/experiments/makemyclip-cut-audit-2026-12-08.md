# MakeMyClip0.7.0 — silence removal is not successful retake selection
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["makemyclip"],"case_id":"makemyclip-cut-audit-20261208"} -->

8 December2026. Owner-selected Radar AI-cut pilot preparation. One bounded case including attempts and controls.

Pinned npm0.7.0 was installed in an isolated external tool folder with lifecycle scripts disabled. Node26.11.1 and system FFmpeg8.0.1 are used. Native whisper.cpp1.9.6 was built with Metal disabled and an already-retained base-q5_1 model was reused; no model download or cloud transcription. The fixture is original synthetic speech, not an owner voice recording.

Actual native timeline new/add-media/transcribe/remove-retakes dry-run and apply were performed. The source contains a false start and explicit restart. Both retake commands returned no ranges and Nothing to cut. Native silence removal at sensitivity0.5 reports11silences,14.254seconds removed and ten keep regions. Actual MP4 output is28.716seconds,fully decoded; the internal9-cut checker flagged zero acoustic-boundary hazards. This checker result does not detect the remaining editorial false start. Post-export local ASR still includes the restart,NOT and intentional very very. A no-removal retake result is retained rather than replaced with a hand-authored success.

A manually chosen FFmpeg reference is labelled separately and does not masquerade as native retake selection. The pilot uses a labelled excerpt of the real MakeMyClip export. One English fixture,one sensitivity; no human listening or creative acceptance yet. Doctor warns that current system FFmpeg lacks drawtext and vidstab,so native caption/title/stabilisation support is not established by this trial. CLI/editor access and timeline cutting are scoped observations,not universal offline privacy,semantic accuracy or production adoption claims. No paid request,public upload or default-provider promotion.

Primary sources: [MakeMyClip0.7.0](https://github.com/MakeMyClip/editor/releases/tag/v0.7.0), [OpenMotion](https://github.com/nexu-io/openmotion), [auto-editor31.9.0](https://github.com/WyattBlue/auto-editor/releases/tag/31.9.0). Findings are limited to the named tool in this case.

## Full-film reuse and owner correction — 8 December 2026

The [107.25s full review](../productions/ai-cut-audit.md) reuses this case. The pilot was rejected for obscured lower text and static visual presentation, not accepted as tool adoption. Full-v2 uses actual native screen recordings, source-bound animation and filmed context, with encoded/native-player obstruction checks. Full-film creative/listening review remains pending. Captures and assembly are follow-ups within this case, not another experiment; unresolved native/cloud/editorial limits remain.

Owner subsequently supplied https://youtu.be/pxvPatcIsg8;publication accepts the delivered full-v2 creative/listening as used,under the standing policy. The rejected pilot and native scope limits remain. No standalone general tool preference or new test count follows.
