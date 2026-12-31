# Fungeyes · Can a darker image make a morel easier to see?
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ffmpeg"],"case_id":"fungeyes"} -->

[Film](../productions/fungeyes.md) · [Lens description](https://fungeyes.com/fungeyes-technology/) · [Original PNG](https://fungeyes.com/wp-content/uploads/2023/01/comparison_2a.png) · [Blue PNG](https://fungeyes.com/wp-content/uploads/2023/01/comparison_1a.png)

One image comparison with three checks. OpenCV decoded the two 2048 × 720 images. NumPy measured the original pixels before any zoom, graphics or video encoding. FFmpeg assembled the timed comparison and encoded the film.

## How to repeat the measurement

Map source pixel indices (x,y) from the top left to (900x/2048,316y/720). Use pixels strictly inside radius 11 around the cap (498,140), green leaf (543,122) and dry leaf (421,110) on this grid. Assume sRGB. For each normalized channel c, use c/12.92 up to 0.04045 and ((c+0.055)/1.055)^2.4 above it. Compute Y = 0.2126R + 0.7152G + 0.0722B in linear light. Divide the mean cap Y by each mean leaf Y before rounding.

| Image | Cap | Green leaf | Dry leaf | Cap / green | Cap / dry |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 0.316 | 0.246 | 0.690 | 1.29 | 0.46 |
| Blue | 0.378 | 0.029 | 0.163 | 13.23 | 2.32 |

1. **Fixed locations.** The green leaf darkened substantially. The cap itself brightened slightly in the file. At radii 7, 11 and 15, cap / green ranged from 1.24 to 1.46 in the original and 12.49 to 13.92 in the blue image. Retain the locations and test sensitivity to patch size.
2. **Neutral control.** Multiplying both linear means by 0.5 preserves their ratio before display quantization. Uniform dimming alone cannot explain the difference. Apply the control in linear light.
3. **Background choice.** Moving only the reference circle to the dry leaf reversed the brightness ordering between photos. Always show a second reference when backgrounds vary.

These are file measurements. Spectral transmission, camera exposure, processing and real search performance remain unknown. A future field comparison could randomize glasses use on fresh ground, measure time to first correct find and count false positives. Repeating the opening picture demonstrates the risk of remembering the location. No participant results were collected.
