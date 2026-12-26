# QuadLab · Poster and optional loop
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["ffmpeg"], "case_id": "fw-hero"} -->

21 December 2026. Compare a 28047-byte poster and a muted 768 × 432 loop adding 328488 bytes. Chromium on localhost at 1280 and 390 CSS pixels played the loop. Reduced motion at 390 fetched only the poster with manual playback available. Check requests rather than drawing speed conclusions from single local loads.

One shared local Radar master passed decode and Chromium delivery checks. The owner accepted the film and reported [YouTube publication](https://youtu.be/4yTo3lHJ-Mo).

## 26 December · Mobile viewport preflight

The physical test and owner review followed this preflight. Chromium 143 on macOS, 390 × 844 CSS px, DPR 2, touch emulation. Alternate A default and B `?poster` on identical local copies, fresh URLs, no-store, shared 1 Mbit/s body limit and 150 ms extra per response. No production changes.

| Metric | A runs | A median | B runs | B median |
| --- | --- | ---: | --- | ---: |
| Server body bytes by 5 s | 359674 × 3 | 359674 | 31186 × 3 | 31186 |
| Poster render, ms | 792 / 800 / 804 | 800 | 656 / 612 / 616 | 616 |
| First sampled link hit, ms | 265 / 209 / 210 | 210 | 230 / 219 / 206 | 219 |
| Navigation to video frame, ms | 901 / 830 / 837 | 837 | — | — |
| Tap to video frame, ms | — | — | 506 / 507 / 502 | 506 |

B deferred 328488 bytes (91.3% including 3139 bytes of instrumented HTML and a 28047-byte poster, excluding headers). Playback still requested the full clip. The link passed the first hit test after two animation frames throughout. This cannot establish a faster game launch. Frame callbacks estimate presentation, not perceived motion.

Unthrottled checks played both variants. Reduced motion deferred video on both and manual playback worked. With a forced MP4 404 on B, the poster remained visible and a tap opened QuadLab. Fresh B confirmation deferred the file and recorded 478 ms from tap to frame.

A white flash in the B recording survived a simple background change and immediate first-frame overlay removal. A separate local prototype retained a poster until playback passed 0.35 s. Two captures showed no white interval, at the cost of hiding initial motion. Keep this outside A/B, verify on hardware before adopting. Restore baseline by reopening the unmodified copy. No release decision.

## Physical follow-up · 26 December 2026

This completes the hardware comparison above. Owner review of the new cut remains pending. Moto G15, Android 15, Chrome 159.0.8154.112, 432 × 815 CSS pixels at DPR 2.5. USB reverse to loopback with screen recording active. Same shared 1 Mbit/s limit and 150 ms per response, no-store, six unique page paths in ABABAB order. No carrier network measurement.

| Metric | A runs | A median | B runs | B median |
| --- | --- | ---: | --- | ---: |
| Server body bytes by 5 s | 359674 × 3 | 359674 | 31186 × 3 | 31186 |
| Poster render, ms | 896 / 1084 / 892 | 896 | 716 / 792 / 784 | 784 |
| First sampled link hit, ms | 357 / 514 / 341 | 357 | 372 / 353 / 338 | 353 |
| Navigation to video frame, ms | 1156 / 1247 / 1062 | 1156 | — | — |
| Tap to video frame, ms | — | — | 655 / 631 / 657 | 655 |

Prefer B for this local page. The poster rendered 112 ms earlier by median. No video went out before Play on B, saving 91.3% over the first five seconds. The game link passed the initial hit test on all six loads. The four millisecond difference is within run variation. No claim about time to playable game, engagement or conversion. The full video is still due after interaction.

- Both unthrottled checks played. A fresh B confirmation sent 31186 bytes by 5 s with 648 ms from tap to frame.
- On a separate copy forcing the reduced-motion branch, A and B waited for a tap and played. Android accessibility settings stayed unchanged. Native preference propagation on this phone remains unverified. A forced video 404 left the poster visible and the link opened the game.
- All six baseline screen captures showed a white interval. Two additional B runs with a separate non-interactive poster until playback passed 0.35 s showed none. Checked the central 600 × 300 region at 30 fps for mean luminance above 220. The overlay conceals initial motion and adds 265 HTML bytes. Its results are excluded from baseline medians. Retain the unmodified B route for recovery.
- Private evidence under productions/mobile019 includes the runs, event log, three phone recordings, guarded example and v2 review cut. Direct incremental cost EUR 0. No deployment or release.

## Owner acceptance · 26 December 2026

The owner accepted picture and sound of the 2:11 English Moto G15 cut (v2, SHA-256 `8156314bfda60c52f101b399def42c7e417e7c7deb4e10474e6fa248ba53753b`). This supersedes the pending review above. Retain the A/B, failure and poster-overlay checks in this one trial. The approved master and subtitles are byte-identical in the YouTube package. The description links directly to the [QuadLab game](https://markoblogo.github.io/framewright/quadlab/). Playlist selection is Framewright Experiments. The owner reported [YouTube publication](https://youtu.be/5t_wIcpYdA0). No change to the live game or release status.
