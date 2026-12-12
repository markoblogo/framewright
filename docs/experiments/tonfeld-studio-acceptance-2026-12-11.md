# TONFELD STUDIO Preview — real-film acceptance, 11 December 2026

**Current candidate gate: private Preview 0.18.2 is ACCEPTED FOR RETAINED SCOPE for the accumulated 0.15–0.18 block with0.18.1/2 fixes. The supplied36PASS matrix and fresh scoped FW retests have distinct provenance;historical decisions and UNKNOWN below remain. No public release or next feature block authorised.**

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["tonfeld"],"case_id":"tonfeld-studio-acceptance-20261211"} -->

**Historical baseline: private Preview 0.14.0 A/B accepted at retained scope; FW-LOCAL-1 complete.** The version-bound follow-up below extends this same case, not the trial count. Ordinary-workflow adoption and public release remain separate.

One bounded local review-workspace case, including retries, on two retained versions of the same real 187.867s English film. This is the private unreleased STUDIO Preview 0.13.0; it does not qualify a public 0.13.0 release. ZIP SHA-256 `976be7a35c7068c98bff512fa1c3146c95dfd6df9b850deb1153a5d581664431`.

## Executed scope

Apple Silicon Mac,16GiB,macOS27.2.1;H.264 SDR1280×720/30,AAC stereo48kHz. A separate Preview profile and schema-2 FW test project used verified media copies;production checkpoints and the public TONFELD profile were unchanged. Native UI completed retained-source import,exact-frame notes,range and Send review;documented local API covered resilience tests. This was not a fabricated-media-only or build-only check.

Fifteen checks passed:exact source import,two independent sessions,point/range/category notes,history and resolution,jump,range export,source-bound five-artifact exchange,idempotent resend,independent PLAYER,window/process recovery,cancellation,interrupted-export recovery,version mismatch rejection,stale-note separation,missing-file recovery and an independent media comparison grouped by their retained check IDs. These are checks within one case,not separate trials. The private report lists their exact grouping and evidence.

The PNG for frame930/PTS476160/time base1/15360 is pixel-identical to independent FFmpeg decoding. Requested30.011–34.019s aligns to30.000–34.033333s:121frames,4.033333s. WAV PCM matches that source interval exactly;video whole-range SSIM0.999640. Outputs fully decode and match receipt hashes. PLAYER retained the same mediaId,playing=true and advanced0→47.705s while STUDIO transported/switched/closed. Three old notes stayed stale after importing changed source bytes;new packet held one new note and staleNoteCount3.

## Initial 0.13.0 blocking finding and decision

**FIX AND RETEST;next functional block not approved.** After a forced stop during export and restoration as interrupted,normal Quit fails with **STUDIO could not save — UNKNOWN_JOB** and leaves the process open. The interrupted result is not registered as complete and the notes remain intact. This is one confirmed TONFELD lifecycle defect,not a FW adapter failure or data-loss finding.

The prototype controller close path reads a workspace job getter that may return persisted history,and attempts cancellation. The recreated engine has no active matching job,so cancellation fails before close. Only live engine jobs should be cancelled;terminal persisted records must remain history. Retest restored-interrupted close/reopen/Quit,PLAYER independence,complete/cancelled close,then a short source-bound export/idempotent exchange and changed-pin rejection. No A/B implementation or release follows until the gate passes.

## Boundaries

Subjective listening and owner creative acceptance were not performed;muted playback plus PCM identity is not listening. HDR,4K,long-source load,other systems and calibrated color are unqualified. Initial automation attachment races were separated from product findings. Diagnostic error-dialog interception captured the final title/message without patching lifecycle or product source. All exact test processes were stopped after evidence retention;profile/packets/exports remain local because FW retains their references.

No new renderer/provider ranks,no film and no broad production admission. Source,application,hashes,independent media report,15PASS/1FAIL table and fix/retest handoff are retained in the private studio acceptance project. Replacing the binary requires a new version-bound retest.

## Independent 0.13.1 retest — baseline decision

The owner supplied a replacement ZIP with SHA-256 `68f7af9fad9b32ba31de4555d3dbe5b85c3a2d12d3be453f16fd04d5e622f43b`. FW verified the package signature integrity, actual version, unchanged test-profile path and the corrected source hash inside the running app.asar on every launch. The ordinary public TONFELD profile was not used. Original 0.13.0 failure evidence was preserved; that binary was not relaunched.

Nine scoped checks passed on the same real film copies and preserved profile: original interrupted restore, close/reopen and PLAYER independence, a fresh in-flight crash and recovery, cancelled close, complete export/exchange, changed-pin refusal, unavailable-output close/repeated restart, independent media verification, and preservation of pre-existing state. Seven ordinary Quit operations produced actual process exit code0/signalnull. One SIGKILL was the intentional fresh-crash test. No UNKNOWN_JOB recurred in the final valid run.

