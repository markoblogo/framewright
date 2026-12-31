# Start / continue / correct

After a publication link arrives, record the accepted revision and apply the [post-publication storage checklist](storage-policy.md#after-publication).

For an editable asset handoff, follow the [isolated rebuild checklist](release-notes-0.18.0.md#repeat-the-check-on-another-edit).

For an interactive introduction to mesh topology, [play QuadLab](https://markoblogo.github.io/framewright/quadlab/) or read the [five-level guide](quadlab.md).

Choose the task below. [Production and research direction](next-cycle.md) tracks the public methods programme;
[roadmap](roadmap.md) governs priorities and release gates. Production records belong
in a private project folder; example files are demonstrations, not your live project.

[Public methods and private records](public-scope.md) define the boundary of this
repository. Internal administration is not a prerequisite for trying a production
plan or adapting a recipe.

## Review an edit locally

For an existing cut, start with the [TONFELD workflow](methods/tonfeld-local-review.md).
Confirm source identity before inspecting a frame. For a reproducible example,
see the [one-frame test](productions/radar-redaction.md).

## Start a film

For ZERO, begin with [episode shelves and complete sequences](visual-brief.md#zero). Let the material suggest the scene before choosing a tool.

Before the first handoff, [check the encoded beat](visual-brief.md#before-first-review) and log the actual cut, including returned edits.

At intake, before choosing a renderer or stock, run the [visual shortlist and rotation check](visual-brief.md) for a specific shot in the request. Put the choice in the existing brief. Recheck the actual stock proposal before rendering and log each rendered revision, including returned cuts.

For [0.20.0](plan-0.20.md#during-an-edit), select a previous correction and a relevant experiment in the existing brief. Compare recent footage and graphics before choosing shots. Keep a note of the decision and check the encoded result before review.

Tell the agent the intended viewer/result, source material, language, aspect ratio,
length, deadline and budget/tool limits. Unknown answers stay visible; ask only
questions that change the production choice. A usable request can be:

Choose one YouTube format per story, including pilots, Radar and science films.
Default to landscape. A planned or published landscape video rules out an equivalent
YouTube Short. A planned or published Short rules out an equivalent landscape video.
Check both the catalogue and the production queue before suggesting a format.
A different title, duration, crop or edit of the same story still counts as a duplicate.
TikTok may accompany either choice or stand alone. Suggest it proactively when
there is a strong opening and payoff. Check recent TikTok posts first and wait
for the owner to select optional versions.

> Make a40-second English guide from my photos and footage. YouTube16:9 first,
> free tools on my Mac, no publication. Show the proposed source clips before assembly.

Before every production choose at least one relevant experiment using the [production opportunity check](experiment-queue.md#production-opportunity-check). Run it during production and record the result before closeout. For full film/concept trailers use [trailer development](methods/film-trailer-development.md).

1. Review existing sources and permissions; distinguish find/adapt/create. Search the [existing arsenal and retained applications](../skills/video-production-router/references/arsenal-search.md) by task/style/technique before choosing tools;read scope,quality observations and owner decisions separately.
2. For reusable or stateful motion, use the [readable motion specification](../skills/video-production-router/references/motion-spec.md) alongside the existing brief and recipe; keep current status in the journal. Apply relevant [video-taste rules](video-taste.md) in the same brief, then agree a short concept and feasible production route with gaps, tradeoffs,
   observed or unknown costs/time, and a small pilot. For a fiction-book film,
   first use the [creative proposal and case recommendations](creative-proposal.md):
   explain the viewer result, full-film action and why the chosen technique fits.
   A provider listing is not access; a technical route is not an approved treatment.
3. Create the private project checkpoint, retain inputs and decisions, then execute
   the authorised stage. Review pilot before expanding production.

[Production guide and setup](production-guide.md) ·
[Unified proposal](../skills/video-production-router/references/producer-brief.md) ·
[Project journal](../skills/video-production-router/references/projects.md).

For a harmless local demonstration, from the repository root:

```sh
python3 skills/video-production-router/scripts/plan.py examples/briefs/mixed-promo.json --format markdown
```

This prints a proposal, not a film. Actual tools/dependencies and authority are
checked for the selected route; no global prerequisite installation is implied.

## Continue a project

Give the agent the existing private `project.json` path. Start with:

```sh
python3 skills/video-production-router/scripts/project.py brief /absolute/private/project.json --json
python3 skills/video-production-router/scripts/project.py blockers /absolute/private/project.json --json
```

Read the selected exact final, current-version reviews, explicit waits and latest
checkpoint. Distinguish historical preparation text from later accepted receipts.
Changed sources/checks require reconciliation, not blind retry. If an accepted revised creative review explicitly replaces an old request,use the [review-history procedure](../skills/video-production-router/references/projects.md#replace-an-obsolete-creative-review-wait-explicitly);selecting a final alone does not retire waits. A ready-task
suggestion is not execution authority. Resume only the authorised stage; preserve
accepted bytes and owner choices, including “internal only” and no-publication.
If a real answer is missing, report that gap while continuing independent work.

To reopen an accepted review or publication package, use the **Review deliveries**
section of the brief. It gives the exact revision, file links, availability of
publication copy or lesson materials and the local restart command. The same brief
shows the remaining owner decision and proposed next action. Registration and
reopening are described in [review-delivery recovery](../skills/video-production-router/references/projects.md#reopen-an-accepted-review-delivery).

[Recovery procedure](../skills/video-production-router/references/projects.md) ·
[Selected-final recovery evidence](experiments/selected-final-recovery.md) ·
[Current release scope and limits](release-notes-0.12.0.md); [dated readiness audit](release-readiness-0.12.0-2026-11-26.md).

## Correct a fragment

Record four things: **interval, defect, desired change, what to preserve**. Example:

> At12–14s the caption covers the subject. Move it above the subject; preserve
> the voice, music, scene duration and all other shots.

Retain the original under its own ID, make the edit in the selected tool, and retain
the correction under another ID. Do not replace the accepted final before review.
Create a before/after comparison with neighbouring seconds; inspect the actual
encoded files and sound. Record technical, listening and creative results against
that exact revision, then explicitly select a final if accepted.

[Real worked example: Pantheon v2 → v3](productions/pantheon-chatgpt-orb.md#worked-example-v2-to-v3) shows the owner note, permitted interval, protected elements, failed join, comparison and accepted exact versions.

[Request and compare commands](../skills/video-production-router/references/revisions.md) ·
[External-editor return](../skills/video-production-router/references/otio-export.md#safe-return-from-an-external-editor).
Caption geometry and reading time are different checks; [timing preflight](../examples/production-reuse/README.md)
is an English heuristic, not an automatic retime or approval.

Vertical videos omit the FW ident/sting by default unless explicitly requested. Check the encoded end-to-start transition under [VT-VERTICAL-LOOP](video-taste.md#vt-vertical-loop--no-branded-outro-by-default).

## Shared boundaries

No new paid call, upload or public publication follows from an example, old approval
or a “ready” status. Keep platform/model/media rights, technical QA and owner review
separate. Reuse the existing journal/executor; don't create another scheduler or
approval database. [Experiments and limitations](experiments.md) · [Checks](checking-policy.md).
