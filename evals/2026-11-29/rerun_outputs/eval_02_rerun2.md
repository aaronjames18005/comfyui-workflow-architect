FILES_READ: /Users/aaronjames/.claude/skills/comfyui-workflow-architect/SKILL.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/module_router.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/intake_contract.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/fast_lookup.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/evidence_status.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/verification_contract.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/wiring_format.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/workflow_catalog.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/notes/ep01.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/notes/ep02.md, /Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/model_registry.md

Route: text-to-image; comparative "fastest"; source-constrained plan from documented notes. No `Workflow JSON patches` section is included because no JSON patch was requested.

## Intake summary
- **Goal/output:** choose the fastest documented ComfyUI text-to-image workflow for a user who has Z image turbo installed; provide nodes and settings.
- **User-provided fields:** ComfyUI named; goal is fastest text-to-image; installed inventory is a broad user claim, "Z image turbo installed"; no exact filename, folder, GPU/VRAM, ComfyUI version, source prompt, workflow JSON, new evidence, or run result was supplied; constraint is to keep to documented evidence and invent nothing.
- **Assumptions:** "Z image turbo installed" is `E3 user inventory` only. It does not prove the file is a Nunchaku INT4/FP4 model, an AIO checkpoint, FP8 scaled, GGUF, or a particular filename/folder. Because the user asks for fastest and does not specify Nunchaku, use the documented standard Z image turbo path that matches a normal installed Z image turbo model; treat Nunchaku as a faster conditional fallback only if the exact converted model is actually present.
- **Mode:** Mode B narrow inventory claim, but exact files are missing. This produces a plan plus preflight checks, not a verified workflow.

## Selected workflow
- **Episode:** Ep01.
- **Workflow:** `Run Z image turbo AIO workflow 5A`, with the documented `Recreate Z image turbo workflow from basic text-to-image` settings used as the node-level settings basis for the Z image turbo graph.
- **Evidence tier:** `E1 transcript` / `E2 visual/OCR` from Ep01; installed Z image turbo availability is `E3 user inventory` but exact file identity is unconfirmed.
- **Selection note:** this is the fastest directly usable path supported for a normal installed Z image turbo model. The separate Nunchaku Z image workflow is documented as faster, but only with a converted Nunchaku INT4/FP4 model and Nunchaku loader, which is not established by the user's inventory claim.

## Why this fits
- The request is explicitly ComfyUI text-to-image, so the route is text-to-image. Candidate rows were limited to the text-to-image/fastest-relevant rows already named in `fast_lookup.md`: Ep02 Nunchaku Z image, Ep01 AIO workflow 5A, and Ep01 recreate Z image turbo from basic text-to-image.
- Ep01 documents Z image turbo as efficient with few steps and strong prompt understanding [188:06]–[189:07], `E1`.
- Ep01 workflow 5A is documented as a direct run path using a Z image turbo AIO checkpoint in `models/checkpoints/Z image` [187:11]–[191:48], `E1`.
- Ep01 reports AIO first run around 8 seconds and later runs around 3.57 seconds under the recorded setup [208:30]–[208:38], `E1`; modular loaded slower but later runs faster on the recording system, and on an older PC modular was faster [208:45]–[209:00], `E1`.
- Ep02 documents Nunchaku Z image as faster than the FP8 workflow 5B comparison: later runs under 4 seconds on the recording card [08:36]–[08:57], `E1`, with the FP8 workflow around 6 seconds in the same comparison [09:14]–[09:19], `E1`; however Ep02 also states that a normal Z image model will not work with the Nunchaku loader and must be a converted Nunchaku INT4/FP4 model [06:33]–[06:39], [10:01]–[10:09], `E1`.
- Since the user only said "Z image turbo installed," selecting Nunchaku as the primary graph would require an unstated model conversion. The documented non-invented default is therefore Ep01 workflow 5A.

