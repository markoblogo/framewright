# Inference demand sensitivity · JEPA scenario
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":[],"case_id":"jepa100-demand","no_tools_reason":"Illustrative sensitivity calculation with fixed hardware, utilization and output quality. No model benchmark."} -->

26 December 2026 · [Radar episode](../productions/jepa100.md)

Starting with 100 rack equivalents, assume each answer takes 1% of its former computing work. Vary only the request count.

| Requests vs baseline | Total work vs baseline | Rack equivalents |
|---|---|---|
| 1× | 0.01× | 1 |
| 100× | 1× | 100 |
| 1,000× | 10× | 1,000 |

The break-even point is 100× demand. This says nothing about actual adoption, training cost, energy use or stock prices. Sun’s claim is the story premise. The factor of 100 is a studio assumption.

The Three.js scene shows the first two scenarios. The labels count a rack as active at the midpoint of its height transition. The final jump uses a chart. The independent arithmetic and counter checks in productions/jepa100/check.py passed for frames 0, 115 and 218 with 100, 1 and 100 racks. See demand.json, studio.cjs and cut.py. Keep the demand multiplier visible when using this device again.

[Watch the published episode](https://youtu.be/65S99hvONdw).
