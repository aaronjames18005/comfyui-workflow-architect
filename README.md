# ComfyUI Workflow Architect

A practical reference for planning ComfyUI graphs: which model to load, which nodes actually belong in the chain, which settings matter, and what to check before you call a workflow done.

This is hands-on material from a seasoned ComfyUI user. It reads the way a working setup log reads, not the way a tutorial reads. It comes from installing node packs, chasing VRAM and licence errors, comparing samplers on the same prompt, and rebuilding a graph after a model filename turned out to be different from the model name. Nothing here is a claim that a graph "works" on your machine until you have run it yourself.

## What it is for

Give an AI assistant a ComfyUI goal and this reference turns it into a concrete plan:

- an intake summary of what you actually supplied versus what was assumed
- a selected workflow with its evidence tier
- exact node labels and explicit `source.output -> target.input` wiring
- model filenames and the folders they belong in
- sampler, steps, CFG, scheduler, dimensions, frames and denoise settings
- validation from supplied workflow JSON and saved node definitions
- a verification contract with preflight checks and the smallest run report needed
- an optional structured specification when a machine-readable workflow contract is wanted

It is a planner. It does not launch ComfyUI, install models, generate media, submit prompts, or claim a graph is verified on paper.

## Repository layout

| Path | Contents |
|---|---|
| `SKILL.md` | Entry point: trigger gate, route selection, working method, output format |
| `references/intake_contract.md` | What the user provides, what may be assumed, when to ask |
| `references/module_router.md` | Smallest reference set to load for each kind of request |
| `references/fast_lookup.md` | Intent-to-workflow index |
| `references/workflow_catalog.md` | Catalog of documented workflows and their constraints |
| `references/model_registry.md` | Model families, roles, placement, licence and VRAM notes |
| `references/hardware_fit.md` | F0–F3 fit tiers, VRAM planning bands, and fit-only ranking rules |
| `references/node_registry.md` | Custom and core node labels seen in real graphs |
| `references/prompt_patterns.md` | Prompt wording and layout rules |
| `references/troubleshooting.md` | Failure modes, artifacts, version and licence caveats |
| `references/wiring_format.md` | How a graph table is written and tagged |
| `references/workflow_format.md` | UI/API JSON detection and read-only parsing |
| `references/object_info_usage.md` | Saving, inspecting, and using `/object_info` snapshots |
| `references/validation_status.md` | The E/V/X tiers, validator command, and promotion gate |
| `references/structured_spec.md` | Machine-readable workflow spec and manifest gates |
| `references/evidence_status.md` | The E0–E4 evidence tiers |
| `references/verification_contract.md` | Status tags and the promotion rule |
| `references/upgrade_path.md` | How to add a newer model without breaking a verified fallback |
| `validators/` | Read-only parsers, graph validator, manifest checker, and hardware fit checker |
| `schemas/` | Structured spec, validation report, and hardware fit schemas |
| `knowledge/` | Model-loader compatibility rules and hardware fit planning bands |
| `tests/` | Validator regression tests and fixtures |
| `notes/` | Numbered field notes, one per workflow session |
| `watch-reports/` | Long-form session logs behind the field notes |
| `evals/` | Cold eval plan, prompts, outputs, reruns, and final report |
| `data/` | Recorded setup manifest, setup log, and prepared workflow JSON |
| `docs/SESSION_SUCCESS_REPORT.md` | Scoped success record and verification boundary |
| `manifest.tsv`, `NOTE_TEMPLATE.md` | Index and note shape |

## Install as a Claude skill

Copy the folder into your skills directory:

```bash
git clone https://github.com/aaronjames18005/comfyui-workflow-architect.git
cp -R comfyui-workflow-architect ~/.claude/skills/comfyui-workflow-architect
```

Restart your assistant. The skill activates when you name ComfyUI, supply a workflow JSON, name ComfyUI nodes, or point at a model folder.

## Use it

A useful request carries your goal and your environment:

> Plan a text-to-image graph in ComfyUI on 8 GB VRAM using the models I already have. Here is my `diffusion_models` folder listing.

The reply separates user-provided facts from assumptions, names the cited note, and ends with a verification contract. If a number was never observed, it stays missing rather than being filled in from memory.

To validate a supplied workflow, provide the workflow JSON plus a saved `/object_info` snapshot when node-level checking is wanted:

```bash
python3 validators/workflow_format.py path/to/workflow.json
python3 validators/graph_validator.py \
  --workflow path/to/workflow.json \
  --object-info path/to/object_info.json \
  --json --out path/to/validation_report.json
```

The validator reads local files only. It does not submit prompts, install nodes, or run ComfyUI. Its report separates hard failures from `skipped_nodes`, naming skipped roles, synthetic graph nodes, UI-generated nodes, and reduced checks so they are never mistaken for verified graph structure.

To compare candidate models against a machine, fill a hardware fit request and check it locally:

```bash
python3 validators/hardware_fit.py template --out hardware-fit.json
python3 validators/hardware_fit.py check \
  --file hardware-fit.json \
  --json --out hardware-fit-report.json
```

The fit report ranks candidates by memory fit only. It records the backend profile (`auto`, `cuda`, `mps`, `rocm`, `cpu`, `other`, or `unknown`) and whether it was requested or inferred from GPU name and OS. On Apple Silicon, `mps` treats VRAM as shared unified memory and widens only `F1` planning bands; it never edits a supplied `F2` requirement. Planning bands are not measurements, compatibility claims, speed claims, or quality claims.

## Evidence discipline

Every fact carries a tier:

- `E0` — unverified
- `E1` — read from a timestamped session log
- `E2` — read from sampled frames or user documentation
- `E3` — confirmed against local files
- `E4` — confirmed by your own successful run

Structural validation is tracked separately as `V0`–`V3`, and execution as `X0`–`X2`. A parser pass or saved node snapshot is not a run, and a server response is not output quality confirmation.

Hardware fit uses its own `F0`–`F3` tiers. `F1` is a planning band, `F2` is a supplied requirement, and `F3` requires the user's run report with observed peak VRAM. A fit tier never raises `E`, `V`, or `X`.

Model-family names are kept separate from exact filenames, workflow names from model names, and snapshot observations from current-version claims. The words "verified", "tested" and "works" are reserved for a user run with confirmed output quality.

## Status

Current release status: **SUCCESS for planner-only scope**. The validator suite, hardware-fit planner, field notes, cold eval suite, and recorded local setup data are complete and checked. See `docs/SESSION_SUCCESS_REPORT.md` for the full record.

The model registry and priority list are a snapshot dated 2026-11-29, not a live tracker. New models go on a watchlist until someone supplies a run result. Older fallbacks stay in place until the replacement clears the same checks.

No workflow was promoted to `E4 user-run verified` or `X2`. Execution remains user-owned, and the prepared local workflow is at `preflight-passed`.
