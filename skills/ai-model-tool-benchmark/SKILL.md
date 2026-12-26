---
name: ai-model-tool-benchmark
description: Design or audit matched comparisons of AI models, creative tools and production workflows. Use to choose a route for a specific shot or deliverable, compare measured outcomes, or identify when historical trials cannot support a ranking.
---

# AI Model & Tool Benchmark

Use the smallest decision the evidence can settle. Keep the existing experiment register authoritative. A historical replay does not constitute a fresh provider run. Never start paid jobs, upload private references, install tools or change the default workflow on the strength of a comparison.

## Before scoring

Write the production question, unit of comparison (model, workflow or finished output), hard acceptance gates, target metric, direction, practical tie margin and stopping rule. Keep criteria from before the trial separate from retrospective questions. If two objectives conflict, give a route per objective instead of inventing weights.

For each arm link the original evidence ID, version, mode, task input, settings, intervention, attempts and output. Mark unknowns. Keep failed attempts and include rejected results. Record a blocked paywall or missing feature as unavailable in that mode. A different endpoint cannot fill the gap. A published comparison film establishes publication only.

## Compare

1. Pair the same input and revision across arms. Check the actual artifact at the intended delivery size. Separate output validity, owner acceptance, labour, wall time, cost and audience outcomes. No proxy promotion. The closest rejected candidate is still rejected.
2. Identify which controls matter per metric. Different cache states invalidate speed comparisons even when geometry is comparable. A treatment applied to only one model confines visual findings to the combined workflow. Separate an export from a repaired copy.
3. For replicated runs preserve input IDs, raw values and spread. Group reruns by task. Never count retries as independent tasks. Compare time through the same acceptance point including setup and corrections. Keep native units separate. Do not rank missing values as zero.
4. For numeric pairs optionally run python3 scripts/paired.py FILE.json from this folder. One row per task and metric, after checking eligibility and reducing repeats consistently. Set matched only if both arms use a comparable protocol for this metric. Use evidence references for both arms. Null values or unmatched controls force abstention. Example input follows.

```json
[{"task":"cut1","metric":"frames","unit":"frames","direction":"max","margin":"0","matched":true,"arms":[{"name":"A","value":"720","ref":"probe A"},{"name":"B","value":"720","ref":"probe B"}]}]
```

This reports the numerical leader only. An acceptance gate or rights restriction still blocks use. Equal measured values do not prove equal quality. The script does not read or authenticate sources.

## Report

Follow the requested format. Otherwise give a task-specific decision with evidence on both sides, the strongest contrary result, what remains unmeasured and the cheapest check that could change the decision. For new tests freeze inputs and retry budgets, counterbalance order, blind creative review when possible and retain raw captures. For replays retain the original date and scope. No universal leaderboard from unrelated tasks.
