# Framewright 0.19.0 — Mobile Video Delivery

Experimental prerelease · 26 December 2026

[Watch the phone test](https://youtu.be/5t_wIcpYdA0) · [Measurements and limitations](experiments/fw-hero.md) · [Pilot plan](plan-0.19.md)

## Can you start playing before the demo loads?

For the QuadLab pilot, show a poster and let the visitor start the video. Keep the game link available independently. On a Moto G15 this saved 328,488 response-body bytes in the first five seconds before interaction.

| Median across three loads per route | Autoplay | Poster until Play |
| --- | ---: | ---: |
| Body bytes by five seconds | 359,674 | 31,186 |
| Poster visible | 896 ms | 784 ms |
| First successful link hit test | 357 ms | 353 ms |

The phone reached a local server over USB with a shared 1 Mbit/s limit and 150 ms added per response. The 91.3% saving concerns initial bytes. The poster appeared 112 ms earlier. A hit test checks whether a tap can reach the link. It says nothing about when the game finishes loading.

## Repeat the decision on another page

1. Serve identical local copies. Change only when the video is requested. Alternate fresh loads and record the network profile.
2. Count bytes before interaction, check poster visibility and test the primary link separately. Then tap Play and measure the wait for the first frame. Here the phone took 655 ms.
3. Return a 404 for the video and verify the poster and link still work. Restore the video and check playback again. If manual playback fails, restore the original route and retain the working fallback.

A white flash appeared on all six original loads. A short overlay hid it in two follow-up checks. This remains a prototype. Reduced motion on Android used a forced code path. Native Android preference propagation remains unverified. The live game was unchanged.

## Production changes

- [Publication copy](publication-copy.md) follows the YouTube upload order across formats. The playlist appears as a bold name without a link or copy button. TikTok includes a first comment.
- [Thaw](experiments/thaw-style.md) records the combined Radar voice and graphics revision. [Robot vs. Shredder](experiments/robot-crusher.md) shows why a dark moving subject can defeat a brightness check.
- The [evidence index](public-evidence.json) adds 23 films and 42 trials since 0.18.0. The phone follow-up extends the existing QuadLab trial.
- Four optional repository skills cover [product review](../skills/independent-ai-product-review/SKILL.md), [character continuity](../skills/character-continuity-manager/SKILL.md), [budget estimation](../skills/ai-film-budget-estimator/SKILL.md) and [tool comparison](../skills/ai-model-tool-benchmark/SKILL.md). Their pilots establish bounded examples. Time savings remain unmeasured.

The standalone ZIP contains the video production router. The four additional skills are available in the repository. Structural checks do not qualify the current router against a live model. See the [qualification record](../router-qualification.json).
