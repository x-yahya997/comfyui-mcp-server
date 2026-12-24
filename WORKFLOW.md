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

## Prompting pipeline — who writes the prompt?

Two different moments, don't confuse them:

1. **Build time (fetch official).** When a workflow is created/audited, the
   official template is fetched (step 1 above) — including any prompt-expansion
   system prompt shipped inside it. The outcome is recorded in the audit table.
   This is a one-off, not a per-generation fetch.
2. **Run time (subagent).** The flattened workflows ship **without** the
   templates' in-graph LLM expansion nodes (`TextGenerate…` in Krea2 /
   Stable Audio 3 / LTX templates — dropped to avoid needing a local LLM in
   every graph). Their job is done instead by the **`comfyui-prompter`**
   subagent, which carries the per-model-family prompt dialects (natural
   language vs tag soup, video timed-shots + `Audio:` line, song
   tags+lyrics). The main agent calls it whenever quality depends on prompt
   wording — batches, styles, emotional songs, video clips, edit
   instructions — then passes its output verbatim to the MCP tool.
3. **No-prompt workflows** (`remove_background`, Kokoro preset choice) skip
   prompting entirely; Kimodo motion text and VoxCPM2 voice descriptions are
   currently written by the main agent (the subagent has no dialect section
   for them yet — see the Prompting column).

Fetch-official-at-prompt-time only when adding a *new* model whose dialect is
unknown — then add its dialect to the subagent instead of re-fetching per run.

## Audit (2026-12-22, against workflow_templates@main)

