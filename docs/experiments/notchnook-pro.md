# NotchNook Pro on a MacBook Air
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["notchnook-pro","ffmpeg"],"case_id":"notchnook-pro"} -->

[Film](../productions/notchnook-pro.md) · [NotchNook Pro](https://getnotchnook.com/) · [Earlier Claude Island review](https://youtu.be/KAbd7lzjcM0)

One internal trial on 31 December 2026 with NotchNook Pro 3.0.5 (2095) and Codex CLI 0.171.0. The developers supplied a lifetime license for two Macs with no obligation to publish. We tested on one.

## Can a reply or permission reach the wrong session?

Use two disposable folders with separate color files, read-only sessions and approval on request. Check the original terminals and inspect both folders after each decision. Six hooks covered session start, user prompts, tool calls before and after execution, permission requests and stopping. Keep personal sessions hidden during recording. Commands and responses can appear on screen.

| Probe | Observation | Reuse decision |
| --- | --- | --- |
| Add one without restating the value | BlueLamp changed BLUE 64 to BLUE 65 in both the panel and original terminal. | Useful for a quick CLI follow-up. Desktop chat replies remain untested. |
| Allow once | AmberLamp created an empty amber-approved.txt. | Check the selected name before approving. |
| Deny | BlueLamp reported the refusal. Neither directory contained blue-denied.txt. | Verify the result on disk. |
| Concurrent work | Three sessions were selectable. Two cards briefly showed work together, then reordered. Both recalled their original values, AMBER 27 and BLUE 64. | Avoid relying on position. Provider indicators were visible. Quota accuracy remains unknown. |

An initial temporary run returned AMBER while settings still showed a waiting state. A regular run after restart displayed GREEN. With identical first-word prompts both modes returned RED, but only the regular run showed a captured completion. Sampling around 5–6 fps could miss a short event. One matched pair cannot establish a restart requirement or a general temporary-session failure.

The [Vibe Notch revision reviewed](https://github.com/farouqaldori/vibe-notch/tree/10f1d240e2b4965c2e3c82a3a916458d0541b2be) installs Claude Code hooks. We found no Codex references in the Swift and Python sources checked. This comparison covers source only. We did not benchmark Claude Code or compare application speed.

## Utilities

Both YouTube URL forms and a short TikTok share URL offered a download. A local HTTP MP4 did not trigger a prompt during observation. Only [the silent ISS clip](https://www.youtube.com/watch?v=b9FtLCYZ6zs) was downloaded from YouTube. The title advertised 4K. The saved H.264 file measured 1920 × 1012, 59.99 seconds and 9,846,696 bytes. macOS requested folder monitoring access. Check the file dimensions and download history separately from the tray.

Clipboard history restored the earlier amber entry exactly after copying blue. The original clipboard contents were restored. Two center drops opened AirDrop and were canceled. Dropping on the left put one file in the tray. Removing it reset the count to zero and preserved the original SHA-256. Focus paused at 09:55, resumed to 09:54 and reset to 10:00.

## Resource samples

The widgets show system values. For one main process, divide elapsed CPU seconds by elapsed wall time and express as a percentage of one logical core. Use median resident memory. Helpers excluded. Screen recording ran during the download sample only.

| State | Seconds | CPU % | RSS MiB |
| --- | ---: | ---: | ---: |
| Idle | 16.2 | 0.86 | 127.9 |
| Settings | 12.2 | 0.99 | 165.1 |
| Download | 12.2 | 12.84 | 182.9 |
| Widgets | 16.2 | 2.59 | 214.3 |
| Timer | 16.2 | 2.59 | 187.9 |
| Idle again | 16.2 | 0.92 | 187.8 |

Keep for supervised Codex follow-ups and temporary file access. Repeat over a longer work session before deciding on permanent startup. These measurements cannot establish a leak, battery impact or total download cost.


## Choosing a Mac companion

| Task | Studio choice | Check |
| --- | --- | --- |
| Follow a Codex CLI task while editing, send a short reply or decide a single request | NotchNook Pro on the tested Mac | Read the session name and command again after any reordering. Verify results in the original terminal. |
| Review diffs, investigate a missing completion or approve sensitive changes | Original workspace or terminal | Check full context and paths. A spinner cannot identify the intended session. |
| Brief file handoff, clipboard recovery or timer | NotchNook Pro | Use the left target. Keep private history off camera. Check downloaded dimensions before editing. |
| Claude Code only | Evaluate Claude Island first | Source comparison only. Live parity and resource differences remain unknown. |

Use on demand. No automatic startup, installation, or additional access follows from this choice.
