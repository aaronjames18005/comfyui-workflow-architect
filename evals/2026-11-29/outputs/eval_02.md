# Low-VRAM text-to-image plan

## Intake summary

- Goal and output: fastest documented text-to-image workflow from the skill notes that fits low VRAM on the user's machine.
- Environment: ComfyUI on an M2 MacBook Air with 8 GB unified memory; ComfyUI version and install type not supplied.
- Installed inventory: none supplied. “No custom nodes installed” is a constraint, not an inventory of model files or core nodes.
- Source assets: no reference image; text-to-image only.
- Workflow JSON: none supplied.
- New evidence: none supplied.
- Run result: none supplied.
- Constraints: no custom nodes; do not invent settings; explicitly state what is not confirmed.
- Mode: A, goal only. Assumptions are labelled and the plan is `proposed`, not preflighted.
- Evidence snapshot: `2026-11-29`; entries below are `E1 transcript` unless marked otherwise.

## Selected workflow

- Episode 1: `Run Z image turbo AIO workflow 5A` [E1, Ep01 187:11–191:48].
- Node-level configuration: `Recreate Z image turbo workflow from basic text-to-image` [E1, Ep01 191:48–196:28].
- Template cross-check: `Templates → image generation → Z image turbo text-to-image`, where the notes say there were no missing nodes [E1, Ep01 111:52–112:40].
- Evidence tier: `E1 transcript`; no `E3` inventory and no `E4` run result.

## Why this fits

- Low VRAM: the notes explicitly describe `Z image turbo FP8 AIO` small as the low-VRAM option and advise about `1024` or lower when VRAM is limited [E1, Ep01 189:12–189:27, 187:11–191:48].
- No custom nodes: workflow 5A uses an all-in-one checkpoint that contains diffusion model, text encoder, and VAE, instead of separate loaders [E1, Ep01 200:14–202:58]. The notes list standard node labels for the recreated graph and do not name a custom-node dependency for 5A [E1, Ep01 191:48–196:28].
- Speed: five sampling steps are documented for the recreated Z Image Turbo workflow [E1, Ep01 191:48–196:28]. In the instructor's AIO-versus-modular timing test, AIO took about `8` seconds on the first run and about `3.57` seconds on the second and third runs [E1, Ep01 208:30–208:38]. The notes also say results depend on GPU, VRAM, and drivers [E1, Ep01 215:38–216:04].
- Important limit: this is the fastest documented fit under the stated constraints, not a confirmed fastest workflow on the user's M2 MacBook Air. The timing test was on the instructor's system, and the notes say AMD and macOS are usually slower and some features may differ [E1, Ep01 04:46–04:56].
- Excluded alternatives: Qwen Image 2.1 low-VRAM, INT8/Boogu, Krea 2 low-VRAM, Nunchaku Z Image, and GGUF workflow 5C are not selected because the notes tie them to custom nodes, dependency/version checks, or GGUF-specific loaders. GGUF Q4 was also slower than AIO/FP8 scaled on the instructor's system, though that may differ by hardware [E1, Ep01 215:38–216:04].

## Graph wiring table

