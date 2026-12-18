# Framewright · 20 источников для звука и 3D

<!-- framewright-accounting: {"kind":"research","tool_ids":["flow-music","irodori-cpu","eleven-dubbing","sand3d","sandflow-dust","blender-lab-mcp","digitalkeed-blender","cc-blender-skill","manfye-blender-film","mromidev-blender","djeada-blender-mcp","arjun988-blender","ifbars-blender-agent-studio","rust-blender-mcp","el4cteo-blender-skills","mcp-for-blender","locally-uncensored"]} -->

16 декабря 2026. Четырнадцать новых карточек и три существующих семейства (Flow Music, Sand3D, MCP for Blender). Данные и модели Dust, статья и узлы ComfyUI разобраны вместе с семейством Sand3D. Обзор документов не считается испытанием. [Отдельная проверка кадрирования](../experiments/radar-tennis-20261216.md).

**Сначала** проверить кадрирование и повторное открытие сцены. Затем сравнить обычный Blender Python, [Blender Lab](https://www.blender.org/lab/mcp-server/), Rust и Agent Studio на одной копии модели. Измерять вызовы, исправления, расход токенов и время рендера отдельно. Ускорение 20× относится к замерам автора на Windows. Для оценки света оставить неизменными геометрию, объектив и экспозицию.

**Диалог**. [ElevenLabs](https://elevenlabs.io/docs/overview/capabilities/dubbing) предлагает Dubbing 2.5. На разрешённом отрывке сравнить актёров, длительность пауз и локализацию голоса до и после. Lyria 4 оставить за рамками обзора ручных инструментов. Dust отложить: NVIDIA в требованиях ComfyUI, macOS не проверена автором, веса NC. Для Locally Uncensored отдельно учитывать бета-статус macOS и отключённые облачные функции.

## Lyria 4 / Flow Music

[blog.google 1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)

Section and stem editing. Check preservation outside the selected section on cleared audio. Google service terms and recording permissions apply.

## Irodori CPU

[github.com 1](https://github.com/nyosegawa/irodori-cpu)

Japanese CPU speech on Apple Silicon. Compare timing and diction of a short approved Japanese line. Check model, runtime and speaker rights separately.

## ElevenLabs Dubbing 2.5

[elevenlabs.io 1](https://elevenlabs.io) · [x.com 2](https://x.com/ElevenLabs/status/2132868153466384695)

Check two voices, pauses and scene timing in a cleared dialogue. Confirm credits first. Service terms, voice consents and upload approval required.

## Sand3D datasets

[huggingface.co 1](https://huggingface.co/collections/Sandflow/sand3d-datasets)

Review object provenance and scale against a simple controlled part. Check each dataset and asset separately.

## Sandflow Dust

[huggingface.co 1](https://huggingface.co/collections/Sandflow/dust) · [arxiv.org 2](https://arxiv.org/abs/2612.20963) · [github.com 3](https://github.com/Sandflow-ai/comfyui-dust)

Editable Sand3D code to GLB. Defer until compatible hardware and permitted scope. Check bores and dimensions. Weights CC BY-NC 4.0. ComfyUI integration Apache-2.0. macOS untested upstream.

## Blender Lab MCP

[projects.blender.org 1](https://projects.blender.org/lab/blender_mcp)

Inspect a disposable scene in isolation. Server executes generated Python without data guards. Check upstream code and scene rights. Isolated environment required for studio evaluation.

## digitalkeed Blender Agent Skills

[github.com 1](https://github.com/digitalkeed/blender-agent-skills)

Compare art direction on an existing shot with fixed composition and light. Review licence and third-party portfolio assets before reuse.

## RobLe3 CC Blender Skill

[github.com 1](https://github.com/RobLe3/cc-blender-skill)

Test one reversible material edit through a compatible bridge. MIT code. Asset terms separate.

## manfye Blender Film Making

[github.com 1](https://github.com/manfye/blender-film-making)

Compare a short Cycles lighting pass with frame review and bounded render time. MIT. Visual workflow only.

## mromidev Claude Blender Skills

[github.com 1](https://github.com/mromidev/claude-blender-skills)

Study night camera movement on original geometry. Verify script and example asset rights before use.

## djeada Blender MCP Server

[github.com 1](https://github.com/djeada/blender-mcp-server)

Test typed operations on a duplicate prop and inspect undo. MIT. External assets require separate checks.

## arjun988 Blender Skills

[github.com 1](https://github.com/arjun988/blender-skills)

Try one environment recipe after a baseline exists. MIT. Review individual references and assets.

## ifBars Blender Agent Studio

[github.com 1](https://github.com/ifBars/blender-agent-studio)

Rebuild one prop from exported Python and compare reopened blend and renders. MIT. External media and connectors separate.

## EL4CTEO Rust Blender MCP

[github.com 1](https://github.com/EL4CTEO/rust-blender-mcp)

Time identical scene edits, rollback and render separately on Mac. Apache-2.0. Disable arbitrary execution during comparison.

## EL4CTEO Blender Skills

[github.com 1](https://github.com/EL4CTEO/blender-skills)

Test camera framing across a moving shot under explicit margins. MIT scripts. Preserve licence. Studio-owned geometry.

## ahujasid MCP for Blender

[github.com 1](https://github.com/ahujasid/mcp-for-blender)

Reference for bridge comparison on an isolated scene. Check component-specific GPL and MIT terms and asset rights.

## Locally Uncensored

[github.com 1](https://github.com/PurpleDoubleD/locally-uncensored)

Apple Silicon beta. Defer heavy testing until storage and memory budget are known. AGPL-3.0 application. Check weights separately. No cloud access assumed.