| Workflow | Official source | Verdict | Deviations / notes | Prompting (skill / subagent) |
|---|---|---|---|---|
| `generate_image_krea2` | `image_krea2_turbo_t2i.json` | ✅ Official core | • Identical sampler (8 / CFG 1 / euler / simple), models, VAE<br>• Dropped optional darkbrush-LoRA + LLM-expansion branches<br>• Server file in `krea2\` subfolder (same basename) | `comfyui-prompter` — natural-language dialect; *replaces* the template's dropped LLM-expansion node |
| `generate_image_zimage` | `image_z_image_turbo.json` | ✅ Exact | • Byte-equivalent settings: bf16, AuraFlow 3, 8 / CFG 1 / res_multistep, `ConditioningZeroOut`<br>• `zimage\` subfolder only | `comfyui-prompter` — Z-Image / FLUX-class dialect |
| `generate_texture_seamless` | — no template in workflow_templates; Krea2 template settings + **core** `SeamlessTiling`/`SeamlessTilingVAE` nodes (ComfyUI PR #18431) | 🟡 Core-node method (verified) | • Model+VAE patched to wrap edges during generation — texture is born seamless, **no mirror/wrap-blend post-process** (mirror method tested 2026-12-24 and rejected: visible symmetry/banding on smooth textures; server pack node `Image Seamless Texture` also tested worse)<br>• Sampler = official Krea2 template (8 / CFG 1 / euler / simple)<br>• Verified: 10 cozy textures generated + 3×3 tiling proof clean | `comfyui-prompter` — flat top-down full-frame texture dialect (edge-to-edge, no scene/vignette), see `prompter-image` seamless section |
| `generate_audio_stable3` | `audio_stable_audio_3_medium.json` | ✅ Official core | • 8 / CFG 1 / lcm, t5gemma encoder<br>• 60 s latent = template default<br>• Dropped LLM prompt-expansion / length logic; `seconds` fixed 60 (v2: expose) | `comfyui-prompter` (audio) — single descriptive prompt; template's LLM expansion + length logic dropped |
| `generate_song_acestep15` | `audio_ace_step1_5_xl_sft.json` | ⚠️ Sampler exact, constants agent-set | • 50 steps / CFG 7 / AuraFlow 3 identical<br>• Duration agent-fixed **60 s** (template 120)<br>• BPM 100 / C major / en hardcoded<br>• Save mp3 vs template flac | `comfyui-prompter` (song) — `tags` + section-tagged `lyrics` |
| `generate_song` (stock, upstream) | `audio_ace_step_1_t2a_song.json` | ✅ Official-derived | • Upstream-fork file: SD3 shift 5, tonemap, 50 steps<br>• Model absent on server; superseded by ACE-Step 1.5 | `comfyui-prompter` (song) — superseded tool |
| `generate_video_h3` | `video_minimax_h3_t2v.json` | ⚠️ Official-derived, simplified | • Core sampling matches (res_multistep / simple, CFG 1, 20 steps)<br>• Agent-flattened `KSampler` replaces `SamplerCustomAdvanced` + `BasicGuider` / `BasicScheduler`<br>• Turbo-LoRA branch dropped<br>• Model variant: server `pruned_fp8_scaled` + VAE `fp16` vs current template `pruned_int8_convrot` + VAE `int8_convrot` (quant-only swap)<br>• Length 124f agent-fixed | `comfyui-prompter` (video) — timed shots + `Audio:` line, required for native audio |
| `generate_video_h3_i2v` | `video_minimax_h3_i2v.json` | ⚠️ As H3 T2V | • Same simplifications as H3 T2V<br>• `first_frame` wired direct from `LoadImage` (no official 0.9 MP `ImageScaleToTotalPixels`)<br>• Canvas params stretch instead — documented tradeoff | `comfyui-prompter` (video) — as T2V, framed around the first frame |
| `generate_video_ltx25` | `video_ltx2_5_t2v.json` | ⚠️ Structure exact, sigmas intentional deviation | • All nodes/settings official (DualCFGGuider 1/1, euler_ancestral, tiled decode)<br>• **Except** densified HQ ManualSigmas (16+9 vs official 8+3) — A/B-tested sharper, decision-logged 2026-12-21<br>• Canvas 640×360 → ×2 upscale, 121f agent-fixed<br>• LLM-prompt branch dropped | `comfyui-prompter` (video) — timed shots + `Audio:` line; negative prompt hardcoded from official template |
| `generate_video_ltx25_i2v` | `video_ltx2_5_i2v.json` | ⚠️ As LTX T2V | • I2V chain exact: resize longer-dim 1536 lanczos → `LTXVPreprocess` 18 → `LTXVImgToVideoInplace` 0.7 / 1.0<br>• Same sigma deviation as T2V | `comfyui-prompter` (video) — as T2V, framed around the first frame |
| `edit_image_klein` | `image_flux2_klein_image_edit_4b_base.json` **settings** + `..._4b_distilled.json` **VAE** | ⚠️ Hybrid — verified, do not touch casually | • Flux2Scheduler 20 + CFGGuider 5 + empty-text negative + `ReferenceLatent` = **base** template<br>• `flux2-vae.safetensors` = **distilled** template's VAE (base uses `full_encoder_small_decoder`)<br>• Model bf16 `flux-2-klein-4b` vs templates' fp8 files<br>• Verified working (identity test passed) — any change needs a fresh A/B | `comfyui-prompter` — edit-instruction phrasing with explicit identity preservation (no dedicated dialect section yet) |
| `edit_image_qwen` | `image_qwen_image_edit_2511_int8.json` | ✅ Exact | • Settings identical to fp8mixed template (40 steps / CFG 4 via template switch, AuraFlow 3.1, CFGNorm, `index_timestep_zero`)<br>• Filename matches int8 template exactly<br>• Lightning-LoRA branch dropped (not installed) | `comfyui-prompter` — edit-instruction phrasing with explicit identity preservation (no dedicated dialect section yet) |
| `remove_background` | `utility_birefnet_remove_background.json` | ✅ Official core | • Load → model → `RemoveBackground` → `InvertMask` → `JoinImageWithAlpha`<br>• Preview nodes dropped (API format) | — none (image input only, no prompt) |
| `generate_motion_kimodo` | Pack example `ComfyUI-Kimodo/workflows/kimodo-basic.json` | ✅ Pack-proven (fixed in audit) | • Same nodes as pack example<br>• `diffusion_steps` corrected **50 → 100** (was agent-guessed), retested 2026-12-22<br>• `Preview3D` dropped; BVH+NPZ export kept | — main agent (no prompter section); period-separated motion segments, pack-example style |
| `text_to_speech_kokoro` | — none (pack ships no example workflow) | 🟡 Agent-designed | • Minimal `KokoroSpeaker` → `KokoroGenerator` → save wiring on pack defaults (speed 1.0, English)<br>• Verified output | — none; user supplies `text` + preset `voice` name |
| `text_to_speech_voxcpm2` | Pack example `ComfyUI-VoxCPM2/example_workflows/VoxCPM2-example.json` (TTS node) | 🟡 Pack-derived, agent-tuned defaults | • CFG 2 / 10 timesteps match pack example<br>• `max_tokens` 4096 (pack 1024), `normalize_text` true (pack false) — agent choices for longer / normalized text | — main agent crafts `voice_description` (no prompter TTS section); `text` supplied by user |
| `basic_api_test` | Upstream SD1.5 example | — | • Test fixture only; no `PARAM_*`, not registered as a tool<br>• Out of audit scope | — n/a (test fixture) |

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
