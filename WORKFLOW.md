# WORKFLOW.md — workflow provenance & audit

How every workflow in `workflows/` was built, which proven official template it
traces to, and where it deliberately deviates. The mandatory template-first
*rule* lives in [`AGENTS.md`](AGENTS.md); this file is the evidence record.
Model selection/licenses/decisions live in [`docs/MODEL-RESEARCH.md`](docs/MODEL-RESEARCH.md).

## How workflows are built

1. Fetch the official template from
   `Comfy-Org/workflow_templates` (`templates/<name>.json`, ignore `api_*`
   partner templates) — or the custom-node pack's own example workflow when no
   official template exists.
2. Flatten UI format (subgraphs, `widgets_values`, app-mode switches) to API
   format (`class_type` + `inputs`), preserving the template's exact
   sampler/scheduler/shift/CFG/sigma values and core wiring.
3. Cross-check nodes/inputs/enums/model filenames against the live server's
   `/object_info`.
4. Expose only user inputs as `PARAM_*` placeholders (`PARAM_STR_IMAGE`,
   `PARAM_PROMPT`, `PARAM_INT_SEED`, width/height where size-agnostic);
   hardcode distilled-model sampler settings. Optional template branches
   (LLM prompt expansion, style/turbo LoRAs) may be dropped when off by
   default — recorded below.
5. Run one live test generation, copy the output into `outputs/` and inspect
   it, run the test suite, then update this file + MODEL-RESEARCH.md.

