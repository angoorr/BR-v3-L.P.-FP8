# Beyond Reality V3 Local Qwen for RunPod

This source package builds a Linux AMD64 GPU Pod image. Its only workflow is `workflows/Original.json`, which is byte-identical to `Beyond_Reality_V3_Local_Qwen.json` inside the supplied CLEAN ZIP. SHA-256 is `f78dd43079f305e0e21febb1f5367dc2c3eaed54b87dababd0f39913e316899f`. The graph contains 176 nodes, six subgraphs and 337 links. The three excluded LoRAs are absent from the workflow and manifest.

Node #17 already selects `mila-volkov.safetensors`. This template installs that exact basename directly under `models/loras/` so the preserved row can resolve it. Set the private URL and token below. Other optional character filenames follow the normal character subfolder layout. The author-supplied prompt trigger remains blank in #1289. Supply your exact training trigger when using the character. The workflow includes its prompting placeholder. The separate author ControlNet input `ComfyUI_00892_.jpg` was absent from the ZIP. Upload your chosen image and select it in node #110 before enabling that route. Set your own files for batch mode.

## Build and deploy

1. Commit the extracted files to the root of your GitHub repository, including `.github/workflows/build.yml`, `.gitattributes` and `.dockerignore`.
2. Open **BeyondReality image validation** in GitHub Actions. A push validates the candidate. To publish after validation, use **Run workflow** with **publish_candidate**. Use the full digest from the published-image artifact. The browser and runtime evidence gates block publication when a mandatory check fails.
3. Use the settings below. For a private GHCR image add Registry Auth with a package-read credential for the image. Run the first paid test only after the Linux job passes. Run a reduced-resolution test on the default route before the full saved 1600×2784 graph, then verify the optional paths.
4. Watch **System** for image pulls/extraction, then **Container** for transfer, hashing and local readiness. Open both public portals and verify an output before treating this image as ready for production.

| RunPod setting | Value |
|---|---|
| Type | GPU Pod |
| GPU | RTX 5090 32 GB, CUDA 13-compatible host with NVIDIA R580 or newer and at least 64 GB host RAM recommended |
| Container image | `ghcr.io/OWNER/krea2-beyondreality@sha256:…` from the Actions artifact |
| Container disk | **160 GB** |
| Pod volume | **0 GB** |
| Network volume | None |
| HTTP ports | **8188** ComfyUI, **8888** JupyterLab |
| Container start command | Leave blank |
| TCP and UDP | Leave blank |
| `COMFYUI_PASSWORD` | RunPod secret for ComfyUI. Username is `admin`. |
| `JUPYTER_PASSWORD` | A separate RunPod secret. Use its value for the Jupyter token. |
| `CIVITAI_TOKEN` | RunPod secret with access to the requested files. RawGirl primary use and TextFusion access require it. |
| `HF_TOKEN` | RunPod secret with read access to the private Mila repository when enabled. Access to the linked BFL repository is needed for the official FLUX source. The verified public fallback does not receive the token. |
| `CHARACTER_LORA_URL` | `https://huggingface.co/angoorr/character-loras/resolve/main/mila-volkov.safetensors` |
| `CHARACTER_LORA_FILENAME` / `CHARACTER_LORA_SHA256` | Leave blank. The installer resolves private metadata for the exact committed file. |
| `MODEL_DOWNLOAD_WORKERS` | Leave blank to give every active download in a phase a worker. |
| `MODEL_STREAMS_PER_LARGE_FILE` | Leave blank for the per-file plan. Optional integer cap from 1 to 12. Existing staged downloads finish with their original range layout. |
| `MODEL_MULTIPART_STAGE` | Leave blank for direct staging on large files. |
| `MODEL_MAX_CONNECTIONS` / `MODEL_MAX_CONNECTIONS_PER_ORIGIN` | Leave both blank for a 96-connection global and per-origin budget. Remove any lower overrides or set both to 96 for the full plan. Extra ranges queue under a lower cap. |
| `MODEL_TRANSFER_TIMEOUT` | Optional. Defaults to 3600 seconds. |
| `COMFYUI_PUBLIC` | Leave blank for the protected gateway. |

[NVIDIA CUDA driver compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/latest/minor-version-compatibility.html) · [BFL model license and access](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B)

## FLUX Klein access troubleshooting

Mila's private repo and the BFL repo grant access separately. If the official FLUX source reports HTTP 401 or 403, sign in to Hugging Face, accept the terms on the BFL model page, and verify the account that owns `HF_TOKEN` can access it. For a fine-grained token, grant access to the gated model as well as read access to Mila if you use the character. The same SHA-256 fallback is automatic. If both sources are unavailable, the workflow remains incomplete and the interfaces stay up for diagnosis. [Gated model access](https://huggingface.co/docs/hub/models-gated) · [Token scopes](https://huggingface.co/docs/hub/security-tokens)

