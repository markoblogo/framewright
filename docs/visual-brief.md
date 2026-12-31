# Choosing a visual approach before the edit

For a cut that already exists, try [Deslop Video](../skills/deslop-video/SKILL.md) and its [three matched comparisons](experiments/deslop-video.md) before commissioning new material.

Use the existing production brief. Start from the one line the audience needs to understand. Preserve the requested medium, the actual demonstration, the approved ident and recurring story elements.

## 1. At intake

Run the local shortlist before picking tools. Examples from the repository root:

```sh
python3 scripts/visual_brief.py mechanism --query "calculator chip memory"
python3 scripts/visual_brief.py space --query "paper map city"
python3 scripts/visual_brief.py state --query "message approval"
```

Select a shot purpose: `mechanism`, `space`, `sequence`, `data`, `state`, `light` or `impact`. Supply English terms from the brief. The seven starting sets refer to previously tested, owner-accepted uses. The query also searches the broader retained catalogue. Related examples need a separate fit check. A tool name alone cannot qualify a new use. Run the existing [ranking](../skills/video-production-router/references/arsenal-search.md) for covered tasks. Use `--unavailable TOOL` for known exclusions.

Check the linked evidence, constraints, licence, availability, budget and actual stock. Choose between the direct source and two materially different ways to explain the same beat. For example, show an actual calculator result, then use an exploded model to explain a part or a paper fold to explain shrinking memory. Label reconstructions. Preserve the direct recording for claims about observed behaviour. Prefer the less recently used technique among equally useful options. A colour change alone does not change the treatment. When no alternative helps, record why the original wins.

Use the active [queue](experiment-queue.md#production-opportunity-check) question only for an unresolved comparison. Read the current row and linked evidence first. Skip closed, duplicate, unavailable and unauthorised work. A suggested question does not count as a completed experiment. When useful, try 3–5 seconds on the same spoken line and compare comprehension at phone size, revision effort and visual continuity.

## 2. Before render

Exclude the retired filenames and IDs in `stock_exclusions` before selecting footage, even if the files are still on disk for earlier recipes. If the index is unknown, check the source inventory first. For Radar and science, verify the last three horizontal edits in chronological order, including returned revisions. Other series use their own history via `--history`. Check the studio index, retired stock and project-local assets. The default private history lives in `../records/rotation.json`. Use the same array of cuts as [radar_rotation.py](../skills/video-production-router/scripts/radar_rotation.py). Supply the actual proposed cut as a single object:

```json
{"cut":"sample/v1","style":"paper-set","tool":"papercraft","clips":[],"locations":[],"people":[],"hashes":[],"complete":true,"source":"shot-list.md","callbacks":[]}
```

For each generic cutaway include its canonical ID or stock filename, or a stable `local:` ID with the original file SHA-256 at the same index in hashes. Record original source IDs before cropping or re-encoding. Use consistent labels for people and settings, checked visually. List intentional callbacks with time and purpose separately. Empty lists mean no stock only after checking. Record missing information as incomplete. Check source, shot time, date and spoken line in the retained edit list.

```sh
python3 scripts/visual_brief.py space --proposal proposed.json
python3 scripts/visual_brief.py space --proposal rendered.json --record-rendered
```

A warning exits 2. Resolve repeats before rendering. Inspect recut footage, faces, locations, primary material and framing manually. The script compares supplied labels and hashes, not faces or every frame. Verify local hashes at the source. Never mark missing history clean. Record only actual renders with a distinct ID. Recording explicitly saves returned cuts with their findings too. Update existing library usage records for active assets. No browser, paid call, media generation or publishing is part of the shortlist.

## ZERO

1. Open studio episode shelves first, including future episodes, older sets, unused takes and existing cuts. Follow related shots across shelves. Check general cutaways, music clips, sound and new intake next. Keep one physical home per source. Reconcile incoming media on external storage before clearing verified local copies under the [storage policy](storage-policy.md#owner-selected-consumable-source-stocks).
2. Review whole runs on contact sheets and play shortlisted clips through with sound. Identify who acts, what changes, the consequence, continuity of props, light and costume, usable ranges, prior uses and restrictions. Shared filenames suggest a review group. Confirm sequence visually.
3. Before locking dialogue, pitch two orders from the strongest run. Preserve canon, accepted scenes and character identity. Let available action change the setting, point of view or outcome of an open beat. Record the change and source IDs in the brief.
4. Search the arsenal and queue for that specific material. Try recutting and redubbing motion first. For stills compare sequential panels, paper cutouts, layered depth or a practical miniature. Use 3D or effects for spatial or physical information. Rotate among suitable choices using actual recent cuts, including reused inserts. Record missing history explicitly.
5. Draw or generate only the smallest unresolved connector after an archive cut. Name the missing action, adjacent source IDs and why sound or a recut failed. At publication, match used ranges to the master, preserve shared dependencies and retire spent consumables with a receipt.

## Before first review

Use the [deslop-video procedure](../skills/deslop-video/SKILL.md) on the highest-risk beat and any distracting repetition. At intake replace the suggested question in `edit_check` with a concrete viewer question in the brief. On the first encode watch at speed with sound, then muted. Check the cue at the smallest intended player size with controls and captions. Log the result inside the existing proposal, for example:

```json
{"edit": {
  "cue": "00:14, four matches",
  "observation": "The older posts compete with the current sample.",
  "decision": "revise",
  "comparison": "A and B, 150 frames each, same speech. Four checks can be counted.",
  "tradeoff": "Keep the earlier dates in the preceding shot.",
  "rotation_note": "Repeat the source only to compare treatments."
}}
```

For a clear shot use `keep` with cue and observation. For `revise` or `revert`, include comparison and tradeoff. Address rotation warnings in `rotation_note`. Record other flagged passages in the linked brief. Run the same proposal check and record the actual inventory once with `--record-rendered`. Resolve `missing` or `review` before handoff or state the gap. A recorded note checks field presence only. It never dismisses a stock warning, proves playback or grants acceptance. Older inventories still work. No extra render for a clear beat.

## First production check

[Codex Cloud](experiments/codex-iphone-preview.md) used the mechanism shortlist and a three-edit rotation check. Keep scene-based ranking ahead of broad audio keyword hits. One accepted edit does not establish a time saving.
