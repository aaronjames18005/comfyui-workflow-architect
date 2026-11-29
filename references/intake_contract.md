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
| Environment | No | ComfyUI version, OS, GPU/VRAM, Desktop/Cloud/portable | Adds preflight checks and speed/VRAM caveats; if missing, marks environment as assumed |
| Installed inventory | No | List of model files, node packs, Manager screenshot, `extra_model_paths.yaml` | Marks availability as `E3 local inventory`; never claims a model is installed from notes alone |
| Source assets | Conditional | Prompt, reference image, first/last frame, mask, product photo | Chooses text-to-image, edit, inpaint, video, or upscale workflow; names missing asset if it would change the graph |
| Workflow JSON | No | `.json` file, pasted JSON, path to workflow | Uses exact node types/titles and links from the supplied file; preserves original; see `wiring_format.md` |
| New evidence | No | Video link, timestamped transcript, screenshot, OCR, model card, docs | Classifies with `evidence_status.md`; routes upgrades through `upgrade_path.md` |
| Run result | No | Success output, error log, screenshot, settings used | Marks the plan `E4 user-run verified` only after a successful report; see `verification_contract.md` |
| Constraints | No | Offline, no paid API, licence limit, time budget, batch size | Filters out paid or unsupported options and records the limit in warnings |

## Modes

- **Mode A — Goal only:** proceed with assumptions, label them, return a plan and verification contract. Do not block on an intake form.
- **Mode B — Inventory supplied:** add preflight checks for exact files and nodes.
- **Mode C — Workflow JSON supplied:** ground the graph in the supplied JSON; do not invent wiring.
- **Mode D — Run result supplied:** update verification status; promote only on a successful report.
- **Mode E — New model or evidence supplied:** classify evidence, compare to closest documented workflow, and propose a variant, not a replacement.

## Intake template

Show this only when the user asks what to provide, or when the request is complex enough that assumptions would be broad:

```text
Goal/output:
ComfyUI version / install type:
OS, GPU, VRAM:
Installed models and node packs:
Source assets:
Workflow JSON:
New evidence or links:
Run result, if any:
Constraints:
```

## Hard gates

- Never treat a transcript, OCR, or registry row as proof that a model is installed.
- Never treat a proposed graph as verified because it is well formed.
- Never promote an unknown model or workflow to the default without `E4 user-run verified`.
- Never ask the user to supply secrets or API keys; paid nodes stay optional and labelled.

## What the user provides versus what the skill does

The user supplies facts, files, and run results. The skill supplies workflow selection, exact wiring tables, model/file placement, settings, prompts, preflight checks, warnings, and a verification contract. The user runs ComfyUI and reports back; the skill updates status and promotes only after that report.