## Lean gzip candidate and comparison

The build assembles the full, constrained Python environment in an intermediate stage, then ships its final files in the four runtime partitions. The production image does not carry separate snapshots from the core and custom-pack dependency installs. The layer layout and SHA-256 inventory are checked after the four copies, followed by pip check and the native provider smoke tests. System packages used by GPU compilation or node tools are retained. The pinned llama.cpp CUDA bundle stays intact for this first candidate. Production still uses gzip level 9 and stages models on the container disk.

Use the updated build.yml to get the per-layer size report. In the original image repository you may set GitHub Actions variable BASELINE_IMAGE to `ghcr.io/angoorr/krea2-beyondreality@sha256:1ffddef8de755a63cc0c4d10fc7b83824a4994f85ed7ad04cbc2dddd365da43a`. The publish step reports the largest candidate layers and compares total compressed bytes and shared blobs. An optional Docker Hub mirror uses the existing digest-preserving mirror settings. Benchmark it separately with the same digest so the image build is held constant.

On a cold host, record the Deploy click, last blob received, image pull complete, container start, latest verified model, both public URLs usable and TEMPLATE READY. For the largest files the Container log reports elapsed time waiting for an extra-range slot and from admission to the first payload byte, including connector wait. Compare a full run with all 29 configured files and Mila's private access working. A successful build and synthetic browser fixtures establish package compatibility up to those checks. CUDA inference and the five-to-six-minute cold-start timing require a live run. The successful control recorded 3m 53s pull/extraction and 3m 50s from entrypoint to local TEMPLATE READY.

## Model connection scheduling

The global and per-origin ceilings default to 96 connections. RawGirl INT8, FLUX Klein, both text encoders, and the Qwen auto-prompting pair have priority for extra range slots at startup. The other default-route files and Mila start in the same phase. Small optional files share that phase as workers become available. The alternate checkpoint and depth weights wait for both the default-route and auto-prompting transfer jobs to finish.

| Download order | Fixed files | Fresh ranges |
| --- | --- | ---: |
| Default workflow | RawGirl INT8, Krea and FLUX text encoders, Wan and FLUX VAEs, FLUX Klein, enabled styles, SAM3.1, skin texture and upscale assets | 59, plus 2 for Mila |
| Auto prompting, same first phase | Qwen3.6-27B GGUF and its vision projector | 12 + 5 |
| Small optional files | Eyeful, ONNX, VitMatte files and SAM1 | 6 |
| Deferred optional files | Beyondrealism2, Depth Anything weights and depth LoRA | 12 |

**DEFAULT WORKFLOW READY** means you can queue the saved workflow with manual prompting. The milestone requires authenticated JupyterLab, a registered ComfyUI graph and the exact `mila-volkov.safetensors` selection. **AUTO PROMPT MODELS READY** means ComfyUI sees the verified local Qwen and the vision projector is installed. Once both milestones appear, turn on **01 · Auto prompting**. Use the inspiration image controls for vision prompts. FLUX refinement and skin texture start enabled. Wait for **TEMPLATE READY** before using the deferred branches. Select a valid input image before enabling Depth Control.

The pinned ComfyUI queue validator follows connected inputs even when they will be evaluated lazily. For this workflow ID, a prompt hook limits validation to each audited static switch's selected branch. If you enable Depth Control, its model loaders still have to pass normal validation. The saved workflow JSON is preserved byte for byte. [Pinned ComfyUI validator](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/execution.py#L1037-L1079)

HTTP 429 and 503 release the request and its extra-range slot before backoff. A shared Retry-After cooldown applies to the responding endpoint, including CDN redirects. Transfers preserve the next unwritten byte. The character check starts with the other model tasks. The workflow still requires its selected character before readiness.

Large-file diagnostics report application slot wait, connector queue wait and admitted-to-first-byte elapsed time. Connector queue wait is included in admitted-to-first-byte time. Those timings describe the attempt that first received data.

## Weight manifest and startup budget

All 28 fixed assets are hash-locked. RawGirl, SkinDetails and Real 3D use the exact Civitai file IDs first and HF only after verified size and SHA-256 equality. TextFusion uses the supplied Civitai file ID and requires authorized access. The secondary TextFusion archive URL was not promoted because its file identity has not been established. FLUX Klein #1239 prefers the official gated repository when HF_TOKEN is present. The fallback has the same published SHA-256 and size as the original checkpoint. Both sources must pass range validation, and the finished checkpoint must pass the existing full-file SHA-256 and format checks. Beyondrealism2, the other listed LoRAs, and the auxiliary models use commit-pinned Hugging Face links where supplied. The full paths, source URLs and hashes are in `manifest/assets.lock.json`.

