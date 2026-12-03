# Named GLB material edit, export and fresh-context reload

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["three-js"], "case_id": "glb-named-export-recolour-20261202"} -->


2 December 2026. Existing GLB-NAMED-01 follow-up; one bounded internal trial, not a new film. No source production was resumed or modified.

## Question and predetermined scope

Can one selected exterior material be cloned/recoloured, exported as an actual binary GLB and reopened without changing other materials, named-node transforms or mesh attributes? Use existing local runtime, no install/download, paid calls or publication. Record exact replay separately from structural validity.

Success checks: original hash unchanged; non-target material records unchanged; named-node transforms within 1e-5 with quaternion sign equivalence; geometry/index byte hashes unchanged; target linear colour within 1e-6; reverse seek at three checkpoints; exact fresh-context image comparison reported honestly; 8 seconds /192 frames fully decoded.

## Sources and execution

[Car Concept](../productions/glb-car-lab.md) by Eric Chadwick / Darmstadt Graphics Group, based on Unity Fan's original model, CC BY4.0; marks excluded from that licence. Existing source revision 8f492390ddc7a2ae221a1369ef560589cf8c70fb and GLB SHA256 c272098089d78c5cd9fd9f24ff50ee8acf8d932c55f2d55fc10adb6c8998966b retained. Attribution and modification notice are in the trial. Source file unchanged.

Retained Three.js0.187.0 core/GLTFLoader/GLTFExporter, Chrome158.0.8127.89, Node22.14.0 and existing Playwright. [Exporter API](https://threejs.org/docs/pages/GLTFExporter.html). This is a new pinned runtime scope, not a replacement of the earlier0.180.0 evidence.

Clone only BodyDoorRColor1's material; keep other door descendants intact. Set authored lime exterior colour, export binary with onlyVisible=false, open the saved file in a second browser context. Geometry and materials are inspected before presentation; normalization stays on a separate presentation group. The scene shows a short rigid panel separation and changing view; it is not a mechanically correct hinged-door animation.

## Actual outcome

- 109 loader meshes before/after; named transforms equivalent, attribute/index hashes and material records retained. This loader's109 is not the earlier runtime's97-mesh inventory.
- Target colour error0; no changed non-target material records.
- Modified GLB13,634,156 bytes; retained private export/hash and inventories.
- Three reverse seeks reproduce PNG exactly in the same page.
- Exact fresh-context picture equality **failed** at all three checkpoints. Excluding different titles/footers, only6/13/6 pixels differ at3/5/7 seconds; PSNR82.01/68.20/76.20dB. Structural equivalence does not imply bitwise GPU rendering.
- Silent1280×720 H.26424fps,8.000s,192frames; complete decode passes;191 moving picture frame pairs. Selected decoded frames inspected.
-29.973s browser/check/export/render interval; preparation and human labour not independently timed. No marginal paid calls.

The first harness wrongly compared raw quaternion signs and included different title overlays in fresh-picture comparison; that receipt remains retained. q and -q represent the same rotation, so orientation-equivalent tolerance was applied without changing the1e-5 threshold. Material selection was also narrowed from an entire door subtree to one exterior mesh.

## Five observations, decision and limits

Readability: selected lime panel remains identifiable; motion: view and rigid panel actually move; drawing stability: same-page repeat passes, fresh-context strict pixels fail; artifacts: sampled mesh/encoded picture inspected, no general visual-quality score; control: isolated edit and saved-file reload work at this scope.

Owner appraisal not recorded. Material export/reload is supported at this bounded scope. Meshopt, skins/animation export, a clean independent machine and exact fresh-context pixels remain unqualified. Existing production rankings unchanged. Private recipe, masters, first-attempt receipt, current inventory and hashes are retained in the dated internal-warmups studio record.
