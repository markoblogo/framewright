# ROAM: a pause-only change in saved native Blender scenes

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["blender"], "case_id": "roam-native-pause-20261202"} -->

2December2026. Existing family **PARAM-SHOT-01**.

The native branch previously left open by the Three.js delay trial was executed in Blender4.5.15LTS(build5afeabba6097). One original8s192frame scene per arm;A pause1.25s,B pause2.25s,24fps,960x540 Workbench. Existing Three.js evidence was not relabelled as Blender execution.

Saved native A/B files were independently reopened. A1887object-state-pair comparison across111corresponding frame times after the pause showed maximum serialized matrix-component difference0at recorded6decimalprecision,with B24frames later. End states match. Frames1,95,24,160were visited out of order/repeated;all native state comparisons match.

Camera,light and material records match. Vertex coordinates and oriented face connectivity match. Raw mesh digests do NOT match:ten UV-sphere objects have different polygon ordering between independent builds. The recorded resolution canonicalizes cyclic face starts and face order while preserving winding;raw mismatch remains retained. This supports geometric preservation,not identical native file/mesh bytes. No exact encoded-pixel equivalence is claimed.

Both8s192frame exports and the side-by-side comparison fully decode. Operator inspected actual encoded approach,detour and goal samples. Foot anchors and two-link joints are authored kinematics;no physics/contact-force or arbitrary rig qualification. Owner judgement of movement/usefulness is pending.

Native render wall times are36.73sforA and the retained Bdriver interval;labour and peak memory not measured. No paid calls,model downloads or installations. A/B,renders,reopen checks and the comparison are one case,not multiple executions.

Five observations:readability—goal/path visible;motion—body,yaw and leg geometry move;drawing stability—fixed native scene/camera;artifacts—raw face-order difference and stylised unvalidated gait retained;control—pause edit shifts matching phases24frames with stable final state. Narrow technical scope passed;owner creative/listening review separate. Existing decision rankings reviewed unchanged.
