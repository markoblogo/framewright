# Blender texture role and GLB export

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["blender"], "case_id": "blender-texture-role-20261208"} -->

Executed 8 December 2026 under OCIO colour handoff. One bounded case including retries; no new lifecycle row, paid call, model or account access.

## Actual result

Blender 4.5.15 LTS. Same original PNG and scene; fixed camera/lights/Standard view/exposure/gamma. Only sRGB versus Non-Color image interpretation changes. Two native 16-sample denoised product renders differ. Both GLBs have the same full SHA-256, baseColorTexture material slot and embedded PNG. This is a bounded export observation, not a general glTF defect.

## Limits and failures

Native orbit preview has visible low-sample grain. A slow denoised animation attempt was stopped; a 48-frame-per-branch 2-sample native orbit completed. No standalone OCIO/ACES/HDR qualification. The proposed separate data-map shader probe remains unrun. Native Blender GLB reimport was subsequently executed for the full review: both return an sRGB image node. No arbitrary shader-graph preservation is claimed.

## Reuse

Reused in the 28-second [texture-role pilot](../productions/texture-role-pilot.md). English native UI and separate SRT; full source/config/logs and unchanged native assets retained in the private external production. Technical, sampled visual checks and owner creative/listening review remain separate. No full-film acceptance, publication or ranking promotion.


## Accepted pilot and full-film reuse

Owner accepted the exact28spilot8December2026 and authorized the107.5sfull review. Full-film creative/listening remains pending. Finishing/reimport/capture reuse is within this case,not a new trial or broad renderer qualification.
