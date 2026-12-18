# Plan refill and projected motion · 16 December 2026
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["blender-lab-mcp","blender"],"case_id":"praxis-motion-20261216"} -->

Why Skipping a Video Step Made This Robot Plan Faster. One 35.75 s story with two vertical edits. Owner reported both publications on 16 December. [Shorts](https://youtube.com/shorts/PvLxtPOxU38) · [TikTok](https://www.tiktok.com/@lumierenoire.films/video/7719901414276943124). [LeRobot benchmark](https://github.com/huggingface/lerobot/commit/2ad4c023d7d1cfeab543de4738fe1af1de2fedf1), illustrative footage from [DROID](https://huggingface.co/datasets/lerobot/droid_100).

## Reversible edit
[Blender Lab MCP](https://projects.blender.org/lab/blender_mcp) 1.0.2, dbbf836a snapshot. Tested a disposable headless Blender 5.3.0 scene on arm64. Limited to local loopback for this test. The bridge can execute Python. Do not expose it to untrusted clients. Scene at frame 1, 47 mm, roughness 0.27. Switched to frame 27, 52 mm, 0.46 and explicitly restored initial parameters. Direct script matched all three states including wrist coordinates. One warm edit and restore took 3.08 and 3.33 ms over MCP versus 1.04 and 0.71 ms inside Blender. Different process boundaries, excluding launch. GPT-2 token proxy for both requests and replies was 802 vs 461 for compact direct code and results. The bridge returned both text and structured data. Excludes tools schemas and model context. No billing inference.

## Predictive overlay
61 keyed poses of an articulated arm. Cyan contours show a later pose 15 source frames ahead. This animation explains the idea of prediction, not internal model output. In a separate study the same eight seconds of footage carry either a projected outline, competing paths or a progress indicator interrupted at contact. All three kept byte-identical AAC. Owner chose A. The translucent hand communicated anticipation more clearly than the paths or the interrupted calculation in this shot. Retain the timing, voice and light.

## Simultaneous timing
575 and 360 ms measure median plan refills across eight refills per reported condition on one H100. The last decoding step was skipped when no video prediction was requested. No local H100 test. Two panels share an identical pose index while the timers stop independently. Vertical check at 216 × 384 caught a missing arrow glyph. Replaced with TO. Only the TikTok master includes dialogue captions.
