# Keytremor · motion overlay registration

15 December 2026. Completed film, YouTube v1, 1280 × 720, 24 fps, 112.5 s. The owner accepted this edit and preferred B. The vertical adaptation belongs to the same story. The owner reported publication on [YouTube](https://youtu.be/oMt5sxB_htA) and [TikTok](https://vt.tiktok.com/ZSGP8WE3H/).

The film compares the [earlier Keytremor evaluation](https://github.com/ds-kimi/keytremor/blob/0a6fd1b7a3/README.md) with the [project report](https://github.com/ds-kimi/keytremor) and [BRUTUS](https://arxiv.org/abs/2609.21569). The source replay is by Kimi Kuc. The moving crop uses [Apple M5 photography](https://www.apple.com/newsroom/2026/03/apple-introduces-the-new-macbook-air-with-m5/). This was an editorial test. No input monitoring was performed.

## PARAM-SHOT-01

Compare two 143-frame transitions from a moving photograph to its tinted motion illustration with the same narration and zoom. A deliberately offsets the second crop by 4.6% of the source width. B shares the same camera transform. OpenCV rendered the frames and matched grayscale patches after FFmpeg 9.1 encoding.

The keyboard was readable across the dissolve. Initial alignment matched. Seven late samples showed a horizontal difference of 99–108 pixels between A and B, with zero vertical difference. The offset produced an apparent lateral slip. The hand silhouette held its position relative to the keyboard in B. Keeping the transform shared allowed color and ripple changes without reframing. The measured difference reflects the deliberate offset. It does not estimate normal editor error.

Reuse B for Recovery hand and ampoule overlays with common source geometry. Independent camera angles need their own test. Full master decode and sampled frame review passed. Render labor and peak memory were not measured.
