# Save and resume a production project

## One explicit local execution

The optional `executor.py` adds a bounded step to this journal. Register the source,
an output of kind `review-report`, and a task that requires that output. Preview
first, then explicitly execute exactly one local media inspection:

```sh
python3 skills/video-production-router/scripts/executor.py local/my-film/project.json --step inspect --source input:source --output report
python3 skills/video-production-router/scripts/executor.py local/my-film/project.json --step inspect --source input:source --output report --execute
```

The step must be ready, dependencies and retained files valid, and the output
unoccupied. To create a single contextual review clip, declare a `review-preview`
output required by the ready step and run:

```sh
python3 skills/video-production-router/scripts/executor.py local/my-film/project.json --step review-clip --source output:film --output clip --tool review-clip --start 42 --end 44 --context 1
python3 skills/video-production-router/scripts/executor.py local/my-film/project.json --step review-clip --source output:film --output clip --tool review-clip --start 42 --end 44 --context 1 --execute
```

Context is 0.1–5 seconds on each side; the requested interval plus context is at
most 30 seconds. Edges are clamped to the source. The worker uses the existing
editing proxy (640×360, 24 fps), adds silence when the source has no audio, and
fully decodes the result. It records the actual bounds and exact source revision;
the linked pending decision becomes stale when that source is replaced. This is
a review proxy, not a corrected edit or an approval of the source/master.