All five pre-existing sessions and seven notes/history entries survived unchanged. Registered-source export gave pixel-exact frame930/PTS476160 at time base1/15360. A30.011–34.019s request aligned to30.000–34.033333s,121frames;WAV PCM matched exactly (correlation1.0,max difference0),whole-range videoSSIM0.999560. Five artifacts and one source-bound technical/pending observation arrived in the test FW project. A repeat was byte-idempotent;pin mismatch failed before registration. Production masters were unchanged.

**TF-STUDIO-001 closed for tested 0.13.1; READY FOR NEXT BLOCK.** The owner-requested FW gate now permits a bounded A/B v1-v2 and explicit correction-verification block in TONFELD. A/B is not yet implemented or qualified. Public release,other-host/HDR/4K/long-load admission and owner creative/listening review are outside this approval.

Private version-bound report,approval handoff,script identity,normal exits,media checks and preservation receipt are retained under the existing acceptance project's `retest-0.13.1/`. Early driver setup/timing/authentication errors are separately retained as INCONCLUSIVE,not product bugs. No new tool,trial,film or provider rank is counted by this retest. Source-profile exports remain local dependencies and must not be moved or pruned behind FW references.


## Independent 0.14.0 A/B acceptance — current decision

Owner-supplied ZIP SHA-256 `ae91fc724d11d1f2cde756f279a148d93386ab03ba6a1749f62ba6eda3b215c0`. Actual packaged runtime/version and 13 supplied file fingerprints were independently verified. An isolated copy of the retained profile preserves all seven sessions and nine notes. Two actual187.867s English film versions plus a separate40s24fps derivative supplied the media; production masters,original profile and prior FW checkpoint remain unchanged.

**A/B BLOCK ACCEPTED FOR RETAINED PRIVATE0.14.0 SCOPE; FW-LOCAL-1 complete.** Fifteen independent check groups pass: native pair/decision UI, unconfirmed-match refusal,30↔24fps and signed offsets, explicit sections/gaps/range boundaries, original-note invariance, stale question/mapping history, both-pin and source-byte refusal without partial registration, review/2 idempotency before/after full restart, review/1 compatibility, saved-state recovery, PLAYER independence and cancelled/interrupted/unavailable ordinary-Quit regressions. No product defect was proven; setup and driver assertion incidents are retained as INCONCLUSIVE rather than app failures. TONFELD source was not modified.

All eight A/B PNGs are pixel-identical to independent FFmpeg source-frame decoding,with PTS/time base/receipts/hashes checked. The singleton export retains exactframe930/PTS476160,timebase1/15360,121frames/4.033333s;PCM maxdifference0/correlation1,SSIM0.999560,full decode PASS. review/2 registered10artifacts with both dependencies;the additional restart replay retained an identical packet and checkpoint. Twelve ordinary process exits were code0/signalnull across the main/extra driver attempts;one SIGKILL was the intentional crash control. TF-STUDIO-001 did not recur.

One containing-frame example:common A time3.417s gives A frame102;with offset+0.375 B uses frame91,with−0.5 B uses frame70. Different source FPS/time bases are retained rather than equal-frame-number assumptions. Explicit decisions were technical persistence controls,not creative verdicts about the film. Returned observations remain technical/pending.

Next is FW-LOCAL-2:select a suitable ordinary review→correction→recheck→closure use,retaining actual manual work and result. This acceptance does not start another film,new TONFELD feature block,public release or provider/rank promotion. Point-frame evidence does not establish full-range viewing,listening,AI perception,HDR/4K,nonzero-container-origin controls,long-load performance or other hosts. Private acceptance/approval,source hashes,drivers,media oracles,PNG/receipts and source-bound packets remain in the existing case's acceptance-0.14.0 folder. Retain all referenced media/profile/export dependencies.


## FW-LOCAL-2 — actual Satyress correction,11December2026

The ordinary-use milestone is now completed in the [new Satyress review](../productions/satyress-project-review.md),not on an already accepted film. Genuine pre-review QA found two unsupported arrow glyphs. The original observation and per-shot IDs were read once into STUDIO notes using a small retained local adapter. Separate pinned v1/v2 subjects,explicit same-edit/offset0,operator fixed decisions,manual resolution,exact A/B PNGs and review/2 returned into the same production checkpoint. Four PNGs match independent source decoding; repeated transfer,including after restart,is idempotent. Final ordinary Quits code0/signalnull. Original note anchors/history and prior0.14acceptance remain retained.

This closes scoped FW-LOCAL-2 ordinary use,not another trial or permission for another feature/public release. The receiving journal's automatic technical/pending record is supplemented by an explicit scoped operator check;owner creative/listening review of the film remains pending. Later film v3 corrects a source crop and preserves the bound v1/v2 references.

Two shorter startup-readiness waits timed out;a longer bounded wait passed. Root cause remains INCONCLUSIVE. Early UI snapshots before repaint are not exact-frame proof;the actual exported PNGs are. Defect choice,source edit,mapping and fixed interpretation remain operator work;active effort/time saving and broad daily ergonomics are unmeasured. No automatic general FW-note importer or whole-film AI reviewer is claimed. Private production retains the source request,FW observation→noteId map,drivers,profile,receipts,packets,restart replay and separate startup incidents.