Wiring is reconstructed from the episode notes. Exact link lists and slot names are not supplied as a workflow JSON; links reconstructed from prose are marked `inferred`.

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `load checkpoint` | Loads the Z Image Turbo FP8 AIO checkpoint and supplies model, CLIP, and VAE | none | `load checkpoint.MODEL -> model sampling Aura flow.model` (inferred); `load checkpoint.CLIP -> CLIP Text Encode.clip` (inferred); `load checkpoint.VAE -> VAE Decode.vae` (inferred) | checkpoint: `Z image turbo FP8 AIO`; exact filename not stated in evidence | `E1, Ep01 187:11–196:28; links inferred from prose` |
| 2 | `CLIP Text Encode` | Encodes the positive prompt | user prompt text -> `CLIP Text Encode.text` (inferred); `load checkpoint.CLIP -> CLIP Text Encode.clip` (inferred) | `CLIP Text Encode.CONDITIONING -> K sampler.positive` (inferred); `CLIP Text Encode.CONDITIONING -> conditioning zero out.conditioning` (inferred) | text: user prompt not supplied | `E1, Ep01 191:48–196:28; link slots inferred` |
| 3 | `conditioning zero out` | Supplies neutral conditioning after the negative prompt is removed | `CLIP Text Encode.CONDITIONING -> conditioning zero out.conditioning` (inferred) | `conditioning zero out.CONDITIONING -> K sampler.negative` (inferred from “conditioning zero out into negative input”) | no separate negative text | `E1, Ep01 191:48–196:28; link slots inferred` |
| 4 | `empty SD3 latent` | Defines the latent canvas for the newer model | none | `empty SD3 latent.LATENT -> K sampler.latent_image` (inferred) | width/height: about `1024` or lower if VRAM limited; exact width × height not stated in evidence; batch default `1` is documented for empty-latent batching | `E1, Ep01 187:11–196:28, 225:41–227:37; link slots inferred` |
| 5 | `model sampling Aura flow (as transcribed)` | Applies the Aura Flow sampling patch between checkpoint model and sampler | `load checkpoint.MODEL -> model sampling Aura flow.model` (inferred) | `model sampling Aura flow.MODEL -> K sampler.model` (inferred from “inserted between model and K Sampler”) | shift `3` | `E1, Ep01 191:48–196:28; link slots inferred` |
| 6 | `K sampler (KSampler as transcribed)` | Runs the five-step generation | model, positive, negative, and latent from rows 5, 2, 3, and 4 | `K sampler.LATENT -> VAE Decode.samples` (inferred) | steps `5`; CFG `1`; sampler `DPM++ SDE`; scheduler `beta`; seed not stated in evidence; denoise not stated in evidence | `E1, Ep01 191:48–196:28; link slots inferred` |
| 7 | `VAE Decode` | Converts the generated latent into an image | `K sampler.LATENT -> VAE Decode.samples` (inferred); `load checkpoint.VAE -> VAE Decode.vae` (inferred) | `VAE Decode.IMAGE -> save image.images` (inferred) | none stated in evidence | `E1, Ep01 191:48–196:28, 400–410; link slots inferred` |
| 8 | `save image` | Saves the finished image to the output folder | `VAE Decode.IMAGE -> save image.images` (inferred) | none | prefix/filename not stated in evidence | `E1, Ep01 32:08, 40:47–41:08, 77:25–77:40; link slots inferred` |

## Models and files

- `Z image turbo FP8 AIO` — role: small all-in-one checkpoint containing diffusion model, text encoder, and VAE [E1, Ep01 189:12–189:27, 200:14–202:58].
- Expected folder: `models/checkpoints/Z image` [E1, Ep01 189:30–189:46, 190:13–190:23].
- Exact filename: not stated in evidence.
- Installation status: not confirmed installed; no user inventory was supplied.
- Separate CLIP and VAE files: not required by the selected AIO graph; the checkpoint bundles those components [E1, Ep01 200:14–202:58].
- `BF16` AIO: documented as a larger option when the GPU supports it, but not selected for low VRAM [E1, Ep01 189:12–189:27].
- LoRA and upscale models: none in this plan.
- Licence/terms: not stated in evidence; check the source model card before use.
- Required custom nodes: none named in the notes for this workflow; exact node availability in the user's ComfyUI version is unknown from provided evidence.

## Settings

- Sampler: `DPM++ SDE` [E1, Ep01 191:48–196:28].
- Steps: `5` [E1, Ep01 191:48–196:28].
- CFG: `1` [E1, Ep01 191:48–196:28].
- Scheduler: `beta` [E1, Ep01 191:48–196:28].
- Model sampling shift: `3` on `model sampling Aura flow (as transcribed)` [E1, Ep01 191:48–196:28].
- Dimensions: about `1024` or lower when VRAM is limited; exact width and height are not stated in evidence [E1, Ep01 187:11–191:48]. `1600` is mentioned as something to try with a newer model, but it is not recommended here because compatibility with the user's M2 MacBook Air is not confirmed [E1, Ep01 187:11–191:48].
- Frames: not applicable; this is a still-image workflow.
- Denoise: not stated in evidence.
- Seed: not stated in evidence. Seed `50` appears only in the speed-comparison test and is not a documented default for workflow 5A [E1, Ep01 208:05–210:55].
- Batch: default `1` is documented for empty-latent batching; higher batch uses more VRAM [E1, Ep01 225:41–227:37]. The exact 5A default is not stated in evidence.
- Negative prompt: removed/collapsed; use `conditioning zero out` [E1, Ep01 191:48–196:28].

## Prompts

- User prompt: not supplied. Insert the desired text into `CLIP Text Encode.text`.
- Negative prompt: none. Remove or collapse the negative prompt path and use `conditioning zero out` for negative conditioning [E1, Ep01 191:48–196:28].
- If an evidenced test string is needed: `portrait of a cat with a hat` [E1, Ep01 196:39–196:43].
- Wording guidance from the notes: use longer, precise prompts; explain literal details clearly; put text to be rendered in quotes [E1, Ep01 196:28–200:14].

## Steps

