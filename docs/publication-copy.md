# Publication copy for YouTube and TikTok

## YouTube playlist selection

For all YouTube formats, display Title → Description → Playlist → Tags. Show the playlist name in bold without a link or Copy button. Keep its ID in the manifest and receipt. Preserve the creation label for proposed playlists.

For each new YouTube upload, including Shorts, check the owner's current Studio playlists by name, ID, visibility and topic. Select one appropriate primary destination. Keep curated collections selective. Avoid placing the same release at the front of multiple shelves. Put `"playlist":{"name":"Music Lab","id":"PLVQfcDpcqetw"}` on the YouTube variant alongside `publication`, using the actual selected name and ID. Keep these operational fields outside the public description and tags.

If no existing playlist fits, use `"playlist":{"name":"Proposed series name","create":true}` and explain the editorial reason in the handoff. This records a proposal only. The package builder does not create playlists or change YouTube. Existing published packages stay untouched. Supply a selection when rebuilding a final package.

**One YouTube format per story · 15 December 2026.** Check published and planned videos before packaging. Use either landscape or Shorts. Never duplicate the same story in the other YouTube format, in either order. TikTok can accompany either format. This also applies to the vertical copy checks below.


Framewright standard. Owner packaging correction12December2026;description/tag guidance rechecked the same day.
Connector access was checked 22 November 2026.
Use with the [standard publication page](../skills/video-production-router/references/preview.md)
when a film reaches publication packaging. Keep the research and test notes in
the existing production record. The English copy fields on the page are for the
author to publish.

For account audits and publishing tools, see the [publishing and audit research](research/social-publishing-audit-2026-11-22.md).

## Research before writing

1. Define the viewer, language, market, format and payoff in one line. Choose a
   primary discovery path for each version: search, recommendations, or series
   navigation. Ground each claim in what the cut actually shows or proves.
