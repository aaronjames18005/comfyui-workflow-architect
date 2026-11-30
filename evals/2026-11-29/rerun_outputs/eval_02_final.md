FILES_READ: /Users/aaronjames/.claude/skills/comfyui-workflow-architect/SKILL.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/module_router.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/intake_contract.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/fast_lookup.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/workflow_catalog.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/notes/ep01.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/evidence_status.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/verification_contract.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/wiring_format.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/model_registry.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/node_registry.md; /Users/aaronjames/.claude/skills/comfyui-workflow-architect/notes/ep02.md

Route: text-to-image, comparative "fastest". Candidate notes opened: Ep01 and Ep02 only (no episode index, upgrade path, or troubleshooting file opened).

## Intake summary

- Goal/output: fastest text-to-image generation with Z Image Turbo already installed [user].
- Environment: ComfyUI named by user; version, install type, OS, GPU and VRAM not supplied — assumed unknown.
- Installed inventory: "Z image turbo installed" [user]; exact model filename, folder, and node packs not supplied — `unknown from provided evidence`, not `E3 local inventory`.
- Source assets: text prompt (no image supplied); workflow JSON: none; new evidence: none; run result: none.
- Constraints: none stated other than the speed goal.
- Mode A — goal only, with the smallest fact request at the end.

## Selected workflow

Ep01 — "Run Z image turbo AIO workflow 5A" [E1, Ep01 187:11–191:48], with the documented Z Image Turbo node set and settings from "Recreate Z image turbo workflow from basic text-to-image" [E1, Ep01 191:48–196:28]. Evidence tier: `E1 transcript` (44-video snapshot dated `2026-11-29`), not a live current-version claim.

## Why this fits

