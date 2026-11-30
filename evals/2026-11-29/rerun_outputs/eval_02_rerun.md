## Intake summary

- **Goal/output:** Fastest text-to-image workflow from the notes that can run with low VRAM; no invented settings.
- **Environment:** ComfyUI on an M2 MacBook Air with 8 GB unified memory. ComfyUI version unknown. Notes do not cover Apple Silicon/MPS or unified memory as VRAM.
- **Installed inventory:** No custom nodes installed. No model filenames, folder listing, or workflow JSON supplied.
- **Source assets:** Text prompt, not supplied.
- **Workflow JSON:** None supplied.
- **New evidence / run result:** None supplied.
- **Constraints:** Low VRAM; no custom nodes; do not invent settings; state what is not confirmed.
- **Assumptions / mode:** Mode A — goal only. ComfyUI is assumed to launch, but version and model support are unconfirmed. Unified memory is not treated as equivalent to the VRAM figures in the notes.

## Selected workflow

**Ep01 — Run Z image turbo AIO workflow 5A** `[E1, Ep01 187:11–191:48]`, snapshot date `2026-11-29`.

Supporting evidence used only for this selection:
- FP8 small AIO described for low VRAM `[E1, Ep01 189:12–189:27]`.
- AIO uses one checkpoint containing diffusion model, text encoder, VAE; fewer nodes than modular `[E1, Ep01 200:14–202:58]`.
- Low-VRAM size guidance `[E1, Ep01 192:31–192:37]`.
- AIO timing: first run about 8 s; second/third about 3.57 s on the presenter’s system `[E1, Ep01 208:30–208:38]`.
- Explicit Z Image Turbo sampler settings are documented in the separate **Recreate Z image turbo workflow from basic text-to-image** entry `[E1, Ep01 191:48–196:28]`, not restated in the 5A entry.

## Why this fits

- It is the only documented candidate that combines: an explicitly low-VRAM model format, few steps, an all-in-one checkpoint with fewer nodes, reported fast repeat runs, and no custom-node requirement stated in the evidence `[E1, Ep01 189:12–191:48]`, `[E1, Ep01 200:14–202:58]`.
- The Ep36 low-VRAM text-to-image workflow is documented as smaller and faster, with about 6 s for the presenter but over a minute on an older 6 GB VRAM card; it requires updating/installing Pixaroma custom nodes `[E1, Ep36 00:17–00:26]`, `[E1, Ep36 00:50–01:01]`, `[E1, Ep36 08:00–08:27]`. With no custom nodes installed, it is excluded unless the user installs them.
- Faster numbers exist elsewhere in the notes — for example Flux Klein 9B INT8 at 1 s on a second run and Z Image Turbo INT8 at 3 s with Sage attention, both on a 24 GB VRAM card `[E1, Ep25 15:06–15:23]`, `[E1, Ep25 20:12–20:21]` — but low-VRAM operation and Apple Silicon support are not confirmed for those setups. INT8 is also said to depend on model and GPU support `[E1, Ep25 00:53–00:58]`.
- Ep02 Nunchaku workflows require the Nunchaku custom node, so they are excluded by the no-custom-nodes constraint.
- “Fastest” here means fastest documented low-VRAM/no-custom-node candidate in the notes. It is **not** confirmed to be fastest on the user’s M2 MacBook Air.

