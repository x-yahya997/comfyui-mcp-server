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

## Audit — workflow provenance

The full per-workflow audit table (official template source, verdicts,
deviations — audited 2026-12-22 against `workflow_templates@main`) lives in
[`WORKFLOW.md`](WORKFLOW.md). Keep it updated there whenever a workflow's
provenance or deviations change; do not duplicate it here.

## Verification checklist (new or changed workflow)

1. `/object_info` check: every `class_type` exists, input names valid, enums legal,
   model filenames present in the matching loader lists.
2. `WorkflowManager` loads the file and registers the expected tool + parameters.
3. One live test generation on the server; copy the output into `outputs/` locally and
   actually inspect it (image view / audio play / video metadata).
4. `py -3.10 -m pytest tests -q` passes.
5. Update the audit table in `WORKFLOW.md` + `docs/MODEL-RESEARCH.md` (workflow table + decision log)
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
