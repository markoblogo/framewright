---
name: production-post-mortem
description: Use after a correction or completed production to separate defects, changed scope and unverified benefits.
---

# Production Post-Mortem

1. Bind the original brief, revision, timecode, observed defect and corrected child. A new creative request belongs in scope changes. Record cost and attempts if known.
2. Recheck the failed condition across its whole affected range. Keep technical evidence separate from owner acceptance. Attach one narrow prevention rule to the existing case and name the next independent project where it can be challenged.
3. Report the rule, limits and retest. Time saved needs comparable timed work with the same quality bar. Keep audience impact unknown without analytics. Never automatically promote a preference into a global rule.

## Local check

Read scripts/check.py for the minimum input fields. From this folder run
`python3 -B scripts/check.py < case.json` on a private working copy.
The function takes a JSON object and emits one decision for review.
Treat input errors as unresolved. A passing check covers only supplied fields.
Keep evidence paths and unknowns in the existing project. Never publish,
send messages, purchase, or change records from this check.
