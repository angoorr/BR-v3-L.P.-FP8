# Validation record

## Shared RawGirl FP8 depth route

The depth branch now takes the existing standard RawGirl loader #1236 before the main LoRA stack. The main sampler, optional W8A8 loader, and export path retain their existing wiring. The depth branch retains its own LoRA stack, shift 6, eight-step Euler ancestral / beta sampler, attention switch, and 1088 × 1440 canvas. The same RawGirl file feeds both branches. Switch 14 starts off. Switch 11 starts on and selects the final prompt from the existing director. Switch 01 enables Qwen, switch 02 enables Photo A as inspiration, and Photo B provides depth independently.

The mirror's exact 12,820,334,764-byte size and published SHA-256 matched the RawGirl lock. The pinned ComfyUI model detector recognized the actual Safetensors header as 28-block Krea 2 with 16-channel Wan 2.1 latents. The RawGirl input projection is 6144 × 64 and the depth adapter's expanded projection is 6144 × 128. All 224 adapter weight pairs matched the checkpoint layer names and dimensions. A miniature CPU fixture exercised the FP8 patch path, produced different projections from two depth guides, and confirmed the original projection was restored. [RawGirl mirror metadata](https://huggingface.co/api/models/SpaceStar314/illu_bkp_models/revision/1df39ba64ecf5be4a87910932adb39c1612e7973?blobs=true) · [Pinned ComfyUI detector](https://github.com/Comfy-Org/ComfyUI/blob/914894e84ba3cf23011d29307f9b5b9c28f9768b/comfy/model_detection.py) · [Pinned depth adapter](https://raw.githubusercontent.com/facok/comfyui-krea2-controlnet/79ebfd3bd80d2180b334dd7ce57f3c9ddaa0848f/nodes.py)

Removing the separate BeyondRealism weight saves 12,820,119,020 bytes and six ranges. The 27 fixed files total 53,013,972,436 bytes. The plan starts 79 fixed ranges or 81 with Mila under the existing 96-connection ceiling. All enabled jobs enter the queue at startup, and ready background jobs can use a freed slot with priority models still pending. Model sources, per-file range settings, runtime inputs and zstd level 10 export settings are retained.

Browser preflight exercises normal startup while depth weights are missing, the depth route's missing-weight handling, and restored depth with manual and Qwen prompting. Full-model acceptance still requires CUDA. Render with a fixed prompt and seed against two Photo B references with visibly different geometry, check that the images follow the references, then render again with 14 off. If the depth path fails with SageAttention enabled, repeat the same case with 10 off to isolate the attention backend. CPU fixtures cover the graph and patch mechanism.

Local checks passed source validation, 63 project tests, eight registry and runtime tests, Actions lint, and Chromium import, reopen, and queue validation. The compiled graph comparison removed only #1199 and changed only the input of #1202 and the default of #1313. The runtime key matched the attached archive. No Linux Docker build or full-model CUDA render was performed on this host.

## Single ClownShark pass and RunPod pull incident

RunPod started fetching the LoRA Mirrors image at 13:50:20 UTC. Its new release overlay, 1f00b398198c, completed download at 13:50:22. Seven CUDA layers were already present. The five remaining runtime blobs were d131851bbf6f, 519026cf3a60, 2025be7956d4, 99fdade3d06a and ba364d6023df. Each ID also appeared in the earlier successful RunPod pull, which completed in 142 seconds. The attached CI preflight downloaded and extracted all five runtime blobs from GHCR and passed V01–V08. The later RunPod log ends after 122 seconds of host-side downloading, with no verified runtime completion in that excerpt. It contains neither byte counts for active downloads nor a registry or host error identifying the stalled component.

The existing zstd level 10 layout and runtime cache key are retained. The workflow publishes a digest-pinned RunPod image reference, selecting the configured Docker Hub copy after manifest digest verification. A different registry gives the pod host a different download path for the same blobs. Actual speed on that host remains unmeasured. [RunPod system logs](https://docs.runpod.io/pods/manage-pods#view-logs) · [OCI manifest layer descriptors](https://github.com/opencontainers/image-spec/blob/main/manifest.md)

The source graph now connects the only ClownShark sampler directly to normal and tiled decode. The eight-step simple schedule, CFG 1, full denoise and fixed seed come from the earlier one-pass workflow. ClownShark's Euler implementation uses eta 1 to add ancestral noise. The archived workflow's custom Euler ancestral sampler is a different implementation. The removed style weights are absent from the model lock. No GPU render or private registry deployment was run locally.

## Hugging Face LoRA mirrors

All eight new primary URLs and the secondary Verite URL returned HTTP 206 for bytes 1–1 with the exact locked total. The seven unchanged files match the original lock by published size and LFS SHA-256. The replacement is locked to its own published size and LFS SHA-256. The installer verifies the complete file and its format before publishing it. Both proposed CivArchive URLs returned HTTP 403, so the matching original CivitAI file IDs are retained for TextFusion and Emotions. The workflow, Dockerfile and runtime key are identical to Clean RawGirl.

## Clean RawGirl route and transient model-source errors

The supplied system log shows image preparation from 08:43:00 to 08:45:22 UTC. The container log shows eight failed LoRAs during repeated CivitAI 429 and 503 cooldowns. RawGirl, Mila, the Smartphone Slider and the Qwen pair verified. Two submitted PNGs already contain the residual texture. Each PNG is 1088 × 1440 and its paired JPEG is 1080 × 1440. This puts the texture upstream of the JPEG export. The new default bypasses the two-pass sampler, Smartphone Slider and attention patch. The experimental route remains under switch 24. The change does not establish which individual component produced the texture. A real CUDA render is needed to measure the improvement.

Source validation, 57 transfer and CI checks, and Chromium import, reopen and queue validation on the pinned CPU backend passed. The range-probe fixture recovers after back-to-back 503 and 429 responses and verifies the resulting bytes. A second fixture checks that the client respects Retry-After beyond its retry window. The startup fixture verifies that manual readiness can be reached while an early LoRA is still pending and persists when it fails. Layer packaging and the model lock are identical to the previous release. [Retry-After semantics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)

## Full denoise schedules and LoRA download evidence

RunPod started the image pull at 07:43:34 UTC and recorded the digest at 07:46:11 UTC, a 157-second pull including extraction. The published AMD64 manifest contains 13 layers and four payloads of 0.912, 1.447, 1.275 and 0.923 GB. The container started at 07:46:16 UTC. Local readiness arrived at 07:49:08 UTC, about 5m 36s after the first host create request. All model hashes and formats verified.

The Smartphone Slider took 29.2 seconds for 28.6 MB. Flyaways took 55.1 seconds for 48.2 MB. Instagram Aesthetic took 134.6 seconds for 228.6 MB. TextFusion and SNOF took 141.4 and 135.9 seconds. The log shows sustained slow segments on both CivitAI domains, exact-byte reconnects, and some slow Hugging Face segments. The larger RawGirl, BeyondRealism, and Qwen downloads finished after these LoRAs. The critical path on this Pod included the larger models and their final hash verification. This run establishes slow CivitAI transfers on that Pod, with no provider-wide diagnosis.

The attached PNG is 1088 × 1440 and the mosaic is already visible there. The final JPEG is 1080 × 1440 and has the same pattern. The exported files contain no embedded prompt or workflow. The deployed source used a capped 15-step schedule on both samplers. The pinned sampler source caps the sampling loop at steps_to_run and its main output is the integrator state. The VAE was wired to that output. Running the pinned scheduler definitions on the workflow's flow shift of 6 gave prior endpoints of about 0.459 for pass 1 and 0.166 for pass 2. The corrected full Euler and KL schedules both end at zero. Both pass configs use eta 0 to remove the extra stochastic term during the comparison. The graph keeps the split LoRA stacks, the first pass's denoised-output link, full-resolution latent decode, color and JPEG settings. Source and compiled browser guards pin the complete schedules. This establishes a residual-noise defect in the previous default graph. GPU rendering is needed to confirm the visual result on a new image. [Pinned run cap](https://github.com/ClownsharkBatwing/RES4LYF/blob/119679d8d8d26e6db52757e705488abb6399d7d4/beta/rk_sampler_beta.py#L403-L424) · [Pinned latent outputs](https://github.com/ClownsharkBatwing/RES4LYF/blob/119679d8d8d26e6db52757e705488abb6399d7d4/beta/samplers.py#L749-L777)


Source validation, all 67 local tests, and Chromium import, reopen, and CPU graph validation passed. The workflow-only JSON matches the file inside the ZIP. The Dockerfile, build workflow, and runtime key match the Balanced Layers package.

## Four independently pullable runtime payloads

The previous three large layers were 1,415,909,122, 1,516,660,933 and 1,625,049,862 compressed bytes. Four equal layers carrying that 4.558 GB would average 1.139 GB. The new layout adds a fourth payload layer and assembles the project and evidence into one release layer, keeping six layers above CUDA. The partitioner estimates compressed sizes from bounded file samples and keeps hardlinks together. The reconstructed runtime still passes layout, hash, pip and native-provider checks in the Docker recipe. The manifest guard requires the OCI zstd media type and exact ordered runtime reuse. It reports whether the actual largest payload meets the 1.30 GB target.

The source validator catches the blank ignore file found in the previous deployment. Git fixes the ignore file's line endings. The publication job records the Linux runner pull duration and observed cache indicators. The optional mirror still preserves digests. [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/) · [Docker pull concurrency](https://docs.docker.com/reference/cli/docker/image/pull/#concurrent-downloads) · [OCI layer order](https://github.com/opencontainers/image-spec/blob/main/manifest.md)

A sample comparison used the first 16 MiB of decompressed tar from each of the three old large blobs, 48 MiB total. All samples round-tripped byte for byte. Decode times are local medians with byte comparison.

| Encoder | Sample compressed bytes | Median decode and verification |
| --- | ---: | ---: |
| gzip 9 | 9,888,962 | 259.1 ms |
| Native zstd 7 | 8,371,508 | 103.7 ms |
| Native zstd 10 | 8,073,510 | 99.7 ms |
| Native zstd 15 | 7,954,280 | 103.5 ms |
| Native zstd 19 | 6,274,164 | 161.4 ms |

The native results are for sample prefixes and give neither complete image sizes nor RunPod extraction times. BuildKit maps settings 9–22 to one preset. Native zstd 19 is a different encoding configuration. It reduced sample size by 22.3% versus native level 10 and decoded more slowly on these samples. The package keeps BuildKit zstd level 10 so publishing uses the supported OCI exporter and subsequent releases reuse the new runtime's digests. [BuildKit compression mapping](https://docs.docker.com/build/exporters/#zstd-compression-levels)

Local source validation, 59 project tests, eight CI tests, and Actions lint passed. One Chromium replay stopped on an aborted external GET during import. A clean rerun passed import, reopen, model discovery and CPU graph validation with the same browser gate. The input workflow, model lock, and downloader are byte-identical to the prior package. The actual OCI image build, its measured layer sizes, and RunPod startup still require external validation.

## Smartphone preset and RunPod pull investigation

The attached evidence reports PASS for V01–V08 in Linux run 50434336603 at commit e11f03f. That commit is the same image tag recorded by the RunPod System log. All eight early layers completed by 06:29:38 UTC. The two small release overlays reported Download complete within the first second without reaching Pull complete before the log ended. Three runtime layers were still downloading at 06:32:22 UTC. The resolved AMD64 OCI manifest has 13 zstd layers, including seven inherited CUDA layers. The stalled layers were:

| Digest prefix | Compressed bytes | Image history |
| --- | ---: | --- |
| `877a09b0657d` | 1,415,909,122 | Main Python environment copy |
| `19989d635384` | 1,516,660,933 | First split runtime payload copy |
| `353700ef5ff5` | 1,625,049,862 | Remaining runtime payload and dependencies |

Those three blobs total 4,557,619,917 of 4,858,312,769 compressed bytes. The deployment log gives no per-blob bytes transferred or terminal registry or filesystem error. Extract and startup were never reached for those blobs. From the audit machine, anonymous GHCR requests returned 39 exact HTTP 206 responses over the full manifest, including beginning, middle and end positions on all three large blobs. That establishes later reachability. Full throughput and the original RunPod host's failure reason remain unmeasured. The registry checks and optional verified mirror improve publish-time evidence and give a second pull route. The runtime recipe key is unchanged, so workflow changes reuse the existing runtime blobs. [RunPod System logs](https://docs.runpod.io/pods/manage-pods#view-logs) · [Registry blob ranges](https://distribution.github.io/distribution/spec/api/) · [Buildx exporters](https://docs.docker.com/build/exporters/image-registry/)

The browser compiled the separate LoRA stacks at 1.0 and 1.5 as applicable. Its graph assertions checked both 15-step schedules, executed steps 12 and 3, eta 0.5, shared fixed seed, the denoised-latent link, separate pass-2 conditioning, the unchanged 1080 × 1440 JPEG path, and disabled CRT upscale. Chromium freshly reopened the workflow with equivalent routing. The pinned CPU backend discovered all 29 fixed filenames using synthetic fixtures and validated both the default manual and auto prompting paths with optional files absent, plus Depth Control and eye validation after restoring the fixtures. Source validation, 59 script tests, seven CI tests, and Actions lint passed. The connector telemetry test now uses a real queued HTTP request with a controlled trace clock to avoid the previously observed timing flake. Publishing the changed candidate, downloading via a configured private mirror, GPU generation, and new RunPod pull timings remain unverified.

## Final package model audit

CivitAI metadata matched the locked byte count and SHA-256 for RawGirl V2 and the three added LoRAs. Version 3338923 identifies RawGirl as v2.0 FP8, and the locked file ID is 3286313. Hugging Face's pinned revision matched the exact Qwen 3.8 27B Q5_K_P and BF16 projector filenames, byte counts and SHA-256. Anonymous probes to both CivitAI domains returned HTTP 401 for Smartphone Slider and Detailed Emotions. The Bettershi source returned HTTP 206 with the exact total on a nonzero range. The installer still verifies the response range and final file before publishing it. [RawGirl metadata](https://civitai.com/api/v1/model-versions/3338923) · [Qwen metadata](https://huggingface.co/api/models/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/revision/993a5971fda8f30dd1b7eb2654792ba4415c7460?blobs=true)

The final manifest has 29 fixed assets and 86 fresh ranges. Mila brings the plan to 30 assets and 88 ranges under the 96-connection ceiling. The local scheduler test admitted all 88 requests together and the startup test checked that the three LoRAs queue after Mila, ahead of background models, while the manual readiness gate can finish with a styling LoRA still pending. Source validation, 59 script tests, four image-layer tests and Actions linting passed. Chromium imported and reopened the workflow against the pinned ComfyUI CPU fixture. The backend discovered all 29 fixed filenames using placeholder files and validated the manual and Qwen routes with optional files absent. Docker publication, authorized CivitAI payload downloads and RunPod execution remain pending. The 1080 × 1440 JPEG workflow, Dockerfile and zstd level 10 build workflow are byte-identical to the previous Instagram package.

## Fixed Instagram JPEG output

The previous 1600 × 2784 main canvas and separate 1920-long-side ControlNet canvas now share a fixed 1088 × 1440 latent. The final ComfyUI size node sets the JPEG and its final preview to 1080 × 1440 even when the master effects are bypassed. The optional CRT pixel upscaler's input is wired off. Samplers, denoising, model choices, Color Correct, and JPEG settings stay as in the source build. Model files, startup, CI, and image compression are byte-identical. Browser assertions check the render-size wiring, export size, JPEG format, and the disabled upscale input.

## Two-pass sampler and Color Correct

The source workflow was byte-identical to the workflow in the delivered zstd template. The edit replaces only the main spectral sampler, rewires final effects and updates the related canvas notes. The asset lock, model installer, startup, Dockerfile and Actions workflow are preserved. The separate Depth Control sampler, Qwen and LoRA controls, VAE decode choices and final JPEG settings stay in place. The sampler's second pass stays in latent space, with one decode path as before.

The pinned RES4LYF selector spells the requested sampler `exponential/res_4s_munthe-kaas`. The pinned peer provides `linear/euler`, `beta` and `kl_optimal`. The project uses -15 saturation from the screenshot range and 0.27 denoise from the linked setup. [Pinned RES4LYF source](https://github.com/ClownsharkBatwing/RES4LYF/blob/119679d8d8d26e6db52757e705488abb6399d7d4/beta/rk_coefficients_beta.py) · [Color Correct source](https://github.com/EllangoK/ComfyUI-post-processing-nodes/blob/c49a05254795403648f2c1774b6f5ea39f96e7d5/post_processing/color_correct.py)

## Six layers above CUDA and zstd level 10

The reference gzip release has 21 manifest entries and 5,609,777,120 compressed bytes. Its five largest layers total 5,033,022,340 bytes. A local test on prefixes of those layers and one complete Caddy layer found native zstd level 10 generated 23.47 MB versus 30.91 MB for gzip level 9, and decoded locally in 261 ms versus 698 ms. Sample results are neither a full BuildKit export measurement nor a RunPod startup measurement.

The candidate retains the seven uncompressed NVIDIA CUDA layer hashes, adds four runtime layers, and ships project files and validated evidence as two release layers. CI verifies the media type and count and checks the runtime's ordered descriptors before promoting. The first build forces zstd conversion on the inherited CUDA blobs. Subsequent releases reuse that base by digest. BuildKit groups requested zstd level 10 into its highest preset. The exact compressed candidate must also pass a Linux Docker pull and smoke test before promotion. [BuildKit compression options](https://docs.docker.com/build/exporters/#compression) · [OCI layer semantics](https://github.com/opencontainers/image-spec/blob/main/layer.md)

This is a packaging-only change. Files and dependencies from the reference runtime are assembled into different layers. Runtime tests retain the venv layout and SHA-256 checks. The entrypoint changes to the same working directory before replacing the shell with the original supervisor. Workflow, model and service files are preserved. Full published size and RunPod worker startup remain to be measured. [Docker zstd support](https://docs.docker.com/engine/release-notes/23.0/)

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
