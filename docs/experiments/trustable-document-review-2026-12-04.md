# Trustable — declared functions and a real document review
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["trustable","gemini-media-review"],"case_id":"trustable-document-review-20261204"} -->

One bounded evaluation suite,4December2026. Reuses an earlier80-word fictional editing-log run,adds one complete published article plus original links,and a shorter30-word explicitly sourced/file-upload control. One fresh Gemini web-chat assessment and one clarification belong to the same suite. No repeat check after the browser permission interruption;the pending consent was reconciled before submission. No new installation,purchase,paidAPIor publication.

## Declared functions versus observed implementation

The current official public homepage says it extracts claims,checks attached/web sources separately,lists judgments/forecasts apart,and combines results into a score and coverage. The live interface also offers passage navigation and PDF/JSON exports.

| Function | Observed scope |
| --- | --- |
| Text/file input and source attachments | Full850-word article payload and TXT document/source uploads executed |
| Claim extraction |55article items;completeness not independently established |
| Evidence and score |23supported,oneUI-unsubstantiated,25judgments,sixunverified;UI2%not-supported and89%checked |
| Text navigation/export | Claim-to-passage navigation worked;PDF and JSON downloaded and parsed |
| One agent per claim | Public architecture claim,not independently audited |

## Outcomes and limits

The first synthetic fixture caught0.8s×30fps=24frames against a planted48-frame claim. Several own-data statements stayed unverified despite conflicts noted in attached-source explanations. In the shorter explicitly attributed control,all4items were flagged(3contradicted,1unsupportedcitation),but one extracted paraphrase changed “both considered music tracks” into “both viewers considered”. Shorter wording and file input also changed,so this is not an isolated causal attribution comparison.

The real article’s sole unsupported-citation flag concerns its statement that agencies did not identify affected algorithms. The verifier argued that the cited releases do not explicitly make that statement. Current manual inspection of the linked public releases found no affected algorithm named;we question that flag as an omission/interpretation issue,not as proof of overall product accuracy. Source: [agency release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) and [industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography).

Gemini4Hydrogen/High received the same article without author-workflow or Trustable-result disclosure. Its displayed response first claimed all7sources were retrieved,later denied browsing;when asked,it retracted its access claim and said zero primary pages were retrieved. Do not count this as independent factual verification. Its human-led/mixed style assessment and refusal of a numerical authorship percentage are compatible with the author-confirmed Russian draft followed by GPT translation/editing. One example does not validate an authorship detector. This text-only follow-up does not qualify the existing Gemini media/audio route.

Public sources: [Trustable](https://trustableai.io/) and [test article](https://abvx.xyz/writing/ai-encryption-post-quantum-migration). Raw native snapshots,exports,input hash,blind prompts and clarification are retained in the private production. No private account balances,correspondence or creator terms are published.