## Graph wiring table

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `Load Checkpoint` | Loads diffusion model, text encoder and VAE from one checkpoint | none | `Load Checkpoint.model -> model sampling Aura flow (as transcribed).model` `inferred`; `Load Checkpoint.clip -> CLIP Text Encode.clip` `inferred`; `Load Checkpoint.vae -> VAE Decode.vae` `inferred` | Checkpoint: Z image turbo FP8 AIO; exact filename not stated in evidence | `E1, Ep01 200:14–202:58`; links `inferred` |
| 2 | `model sampling Aura flow (as transcribed)` | Applies sampling patch before sampling | `Load Checkpoint.model -> model sampling Aura flow (as transcribed).model` `inferred` | `model sampling Aura flow (as transcribed).model -> K sampler (KSampler as transcribed).model` `inferred` | Shift `3` is stated for the recreated Z image turbo workflow, not restated for 5A | `E1, Ep01 191:48–196:28`; links `inferred` |
| 3 | `CLIP Text Encode` | Encodes the positive prompt | `Load Checkpoint.clip -> CLIP Text Encode.clip` `inferred` | `CLIP Text Encode.CONDITIONING -> K sampler (KSampler as transcribed).positive` `inferred`; `CLIP Text Encode.CONDITIONING -> conditioning zero out.conditioning` `inferred` | Prompt: not stated in evidence | `E1, Ep01 191:48–196:28`; links `inferred` |
| 4 | `conditioning zero out` | Replaces negative conditioning with zeroed conditioning | `CLIP Text Encode.CONDITIONING -> conditioning zero out.conditioning` `inferred` | `conditioning zero out.CONDITIONING -> K sampler (KSampler as transcribed).negative` `inferred` | none stated in evidence | `E1, Ep01 191:48–196:28`; links `inferred` |
| 5 | `empty SD3 latent` | Provides initial latent | none | `empty SD3 latent.LATENT -> K sampler (KSampler as transcribed).latent_image` `inferred` | Width/height: `not stated in evidence` for 5A; low-VRAM guidance says about `1024` or lower, or `768` width/height | `E1, Ep01 187:11–191:48`, `[E1, Ep01 192:31–192:37]`; link `inferred` |
| 6 | `K sampler (KSampler as transcribed)` | Generates the latent | model, positive, negative and latent as above | `K sampler (KSampler as transcribed).LATENT -> VAE Decode.samples` `inferred` | Steps `5`, CFG `1`, sampler `DPM++ SDE`, scheduler `beta` are stated for the recreated Z image turbo workflow, not restated for 5A. Seed, denoise and batch: `not stated in evidence` | `E1, Ep01 191:48–196:28`; link `inferred` |
| 7 | `VAE Decode` | Decodes latent to image | `K sampler (KSampler as transcribed).LATENT -> VAE Decode.samples` `inferred`; `Load Checkpoint.vae -> VAE Decode.vae` `inferred` | `VAE Decode.IMAGE -> Save Image.images` `inferred` | none stated in evidence | `E1, Ep01 191:48–196:28`; links `inferred` |
| 8 | `Save Image` | Saves the generated image | `VAE Decode.IMAGE -> Save Image.images` `inferred` | saved output | Filename prefix / subfolder: `not stated in evidence` | `E1, Ep01 191:48–196:28`; link `inferred` |

No source workflow JSON was supplied, so this is a wiring table only, not an importable workflow.

## Models and files

| Item | Role | Folder | Evidence | Install status |
|---|---|---|---|---|
| `Z image turbo FP8 AIO` — role/description, not an exact filename | All-in-one checkpoint containing diffusion model, text encoder and VAE | `models/checkpoints`, optional `Z image` subfolder `[E1, Ep01 189:30–189:46]` | `[E1, Ep01 1435–1438]`; `[E1, Ep01 200:14–202:58]` | Not confirmed installed |
| Separate VAE, CLIP or text encoder | Not required by the AIO entry; only used in modular workflow 5B | n/a | `[E1, Ep01 200:14–202:58]` | n/a |
| LoRA / upscale / paid API models | Not part of this workflow | n/a | none in cited evidence | n/a |
| Custom nodes | No custom-node requirement is stated for workflow 5A | n/a | absence of a stated requirement in `[E1, Ep01 187:11–202:58]` | None installed by user; whether the exact workflow file contains custom nodes is `unknown from provided evidence` |

Exact checkpoint filename: `not stated in evidence`. Licence for Z Image Turbo: `not stated in evidence`.

## Settings

- **Model:** FP8 small AIO for low VRAM `[E1, Ep01 189:12–189:27]`.
- **Steps:** Workflow 5A is described only as using “few steps”; exact number not stated in the 5A entry. The recreated Z image turbo workflow uses `5` steps `[E1, Ep01 191:48–196:28]`.
- **CFG:** `1` in the recreated Z image turbo workflow; not restated for 5A `[E1, Ep01 191:48–196:28]`.
- **Sampler / scheduler:** `DPM++ SDE` and `beta` in the recreated Z image turbo workflow; not restated for 5A `[E1, Ep01 191:48–196:28]`.
- **Model sampling:** shift `3` in the recreated Z image turbo workflow; not restated for 5A `[E1, Ep01 191:48–196:28]`.
- **Dimensions:** about `1024` or lower if VRAM is limited `[E1, Ep01 187:11–191:48]`; `768` width/height given as a low-VRAM option `[E1, Ep01 192:31–192:37]`. Exact 5A values not stated.
- **Seed:** `not stated in evidence`.
- **Denoise:** `not stated in evidence`.
- **Batch settings:** `not stated in evidence`; batch count is noted as lower VRAM but slower than batching in latent `[E1, Ep01 227:37–228:17]`.
- **Timing:** first run slower; presenter’s first test about 10 s `[E1, Ep01 190:56–191:02]`; AIO first run about 8 s, later runs about 3.57 s `[E1, Ep01 208:30–208:38]`. None of these timings is confirmed for the user’s hardware.

## Steps