## Independent 0.18.0 cumulative review — FIX AND RETEST

The owner supplied the exact private0.18.0 binary, ZIP SHA256 `d2affad50e79ae84133314cd364b65af4952ff816fb94b82a85eeac1920bbb2a`, plus a36-group cumulative kit. This extends the same executed case,not the trial count. The full matrix is **24PASS,9PARTIAL,1FAIL,1BLOCKED,1NOT_TESTED**. Partial coverage is not acceptance of the whole candidate;new functionality and public release are not approved.

The tested inspection component passes real Satyressv2/v3,portrait,VFR with origin2,limits/integrity,activeB,cache/restart/FW and actual sampled-frame observation.32inspection PNGs,six A/B PNGs,a range PNG and a3840×2160source PNG match independent RGB decoding. Range WAV PCM matches exactly;MP4 retains121frames/4.033333s. Sources,pins,times and technical/pending observations remain distinct from owner creative/listening judgement.

Actual bundled ffmpeg,ffprobe and native contact-sheet processes were observed under relocated Resources,with system-only PATH and empty overrides.1080p/4Kphysical buffers and source-size cap pass;the UHD fixture is8fps SDR,not4K30–60/HDR/GPU/other-host qualification. Codec transport,EOF/replay,128-file transient queue,GIF repeat and protective limits pass. Copied legacy10sessions/13notes and existing music-library/queue/settings survive. Separate range/inspection cancellation,forced interruption,recovery and a succeeding source-bound exchange pass.

**FW-018-001 reproduced on MP4 and GIF:** a valid compact PLAYER window near the lower display edge expands without repositioning,placing245logical pixels outside the screen. The whole0.15–0.18gate is **FIX AND RETEST**. UI minimum/zoom/fullscreen/native-picker and recording coverage,authorizedYouTubeMusic,and some full legacy lifecycle/frozen-status controls remain incomplete. Radio reached ONLINE/LIVE and paused. Do not copy the older0.14PASS into those cells.

The separate accidental development-copy selection has no before-profile inventory and remains UNKNOWN. Seven selected original masters/checkpoints/profile files retain their hashes;this is not a full public-profile audit. Owner-confirmed external process termination and corrected driver assertions are not product defects. TONFELD product source was not modified. Private version-bound report,36-case JSON,bug/retest instructions,source identities,oracles and retained dependencies live under the external studio acceptance record. No film,model/provider promotion or additional trial is counted.


## Independent 0.18.2 approval — 12 December 2026

**ACCEPTED FOR RETAINED SCOPE: private cumulative 0.15–0.18 block with 0.18.1/2 fixes.** Exact application ZIP SHA-256 `c7290c83e0e9169600e68baa0ab12015c49539e4b291515adabacb57ec2599ff`; all120 supplied manifest files match size/hash, plist and runtime version/executable/explicit profile verified, signature integrity passes. The supplied36PASS matrix preserves24earlier FW passes and12closed gaps; it is reviewed cumulative evidence,not36new independent executions.

Fresh independent checks pass: L-08 uses a new data-only profile and compares10complete session records/13notes,A/B/history/bindings/versions and collections across two ordinary Quits; named21originals match before/after and again at final closeout. No owner profile launched or restored by this run. review/1,review/2 and completed inspection each resend with unchanged=true and byte-identical FW checkpoint;review/2 also repeats identically after full restart. A deliberate isolated active-export interruption restores as interrupted with unchanged notes. Native Cmd+Q and the STUDIO X exit code0/signalnull with interrupted history retained. Native picker opens UHD;actual focused Escape keyDown is observed while fullscreen=true and returns to a contained800×566window. No UNKNOWN_JOB or target fullscreen/offscreen regression in the confirmed retest.

One post-crash startup showed blank PLAYER/empty loading URL while STUDIO worked;normal same-profile restart recovered without reload,code/data changes or cleanup and passed the native scenario. Retain INCONCLUSIVE/startup-loader;cause unknown,not called fixed or a reproduced blocker. A connection race and missing-scratch setup attempt are separate from product verdicts. Additional inspection replay after replacing its active job with an interrupted range returned INSPECTION_REQUIRED;not counted as successful post-restart inspection. Completed inspection resend passed earlier;the supplied correct-context lifecycle evidence remains separately sourced.

The earlier accidental development-copy profile without a before inventory remains **UNKNOWN**. L-08 applies to the named21-file inventory and exact stored records,not all historical profiles/caches. Prior0.18.0FIX AND RETEST and failed observations above remain history. No new case/count,film,provider/rank promotion,public release,next feature block,owner aesthetic/listening approval or general performance/platform claim. Private decision,report,hashes,drivers and fresh receipts are retained in the existing acceptance project's acceptance-0.18.2 folder;source/profile/export dependencies remain local.
