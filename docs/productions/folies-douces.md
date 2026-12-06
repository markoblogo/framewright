# Les Folies Douces — a French gallery visit

Latest delivered version:the68.4sFrench V4short cut. Owner-reported YouTube publication:[Les Folies Douces à Thouaré-sur-Loire : art, Noël et univers Ghibli](https://youtu.be/_7LQKnUuX0c). Earlier122.5sversions below are retained revision history.

Owner requested a positive, attractive 1–3 minute YouTube film using four personal videos and four photographs of the official leaflet. The French landscape candidate is 122.5 seconds, 1280×720/30fps, with 23 selected live-footage shots, French designed titles, local French narration and Under the Lantern Glow from the existing owner music stock. Source-room conversations and uncontrolled background music are omitted.

The visit moves from the courtyard into art, materials and details, then the ephemeral Ghibli shop and a night-time return to the courtyard. The official leaflet supplies the 28November–24December2026 event,15artists,address and event hours. The [venue website](https://lesensdesaiguilles.wixsite.com/les-folies-douces) confirms Philippe des Pallières,Caroline Ottavis,the galleries,Muse Café,games and Taverne des Loups-Garous. The [Nantes Métropole listing](https://metropole.nantes.fr/actualites/les-activites-et-marches-de-noel-dans-la-metropole-de-nantes) separately corroborates the creators market through24December at5rue du Port;it is distinct from the town-square market. No official StudioGhibli affiliation is claimed.

## Owner corrections applied

All selected shots receive conservative per-shot neutral-wall/paper white-balance and exposure matching, preserving the night atmosphere and artwork rather than repainting it. Handheld motion is treated with local OpenCV sparse LK/RANSAC partial-affine trajectory smoothing,bounded translation/rotation corrections and1.075uniform zoom. This is a rigid whole-frame transform,not generated in-between footage or local mesh warping. Selected source windows are gently retimed. It does not recover motion blur,clipped highlights or rolling-shutter detail.

All four actual source images are landscape. Two incorrect phone rotation matrices would turn them sideways;the assembler explicitly ignores these matrices. All23shots/3675frames use the corrected route. The inverse-transform corner check found no reflected-border frame. Before/after middle-frame comparisons cover every shot;these are not a complete perceptual motion rating. Inputs and exact selections/transforms/look recipe remain privately on Work.

Owner explicitly requested no FW ending. The film ends on the gallery/courtyard image,address and date,with the music fading. No FW ident is appended. Important French titles stay at the top,clear of lower player controls. Narration subtitles are supplied separately.

## Tests and delivery

[FrameLens on real handheld extracts](../experiments/folies-douces-framelens-2026-12-06.md) returned uncertain movement labels;manual selection retained. [French voice export/ASR diagnostic](../experiments/folies-douces-french-voice-2026-12-06.md) retains successful local export and a proper-name transcription limitation. Two bounded cases;no new tool identity,active family or ranking promotion.

Standard YouTube-only package contains the film,a cover treated from an actual encoded courtyard frame,separateFrenchSRT,twoFrench titles,description,credits and tags. Eight supplied sources were copied to Work and byte/hash-verified;originals remain untouched. Cover and encoded sample sheet inspected,as well as per-shot colour/crop comparisons. Full media decode/aspect/file checks and HTTP/hash/range delivery checks passed;unchanged shared player proof reused without a new browser run. Measured final−16.26LUFS integrated,−1.67dBTP. SRT timings are weighted estimates,not forced alignment. Owner listening and creative review pending. No TikTok,paid call,public upload,PR or release.

## Owner correction — 6 December 2026: stabilisation, roll and colour

The owner returned the v1 picture:strong shake,possibly worse than source;tilted frames,with an explicit window/façade example at1:20;more saturation and contrast requested. The earlier corner checks and two-window flow diagnostics did not establish satisfactory moving-image stabilisation. V1 creative picture is rejected;no independent listening verdict is inferred.

V2 restarts from the raw sources using the installed vid.stab1.1.1 library through a small private frame-I/O adapter. Native multi-field detection and bidirectional camera-path smoothing replace v1’s mixed-coordinate clipped corrections. Architectural mid-frame anchors distinguish camera roll from perspective convergence. Constant per-shot crop replaces hard correction limits;faster deliberate pans use a shorter smoothing window. The image receives a gentle S-curve and12%chroma increase. No generated frames,local mesh warping or claim to recover source motion blur. The failed packed-format adapter/control and corrected planar route are retained privately.

The original narration,music,timing,French titles and no-FW-ending instruction remain. V1 stays as the correction baseline. A short silent original/V2 moving comparison accompanies the same YouTube package. Full-range motion diagnostics and encoded geometry checks support the revision;they are not owner perceptual acceptance. No extra film,tool trial or ranking promotion is counted for this correction.

The full-range diagnostic exposed a further rigid-model regression in one near-planar camera-push close-up. A full-similarity attempt reduced its angular error but did not sufficiently improve the translation diagnostic. Both attempts remain diagnostic evidence. The final V2 replaces that five-second source window with an unused wider view of paintings from the same visit, preserving its exact output duration and narration. All23selected outputs use the native stabilisation route. Individual diagnostic axes remain mixed;they are supporting observations,not a perceptual pass or a claim that every metric improved.

The owner’s1:20window/façade example has a separate silent source/V2 moving comparison. Selected V2 middle frames and a chronological window sequence were inspected for geometry and composition. The original AAC payloads and timestamps are retained;the revised film remains122.5seconds with noFWending. Owner perceptual approval is still pending.

## V2 returned: breathing/vibration research

Owner confirms roll is corrected but rejects sail-like breathing,especially in the gallery. [Matched wall-plane and native Gyroflow research](../experiments/gyroflow-gallery-optical-2026-12-06.md) supplies two short comparisons. Planar image-motion/scale diagnostics improve strongly in these two wall-dominated windows;perceptual approval is pending. Uncalibrated Gyroflow is a diagnostic only. Full film,voice,music and timing are unchanged while testing.

## V3 — accepted B applied by shot

Owner viewed the two gallery comparisons and found B noticeably better,then authorised full-film reuse with per-shot selection. This accepts the exact planar probe treatment,not the uncalibrated Gyroflow alternative or every frame of the full film.

V3 uses12planar wall/artwork/tabletop treatments,8rigid whole-frame treatments for depth/people,and3similarity treatments. The accepted2/5matrices and constant crop are retained exactly;all shots use the same V2white-balance/LUT/S-curve/chroma settings and consistent output encoding. The source painting view uses162–166.5s instead of163–168s to remove the blurred whip exit,with its167outputframes and all downstream timing preserved. Other source windows are unchanged.

Fixed display zoom ranges1.05–1.275. Excessive-crop candidates were retired before delivery. Selected depth/people shots retain more natural residual camera motion than V2's stronger lock,and are materially less cropped;this is a deliberate geometry/field-of-view trade-off,not a claim that every motion metric improves. No generated frames,local mesh,private upload,new tool trial or Gyroflow qualification.

All23ranges/3675frames have inverse-source bounds and positive sampled projective Jacobians. Selected encoded frames from every shot and temporal sequences for architecture,fast movement and people were inspected. Full-range fitted-motion diagnostics remain supporting evidence. The final fade makes whole-range tracking on shot22 unreliable;the matching first90frames before the fade were rechecked separately,with centre/scale diagnostics lower than V2. This does not constitute a full perceptual playback appraisal.

Final candidate remains122.5s1280×720/30fps. All5744AACpackets,PTS,duration and priming metadata match V2. Cover and separateFrenchSRT hashes unchanged. Full media decode and standard HTTP/file-hash/range package checks passed;shared player proof reused without a new browser session. The ending is the existing venue/date overlay and fade,without FWident. Whole-film owner creative review remains pending. No new film,release,PR or publication is counted.

## V4 — concise cut and shop-specific correction

Owner returned V3 for jerking/tremor in the Ghibli shop and relayed outside-viewer comments that the film felt too long. Maximum requested90s,prefer shorter. This is owner-reported feedback,not a measured audience experiment. The previously accepted B samples remain accepted at their wall-plane scope.

V4 is68.4s/2052frames,54.1s shorter than V3,with21selected shots. Six main narrative beats remain:venue,event,art,Ghibli,community/café and invitation. Five existing French narration stems are retained without regeneration;only the first Ghibli sentence is resynthesised with the same ff_siwis voice/speed/language. The two descriptive digressions are removed. Same Under the Lantern Glow source and colour treatment;music ducking/fades and separateSRT rebuilt to the new timing. No FWending.

The shop chapter is6.4s. Walking/tilting sweeps and the extended child/plush action are removed. Two short native video windows are independently tracked on static display regions with full planar correction and fixed crop;the blurred tail of the hanging-toy window is trimmed. An unsafe full-table projective candidate is excluded rather than forced. A2.8s deliberate photographic detail uses a sharp actual source frame at7.4s with a small smooth push;it is not claimed to be live camera motion or generated content. Retained V3 artwork ranges keep their exact decoded sampling phase before matrix sub-selection.

Encoded shop temporal samples and the whole-film selected-frame sheet were inspected. Both moving shop windows reduce fitted high-frequency centre/angle/scale diagnostics versus their raw windows,despite closer framing. Statistics,source texture and parallax limits remain separate from owner naturalness approval. All21selected ranges have valid source bounds and positive sampled projective Jacobians;the photographic insert is explicitly identified. Full decode,duration/dimensions,voice-stem hashes,SRT bounds,loudness and delivery integrity checked. Owner reported publication below;no separate detailed creative/listening appraisal recorded. No new film,trial identity,provider promotion,upload,PR or release.

## YouTube publication — 6 December 2026

Owner supplied [the published video](https://youtu.be/_7LQKnUuX0c) after V4delivery. Free YouTubeoEmbed returned the matching French title and channelABV|AI,Technology&Creativity. This verifies metadata availability,not public-versus-unlisted visibility,uploaded-byte identity or a separate creative/listening score. No metadata edit,paid analytics,upload or visibility change performed. Existing film/trial identities and scoped method limits unchanged.

## Final acceptance and recovery — 6 December 2026

During release preparation the owner explicitly confirmed V4 as the accepted
final and clarified that owner publication constitutes acceptance of the
identified delivered result. Creative/listening acceptance is recorded as
owner_report; earlier rejected versions remain historical. Technical QA, remote
byte identity and audience results remain separate. The existing project
recovery/delivery route now binds this exact accepted version. Fresh-process
reopening from the extracted candidate checks the page and each advertised file
through loopback range requests. Older creative waits are historical; unreviewed
listening observations for obsolete drafts are retained as nonblocking follow-ups.
