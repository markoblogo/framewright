# Framewright

[![Framewright — silver FW ribbon unfolding](assets/fw-unfold.gif)](https://markoblogo.github.io/framewright/)

[![GitHub releases](https://img.shields.io/badge/GitHub-releases-293F48?style=flat-square)](https://github.com/markoblogo/framewright/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-E7BA6A?style=flat-square)](LICENSE)

**Creative production. Selective AI. Smarter economics.**

Framewright is an independent, research-driven video studio led by
[Anton Biletskiy (ABVx)](https://abvx.xyz), founder and creative director.
Framewright AI is the AI producer. We combine creative editing, procedural
animation, 3D graphics and selective AI generation to control production costs.

We make product demonstrations, technical and science explainers, and cinematic
stories. We also test production tools on specific shots and document the results.
Some films need no new generated video. For each scene we consider the desired
effect, the available material and the cost of making a revision.

[Production methods and evidence](docs/audits/studio-capabilities-2026-12-12.md) ·
[Release plan through v0.21](docs/roadmap.md#release-sequence)

Development prioritises the owner's working studio: better reuse, fewer repeated
corrections and reliable continuation of real productions. The repository remains
open under MIT; external-user deployment is not a release requirement.
[Current strategy and next release goal](docs/roadmap.md#next-release-goal).
## Current release · [v0.19.0 · Mobile Video Delivery](https://github.com/markoblogo/framewright/releases/tag/v0.19.0)

Experimental prerelease · 26 December 2026. [Watch the phone test](https://youtu.be/5t_wIcpYdA0). A poster with manual playback cut initial response bytes by 91.3% on one constrained QuadLab test. [Repeat the comparison](docs/release-notes-0.19.0.md).

## Previous release · [v0.18.0 · Studio Assets](https://github.com/markoblogo/framewright/releases/tag/v0.18.0)

Experimental prerelease · 22 December 2026. [Watch the blind test](https://youtu.be/ZQU316EukGs) and [follow the rebuild](docs/release-notes-0.18.0.md) of one sound effect without the original library.

## Earlier release · [v0.17.0 · Commercial Studio](https://github.com/markoblogo/framewright/releases/tag/v0.17.0)

Experimental prerelease · 21 December 2026. Follow a [QuadLab internal pilot](docs/release-notes-0.17.0.md) from a dated estimate through a requested change and checked delivery. Reuse the [worksheet](docs/plan-0.17.md).

## Earlier release · [v0.16.0 · Creative Production Engine](https://github.com/markoblogo/framewright/releases/tag/v0.16.0)

Published as an experimental prerelease on 18 December 2026. [Release notes](docs/release-notes-0.16.0.md) · [Studio audit](docs/audits/studio-2026-12-20.md)

A moving photograph becomes an illustration. Can the same camera move hold a machined part and its drawing in alignment? The [second production](docs/audits/studio-2026-12-16.md) changes the anchor and checks the resulting edges against a displaced control. [Readiness record](docs/release-readiness-0.16.0-2026-12-18.md).

## Earlier release · [v0.15.0](https://github.com/markoblogo/framewright/releases/tag/v0.15.0)

Local Production Intelligence was published as an experimental prerelease on 13 December 2026. The [16 December studio audit](docs/audits/studio-2026-12-16.md) covers recent work and the accepted cross-production test for v0.16.0.

A notification appeared for one frame in a deliberately mistimed export.
[Step through the test](docs/productions/radar-redaction.md) and see how a
one-frame correction was checked against the decoded video.

We use [TONFELD](docs/methods/tonfeld-local-review.md) to inspect exact frames,
compare revisions and review delivery packages. The router includes a local
selection reader. TONFELD itself is a separate application.

[Release notes](docs/release-notes-0.15.0.md) ·
[Radar audit sample, 8–13 December 2026 · 15 films and 32 experiments](docs/audits/radar-2026-12-13.md) ·
[Published releases and downloads](https://github.com/markoblogo/framewright/releases)

The research unit is a real production: a creative result, the combination of
tools and techniques behind it, and the revisions that made it work. Findings,
failures and useful corrections are retained as recipes and checks for later
projects. The process grows through practical work and human review.

**The ambition is creative freedom across styles and toolsets**: build the right
approach for the idea, with technical feasibility, access, time and budget guiding
what can be achieved. This is an open-ended research direction, not a claim to
have tested every tool or solved every kind of scene. Current capabilities and
limits are linked to actual cases below.

[Watch the work](https://markoblogo.github.io/framewright/#work) ·
[Explore the methods](docs/start-here.md)

## What this repository contains

- A researched arsenal of video tools and techniques, with access requirements
  and known limits.
- Small comparisons and experiments, including unsuccessful approaches and
  human review.
- Production cases showing how footage, generation, 3D, animation and sound
  combine into finished work.
- Audio-first shows: scripted voices, sound design, moving-picture companions and clear distribution status.
- Compact educational-course production: real demonstrations, narration,
  captions, runnable exercises and publication packages.
- Agent skills, reusable recipes and checks for planning, continuing and
  correcting a production.

Start with a [production plan](docs/start-here.md#start-a-film), a
[worked correction](docs/productions/pantheon-chatgpt-orb.md#worked-example-v2-to-v3)
or the [task/style/tool search](skills/video-production-router/references/arsenal-search.md).
The [public scope](docs/public-scope.md) separates these methods from private
studio administration.

## Play QuadLab

[Play the five islands](https://markoblogo.github.io/framewright/quadlab/) · [Rules and OBJ workflow](docs/quadlab.md) · [Watch the full walkthrough](https://youtu.be/LZKcmRCQ7EI)

Turn ten vertices into four quads in three cuts. Rotate the result, compare the base mesh with a smoothed surface and take either version into Blender. The browser game runs locally after loading and saves best scores on the device.

## See the work and what it taught us

| Work | Production lesson |
| --- | --- |
| [Same Ticker, Different Rights](https://youtu.be/NQX0F57Iy7g) | A glossy animated financial magazine combining sourced product material with distinct explanatory scenes. [Case and revisions](docs/productions/kriptok-same-ticker.md). |
| [I See You as Art](https://youtu.be/hb9oYAK37w4) | Media art made from supplied calligraphy footage and photographs, with music and separate screen compositions. [Sources and method](docs/productions/i-see-you-as-art-pl1.md). |
| [The Last Seed](https://youtu.be/ZQTORLBw9Zs) | An original Blender short refined through precise contact, mechanism, rain and sound corrections. [Worked case](docs/experiments/last-seed-recovery.md). |
| [Night Shift: After the Final](https://youtu.be/Gxn_w0Bvdlk) | A five-case PlayMCP game and two walkthroughs, refined through character, anatomy, interface and sound corrections. [Game, production case and limits](docs/productions/night-shift-after-the-final.md). |
| [ZERO CENSUS](https://youtu.be/tdlC5eSYSdE) | A reference-led, multi-model sci-fi trailer combining generated shots, anime, local sound and animated titles. [Making-of, actual costs and limitations](docs/productions/zero-census-making-of.md). |
| [Beyond the Render](https://youtu.be/20s-xWA4tag) | A weekly studio journal with two disclosed synthetic voices, own music and reused work excerpts. [Episode I case](docs/productions/beyond-the-render-episode-01.md); [podcast](https://www.youtube.com/playlist?list=PLMc5wRzHK1OU). |
| [Practical AI Bug Fixing](docs/productions/practical-ai-bug-fixing-course.md) | A complete six-lesson, 40:32 course with a real Codex demonstration, English captions, runnable Python exercises and a separate transfer task. The package is prepared and draft playback checked;Udemy approval/public availability remain pending. |

Publication links are owner-reported; individual case records distinguish
technical checks, creative decisions, rights and publication. Views, revenue and
uploaded-file identity are not inferred from a link.

## How the studio learns

**Brief → moving pilot → review and refine → retain the useful recipe.**

![Framewright research cycle: brief, moving pilot, review and refinement, then a reusable recipe feeding the next project.](assets/fw-process-loop.gif)

Framewright explores combinations of generation, code animation, 3D, real footage,
screen capture, sound and local editing according to the scene. A tool is assessed
in context: what it contributes to the chosen style, how it works with the rest
of the pipeline and how precisely the result can be revised. The methods keep sources, selected
versions, corrections and known limits connected, so a later project can build on
actual work rather than repeat the same discovery.

Public methods and original repository materials are open; private project
assets, client material and confidential partner terms are not. External tools,
models and media retain their own licences. [Purpose and development path](docs/vision.md) ·
[Studio Notes](docs/editorial/README.md).

Recent source-led reviews include [Riemann Explorer](https://youtu.be/TBY5TcF4Vac), [Toy Town](https://youtu.be/VfdXpggan5A),
[Rooms](https://youtu.be/2Dir5coXoco), [Slow Roads](https://youtu.be/Da5dqHIFS6o),
[Deft](https://youtu.be/uXHUnbMXCkU) and
[Bruno Simon’s portfolio](https://youtu.be/_ziZIZ9nj0w). Their linked
[case records](https://github.com/markoblogo/framewright/tree/main/docs/productions) preserve source, editing, sound and review limits.

## Use Framewright yourself

Today the open project is an **experimental methods and agent-skills library**.
An agent uses selected tools in your environment; this repository is not a hosted
renderer or an automatic publishing service. Start with the task you need:

## Start / continue / correct

| Your task | Begin here | What you get |
| --- | --- | --- |
| **Start a film** | [Brief and production proposal](docs/start-here.md#start-a-film) | A concept, available sources/gaps, feasible route, constraints and a small pilot |
| **Continue a project** | [Recover the current state](docs/start-here.md#continue-a-project) | Exact selected version, accepted work, waits/blockers and the next permitted step |
| **Correct a fragment** | [Bounded change and A/B review](docs/start-here.md#correct-a-fragment) | A precise request, preserved original and corrected version, comparison in context |

[Purpose and development path](docs/vision.md) · [Production and research direction](docs/next-cycle.md) · [Strategic roadmap and release gates](docs/roadmap.md)

## Try one production plan

From a local checkout with Python3, without additional Python packages:

```sh
python3 skills/video-production-router/scripts/plan.py examples/briefs/mixed-promo.json --format markdown
```

This prints a plan; it does not render, install, call a model or spend money.
[Example output](examples/plans/mixed-promo.md) · [Agent setup](docs/production-guide.md#use-the-agent-skill).

## Earlier delivery recovery and tested scope

**[v0.12.0 — recover the selected delivery](https://github.com/markoblogo/framewright/releases/tag/v0.12.0)**
is an experimental prerelease. It binds an accepted master to its existing
publication package and reopens the exact video, cover, copy, review page and
recorded next step. Changed or explicitly rejected packages require review.
[Release notes and limits](docs/release-notes-0.12.0.md) ·
[Worked recovery case](docs/experiments/radar18-selected-delivery-recovery-2026-11-26.md).

| What you can build on | What has been checked |
| --- | --- |
| Continue selected work | Same-Mac isolated-process recovery of a real delivery; not a clean-machine or independent-operator transfer. |
| Exchange an edit | [VIDEO.md → OTIO](docs/experiments/video-md-otio-reopen-2026-11-26.md): three clip boundaries and library reopening, including relocated media. GUI editor import remains unqualified. |
| Carry a production recipe | [Capsule trial](docs/experiments/capsule-recipe-2026-11-26.md): a curated recipe reopens offline. It is not automatic semantic reconstruction or a generated remake. |
| Study an existing montage | [Known-edit analysis](docs/experiments/reverse-style-known-edit-2026-11-26.md): measured cuts compared with an authored edit; motion/OCR/ASR and listening limits remain explicit. |
| Link music and picture | [Music-cue A/B](docs/experiments/music-cue-ordinary-track-2026-11-26.md): two cuts adjusted around detected acoustic changes in one game recording; bounded evidence, not automatic music editing. |

Framewright combines an author-led production practice with an open methods
library. It is **not a self-service production app or automatic social publisher**.
Optional tools require their own access, installation and licence checks. Public
methods do not include private source media, client material or confidential terms.

Technical QA, creative/listening acceptance, rights and publication are separate
records. General tool qualification, labour savings and audience results are not
inferred from successful exports or publication links. The landing's
[catalogue](https://markoblogo.github.io/framewright/) reads source-linked film
and trial cases; variants count once, failed trials remain trials, and review
entries include untested candidates.

[Earlier releases](https://github.com/markoblogo/framewright/releases) ·
[Production cases](https://github.com/markoblogo/framewright/tree/main/docs/productions) · [Experiments](docs/experiments.md) ·
[Production and research direction](docs/next-cycle.md) · [External-storage policy](docs/storage-policy.md).


## Test a method before production

Use the [experiment workbench](skills/video-production-router/references/trials-and-readiness.md)
for one bounded question with pinned inputs, an existing-method comparison and
separate output/review evidence. [Queue](docs/experiment-queue.md).
Free/open-source/macOS tools are preferred for this workspace; other platforms and
paid tools stay reserves. Existing subscriptions require actual access/terms checks.
[Selection policy](docs/production-guide.md#owner-preference-free-open-source-and-macos-first).

## Correct a film and reuse its design

[Revisions](skills/video-production-router/references/revisions.md) retain the
interval, defect, desired change and protected properties. [Templates](skills/video-production-router/references/templates.md)
separate design from copy/media/voice, but variants need their own render and review.
[Learn from owner corrections](docs/video-taste.md): apply relevant lessons before the next proposal and full-film review, with their scope, reasons and concrete checks.

[Worked correction: A Window to the Sky](docs/productions/pantheon-chatgpt-orb.md#worked-example-v2-to-v3) follows a real opening-only change through comparison, preservation checks and owner acceptance.

[Caption-time preflight](examples/production-reuse/README.md) flags overly short
English copy; it never silently retimes accepted films.

[Source-first editing](skills/video-production-router/references/editing.md) ·
[OTIO handoff/return](skills/video-production-router/references/otio-export.md) ·
[Saved-shot execution](skills/video-production-router/references/shots-and-passports.md) ·
[External-project handoff](docs/external-project-handoff.md) · [Production guide](docs/production-guide.md).

## Checks and contribution

```sh
python3 scripts/check.py
```

Offline checks and temporary package smoke; no model calls, installs or release.
Optional dependency skips are reported. [Checking policy](docs/checking-policy.md).
MIT for original repository materials; tools/models/media have separate terms.

[Book methods and cases](docs/book/README.md) · [English Studio Notes](docs/editorial/README.md).

## Ecosystem references

The executor draws on explicit task/checkpoint ideas also used by [SET](https://github.com/markoblogo/SET)
and behavior-first checks in [ABVX agent skills](https://github.com/markoblogo/abvx-agent-skills).
These are references, not runtime dependencies. [AGENTS.md Generator](https://github.com/markoblogo/AGENTS.md_generator)
is an optional instruction-practice reference. [ID](https://github.com/markoblogo/ID)
and [Pomerado](https://github.com/Pomerado/pomerado) remain conditional candidates.
