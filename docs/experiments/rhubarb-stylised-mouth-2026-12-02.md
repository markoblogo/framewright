# Rhubarb: existing speech to editable stylised mouth cues

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["rhubarb-lip-sync"], "case_id": "rhubarb-stylised-mouth-20261202"} -->


2 December2026. One owner-requested internal follow-up of the existing Rhubarb Lip Sync queue family. A/B mapping and rendering are one case,not two trials.

## Question and source/runtime gates

Can actual local recognition produce editable timed mouth cues from an existing English take,and can short interpolation preserve closures/rests? No new voice generation,cloud upload,paid call or paused production work.

[Official Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync) releasev1.14.0,macOS ZIP86,870,942bytes,archive SHA256 f991deacac6c973a14a4431a16a58b842f436531e120cfaea142c87c0d3ab4c5. The x86_64 executable ran successfully on this arm64 Mac;no Rosetta or OS component was installed by the trial. Binary SHA25693fa4a16ae1cc88a89d59743057521407843fc7139e23808c9e6587c6cc946d3. Tool/dependency notices retained from the official package's MIT/permissive licence file;not redistributed in Git. Portable runtime stays on external studio storage;redundant downloaded ZIP retired after hash verification.

Existing studio-owned M1 English take from [GLB Car Lab](../productions/glb-car-lab.md),retained Supertonic3/OpenRAIL-M scope. Original source SHA2569b94b444414f73da5582f5b773dcbc8ef10b533e8a36474aad5e3d41671f140e unchanged. First5.5seconds end inside an instrumentally detected pause;pad to8seconds and convert to16kHzmonoPCM. Original character art/mouth drawings are authored for this test,no external portrait.

## Method and predeclared checks

Run actual PocketSphinx recognizer with a supplied dialogue hint,two threads,JSON export. Check valid shape alphabet,continuous ordered cue coverage,8s duration,silent tail,closure preservation and actual encoded output/audio. Compare raw cue switches against interpolation for the first min(35ms,quarter cue duration);both sides use identical sound,eye/head timing and drawings. No claim that RMS identifies phonemes or replaces listening.

## Actual outcome

- Recognition completed in15.342s:30 cues,all nine shape labels represented;continuous0–8s coverage.
- Two A-closure midpoint shapes remain exact under interpolation;added silent tail stays X.
-18 of192 matched face frames differ between A/B,so the transition variant is visibly distinct rather than a duplicate. This establishes no aesthetic winner.
- Some nonrest cues coincide with low-RMS bins,including preparation before thresholded speech. These observations remain in the receipt;they are not automatically errors or verified perceptual sync. No global retiming was applied to hide them.
-8s1280×72024fps/192frames with the same16kHz audio;complete decode passes;decoded AAC/input correlation0.999887. Audio content correlation is not pronunciation or listening validation.
- Render/encode/check interval18.895s,recognition separately above;preparation/human labour not independently timed.
- No music or sound effects in the comparison. Human listening and owner naturalness judgement unrecorded.

## Five observations and disposition

Readability:cue labels and original stylised faces inspected on decoded still;motion:real cue-driven mouth changes plus identical independent minor eyes/head movement;drawing stability:one original drawing system and retained cue data;artifacts:closures/rests checked,low-level-speech timing observations retained;control:editable JSON and two bounded transition mappings.

**Tested scoped,technical partial.** Recognition/data/export route works;perceptual sync,naturalness and preferred mapping await review. This does not qualify photoreal faces,acting,other languages or every voice. Remains a reserve follow-up pending that judgement;not a new narration provider or global production ranking. Recipes,voice excerpt,cues,logs,encoded master,licences and hashes remain in the dated private studio warm-up record.
