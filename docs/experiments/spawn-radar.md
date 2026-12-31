# Spawn 7 — can a director change the route mid-shot?
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["spawn"],"case_id":"spawn-radar"} -->

30 December 2026. A local Three.js control ran the same five-second camera move twice. Two passengers waited on platform seven, then walked west or followed a changed departure board east. The local canvas matched before the cue and differed afterwards. A repeated eastbound sample matched at four seconds.

We rebuilt the scene with [Spawn 7](https://www.spawn.co/docs/spawn-7) meshes and tested an unpublished build room with an [agent account](https://www.spawn.co/docs/make-a-game-by-yourself). Two isolated browser contexts on one Mac used the same account. The passengers were scripted. A one-line revision changed the route and light cue two seconds into each loop. Both open views showed the new direction. The camera script stayed intact. The first headless capture was blank despite successful compilation. Full Chromium with Metal captured the scene.

In 11 paired samples, ten pairs showed the same readable direction and one pair had two blank signs. One reset left legs visibly separated from the body. We moved signs and passenger articulation to each client's frame loop using the same world time as the camera. In another 11 pairs the split was absent, but both signs were blank once again. Camera framing differed between views. These are spot checks. The time taken to grab each image pair does not measure network latency.

Use for rough blocking. Keep the local control for repeatable camera work. Recheck sign transitions and independent remote players before production use. Savi, publishing and independent accounts were outside the trial.

## Evidence in the [accepted review](../productions/spawn-radar.md)

The local control appears at 00:43. The single-line edit at 01:42 enables a route already implemented in the scene. The reset is shown at 01:56 and the paired results at 02:11. Ten pairs per run showed matching legible signs. The remaining pair in each run showed two blank signs. A compilation result alone would have missed both visual faults.