## Graph wiring table
- Exact node labels below are from Ep01 notes/catalog. Where the source gives a generic or partly transcribed label, that is preserved rather than corrected. Connections marked `inferred` are derived from the documented role sequence rather than a supplied JSON.

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---:|---|---|---|---|---|---|
| 1 | `load checkpoint` | loads AIO checkpoint containing diffusion model, text encoder, and VAE (`E1`, [200:14]–[202:58]) | none stated | `clip text encode.clip`; `empty latent image` seed path; `K sampler.model` through the documented Z image sampler-model path | checkpoint: exact installed Z image turbo AIO filename `not confirmed installed` | `E1` graph role; file availability `E3` unconfirmed exact file |
| 2 | `clip text encode` | converts human text prompts (`E1`, [198]) | `load checkpoint.clip` | `K sampler.positive`; negative conditioning is replaced downstream by `conditioning zero out` | positive prompt: user prompt not supplied | `E1` |
| 3 | `empty SD3 latent` | defines width/height latent image for Z image turbo (`E1`/`E2`, [191:48]–[196:28]) | width/height values | `K sampler.latent_image` | width/height: ~1024 good start [191:31]–[191:37]; 1600 possible [191:12]–[191:31]; 768 for low VRAM [192:31]–[192:37] | `E1`/`E2` |
| 4 | `conditioning zero out` | replaces negative conditioning with neutral zeroed conditioning (`E1`, [195:39]–[196:24]) | `clip text encode.conditioning` (`inferred`) | `K sampler.negative` (`inferred` from "conditioning zero out into negative input," [191:48]–[196:28]) | no numeric setting stated | `E1` role; exact link `inferred` |
| 5 | `ModelSamplingAuraFlow` | model sampling node inserted between model and K Sampler (`E1`, [193:42]–[193:46], [191:48]–[196:28]) | `load checkpoint.model` (`inferred`) | `K sampler.model` (`inferred`) | shift `3` [193:42]–[193:46] | `E1`; exact link `inferred` |
| 6 | `K sampler` | core generation node; seed, steps, CFG, sampler, scheduler (`E1`, [201]) | `ModelSamplingAuraFlow.model`; `clip text encode.conditioning`; `conditioning zero out.conditioning`; `empty SD3 latent.latent` (`inferred`) | `VAE decode.latent` (`inferred`) | steps `5`; CFG `1`; sampler `DPM++ SDE`; scheduler `beta`; seed fixed only for comparisons [193:02]–[193:28], [209:02]–[209:11] | `E1` settings; links `inferred` |
| 7 | `VAE decode` | decodes latent to image (`E1`, [207]) | `K sampler.output`; `load checkpoint.vae` (`inferred`) | `preview image / preview nodes` (`inferred`) | no numeric setting stated | `E1` role; links `inferred` |
| 8 | `preview image / preview nodes` | image preview nodes (`E1`, [209]) | `VAE decode.image` (`inferred`) | output preview/save as configured in the loaded workflow | not stated in evidence | `E1` role; exact save node not stated |

## Models and files
- **Z image turbo AIO checkpoint:** role is a bundled Z image turbo checkpoint containing diffusion model, text encoder, and VAE for workflow 5A (`E1`, [200:14]–[202:58]). Place in `models/checkpoints/Z image` (`E1`, [187:11]–[191:48]). Exact filename is `not confirmed installed`.
- **FP8 small / BF16 variants:** FP8 is documented as small for low VRAM and BF16 as bigger (`E1`, [189:12]–[189:27]); FP8 uses less memory than FP16 (`E1`, [203:35]–[203:39]); scaled FP8 is calibrated for better precision/quality/stability (`E1`, [203:48]–[204:00]). These are format guidance, not proof of which file the user has.
- **Nunchaku INT4/FP4 Z image:** not required for the selected workflow. If used instead, it must be a converted Nunchaku INT4/FP4 model and must use `nunchaku loader`; a normal Z image model will not work (`E1`, Ep02 [06:33]–[06:39], [10:04]–[10:09]). FP4 is documented for RTX 50 series/newer cards; INT4 for RTX 40/30/older cards (`E1`, Ep02 [06:46]–[06:58], [07:22]–[07:34], [16:44]–[17:03]). Not confirmed installed.
- **Licence note:** notes-row text says `Z-Image Turbo license allows any use`, but that row has no timestamp in the sampled registry; treat as a broad note, not a verified current licence review.

## Settings
- **Sampler:** `DPM++ SDE` (`E1`, [193:13]–[193:28]).
- **Scheduler:** `beta` (`E1`, [193:13]–[193:28]).
- **Steps:** `5` (`E1`, [193:02]–[193:12]).
- **CFG:** `1` (`E1`, [193:04]–[193:12]); CFG 1 ignores negative prompt (`E1`, [193:15]–[193:19]).
- **Model sampling:** `ModelSamplingAuraFlow` shift `3`, inserted between model and K Sampler (`E1`, [193:42]–[193:46]).
- **Negative conditioning:** use `conditioning zero out` into the negative input (`E1`/`E2`, [191:48]–[196:28]).
- **Dimensions:** ~1024 is a good starting point (`E1`, [191:31]–[191:37]); 1600 is possible (`E1`, [191:12]–[191:31]); 768 for low VRAM (`E1`, [192:31]–[192:37]).
- **Seed:** any seed for generation; use a fixed seed only when comparing models/settings (`E1`, [209:02]–[209:11], [217:12]–[217:17]).
- **Batch size:** not stated in evidence.
- **Denoise:** not stated in evidence for text-to-image.
- **Frames:** not applicable to this still-image workflow.

## Prompts
- No prompt text was supplied, so no exact prompt can be grounded in the user's request.
- Positive prompt: use the user's own text in `clip text encode`; the user prompt is `not stated in evidence`.
- Negative prompt: not used in the selected settings because CFG `1` ignores the negative prompt (`E1`, [193:15]–[193:19]) and the documented graph replaces negative conditioning with `conditioning zero out` (`E1`/`E2`, [195:39]–[196:24]).
- Prompt wording/layout rules: not stated in the selected evidence.

