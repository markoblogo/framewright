# Linear-light alpha composition and explicit SDR encode

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["ffmpeg"], "case_id": "linear-sdr-handoff-20261202"} -->


2 December 2026. One internal analytic/FFmpeg branch of the existing OCIO colour-handoff question; **not a native OpenColorIO, Blender, ACES or AgX test**.

## Question and preflight

Can the current local stack avoid encoded-space alpha darkening and apply exactly one explicit SDR output transfer? OpenColorIO/ocioconvert/PyOpenColorIO and FFmpeg zscale are absent; no installation attempted. Use original synthetic fixtures and existing NumPy2.4.1/Pillow/Python3.14.5/FFmpeg8.0.1.

Predetermined checks: linear-white50% over black maps to BT709 code about180 versus encoded-space128; inverse transfer error below1e-6; alpha0/1 endpoint preservation; no NaN/out-of-range raw values;192 decoded frames; BT709 primaries/transfer/matrix and limited range; decoded flat-patch mean RGB error at most4 codes. Monitor calibration and second-player display matching excluded.

## Method and actual result

Original sRGB grid/grey-blue plate is decoded to linear light. One white insert has straight soft alpha. Left panel deliberately blends already transferred signals; right panel applies linear over then one analytic BT709 OETF. Native split comparison includes labelled neutral patches. RGB709 is converted to limited YUV709 by libswscale and H.264-encoded.

- Analytic50% white reference179.906 versus127.5 encoded-space codes.
- Inverse transfer error3.33e-16; alpha0 endpoint error0, alpha1 endpoint within floating-point tolerance.
- Raw values0.01255–1.0, no NaN. No extra display transform or HDR view.
- Silent1280×72024fps8.000s /192frames; full decode passes and191 successive moving panel pairs.
- Worst flat-patch mean decoded error2/255, inside the predeclared4-code limit. Values include black and white; limited-range metadata is not the RGB range.
- Final matrix, transfer, primaries BT709 and range tv are all independently read from ffprobe.
-22.537s render/encode/metadata-fix/decode interval; preparation/human effort not separately measured. No paid calls.

## Failure retained and correction

Initial encoder output had range/matrix but omitted transfer and primaries despite output options. The early checker also omitted those required tags from its combined boolean; it was corrected. That first result is retained as a failed metadata scope, not a pass. An explicit h264_metadata bitstream step sets primaries/transfer/matrix1 and limited-range flag0, by stream copy without picture re-encoding. The final complete recipe was rerun and checked.

See [FFmpeg filter documentation](https://ffmpeg.org/ffmpeg-filters.html) and [bitstream metadata documentation](https://ffmpeg.org/ffmpeg-bitstream-filters.html#h264_005fmetadata). This is one case including corrections, not separate trials for retries.

## Five observations, decision and limits

Readability: split labels/neutral patches inspected on final decoded frame; motion: identical moving soft-alpha insert in both treatments; drawing stability: analytic sampled transfer/endpoint controls, no temporal model involved; artifacts: encoded flat-patch errors measured and soft edges inspected; control: saved explicit transform/metadata recipe and synthetic inputs.

The linear route is a technical baseline for future composites, not a creative preference or automatic colour/light match. Owner appraisal unrecorded. Actual OpenColorIO/config handoff, real plates, HDR, calibrated display and second-player colour agreement remain untested. Existing editable-montage/portrait rankings reviewed unchanged: this test is a colour-finishing subcase, not an edit or reframing comparison. Private fixtures, first failure, correction receipt, final recipe/master and hashes remain in the dated internal-warmups record.
