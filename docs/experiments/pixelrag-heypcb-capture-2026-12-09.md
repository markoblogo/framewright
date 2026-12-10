# PixelRAG: capture context and source tables

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["pixelrag"],"case_id":"pixelrag-heypcb-capture-20261209"} -->

9 December 2026. One owner-requested queue test under SOURCE-01, reused in a HeyPCB review. Capture-only PixelRAG/pixelshot 0.4.0, installed as an isolated external Python 3.14 environment (632 MiB). No Torch, embedding/reader weights, retrieval index, hosted API, global plugin registration or paid call. Package and platform/input rights are separate; Apache 2.0 applies to the source, not third-party page content.

## Bounded result

The default auto-detected Chrome CLI returned exit 0 with done=0, failed=0 and no outputs. A direct native-worker diagnostic with explicit installed Chrome succeeded. The documented CHROME_PATH override then captured three public URLs: two board pages and the home page. Their manifests retain URLs, tile lists and page heights. The home page produced nine tiles. Both board pages produced unauthenticated French sign-in previews; the isolated throwaway profile did not inherit the owner's authenticated session. This is a context difference, not successful acquisition of the full signed-in board details or a licence to bypass login.

Three owned English control pages were then captured through the same native CLI and through the existing Ego browser baseline. They contain exact source-checked component values, USB pad nets and public board IDs. Each native output was 1264×617 with one tile. ESP32-C3-WROOM-02, RP2354A, counts28/50, D+/D− pin mapping and both source IDs were visually compared and retained. The HTML, native tiles/manifests, baseline PNGs, logs, byte sizes and hashes remain in the private production. These are own analysis fixtures, clearly labelled, not native HeyPCB screens.

## Five observations and limits

- Readability: sampled native and reduced captures retain the checked labels/values and source mapping. No OCR accuracy benchmark or fine print guarantee.
- Motion: static document capture only; not a video recorder, actor recogniser or motion-retrieval test.
- Drawing stability: three own deterministic tables render; browser/native viewport heights differ, so no pixel-equality claim.
- Artifacts: initial empty result and unauthenticated/localised previews retained. API/source parsing and authentication remain separate from image production.
- Control: explicit Chrome path, viewport, tile height and retained URL/HTML mapping. No cookie/token extraction or access bypass.

Owner evaluation not recorded. No ranking promotion; SOURCE-01 remains partial. Active labour/compute unpriced, no comparative speed claim. [Production](../productions/heypcb-review.md) · [Earlier intake](../research/tool-intake-2026-12-02-c.md) · [Official repository](https://github.com/StarTrail-org/PixelRAG).
