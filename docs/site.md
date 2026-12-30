# Framewright public landing

Public canonical address: https://markoblogo.github.io/framewright/ . English only.
Owner requested9November2026: minimalist black/silver identity, accepted responsive
FW intro, project explanation, animated evidence counters, current release, GitHub,
AMI-like video carousel and contact. No analytics or background update schedule.

The 12 December positioning presents research-driven production, selective AI and cost control. The three service cards group product demonstrations with explainers, alongside cinematic production and production R&D. Keep profile, static metadata, structured data and fallback snapshot aligned.

## QuadLab

The [landing card](https://markoblogo.github.io/framewright/#quadlab) opens [QuadLab](https://markoblogo.github.io/framewright/quadlab/). The live files are in the [gh-pages branch](https://github.com/markoblogo/framewright/tree/gh-pages/quadlab). Preserve the card, its styles and the entire quadlab directory during site regeneration. The map thumbnail comes from the game. Best scores use the browser storage key `fw.quadlab.stars.v1`.

After deployment, follow the card at desktop and mobile widths, solve a level, switch Base and Smooth, check the OBJ download and reload to confirm the best score. [Game guide and test scope](quadlab.md).

## One source for the facts

- [Public profile](public-profile.json): editable project headline, description,
  capabilities and present/roadmap boundary. This is project documentation, consumed
  directly by the site; update it when the public description changes.
- [Public evidence manifest](public-evidence.json): count unique film and executed-trial cases.
- Router [catalogue](../skills/video-production-router/references/catalog.json): count `methods`.
- Detailed [tool profiles](../skills/video-production-router/references/tools.json): count `tools`.
- [Review ledger](../skills/video-production-router/references/review-ledger.json): count `tools`.
- GitHub releases API: newest non-draft release, including experimental prereleases.
  The9November observation was v0.8.0, published4November. Publication of experimental0.9.0 was verified14November; the visitor-loaded API supplies the actual newest release state. Experimental0.10.0 publication and anonymous release-feed/asset checks were verified17November;the feed returned v0.10.0 as its newest non-draft item. Browser display/layout was not re-tested for this data-only release. Documentation changes do not themselves publish a release.

## 0.20.0 task · Keep the public landing current

The [Pages workflow](../.github/workflows/landing.yml) rebuilds on main pushes,
published release changes and manual dispatch from main. GitHub Pages uses
GitHub Actions. The [release signal](../.github/workflows/landing-release.yml)
runs without permissions. Its completion starts a fresh deployment on main
because the Pages environment does not accept tags. No files or parameters
from the triggering run enter the build. Dispatch the signal for a live check of
the trigger chain without issuing a new release. The [templates and builder](../scripts/landing/build.py) in main own
the HTML, application script and text summary. The gh-pages branch supplies
static assets, including QuadLab. Dispatch after an asset-only change.
Visitors see the built version immediately, even when GitHub API calls are blocked.

- Record published episodes in the film index with basis `owner_reported_published`
  and an index note like `Title | Beyond the Render #5 · https://youtu.be/VIDEO_ID`.
  The highest numbered episode supplies the thumbnail, links, dialog and player.
- [Studio Notes](editorial/series.json) uses published_owner_report issues with
  an ABVX blog URL. Read the title and excerpt from the linked article. The
  highest issue leads. The full archive excludes unpublished entries.
- Every 15 minutes (UTC minutes 07, 22, 37, 52), Actions checks the YouTube
  channel feed, then the channel’s automatic uploads feed and finally the
  [ABVx mirror](https://abvx.xyz/api/writing/feed/youtube) on failure. A changed set of six
  recent public uploads, their titles or a new Beyond the Render #N episode
  triggers Pages directly. No commit, YouTube credentials or playlist assignment
  required. GitHub scheduling and upstream caching can delay updates.
- The player keeps those six first and adds unique Framewright playlist entries.
  Podcast episodes have a separate slot retained across the feed window.
  Older or incomplete feeds are skipped. If all feeds fail, a scheduled run
  warns and skips deployment when a valid snapshot exists, otherwise it fails. Other builds can reuse the
  previous snapshot, then fall back to newest-first owner-reported records
  above the curated lead using `Title · https://youtu.be/VIDEO_ID`.
  Publication metadata never changes studio evidence counts.
- Release CI checks the rendered catalogue, project selection, latest published
  release including prereleases, episode and notes. Pages compares the public
  HTML, JS, snapshot and text summary byte for byte with the deployment.
  A tag alone does not publish a release. For releases issued by a workflow
  using GITHUB_TOKEN, explicitly dispatch the landing workflow after publication.
  Neither local edits nor YouTube uploads alone change the GitHub records.

Initial checked values: **72 documented films,44 executed trial cases,10 router
methods,17 detailed tool profiles and139 tool-review entries**. Film stories are
deduplicated across formats/languages/revisions. Trials include failed and partial
attempts. This is a conservative documented set, not an asserted lifetime total. These are different units. Reviews include untested/blocked candidates;
they must never be described as139 qualified tools or independent experiments.
No lifetime-film total is claimed from the older42-export registry.

## Display rules

Use the article heading after any ABVX metadata heading. Remove trailing promotional hashtags for display only, including the cover description and titles returned by the player. Preserve meaningful numbers, embedded tags and the raw feed used for change detection.

The four large figures count completed stories, trial cases, routing methods and detailed tool profiles. Link the broader research list separately, including untested candidates. The profile and research totals must not be added together. The catalogue date refers to the evidence file, independently of the live channel feed.

## Tool and trial accounting

Tool totals count review-ledger cards; trial totals count distinct executed cases
in public-evidence.json. They are different units. Follow the source-linked
[accounting contract](tool-research.md#accounting-and-counts) at each intake/probe
closeout. The shared validator now rejects declared tools missing from the ledger,
missing source backlinks, uncounted or duplicate trial-source registrations and
research counted as an executed trial. No hardcoded landing total changes.

30 November reconciliation: 224 review cards, 136 executed trial cases and 181
film cases. This is a dated observation, not a replacement for live registry reads.

## Historical checks and earlier procedures · superseded by the 0.20.0 workflow

## 16 December 2026 snapshot

The [studio audit](audits/studio-2026-12-16.md) reconciles the catalogue. That dated snapshot used the v0.15.0 prerelease. A snapshot update does not issue a new release.

## TONFELD section

The published Pages site includes a keyboard-accessible three-frame example
based on [Radar 09](productions/radar-redaction.md). The diagram illustrates
the edit and is independent of the TONFELD application. No source footage or
profile data is embedded. The visitor can compare timing, watch the published
film and open the review method. The release link uses the newest non-draft
GitHub release, including prereleases. Keep the last published fallback until
a new tag and its assets have been verified.

## Playlist and contact

Playlist: https://www.youtube.com/playlist?list=PLXX_Mo7C9ZvA .
The YouTube IFrame API reads the playlist on a visit when its section approaches
the viewport. Current API response provided50 IDs; that is the loaded set, not a
claim about the playlist's lifetime total. Previous/next previews and player use
those IDs. A dated six-film fallback and full-playlist link survive API failure.
New playlist additions require no site rebuild. Playback connects to YouTube.

The contact form opens an email draft to the owner-provided public address,
`a.biletskiy@gmail.com`. It explicitly says this, never pretends a message was sent,
and stores no enquiry. Automatic server-side email delivery is not configured.
It needs a mail application or the visitor can use the visible address directly.

## Source, deployment and QA

Use the main templates above. Preserve the historical Sites mirror and its
hosting identity. The Pages build uses Python standard library and Node syntax
checks. For local checks pass a gh-pages checkout, GitHub releases JSON and a
new output directory to `python3 scripts/landing/build.py`, then pass that output
directory and JSON to `python3 scripts/landing/check.py`.

Browser QA9November: desktop1280px and mobile390×844, logo/intro, 16:9/9:16 source
selection, no mobile horizontal overflow, live counts, live50-ID playlist and next
selection. Input labels/types/required fields checked; no test email sent.
Portrait/readability and technical checks are not owner creative approval.
Future code changes need layout/interaction checks and source publication; updates
to the public data sources rebuild the page automatically.

## Keeping the public evidence index current

At production or trial closeout, add the completed/executed case ID and source to
`docs/public-evidence.json`. Do not enter a second row for another aspect, language
or revision. Check source links and the eligibility definition; do not add a plan
or infer success from execution. The Pages workflow counts the entries on each main build. No manual HTML update is required.

## Social channels —16November2026

Owner-selected YouTube channel https://www.youtube.com/@ABV_Creative and TikTok profile https://www.tiktok.com/@lumierenoire.films appear as labelled, inline monochrome brand icons in both header and footer. Each target is44px; responsive header uses a separate navigation row on small screens. Desktop1280/mobile390 geometry and visible header/footer were checked with no horizontal overflow. Official Simple Icons vectors are embedded locally, with no extra runtime request. Both canonical GitHub Pages and the existing public Sites mirror were updated; Sites version3. Exact source/deployment hashes and screenshots remain in the private site-social-links-2026-11-16 record.


## 20November latest playlist and delivery checks

The carousel now initially selects the first valid entry of the live YouTube playlist instead of preserving a hardcoded older fallback film. The owner playlist is **newest-first**:20November public Atom timestamps and live IFrame IDs agreed on Robot meets CAPTCHA (`zZx5ZM5p59g`) first;74 IDs were loaded in that observation,not a lifetime-total claim. This ordering is an input contract:reordering the playlist changes which item is first;the site does not infer publication dates from video IDs. Keep the public playlist newest-first. No API key,proxy,server or polling schedule was added.

Initial selection updates on each fresh visit;deliberate previous/next/play choices survive a late playlist response. Invalid IDs retain native playback-index mapping. When YouTube is unavailable,a clearly dated six-film snapshot remains;freshness is not guaranteed offline. Newest-first selection,manual navigation and desktop/mobile no-overflow checks passed locally using the actual playlist. Public deployment status is retained in private records/delivery-site-2026-11-20/;a local test is not itself deployment proof.

The shared publication page is now template2.2:all platform downloads first,then YouTube copy and TikTok copy. [Smart validation procedure](../skills/video-production-router/references/preview.md) caches player regression across productions,with precise invalidation and per-package file/HTTP checks. Full cold and warm reuse were executed on copies of the already published CAPTCHA media;the warm run launched no browser and rejected an intentionally changed page. Original film masters were not modified. This routine UI regression is not a new film or generative-tool trial.


20November deployment proof:GitHub Pages commit`ee3a883f10e3fc191c3af141c2bd0241fb3df3f9`,native Pages build44767850214succeeded. Existing Sites mirror version4deployed successfully from source`1750875a3f5e8aa0b1f2432c37bc03ef101802ce`,with the same project and public audience. Anonymous public asset reads on both addresses match checked app.js/playlist.js bytes. No software tag/release or new schedule was created. The final delivery2.2sketch uses the same black/silver FW visual family and English UI;desktop/mobile geometry was checked,not a new creative film approval.


## Audience-led positioning —20November2026

Owner selected three audiences:creators/developers,AI platform/tool partners,and film/workflow clients. The minimal landing keeps its sections,FW identity and visual family. Its lead presents research-driven production and names Anton as the author:tools,styles and techniques are investigated together,with each production feeding documented learning into the next. Creative freedom across styles/toolsets is explicitly an ambition,not exhaustive coverage or universal production capability. The existing three capability rows explain films,real-production tool partnerships and team workflows;the primary paths are work and contact,with open-source methods in the method section and footer. No client result,exclusive market claim,partner endorsement or guaranteed review outcome is asserted. The README leads with this proposition,audience paths and source-linked films before setup/current technical evidence. See [public proposition](vision.md#public-proposition-and-audiences).

`public-profile.json` and the deployed snapshot share the selected copy. The browser selects the newer dated profile across the shipped snapshot,local cache and live main-branch source,so an older remote/cache response cannot undo deployed editorial changes. A newer live profile still applies;offline fallback remains dated. Desktop1280/mobile390 layout,old cache plus old live response,newer response and offline preservation were checked with screenshots. This is UI/behaviour QA,not an independent visitor-comprehension or conversion test. Private evidence:records/site-audiences-2026-11-20/.


## Research-cycle animation —20November2026

Owner requested a black/white/yellow looping3D illustration in place of the text-only method strip and long status copy,and an additional process illustration in the README without replacing the upper FW logo. Original Three.js0.185.1geometry shows brief/sources,moving pilot,review/correction and retained recipe returning to the next project. Desktop1200×390and mobile640×820variants are8s/128frames/16fpsGIFs. A responsive picture selects a phone composition;prefers-reduced-motion selects a static poster. Text equivalents,English alt text and the repository link remain available. This represents a human-reviewed production method,not autonomous learning or universal tool qualification.

The owner explicitly authorised the original processGIF as a README illustration;`assets/fw-process-loop.gif` is the retained media exception for that purpose. The upper `fw-unfold.gif` remains unchanged. Editable scene/render sources,posters,frame/export hashes and loop0/8identity checks are retained privately at productions/fw-process-loop/. No external generation,stock reference,voice,music,paid call or new film/trial count is involved.

## Studio Notes — 23 November 2026

The canonical landing's [Studio Notes](https://markoblogo.github.io/framewright/#studio-notes)
section follows the video carousel. The header and footer link to the section.
The three newest issues are visible first; the built-in Earlier notes section
contains the other three. Each card links to its canonical ABVX article and uses
the public ABVX cover and a short description. The site renders the cards as
static HTML. To add a published issue, check its article URL and cover, move the
oldest featured card into the archive, and deploy the existing landing. The
editorial index records issue and publication provenance separately.

Chrome checks at 1280, 390 and 320 px covered both anchor links, archive disclosure
with the keyboard, all six destinations, cover decoding and horizontal overflow.
The checked Pages source commit is `a027cbceba4a060374cc2081293bccc8e793925f`.

## Collaborations — 25 November 2026

Owner-selected completed collaborations: Tulvo, Klap, PlayMCP. The compact
continuous logo strip links to their official sites and uses locally retained
brand assets from their official websites. PlayMCP uses the published app icon
with a text label. Hover and keyboard focus pause motion; reduced-motion
preferences show a static list. The public credit strip is independently owner-selected; it is not a live
relationship register. Do not infer obligations or endorsement from a logo.

## Basic SEO and AI-search maintenance — 26 November 2026

See the [bounded audit and prepared changes](audits/landing-seo-2026-11-26.md).
Keep initial HTML useful without JavaScript: studio identity, service scope, selected
film/case links and dated catalogue/release fallback. JSON-LD must match visible
facts. Update the optional `llms.txt` summary when positioning/licensing changes;
it is not a search inclusion requirement. The sitemap lists only the canonical
landing URL, not anchors, GitHub documents or the Sites mirror. A project-path
robots.txt cannot set the GitHub Pages host's crawler policy. Local preparation,
public deployment and measured search visibility are separate states.

## Zopia creator partnership —27November2026

The owner-selected public credit strip gained the official Zopia logo. Official vector retained locally;four brands in both loop groups. Copy now covers evaluations and creator partnerships,without claiming a completed Zopia review. Desktop1280/mobile390 and reduced-motion wrap/pause checks passed;logo images decoded,no horizontal overflow. GitHub Pages commitd1b7f1a1f461172757b114af28014539ec986a66,build45990636291succeeded and anonymous HTML contains both Zopia instances. Existing Sites mirror version8 deployed successfully from source9942c62545e087e5aa8d62a161f1eb480b671ade. Private evidence:records/zopia-partnership-2026-11-27/. No software release or public budget details.

**PLAUD credit,27November:** the owner authorised the official logo in the public credit strip. Official transparent header PNG added as fifth brand;mobile marquee widened,static/reduced-motion layouts wrap without overflow. Main Pages commit1d228e92da3512c6c8735c41efc83ee79d0b88d6,build45994727861succeeded. Existing Sites mirror version9deployed successfully from sourceeda5ff2f5b47a7d8272828d967a3c35514382710. No completed device review claimed.

## Zopia special edition — 28 November 2026

Owner supplied https://abvx.xyz/writing/zopia-ai-trailer-production-costs-framewright and explicitly requested its landing card. Published title and OG cover were checked anonymously. Zopia is first in Studio Notes; the former third featured card moves into the existing archive: three featured and four earlier cards, all previous destinations retained. Existing layout/CSS/JS remain unchanged. Desktop1280/mobile390 browser checks passed with decoded cover and no horizontal overflow. GitHub Pages commit `3b8148a56afaa13626af4a041b767014b2dd3749`, run46198000910 succeeded; public HTML equals checked local index and includes the new destination. Existing public Sites mirror version10 deployed successfully from `e4c4a235ef0632d420acf1388ccaea8ea6e69ba7`; audience unchanged. Receipts/screenshots: private `records/zopia-blog-landing-2026-11-28/`. No software release.


## Repository scope clarification —29 November 2026

The README and public method entry now focus on tool research, experiments and
creative productions. Earlier three-audience positioning above is a dated site
decision, not the current GitHub navigation. Internal contacts, obligations,
account observations and day plans belong in private studio records; see
[public scope](public-scope.md). Existing authorised site credits, collaboration
logos and published disclosures are unchanged. No site deployment in this pass.


## ZERO CENSUS workflow comparison —29November2026

Owner supplied https://abvx.xyz/writing/zero-census-two-trailers-two-production-workflows and requested its landing card. Published title, description and OG cover were checked anonymously. The comparison is first in Studio Notes: three featured cards and five earlier cards, preserving all previous destinations and existing CSS/JS. Desktop1280/mobile390 checks passed with a decoded cover and no horizontal overflow. GitHub Pages commit `25146867bbe55a0c248bc115f61390801264acdf`, run46265828030 succeeded; public HTML equals the checked local source and includes the article. Existing public Sites mirror version11 deployed successfully from `e8decb000ff3743c37b0bc3c0deac807283c7e4e`; audience unchanged. Private receipts: records/zero-census-blog-landing-2026-11-29/. No software release.


## Beyond the Render — 30 November 2026

The owner approved a compact podcast section before Studio Notes. It presents the latest episode, its accepted locally hosted cover, date/duration and a short summary in the existing black/silver visual style. The cover is a normal YouTube link without JavaScript; with JavaScript a visitor click replaces it with a privacy-enhanced YouTube iframe. No podcast iframe or autoplay is added on page load. Header/footer anchors, the YouTube series playlist and the Substack article complete the navigation. Spotify is omitted until its show URL works; Apple is not added. The Substack link is labelled as requiring a paid subscription, following the latest confirmed owner setting.

Desktop 1280 and mobile 390/320 checks covered cover decoding, section order, link targets, overflow, touch-target sizes and the click-created YouTube player. The existing personal website already aggregates the YouTube/Substack posts and was not changed. Future issues replace this latest-episode card and its cover/metadata; the series playlist remains the archive. No new CMS, polling, hosting service, production case or executed-trial count was added. Deployment proof is retained privately with the scoped site update.


## Two podcasts blog card —30 November2026

The owner supplied https://abvx.xyz/writing/framewright-two-podcasts-beyond-the-render-run-signal and requested its Studio Notes card. The public article,canonical URL,title and1920×1080cover were checked anonymously. The new card leads the existing three-card featured grid;the former third card moves to Earlier notes. All previous destinations and the separate Beyond the Render section are preserved. Existing CSS/JS and the personal website remain unchanged. Publication and deployment receipts are retained privately with this scoped card update;no software release or scheduler change.


## Weekly Studio Notes10 —30November2026

Owner supplied https://abvx.xyz/writing/framewright-studio-that-keeps-learning-weekly-10. HTTP200,canonical,title/description and OGcover were checked. The article leads the existing three-card Studio Notes grid;the former third featured entry moves into Earlier notes,now seven cards. All nine previous article destinations remain. CSS/JS and existing podcast/film behaviour are unchanged. Desktop1249/mobile390 checks passed with a decoded new cover and no horizontal overflow. GitHub Pages commit `1b5c2d8bd01a1fcc8ef807ecae1e212398c8dc61`, run46476774038 succeeded;public HTML exactly matches the checked source. Existing public Sites mirror version15 deployed successfully from `596bed158d23f179317b9655f7378f87e3929f6f`;audience unchanged. Private receipts: records/landing-weekly10-20261130/. No software release.

A separate compact media-section proposal was prepared locally for owner review;it is not part of that deployment. It groups a primary film with smaller podcast/article entries and shared archive links. Desktop/mobile checks are design evidence,not audience or conversion results.


## Compact media hub —30November2026

The owner approved and authorised the compact layout. The former film,podcast and blog sections now share one black/silver media hub:the existing newest-first video carousel on the left,and compact podcast/latest-note entries on the right. All previous navigation targets are retained. Ten Studio Notes entries and the selected film/course/case links remain in native disclosure archives. Existing header anchors `#work`, `#podcast` and `#studio-notes` still resolve;`#studio` addresses the combined section. The unchanged carousel core keeps its native playlist selection and previous/next behaviour.

The podcast thumbnail creates a full-size,privacy-enhanced YouTube iframe only on click. Its native dialog supports Escape,the44pxclose button,focus return and iframe removal on close. The selected film pauses when the podcast opens. Without JavaScript,the podcast and archive destinations remain normal links/native disclosures.

Local QA:desktop1249/1280;tablet768;portrait390/320;landscape844×390. No horizontal overflow;new controls at least44px;all10articles and case links accessible. Carousel next/previous roundtrip and actual muted playback observed. Podcast dialog bounds fit portrait and landscape;no podcast iframe before click or after close. Five retained playlist tests and JS syntax/whitespace checks passed. The desktop media region is about877px,versus about2749px before;this is a layout observation,not a performance or conversion metric.

Published GitHub Pages commit `307a41f14958f94b21496780fc1dbcbb73b590a4`,run46481886165 succeeded. Public HTML/CSS/JS match checked local files. Existing public Sites mirror version16 deployed successfully from `222eea2b1a676139f237807dfa69df816fa20114`;audience unchanged. Private evidence:records/compact-media-live-20261130/. No software release or new service.

### Updating the compact section

For a new note,update the leading `.hub-notes` entry and its cover/date/description,refresh the two recent links,and add the article once to `#notes-archive` with its actual title,URL and description. Update the archive summary count. Preserve previous archive destinations;do not recreate the former three-card grid. Update podcast metadata/cover/links at the existing IDs and episode URL in its click handler;retain the complete YouTube series link and actual Substack access label. Archive selected production cases without removing their source links. Version HTML asset references after CSS/JS changes,and test carousel selection,dialog cleanup and narrow mobile fit before publishing.


## Local scroll-process candidate —7December2026

[Executed local trial](experiments/scroll-video-framewright-2026-12-07.md) replaces theprocessGIF onanisolatedfullcopy,using ownwhite/silver3Dassets andpinnedMITscroll-video. Fourstagecopy/buttons,desktop/mobilemotion andstaticreduced/errorfallbacks checked. Theowneracceptedthesilverartdirection andrequestedasmaller/lowercameraengraving,whichwasapplied. Whole-pageacceptance anddeployment remain separate. Canonicaleditable/deployedfileswere notchanged;existingREADMEGIFstillretained. No release ordeployment inferred.


## Cyclic silver process —7 December2026

Owner accepted V2 and authorised publication. The process GIF is replaced by the locally tested four-stage silver scene, with a larger exploration cue, bidirectional cyclic scene scroll/swipe, wrapping previous/next controls, keyboard navigation and a Continue down exit. Normal page scrolling remains available outside the scene. The README GIF is unchanged.

GitHub Pages commit `41a67a99d7d9e45379ca76b1a7485615f58c8242` built successfully; all14 changed public files match the retained deployment bytes. The existing public Sites mirror is version18, source `8c124df49cb2b243a341d832f3a6b23d072bc274`, deployment `appgdep_6b16af7a1d9081919f8ed807c416be49` succeeded. Audience unchanged; no software release. [Single executed case and limits](experiments/scroll-video-framewright-2026-12-07.md).


**Placement correction,7December2026:** owner reported scene wheel capture obstructing ordinary browsing and requested the interactive block at the very end. The process section now follows partners,FAQ and contact,immediately before the footer. Its animation and cyclic controls are unchanged;caption spacing prevents footer overlap. Desktop1440/mobile390 checks confirm ordinary scroll before the block,no horizontal overflow and footer visibility through Continue down. This is the same landing case,not a new trial or software release.


**Final acceptance,7December2026:** owner accepted the published V3 landing with the interactive process immediately before the footer and requested keeping this layout. Scroll-video is admitted to the working arsenal at its tested web-presentation scope;no further redesign or deployment is requested.


## Studio Notes 11 and Beyond the Render II —8 December2026

Owner requested the latest blog article and YouTube podcast on the existing landing. Studio Notes11,Real Footage,Real Decisions,now leads the compact note section with its published cover and date. All10older blog destinations remain in the native archive,now11entries. The podcast card,localcover,7:57duration,date,accessiblelabels andclick-createdYouTubeiframe now identify EpisodeII (`OGhqLts5ZBM`);the existing Substack link points to its matching owner-reported post,without inferring its access tier. Layout,CSS and the accepted footer process scene remain unchanged.

Desktop1280/mobile390 checks passed:decodedcovers,nohorizontaloverflow,andcorrectpodcastdialogopen/closecleanup. GitHubPagescommit `0f1aebff7cef542c9918f24347b75c07e703eb3e`;anonymouspublicHTML,JS andnewcover match the checked files. Existing public Sites mirror version20,deployment `appgdep_6b1741f2974c8191856acba6df0b2e60`,succeeded with audience unchanged. Private receipts:records/landing-weekly11-podcast02-20261208/. No software release.


## Mila Zima special-edition card — 9 December 2026

The owner selected [The Real Cost of AI Filmmaking: 471 Takes for 73 Shots](https://abvx.xyz/writing/real-cost-ai-filmmaking-471-takes-73-shots) for the existing compact Studio Notes section. It is special edition 12 and does not advance the weekly baseline beyond issue 11. The new leading card uses the published cover; the two recent links rotate and all 11 prior article destinations remain in the 12-entry archive. CSS, JavaScript, the podcast and the film carousel are unchanged. This external creator-reported case adds no Framewright film or executed-trial count.

Desktop 1280 and mobile 390/320 checks passed with the decoded cover and no horizontal overflow. GitHub Pages commit `ca78b21956428708b3224249f8b4827a088e90c9`, run 48315478492 succeeded; anonymous public HTML matched the checked source. Existing public Sites mirror version 21 deployed successfully from `92804f794aeccfe651a4b9f01ae25c827b04a2b9`, with its audience unchanged. Private publication receipts: studio records/landing-mila-zima-20261209/. No software release or new schedule.

## Founder, creative direction and AI production —10 December2026

Owner-selected public identity: Anton Biletskiy (ABVx), linked to https://abvx.xyz/, is Founder & Creative Director; Framewright AI is AI Producer under human creative direction. Canonical public profile, static/runtime descriptions, About and footer agree. Person structured data uses Anton Biletskiy with ABVx, Антон Белецкий, Антон Білецький and both Biletskiy-Volokh/Biletskyi-Volokh transliterations as alternate names. The longer documentary names remain metadata aliases; contact email unchanged. This copy update does not add autonomous production or self-service capabilities. Desktop/mobile checks and deployment receipts are retained privately under records/landing-roles-20261210/.

## Elephant Walk toolkit partnership —11 December2026

Owner selected Elephant Walk for the existing Collaborations strip. Official header-mark geometry and a compact wordmark follow the retained logo treatment;all seven previous destinations remain. The primary partner link is the normal vendor URL,with lifetime review access identified in its tooltip. Private account and affiliate operating details stay in studio management;the selected review description carries its brief affiliate/free-access disclosure.

Desktop1280/mobile390and320 checks passed with a decoded icon and no horizontal overflow. GitHubPages commit `0a5e221026f337dff19a5d4816eb0ca5af155500`,run48679262717,succeeded;anonymous public HTML matches the checked source. Owner separately confirmed updating the existing public Sites mirror;version23 from `d3f965330c89816b173244955d0ecf4f03404499` deployed successfully with audience unchanged. Private receipts:records/landing-elephant-walk-20261211/. No Framewright software release.


## 11 December — MurmurLayer partner logo

Official MurmurLayer symbol added to both sets of the existing partner logo strip. GitHub Pages commit `1e73ddb33d979def519f9d39995a746609f732db`, native deployment succeeded and anonymous HTML/SVG identity checked. Public mirror version24 also succeeded. Desktop/mobile screenshots showed the logo with the existing row and no horizontal overflow. Private receipt retains deployed hashes; no account or access-grant details exported.

Owner subsequently published [the MurmurLayer Pro review](https://youtu.be/aQnkoP1PGpE). The existing collaboration note now links to it on GitHub Pages (commit `3f0cb7f`, successful native deployment and live HTML check) and mirror version25 (native deployment succeeded).

11December2026:the owner published the[4ier Zoo / Elephant Walk follow-up](https://youtu.be/oV0I1VCD1l4). Added one review link in the existingcollaborationnote,no duplicatepartnercard. GitHubPagescommit`f06541b` succeeded andanonymousliveHTMLwaschecked;publicmirrorversion26 native deployment succeeded. NoFWsoftwarerelease.
