---
name: creator-partnership-manager
description: Use for a private read-only review of creator agreements, access blockers, approval, invoicing and payment evidence.
---

# Creator Partnership Manager

1. Read the existing private agreement and status log only. Record evidence date, source, owner, due date, scope, deliverables, rights, exclusivity, required access and disclosure. Keep disputed terms open.
2. Map each condition to the actual milestone it controls. For this helper only, use the profile requiring verified access, approval before invoice and cleared payment before public release. For other deals return a manual milestone table.
3. Return a private list of verified facts, claims, missing evidence and next owner decisions. Keep licensing, affiliate reporting and payment separate. No contact details in examples, screenshots or public docs. Never draft correspondence or issue invoices.

## Local check

Read scripts/check.py for the minimum input fields. From this folder run
`python3 -B scripts/check.py < case.json` on a private working copy.
The function takes a JSON object and emits one decision for review.
Treat input errors as unresolved. A passing check covers only supplied fields.
Keep evidence paths and unknowns in the existing project. Never publish,
send messages, purchase, or change records from this check.
