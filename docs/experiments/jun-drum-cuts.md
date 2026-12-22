# Jun DJ · Where should the city cut?
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["pdoom-video","ffmpeg"],"case_id":"jun-drum-cuts"} -->

22 December 2026. Compare the [original edit](jun-dj-zero-protocol.md) at 76.8–106.8 s with a local alternate. Reconstruct the drum track from the retained arrangement and kit. Run the three frequency-band and drum detection functions from [pdoom-video](https://github.com/mexicat/pdoom-video/blob/fa164b74fd0b26a99375715b619c55b4a0fb3d05/analysis/analyze.py) at 44.1 kHz. Use the known 150 BPM grid. The studio chose the cuts and rendered them with FFmpeg. The upstream song, scene renderer, lyric alignment and automatic tempo estimation were outside scope.

The detector returned 59 kick, 29 snare and 64 hat candidates. Eight of twelve existing edit boundaries were within 8 ms of a kick or snare. The other four sit in the intentional break from 89.6 to 96 s. Preserve those edits. Detection counts are not independently labelled accuracy measurements.

For the long city shot, count a size change within one frame of each of six internal bar starts. Two one-bar punch-ins leave two starts unmarked instead of six. A one-frame correction brought the measured boundaries to frames 672, 720, 816 and 864 at 30 fps. Both 900-frame copies decoded and their AAC streams matched. The tighter framing brings the towers forward but reduces the breadth of the flight. Retain the detector for cue suggestions. The original grid already handles the main cuts. Keep the published version intact. No external reuse of source footage or upstream code inferred. No separate preference recorded.

22 December 2026 · The owner accepted the assembled [Music Lab episode](../productions/music-lab-cut.md) including this comparison. The acceptance covers the edit and mix. It does not select an individual variant or qualify a tool for other work.