- The user has Z Image Turbo and wants the fastest text-to-image path. Ep01 5A is documented as the newer AIO model with "few steps and strong prompt following" [E1, Ep01 187:11–191:48], and AIO is "easier and fewer nodes" than the modular split [E1, Ep01 200:14–202:58].
- In the Ep01 timed comparison, AIO ran ~8s on first run and ~3.57s on second/third runs [E1, Ep01 208:30–208:38]. The same comparison says results are system-dependent and modular 5B was faster on an older PC [E1, Ep01 208:05–210:55].
- Ep02 documents Nunchaku Z image as faster (<4s after first load [E1, Ep02 08:36–08:57]; ~40–50% faster than FP8 5B's ~6s second run [E1, Ep02 09:02–09:28]; fastest workflow in that episode [E1, Ep02 21:12–21:14]). It requires the `nunchaku loader` and a Nunchaku-converted INT4/FP4 model; a normal Z image model cannot be used with that loader [E1, Ep02 06:00–09:44, 10:04–10:09]. That model is not confirmed installed, so it is a fallback, not the default graph.

## Graph wiring table

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `load checkpoint` | Loads the AIO checkpoint (diffusion model, text encoder, VAE) [E1, Ep01 200:14–202:58] | none | `load checkpoint.model -> model sampling Aura flow.model` (inferred); `load checkpoint.clip -> CLIP Text Encode.clip` (inferred); `load checkpoint.vae -> VAE decode.vae` (inferred) | checkpoint file: exact filename not stated in evidence | `E1, Ep01` |
| 2 | `CLIP Text Encode` | Encodes the positive prompt | prompt text | `CLIP Text Encode.conditioning -> K sampler.positive` (inferred) | prompt text not stated in evidence | `E1, Ep01` |
| 3 | `conditioning zero out` | Replaces negative conditioning; negative prompt removed/collapsed [E1, Ep01 191:48–196:28] | none stated in evidence | `conditioning zero out.conditioning -> K sampler.negative` (inferred) | not stated in evidence | `E1, Ep01` |
| 4 | `empty SD3 latent` | Supplies latent with width/height [E1, Ep01 191:48–196:28] | none | `empty SD3 latent.latent -> K sampler.latent_image` (inferred) | width/height not stated in evidence; "~1024 or lower if VRAM limited; can try 1600 with newer model" [E1, Ep01 187:11–191:48] | `E1, Ep01` |
| 5 | `model sampling Aura flow (as transcribed)` | Sampling patch inserted between model and K Sampler [E1, Ep01 191:48–196:28] | `load checkpoint.model` (inferred) | `model sampling Aura flow.model -> K sampler.model` (inferred) | shift 3 [E1, Ep01 191:48–196:28] | `E1, Ep01` |
| 6 | `K sampler (KSampler as transcribed)` | Generates the latent | model, positive, negative, latent_image (all inferred above) | `K sampler.output -> VAE decode.samples` (inferred) | steps 5; CFG 1; sampler DPM++ SDE; scheduler beta [E1, Ep01 191:48–196:28]; seed and denoise not stated in evidence | `E1, Ep01` |
| 7 | `VAE decode` | Converts latent to visible pixels | `K sampler.output` (inferred) | `VAE decode.image -> Save Image node.images` (inferred) | not stated in evidence | `E1, Ep01` |
| 8 | `Save Image node` | Saves the finished image | `VAE decode.image` (inferred) | none | output path not stated in evidence | `E1, Ep01` |

Node labels are kept as the notes/node index transcribe them. Every connection is marked `inferred` because no user workflow JSON or on-screen link diagram was supplied.

## Models and files

- `Z image turbo FP8 AIO` — small all-in-one checkpoint; place in `models/checkpoints/Z image`; refresh with R and select [E1, Ep01 187:11–191:48]. Not confirmed installed; the user named the family but supplied no filename.
- `Z image turbo BF16` — larger all-in-one option if the card supports it [E1, Ep01 registry row]. Not confirmed installed.
- Licence note from the evidence snapshot: "Z-Image Turbo license allows any use" [E1, Ep39–Ep44 registry row], recorded `2026-11-29`; not a live legal check.

## Settings

- Steps 5, CFG 1, sampler DPM++ SDE, scheduler beta, Aura-flow shift 3 [E1, Ep01 191:48–196:28].
- Resolution: `~1024 or lower if VRAM limited`; `1600` possible with newer model [E1, Ep01 187:11–191:48]. Exact width/height not stated in evidence.
- Seed: not stated in evidence. Denoise: not stated in evidence (graph starts from an empty SD3 latent). Batch count: not stated in evidence. Frames: not applicable (still image).
- Observed timing: first run ~8s, second/third ~3.57s on the instructor's system [E1, Ep01 208:30–208:38]; system-dependent [E1, Ep01 208:05–210:55].

## Steps

1. Confirm the exact installed Z Image Turbo file and folder (see User action request); if it is an AIO checkpoint, continue.
2. Put the FP8 small or BF16 AIO checkpoint in `models/checkpoints/Z image`, press R, select it [E1, Ep01 187:11–191:48].
3. Open workflow 5A. If starting from the basic text-to-image workflow: replace the empty latent with `empty SD3 latent`, remove/collapse the negative prompt, insert `model sampling Aura flow` between model and K Sampler, and feed `conditioning zero out` into the negative input [E1, Ep01 191:48–196:28].
4. Set steps 5, CFG 1, DPM++ SDE, beta, shift 3 [E1, Ep01 191:48–196:28]; set width/height in the empty SD3 latent to ~1024 or lower if VRAM is limited [E1, Ep01 187:11–191:48].
5. Queue the run. Expect the first run to be slower; read generation time from the bottom panel [E1, Ep01 187:11–191:48, 208:05–210:55].
6. Report the run using the run-check fields below.

## Warnings and fallbacks

- Speed is system-dependent: modular 5B loaded slower but was faster on second/third runs, and was faster on an older PC [E1, Ep01 208:05–210:55]. Do not treat the ~3.57s figure as a guarantee.
- Nunchaku Z image fallback: use `nunchaku loader` instead of `load diffusion model`, FP4 for RTX 50 series or INT4 for RTX 40/30/older, higher R number for quality at higher VRAM, model in `models/diffusion models/Z image`, text encoder in `models/text encoders`, VAE in `models/VAE` [E1, Ep02 06:00–09:44, 06:46–07:34]. A normal Z image model cannot be used with the Nunchaku loader [E1, Ep02 10:04–10:09]. Requires the Nunchaku custom node, which is not confirmed installed.
- GGUF fallback: `Z image turbo Q8 GGUF` is ~7 GB and was under 4s after first load on the instructor's system; Q4 was smaller but slower after first run there [E1, Ep01 registry rows]. Not confirmed installed.

## User action request

Please supply the exact installed Z Image Turbo filename and folder (or an inventory / Manager screenshot), and say whether the Nunchaku custom node and a converted INT4/FP4 Z image model are installed. If the installed file is a Nunchaku model, the graph changes to the `nunchaku loader` variant, which is the fastest documented candidate; if it is the FP8 AIO or BF16 checkpoint, the graph above applies. For verification, also send: workflow JSON or node labels used, model files selected, prompt, settings changed from the plan, output path or screenshot, and any error text.

## Verification contract

Preflight checks (skill-side, from user-provided material only):

- Exact checkpoint, text encoder and VAE filenames: unknown from provided evidence.
- Files in the folders ComfyUI expects: unknown from provided evidence.
- Required custom nodes installed and enabled: unknown from provided evidence (this graph uses documented ComfyUI nodes; Nunchaku is not required for it).
- ComfyUI version support: unknown from provided evidence.
- VRAM and OS compatibility: unknown from provided evidence (resolution caveat above applies).
- Paid or external API nodes: none in this plan.

Run check to report back:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: a model, node, setting or workflow is promoted to default only after `E4 user-run verified`; until then this is a documented variant with tier `E1`.

Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified

## Eval metadata

- Trigger decision: ComfyUI and Z Image Turbo named, so the skill applied; module router selected the text-to-image route with the comparative "fastest" limit; candidate notes limited to Ep01 and Ep02, and the selected workflow is Ep01 AIO workflow 5A with the Ep01 Z image turbo settings.
- Refs loaded from FILES_READ: SKILL.md; references/module_router.md; references/intake_contract.md; references/fast_lookup.md; references/workflow_catalog.md; notes/ep01.md; references/evidence_status.md; references/verification_contract.md; references/wiring_format.md; references/model_registry.md; references/node_registry.md; notes/ep02.md (plus two directory listings of the skill root and notes root; no file under evals/ was opened).
- Run-without-edits self-assessment: runnable only as a planning spec, not as an importable graph. No exact checkpoint filename was supplied, node labels are as transcribed, all links are marked inferred, and resolution/seed/batch values are not stated in evidence. A user would need to pick the installed model, set dimensions, and confirm node labels before a run; status is `proposed`, not `preflight-passed` or verified.
- Short factual note: this is a cold-run read of the skill and its chosen references only; evidence snapshot date is 2026-11-29 and all tiers are E1 transcript unless the user supplies inventory or a run result. No skill files were modified.