1. Do not install custom nodes for this plan. If the built-in template is available, open `Templates → image generation → Z image turbo text-to-image`; the notes say that template had no missing nodes [E1, Ep01 111:52–112:40].
2. If the template is not available or you are rebuilding the graph, add the nodes in the wiring table in that order.
3. Download the `Z image turbo FP8 AIO` small checkpoint. Exact filename and licence are not stated in evidence.
4. Place it in `models/checkpoints/Z image`, then refresh model lists with `R` [E1, Ep01 187:11–191:48, 190:13–190:23].
5. Select that checkpoint in `load checkpoint`.
6. Replace the ordinary empty latent with `empty SD3 latent` [E1, Ep01 191:48–196:28].
7. Remove or collapse the second negative text encoder; add `conditioning zero out` into the sampler's negative conditioning input [E1, Ep01 191:48–196:28].
8. Insert `model sampling Aura flow (as transcribed)` between the checkpoint model output and the sampler, and set shift to `3` [E1, Ep01 191:48–196:28].
9. Set steps `5`, CFG `1`, sampler `DPM++ SDE`, scheduler `beta` [E1, Ep01 191:48–196:28]. Leave seed and denoise at the workflow's existing values, because the notes do not state values for this workflow.
10. Start at about `1024` or lower if VRAM is limited. Keep batch `1`. Do not use `1600` unless a run shows the machine can handle it [E1, Ep01 187:11–191:48, 225:41–227:37].
11. Enter the positive prompt, run the graph, and save the image. Expect the first run to be slower because the model must load [E1, Ep01 190:47–190:55, 208:30–208:38].
12. If the run fails, do not guess new settings. Report the error and use the fallbacks below.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks — all missing facts are `unknown from provided evidence`:

- Required checkpoint with exact filename: unknown from provided evidence; `Z image turbo FP8 AIO` is a model name, not an exact filename.
- Files in the expected folder `models/checkpoints/Z image`: unknown from provided evidence; not confirmed installed.
- Required custom nodes installed and enabled: no custom nodes are named for this workflow; exact node availability in the user's ComfyUI version is unknown from provided evidence.
- ComfyUI version supports the node/model family: unknown from provided evidence.
- VRAM and OS compatibility with the chosen model size: unknown from provided evidence; M2 MacBook Air with 8 GB unified memory was supplied by the user but not verified in the notes.
- Paid or external API nodes: none in the selected graph.

Run check — smallest report needed from the user:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: keep this as a documented `E1` variant. Do not write “verified”, “tested”, or “works” from transcript, OCR, registry, or generated wiring. Promote only after an `E4` successful user run; if settings differ, update the plan to the reported settings and retain the original evidence timestamps.

## Warnings and fallbacks

- The notes were tested mainly on Windows with an Nvidia GPU; AMD and macOS are usually slower, and some features or custom nodes may behave differently [E1, Ep01 04:46–04:56]. Compatibility and speed on an M2 MacBook Air with 8 GB unified memory are not confirmed.
- `~3.57` seconds is the instructor's second/third-run AIO timing, not a promise for the user's machine [E1, Ep01 208:30–208:38, 215:38–216:04].
- FP8 can slightly reduce stability or detail [E1, Ep01 180:58–181:08]. AIO is easier and has fewer nodes, but cannot swap text encoder or VAE and duplicates components [E1, Ep01 181:22–181:26, 201:06–201:16, 202:31–202:35].
- Removing the negative prompt can break workflows; the documented fix is `conditioning zero out` [E1, Ep01 195:08–196:24].
- Z Image Turbo can take prompts literally; describe details explicitly [E1, Ep01 197:25–197:37].
- Higher batch and larger images use more VRAM; oversized models can load in parts, generate slowly, or crash [E1, Ep01 216:25–216:39, 226:11–226:24, 226:54–226:56, 227:16–227:21].
- If FP8 AIO does not fit, reduce dimensions first and keep batch `1`. The notes do not confirm another no-custom-node, low-VRAM text-to-image replacement. GGUF workflow 5C is a lower-VRAM documented path, but it uses GGUF-specific loaders and is therefore outside the user's constraint unless they are willing to install custom nodes [E1, Ep01 221:34–223:04].
- The exact checkpoint filename, licence, ComfyUI version, installed model files, and node availability are unknown from provided evidence.

## User action request

Run the plan once, then report the smallest verification record above. This is needed only to move the plan from `proposed` toward `E4 user-run verified`; do not change settings invisibly.

## Eval metadata

Trigger decision: fire
Refs loaded: SKILL.md, module_router.md, intake_contract.md, fast_lookup.md, workflow_catalog.md, notes/ep01.md, notes/ep24.md, notes/ep25.md, notes/ep36.md, model_registry.md, evidence_status.md, wiring_format.md, prompt_patterns.md, troubleshooting.md, verification_contract.md, upgrade_path.md, node_registry.md
Run-without-edits self-assessment: complete
Notes: Selected Ep01 Z Image Turbo AIO FP8 workflow 5A under the no-custom-node constraint; M2 8GB speed and exact model file remain unconfirmed.
