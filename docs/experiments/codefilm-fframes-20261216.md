# FFrames · Code Film
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["fframes"],"case_id":"codefilm-fframes-20261216"} -->

[Six-tool review](../productions/codefilm-six-20261216.md) · 01:46 · [Project](https://github.com/dmtrKovalenko/fframes) · [YouTube chapter](https://youtu.be/XGNniZ-Glp8?t=106)

16 December 2026 · 1.5.0 Cargo registry, CPU debug · 8 s at 24 fps. 16.99 s initial, 4.80 s revised, 5.49 s range.

Identical drawing instructions through FFrames, Three.js and OpenCV. All hit frame 96. For the FFrames color revision the first 96 decoded frames matched. A 4–6 s render returned 48 frames, mean absolute channel difference 1.406 out of 255 versus the full edit.

## Editorial decision

No renderer winner selected. The accepted sensor scene uses a separate custom glass effect.

## Reuse and limits

Check the encoder first. This build fell back to MPEG-4 Part 2 and required a separate H.264 preview. The initial Git checkout failed. Timings under variable I/O do not establish a speed ranking.

MIT код; FFmpeg/кодеки, Skia, шрифты и медиа отдельно.
