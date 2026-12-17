# Validation record

| Check | Result |
|---|---|
| Workflow hash and structure | PASS. Exact input bytes match. 176 nodes, six subgraphs and 337 links. |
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

The current package uses 59 fresh ranges for the 17 fixed manual-route assets, two for Mila, 17 for the auto-prompting pair, six for independent small optional files and 12 for deferred large optional files. The Qwen GGUF uses 12 ranges and its projector uses five. The 96-range synthetic loopback fan-out uses the actual connector and scheduler. Dedicated transfer tests cover exact byte coverage for both Qwen layouts and exact-byte resume from a partially completed 12-range layout after lowering the cap. The four runtime partitions retain their original structure.

The scheduling fixture holds both the manual route and vision projector open while checking that the Qwen pair has started and the large optional requests are deferred. It verifies that the manual milestone appears independently, that the projector is required for auto-prompt readiness, and that the later optional failure preserves both milestones.

The browser preflight parks the nine optional weight files away from their original names. The pinned backend validates all four exported outputs with filename fixtures on both the manual and Qwen inspiration routes. Enabling Depth Control rejects the image outputs while its weights are missing. CI also verifies the Depth Control and ControlNet eye detailer routes with their fixtures restored. The workflow-specific hook rewires inactive prompt links because ComfyUI's queue check traverses connected lazy inputs. The selected inputs and saved JSON stay intact. [Pinned ComfyUI implementation](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/execution.py#L1037-L1079)

The validation fixture also exposed an existing ControlNet eye detailer issue. The pinned Impact Pack enumerates the scheduler-handler registry while the pinned RES4LYF adds `beta57` to the old name lists. The build registers RES4LYF's original sigma calculation in the handler registry and validates the actual `AiorbustDetailer` schema. [Pinned RES4LYF code](https://github.com/ClownsharkBatwing/RES4LYF/blob/119679d8d8d26e6db52757e705488abb6399d7d4/res4lyf.py)

The Linux Docker build, CUDA inference and actual fresh Pod timing remain external checks.

## Qwen model discovery

GitHub Actions run 50052891406 reached the model-discovery stage and stopped at `info[cls]["input"]["required"][field]`. The pinned Prompt Manager declares `PromptGenOptions.model` in the `optional` group, and the pinned ComfyUI server serves that group under `/object_info`. V01 passed the source workflow check. V02–V08 were never reached. The evidence export/upload succeeded and the release step correctly refused the failed result. [Failed Actions run](https://github.com/angoorr/BR-v3-Local-Prompting/actions/runs/50052891406) · [Pinned Prompt Manager schema](https://github.com/FranckyB/ComfyUI-Prompt-Manager/blob/68ab6683730faec2b1a8c66819e7a9fdb64baed1/nodes/prompt_generator_options.py#L81-L88) · [Pinned ComfyUI response](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/server.py#L845-L852)

The discovery check reads both visible input groups and confirms the exact local Qwen filename is selectable. The Qwen file and projector must also exist at their manifest paths. If discovery fails, the evidence includes the manifest asset, the node and input when applicable, and a bounded reason. The release gate still blocks an incomplete result.

Local verification reproduced `KeyError('required')` against the live pinned CPU backend's response. The corrected discovery check passed for all 28 fixed filename fixtures. Chromium import and backend validation then passed for all four outputs on both the manual and auto-prompt routes with deferred assets hidden. The 59-test suite passed. The corrected Linux Actions run remains unverified.
