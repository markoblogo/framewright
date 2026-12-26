# 0.19 · Mobile Video Delivery

Completed · 26 December 2026 · [Release notes](release-notes-0.19.0.md) · [Roadmap](roadmap.md#next-release-goal) · [Existing trial](experiments/fw-hero.md)

Can someone see what QuadLab does and start playing while the video is still loading? The desktop test at 390 CSS pixels confirmed request behaviour only. The poster was 28,047 bytes and the optional loop added 328,488 bytes.

## Internal pilot · fw-hero

1. Preserve the existing local page as control A. On copy B keep the poster, accessible play button and game link available immediately. Request video only on explicit play. Keep identical copy, assets and framing. Record forecast, permitted uses and dependencies before work.
2. On one physical phone record OS, browser, viewport and server settings. Use a test-only server limit of 1 Mbit/s with 150 ms added response delay. Alternate A/B for three cold loads each. Capture first visible poster, time to usable game link, bytes before interaction at five seconds and tap-to-first-motion. Retain raw values and medians. Check normal network once per variant.
3. Check reduced motion and a missing video separately. Require no automatic video request on B, a readable poster, a working game link even on video failure and successful manual playback when available. Keep a screen recording and request log. Confirm the selected route on a fresh load independently of the first measurement.
4. Choose B only if it saves traffic without delaying access to the game beyond measurement uncertainty. Record any manual playback penalty. If A already defers video, retain A and document the verified fallback. A broken route needs correction and a retest. Limit claims to the tested device and network.

## Release criteria

Retain a usable example, recovery steps, measured decision and owner review. Record actual time, revisions and direct costs separately. Extend fw-hero once, update evidence and arsenal, validate docs and package, then run CI. A desktop simulation alone leaves the phone check open. No live deployment, sales, partner response or additional film is required. Release needs a separate decision.

## Hardware result · 26 December 2026

[Six physical loads and fallback checks](experiments/fw-hero.md#physical-follow-up--26-december-2026) completed on Moto G15. Prefer B for the pilot. Reduced motion on Android used a forced code branch. The owner accepted [the published episode](productions/quadlab-autoplay.md). The owner authorized release on 26 December.

## Earlier readiness review · 26 December 2026

**Before the device test.** The original [fw-hero case](experiments/fw-hero.md) documents a desktop browser at two viewport widths. The archived page already supports both routes. The default URL requests the loop on load with normal motion preferences. The same page with `?poster` waits for Play. Use these as A and B on identical local copies. The earlier layout revision changed copy and does not qualify as a network comparison.

The poster and loop together weigh 356,535 bytes. Deferring the full loop would avoid 328,488 bytes before interaction if all media would otherwise transfer. This is a file-size estimate. Measure actual response bytes, including range requests, and report link availability and playback delay separately. Record the physical phone, the six cold runs and fallback checks above before choosing a route. The accepted [channel trailer](productions/abvx-channel-trailer.md) and [English dub](productions/zero-video-trust.md) do not exercise that delivery path.

The working evidence index now adds 23 films and 42 trials over v0.18.0. The review ledger adds 24 tools, including research entries. The counts overlap. The [JEPA spelling check](experiments/jepa100-asr.md) and [demand scenario](experiments/jepa100-demand.md) now have separate records. The ASR observation supports checking terms against the script, without establishing a pronunciation fault.

Keep [product review](experiments/independent-ai-product-review.md), [continuity](experiments/character-continuity-manager.md), [budget](experiments/ai-film-budget-estimator.md) and [benchmark](experiments/ai-model-tool-benchmark.md) optional. All four historical pilots tied their controls on the main scoring checks. No measured production speedup is established. The router ZIP covers the router only. Separate skill distribution is outside this pilot.
