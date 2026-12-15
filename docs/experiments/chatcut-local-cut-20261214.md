# ChatCut Desktop · moving one cut without moving the cue

<!-- framewright-accounting: {"kind": "executed_trial", "case_id": "chatcut-local-cut-20261214", "tool_ids": ["chatcut-desktop", "ffmpeg"]} -->

14 December 2026 · [Radar 03](../productions/radar-scale.md)

A 20-second, 480-frame edit at 24 fps with three H.264 sources, ProRes 4444 overlay and WAV. Two video tracks and one audio track. Local MCP import, persisted project readback, two-frame roll and MP4 export verified.

[Desktop](https://chatcut.io/desktop) 0.12.16 on Apple Silicon. Disabled automatic transcription on each import. QTRLE was rejected. ProRes 4444 retained transparency. After relocation, a stale helper path needed a compatibility link. A second client read the saved closed project. This did not test a reboot.

The FFV1 control changed only frames 286 and 287. The ChatCut H.264 comparison had its two largest differences at those frames, with smaller compression differences elsewhere. In both exports the first click and border appeared at frame 288, sample 576000 at 48 kHz. A repeated title in both workflows was caught by visual inspection. Trimming the overlay to start at frame 96 fixed the collision. Re-export and XML retained five items, with the three base clips at [0,96), [96,286), [286,480). XML was inspected, not imported into Resolve. No network audit or comparative operator timing.

Test replacement of a transparent layer against a locked voice track. Check media relinking and Resolve import separately. No general offline, speed or cost claim.