2. Check one or two relevant queries if the evidence can change the wording.
   Use YouTube Studio Trends or public YouTube search for YouTube. Use TikTok
   Creator Search Insights where available, with native search as the fallback.
   Compare like formats and inspect a small number of current results. Record
   source, query, market and date. Search suggestions and existing titles show
   vocabulary. Label demand as unknown when no native or estimated demand
   measure is available. [YouTube Trends](https://support.google.com/youtube/answer/11962757)
   · [TikTok Creator Search Insights](https://newsroom.tiktok.com/creator-search-insights?lang=en)
3. Give the title, cover and opening a common promise. Let each contribute
   different information. For an explainer, lead with the concrete question or
   result. For a series, pair the viewer benefit with the mission identity.
   Keep tool claims, timings and numbers scoped to their evidence.

## YouTube

- **Horizontal video title** (`publication.titles`). Owner rule,9December2026: provide exactly **one** title for each new landscape YouTube package. Name the topic,tool or task naturally and express the concrete question or payoff delivered by the film. Match the cover,opening and retained evidence. Do not add an A/B alternative unless explicitly requested. The owner reports prior title A/B experiments did not show effectiveness; this is a preference,not an independent analytics finding. Preserve previously accepted packages.
- **Description** (`publication.description`). Owner clarification,9December2026: the limit is **5,000 characters**, including spaces,punctuation and line breaks. Use the space when it adds useful context,sources or credits;do not pad to the limit. Open with the viewer’s question
  or payoff and one or two natural topic phrases. The opening must make sense
  on mobile before “Show more.” Give the rest of the description a job. For a
  demo or explainer, explain what the example shows, how it was tested, what
  changed and what the viewer can take away. Put sources, credits and verified
  links after that useful copy. For stories and art films, use context or a
  production detail that rewards curiosity. Check chapters against the cut
  and [YouTube’s chapter requirements](https://support.google.com/youtube/answer/9884579).
  Shorts description and comment URLs are non-clickable. Use YouTube’s Related
  Video field where available. [Description tips](https://support.google.com/youtube/answer/12948449)
  · [Link behaviour](https://support.google.com/youtube/answer/13748639)
- **Tags** (`publication.tags`). Owner clarification,9December2026: use as many relevant tags as useful within **500 characters**, counting spaces,punctuation and separators in the actual pasted field. Do not impose a ten-tag cap or fill the limit with duplicates. Include the precise problem or topic, useful
  aliases or spelling variants, and the actual tool, method or entity if it
  helps identify the video. Drop generic terms and duplicates that add no
  meaning. YouTube describes tags as a minor discovery factor and gives more
  weight to the title, thumbnail and description. Search also considers the
  content itself and engagement. [YouTube tag guidance](https://support.google.com/youtube/answer/146402)
  · [YouTube Search](https://support.google.com/youtube/answer/16090438)
  · [Recommendations](https://support.google.com/youtube/answer/16559650)

### Mandatory packaging gate —12December2026

The owner reported another recurrence on the C++3DStyles review:two titles,a short description and roughly ten tags despite the existing rule. The film was published as delivered;preserve that package and apply this correction to subsequent copy. This is a packaging recurrence,not a picture/sound rejection or a new film/trial.

1. **One title.** No second/third title,no A/B labels,no routine title test. Do not append alternatives as extra text. A future explicit owner request is a separate scope;tool suggestions do not override this rule.
2. **Use the description budget.** The working target for a fully packaged video is **4500–5000 characters** of useful film-specific copy. This target operationalises the owner's request to use the available space;it is not a YouTube ranking recommendation or a promise of better performance. Start with the concrete viewer payoff and primary topic. Develop the actual subject,demonstrated functions/tests,results,practical applications and limitations. Add verified sources,accurate credits,the standard footer and relevant hashtags. Include chapters only when their timings and minimum lengths match the cut. Do not invent facts,repeat paragraphs or paste a keyword list to reach a number.
3. **Use relevant tag coverage.** Working target **450–500 characters total** in the exact comma-separated copied field. Include the actual project/topic,precise methods,use cases and useful variants. Count spaces and comma separators. Ten is not a tag limit;500characters is. Reject duplicates and unrelated popular keywords. Tags remain separate from the description and its small hashtag footer.
4. **Do not silently shorten.** If the actual clip cannot support these targets without filler,record a specific editorial reason in the existing brief and variant.publication_length_exception. This is an evidence-based exception,not a stock excuse or permission to omit copy. The receipt exposes it as documented_length_exception rather than an ordinary pass. A short preparation pilot may have partial copy;that is recorded as incomplete,not publication-ready.
5. **Check before handoff.** The canonical delivery builder rejects multiple titles,over100title characters,over5000description characters,over500tag characters,duplicate tags,and under-target complete copy without the retained reason. For final YouTube copy,all three fields are required,including legacy text input. The receipt's publication_checks records exact field lengths,title/tag counts and exception status. Semantic relevance,source accuracy and usefulness still require editorial inspection. Never trim text silently or weaken the check to get a package through.

Previously generated pages and published metadata remain unchanged. Legacy text-copy input remains readable;legacy A/B alternatives are rejected on a new build rather than silently discarded. Any freshly rebuilt complete copy follows the current gate.

### YouTube Shorts — owner rule,29November2026

Use `format: "shorts"` and exactly **one** title in `publication.titles`;do not supply an A/B alternative. Append **3–4specific topical hashtags directly after the title wording**,within YouTube’s total100character title limit. Then supply a separate useful description and separate Studio Tags field. Keep those fields distinct from TikTok caption/first comment. The single-title landscape rule above also applies;do not rewrite previously accepted packages automatically.

## Vertical copy check · 15 December 2026

Apply this check to each new vertical handoff. The hashtag counts are Framewright editorial choices. Do not promise reach or transfer TikTok popularity figures to YouTube.

1. Record the viewer question, one main phrase, the on-screen proof and any source for demand in the production notes. For fiction, preserve the reveal. Check the first sentence without expanding the rest.
2. **Shorts.** Lead with a readable promise. End the single title with 3–4 distinct, specific hashtags within 100 characters. Keep landscape titles free of routine hashtag suffixes. The delivery builder rejects a missing or malformed Shorts suffix on final export. Read the tags aloud for relevance. A count alone cannot check meaning.
3. **Description and Studio tags.** Make the first lines useful on their own. Include evidence, credits, relevant original work and the standard footer. Apply the existing copy targets or give an individual reason tied to the cut. Use precise concepts and useful spelling variants. Avoid repeated permutations. Keep tags out of prose. Record a suggested [Related Video](https://support.google.com/youtube/answer/14075157) separately. Shorts URLs are references only.
4. **TikTok.** Write a fresh caption around the search phrase and a visible detail. Use a small set of relevant hashtags, normally 3–5. Skip generic reach bait. A separate first comment is required and should ask a concrete question or offer a second viewing cue. Retain the credit block and material disclosures. Inspect the receipt for duplicate comments, hashtag and credit warnings.
5. Check copied fields, actual claims, disclosure, links and thumbnails independently. Keep the platform copy separate. Track search traffic, viewing time and completion by platform after 24 hours, 72 hours and seven days. Treat results as observations.

Sources checked 15 December 2026 · [Titles](https://support.google.com/youtube/answer/12340300) · [Hashtags](https://support.google.com/youtube/answer/6390658) · [Studio tags](https://support.google.com/youtube/answer/146402) · [TikTok captions](https://newsroom.tiktok.com/5-tips-for-tiktok-creators?lang=en)

### Standard description footer

Place this English credit block after the sources and credits, on two lines.
Use the canonical URLs in full so they can be copied directly.

```text
Made in Framewright — https://markoblogo.github.io/framewright/
By ABVX — https://abvx.xyz/
```

Finish the YouTube description with a separate line of about five topical
hashtags. Choose them for the current film. Keep them separate from the
YouTube Studio Tags field. [YouTube hashtag guidance](https://support.google.com/youtube/answer/6390658)

### Before handing over a YouTube package

1. For a search-led film, check the natural symptom or question in free YouTube
   search. Check a narrower topic, named entity or method if it might change
   the copy. Record queries, date, language/market, what changed and any useful
   data unavailable. When search is incidental, record the viewer payoff and
   the primary discovery route.
2. Read the selected title with the cover and first lines. Check the first
   lines without the expanded description. The title promise must be delivered by the opening and finished film.
3. Read the body for a detail useful enough to stand on its own. Check that
   the description says what was actually demonstrated, links and timing
   are verified, and tags cover relevant wording without repetition. Use
   content value to set length and tag count. Verify both brand links and the
   final hashtag line.
   Inspect publication_checks:one title,4500–5000description characters and450–500tag characters,or a specific retained length exception. An incomplete receipt is not a complete publication handoff.
4. Record the check in the existing production record. During regular
   editorial review, use actual search terms, Home/Suggested and available
   retention data to refine the next packages. Document platform guidance
   changes when observed.

Audit, 23 November 2026: Watch Duty, The Backup Route and the clip-join
explainer had 70–82 words before source credits and 4–7 tags. Their first
lines named the topic, but some descriptions went straight from a summary to
credits. The clip-join copy was expanded to include the control, result and
a check the viewer can repeat. TONFELD's package already provided a feature
breakdown, limitation, repository link and chapter navigation. This audit
reviewed local package copy, without drawing conclusions about discoverability
or changing published metadata.

## TikTok

- **Caption** (`publication.caption`). Give the clip its own first sentence.
  Include the standard Framewright and ABVX credit block in TikTok copy.
  Name the subject and the specific reason to watch. Use the target phrase
  where it reads naturally. Add relevant topic, niche or series hashtags only
  when they classify the clip. Keep the caption, in-video opening and cover
  consistent. For You prioritizes viewer interactions, including how people
  watch or skip. Search generally gives greater weight to content information
  such as query match. [TikTok recommendation factors](https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content)
  · [TikTok caption and hashtag guidance](https://newsroom.tiktok.com/5-tips-for-tiktok-creators?lang=en)
- **First comment** (`publication.first_comment`). Every final TikTok package must include a distinct, copyable first comment after the caption. Offer a specific viewing cue, source or question. Avoid generic engagement prompts. A profile-link call
  to action requires a verified destination. Treat pasted URLs as references
  until clickability is confirmed on the actual surface.
- **Series**. Keep the [RUN//SIGNAL link order](productions/run-signal-m01.md#episode-and-launch-promo-links).
  Put the viewer promise before the ordered links. End each full workout’s
  YouTube description with the series rest-day note after the hashtags.
  Release episode promos only once the owner supplies the URL of the published
  workout. Include that direct URL in the YouTube description and TikTok
  caption. The launch promo requires verified URLs for all three missions.

## Tools and open-source options

| Tool | Use in Framewright |
| --- | --- |
| YouTube Studio Trends and Reach, TikTok Creator Search Insights and native search | Default for wording and measurement. Record missing surfaces or data. |
| [Google Trends](https://newsinitiative.withgoogle.com/resources/trainings/advanced-google-trends/) with **YouTube Search** selected | Free comparison of relative interest for a fixed region and period. Its normalized index does not provide monthly search counts. |
| [TikTok Creative Center Trends](https://ads.tiktok.com/resources/help/article/how-to-use-trends) | Optional regional check for relevant hashtags or topics. Creative Center advertising keyword data describes ads. Keep it separate from organic search evidence. |
| vidIQ YouTube SEO and Packaging Studio skills | Reuse audience,search phrasing and evidence research;deliver one selected title. Do not inherit suggested A/B variants. Metered connector features were unavailable in that reviewed route. Charged keyword estimates and outlier searches are optional and outside the default route. |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Existing open-source CLI for small samples of public YouTube result titles and IDs. Read metadata only. Useful for vocabulary and packaging examples. Keep samples separate from demand and ranking measurements. Fall back to native search if extraction fails. |
| [Google API Python Client](https://github.com/googleapis/google-api-python-client) with [YouTube Data API](https://developers.google.com/youtube/data/reference/rest/v3/search/list) | Open-source client and official endpoint for a repeatable public-metadata sample if volume later justifies integration. Requires a configured Google project and quota. |
| [pytrends](https://github.com/GeneralMills/pytrends), [TikTok-Api](https://github.com/davidteather/TikTok-Api) and [TikTok Research API](https://developers.tiktok.com/products/research-api/) | Reference only. pytrends is archived. The unofficial TikTok wrapper depends on a web session and exposes no verified Creator Search Insights equivalent for this workflow. The official Research API requires qualified access. |

### Verified local sample

The existing studio yt-dlp 2026.10.26 returned three public IDs and titles for
`guided running for beginners` on 22 November 2026. The sample contained general
beginner advice and a follow-along interval run. Use this lightweight read to
spot differences in viewer intent. Verify the selected intent in native search.
From the studio root:

```sh
tools/python/media-acquisition/bin/yt-dlp --ignore-config --skip-download \
  --flat-playlist --print '%(id)s | %(title)s' 'ytsearch3:guided running for beginners'
```

## Check after publication

For YouTube, review impressions, CTR and retention or watch time by source
where available. Read actual Search terms separately from Home and Suggested.
Routine title A/B is owner-disabled. Use actual analytics to improve the next single title and description;do not schedule or propose a native test automatically. An explicitly requested future experiment needs its own scoped decision. [Reach reports](https://support.google.com/youtube/answer/9314355)

For TikTok, compare search exposure where available and watch time, completion
and shares across similar edits. Record the date, metric and traffic source.
A change in traffic, audience or edit can affect the result. Keep observations
from organic posts separate from controlled tests.
