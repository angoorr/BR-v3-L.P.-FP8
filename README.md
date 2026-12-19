# Beyond Reality V3 Local Qwen for RunPod

## Instagram JPEG preset

Both generation routes start on the same fixed batch-one canvas at 1088 × 1440. This keeps the existing 32-pixel grid. After any enabled effects, the export node center-crops and fits the image to exactly 1080 × 1440 for the final comparison and the JPEG saver. The default canvas only loses four pixels from each side. This is Instagram's supported 3:4 feed resolution. The JPEG saver keeps quality 100 and omits metadata. The CRT model upscale is wired OFF in the preset. The old size selectors remain on the canvas but are disconnected and disabled. [Instagram photo resolution](https://srt.facebook.com/help/instagram/1631821640426723/)

The default canvas has 1.57 million pixels, versus 4.45 million at the former 1600 × 2784 setting. The smaller canvas reduces the pixels processed by diffusion and the VAE. Actual time savings vary with GPU, model residency and enabled effects.

## Two-pass RawGirl preset

Switch 24 starts OFF. The clean route uses RawGirl V2 FP8, Mila at 1.0, standard ComfyUI attention and the native KSampler with 12 Euler/beta steps, CFG 1 and denoise 1. Switch 24 ON restores the two complete ClownShark passes. The first uses Mila and Smartphone Slider. The second uses Mila and the first pass's denoised latent. Compare with a fixed manual prompt and the shared saved seed. [Checkpoint release](https://civarchive.com/models/2898370?modelVersionId=3338923) · [ComfyUI sampler source](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/nodes.py)

Color Correct is the last effect when **23 Master post effects** is ON. It starts at saturation -15. Temperature, hue, brightness and contrast stay at zero, with gamma at 1. Lower saturation to -20 for a stronger effect. Turning 23 OFF bypasses the entire final-effects chain, including Color Correct. The base preview remains before the effects. The final JPEG and final comparison image use the corrected result when 23 is ON.

The image build installs the pinned EllangoK post-processing pack and only registers its `ColorCorrect` class. This avoids bringing the pack's other node names into the existing graph. The provider uses the already-installed OpenCV, Pillow, NumPy and Torch stack. [Color Correct implementation](https://github.com/EllangoK/ComfyUI-post-processing-nodes/blob/c49a05254795403648f2c1774b6f5ea39f96e7d5/post_processing/color_correct.py) · [Reference preset](https://civarchive.com/models/2796343/elusarcas-krea-2-smartphone-photography-slider-lora?modelVersionId=3151907) · [Linked sampling setup archive](https://api.pullpush.io/reddit/search/submission/?ids=1v2ns63)

This source package builds a Linux AMD64 GPU Pod image and ships `Beyond_Reality_V3_Local_Qwen_UserFriendly.json` from the EASY project with raw iPhone defaults. Open **START HERE** and use the numbered control panel. The **Switch guide** just to its left explains each setting. The main RawGirl Krea2 route uses RawGirl V2 FP8 and Mila. Switch 24 enables the Smartphone Slider preset. Flyaways and the extra styling LoRAs start OFF. Camera look (20) and ISO 200 grain (21) start OFF. The master gate (23) starts ON for Color Correct. Extra skin texture, face and eye detailers, FameGrid, Realism Injector, CRT, MoreJPEG and Depth Control start disabled. The graph contains 188 nodes, four subgraphs and 311 links. Both ClownsharKSampler passes use the main checkpoint. The selected Krea2 image feeds the existing skin texture and post-processing route.

Node #17 selects `mila-volkov.safetensors` at 1.0 and `krea-smartphone-photo-slider.safetensors` at 1.5. Node #1370 selects Mila at 1.0. Set the private URL and token below to install that exact basename into `models/loras/`. Enter your exact training trigger in #1289. Both single-image inputs start with the included placeholder. Replace photo A for Qwen vision and photo B in #110 for Depth Control. Set your own files for batch mode.

## Build and deploy

1. Commit the extracted files to the root of your GitHub repository. Update the existing `.github/workflows/build.yml`, `Dockerfile`, `ci/` and `scripts/` files from this ZIP.

   Commit the root `.dockerignore` and `.gitattributes` from this ZIP. The source check rejects the blank ignore file seen in the prior deployment, and Git keeps the ignore file on LF for a stable runtime key. It protects the workflow from line-ending normalization. The source validation checks the workflow file's actual SHA-256 against the expected digest and audit manifest, so equivalent Git rules and byte-identical web uploads pass.
