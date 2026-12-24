# Model Research & Tracking

_Last updated: 2026-12-19 · Server: remote ComfyUI `10.0.0.2:8188` (RTX 4090 24 GB, ComfyUI 0.49.3)_

Selection criteria (set by owner):

- **Local only** — weights run on our own GPU; no cloud/API credits.
- **License filter** — permissive or commercial-allowed only. Models that are
  non-commercial-only are excluded regardless of quality.
- **Prefer high-variant distilled checkpoints** (Turbo/fast presets) for the
  MCP toolset; older generation models are excluded from tools (files stay
  on the server — exclusion is tool-level, reversible from git history).

Status column key: ✅ installed + workflow + verified · 🧪 installed, no
workflow yet · ⬇️ candidate to download · ⛔ excluded (license) · 🗄️ legacy

## Image generation

| Model | Released | Size / variant | License | RTX 4090 fit | Quality signal | On server? | MCP workflow | Status / decision |
|---|---|---|---|---|---|---|---|---|
| **Krea 2 Turbo** | Jun 2026 | 12B, fp8_scaled 13.1 GB | Krea Community (revenue-gated) | Yes (~13 s/img) | Top group in same-prompt tests; most “finished” photoreal | ✅ fp8 + Realism INT8 + 5 community mixes | ✅ `generate_image_krea2` | ✅ **Primary image tool** (verified 18.6 s cold incl. load) |
| **Z-Image Turbo** | Nov 2025 | 6B distilled, bf16 12.3 GB | Apache-2.0 | Yes (16 GB+) | AA Elo 936; ~4.5 s/img measured | ✅ bf16 + anime distill fp8 | ✅ `generate_image_zimage` | ✅ Secondary (fast, license-clean) |
| FLUX.2 Klein 4B | Jan 2026 | 4B distilled, 4 steps | Apache-2.0 | Yes (~13 GB) | AA Elo 839; fastest (~1–4 s); gen+edit | ✅ | ❌ | 🧪 Candidate (editing use-case) |
| FLUX.1 dev | 2025 | 12B bf16 in `unet/` | FLUX Non-Commercial (outputs OK) | Requires fp8/offload | Legacy anchor; huge LoRA ecosystem | ✅ | ❌ | 🧪 Legacy; prefer Klein 4B |
| Ming-Image-0.2-Design | Nov 2026 | 6B DiT + Ling encoder (INT8 stack ≈26 GB) | MIT | Yes w/ INT8/W4A8 | **#1 open AA Elo 1094** — but design/poster/text-layout specialist, RGBA output | ❌ | ❌ | ⬇️ Only if design/text work is needed |
| Qwen-Image-2.1 (+Turbo) | Sep/Oct 2026 | 7B DiT + 8B encoder, 8-bit ≈17–21 GB peak | Research (non-commercial) | Yes 24 GB | Highest arena score of any open model | ❌ (VAE only) | ❌ | ⛔ Excluded (license) |
| Qwen-Image-2512 | Dec 2025 | 20B | Apache-2.0 | Marginal (quant/offload) | Elo ~911; typography strong | ❌ | ❌ | ⬇️ Commercial fallback if Qwen needed |
| Anima (base/preview3/turbo) | 2026 | ~4 GB each | Per model card | Yes | Anime-focused community models | ✅ ×3 | ❌ | 🧪 Untested |
| SDXL finetunes (16 ckpts: Juggernaut XL, RealVisXL, Illustrious, Pony, Playground v2.5, …) | 2023–2025 | 6.6 GB each | Various (mostly open) | Yes | Superseded by models above for general work | ✅ | ❌ excluded | 🗄️ `generate_image` workflow removed in fork; files untouched on server |
| HunyuanImage 3.0 | 2026 | 80 GB class | Per card | No (comfortably) | Data-center class | ❌ (44.7 GB distil sits in `_undefined\`, loader-invisible) | ❌ | ⛔ Not practical here |

## Audio generation

| Model | Released | Variant used / available | License | RTX 4090 fit | Quality signal | On server? | MCP workflow | Status / decision |
|---|---|---|---|---|---|---|---|---|
| **ACE-Step 1.5 XL SFT** | Apr 2026 (XL) | 4B, 50 steps/CFG 7 template | MIT (commercial OK) | Yes (~20 GB w/o offload; measured ~30 s/60 s song) | Between Suno v4.5–v5 by vendor metrics; best lyric adherence in class tests | ✅ sft bf16 + Qwen encoders + VAE | ✅ `generate_song_acestep15` | ✅ **Primary vocal-song tool** (verified) |
| ACE-Step 1.5 XL Turbo | Apr 2026 | 8-step distilled | MIT | Yes | ~6× faster sketching/auditions | ❌ | ❌ (same workflow, cfg/steps differ) | ⬇️ Optional download for seed auditions |
| ACE-Step 1.5 XL Base | Apr 2026 | 50 steps | MIT | Yes | Max diversity | ❌ | ❌ | ⬇️ Optional |
| **Stable Audio 3 Medium** | May 2026 | Post-trained, 8 steps/CFG 1/lcm | Commercial-licensed (check Stability community terms) | Yes (measured 10.6 s/60 s song) | **#1/9 quality metrics** in Jun 2026 eval; only model that obeys tempo/key prompts (61%/64%) | ✅ + Medium **Base** + Small-SFX | ✅ `generate_audio_stable3` | ✅ **Primary instrumental/SFX tool** (verified; LRA 6.4 LU vs ACE 2.3–3.5) |
| Stable Audio 3 Small-SFX / Small-Music | May 2026 | ≤2 min; SFX runs on CPU | As above | Yes | Loop/SFX specialist | ✅ Small-SFX (Small-Music ❌) | ⚠️ via checkpoint swap in SA3 workflow | 🧪 Verified via test mutation (5 s sword SFX, 3.2 s) |
| YuE2-3B | Sep 2026 | Native ComfyUI, ~11 GB peak | **CC BY-NC 4.0** | Yes | Best lyric fidelity; full 5-min songs | ❌ | ❌ | ⛔ Excluded (non-commercial) |
| MiniMax Music 3 | Aug 2026 | ≤5 min, <24 GB | Community terms (credit/revenue conditions) | Yes | Strong vocals | ❌ | ❌ | ⛔ Deprioritized (license conditions), native template exists |
| ACE Music v1 Flash | 2026 | — | Revenue-capped service terms | Yes | Perfect lyric retention in Dec 2026 test | ❌ | ❌ | ⛔ Deprioritized (license conditions) |
| HeartMuLa-oss-3B | 2026 | Custom nodes required | Apache-2.0 | Yes (~12 GB bf16) | Good multilingual lyrics, slower (~80 s/2 min) | ❌ | ❌ | ⬇️ Candidate if multilingual songs needed |
| DiffRhythm 2 | 2025 | Full-length, Apache DiT | Decoder under Stability license (<$1M/yr) | Yes | Tight lyric alignment | ❌ (custom node stale since Nov 2025) | ❌ | ⬇️ Low priority |
| MusicGen | — | Instrumental only | Weights CC BY-NC | Yes | Legacy | ❌ | ❌ | ⛔ Excluded (license + superseded) |

## Background removal (game-dev cutouts)

| Model | License | Quality signal | On server? | MCP workflow | Status / decision |
|---|---|---|---|---|---|
| **BiRefNet (standard)** | MIT | **93.5** on Oct 2026 open benchmark (100 photos, ground-truth alpha) | ✅ 444 MB in `models/background_removal/` | ✅ `remove_background` (1024 inference) | ✅ **Primary** — verified RGBA cutout (62.9% transparent, clean whisker edges, 1.2 s warm) |
| BiRefNet HR | MIT | 94.6 (2048 inference) | ❌ (no core-repackaged safetensors identified) | Same workflow (res 2048) | ⬇️ Quality upgrade path |
| BiRefNet HR-Matting | MIT | **95.1 — #1 open benchmark**; true semi-transparency (glass/smoke/veil) | ❌ | Same | ⬇️ Best for transparent materials |
| Lucida | MIT | Top for glass/text-logo/line-art; drops white cards | ❌ (in Comfy-Org/BiRefNet repo) | Same loader (swap filename) | ⬇️ Second model for design assets |
| BiRefNet v2 (4 ckpts) | MIT code; DINOv3 weights have own license | Mid-pack in Dec 2026 tests; general weights unpublished | ❌ | Core loader (future) | 🧪 Revisit when general ckpt ships |
| BEN2 | MIT (base) | 86.4 benchmark; most flyaway hairs kept | ❌ | ❌ (custom nodes) | ⬇️ Optional |
| Bria RMBG-2.0 | **CC BY-NC 4.0** | 92.4 | ❌ | ❌ | ⛔ Excluded (license) |
| Rembg u2net/isnet family | MIT-ish | Grey fringe/residue; benchmark tail | ❌ (would auto-download) | ❌ | 🗄️ No reason to use in 2026 |

Notes: `RemoveBackground` (core) outputs a *background* mask — workflow
inverts it before `JoinImageWithAlpha`. Single salient subject per image
(dichotomous segmentation): props not classified as subject are dropped.

## Text-to-speech / voice generation

| Model | License | Strength | On server? | MCP workflow | Status / decision |
|---|---|---|---|---|---|
| **Kokoro-82M** | Apache-2.0 | 54 preset voices, ~8 languages, CPU-capable, instant | ✅ via `comfyui-kokoro` pack (ONNX auto-download) | ✅ `text_to_speech_kokoro` (`text` + `voice`, e.g. `af_heart`) | ✅ **Preset-voice narration** (verified: 6.9 s mono 24 kHz test line) |
| **VoxCPM2** | Apache-2.0 | Voice *design* from text description + controllable/ultimate cloning, 30 languages, 48 kHz | ✅ via `ComfyUI-VoxCPM2` pack; weights pre-downloaded to `models/tts/VoxCPM/VoxCPM2/` (4.6 GB + 377 MB AudioVAE) | ✅ `text_to_speech_voxcpm2` (`text` + `voice_description`) | ✅ **Characters/voiceover** (verified: 7.0 s mono 48 kHz, −21.5 LUFS clean peaks) |
| Qwen3-TTS | Apache-2.0 | Fast, lowest error rate in clone tests (1.4%) | ❌ | ❌ | ⬇️ Candidate; ComfyUI node support unclear |
| ZONOS3-Mini | Apache-2.0 (weights) | Newest (Nov 2026): cloning from ≤60 s ref, no transcript, 43 languages, fastest RTF measured | ❌ | ❌ (`comfyui-zonos3` pack exists, young) | 🧪 Revisit if cloning needs grow |
| CosyVoice 3 (0.5B) | Apache-2.0 | Streaming (~150 ms), cross-lingual cloning | ❌ | ❌ | ⬇️ Candidate |
| Chatterbox (Turbo/Multilingual) | MIT | Easy cloning | ❌ | ❌ | ⛔ Retired Aug 2026 upstream + PerTh-watermarked output |
| F5-TTS / OmniVoice / XTTS-v2 / Fish S1-mini | CC-BY-NC weights | — | ❌ | ❌ | ⛔ Excluded (non-commercial weights) |
| IndexTTS-2.5, Fish Drama 3, MiniMax Music 3 (speech) | Conditional (revenue/user caps) | — | ❌ (cloud partner nodes only for Fish/ElevenLabs/HeyGen) | ❌ | ⛔ Deprioritized (license conditions / credits) |

Server note: the only TTS nodes bundled with ComfyUI core are cloud API
partner nodes (ElevenLabs, FishAudio, HeyGen, ByteDance, Breeze) — excluded
by the no-credits criterion. Kokoro/VoxCPM2 packs were installed as custom
nodes via SSH; ComfyUI restart via the `OpenCodeComfyUI` scheduled task.

## Motion generation (text → 3D motion)

| Model | License | On server? | MCP workflow | Status / decision |
|---|---|---|---|---|
| **NVIDIA Kimodo** (SOMA-RP-v1.1) | Code Apache-2.0; checkpoints NVIDIA Open Model; encoder = Meta Llama 3.1 LLM2Vec (Meta license) | ✅ Standalone runtime in `E:\AITools\Houdini_Assistant\rt\kimodo\` (own venv, model 1.1 GB + merged encoder 14.3 GB + adapters) **and** ComfyUI pack `ComfyUI-Kimodo` with weights junctioned in (no re-download) | ✅ `generate_motion_kimodo` | ✅ Verified both ways: standalone job API (BVH 280 KB + NPZ 783 KB) and inside ComfyUI (preview + BVH 545–677 KB + NPZ, ~7–30 s). **BVH is primary output** (retarget in engine); NPZ exported too; FBX deferred (needs fbxsdkpy + a Mixamo character file). Encoder local via `TEXT_ENCODERS_DIR` → ARDY bundle + `TEXT_ENCODER_MODE=local` user env vars. SMPLX-RP variant is NVIDIA R&D license — avoid. |
| HY-Motion 1.0 / Lite (Tencent) | Per model card | ✅ In second install `E:\AITools\ComfyUI_py311` (`ComfyUI-HY-Motion1` pack + ckpts 4.0 GB/1.8 GB + Qwen3-8B GGUF encoder) | ❌ | 🧪 Alternative motion model already on disk (different ComfyUI instance) |
| ARDY-Core-RP (Houdini Assistant runtime) | Per bundled runtime | ✅ `Houdini_Assistant\rt\ardy\` (denoiser/tokenizer + LLM2Vec encoder) | ❌ | 🧪 Related motion stack; shares Llama-3 LLM2Vec encoder family with Kimodo |

Other `E:\AITools` stores (outside `ComfyUI_windows_portable`): `ComfyUI_py311`
(10.8 GB, HY-Motion install), `Houdini_AI_Assistant_0.2.0` (11.1 GB) and
`Houdini_Assistant` (69.2 GB: **Kimodo** + ARDY + GEMX — SAM-3D-Body, ViTPose,
MHR/SOMA assets — + VIPE), plus the portable archive `ComfyUI_windows_portable_nvidia.7z` (2.0 GB).

## Video generation

| Model | License | On server? | MCP workflow | Status / decision |
|---|---|---|---|---|
| **MiniMax H3** (FL2VA + Ref2VA pruned fp8/int8) | Community License — territory excludes US/EU/UK/Korea; >$20M revenue needs authorization; commercial UI credit required (check before commercial use) | ✅ All checkpoints + video/audio VAEs + Qwen3-VL-32B encoder + turbo LoRAs | ✅ `generate_video_h3` + `generate_video_h3_i2v` | ✅ **Primary video tool (verified)**: 864×480, 124 frames/5.17 s, H.264 + AAC 32 kHz stereo, **142 s measured here** (20 steps/CFG 1/res_multistep). Literature warm times at 720p are slower (~217 s on 5090, ~310 s ComfyUI fp8 on 4090) — H3 is the quality option, not the speed one (Reddit consensus: fewer rerolls, better motion/lip-sync) |
| LTX-2.5 (distilled int8) | LTX-2 Community (paid above $10M revenue) | ✅ Downloaded by owner 2026-12-19 into `models\_undefined\`, then relocated to registered folders (diffusion_models/text_encoders/vae/latent_upscale_models + audio VAE copy in checkpoints) — verified visible in all loaders | ✅ `generate_video_ltx25` + `generate_video_ltx25_i2v` | ✅ **Verified 2026-12-21**: 47.3 s cold T2V for 1280×704/121f two-stage (8+3 steps) vs H3 125.6 s at 864×480 — LTX is the speed option; audio 48 kHz, −19.7 LUFS, TP +2.0 dBTP (master in post for finals). I2V verified 40.5 s same preset. **HQ densified sigmas** (16+9 steps, 56.8 s I2V) now default in both workflows: sharper eyes/fur vs standard, still more composition drift than H3 at equal prompt. **Dev single-stage test** (dev int8, LTXVScheduler 30 steps, DualCFG 3/1, full-res): 181 s, frame blurry/smeared — worse than distilled HQ; proper Dev HQ path is two-stage + distilled LoRA-450 + MultimodalGuider (not installed), not a checkpoint swap | ⬇️ **Speed candidate — audited 2026-12-19:** "~24 s warm" is real but best-case: Atomic Chat measured 24.6 s warm on RTX 4090 (1280×704, 121f, distilled int8 8+3 steps, model resident, peak 23.5 GiB / 40 GB RAM); cold ~40 s. Real-world telemetry (SimpliGen, 115×4090s) shows LTX I2V 5 s at 1920×1088 median ~79 s and H3 R2V 5 s at 864×480 median ~216 s. LTX advantage = distilled schedule + half-res first pass (~9× less token-step work), not faster per-step core. Quality trade-off: more rerolls, weaker lip-sync/product geometry (Atomic/Reddit reports) |
| Wan 2.2 TI2V-5B | Apache-2.0 | ❌ (nodes only) | ❌ | ⬇️ License-cleanest candidate; silent, slower (~140–170 s warm) |
| HunyuanVideo 1.5 | Tencent Community (excl. EU/UK/Korea) | ❌ (nodes only) | ❌ | ⛔ Deprioritized (territory + very slow 720p) |

### LTX-2.5 download checklist (owner-downloaded 2026-12-19 — agent does not fetch/wait)

Status 2026-12-21: all files downloaded by owner into `models\_undefined\`
(not a registered loader folder — files there are invisible to loaders).
Agent relocated them to the registered folders below; verified in
`UNETLoader` / `CLIPLoader` / `VAELoader` / `LatentUpscaleModelLoader`.

Source: `Lightricks/LTX-2.5` on Hugging Face (distilled int8 stack). Target root:
`E:\AITools\ComfyUI_windows_portable\ComfyUI\models\`.

| File | Size | Destination |
|---|---|---|
| `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` | 20.03 GB | `diffusion_models\` |
| `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | 14.32 GB | `text_encoders\` |
| `ltx-2.5-video-vae-bf16.safetensors` | 1.37 GB | `vae\` |
| `ltx-2.5-audio-vae-bf16.safetensors` | 0.34 GB | `vae\` **and copy to** `checkpoints\` (some LTX loaders look there) |
| `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors` | 0.93 GB | `latent_upscale_models\` (two-stage template) |
| `ltx-2.5-latent-temporal-upscaler-x2-bf16-1.0.safetensors` | 0.24 GB | `latent_upscale_models\` (optional, two-stage) |

Resolve URL pattern: `https://huggingface.co/Lightricks/LTX-2.5/resolve/main/<path above>`.
Do **not** download the dev/bf16 transformer (20 GB dev int8 / ~42 GB bf16) — distilled int8 is the 4090 pick.
After download: tell the agent; it will build the flat MCP workflow (`UNETLoader → ModelSamplingLTXV → CLIPLoader(type ltxv) → EmptyLTXVLatentVideo + LTXVEmptyLatentAudio → ConcatAV → SamplerCustomAdvanced (LTXVScheduler 8 steps → spatial upscale → 3 steps) → SeparateAV → VAEDecode + AudioDecode → CreateVideo`) and test a 5 s clip.

## Character / subject consistency (reference-image workflows)

| Approach | Nodes/models on server | License | Status |
|---|---|---|---|
| **FLUX.2 Klein 4B edit** (native multi-reference) | ✅ Core nodes (`ReferenceLatent`, `Flux2Scheduler`); bf16 transformer + Qwen3-4B encoder present; `flux2-vae` (336 MB) downloaded 2026-12-21 | Klein 4B Apache-2.0 | ✅ **Primary** — `edit_image_klein` verified: reference cat → wizard-hat library scene, identity/markings preserved (27.8 s cold). Output size follows reference (~1MP scale). Multi-reference chaining (extra `ReferenceLatent`+`VAEEncode` pairs) is the v2 path for character sheets |
| Qwen-Image-Edit (2511) | ✅ `TextEncodeQwenImageEditPlus`; `qwen_image_edit_2511_int8_convrot` (19.09 GiB, owner-downloaded 2026-12-22, moved from `_undefined\` → `diffusion_models\`) + `qwen_2.5_vl_7b_fp8_scaled` (8.74 GiB → `text_encoders\`) + `qwen_image_vae` (already present) | Apache-2.0 (2511) | ✅ **Quality path** — `edit_image_qwen` verified: hero cat → wizard-hat library scene in 80 s incl. model load; collar/bell, markings and green eyes preserved more faithfully than Klein (Klein drifted). Int8_convrot chosen by owner over fp8mixed; loads natively on ComfyUI 0.49.3. Multi-ref (`image2`/`image3` on Plus node) is the v2 path |
| PuLID / InstantID / IP-Adapter FaceID | ❌ Packs not installed (IP-Adapter model files exist; PhotoMaker nodes present, model absent) | InsightFace models research-only — conflicts with commercial criteria | ⛔ Deprioritized/excluded |
| Character LoRA (train on Klein/Qwen refs) | Training nodes exist in packs | — | ⬇️ Long-term option for a recurring character across many shots |
| H3 Ref2VA / LTX I2V (video-side consistency) | ✅ Ref2VA checkpoint installed; LTX I2V verified | H3 territory limits apply | 🧪 Use Klein stills as first frames/references for multi-shot video |

Pipeline: hero still (approved once) → Klein edit per scene (same reference every time; branch from originals, never from outputs, to avoid drift compounding) → I2V animate each approved still (LTX draft / H3 final).

## MCP workflow status in this fork

Template provenance for every workflow (official template source, verdicts, deviations) is audited in [`WORKFLOW.md`](../WORKFLOW.md); the template-first mandate itself is in [`AGENTS.md`](../AGENTS.md).

| Tool | Workflow file | Backend model | Verified | Notes |
|---|---|---|---|---|
| `generate_image_krea2` | `generate_image_krea2.json` | Krea 2 Turbo fp8 | ✅ 18.6 s cold | **Primary image tool**; pass width/height=1024 (repo default 512 is below its range) |
| `generate_texture_seamless` | `generate_texture_seamless.json` | Krea 2 Turbo fp8 + core SeamlessTiling/VAE patches | ✅ ~12 s/img @1024² | Born-seamless textures (edge-wrapped generation, no mirror post-process — mirror method rejected after A/B 2026-12-24). 10 cozy textures generated + 3×3 tiling proof clean |
| `generate_image_zimage` | `generate_image_zimage.json` | Z-Image Turbo bf16 | ✅ ~4–5 s warm | Secondary/fast |
| `remove_background` | `remove_background.json` | BiRefNet | ✅ 1.2 s warm | Input must be uploaded to ComfyUI `input/` first |
| `generate_song_acestep15` | `generate_song_acestep15.json` | ACE-Step 1.5 XL SFT | ✅ ~30 s/song | Fixed 60 s / 100 BPM / C major constants |
| `generate_audio_stable3` | `generate_audio_stable3.json` | Stable Audio 3 Medium | ✅ 10.6 s/60 s | Fixed 60 s; SFX via checkpoint+seconds mutation (v2: expose params) |
| `play_audio` | — (tool code) | — | ✅ MCP layer | Returns MCP `AudioContent`; Desktop timeline rendering unverified |
| `generate_motion_kimodo` | `generate_motion_kimodo.json` | Kimodo-SOMA-RP (ComfyUI pack, junctioned local weights) | ✅ 40 s incl. load @100 steps | Text→motion (5 s/segment, periods split segments); `diffusion_steps` corrected 50→100 to match pack example `kimodo-basic.json` in the 2026-12-22 template audit (see AGENTS.md); returns preview PNG asset — BVH/NPZ save to ComfyUI `output/` with timestamped names (fetch via `/view` by listing newest `kimodo_motion_*.bvh`) |
| `generate_video_h3` | `generate_video_h3.json` | MiniMax H3 FL2VA pruned fp8 | ✅ 142 s cold (864×480, 124f) | Text-to-video with native audio; pass width/height (multiples of 32); length fixed 124f ≈5.17 s |
| `generate_video_ltx25` | `generate_video_ltx25.json` | LTX-2.5 distilled int8 (two-stage) | ✅ 47.3 s cold standard sigmas; HQ sigmas default now (16+9 steps) | Fast text-to-video with 48 kHz audio; fixed 1280×720-class canvas (stage1 640×360 → x2 latent upscale → refine); no width/height params in v1 |
| `generate_video_ltx25_i2v` | `generate_video_ltx25_i2v.json` | LTX-2.5 distilled int8 (two-stage) | ✅ 40.5 s standard / 56.8 s HQ sigmas (1280×704 out) | Image-to-video: LoadImage → resize longer-dim 1536 → LTXVPreprocess → ImgToVideoInplace strengths 0.7/1.0 at both stages. Requires `image` uploaded to ComfyUI `input/` first. HQ sigmas default |
| `edit_image_klein` | `edit_image_klein.json` | FLUX.2 Klein 4B bf16 + Qwen3-4B + flux2 VAE | ✅ 27.8 s cold | Reference-image edit (single ref v1): LoadImage → scale 1MP → VAEEncode → ReferenceLatent → CFGGuider 5 → Flux2Scheduler 20 steps. Output size follows reference |
| `edit_image_qwen` | `edit_image_qwen.json` | Qwen-Image-Edit-2511 int8_convrot + Qwen2.5-VL 7B fp8_scaled + qwen_image VAE | ✅ 80 s incl. load (40 steps) | Official 2511 template flattened (single ref v1): LoadImage → FluxKontextImageScale → TextEncodeQwenImageEditPlus (pos/neg) → FluxKontextMultiReferenceLatentMethod(`index_timestep_zero`) → VAEEncode → KSampler euler/simple 40 steps CFG 4; AuraFlow shift 3.1 + CFGNorm. Output follows reference size. Lightning 4-step LoRA optional/not installed |
| `generate_video_h3_i2v` | `generate_video_h3_i2v.json` | MiniMax H3 FL2VA pruned fp8 | ✅ 145.8 s (640×640 test, 124f) | Image-to-video via `first_frame` (wire `last_frame` for first+last control); pass width/height multiples of 32 matching source aspect (first frame stretches to canvas) |
| `text_to_speech_kokoro` | `text_to_speech_kokoro.json` | Kokoro-82M (ONNX) | ✅ ~seconds warm (164 s first download) | Preset voices only; `voice` required (e.g. `af_heart`) |
| `text_to_speech_voxcpm2` | `text_to_speech_voxcpm2.json` | VoxCPM2 2B | ✅ 35.6 s cold / ~1 s cached | Voice design from `voice_description`; cloning node exists server-side but no workflow yet |
| `generate_song` (stock) | `generate_song.json` | ACE-Step v1 3.5B ckpt | ❌ model absent | Superseded by `generate_song_acestep15`; kept from upstream |
| `generate_image` (SDXL) | ~~`generate_image.json`~~ | SDXL ckpts | — | **Excluded in this fork** (restore from upstream commit `960b051` to re-enable) |

Other server inventory not yet workflow-backed: MiniMax H3 video ×4
(~20 GB each, +VAEs/LoRAs), Hunyuan3D 2.0/2.1, Anima ×3, FLUX.2 Klein 4B,
FLUX.1 dev (in `unet/`), SEEDVR2 upscaler, 41 LoRAs, ControlNets/IP-Adapters.

## Decision log

| Date | Decision | Rationale |
|---|---|---|
| 2026-12-19 | Krea 2 Turbo = primary image workflow; SDXL excluded from MCP toolset | Dec 2026 benchmarks + already-downloaded fp8 stack; exclusion is tool-level only, files untouched |
| 2026-12-19 | Z-Image Turbo kept as secondary | Fastest good Apache-2.0 option; verified workflow exists |
| 2026-12-19 | ACE-Step 1.5 XL SFT = primary vocal-song tool | MIT/commercial-clean; stock v1 workflow's checkpoint absent on server |
| 2026-12-19 | Stable Audio 3 Medium = primary instrumental/SFX tool | #1 instrumental quality + tempo/key adherence in Jun 2026 eval; checkpoints already present |
| 2026-12-19 | BiRefNet = primary background removal | Best MIT open benchmark family; core ComfyUI support; HR/matting variants tracked as upgrades |
| 2026-12-19 | YuE2, RMBG-2.0, Qwen-Image-2.1 excluded | Non-commercial/research licenses (owner criteria: no NC-only models, no credits) |
| 2026-12-19 | Kokoro + VoxCPM2 = local TTS tracks | Both Apache-2.0, ComfyUI node packs exist, no cloud/credits; cloud partner TTS nodes excluded |
| 2026-12-19 | Kimodo via standalone Houdini_Assistant runtime (no ComfyUI copy) | Already installed with merged Llama-3.1 encoder locally; verified BVH+NPZ export. ComfyUI integration deferred — junction existing weights if pursued |
| 2026-12-19 | Kimodo also integrated into ComfyUI (pack installed, weights junctioned, BVH primary) | Owner prefers in-ComfyUI; junction `models/Kimodo/Kimodo-SOMA-RP-v1` → existing v1.1 folder + ARDY encoder via env vars avoided ~15 GB re-download. FBX deferred (SDK + Mixamo file needed); motion quality identical in BVH (retarget in engine) |
| 2026-12-19 | MiniMax H3 = primary video tool (already installed); LTX-2.5/Wan tracked as download candidates | H3 fp8 stack + encoder/VAEs already on server, synced audio; license territory limits noted. LTX-2.5 fastest, Wan 2.2 cleanest license if downloads pursued |
| 2026-12-21 | LTX-2.5 HQ densified sigmas default (16+9 steps); Dev transformer download assigned to owner | Distilled HQ improves sharpness ~40% cost vs standard, still drifts more than H3 (owner A/B). Dev int8 is the remaining quality step but repo is HF-gated (browser download by owner; server curl gets 126-byte access-denied stub) |
| 2026-12-21 | LTX-2.5 Dev single-stage test rejected (guessed LTXVScheduler/CFG settings; blurry output) | Dev is not a drop-in distilled swap: proper path is two-stage HQ pipeline with distilled LoRA-450 + MultimodalGuider. Distilled HQ remains the LTX default; H3 remains quality primary |
| 2026-12-22 | Qwen-Image-Edit-2511 shipped as `edit_image_qwen` (int8_convrot build, owner-downloaded) | fp8mixed recommended for the 4090 but owner downloaded int8_convrot; same size/VRAM, loads natively on ComfyUI 0.49.3, verified end-to-end (80 s incl. load, identity preserved better than Klein on the hero-cat A/B). Klein stays the fast edit path; Qwen is the quality path |
| 2026-12-22 | Qwen multi-variant pipeline verified (Krea2 hero → 10 Qwen-Image-Edit scenes) | White fluffy cat hero generated with Krea2 (16 s), then 10 instruction edits from the same reference (~112 s each warm): identity (white long fur, blue eyes, pink nose) held in all 10 scenes incl. dynamic garden pose. This is the intended edit-model usage: one approved hero, branch every variant from the original, never edit an edit. Outputs in `outputs/consistency/white-cat/` |
| 2026-12-22 | Template-provenance audit of all workflows (`AGENTS.md`): template-first rule adopted; Kimodo steps corrected 50→100 | Every workflow diffed against `Comfy-Org/workflow_templates@main` (or pack example). Quant-variant filename swaps proven settings-neutral (paired Krea2/Qwen templates identical except `unet_name`); model-line variants (base/distilled/dev/turbo) are not. Findings: Klein edit is a verified hybrid (base settings + distilled-template VAE — leave alone without A/B), ACE 1.5 duration 60 s and LTX HQ sigmas are deliberate logged deviations, Kokoro is the only fully agent-designed workflow (no pack example exists) |

| 2026-12-24 | Seamless textures: generative SeamlessTiling method adopted; mirror wrap-blend rejected | Owner rejected mirror-blend set (visible symmetry/banding on smooth textures). A/B vs server `Image Seamless Texture` pack node also worse (centre-cross wash-out). ComfyUI core SeamlessTiling+SeamlessTilingVAE (PR #18431, supports Krea 2) patches model/VAE to wrap edges during sampling — shipped as `generate_texture_seamless`; 10 cozy textures regenerated, tiling proof clean |

## Open next steps

- [ ] SA3 workflow v2: expose `seconds` + checkpoint choice (Medium / Small-SFX) as parameters
- [ ] Download ACE-Step 1.5 XL Turbo for fast seed auditions (optional)
- [ ] Add Lucida (+ optionally BiRefNet HR-Matting) to `background_removal/`; A/B on glass/logo assets
- [ ] FLUX.2 Klein 4B workflow (fast gen + editing) — already downloaded
- [ ] Ming-Image-0.2 evaluation only if design/text/RGBA work appears
- [ ] MiniMax H3 / Hunyuan3D workflows if video/3D generation is requested
- [ ] VoxCPM2 cloning workflow (reference audio → `VoxCPM2_Clone`) once a consented reference clip exists
- [ ] Evaluate ZONOS3-Mini / Qwen3-TTS node maturity for cloning comparison
- [ ] (Optional) ComfyUI-Kimodo pack install with junctioned existing weights; MCP motion workflow (BVH/NPZ delivery)

## Sources (checked Dec 2026)

- Open Easel benchmark (Oct 2026): https://www.openeasel.app/benchmarks/background-removal
- 30-route ComfyUI bg-removal comparison (Aug 2026): https://tingyudeco.com/blog/comfyui-background-removal-30-way-comparison
- GPUWerk model guide (AA Elo, Dec 7 2026): https://gpuwerk.com/blog/local-image-generation-models/
- modl model guide (4090 measurements, Nov 2026): https://modl.pedroalonso.net/guides/choose-model-2026/
- ComfyUI docs — Krea 2: https://docs.comfy.org/tutorials/image/krea/krea-2 · BiRefNet: https://docs.comfy.org/tutorials/utility/remove-background-birefnet · Stable Audio 3: https://docs.comfy.org/tutorials/audio/stable-audio/stable-audio-3
- Transformer Lab SA3 vs ACE-Step vs DiffRhythm eval (Jun 2026): https://lab.cloud/research/beyond-fad-and-clap/
- Comfy blog — ACE-Step 1.5 XL (Apr 2026): https://blog.comfy.org/p/ace-step-15-xl-commercial-grade-music
- TTS clone benchmark (Dec 2026): https://terryl.in/en/blog/open-source-tts-voice-cloning · Local TTS roundup: https://freakyjolly.com/best-local-tts-models/ · License audit (Dec 18, 2026): https://dev.to/voiceen/which-open-source-tts-models-can-you-use-commercially-36oh
