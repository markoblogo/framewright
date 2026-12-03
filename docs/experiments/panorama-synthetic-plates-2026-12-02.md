# Synthetic panorama plates: rotation,seams,poles and aspect layouts

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["three-js"], "case_id": "panorama-synthetic-plates-20261202"} -->


2 December2026. One case inside PANORAMA-PLATES-01. Wide/portrait files and the corrected attempt count once.

## Question,inputs and limits

Can an owned equirectangular calibration plate provide a same-position360°camera turn plus wide/portrait and pole views,with readable bearings and no missing background? Authored2048×1024RGB fixture has labelled North/East/seam180/West,grid,matched first/last columns and constant-colour caps. This is synthetic calibration,not an owner photograph,stitching test,world generation,HDR,stereoscopy or reconstruction.

Existing Three.js0.187.0/Chrome158.0.8127.89 and local FFmpeg;MIT engine,original texture/code,system fonts used locally. No new dependency,model,account request or paid call. Panorama is a fixed-centre distant environment,not geometry that supports parallax.

## Predetermined checks and failure

Check source seam columns,zero camera translation throughout the turn,0°/360°same-page equality,landmark readability,cap/pole views,two native10s24fps exports and full decode.

First implementation viewed ordinary sphere backsides and **mirrored the lettering**. Seam/pole numerical checks passed but operator inspection failed orientation. Preserve first receipt,screenshot and retired output hashes. Correction uses inward geometry with consistent winding and an explicit bearing rotation;place cards nearer the horizon and correct the fixture's East/West order. This is a same-case correction,not a second test.

## Actual outcome after correction

- Input first/last columns exactly match.
- Position remains[0,0,0] at sampled0/90/180/270/360°;same-page0°/360°render PNGs match in both formats.
- No missing-background sentinel pixels in the sampled surface/pole views or final decoded exports.
- Pole centre RGB exactly matches authored north120/156/206 and south66/115/101.
- Final decoded direction contact sheet inspected:North0,East90,seam180,West270 are ordered and readable without mirroring.
-1280×720 and720×1280 native10.000s24fps240frames each;full decode passes. Two aspect files are one case.
- Screenshot inputs are sRGB;H.264 matrix/primaries BT709,transfer sRGB/IEC61966-2-1,limited range explicitly retained. This is not a new colour-calibration qualification.
- Final browser/check/capture interval28.131s;preparation/correction/human effort not independently timed. No marginal paid calls.

## Five observations and disposition

Readability:corrected landmarks inspected in encoded four-direction contact sheet;motion:camera changes orientation with no translation;drawing stability:full-turn return exact in the loaded page;artifacts:initial mirror failure retained,poles/sentinel and decode inspected;control:saved source fixture,bearings,view and two aspect layouts.

Scoped synthetic implementation passes technically;owner evaluation unrecorded. Real photographic seam/stitch quality,exposure/HDR,stereo,translation and cross-browser colour remain unqualified. Keep the existing family reserve/partial for a real photographic plate;no provider or production-ranking promotion. Raw fixture,first failure,corrected recipe,masters and receipts remain in the private warm-up record.