The image keeps the four-way PyTorch filesystem partition and publishes gzip level 9 with inherited compression preserved. RunPod controls host-level layer extraction. The downloader starts concurrently with both UIs, uses size tiers and the manifest's per-file range caps and logs cumulative bytes and interval MB/s every five seconds. Its default slow threshold is 2 MB/s per active connection averaged over 25 seconds, with bounded retry at the next unwritten byte. Orphaned pieces stay staged through retries, files are published atomically only after verification, and one failed model keeps the ready marker false while healthy services stay available.

Fresh transfers use **94 ranges across 28 fixed files**, plus **two for the 457 MB Mila LoRA**, for **96 total**. The seven added ranges go to the Qwen model and projector. The GGUF rises from six to twelve, and the projector rises from four to five. RawGirl, FLUX Klein and both text encoders have eight ranges each. The two VAEs have three each. The alternate checkpoint, depth preprocessor and depth LoRA use six, four and two, respectively.

The 17 manual-route files total **55.023 GB**, or about **55.480 GB** with Mila. The two auto-prompt files add **20.335 GB** to the first phase. Optional assets total **15.572 GB**. These figures describe model payloads. Cold-start time also includes host image preparation, file verification and web readiness.

The totals describe fresh transfer geometry. A lower environment cap, a still-pending source probe, a cooldown, or a resumed download using its earlier range layout can change how many requests are active at a given moment. The installer preserves the old layout during resume and keeps the actual socket budget enforced. Every range checks HTTP 206 and the exact Content-Range, and the whole file passes SHA-256 and format verification before publication.

The fixed download totals **90.930 GB**. With a 457 MB Mila file, budget **91.387 GB** of resident model bytes. Temporary additional assembly space is about **8.07 GB** for eligible smaller multipart files with direct staging enabled, plus up to **0.457 GB** for Mila. Add 25 GB for expanded image/layers and 25 GB for outputs and working margin. That gives **149.0 GB** without Mila and **149.9 GB** with her. Use 160 GB and confirm actual device usage in the first run.

If image pull, verification and browser readiness consume 3 minutes, the remaining 420 seconds need roughly **218 MB/s aggregate** to finish within ten minutes. That is a budget calculation. The current download and placement rates on a new RunPod host still need measurement.

