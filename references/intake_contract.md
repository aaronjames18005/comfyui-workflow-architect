# Intake contract

Use this to turn what the user gives the skill into a planning job. The skill plans and verifies on paper; it does not run ComfyUI, install models, or generate media.

## Trigger gate

Use this skill only when at least one signal is present:

- The user names ComfyUI, Easy Installer, or a ComfyUI workflow file.
- The user supplies node names, model filenames, model folders, or a ComfyUI screenshot.
- The request is to choose ComfyUI models, nodes, settings, prompts, downloads, or troubleshooting from the documented playlist.

Do not use this skill for generic image or video generation, Midjourney, ordinary Stable Diffusion questions, or model release news unless the request is tied to ComfyUI.

## User-provided fields

| Field | Required | Accepted forms | What the skill does |
|---|---|---|---|
| Goal and output | Yes | Plain goal, sample image/video, “make X”, “fix Y” | Matches intent to `fast_lookup.md`, then selects a workflow from `workflow_catalog.md` |
| Environment | No | ComfyUI version, OS, GPU/VRAM, Desktop/Cloud/portable, hardware fit request JSON | Adds preflight checks, hardware fit tiers, and VRAM caveats; if missing, marks environment as assumed |
| Installed inventory | No | List of model files, node packs, Manager screenshot, `extra_model_paths.yaml` | Marks availability as `E3 local inventory`; never claims a model is installed from notes alone |
| Source assets | Conditional | Prompt, reference image, first/last frame, mask, product photo | Chooses text-to-image, edit, inpaint, video, or upscale workflow; names missing asset if it would change the graph |
| Workflow JSON | No | `.json` file, pasted JSON, path to workflow | Detects UI or API format with `workflow_format.md`; uses exact node types/titles and links; preserves original; see `wiring_format.md` |
| Node definitions | No | Saved `/object_info` JSON, local node snapshot | Classifies as `E3 local inventory`; can support `V2` when supplied; see `object_info_usage.md` |
| Server response | No | Saved prompt response JSON with `prompt_id` | Can support `V3`; never treated as `X1` execution proof; see `validation_status.md` |
| New evidence | No | Video link, timestamped transcript, screenshot, OCR, model card, docs | Classifies with `evidence_status.md`; routes upgrades through `upgrade_path.md` |
| Run result | No | Success output, error log, screenshot, settings used | Marks the plan `E4 user-run verified` and `X1` or `X2` only after a successful report; see `verification_contract.md` |
| Constraints | No | Offline, no paid API, licence limit, time budget, batch size | Filters out paid or unsupported options and records the limit in warnings |

## Modes

- **Mode A — Goal only:** proceed with assumptions, label them, return a plan and verification contract. Do not block on an intake form.
- **Mode B — Inventory supplied:** add preflight checks for exact files and nodes.
- **Mode C — Workflow JSON supplied:** ground the graph in the supplied JSON; do not invent wiring.
- **Mode D — Run result supplied:** update evidence and execution status; promote only with E4, X2, and V2 or V3.
- **Mode E — New model or evidence supplied:** classify evidence, compare to closest documented workflow, and propose a variant, not a replacement.
- **Mode F — Validation requested:** parse supplied JSON, use supplied node definitions and response JSON, and report a V0–V3 result; submit no prompts.
- **Mode G — Structured spec requested:** use `structured_spec.md` to create or check a manifest; keep every unsupported value missing or `null`.
- **Mode H — Hardware fit requested:** use `hardware_fit.md` to check GPU/VRAM and candidate models; report fit-only order and never write quality, speed, compatibility, or measured-memory claims.

## Intake template

Show this only when the user asks what to provide, or when the request is complex enough that assumptions would be broad:

```text
Goal/output:
ComfyUI version / install type:
OS, GPU, VRAM:
Installed models and node packs:
Source assets:
Workflow JSON:
Saved object info JSON, if any:
Saved server response JSON, if any:
New evidence or links:
Run result, if any:
Hardware fit request JSON, if any:
Constraints:
```

## Hard gates

- Never treat a transcript, OCR, or registry row as proof that a model is installed.
- Never treat a proposed graph as verified because it is well formed.
- Never call `POST /prompt` or any other ComfyUI execution endpoint.
- Never raise `V2` without supplied node definitions or `V3` without a supplied server response and node definitions.
- Never set `X1` or `X2` from a validator output or server response.
- Never treat `F1` planning bands or `F2` supplied requirements as measured VRAM, compatibility proof, or `E4` evidence.
- Never promote an unknown model or workflow to the default without `E4`, `X2`, and `V2` or `V3`.
- Never ask the user to supply secrets or API keys; paid nodes stay optional and labelled.

## What the user provides versus what the skill does

The user supplies facts, files, and run results. The skill supplies workflow selection, exact wiring tables, model/file placement, settings, prompts, read-only validation, preflight checks, warnings, and a verification contract. The user runs ComfyUI and reports back; the skill updates status and promotes only with E4, X2, and V2 or V3.
