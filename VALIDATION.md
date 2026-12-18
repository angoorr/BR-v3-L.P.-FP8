# Validation record

## Reuse the published runtime layers

The earlier INT8 and FP8 releases reused seven image blobs totaling 141.96 MB. The FP8 image required 5.475 GB of different compressed blobs. Its Python/CUDA and llama.cpp blobs accounted for 5.039 GB of that change. Tar samples showed changed mtimes in all five large layers, including unchanged sampled binaries. The new release path pins the runtime by registry digest so workflow changes no longer depend on rebuilding those layers reproducibly. [Layer identity and caching](https://docs.docker.com/learn/content/how-image-layers-and-the-build-cache-work/) · [Docker timestamp behavior](https://docs.docker.com/build/building/reproducible-builds/#set-build-timestamps)

The original four Python/CUDA layers, their integrity checks and the existing gzip exporter settings are retained. The entire existing source workflow, the asset lock, the downloader, and runtime startup code are byte-identical to the supplied FP8 ZIP. The publishing guard compares the platform manifest's ordered digest and size pairs before promoting the candidate. It requires two additional layers for the project and evidence. Tag promotion also verifies the remote digest after the tag is created. [Buildx exporter options](https://docs.docker.com/build/exporters/image-registry/) · [Buildx image promotion](https://docs.docker.com/reference/cli/docker/buildx/imagetools/create/)

Local validation passed for the original 59 tests, the two new runtime/layer tests, Actions linting, and Chromium import/export/reopen against the pinned CPU fixture. Registry-only Buildx calls verified the digest and platform output and the actual missing-tag message from GHCR. The guard rejected the historical INT8-to-FP8 layer changes using the published manifests. Treating the current FP8 image's last two layers as its release overlay measured 260,810 compressed bytes. That is a descriptor comparison, not a measurement of this package's first publish or RunPod startup. The new runtime has not been published or pulled on a Pod.

## RawGirl V2 FP8, Detailer and Qwen 3.8

The attached INT8 ZIP is the baseline. The new model lock replaces the old RawGirl and Qwen pair and adds Detailer. RawGirl's primary is Civitai version 3338923, file 3286313. The Hugging Face fallback has the same published SHA-256 and exact size, 12,820,334,764 bytes. Its nonzero range probe returned HTTP 206. Anonymous Civitai access to RawGirl was denied, so the primary needs authorized access. Both Civitai domains returned an exact nonzero range for Detailer, version 3068874, file 2947586. [RawGirl V2 release](https://civarchive.com/models/2898370?modelVersionId=3338923) · [Detailer file metadata](https://civitai.com/api/v1/model-versions/3068874)

The requested Q5_K_P and BF16 files passed GGUF header and nonzero range checks. The header identifiers are `qwen35` and `qwen3vl_merger`. The pinned llama.cpp source supports the Qwen model including the embedded NextN blocks, and the projector type. This build uses standard prompting with no separate FastMTP file or custom acceleration patch. [Qwen release and compatibility notes](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF) · [Pinned Qwen loader](https://github.com/ggml-org/llama.cpp/blob/b13358/src/models/qwen35.cpp) · [Pinned projector types](https://github.com/ggml-org/llama.cpp/blob/b13358/tools/mtmd/mtmd-impl.h)

The fixed plan accounts for 65,376,914,808 bytes in 26 files and 83 ranges. With the previously measured Mila file it accounts for 65,834,026,832 bytes in 27 files and 85 ranges. Detailer is in the manual startup tier with Mila. The transfer tests check the full plan against a local 96-connection connector. The Docker and Actions files remain byte-identical to the supplied archive.

Source validation and all 59 local tests passed. Chromium imported, exported and reopened the workflow against the pinned local ComfyUI CPU fixture. It discovered all 26 fixed filenames and validated the manual and Qwen routes with optional files hidden. Depth Control, eye detail and skin texture passed with those fixtures restored. The browser checks exercise workflow bindings and queue validation with filename fixtures. Linux Docker CI, authenticated downloads on RunPod and actual FP8 and Qwen GPU inference remain unverified.

## Previous builds

## Qwen Q4_K_P and FLUX-free image audit

The supplied Container log recorded 29 enabled files, 94 fixed ranges and the start of the FLUX checkpoint, VAE and LoRA transfers. It also showed `Beyondrealism2.safetensors` and the old Q4_K_M file. The attached source ZIP had 22 fixed files, used the renamed Beyondrealism checkpoint and contained no FLUX download. The Pod was running a different manifest. The new startup log prints the full hash of the manifest it reads. This release's manifest hash is `55175854878dc9fb74e93282145941d37608152947e22b86283e49a60dd87b59`.

The new manifest contains 25 fixed files, 63,351,541,580 bytes and 82 planned ranges. With the approximately 457 MB Mila LoRA, the plan is 26 files and 84 ranges under the existing 96-connection cap. The source gate rejects the removed FLUX files and dedicated text-encode extension in the shipped graph and manifests.

Hugging Face metadata at commit `f2db94d03eccf3b133aeea3dea62388acf98e864` provided exact file sizes and SHA-256 digests. Both GGUFs returned HTTP 206 for their prefix and a separate nonzero byte range. The observed GGUF metadata contains Qwen's `qwen35` architecture and the `qwen3vl_merger` vision projector. The Prompt Manager selects the colocated projector for the saved model. [Hugging Face commit metadata](https://huggingface.co/api/models/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive/revision/f2db94d03eccf3b133aeea3dea62388acf98e864?blobs=true) · [Pinned Prompt Manager resolver](https://github.com/FranckyB/ComfyUI-Prompt-Manager/blob/68ab6683730faec2b1a8c66819e7a9fdb64baed1/py/model_manager.py#L285-L320)

The three Civitai files were matched by version, file ID, basename, exact bytes and SHA-256. Instagram returned a nonzero HTTP 206 range on both domains. Useful and SNOF require authenticated access. The package tries the same Civitai file IDs on both domains, checks byte ranges and verifies the final hash. [Useful metadata](https://civitai.com/api/v1/model-versions/3431552) · [Instagram metadata](https://civitai.com/api/v1/model-versions/3220669) · [SNOF metadata](https://civitai.com/api/v1/model-versions/3446779)

Local source validation and all 59 automated tests passed. Chromium opened, exported and reopened the updated graph. The CPU backend found all 25 fixed filename fixtures. The manual and Qwen routes passed queue validation with optional weights hidden. Depth Control, eye detail and skin texture passed their checks with fixtures restored. The archive preserves Dockerfile, GitHub Actions and pack pins byte for byte from the attached ZIP. Linux Docker CI, authenticated Civitai transfers and GPU inference remain to be verified.

## Previous builds

| Check | Result |
|---|---|
| Workflow hash and structure | PASS. The FLUX-free UserFriendly preset has 179 nodes, five subgraphs and 305 links. The remaining subgraphs and model stack are preserved. |
| Pack sources | PASS (archive identities). Verified SHA-256 for 21 pinned public archives. Local AIO pack is copied from the supplied GitHub mirror. |
| Fixed models | 28 entries have byte counts and hashes. Public HF sources were probed with a nonzero byte range. The BFL primary is gated. The pinned same-SHA-256 FLUX fallback passed anonymous range checks. Authorized Civitai downloads still depend on file access. |
| Transfer regression tests | PASS. 41 tests including private HF character selection, disjoint multipart ranges, exact-byte retry, retry and restart behavior, and same-hash fallback. |
| Release-gate tests | PASS. 9 tests covering current-run evidence, failed or stale reports, native gateway options, caught frontend diagnostics, and browser retry rules. |
| LiteGraph repair guard | PASS. Applied patch to an independent copy of the original pinned chunk and verified patched SHA-256. Confirmed duplicate application rejects the modified source. |
| Package static checks | PASS. Python compilation, four runtime copies, gzip export settings, Docker mount paths and GitHub Actions lint. |
| CPU backend classes | PASS in the Windows fixture. All required backend classes registered. |
| CPU browser | PASS (initial and fresh-context reopen, equal compiled prompts). Used authenticated Caddy, the pinned frontend, and synthetic fixtures for saved model names, missing thumbnails and the optional ControlNet input. |
| Linux amd64 build and service checks | NOT RUN. Docker was unavailable in this workspace. The final image depends on Linux browser and runtime checks. |
| Real GPU execution and timing | NOT RUN. No paid Pod launched. |

The Windows browser fixture does not exercise CUDA or use the production torch and ONNX Linux wheels. Only the shipped Linux build can verify that runtime and the checked release stage. The saved default graph still needs representative execution on an RTX 5090 and a verified private Mila download. For the optional ControlNet and batch/reference modes, supply the actual images. Synthetic browser fixtures stay in the test stage.

The historical original private SkinDetailer implementation and four AIO implementations were unavailable. The shipped providers are the specific public and independent candidates identified in the user-supplied manifest and repository. Optional SageAttention on Blackwell has no verified build in this candidate. Results on those paths require their own GPU checks.

## Transformers dependency repair

Linux run 49710615526 stopped at pip check while building the shared runtime. The initial ComfyUI install selected Transformers 5.27.1 and kernels 0.19.1. Installing the pack requirements then selected Transformers 4.57.6 and Hugging Face Hub 0.36.2. The retained kernels 0.19.1 requires Hub 1.32.0 or newer. Browser, runtime smoke and publication never ran in that attempt. [Failed Actions run](https://github.com/angoorr/BR-v3-Local-Prompting/actions/runs/49710615526)

Both Docker installs now use the same constraints for Transformers 4.57.6, Hugging Face Hub 0.36.2 and tokenizers 0.22.2, effective before the first dependency resolution. The source validator checks the order and shared constraints. The original pip failure was reproduced in an independent Python 3.12 environment. A second clean Python 3.12 environment passed pip check after each of the two constrained installs, and kernels was absent. The archive validator also rejected a negative control with the early Transformers constraint removed. These tests cover the reported resolver failure. Linux Docker and GPU validation of the corrected package remain pending.

## LayerStyle and Impact Pack import-order repair

Linux run 49740890492 passed dependency installation and launched ComfyUI and JupyterLab. LayerStyle Advance then made its bundled SAM2 visible as a top-level package, causing Impact Pack to fail its optional SAM2 import. The missing upstream FaceDetailer also prevented AiorbustDetailer schema generation. The release gate stopped before Chromium. The pinned LayerStyle helper now omits the global path append, keeping HumanPartsUltra on package-relative imports. Preflight reports missing backend schemas and explicitly requires the two upstream detector/detailer classes. [Failed Actions run](https://github.com/angoorr/BR-v3-Local-Prompting/actions/runs/49740890492)

The original error was reproduced in a fresh local ComfyUI process with LayerStyle forced to load before Impact Pack and the standalone SAM2 installation hidden from the fixture. GitHub Actions on Linux and GPU execution of the corrected package remain pending.

With the repair applied, the same forced load order returned every required backend schema and passed original import and fresh-context reopen with equal compiled prompts. The source guard rejected a second application of the patch, and all ten release-gate tests passed. The empty Impact whitelist, first-run Prompt Manager and RvTools files, temporary startup 502s and the deliberate anonymous Jupyter 403 did not cause the failure.

## RunPod FLUX Klein installation failure

The supplied deployment log showed four RawGirl INT8 ranges writing into one staging file. It downloaded in 293.9 seconds and passed final SHA-256 and format verification in 9.2 seconds. The first and only failed asset was the required FLUX.2 Klein 9B checkpoint at node #1239. The official host returned HTTP 403 to its initial range probe. Mila installed successfully with the existing credentials. A token that can read the private character repo can still lack access to the BFL repo.

The official source remains first when HF_TOKEN is set. The fallback is commit-pinned and returns the same 18,157,185,168 bytes and published SHA-256 `0975d6b77b5f510b99547d6724a208e36527df654e8f6134f59ece3f9f30da58`. Independent anonymous requests returned HTTP 206 with matching Content-Range totals at offsets 1, 4539296292, 9078592584 and 13617888876. The full digest and Safetensors validation still gate publication. The fallback gets no authorization header. The local fixture verified four concurrent and non-overlapping requests after a denied primary, official priority when accepted, and no published file if both sources fail.

[Official repository](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B) · [Official metadata](https://huggingface.co/api/models/black-forest-labs/FLUX.2-klein-9B/revision/1498bcb8aaebb230bae82c34b02ecc4087beebac?blobs=true) · [Fallback metadata](https://huggingface.co/api/models/dci05049/flux2-klein-9b/revision/dd4916078fdb40f9deca0b402df1c7ea08e6cba4?blobs=true)

The recorded RunPod result is for the earlier package. The complete revised deployment remains to be measured. Budget for the additional 18.16 GB that the failed run never transferred.

## Doubled multipart download ranges

The source revision doubles the previous default counts across this manifest. The tests prove concurrent disjoint byte coverage with four, six and eight requests, exact nonzero recovery through a throttled fallback, completion of an interrupted four-range direct stage after both the range count and stage setting change, and first-range access when the extra-range queue is blocked. The existing tests cover source denial, private character downloads, stalls, restart, corrupt content and final publication. The connector still enforces 64 connections by default. The staged layout remains keyed by the same locked file identity, size and count. A verified installed file short-circuits transfer as before.

The revised Linux image and live cold-start timings remain unverified. Compare all verified weights and both usable portals on comparable RunPod hosts. The earlier run missed the entire FLUX.2 Klein transfer and cannot serve as the full deployment baseline.

## Lean gzip image candidate

The workflow bytes, model lock, model identities, pinned runtime dependencies, browser gate, ports and container-local storage contract match the doubled-range baseline. The builder installs packages with the original two constrained resolver checks and applies the frontend fix before recording the completed venv. The published production path copies the verified four-way environment and final ComfyUI tree, excluding the intermediate dependency snapshots. The reassembled image runs pip check and the native provider checks before browser preflight. The transfer suite also checks first-payload timing for the one unfinished range on a resumed fixture.

The existing System logs and the deployed baseline registry manifest establish where time was spent. This revision's compressed size, cold image pull, native CUDA execution and full public readiness need GitHub Actions and RunPod measurements. The five-to-six-minute goal is a test budget.

## Model connection scheduler

The observed RawGirl application slot wait reached 128.35 seconds. The fixture compares the legacy FIFO and the new ordering with the same occupied slot and arrival sequence. Other fixtures cover cancelled waiters, release of unused startup capacity, 429 backoff returning the extra slot, exact-range retry, and timing a real queued connection.

- [Python asyncio condition](https://docs.python.org/3.12/library/asyncio-sync.html#asyncio.Condition) and [fair-queuing research](https://web.stanford.edu/class/ee384x/EE384X/papers/DRR.pdf) support admission and rotation.
- [aiohttp tracing](https://docs.aiohttp.org/en/stable/tracing_reference.html#connection-acquiring) provides the connector-queue signals.
- [HTTP 429](https://www.rfc-editor.org/rfc/rfc6585.html#section-4), [Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3) and [HTTP ranges](https://www.rfc-editor.org/rfc/rfc9110.html#section-14) govern cooldown and range recovery.

Linux CI and deployment timing remain external checks. No paid Pod was launched.

## Previous 96-range package

The previous fresh plan asked for 105 ranges with Mila. Two VAEs now use two ranges each, saving eight. The depth-control LoRA uses three, saving one. In the previous deployment they transferred in 8.0 seconds, 8.9 seconds and 34.2 seconds respectively. These changes preserve eight ranges for the six largest models, four for the small Qwen vision projector that took 79.1 seconds, and four for Mila. No model contents, authentication, or source priority changed.

Local checks count all 28 fixed files and exercise the current connector and scheduler with 96 simultaneous loopback requests. They also verify that a reduced per-file cap reuses a partially completed six-range layout at the next byte. Local tests cannot establish provider limits or live RunPod startup time.

## Default-route downloads and validation

The range allocation uses 29 fresh ranges for the eight fixed manual-route assets, two for Mila, 17 for the auto-prompting pair, 37 for optional refinement and detail assets and 11 for the alternate checkpoint and Depth Control. The Qwen GGUF uses 12 ranges and its projector uses five. The 96-range synthetic loopback fan-out uses the actual connector and scheduler. Dedicated transfer tests cover exact byte coverage for both Qwen layouts and exact-byte resume from a partially completed 12-range layout after lowering the cap.

The scheduling fixture holds both the manual route and vision projector open while checking that the Qwen pair and optional requests have started. It verifies that the manual milestone appears independently, that the projector is required for auto-prompt readiness, and that the later optional failure preserves both milestones.

The browser preflight parks 19 optional weight files away from their original names. The pinned backend checks all four exported outputs with filename fixtures on both the manual and Qwen inspiration routes. Enabling Depth Control rejects the image outputs while its weights are missing. CI also tests Depth Control, its eye detailer, and the FLUX and skin texture refinement routes with their fixtures restored. The workflow-specific hook rewires inactive prompt links because ComfyUI's queue check traverses connected lazy inputs. [Pinned ComfyUI implementation](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/execution.py#L1037-L1079)

The validation fixture also exposed an existing ControlNet eye detailer issue. The pinned Impact Pack enumerates the scheduler-handler registry while the pinned RES4LYF adds `beta57` to the old name lists. The build registers RES4LYF's original sigma calculation in the handler registry and validates the actual `AiorbustDetailer` schema. [Pinned RES4LYF code](https://github.com/ClownsharkBatwing/RES4LYF/blob/119679d8d8d26e6db52757e705488abb6399d7d4/res4lyf.py)

The Linux Docker build, CUDA inference and actual fresh Pod timing remain external checks.

## Qwen model discovery

GitHub Actions run 50052891406 reached the model-discovery stage and stopped at `info[cls]["input"]["required"][field]`. The pinned Prompt Manager declares `PromptGenOptions.model` in the `optional` group, and the pinned ComfyUI server serves that group under `/object_info`. V01 passed the source workflow check. V02–V08 were never reached. The evidence export/upload succeeded and the release step correctly refused the failed result. [Failed Actions run](https://github.com/angoorr/BR-v3-Local-Prompting/actions/runs/50052891406) · [Pinned Prompt Manager schema](https://github.com/FranckyB/ComfyUI-Prompt-Manager/blob/68ab6683730faec2b1a8c66819e7a9fdb64baed1/nodes/prompt_generator_options.py#L81-L88) · [Pinned ComfyUI response](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/server.py#L845-L852)

The discovery check reads both visible input groups and confirms the exact local Qwen filename is selectable. The Qwen file and projector must also exist at their manifest paths. If discovery fails, the evidence includes the manifest asset, the node and input when applicable, and a bounded reason. The release gate still blocks an incomplete result.

Local verification reproduced `KeyError('required')` against the live pinned CPU backend's response. The corrected discovery check passed for all 28 fixed filename fixtures. Chromium import and backend validation then passed for all four outputs on both the manual and auto-prompt routes with optional assets hidden. The corrected Linux Actions run passed V01–V08. [Successful Actions run](https://github.com/angoorr/BR-v3-Local-Prompting/actions/runs/50056475307)

## Continuous download queue and host extraction

The December 17 RunPod System log records 170 seconds from pull start to image completion. The last blob was downloaded at 13:28:16 UTC. The image finished at 13:30:23 UTC, a 127-second tail after the last download. Blob `ce3e1fc31e0a` downloaded at 13:28:07 and spent about 79 seconds extracting. Host CPU decompression and writing the expanded layer can both contribute. The log does not measure their individual shares.

The published Linux amd64 manifest gives `ce3e1fc31e0a` a compressed size of 1,005,842,246 bytes, with the OCI gzip media type. Its image config history identifies the layer as the residual `COPY /opt/venv/ /opt/venv/` step. This points to the residual Python runtime as the first place to profile for removable bytes or redundant files. BuildKit supports zstd and inherited gzip layer reuse through `force-compression=false`. AWS measured faster startup on Fargate. RunPod compatibility and speed for the leased host remain unverified. This update retains the compatible gzip publication path and its cacheable inherited blobs. [Docker BuildKit exporters](https://docs.docker.com/build/exporters/) · [AWS zstd results](https://aws.amazon.com/blogs/containers/reducing-aws-fargate-startup-times-with-zstd-compressed-container-images/)

The Container log shows an HTTP 401 during Mila's identity lookup and no character transfer. FLUX's official source returned a separate 401, then its same-hash public fallback completed. RawGirl and both Qwen files also verified. The private character requires a working read token for its own repository.

The previous installer waited until 13:34:00 UTC to start three lower-priority large files, about 214 seconds after startup. The new queue submits every enabled file immediately. The local tests show Beyondrealism2 ahead of Depth Control in a saturated queue, optional work starting before the default and Qwen jobs finish, and admission of 96 simultaneous requests. The 59-test suite passed. Fresh RunPod timing remains unmeasured.

## UserFriendly raw iPhone preset

The authenticated local Chromium replay opened the preset, reopened its export in a fresh browser context, and produced the same API graph. With 19 optional filename fixtures hidden, the pinned CPU backend accepted all four outputs on the manual and Qwen inspiration routes. It rejected the Depth Control image outputs while the relevant weights were hidden. With the fixtures restored, Depth Control, its eye detailer, and the FLUX plus skin texture route validated. All six subgraphs, links and LoRA settings match the EASY source. The saved CRT node width matches the pinned extension's 650 px live width. Linux publishing and GPU image generation remain unverified.

## SchmusRealism Flyaways

Public Civitai version metadata identifies file 3356094 as the 48,236,568-byte SchmusRealism Flyaways Safetensors and publishes the SHA-256 in the model lock. The anonymous download probe redirected to sign-in. The package uses the existing `CIVITAI_TOKEN` bearer authentication and validates byte ranges and the final hash. Authenticated Civitai transfer and visual output remain unverified. Flyaways uses one range alongside Mila. Depth Anything drops from four ranges to three, preserving the 96-connection plan. [Exact Civitai metadata](https://civitai.com/api/v1/model-versions/3455266) · [Civitai authentication](https://github.com/civitai/civitai-developer-docs/blob/main/site/guide/authentication.md)

## FLUX pass removal and checkpoint filename update

The ZIP diff against the supplied package verifies that all unaffected nodes, five retained subgraphs, retained fixed weight identities, and the Docker and GitHub Actions files are preserved. The seven removed FLUX assets total 28,003,527,858 bytes. The former pre-FLUX image now supplies the same skin texture and final post-processing inputs, including the retained before/after skin preview.

The new filename `beyondrealismnsfwkrea2.safetensors` resolves to the same 12,820,119,020-byte SHA-256 as the previous checkpoint. A range probe returned HTTP 206 for the Safetensors prefix and header, which report `F8_E4M3` tensors. Node 1199 retains its former loader settings and has the new name in both saved widget representations. The model manifest keeps the 96-connection ceiling and now plans 73 fresh ranges with Mila. [Hugging Face repository metadata](https://huggingface.co/api/models/dci05049/krea2/revision/62475043ab2225e968e4c5f1f58a279102cd0302?blobs=true)

The 59 local tests passed. The patched Chromium fixture opened, exported and reopened the FLUX-free workflow. The backend discovered all 22 fixed filenames and accepted all four outputs with manual and Qwen prompting while optional files were hidden. With the fixtures restored, the Depth Control branch selected the renamed checkpoint and passed validation, along with the retained eye detailer and skin texture options. Linux CI and real GPU rendering remain unverified.

## Source validation with a stale Git attribute

Run 50083500391 checked out commit `19013ddaba3783a112ed906b53f3b1709fb54c7e`. Its root `.gitattributes` had the old `workflows/Original.json -text` entry. The committed UserFriendly JSON had the expected SHA-256. A local clone reproduced the old assertion using the committed file bytes, then passed with the corrected validator and the old attribute entry. Converting the JSON to CRLF still triggered a named SHA-256 failure. The package retains the current attribute rule to prevent Git line-ending conversion in normal checkouts. [Failed Actions run](https://github.com/angoorr/BR-v3-Local-Prompting/actions/runs/50083500391) · [GitHub upload behavior](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)