2. Open **BeyondReality image validation** in GitHub Actions. A push validates the candidate. To publish after validation, use **Run workflow** with **publish_candidate**. Copy the full image reference from `image-reference-amd64.txt` in `beyondreality-published-image-<commit-sha>` into RunPod. The new Container log prints `Model manifest SHA-256` with 29 fixed files (30 enabled with Mila). The browser and runtime evidence gates block publication when a mandatory check fails.
3. Use the settings below. For a private GHCR image add Registry Auth with a package-read credential for the image. Run the first paid test only after the Linux job passes. Test the saved Instagram preset on the default route before trying the optional paths.
4. Watch **System** for image pulls/extraction, then **Container** for transfer, hashing and local readiness. Open both public portals and verify an output before treating this image as ready for production.

The first publishing run for a new runtime builds a reusable image in the same GHCR package under `runtime-zstd10-<input-hash>`. Later runs resolve that tag once and use the resulting immutable digest for browser evidence and publishing. A normal validation-only run can build the runtime locally when the tag is absent. Keep the runtime tags in GHCR while releases rely on them for build reuse.

The publish step verifies all layer media types are OCI zstd, the seven inherited CUDA layers have unchanged uncompressed hashes, and the finished image has exactly six additional layers. It verifies the pinned runtime's ordered digests and sizes, then pulls and smoke-tests the exact zstd candidate in the Linux runner before promotion. Use `image-reference-amd64.txt` for RunPod. The report `runtime-layer-reuse.json` records the layer counts and compressed sizes. The changed payload layout requires one new runtime build. Future workflow edits keep its runtime key and blob digests. The first zstd pull replaces the gzip cache for these layers. Later workflow updates reuse the pinned zstd layers on hosts that already have them. Keep the previous gzip digest available until zstd has been verified on the RunPod host type you use. [Docker layer reuse](https://docs.docker.com/learn/content/how-image-layers-and-the-build-cache-work/) · [Docker zstd pull support](https://docs.docker.com/engine/release-notes/23.0/)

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
| `CIVITAI_TOKEN` | RunPod secret with access to the requested files. Use it for RawGirl's primary source, TextFusion, Flyaways, Useful, SNOF, Smartphone Slider and Detailed Emotions. Instagram also works with the same token. |
| `HF_TOKEN` | RunPod secret with read access to the private Mila repository when enabled. |
| `CHARACTER_LORA_URL` | `https://huggingface.co/angoorr/character-loras/resolve/main/mila-volkov.safetensors` |
| `CHARACTER_LORA_FILENAME` / `CHARACTER_LORA_SHA256` | Leave blank. The installer resolves private metadata for the exact committed file. |
| `MODEL_DOWNLOAD_WORKERS` | Leave blank to give every enabled model a worker. |
| `MODEL_STREAMS_PER_LARGE_FILE` | Leave blank for the per-file plan. Optional integer cap from 1 to 12. Existing staged downloads finish with their original range layout. |
| `MODEL_MULTIPART_STAGE` | Leave blank for direct staging on large files. |
| `MODEL_MAX_CONNECTIONS` / `MODEL_MAX_CONNECTIONS_PER_ORIGIN` | Leave both blank for a 96-connection global and per-origin budget. Remove any lower overrides or set both to 96 for the full plan. Extra ranges queue under a lower cap. |
| `MODEL_TRANSFER_TIMEOUT` | Optional. Defaults to 3600 seconds. |
| `COMFYUI_PUBLIC` | Leave blank for the protected gateway. |

[NVIDIA CUDA driver compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/latest/minor-version-compatibility.html)

## If RunPod stalls during the image pull

For commit `e11f03f`, the previous RunPod System log recorded 13 manifest layers. The UI displayed 11. Two small overlay blobs had already downloaded, while three heavy runtime blobs remained in `Downloading` from 06:29:09 UTC until the log ended at 06:32:22 UTC. They total 4.558 GB compressed. The log omits per-layer byte counts and a terminal pull error. The matching browser artifact passed V01–V08. Later GHCR range checks succeeded at the beginning, middle and end of the three blobs. That establishes retrieval from the audit machine at that time. Pull speed from a RunPod host can differ.

