# Subscription sensitivity test
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":[],"case_id":"cyberfirm-model","no_tools_reason":"Paired business scenario with sensitivity analysis. No tool evaluation."} -->

A one-point change in assumed cancellations reverses the preferred plan.

Start with 1,000. Each month use next = previous × (1 − cancellation rate) + signups. At 120/10% and 100/8% both end month one at 1,020. Month twelve gives 1,143.51 and 1,158.08. At 100/9% the second plan ends at 1,075.28. Equal assumed cost, expected counts, no live advertising or causal shipping claim. Reproduce with sim.py.

[Production](../productions/cyberfirm.md)