## Steps
1. Confirm that the installed file is a Z image turbo AIO checkpoint usable by workflow 5A; the exact filename and folder are unconfirmed from the user's inventory claim.
2. Place the checkpoint in `models/checkpoints/Z image` if it is not already there (`E1`, [187:11]–[191:48]).
3. Open workflow 5A in ComfyUI and select the Z image turbo checkpoint in `load checkpoint` (`E1`, [187:11]–[191:48], [200:14]–[202:58]).
4. Set the image size to ~1024, or 768 if VRAM is limited (`E1`, [191:31]–[191:37], [192:31]–[192:37]).
5. Set steps `5`, CFG `1`, `DPM++ SDE`, `beta`, and `ModelSamplingAuraFlow` shift `3` (`E1`, [193:02]–[193:46]).
6. Keep the negative conditioning path as the documented `conditioning zero out` branch (`E1`/`E2`, [195:39]–[196:24]).
7. Enter the user's own positive prompt; no benchmark prompt is asserted here because none was supplied.
8. Run once; expect the first run to be slower than later runs (`E1`, [190:47]–[190:55], [190:56]–[191:02], [208:30]–[208:38]).
9. For fair speed comparisons, use the same settings, fixed seed, unload models, and clear cache (`E1`, [208:05]–[208:28], [209:02]–[209:11]).

## Verification contract
Verification status: proposed | preflight-passed | E4 user-run verified
Owner of run: user
Skill may promote: no, until E4 user-run verified

- Current status is `proposed`: the evidence supports a plan, not a successful run with the user's exact files.
- Preflight checks before treating this as usable:
  - Exact installed Z image turbo filename and format are known and match workflow 5A requirements.
  - Checkpoint is present in `models/checkpoints/Z image`.
  - ComfyUI loads the workflow with `load checkpoint`, `clip text encode`, `empty SD3 latent`, `conditioning zero out`, `ModelSamplingAuraFlow`, `K sampler`, `VAE decode`, and preview/save nodes.
  - Steps `5`, CFG `1`, `DPM++ SDE`, `beta`, shift `3`, and chosen width/height are set as listed.
  - No Nunchaku loader is used with a non-Nunchaku Z image model.
- Smallest run report needed to advance verification:
  - Exact checkpoint filename used.
  - ComfyUI version/install type and GPU/VRAM.
  - Width/height, steps, CFG, sampler, scheduler, shift, and seed.
  - Success/failure, generation time if measured, and a screenshot or output description.

## Warnings and fallbacks
- Do not use the Nunchaku loader with a normal Z image turbo model; the notes state that a normal Z image model will not work there and must be converted to Nunchaku INT4/FP4 (`E1`, Ep02 [06:33]–[06:39], [10:04]–[10:09]).
- If the user's installed model is actually a Nunchaku INT4/FP4 Z image model, the documented faster fallback is `Ep02 / Nunchaku Z image text-to-image`: use `nunchaku loader` instead of `load diffusion model`, place the model in `models/diffusion models/Z image`, text encoder in `models/text encoders`, VAE in `models/VAE`, choose FP4 for RTX 50/newer or INT4 for RTX 40/30/older, choose R-number by quality/VRAM, then refresh/select/run (`E1`, Ep02 [06:00]–[09:44], [10:13]–[10:47]).
- If the installed model is modular rather than AIO, use workflow 5B with `load diffusion model`, `load clip`, and `load VAE`; AIO uses `load checkpoint` and is easier, while modular saves disk and allows swapping components (`E1`, [200:14]–[202:58]).
- If VRAM is limited, lower dimensions toward 768 or use a smaller FP8/GGUF-style model only if the exact file and workflow compatibility are confirmed (`E1`, [192:31]–[192:37], [203:35]–[203:39], [211:33]–[211:43]).
- The fastest ranking is snapshot evidence as of `2026-11-29`, not a live benchmark of the user's machine.

## Eval metadata
- **Trigger decision:** Triggered. Explicit ComfyUI request with a named model family and a request for workflow/node/settings selection.
- **Refs loaded from FILES_READ:** `SKILL.md`, `module_router.md`, `intake_contract.md`, `fast_lookup.md`, `evidence_status.md`, `verification_contract.md`, `wiring_format.md`, `workflow_catalog.md`, `notes/ep01.md`, `notes/ep02.md`, `model_registry.md`; duplicates from later narrow re-reads are not relisted. No eval files or prior-run files were read.
- **Run-without-edits self-assessment:** Pass with a condition. The answer stays within documented evidence, keeps exact filenames/GPU/VRAM/prompt/settings unknown where absent, includes the required verification block, and omits Workflow JSON patches. It does not prove the user's exact Z image turbo file is AIO or compatible.
- **Factual note:** The selected workflow is Ep01 workflow 5A because Nunchaku speed evidence requires a converted Nunchaku INT4/FP4 model that the user did not state they have.
