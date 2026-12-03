# PlayCanvas — controlled fly contact scene

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["three-js","playcanvas"],"case_id":"playcanvas-fly-contact-20261202"} -->

2 December 2026. One matched standalone-engine case:15s/360frames each in Three.js0.187.0 and PlayCanvas2.24.3,Chrome on the same AppleM4. Own articulated insect,floor,camera and absolute-time kinematic tripod action. This is not a biological neural model or physics controller.

## Source and controls

[PlayCanvas engine](https://developer.playcanvas.com/user-manual/engine/),MIT. Portable2.24.3npm archive verified against published SHA512 before execution;exact receipt retained. Original primitives and script,no downloaded third-party insect/model/texture. Existing Three.js baseline. Hosted Editor,MCP,Snapchat,account access and paid services not used or qualified.

121sample times check actual engine world positions and transformed cylinder endpoints against target poses,not only the shared sampler return. Stance feet remain planted through neighbouring times within the same cycle. Out-of-order reset and pixel replay at2/8/13s checked separately perengine. Offline captured movies:1280×72024fpsH264. Capture interval20.463s excludes setup,installation,earlier diagnostic attempt and human labour;not a real-time benchmark.

## Actual result and limitations

World-position error at most1.18e-7;transformed segment endpoints at most1.19e-7;contact-height error below1.50e-10;planted-foot slide0 at the sampled intervals. Reset frames identical within each engine;no page errors. Both15second exports fully decode. Diagnostic cues at2.4/6.4/10.4s mark L0 stance onset;decoded AAC threshold occurs1.71ms later. Cues muxed externally,not a native PlayCanvas audio-engine qualification. Test-only tones excluded from the film.

First diagnostic selected local−Y instead of+Y cylinder end and falsely reported0.435 endpoint error. Correcting the measuring endpoint fixes the check without changing geometry. Initial report retained;both attempts count once. Cross-renderer pixels are not identical or required. Technical scoped pass,owner appraisal unrecorded.

Readability:clear six-leg silhouette at720p. Motion:explicit alternating supports and swing arcs. Drawing stability:sampled deterministic replay passes. Artifacts:PlayCanvas lighting brighter than baseline;stylised rigid segments,not realistic anatomy. Control:matching world poses,camera,seek/reset and offline export. No inference about arbitrary scenes,collision physics,photometric equality,hosted integrations or native sound. Short labelled PlayCanvas gait reused in the film;no ranking/provider promotion.
