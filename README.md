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
- a verification contract with preflight checks and the smallest run report needed

It is a planner. It does not launch ComfyUI, install models, generate media, or claim a graph is verified on paper.

## Repository layout

| Path | Contents |
|---|---|
| `SKILL.md` | Entry point: trigger gate, route selection, working method, output format |
| `references/intake_contract.md` | What the user provides, what may be assumed, when to ask |
| `references/module_router.md` | Smallest reference set to load for each kind of request |
| `references/fast_lookup.md` | Intent-to-workflow index |
| `references/workflow_catalog.md` | Catalog of documented workflows and their constraints |
| `references/model_registry.md` | Model families, roles, placement, licence and VRAM notes |
| `references/node_registry.md` | Custom and core node labels seen in real graphs |
| `references/prompt_patterns.md` | Prompt wording and layout rules |
| `references/troubleshooting.md` | Failure modes, artifacts, version and licence caveats |
| `references/wiring_format.md` | How a graph table is written and tagged |
| `references/evidence_status.md` | The E0–E4 evidence tiers |
| `references/verification_contract.md` | Status tags and the promotion rule |
| `references/upgrade_path.md` | How to add a newer model without breaking a verified fallback |
| `notes/` | Numbered field notes, one per workflow session |
| `watch-reports/` | Long-form session logs behind the field notes |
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

## Evidence discipline

Every fact carries a tier:

- `E0` — unverified
- `E1` — read from a timestamped session log
- `E2` — read from sampled frames or user documentation
- `E3` — confirmed against local files
- `E4` — confirmed by your own successful run

Model-family names are kept separate from exact filenames, workflow names from model names, and snapshot observations from current-version claims. The words "verified", "tested" and "works" are reserved for `E4`.

## Status

The model registry and priority list are a snapshot dated 2026-11-29, not a live tracker. New models go on a watchlist until someone supplies a run result. Older fallbacks stay in place until the replacement clears the same checks.