1. Obtain the episode’s workflow 5A file. The notes say the workflow includes model/info links, but no exact file or path is supplied here `[E1, Ep01 187:16–189:52]`.
2. Download the FP8 small Z Image Turbo AIO model; exact filename not stated in evidence.
3. Place it in `models/checkpoints`, optionally under a `Z image` subfolder, then refresh node definitions with `R` `[E1, Ep01 189:30–189:46]`, `[E1, Ep01 190:08–190:23]`, `[E1, Ep01 02:42–02:49]`.
4. Open workflow 5A and select the checkpoint. If ComfyUI reports missing nodes, stop: the user has no custom nodes installed, and the evidence does not confirm the exact workflow file is custom-node-free.
5. Set image size to about `1024` or lower, or `768` width/height for low VRAM; exact values not stated for 5A.
6. Enter a prompt. No exact prompt is supplied in the evidence for this request.
7. Use the documented Z Image Turbo settings only with the caveat that they come from the recreated workflow, not the 5A entry: steps `5`, CFG `1`, `DPM++ SDE`, `beta`, shift `3`.
8. Run. Expect the first run to be slower than later runs on the presenter’s system; no speed claim is made for the M2 MacBook Air.
9. Report the run using the template below.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks:

| Check | Result from provided evidence |
|---|---|
| Required checkpoint exists with exact filename | `unknown from provided evidence` |
| File is in the folder ComfyUI expects | `unknown from provided evidence` |
| Required custom nodes installed and enabled | `unknown from provided evidence`; user has no custom nodes installed |
| ComfyUI version supports the node/model family | `unknown from provided evidence` |
| VRAM and OS constraints compatible | `unknown from provided evidence`; notes do not cover M2 MacBook Air, macOS/MPS, or 8 GB unified memory |
| Paid or external API nodes labelled | None stated in the 5A evidence |

Run check — report only this:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: this remains a documented E1 variant until an `E4 user-run verified` report. No “verified”, “tested” or “works” claim is made from transcript, OCR, registry or generated wiring.

## Warnings and fallbacks

- **Not confirmed:** M2 MacBook Air compatibility; ComfyUI version; exact checkpoint filename; licence; exact workflow 5A JSON, node titles, links and widget values; exact 5A steps/CFG/sampler/scheduler/shift; seed; denoise; batch settings; exact dimensions; whether the downloaded 5A file contains hidden custom nodes; speed on 8 GB unified memory.
- The notes state that small models need 6–8 GB VRAM and that their test systems used an RTX 2060 with 6 GB VRAM and an RTX 4090 with 24 GB VRAM `[E1, Ep01 05:11–05:42]`; that is not evidence for Apple Silicon.
- A model larger than available VRAM can load in parts, slow generation and crash ComfyUI `[E1, Ep01 216:25–216:39]`.
- Bigger images require more VRAM `[E1, Ep01 227:16–227:21]`.
- Ep36 low-VRAM text-to-image is a documented alternative but requires Pixaroma custom nodes and was reported to take over a minute on an older 6 GB VRAM card at larger sizes `[E1, Ep36 00:17–01:01]`, `[E1, Ep36 08:17–08:27]`.
- Ep25 Z Image Turbo INT8 and Flux Klein 9B INT8 report faster times on a 24 GB VRAM card; low-VRAM operation and Apple Silicon support are not confirmed `[E1, Ep25 15:06–15:23]`, `[E1, Ep25 20:12–20:21]`.
- Ep01 GGUF workflow 5C with Q4 GGUF is a lower-memory-pattern fallback in the notes, with later runs over 5 s in the presenter’s test; its suitability for this Mac is not confirmed `[E1, Ep01 215:24–216:04]`, `[E1, Ep01 211:44–212:17]`.

## User action request

Please supply the exact workflow 5A file or node-list screenshot and the exact checkpoint filename you can select in ComfyUI. Those are the smallest facts that would confirm the no-custom-node preflight and exact settings; the run report above would then move this from `proposed` toward `E4 user-run verified`.

FILES_READ: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, references/workflow_catalog.md, references/upgrade_path.md, references/episode_index.md, references/troubleshooting.md, references/prompt_patterns.md, references/model_registry.md, references/node_registry.md, notes/ep27.md, notes/ep19.md, notes/ep40.md, notes/ep36.md, notes/ep25.md, notes/ep01.md, references/evidence_status.md, references/verification_contract.md, references/wiring_format.md
ROUTE: Text-to-image, with VRAM/speed/low-hardware cross-reference

## Eval metadata

Trigger decisions: fire
Refs loaded: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, references/workflow_catalog.md, references/upgrade_path.md, references/episode_index.md, references/troubleshooting.md, references/prompt_patterns.md, references/model_registry.md, references/node_registry.md, notes/ep27.md, notes/ep19.md, notes/ep40.md, notes/ep36.md, notes/ep25.md, notes/ep01.md, references/evidence_status.md, references/verification_contract.md, references/wiring_format.md
Run-without-edits self-assessment: complete
No ComfyUI run was performed; the plan remains E1 transcript-based and user-run verification is pending.
