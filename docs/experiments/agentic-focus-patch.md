# Does tracking improve a hidden edge?
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["ffmpeg"], "case_id": "agentic-focus-patch"} -->

[AgenticFocus](../productions/agentic-focus.md) · 28 December 2026 · Internal pilot

PREVIS-01. In a 1280 × 720 wallet clip, hide 130 × 160 pixels at (716, 192) in frame 54 and borrow frame 46. Compare direct paste with Lucas–Kanade tracking and a partial affine fit in OpenCV. Twelve inliers supported the fit. Use FFmpeg for the edit and independent RGB extraction from the retained image crops.

Mean absolute channel error against the known patch increased from 68.39 to 79.77 on a 0–255 scale. Keep the visible mismatch for teaching. Check the restored edge against a clean frame before using this technique in production.

One masked frame. Error includes brightness and geometric changes. No evaluation of AgenticFocus.
