---
name: youtube-publishing-seo
description: Use when preparing a YouTube or Shorts release, checking editorial metadata, playlist choice and the selected master against acceptance.
---

# YouTube Publishing & SEO

1. Find the exact owner-accepted revision and independent SHA256 in the retained receipt. Check the catalogue for landscape versus Shorts conflicts. Unknown acceptance or format conflicts stop handoff.
2. Read the transcript. Lead one truthful title with the concrete result. Write a useful description with primary links and disclosures, show a bold playlist name without a link or Copy control, then relevant comma-separated tags. Prefer an existing playlist. Mark a proposed new one for review. Avoid padding. Document exceptions to the length targets.
3. Use the existing delivery builder and inspect its receipt, subtitle language, cover, actual preview status and unresolved issues separately. Supply the selected file explicitly to the check. Report revision, copy gaps and outstanding decisions. No platform changes.

## Local check

Read scripts/check.py for the minimum input fields. From this folder run
`python3 -B scripts/check.py < case.json` on a private working copy.
The function takes a JSON object and emits one decision for review.
Treat input errors as unresolved. A passing check covers only supplied fields.
Keep evidence paths and unknowns in the existing project. Never publish,
send messages, purchase, or change records from this check.