Publishing now checks bounded byte ranges against every OCI blob descriptor and only promotes a candidate after pulling and smoke-testing the exact Linux AMD64 digest. The published-image artifact contains `image-reference-amd64.txt`, `linux-amd64.json`, and `registry-blob-probes.json` for diagnosing pull incidents. Also inspect `runner-pull.json` and `runner-pull.log` for the observed CI pull time and cache indicators. Use the platform image reference in RunPod. The optional Docker Hub mirror reuses the same zstd digests at a different registry endpoint. Set the GitHub Actions variable `DOCKERHUB_IMAGE` to `namespace/repository` and the secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` with push access to that repository. When configured, CI emits `mirror-reference-amd64.txt` after verifying the copy. RunPod needs its own read credential for a private mirror. If the same blobs hang on GHCR, use that verified mirror, or share the Pod ID, image digest, stalled layer IDs and UTC timestamps with RunPod support for host-side investigation. [RunPod System logs](https://docs.runpod.io/pods/manage-pods#view-logs) · [Registry blob ranges](https://distribution.github.io/distribution/spec/api/) · [Skopeo digest-preserving copy](https://github.com/containers/skopeo/blob/main/docs/skopeo-copy.1.md)

## Six layers above CUDA

The complete release has 13 layers. Seven layers come from the pinned CUDA filesystem, one adds OS packages, four carry the runtime payload, and one carries the project and fresh validation evidence. The partitioner samples large files to estimate their compressed size, accounts for ComfyUI, llama.cpp, JupyterLab and Caddy in the last payload, and groups large files by the lightest estimated payload. Libraries keep their original paths as soon as the OCI layers are unpacked. Linked files stay together. The build verifies the reconstructed Python filesystem and hashes before running the native-provider, dependency and llama-server checks. The browser tools stay in a separate build stage.

The published AMD64 manifest lists the exact four compressed payload byte counts. CI reports whether the largest meets the **1.30 GB target** and measures the Linux runner's pull with an `Already exists` count in `runner-pull.json`. A target miss raises a warning so you can inspect the actual sizes before deploying. Evenly dividing the previous 4.558 GB payload would average **1.14 GB** per layer. Actual grouping and compression will differ. Four separate OCI blobs give the RunPod host four independently fetchable objects. The host runtime still schedules downloads and extraction. [Docker pull concurrency](https://docs.docker.com/reference/cli/docker/image/pull/#concurrent-downloads) · [OCI layer order](https://github.com/opencontainers/image-spec/blob/main/manifest.md)

The runtime exporter uses `compression=zstd,compression-level=10,force-compression=true` to convert the inherited CUDA layers as well. The release exporter keeps the already compressed base and emits zstd release layers. BuildKit maps levels 9 through 22 to the same highest preset, so a higher number would select the same preset. Keep the payload files directly usable in the filesystem and let the OCI exporter compress their layers. OCI descriptors identify the compression type. Build configuration records the requested level. [BuildKit compression settings](https://docs.docker.com/build/exporters/#compression) · [OCI layer types](https://github.com/opencontainers/image-spec/blob/main/layer.md)

For a byte-for-byte size comparison, set the optional GitHub Actions variable `BASELINE_IMAGE` to the prior 5,609,777,120-byte gzip release, `ghcr.io/angoorr/krea2-beyondreality@sha256:27eeaef838b955525ef9229eaeca349b1a2121598c13fc6e8f763c580dfe63af`. The publish step reports the largest layers, compressed bytes saved and shared blobs. An optional Docker Hub mirror preserves the exact image digest.

On a cold host, record the Deploy click, last blob received, image pull complete, container start, latest verified model, both public URLs usable and TEMPLATE READY. For the largest files the Container log reports elapsed time waiting for a range slot and from admission to the first payload byte, including connector wait. Compare a full run with all 30 configured files and Mila's private access working. A successful build and synthetic browser fixtures establish package compatibility up to those checks. CUDA inference and the five-to-six-minute cold-start timing require a live run. The successful control recorded 3m 53s pull/extraction and 3m 50s from entrypoint to local TEMPLATE READY.

## Model connection scheduling

The global and per-origin ceilings default to 96 connections. All enabled files queue when the installer starts. RawGirl V2 FP8, the Krea text encoder, and the Qwen auto-prompting pair have priority for initial request slots. Beyondrealism gets preference over Depth Control when those jobs compete. Any eligible waiting transfer can use a free slot immediately. This keeps active transfers in progress and allows lower-priority files to download while the primary weights verify.

| Download order | Fixed files | Fresh ranges |
| --- | --- | ---: |
| Default workflow | RawGirl V2 FP8, Krea text encoder and Wan VAE | 19, plus 2 for Mila |
| Early optional LoRAs | Smartphone Slider and the other original early LoRAs | 11 |
| Auto prompting | Qwen3.8-27B GGUF and its vision projector | 12 + 5 |
| Optional refinement and detail | SAM3.1, skin texture, upscale and detector assets | 14 |
| Alternate checkpoint | Beyondrealism | 6 |
| Depth Control | Depth Anything weights and depth LoRA | 3 + 2 |

**DEFAULT WORKFLOW READY** means you can queue the saved workflow with manual prompting. The milestone requires authenticated JupyterLab, a registered ComfyUI graph, and verified RawGirl, the text encoder, Wan VAE and Mila. Optional LoRAs still queue at startup. **AUTO PROMPT MODELS READY** means ComfyUI sees the verified local Qwen and the vision projector is installed. Once both milestones appear, turn on **01 · Auto prompting**. Use the inspiration image controls for vision prompts. Before enabling a refinement, check that its weights are installed. **TEMPLATE READY** means the full configured set has verified. Select a valid input image before enabling Depth Control.

For a character identity lookup HTTP 401, verify the value bound to `HF_TOKEN` is an active Hugging Face read token whose account can open the exact private character repository. If the token is fine-grained, grant it access to that repository. [Hugging Face token permissions](https://huggingface.co/docs/hub/security-tokens)

The pinned ComfyUI queue validator follows connected inputs even when they will be evaluated lazily. For this workflow ID, a prompt hook limits validation to each audited static switch's selected branch. If you enable Depth Control, its model loaders still have to pass normal validation. The saved defaults and links are retained. The FP8 and Qwen 3.8 selections use the locked filenames. Detailer-KREA2 starts OFF and downloads in the same tier as Mila. [Pinned ComfyUI validator](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/execution.py#L1037-L1079)

HTTP 429 and 503 release the request and its extra-range slot before backoff. A shared Retry-After cooldown applies to the responding endpoint, including CDN redirects. When every probe source is temporarily unavailable, the installer honors Retry-After and retries with backoff within a 90-second probe window. An available mirror can proceed immediately. Transfers preserve the next unwritten byte. The character check starts with the other model tasks. The workflow still requires its selected character before readiness.

Large-file diagnostics report application slot wait, connector queue wait and admitted-to-first-byte elapsed time. Connector queue wait is included in admitted-to-first-byte time. Those timings describe the attempt that first received data.

## Weight manifest and startup budget

All 29 fixed assets are hash-locked. Eight LoRAs download from the pinned public LoRA-Stack-Krea2 revision first. Seven match the prior locked sizes and SHA-256 hashes. The eighth, krea2_nud3.safetensors, replaces Bettershi in the optional character tier. Each original CivitAI source remains a fallback for its original file. Verite also has a verified second Hugging Face mirror ahead of its CivitAI sources. The downloader starts from the public mirror immediately when it passes the range probe. If the transfer breaks, a fallback can supply the next unwritten byte. The Clean RawGirl and two-pass presets keep their saved LoRA selections. [Pinned Hugging Face mirror](https://huggingface.co/angoorr/LoRA-Stack-Krea2/tree/f9e31f442ab50ac2861191a26b0714b9a23319d0)

| Added file in `models/loras/` | Exact bytes | Source and access |
| --- | ---: | --- |
| `krea-smartphone-photo-slider.safetensors` | 28,627,768 | File 3032561. CivitAI is primary, with the creator’s byte-identical public Hugging Face fallback. [Version metadata](https://civitai.com/api/v1/model-versions/3151907) · [Creator fallback](https://huggingface.co/reverentelusarca/elusarcas-krea2-smartphone-photography-lora/resolve/de7c66a2f0078d2c17bcc02b1802f3e84104f285/krea-smartphone-photo-slider.safetensors) |
| `Emotions V1.safetensors` | 228,588,936 | File 3074188. Public Hugging Face primary, original CivitAI fallback. [Version metadata](https://civitai.com/api/v1/model-versions/3193133) |
| `krea2_nud3.safetensors` | 228,587,712 | Public Hugging Face primary. Available to select manually. |

The full paths, source URLs and hashes are in `manifest/assets.lock.json`.

RunPod controls host-level Docker layer extraction. The downloader starts concurrently with both UIs, uses size tiers and the manifest's per-file range caps and logs cumulative bytes and interval MB/s every five seconds. Its default slow threshold is 2 MB/s per active connection averaged over 25 seconds, with bounded retry at the next unwritten byte. Orphaned pieces stay staged through retries, files are published atomically only after verification, and one failed model keeps the ready marker false while healthy services stay available.

Fresh transfers use **86 ranges across 29 fixed files**, plus **two for the 457 MB Mila LoRA**, for **88 total** under the existing 96-connection ceiling. The 48.24 MB Flyaways file uses one range. The optional Depth Anything preprocessor gives up one range and uses three. The Qwen model and projector use twelve and five respectively. Useful, Instagram and SNOF use four, one and six respectively. The exact Flyaways source is Civitai version 3455266, file 3356094. The authenticated download must pass HTTP range, exact size, SHA-256 and Safetensors checks. [Civitai version metadata](https://civitai.com/api/v1/model-versions/3455266)

The three fixed files required for manual startup total **21.950 GB**, or about **22.407 GB** with Mila. The two auto-prompt files add **21.149 GB**. Optional models still queue at startup. Cold-start time also includes host image preparation, file verification and web readiness.

The totals describe fresh transfer geometry. A lower environment cap, a still-pending source probe, a cooldown, or a resumed download using its earlier range layout can change how many requests are active at a given moment. The installer preserves the old layout during resume and keeps the actual socket budget enforced. Every range checks HTTP 206 and the exact Content-Range, and the whole file passes SHA-256 and format verification before publication.

The fixed download totals **65.863 GB**. With 457 MB for Mila, budget **66.320 GB** for resident weights. The existing 160 GB container disk setting leaves space for staging, the expanded image and outputs.

If image pull, verification and browser readiness consume 3 minutes, the remaining 420 seconds need roughly **158 MB/s aggregate** with Mila enabled to finish within ten minutes. That is a budget calculation. The current download and placement rates on a new RunPod host still need measurement.

| Asset destination under models/ | Nodes | Size GB | Source |
|---|---|---:|---|
| `diffusion_models/RawGirlKreaV2.safetensors` | #1190, #1236 | 12.8203 | [Primary](https://civitai.red/api/download/models/3338923?fileId=3286313) · [Verified alternative](https://huggingface.co/SpaceStar314/illu_bkp_models/resolve/1df39ba64ecf5be4a87910932adb39c1612e7973/diffusion_models/krea2/rawgirlKrea2_v20Fp8.safetensors) |
| `diffusion_models/beyondrealismnsfwkrea2.safetensors` | #1199 | 12.8201 | [Primary](https://huggingface.co/dci05049/krea2/resolve/62475043ab2225e968e4c5f1f58a279102cd0302/beyondrealismnsfwkrea2.safetensors) |
| `text_encoders/qwen3vl_4b_bf16.safetensors` | #3, #1200 | 8.8757 | [Primary](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/text_encoders/qwen3vl_4b_bf16.safetensors) |
| `vae/wan_2.1_vae.safetensors` | #2, #1201 | 0.2538 | [Primary](https://huggingface.co/Comfy-Org/Wan-2.1/resolve/d6258323e18f14c60d37899da97ca555f3118259/split_files/vae/wan_2.1_vae.safetensors) |
| `gguf/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-Q5_K_P.gguf` | #1292 | 20.2182 | [Primary](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/resolve/993a5971fda8f30dd1b7eb2654792ba4415c7460/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-Q5_K_P.gguf) |
| `gguf/mmproj-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-BF16.gguf` | #1292 | 0.9311 | [Primary](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/resolve/993a5971fda8f30dd1b7eb2654792ba4415c7460/mmproj-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-BF16.gguf) |
| `loras/Detailer-KREA2.safetensors` | #17 | 0.0115 | [Primary](https://civitai.red/api/download/models/3068874?fileId=2947586) · [Same Civitai file ID](https://civitai.com/api/download/models/3068874?fileId=2947586) |
| `loras/Verite_realism.safetensors` | #17 | 0.4571 | [Primary](https://civitai.red/api/download/models/3431552?fileId=3327545) · [Same Civitai file ID](https://civitai.com/api/download/models/3431552?fileId=3327545) |
| `loras/instagram_aesthetic_krea2.safetensors` | #17 | 0.2286 | [Primary](https://civitai.red/api/download/models/3220669?fileId=3102642) · [Same Civitai file ID](https://civitai.com/api/download/models/3220669?fileId=3102642) |
| `loras/snofs_krea_v1_6.safetensors` | #17 | 1.5624 | [Primary](https://civitai.red/api/download/models/3446779?fileId=3345891) · [Same Civitai file ID](https://civitai.com/api/download/models/3446779?fileId=3345891) |
| `loras/skindetails_krea2_loraholic.safetensors` | #17 | 0.0072 | [Primary](https://civitai.red/api/download/models/3097834?fileId=2977474) · [Verified alternative](https://huggingface.co/torestinbar/krea2-resources/resolve/294e6cd4efac2129f0691cfbd7dcf5d24845f371/loras/civitai-3097834-9c8537c435fa-skindetails_krea2_loraholic.safetensors) |
| `loras/real_3d_krea2_loraholic.safetensors` | #17 | 0.0072 | [Primary](https://civitai.red/api/download/models/3066073?fileId=2944732) · [Verified alternative](https://huggingface.co/torestinbar/krea2-resources/resolve/fe7dcddea5950ae89536c252db98306670ada782/loras/civitai-3066073-796e646d078e-real_3d_krea2_loraholic.safetensors) |
| `loras/Krea2_TextFusion_Refusal_Reduction.safetensors` | #17 | 2.6037 | [Primary](https://civitai.com/api/download/models/3416242?fileId=3309270) |
| `loras/candid_krea2_loraholic.safetensors` | #17 | 0.0143 | [Primary](https://huggingface.co/p3cyc/KREA2/resolve/1c05f9156ffd6819ec01d26c56f62ab27dea88c9/candid_krea2_loraholic.safetensors) |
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

The historical KJNodes SageAttention path is optional in the saved routing. Compatible Blackwell SageAttention execution has not been verified for that optional route. The clean route uses standard ComfyUI attention. Switch 06 controls the attention patch on the two-pass route. Historical alternate INT8, exact private SkinDetailer behavior, optional SageAttention and GPU semantics need real inference tests. Use the evidence table for what passed locally.

### Prior failure checks

| Incident | Gate in this package |
|---|---|
| RP-01, RP-02, RP-03 | Disposable post-onboarding profile, browser diagnostics and narrow canceled-request handling, genuine Caddy browser auth and WebSocket, checked publication. |
| RP-04, RP-05 | Independent service and workflow status, required backend registry and model discovery, authenticated readiness, release digest. |
| RP-06, RP-07 | Preferred per-file sources and same-digest mirrors, exact HTTP range recovery, progress and finalization, zstd and layer-count checks against the platform manifest. |
| KOO-01, RL-01 | Named import/native checks, one OpenCV and ONNX provider. This Impact Pack pin declares SAM1 and does not require the separately failing SAM2 Git requirement. |
| AYO-01, AYO-02 | Version/hash-guarded LiteGraph repair, authenticated served-asset digest, real export reopen, sanitized frontend exception evidence. The graph has no Impact PreviewBridge placeholder. |
| Historical service failures | Jupyter secret adapter, independently running gateways and installer, credentials excluded from app child processes, positive/negative HTTP checks in CI. |

See `VALIDATION.md` for observed results and pending checks.

## RawGirl V2 FP8 defaults

Use the standard loader with 05 OFF and its dtype on default. Keep 14 OFF for RawGirl. Mila supplies identity conditioning on both routes. Enable Flyaways in node #17 when using switch 24. The other installed LoRAs, including Detailer-KREA2 (Civitai version 3068874, file 2947586, 11,524,152 bytes), are available in node #17. The checkpoint creator recommends concrete lighting, fabrics, lived-in backgrounds and deep focus. [RawGirl V2 release](https://civarchive.com/models/2898370?modelVersionId=3338923)

The Qwen preset uses the requested main file and its BF16 vision projector with the existing llama.cpp path. The publisher's FastMTP sidecar and custom runtime patch are a separate acceleration option. [Qwen model card](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF)
