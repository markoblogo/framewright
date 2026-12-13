# Road alignment for a moving gallery

<!-- framewright-accounting: {"kind":"executed_trial","case_id":"haffner-road-alignment-20261212","tool_ids":["ffmpeg"]} -->

PARAM-SHOT-01. Seven original projected roads were compared with centred framing at 1280 × 720 before the dissolve. The eighth, lateral shot has no comparable road centre. Local Python and Pillow built the geometry. FFmpeg encoded the master and decoded the transition windows.

Use the supplied picture width to calculate scale, anchor the lower edge and project two manually estimated coordinates into the frame. The error is the Euclidean distance between pairs (stripe x at lower edge, horizon y). Compare a fixed (640,360) with per-view framing. Mean error fell from 117.3 to 6.8 pixels. These are calibration landmarks on the same images used for tuning. The score does not measure optical flow, the full curve or perceived smoothness.

Adopt the two anchors for forward road views. Inspect poles and wires separately. The moon was outside the initial side crop and was repositioned before final output. No automatic registration or rights to the source pictures are implied.
