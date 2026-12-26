---
name: ai-film-budget-estimator
description: Estimate AI film and video production costs from shot lists, quotes, credit pools and labour. Set retry scenarios, flag budget gaps and reconcile a frozen plan with observed usage or receipts. Use for preflight and cost reviews, never to authorize purchases.
---

# AI Film Budget Estimator

Work read-only. Keep existing project records authoritative. Use a disposable estimate or the requested document. Never place an order, change a cap or submit a generation.

## Define the scope

Name the deliverable, cut, revisions included and cutoff. Separate reused assets from new billable attempts. Count generated clips at the provider's billable length, including failed paid takes, not seconds that survive editing. Include reference preparation, sound, edit, QC and delivery if in scope. For a quick review use one line per distinct rate. For film retain shot IDs, model, resolution, duration, audio settings, date and source of each quote.

## Price the plan

Group by supplier, native unit, eligible pool and expiry. Treat cash, subscription usage, labour minutes and elapsed wait separately. Shared credits must have a single allocation. Never infer a cash price from free or sponsored credits. Report unpriced work explicitly, even with zero purchases.

For each line show billable count × rate, then incremental retries × rate. The retry count is extra attempts across that line. If no retry limit was supplied, leave the ceiling unknown and show the marginal next take. Label any scenario assumptions. Preserve the pre-work plan. A reservation can proxy a quote in a retrospective replay, never a settlement or an independent prediction.

For multi-line arithmetic run python3 scripts/estimate.py PLAN.json from this folder. Supply a JSON object with lines and optional pools. Example:

```json
{"lines":[{"id":"S1","unit":"vendor:video","count":2,"rate":"9","extra":1,"source":"quote A"}],"pools":{"vendor:video":{"cap":"22","balance":"17"}}}
```

Amounts are nonnegative decimal strings or null. Counts are integers. Missing rate or extra means unknown. Cap and balance mean independently available amounts for this scope after prior commitments. Output gaps are available minus planned. A display rounded to whole credits cannot prove exact fit. Mark an exact-cap or uncertain quote for confirmation before spending. A cap cannot substitute for an account balance. Show which optional attempt to defer, or the smallest change that fits each constraint.

## Reconcile

Use the existing studio cost report when present. Match each operation and unit once. Keep estimates, open reserves, metered usage and receipts in separate columns. A receipt supersedes usage for a settled total. Apply documented adjustments once. Do not treat unused authorisation, balance or unused subscription value as spend. Report actual minus frozen estimate only for matched complete scope and identical units. Flag missing, disputed or repeated records. Stop short of a full production total if labour, rates or overhead are missing.

Return a short decision, per-pool table, assumptions, missing evidence and next check. Keep client price, margin and internal cost distinct. State the bounds of any historical result.