| Asset destination under models/ | Nodes | Size GB | Source |
|---|---|---:|---|
| `diffusion_models/rawgirlKrea2INT8_v10.safetensors` | #1190, #1236 | 13.4919 | [Primary](https://civitai.red/api/download/models/3285012?fileId=3169481) · [Verified alternative](https://huggingface.co/dci05049/krea2/resolve/62475043ab2225e968e4c5f1f58a279102cd0302/RawGirlKrea2_v10_int8_convrot.safetensors) |
| `diffusion_models/Beyondrealism2.safetensors` | #1199 | 12.8201 | [Primary](https://huggingface.co/dci05049/krea2/resolve/62475043ab2225e968e4c5f1f58a279102cd0302/Beyondrealism2.safetensors) |
| `text_encoders/qwen3vl_4b_bf16.safetensors` | #3, #1200 | 8.8757 | [Primary](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/text_encoders/qwen3vl_4b_bf16.safetensors) |
| `vae/wan_2.1_vae.safetensors` | #2, #1201 | 0.2538 | [Primary](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/d6258323e18f14c60d37899da97ca555f3118259/split_files/vae/wan_2.1_vae.safetensors) |
| `diffusion_models/flux-2-klein-9b.safetensors` | #1239 | 18.1572 | [Primary](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B/resolve/1498bcb8aaebb230bae82c34b02ecc4087beebac/flux-2-klein-9b.safetensors) · [Verified alternative](https://huggingface.co/dci05049/flux2-klein-9b/resolve/dd4916078fdb40f9deca0b402df1c7ea08e6cba4/flux-2-klein-9b.safetensors) |
| `text_encoders/qwen_3_8b_fp8mixed.safetensors` | #1240 | 8.6648 | [Primary](https://huggingface.co/Comfy-Org/Flux-2-Klein-9B/resolve/1138ce884c8e977cdacacbe779784fec4426bb3f/split_files/text_encoders/qwen_3_8b_fp8mixed.safetensors) |
| `vae/flux2-vae.safetensors` | #1241 | 0.3362 | [Primary](https://huggingface.co/Comfy-Org/flux2-dev/resolve/9630c1b4b6e690497ae0c19bb6b1b35d4ebedcb7/split_files/vae/flux2-vae.safetensors) |
| `gguf/Qwen3.6-27B-Q4_K_M.gguf` | #1292 | 19.4037 | [Primary](https://huggingface.co/ggml-org/Qwen3.6-27B-GGUF/resolve/2a220fd65bf206d69f087f315309b5e031892227/Qwen3.6-27B-Q4_K_M.gguf) |
| `gguf/mmproj-Qwen3.6-27B-BF16.gguf` | #1292 | 0.9311 | [Primary](https://huggingface.co/ggml-org/Qwen3.6-27B-GGUF/resolve/2a220fd65bf206d69f087f315309b5e031892227/mmproj-Qwen3.6-27B-BF16.gguf) |
| `loras/skindetails_krea2_loraholic.safetensors` | #17 | 0.0072 | [Primary](https://civitai.red/api/download/models/3097834?fileId=2977474) · [Verified alternative](https://huggingface.co/torestinbar/krea2-resources/resolve/294e6cd4efac2129f0691cfbd7dcf5d24845f371/loras/civitai-3097834-9c8537c435fa-skindetails_krea2_loraholic.safetensors) |
| `loras/real_3d_krea2_loraholic.safetensors` | #17 | 0.0072 | [Primary](https://civitai.red/api/download/models/3066073?fileId=2944732) · [Verified alternative](https://huggingface.co/torestinbar/krea2-resources/resolve/fe7dcddea5950ae89536c252db98306670ada782/loras/civitai-3066073-796e646d078e-real_3d_krea2_loraholic.safetensors) |
| `loras/Krea2_TextFusion_Refusal_Reduction.safetensors` | #17 | 2.6037 | [Primary](https://civitai.com/api/download/models/3416242?fileId=3309270) |
| `loras/candid_krea2_loraholic.safetensors` | #17 | 0.0143 | [Primary](https://huggingface.co/p3cyc/KREA2/resolve/1c05f9156ffd6819ec01d26c56f62ab27dea88c9/candid_krea2_loraholic.safetensors) |
| `loras/f2k_9B_lcs_consist_20260415 (1).safetensors` | #1251 | 0.3482 | [Primary](https://huggingface.co/lrzjason/Consistance_Edit_Lora/resolve/825b73f9952186f807acb44f05dec4ec5044f394/f2k_9B_lcs_consist_20260415.safetensors) |
| `loras/Samsung_fluxklein9b.safetensors` | #1251 | 0.0829 | [Primary](https://huggingface.co/Danrisi/Samsung_FluxKlein_9b/resolve/39b2d2af9848335637b91bc5d948945cf0131c8a/Samsung_fluxklein9b.safetensors) |
| `loras/Klein_realistic_I2I.safetensors` | #1251 | 0.3314 | [Primary](https://huggingface.co/dci05049/spicy-sdxl/resolve/9093d8a1cc4d6c4b91c20548d30a8b82227d2190/Klein_realistic_I2I.safetensors) |
| `loras/HighResolution9B.safetensors` | #1251 | 0.0829 | [Primary](https://huggingface.co/andrewwe/klein9bl/resolve/638a47b811269a90de2b3101c7e03404e4d02263/HighResolution9B.safetensors) |
| `loras/depth-control-lora.safetensors` | #114 | 0.8620 | [Primary](https://huggingface.co/Patil/Krea-2-depth-controlnet/resolve/21889413aa7282a6e78bd510247cceccad034b24/depth-control-lora.safetensors) |
| `ultralytics/bbox/Eyeful_v2-Paired.pt` | #1044, #1220 | 0.0226 | [Primary](https://huggingface.co/Bryan32/Adetailer/resolve/1a9f1bd1323441cbbcd31b45cac06497c29f72ff/Eyeful_v2-Paired.pt) |
| `upscale_models/1xSkinContrast-High-SuperUltraCompact.pth` | #1253 | 0.0002 | [Primary](https://huggingface.co/notkenski/upscalers/resolve/b7da2e9be0d6ebb304e12ac3995c4606a5f71ea4/1xSkinContrast-High-SuperUltraCompact.pth) |
| `checkpoints/sam3.1_multiplex_fp16.safetensors` | #1253 | 1.7455 | [Primary](https://huggingface.co/Comfy-Org/sam3.1/resolve/7bb8374780a725b4353ed31f3a9395c9742b5621/checkpoints/sam3.1_multiplex_fp16.safetensors) |
| `upscale_models/1x-ITF-SkinDiffDetail-Lite-v1.pth` | #1232 | 0.0201 | [Primary](https://huggingface.co/timothy692/1x-ITF-SkinDiffDetail-Lite-v1/resolve/c5b4f4c21c62eb0819c9e3fd0f2ea15c343c3754/1x-ITF-SkinDiffDetail-Lite-v1.pth) |
| `depth/depth-anything/Depth-Anything-V2-Large/depth_anything_v2_vitl.pth` | #111 | 1.3414 | [Primary](https://huggingface.co/depth-anything/Depth-Anything-V2-Large/resolve/cbbb86a30ce19b5684b7a05155dc7e6cbc7685b9/depth_anything_v2_vitl.pth) |
| `onnx/human-parts/deeplabv3p-resnet50-human.onnx` | #1157, #1207 | 0.0472 | [Primary](https://huggingface.co/chflame163/ComfyUI_LayerStyle/resolve/3970534ae47498b974449ecec18321046aec077b/ComfyUI/models/onnx/human-parts/deeplabv3p-resnet50-human.onnx) |
| `vitmatte/model.safetensors` | #1157, #1207 | 0.1033 | [Primary](https://huggingface.co/hustvl/vitmatte-small-composition-1k/resolve/6a58ad7646403c1df626fbd746900aec7361ea1d/model.safetensors) |
| `vitmatte/config.json` | #1157, #1207 | 0.0000 | [Primary](https://huggingface.co/hustvl/vitmatte-small-composition-1k/resolve/6a58ad7646403c1df626fbd746900aec7361ea1d/config.json) |
| `vitmatte/preprocessor_config.json` | #1157, #1207 | 0.0000 | [Primary](https://huggingface.co/hustvl/vitmatte-small-composition-1k/resolve/6a58ad7646403c1df626fbd746900aec7361ea1d/preprocessor_config.json) |
| `sams/sam_vit_b_01ec64.pth` | #1029, #1216 | 0.3750 | [Primary](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth) · [Verified alternative](https://huggingface.co/segments-arnaud/sam_vit_b/resolve/f38484d6934e5d2b555b1685d22d676236455685/sam_vit_b_01ec64.pth) |

