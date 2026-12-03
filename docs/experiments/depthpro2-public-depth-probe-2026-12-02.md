# DepthPro2-H — non-commercial hosted depth probe

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["depthpro2"], "case_id": "depthpro2-public-depth-probe-20261202"} -->

2 December 2026. Owner explicitly retained non-commercial experiments as a valid studio use case. One completed hosted image inference, not general production qualification.

## Question and input

Can the public akhaliq/DepthPro2 route return a usable depth visualization for a newly authored input without downloading local weights? An original 768×512 synthetic scene contains three coloured blocks on a floor, in an intended near/middle/far arrangement. It is not a real photograph or calibrated metric-depth ground truth. Only this purpose-made nonsensitive fixture was uploaded; no owner private media or paused film assets.

## Actual execution

The public API accepted the 11,793-byte PNG and completed predict_depth, returning a same-size colour-depth PNG. Input/output hashes, request/event/result, source app.py and Space metadata are retained privately. Source identifies apple/DepthPro2-H plus the shared focal estimator; Space metadata observed revision eceafa2426310e7c4761810065a84a77530f2992. Exact runtime weight revision was not exposed. The 2.84-second wall interval includes upload,network and response; it is not an isolated inference or cold-start benchmark. No local weights,dependency installation or paid call.

## Observations and limits

The result visibly separates three block silhouettes from the floor and gives floor/horizon and coarse depth-plane structure consistent with the intended layout. The endpoint returned a colour visualization without calibrated raw depths, so metric correctness is unmeasured. Edge/hair/hand quality on photos,temporal stability,local Mac/MPS and the unofficial ONNX adapter were not tested. No new camera view,parallax film or renderer is claimed. Owner quality appraisal is pending.

Five axes: readability—coarse silhouettes and floor distinction observed;motion—not tested;drawing stability—single image only;artifacts—visual colour-map/edge inspection only,not a full real-scene stress test;control—one authored upload yields an output,with no parameter/revision control tested.

## Use scope

Apple research-only conditions remain recorded. They are a scope for eligible non-commercial research,not a blanket reason to discard the tool. Success here does not clear a commercial film or qualify the CPU/ONNX variants. Existing production rankings are unchanged. Public Nemotron demo access was probed separately and rejected before model execution because its requested 2000-second GPU allocation exceeded the anonymous/free route's limit;that is not a second completed model trial or a negative quality rating.