Filename variants: quantization suffixes (`_fp8_scaled`, `_fp8mixed`,
`_int8_convrot`, subfolder prefixes) are settings-neutral — Comfy-Org ships
paired templates differing only in `unet_name` (verified for Krea2 and
Qwen-Image-Edit-2511). Model-line variants (`base`/`distilled`/`dev`/`turbo`)
change settings and need their matching template. The workflow filename must
match a file visible in the server loaders (never `models\_undefined\`).

## Audit (2026-12-22, against workflow_templates@main)

| Workflow | Official source | Verdict | Deviations / notes |
|---|---|---|---|
| `generate_image_krea2` | `image_krea2_turbo_t2i.json` | ✅ Official core | Identical sampler (8/CFG 1/euler/simple), models, VAE. Dropped optional darkbrush-LoRA + LLM-expansion branches. Server file in `krea2\` subfolder (same basename) |
| `generate_image_zimage` | `image_z_image_turbo.json` | ✅ Exact | Byte-equivalent settings: bf16, AuraFlow 3, 8/CFG 1/res_multistep, `ConditioningZeroOut`. `zimage\` subfolder only |
| `generate_audio_stable3` | `audio_stable_audio_3_medium.json` | ✅ Official core | 8/CFG 1/lcm, t5gemma encoder, 60 s latent = template default. Dropped LLM prompt-expansion/length logic; `seconds` fixed 60 (v2: expose) |
| `generate_song_acestep15` | `audio_ace_step1_5_xl_sft.json` | ⚠️ Sampler exact, constants agent-set | 50 steps/CFG 7/AuraFlow 3 identical. Duration agent-fixed **60 s** (template 120), BPM 100 / C major / en hardcoded; save mp3 vs template flac |
| `generate_song` (stock, upstream) | `audio_ace_step_1_t2a_song.json` | ✅ Official-derived | Upstream-fork file: SD3 shift 5, tonemap, 50 steps. Model absent on server; superseded by ACE-Step 1.5 |
| `generate_video_h3` | `video_minimax_h3_t2v.json` | ⚠️ Official-derived, simplified | Core sampling matches (res_multistep/simple, CFG 1, 20 steps). Agent-flattened `KSampler` replaces `SamplerCustomAdvanced`+`BasicGuider`/`BasicScheduler`; turbo-LoRA branch dropped. Model variant: server `pruned_fp8_scaled` + VAE `fp16` vs current template's `pruned_int8_convrot` + VAE `int8_convrot` (quant-only swap). Length 124f agent-fixed |
| `generate_video_h3_i2v` | `video_minimax_h3_i2v.json` | ⚠️ As H3 T2V | Same simplifications. `first_frame` wired direct from `LoadImage` (no official 0.9 MP `ImageScaleToTotalPixels`); canvas params stretch instead — documented tradeoff |
| `generate_video_ltx25` | `video_ltx2_5_t2v.json` | ⚠️ Structure exact, sigmas intentional deviation | All nodes/settings official (DualCFGGuider 1/1, euler_ancestral, tiled decode) **except** densified HQ ManualSigmas (16+9 vs official 8+3) — A/B-tested sharper, decision-logged 2026-12-21. Canvas 640×360→×2 upscale, 121f agent-fixed. LLM-prompt branch dropped |
| `generate_video_ltx25_i2v` | `video_ltx2_5_i2v.json` | ⚠️ As LTX T2V | I2V chain exact: resize longer-dim 1536 lanczos → `LTXVPreprocess` 18 → `LTXVImgToVideoInplace` 0.7/1.0. Same sigma deviation |
| `edit_image_klein` | `image_flux2_klein_image_edit_4b_base.json` **settings** + `..._4b_distilled.json` **VAE** | ⚠️ Hybrid — verified, do not touch casually | Flux2Scheduler 20 + CFGGuider 5 + empty-text negative + `ReferenceLatent` = **base** template; `flux2-vae.safetensors` = **distilled** template's VAE (base template uses `full_encoder_small_decoder`); model bf16 `flux-2-klein-4b` vs templates' fp8 files. Verified working (identity test passed). Any change needs a fresh A/B |
| `edit_image_qwen` | `image_qwen_image_edit_2511_int8.json` | ✅ Exact | Settings identical to fp8mixed template (40 steps/CFG 4 via template switch, AuraFlow 3.1, CFGNorm, `index_timestep_zero`); filename matches int8 template exactly. Lightning-LoRA branch dropped (not installed) |
| `remove_background` | `utility_birefnet_remove_background.json` | ✅ Official core | Load → model → `RemoveBackground` → `InvertMask` → `JoinImageWithAlpha`. Preview nodes dropped (API format) |
| `generate_motion_kimodo` | Pack example `ComfyUI-Kimodo/workflows/kimodo-basic.json` | ✅ Pack-proven (fixed in audit) | Same nodes; `diffusion_steps` corrected **50 → 100** to match pack example (was agent-guessed), retested 2026-12-22. `Preview3D` dropped; BVH+NPZ export kept |
| `text_to_speech_kokoro` | — none (pack ships no example workflow) | 🟡 Agent-designed | Minimal `KokoroSpeaker`→`KokoroGenerator`→save wiring on pack defaults (speed 1.0, English). Verified output |
| `text_to_speech_voxcpm2` | Pack example `ComfyUI-VoxCPM2/example_workflows/VoxCPM2-example.json` (TTS node) | 🟡 Pack-derived, agent-tuned defaults | CFG 2 / 10 timesteps match pack example; `max_tokens` 4096 (pack 1024), `normalize_text` true (pack false) — agent choices for longer/normalized text |
| `basic_api_test` | Upstream SD1.5 example | — | Test fixture only; no `PARAM_*`, not registered as a tool. Out of audit scope |

## Edit-workflow usage pattern (Klein / Qwen)

1. Generate one approved hero reference still (e.g. Krea 2) on a clean,
   uncluttered background; upload it to the server's `input/` folder.
2. Per scene/variant, run the edit workflow with the **same original hero
   reference** + a new instruction prompt. Always branch from the original —
   never edit an edit (drift compounds).
3. Qwen-Image-Edit additionally accepts up to 3 references
   (`TextEncodeQwenImageEditPlus` image1/image2/image3) for material/style
   transfer; our shipped workflow wires image1 only (v1).
4. Approve each still, then optionally animate via I2V (LTX draft / H3 final).