For an existing saved Blender shot, use the [R01 route binding](route-admission.md#saved-blender-shot-r01),
a declared `shot-preview` output and `--tool saved-blender-shot`. Here `--start/end`
are exact zero-based, end-exclusive frames. Selected admission is mandatory; the
render, state, PCM and receipt remain review-pending.

To compare an existing correction, first retain distinct before and after files
and create a pinned revision request as described in [precise revisions](revisions.md).
Declare a `revision-comparison` output required by the ready step, then preview and
run the existing comparison helper through the executor:

```sh
python3 skills/video-production-router/scripts/executor.py local/my-film/project.json --step compare --source output:after --output comparison --tool revision-comparison --request output:revision:caption-position --context 1
python3 skills/video-production-router/scripts/executor.py local/my-film/project.json --step compare --source output:after --output comparison --tool revision-comparison --request output:revision:caption-position --context 1 --execute
```

The resulting report and `review.md` link both review clips and, for video, their
keyframes. An optional pair `--after-start` and `--after-end` maps an interval that
moved. Source, request, comparison and previews are pinned in the journal; replacing
any dependency makes the pending decision stale. Decode success does not establish
that the requested change or preservation requirements passed. Record their actual
checks using `revisions.py review`; neither this nor comparison approves the film.

Only these three fixed local actions are permitted. The executor does not accept
arbitrary commands or authorize remote calls, paid actions or publication.
Cooperating invocations take one nonblocking host lock and the project lock. A run
retains its output and records an event, but leaves the step planned for a human
to inspect and mark. Failed executions record a failure; decode does not establish
creative or listening quality. The lock cannot constrain unrelated applications.

`project.py` stores a local brief, frozen plan, readable packet, file pins, manual
step states and history. `resume` shows where to continue; it never runs production.
Python standard library; checkpoint writes/locking are tested on macOS and Linux.
Windows, network filesystems and recovery after disk/filesystem failure are unqualified.

## Start once

From a checkout (or use the installed skill's script path):

```sh
mkdir -p local/my-film
python3 skills/video-production-router/scripts/project.py init examples/briefs/mixed-promo.json local/my-film/project.json
python3 skills/video-production-router/scripts/project.py packet local/my-film/project.json
python3 skills/video-production-router/scripts/project.py resume local/my-film/project.json
```

`init` refuses to overwrite. Source kinds are not actual files; register the files
you will use. Relative references are stored from the manifest directory; media is
not copied or committed. Keep project/media roots mounted in the same relationship.

```sh
python3 skills/video-production-router/scripts/project.py retain local/my-film/project.json approved-cover /absolute/path/to/approved-cover.png --input
```

Complete preflight/source review only after doing that work. Evidence is a manual
note/reference to observed work, not a generated proof. No tool is installed and
no licence, budget or permission is automatically validated.

```sh
python3 skills/video-production-router/scripts/project.py mark local/my-film/project.json source-review --state done --evidence 'Source claims and authorised input versions reviewed; see my source notes'
python3 skills/video-production-router/scripts/project.py mark local/my-film/project.json preflight --state blocked --evidence 'Selected runtime is unavailable; no installation authorised'
```

## Continue after stopping

Start with the short `project.py brief PROJECT.json`; use the detailed status below
when needed. [Working brief contract](project-insights.md#start-a-session-with-a-working-brief).

```sh
python3 skills/video-production-router/scripts/project.py resume local/my-film/project.json
python3 skills/video-production-router/scripts/project.py status local/my-film/project.json --json
```

These read the saved checkpoint and hash registered files. They show ready steps,
missing/changed files, blocked work and output IDs. They never infer completion
from an existing filename, recalculate choices or run queued commands. Changed
planning sources produce a warning; the original plan stays frozen. Review it
before further production; use a new project for a changed brief/plan and preserve
the old checkpoint as evidence. This is not in-render-engine checkpointing.

After an independently authorised scene export, retain its real file using the
output ID from status. Hash registration records bytes, not a successful decode:

```sh
python3 skills/video-production-router/scripts/project.py retain local/my-film/project.json scene:1:video-export /absolute/path/to/scene.mp4
python3 skills/video-production-router/scripts/project.py mark local/my-film/project.json scene:1 --state done --evidence 'Authored/exported; native file retained; see production log'
```

A scene requires its declared outputs and completed source-review/preflight.
Its QA remains planned. For a scene requesting stills/voice too, retain those outputs
as well. Video assembly requires authored scenes and its own `final-video` file.
Separate output QA, human narration/final-master listening (or intentional-silence
confirmation),delivery,optional creative review
and publication records remain separate. `publication` stores an outcome only;
it grants no upload authority. No command uploads, generates or decodes media.

Use `mark ... --state blocked --evidence 'reason'` to record a pause; `planned`
reopens work. Changing a step invalidates downstream recorded completion. A frozen
unmet routing requirement cannot be overridden as done/planned: revise the brief
in a new project. Done always means operator-recorded, not independently verified.
Use the saved packet and [full handoff contract](handoff.md) for actual QA.

## Input changes and safe writes

Changed/missing pinned bytes block forward completion until reviewed. `retain`
refuses to replace a different existing pin without `--replace`. An accepted input
change reopens all steps; a replaced output reopens its authoring/QA and dependent
assembly/delivery/review steps. Old states and pins stay in history. Reattaching
identical bytes/path is a no-op. This is conservative dependency invalidation, not
semantic knowledge of which pixels or words changed.

Same-directory atomic replacement keeps the previous complete checkpoint on a
failed write. An exclusive OS lock rejects concurrent writers and is released on
process exit/crash; the harmless `.lock` file can remain. Do not edit the frozen
brief/plan/packet in place; their digests detect accidental drift. This is local
integrity bookkeeping, not signed attestation or a security boundary. Keep backups.

Manifests contain local paths and evidence notes: keep them in ignored `local/` or
`.framewright/`, review before sharing, and never include credentials. Cross-machine
runtime portability, media recovery and automatic production execution are not provided.

## Project memory and revision-bound observations (schema 2)

New `init` projects use schema 2. Old schema-1 projects remain readable without
modification. Upgrade explicitly: `project.py migrate local/my-film/project.json`.
The original bytes are saved as `project.json.v1.bak`; an existing backup is never
overwritten. Repeating migration on schema 2 is a no-op. If an interrupted migration
left only a backup, preserve/check it before recovery; never delete it blindly.

For a game, virtual set or existing production without a router brief, create a
manual project instead of inventing a qualified renderer or fake video plan:

```sh
python3 skills/video-production-router/scripts/project.py create local/my-film/project.json --goal 'Book virtual set and later films' --note 'Local alpha; production currently paused'
python3 skills/video-production-router/scripts/project.py asset local/my-film/project.json voice --kind narration
python3 skills/video-production-router/scripts/project.py retain local/my-film/project.json voice /absolute/path/to/voice.wav
python3 skills/video-production-router/scripts/project.py observe local/my-film/project.json output:voice --kind listening --result rejected --actor owner --provenance owner_report --note 'Owner rejected pronunciation; recording required'
python3 skills/video-production-router/scripts/project.py task local/my-film/project.json owner-recording --label 'Receive owner recording' --waiting-for owner --note 'Owner deferred recording'
```

`describe PROJECT --goal TEXT --note TEXT` updates purpose/context with history.
Manual projects share the same pins, tasks, atomic writes and journal, but their
`packet` explicitly has no tool plan. They do not qualify arbitrary game engines.
Declared assets may be pending; retaining a filename does not generate or approve it.

`task PROJECT ID --label TEXT` adds an explicit work item. `--after ID` and
`--requires OUTPUT_ID` repeat; dependencies/output declarations must already exist,
so the CLI cannot create a dependency cycle. `--waiting-for PARTY --note REASON`
records an explicit wait. Use `mark` to reopen or finish it after the actual work.
Receipt/file changes never silently remove explicit waits. Append a replacement
work item for a revised task; do not edit frozen routing requirements in place.
Use `--check-kind technical|listening|creative|provider|publication` with required
artifacts to connect a check task to its observations.

Observation subjects are `input:ID`, `output:ID`, or `project` for decisions only.
Files must be retained and match their pins before an observation can be recorded.
Kinds/results are separate:

| Kind | Results |
| --- | --- |
| technical | pass, fail, pending |
| listening / creative | accepted, rejected, pending |
| decision | accepted, rejected, deferred, proposed |
| publication | published, removed, pending |
| provider | approved, rejected, pending |

Every observation requires `--actor`, `--provenance` and `--note`. Provenance is
`owner_report`, `operator_observation`, `supplied_report` or `independent_check`;
`administrative_change` records CLI-generated pending checks without asserting QA.
Source labels are not actor authentication or verification performed by the CLI.
`--observed-at` accepts a timezone-aware ISO timestamp when actually known; otherwise
observation time stays unknown. Recording time is always retained separately.
Decisions require `--topic` so unrelated decisions cannot silently replace each other.
Project-wide decisions bind the current goal/context; artifact decisions bind bytes.

Use repeated `--depends-on input:ID` / `output:ID` to bind a receipt to relevant
source revisions as well as its target. Replacing narration does not invalidate an
unchanged image's creative receipt. A mix receipt depending on that narration
becomes stale. Input changes still conservatively reopen task completion as before;
observations are scoped separately. Dependencies are operator-declared, not inferred
from media, nested JSON references or semantic content. Register relevant sources.

The latest receipt per subject/kind/topic is effective only for matching files and
dependencies. Older/superseded/rejected/stale entries remain in the journal; an old
approval is never resurrected merely because the latest receipt is stale. Failed,
rejected, pending or stale evidence blocks a linked check; recording a failure also
reopens completed checks and their dependants, preserving authoring work. Accepted
receipts never complete tasks automatically. `resume --json` exposes current
observations, stale receipts, explicit waits, evidence blockers and labelled next
actions. `journal PROJECT --json` reads all observation and task history.

Publication observations require `--url`; `published` also requires explicit
`--visibility public|unlisted|private|unknown`. The URL is never fetched. Record the
source in provenance (e.g. owner-supplied link); no URL implies an upload grant or
provider approval. Record planned removal as a decision, not as `removed`. Actual
removal needs a prior publication entry; it does not erase technical receipts or
locally retained files. Different URLs remain separate publication histories.

The journal is append-only through this CLI, with an accidental-drift checksum.
It is not signed, tamper-proof or an authority/security boundary. Private context,
receipts and paths remain local; the CLI does not redact secrets for publication.
The frozen packet is the original planning handoff; `resume` is the current work
view. No command produces media, performs a check, downloads a model or publishes.


## Continue from script to delivery

[Production composition](production.md) adds a shared material catalogue, scene
script, separate main/Short edits and local delivery kit to the same project.
`compose` explicitly imports the current specification; `board`/`resume` expose
missing takes/narration, rights and output checks. `bundle` collects existing finals
and a review report, without completing tasks or uploading anything. Old projects
without a composition remain readable and keep their previous behaviour.

Publication removal requires a prior publication receipt for the same retained
file revision and URL. Keep older published versions as distinct retained
artifacts when replacing production files; a new file must not inherit an old
publication or removal. Routing blockers remain in `blocked`; only explicit
external parties/reasons appear in `waiting`.

Replacing a retained output also reopens checks whose latest receipt pins that
output through `--depends-on`, and their downstream tasks. Authoring tasks that
do not require the replaced output remain done. A fresh scoped receipt is needed
before the reopened check and delivery can be marked done again.

## Derived documentation and content results

Use [project insights](project-insights.md) to generate safe status from this same
journal (`summary`), retain source-pinned hypotheses (`hypothesis`) and bind supplied
analytics to exact publication/master revisions (`outcome`, `results`). No competing
checkpoint, analytics account access or automatic upload is introduced.
For real canvas footage, [engine capture](engine-capture.md) records a bounded local
session and a separate technical report; retain its files/checks here afterwards.


## Optional resource, cost and recovery evidence

[Studio foundations](studio-foundations.md) extend this same checkpoint with
optional host/owned-worker observations, exact-decimal cost events and durable
executor intents. `status --json` includes recorded costs and unresolved attempts;
`brief`/completion diagnosis expose recovery rather than proposing a blind retry.
Reconcile actual outcome with retained evidence; select `--retry-of` explicitly.
No provider enforcement, automatic approval, paid call or extra database is implied.


For a route-bound task use [selected-route admission](route-admission.md). The
executor automatically enforces its current source/settings/requirements/output
binding; no extra opt-in flag can bypass an existing selection. Only the declared
local action is covered, and produced media still require separate review.

## Recover the selected final without erasing history

After explicit final choice and current exact-file technical/listening/creative
reviews, use `project.py select-final PROJECT output:film --actor OPERATOR --note REASON`.
`project.py brief PROJECT` shows that selection first. It preserves all other
waits and the whole-project diagnosis; no publication, task cancellation or new
execution is implied. Drift or later rejection invalidates the selected state.
The selected record includes its retained path (relative to the checkpoint), size,
SHA256 and exact-version review receipts. Review notes and provider/publication
records stay visible even with a small brief limit. These are recorded claims,
not commercial clearance or independent media validation. A new ready task keeps
its proposed-next priority; no action is dispatched by the brief. Old waits remain
in whole-project status without cancelling the selected delivery.
See [recovery evidence](../../../docs/experiments/selected-final-recovery.md) and
[the fresh-agent Good Dog check](../../../docs/experiments/session-recovery-2026-11-01.md).

## Owner publication as acceptance

Owner rule, 6 December 2026: the owner's publication of an identified delivered
version also accepts that result for the studio. Record creative and listening
acceptance on that exact retained version as `owner_report`, linking the owner's
publication/confirmation. No second acceptance question is needed. This is not
independent QA, proof of remote byte identity, audience success, commercial rights
or provider qualification. An ambiguous version, a third party's repost or a
later modification does not inherit that acceptance. Historical rejection remains
attached to the earlier version. Apply the normal technical, selection and
review-supersession checks before binding a delivery; publication does not bypass
file/receipt integrity or permit automatic execution/publication.

## Reopen an accepted review delivery

After building and checking the [standard delivery page](preview.md), attach its
manifest to the project using the retained video output IDs. All video variants in
the package need current technical and creative acceptance. Listening and
publication waits remain visible. You can register separate IDs for the episode
review, its promos and a complete publication package. Use the same ID for a
replacement only after reviewing the new package and choosing it with `--replace`.

```sh
python3 project.py attach-delivery /absolute/project/project.json workout /absolute/project/delivery/delivery.json --video master
python3 project.py brief /absolute/project/project.json
python3 project.py open-delivery /absolute/project/project.json workout
```

Run these commands with the installed `project.py` path or from its directory.
Open `http://127.0.0.1:8871/review.html` once the preview process reports readiness.
Choose `--port` when the default port is already occupied. Stop the foreground
preview with Ctrl+C. The checkpoint uses paths relative to the project directory.
The page, manifest and package files must stay under their own package folder.
The brief gives absolute file links and an exact restart command for the current
machine. JSON consumers can use `review_deliveries` and its `open_command`.

The review binding checks hashes of the page, manifest and every advertised file
against the retained package. A browser-check receipt refresh can preserve that
binding. If a file, page, manifest or approved master changes, the entry asks for
review and reopening refuses to start. A review package may have pending copy or
field feedback. Use the visible project wait to decide what can happen next.
The command serves only the registered folder on loopback. Existing checkpoints
work without a delivery binding.

## Replace an obsolete creative-review wait explicitly

Selecting an accepted final alone does not cancel another task. If the owner says a
completed revised review replaces an unfinished original review, record that relation:

```sh
python3 skills/video-production-router/scripts/project.py supersede-review /absolute/private/project.json original-review --with-task revised-review --actor operator --note 'Owner chose the accepted revision2 pair;original review is historical'
```

Both tasks must be creative checks with retained required outputs;the replacement
must cover at least the original output count for each artifact kind. The replacement
must be recorded done,its dependencies done,and every replacement output must have
current accepted creative review. It must include the currently selected accepted
final,which cannot be an output of the original task. Frozen unmet constraints cannot
be retired this way. The command appends a revision/context-bound project decision;
it does not mark the original task done,alter its receipts,complete dependencies or
start work. A later `mark ... --state done` cannot reuse the replacement approval;
explicitly reopen and review the original revision first. It is not an inference from a publication URL or a newer filename.

`brief`, `status` and `blockers` show the replaced review/checks separately as history.
Unrelated waits,shared-subject reviews,file problems and unresolved executor outcomes
remain visible. A changed pin,context,new rejection,lost replacement completion or
explicit reopening of the original task restores its current visibility. Update scope
before confirming the relation;do not refresh old receipt hashes to force it current.
[Praxis continuation example](../../../docs/experiments/praxis-continuation-2026-11-17.md).