## Package decisions and runtime checks

The linked local GitHub pack is vendored at the revision in `manifest/local-node-source.json`. It includes the vendor's independent AIO compatibility adapters for the missing SPEED, detailer and saver implementations. These adapters and the public SkinDetailer 1.5.0 provider can render differently from the historical private implementations.

The pinned SkinDetailer resolver maps only the old SkinContrast label to its exact local weight, preserving the JSON and avoiding the provider's current ClearReality default. The public provider's additional settings are its own defaults. The pinned LayerStyle Advance code supplies HumanPartsUltra and uses the locked ONNX file plus all three VITMatte files. The template keeps one OpenCV contrib and one ONNX Runtime provider, checks guided filtering and keeps the genuine required dependency imports. RES4LYF supplies the saved beta57 scheduler. Local prompting uses the pinned llama.cpp binary distribution, the Qwen GGUF and its mmproj in the same folder. Its GPU inference path must be checked separately from editor discovery.

The historical KJNodes SageAttention path is optional in the saved routing. Compatible Blackwell SageAttention execution has not been verified for that optional route. The default route uses the saved Comfy Kitchen attention backend. Historical alternate INT8, exact private SkinDetailer behavior, optional SageAttention and GPU semantics need real inference tests. Use the evidence table for what passed locally.

### Prior failure checks

| Incident | Gate in this package |
|---|---|
| RP-01, RP-02, RP-03 | Disposable post-onboarding profile, browser diagnostics and narrow canceled-request handling, genuine Caddy browser auth and WebSocket, checked publication. |
| RP-04, RP-05 | Independent service and workflow status, required backend registry and model discovery, authenticated readiness, release digest. |
| RP-06, RP-07 | Authorized Civitai first, same-digest mirrors, exact HTTP range recovery, progress and finalization, four runtime copies and platform manifest reporting. |
| KOO-01, RL-01 | Named import/native checks, one OpenCV and ONNX provider. This Impact Pack pin declares SAM1 and does not require the separately failing SAM2 Git requirement. |
| AYO-01, AYO-02 | Version/hash-guarded LiteGraph repair, authenticated served-asset digest, real export reopen, sanitized frontend exception evidence. The graph has no Impact PreviewBridge placeholder. |
| Historical service failures | Jupyter secret adapter, independently running gateways and installer, credentials excluded from app child processes, positive/negative HTTP checks in CI. |

See `VALIDATION.md` for observed results and pending checks.
