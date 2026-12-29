---
name: ai-film-production-planner
description: Use before a film shoot, recording or generation run to break down an approved brief into feasible shots and hold points.
---

# AI Film Production Planner

1. Read the current brief, accepted references, existing shot plan and budget. Keep their IDs. For a short use one row per beat. For narrative work include POV, continuity in/out and predecessor IDs. Flag cycles or missing IDs before scheduling.
2. For each row list required inputs, source and rights, expected duration, performer or tool, retry cap and stop condition. Estimate the maximum via the budget estimator. Unknown costs and additional attempts require review.
3. Check each row separately. Pass only independently verified inputs as available. Report ready work first, held dependents with reasons, and the next cheap proof. Preserve explicit pauses. Reconcile attempts against the same plan.

## Local check

Read scripts/check.py for the minimum input fields. From this folder run
`python3 -B scripts/check.py < case.json` on a private working copy.
The function takes a JSON object and emits one decision for review.
Treat input errors as unresolved. A passing check covers only supplied fields.
Keep evidence paths and unknowns in the existing project. Never publish,
send messages, purchase, or change records from this check.
