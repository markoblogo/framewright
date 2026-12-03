# PixelRAG and Cua Driver — source review
<!-- framewright-accounting: {"kind":"research","tool_ids":["pixelrag","cua-driver"]} -->

2 December2026. Three supplied URLs represent two tool families;the paper and repository describe one PixelRAG project. Primary-source documentation/code metadata reviewed;no installation,model execution,API query,private upload,OS grant,agent configuration,publication or new active trial. Practical fit and trial choices below are operator proposals.

## PixelRAG
[Paper](https://arxiv.org/abs/2606.28344):retrieve screenshots and feed them to a vision-language reader. Screenshot-trained retrieval is evaluated on knowledge/question-answering tasks;reported gains are the authors' benchmark results,not our tests or proof of media/actor recognition. Hyperlinks need separate metadata. The paper notes substantial screenshot storage.

[Current README](https://github.com/StarTrail-org/PixelRAG):standalone pixelshot capture,own document indexing,and a hosted Wikipedia search endpoint are different scopes. Native AppleSilicon/MPS is documented for own small indexes;the optional ready Wikipedia index is about217GB,not a minimum for a small test. Native capture can use system Chrome. AppleSilicon Docker rendering has a separate limitation. No hosted endpoint availability,free-quota promise or local inference performance was checked.

[Pinned package metadata](https://github.com/StarTrail-org/PixelRAG/blob/02f8a8e0e76823872c2cf26452061b35d22e0c77/pyproject.toml):0.4.0,Python>=3.12,Apache2.0. README's older Python3.10+ example does not override this. Core capture omits Torch;embed/index add Torch,Transformers and FAISS. Qwen3-VL-Embedding-2B is the own-index example;using the base model is not reproduction of the paper's fine-tuned retriever. [Model terms](https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B) and inputs remain separately admitted.

**Fit,inference:**promising for manuals,tool screenshots,PDF tables,story-bible pages and reference boards. For ZERO stock it is an optional SOURCE-01 visual-document branch;shot-action search and same-person matching require a separate comparison. Existing text-only EmbeddingGemma results do not qualify it. Retain tile→document/page/URL mappings;avoid a second source catalogue.

**First optional probe:**three owned/public table/chart pages,our current capture as baseline;compare exact values,figure labels,link provenance,readability and bytes. Capture-only first,10–15minute preparation cap,no weights/giant index. Later optional20page/6query retrieval case only after backend/model/storage admission;include hard negatives. Neither probe activated here.

## Cua Driver
[Architecture](https://cua.ai/docs/cua-driver/concepts/how-cua-driver-works):desktop input/observation layer exposed through MCP,CLI and SDK;the agent/harness still owns reasoning. Accessibility tree plus pixels,exact window targets and background actions are documented. Only appropriate accessibility read-back establishes confirmed effect;delivered pixel input can remain unverifiable. Browser CDP and foreground delivery are separate rungs.

[Platform support](https://cua.ai/docs/cua-driver/concepts/platform-support):macOS14+ driver route;Accessibility/ScreenRecording grants required. Some background drag/scroll shapes refuse. Canvas/games such as Blender can need foreground action;no blanket background-NLE claim. CuaSpaces' recommended bundled route has its own macOS26+ requirement.

[Licensing](https://github.com/trycua/cua/blob/26923219d9d7ad479f4c1da2e0fb8d136231a61f/legal/LICENSING.md):core Driver MIT;Spaces/DriverBench are separate FSL components. Optional perception has separately licensed AGPL/Apache model artifacts;noncommercial experiments remain valid,but no weights are required for an accessibility/browser first probe. Agent/provider costs are separate from source licensing;no account price checked.

[Permissions](https://cua.ai/docs/cua-driver/guides/permissions):scoped manifests and existing-browser grants are distinct. [Installer quickstart](https://cua.ai/docs/cua-driver/quickstart) can connect agents automatically;reviewing a URL is not permission to run it or alter current configuration.

**Fit,inference:**possible help with UI-only import,export,dialogs and capture. Existing computer-use tools already provide UI control;the proposed value to measure is reliable background behaviour and verified output,not mere access to a mouse. No implementation/version relationship to the current embedded tool is inferred.

**First optional probe:**copy of an owned SVG in a suitable installed editor;change one label/exportPNG,reopen,check pixels and document state. Compare current route;observe foreground app/real pointer before and after,and preserve explicit refusals. Start without perception/models or logged-in web accounts. Requires selected driver/runtime and owner OS grants if missing;not activated here.

## Registration
Two new canonical research cards;pixelshot/plugin and the scientific paper do not add separate tool counts. Existing trials,queue family/lifecycle counts,production ranks and provider profiles unchanged. PixelRAG maps to SOURCE-01;Cua remains an unselected native UI/capture alternative. No runtime/model test is inferred from this review.

Private source receipts retain exact upstream commits/paths/SHA256. Standalone commands were absent from the checked PATH and /Applications/CuaDriver.app was absent;this does not prove no embedded or off-PATH distribution exists.
