# Validation record

| Check | Result |
|---|---|
| Workflow hash and structure | PASS. Exact input bytes match. 176 nodes, six subgraphs and 337 links. |
| Pack sources | PASS (archive identities). Verified SHA-256 for 21 pinned public archives. Local AIO pack is copied from the supplied GitHub mirror. |
| Fixed models | 28 entries have byte counts and hashes. Public HF sources were probed with a nonzero byte range. Gated FLUX and authorized Civitai downloads still require live credentials. |
| Transfer regression tests | PASS. 27 tests including private HF character selection, disjoint multipart ranges, exact-byte retry, retry and restart behavior, and same-hash fallback. |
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
