# AGENTS.md — comfyui-mcp-server (personal fork)

Workflow definitions for a **remote** ComfyUI server (RTX 4090, `http://10.0.0.2:8188`,
install `E:\AITools\ComfyUI_windows_portable\ComfyUI\`). This repo holds only the MCP
server + flat workflow JSONs; models and generation happen on the server.
Canonical project state (models, licenses, decisions) lives in
[`docs/MODEL-RESEARCH.md`](docs/MODEL-RESEARCH.md) — read it before choosing models.
Hard constraints: local-only generation (no cloud/API credits), no
non-commercial-only models, generated assets must be copied into this workspace
(`outputs/`, git-ignored) and shown to the owner, never just reported "done".

## Rule 1 — Template-first (provenance is mandatory)

**Every workflow in `workflows/` must trace to a proven official template.
Agents never invent sampler settings, sigmas, shifts, or node wiring from memory.**

1. Fetch the official template first:
   `https://raw.githubusercontent.com/Comfy-Org/workflow_templates/main/templates/<name>.json`
   (index via `GET /repos/Comfy-Org/workflow_templates/git/trees/main?recursive=1`,
   filter `templates/*.json`, ignore `api_*` partner templates unless that is the intent).
2. Flatten it: UI format (subgraphs, `widgets_values`, app-mode switches) → API format
   (`class_type` + `inputs`), keeping the template's exact sampler/scheduler/shift/CFG/
   sigma values and node connections for the core path.
3. Cross-check every node class, input name, and enum against the live server's
   `/object_info` before submitting.
4. Expose **only** user inputs as `PARAM_*` placeholders (`PARAM_STR_IMAGE`,
   `PARAM_PROMPT`, `PARAM_INT_SEED`, width/height where the model is size-agnostic).
   Hardcode distilled-model sampler settings in the JSON (e.g. CFG 7 destroys Z-Image;
   40 steps/CFG 4 for Qwen-Image-Edit). Template *optional branches* (LLM prompt
   expansion, style LoRAs, turbo switches) may be dropped when off by default — say so.
5. If no official template exists (custom-node packs), use the **pack's own example
   workflow** if shipped; otherwise wire minimally around pack-default settings and
   mark the workflow 🟡 agent-designed in the audit table below. Guessed settings are
   forbidden — the LTX-2.5 Dev single-stage guess produced blurry output and was rejected.

## Rule 2 — Model filenames and variants

A different filename does **not** automatically mean different settings. Classify first:

- **Quantization variant** (`_fp8_scaled`, `_fp8mixed`, `_int8_convrot`, `_bf16`, subfolder
  prefixes like `krea2\…`): same architecture. Comfy-Org ships *paired* templates that
  differ only in `unet_name` — verified 2026-12-22 for Krea2 (`image_krea2_turbo_t2i.json`
  vs `..._int8.json`: identical 8 steps/CFG 1/euler) and Qwen-Image-Edit-2511
  (`image_qwen_image_edit_2511.json` fp8mixed vs `..._int8.json` int8_convrot: identical
  40 steps/CFG 4/shift 3.1/CFGNorm). Swapping quant variant changes VRAM/speed/precision
  only — **but the filename in the workflow must exactly match a file the server loader
  sees** (`/object_info` lists for `UNETLoader`/`CLIPLoader`/`VAELoader`), and files
  dropped in `models\_undefined\` are invisible until moved to the registered folder.
- **Model-line variant** (`base` vs `distilled`, `turbo`, `dev` vs `distilled`, plain
  `fp8_e4m3fn` vs `fp8mixed` where sensitive layers differ): settings **do** change.
  Use the matching template (e.g. FLUX.2 Klein base = 20 steps/CFG 5, distilled =
  4 steps/CFG 1; LTX-2.5 Dev needs its own two-stage HQ path). Never reuse another
  variant's settings by filename swap alone.
- **Ancillaries must match the chosen template**: VAE and text-encoder pairings are part
  of the template, not free choices (see Klein hybrid note below).

## Rule 3 — Deviations must be deliberate, documented, tested

Deviating from the official template is allowed only when all three hold:
(a) the deviation is listed in the audit table below **and** in the
`docs/MODEL-RESEARCH.md` decision log, (b) it was A/B-tested or test-run against the
live server, (c) sampler settings are never the guessed part. A verified-working
deviation outranks template purity — do not "fix" it without a re-test.

## Audit — workflow provenance (audited 2026-12-22 against workflow_templates@main)

| Workflow | Official source | Verdict | Deviations / notes |
|---|---|---|---|
| `generate_image_krea2` | `image_krea2_turbo_t2i.json` | ✅ Official core | Identical sampler (8/CFG 1/euler/simple), models, VAE. Dropped optional darkbrush-LoRA + LLM-expansion branches. Server file in `krea2\` subfolder (same basename) |
| `generate_image_zimage` | `image_z_image_turbo.json` | ✅ Exact | Byte-equivalent settings: bf16, AuraFlow 3, 8/CFG 1/res_multistep, `ConditioningZeroOut`. `zimage\` subfolder only |
| `generate_audio_stable3` | `audio_stable_audio_3_medium.json` | ✅ Official core | 8/CFG 1/lcm, t5gemma encoder, 60 s latent = template default. Dropped LLM prompt-expansion/length logic; `seconds` fixed 60 (v2: expose) |
| `generate_song_acestep15` | `audio_ace_step1_5_xl_sft.json` | ⚠️ Sampler exact, constants agent-set | 50 steps/CFG 7/AuraFlow 3 identical. Duration agent-fixed **60 s** (template 120), BPM 100 / C major / en hardcoded; save mp3 vs template flac |
| `generate_song` (stock, upstream) | `audio_ace_step_1_t2a_song.json` | ✅ Official-derived | Upstream-fork file: SD3 shift 5, tonemap, 50 steps. Model absent on server; superseded by ACE-Step 1.5 |
| `generate_video_h3` | `video_minimax_h3_t2v.json` | ⚠️ Official-derived, simplified | Core sampling matches (res_multistep/simple, CFG 1, 20 steps). Agent-flattened `KSampler` replaces `SamplerCustomAdvanced`+`BasicGuider`/`BasicScheduler`; turbo-LoRA branch dropped. Model variant: server `pruned_fp8_scaled` + VAE `fp16` vs current template's `pruned_int8_convrot` + VAE `int8_convrot` (quant-only swap per Rule 2). Length 124f agent-fixed |
| `generate_video_h3_i2v` | `video_minimax_h3_i2v.json` | ⚠️ As H3 T2V | Same simplifications. `first_frame` wired direct from `LoadImage` (no official 0.9 MP `ImageScaleToTotalPixels`); canvas params stretch instead — documented tradeoff |
| `generate_video_ltx25` | `video_ltx2_5_t2v.json` | ⚠️ Structure exact, sigmas intentional deviation | All nodes/settings official (DualCFGGuider 1/1, euler_ancestral, tiled decode) **except** densified HQ ManualSigmas (16+9 vs official 8+3) — A/B-tested sharper, decision-logged 2026-12-21. Canvas 640×360→×2 upscale, 121f agent-fixed. LLM-prompt branch dropped |
| `generate_video_ltx25_i2v` | `video_ltx2_5_i2v.json` | ⚠️ As LTX T2V | I2V chain exact: resize longer-dim 1536 lanczos → `LTXVPreprocess` 18 → `LTXVImgToVideoInplace` 0.7/1.0. Same sigma deviation |
| `edit_image_klein` | `image_flux2_klein_image_edit_4b_base.json` **settings** + `..._4b_distilled.json` **VAE** | ⚠️ Hybrid — verified, do not touch casually | Flux2Scheduler 20 + CFGGuider 5 + empty-text negative + `ReferenceLatent` = **base** template; `flux2-vae.safetensors` = **distilled** template's VAE (base template uses `full_encoder_small_decoder`); model bf16 `flux-2-klein-4b` vs templates' fp8 files. Verified working (identity test passed). Any change here needs a fresh A/B |
| `edit_image_qwen` | `image_qwen_image_edit_2511_int8.json` | ✅ Exact | Settings identical to fp8mixed template (40 steps/CFG 4 via template switch, AuraFlow 3.1, CFGNorm, `index_timestep_zero`); filename matches int8 template exactly. Lightning-LoRA branch dropped (not installed) |
| `remove_background` | `utility_birefnet_remove_background.json` | ✅ Official core | Load → model → `RemoveBackground` → `InvertMask` → `JoinImageWithAlpha`. Preview nodes dropped (API format) |
| `generate_motion_kimodo` | Pack example `ComfyUI-Kimodo/workflows/kimodo-basic.json` | ✅ Pack-proven (fixed in audit) | Same nodes; `diffusion_steps` corrected **50 → 100** to match pack example (was agent-guessed), retested 2026-12-22. `Preview3D` dropped; BVH+NPZ export kept |
| `text_to_speech_kokoro` | — none (pack ships no example workflow) | 🟡 Agent-designed | Minimal `KokoroSpeaker`→`KokoroGenerator`→save wiring on pack defaults (speed 1.0, English). Verified output |
| `text_to_speech_voxcpm2` | Pack example `ComfyUI-VoxCPM2/example_workflows/VoxCPM2-example.json` (TTS node) | 🟡 Pack-derived, agent-tuned defaults | CFG 2 / 10 timesteps match pack example; `max_tokens` 4096 (pack 1024), `normalize_text` true (pack false) — agent choices for longer/normalized text |
| `basic_api_test` | Upstream SD1.5 example | — | Test fixture only; no `PARAM_*`, not registered as a tool. Out of audit scope |

## Verification checklist (new or changed workflow)

1. `/object_info` check: every `class_type` exists, input names valid, enums legal,
   model filenames present in the matching loader lists.
2. `WorkflowManager` loads the file and registers the expected tool + parameters.
3. One live test generation on the server; copy the output into `outputs/` locally and
   actually inspect it (image view / audio play / video metadata).
4. `py -3.10 -m pytest tests -q` passes.
5. Update this audit table + `docs/MODEL-RESEARCH.md` (workflow table + decision log)
   + README tool list; commit on a `feat/<name>` branch and push.
6. Remind the owner to reconnect the MCP (`/mcps`) so the running session picks up
   new/changed tools.

## Server access notes

- ComfyUI host `10.0.0.2:8188` (RTX 4090 24 GB, ComfyUI 0.49.x). HTTP first
  (`/system_stats`, `/object_info`); SSH key-only as `Blizzard@10.0.0.2` — never ask
  for passwords/keys in chat. Load the `remote-ssh` skill for server-side work
  (model installs go server-side into `models\<registered folder>`, never `_undefined\`).
- Prompt crafting for generations goes through the `comfyui-prompter` subagent;
  this repo's workflows only execute.
