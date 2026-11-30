# ComfyUI workflow plan: ceramic mug product photo (Z-Image Turbo)

## Intake summary

- **Goal and output:** Clean product photo of a ceramic mug on a pale background; one generated image.
- **Environment supplied by user:** Windows; NVIDIA GPU with 8 GB VRAM; no custom nodes installed. ComfyUI version and install type not stated.
- **Installed inventory:** Not supplied. All model files below are **not confirmed installed**.
- **Source assets:** Text description only; no reference image or mask supplied, so this is text-to-image, not edit/inpaint.
- **Workflow JSON:** None supplied; wiring below is a planning table, not an importable file.
- **New evidence:** None supplied beyond the documented playlist snapshot (`2026-11-29`).
- **Run result:** None supplied.
- **Constraints:** No custom nodes; low-VRAM hardware; keep to documented playlist evidence.
- **Assumptions:** Standard ComfyUI nodes are available; the user will download and place the checkpoint themselves; 768x768 start is chosen because the evidence explicitly offers 768 for low VRAM.
- **Mode:** A — goal only, proceed with labelled assumptions; no intake form needed.

## Selected workflow

- **Episode:** Ep01 — *ComfyUI Course - Learn ComfyUI From Scratch | Full 5 Hour Course*.
- **Workflow name:** *Run Z image turbo AIO workflow 5A* (workflow name, not a model name) `[E1, Ep01 187:11–191:48]`.
- **Exact node/settings source:** *Recreate Z image turbo workflow from basic text-to-image* `[E1, Ep01 191:48–196:28]`.
- **Evidence tier:** `E1 transcript` for workflow, nodes, and settings; no `E2 OCR`, `E3 inventory`, or `E4 run` evidence supplied.
- **Model requested by user:** Z-Image Turbo is evidenced in Ep01 (`E1/E2` snapshot), so the request is supported by the documented playlist.

## Why this fits

- The user wants text-only generation with a short, concrete subject: this matches the Ep01 Z-Image Turbo text-to-image line (`Templates → image generation → Z image turbo text-to-image` at `[112:02]–[112:07]`; AIO workflow 5A at `[187:11]–[191:48]`).
- Z-Image Turbo is documented as fast, few-step, and strong at prompt following `[E1, Ep01 1419–1422]`, which suits a controlled studio product image.
- The 8 GB / no-custom-nodes constraint fits AIO workflow 5A: it is described as easy, with fewer nodes and less setup `[E1, Ep01 200:56–201:04]`, the FP8 small checkpoint is explicitly used for low VRAM `[E1, Ep01 189:12–189:27]`, and 768 width/height is the stated low-VRAM size `[E1, Ep01 192:31–192:37]`.
- Ep39 *Product Ad* requires a product image `[E1, Ep39 24:48–25:41]`, so it does not fit a text-only request; it is listed as a fallback only.

## Graph wiring table

Node labels are preserved as in the episode notes / node registry. Connections marked `inferred` are derived from prose, not from a supplied JSON or visible wiring.

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `Load Checkpoint` | Loads the Z-Image Turbo AIO checkpoint containing diffusion model, text encoder, and VAE | none | `Load Checkpoint.CLIP -> CLIP Text Encode (positive).clip` `[inferred]`; `Load Checkpoint.CLIP -> CLIP Text Encode (negative, emptied).clip` `[inferred]`; `Load Checkpoint.MODEL -> model sampling Aura flow.model` `[inferred]`; `Load Checkpoint.VAE -> VAE Decode.vae` `[inferred]` | checkpoint: Z image turbo FP8 AIO small (exact filename `not stated in evidence`; select from dropdown) | `E1, Ep01 187:11–191:48; 200:14–201:16` |
| 2 | `CLIP Text Encode` (positive) | Encodes the positive prompt | `Load Checkpoint.CLIP -> CLIP Text Encode (positive).clip` `[inferred]` | `CLIP Text Encode (positive).CONDITIONING -> KSampler.positive` `[inferred]` | text: positive prompt in the Prompts section | `E1, Ep01 80:05–84:50; 191:48–196:28` |
| 3 | `CLIP Text Encode` (negative, emptied) | Supplies conditioning to the zero-out node; negative prompt text itself is removed/collapsed | `Load Checkpoint.CLIP -> CLIP Text Encode (negative, emptied).clip` `[inferred]` | `CLIP Text Encode (negative, emptied).CONDITIONING -> conditioning zero out.conditioning` `[inferred]` | text field empty | `E1, Ep01 191:48–196:28; 195:08–196:24` |
| 4 | `conditioning zero out` | Replaces negative conditioning with neutral zeroed conditioning so the sampler still receives a negative input | `CLIP Text Encode (negative, emptied).CONDITIONING -> conditioning zero out.conditioning` `[inferred]` | `conditioning zero out.CONDITIONING -> KSampler.negative` `[inferred]` | no numeric setting stated in evidence | `E1, Ep01 194:52–196:24` |
| 5 | `empty SD3 latent` | Latent node for the newer model, replacing the older empty latent | none | `empty SD3 latent.LATENT -> KSampler.latent_image` `[inferred]` | width/height `768` / `768` for low VRAM (`E1, Ep01 192:31–192:37`); `~1024 or lower` if VRAM limited (`E1, Ep01 187:11–191:48`); batch `not stated in evidence` | `E1, Ep01 192:02–192:37` |
| 6 | `model sampling Aura flow (as transcribed)` | Applies the sampling patch to the model before the KSampler; label preserved as transcribed | `Load Checkpoint.MODEL -> model sampling Aura flow.model` `[inferred]` | `model sampling Aura flow.MODEL -> KSampler.model` `[inferred]` | shift `3` (`E1, Ep01 193:42–193:46`) | `E1, Ep01 193:17–194:43` |
| 7 | `KSampler` | Runs generation with the Z-Image Turbo settings | `model sampling Aura flow.MODEL -> KSampler.model` `[inferred]`; `CLIP Text Encode (positive).CONDITIONING -> KSampler.positive` `[inferred]`; `conditioning zero out.CONDITIONING -> KSampler.negative` `[inferred]`; `empty SD3 latent.LATENT -> KSampler.latent_image` `[inferred]` | `KSampler.LATENT -> VAE Decode.samples` `[inferred]` | steps `5`; CFG `1`; sampler `DPM++ SDE`; scheduler `beta`; seed `not stated in evidence`; denoise `not stated in evidence` | `E1, Ep01 193:02–193:28; 194:52–196:24` |
| 8 | `VAE Decode` | Decodes the generated latent into an image | `KSampler.LATENT -> VAE Decode.samples` `[inferred]`; `Load Checkpoint.VAE -> VAE Decode.vae` `[inferred]` | `VAE Decode.IMAGE -> Save Image.images` `[inferred]` | no setting stated in evidence | `E1, Ep01 80:05–84:50; 200:14–201:16` |
| 9 | `Save Image` | Writes the image to the output folder | `VAE Decode.IMAGE -> Save Image.images` `[inferred]` | none | filename prefix `not stated in evidence` | `E1, Ep01 80:05–84:50` |

## Models and files

| Name | Role | Folder | Licence / caveat | Evidence | Availability |
|---|---|---|---|---|---|
| `Z image turbo FP8 AIO` (small all-in-one; exact filename `not stated in evidence`) | Checkpoint containing diffusion model + text encoder + VAE for workflow 5A | `models/checkpoints/Z image` | FP8 small is the documented low-VRAM choice; exact model card not supplied, so check its licence page before paid use. Z-Image Turbo is recorded as allowing any use in the snapshot; generic Hugging Face files may require sign-in/terms `[E1, Ep01 183:08–183:20]` | `E1, Ep01 189:12–189:44; 200:14–201:16`; registry `E1 snapshot 1435–1438` | **Not confirmed installed** |
| `Z image turbo BF16` | Larger AIO option only if the card supports it | `models/checkpoints/Z image` | Larger; not recommended as first choice for 8 GB | `E1, Ep01 189:12–189:22`; registry `E1 snapshot 1431–1434` | **Not confirmed installed** |
| `Z image turbo Q4_K_S GGUF` | Lower-VRAM diffusion model for workflow 5C fallback | `models/diffusion_models/Z image` | Lower Q reduces quality; Q4 was good but below Q8 in the transcript test | `E1, Ep01 211:33–215:43; 213:16–213:22` | **Not confirmed installed** |
| `Z image turbo Q8 GGUF` | Clearer fallback diffusion model | `models/diffusion_models/Z image` | Around 7 GB; clearer/fewer mistakes than Q4; needs GGUF text encoder, not a SafeTensors one | `E1, Ep01 215:55–218:07; 216:10–216:24` | **Not confirmed installed** |
| GGUF text encoder (exact filename `not stated in evidence`) | Required with GGUF workflow 5C | `models/text_encoders` | Do not put a SafeTensors text encoder in a GGUF CLIP loader; it can run but produce unexpected results | `E1, Ep01 212:21–212:33; 215:09–215:18` | **Not confirmed installed** |
| Z image VAE (exact filename `not stated in evidence`) | Required with modular / GGUF workflows; already bundled in AIO | `models/vae` | Wrong VAE is a listed error source | `E1, Ep02 registry 1463–1466; Ep02 21:47–21:53` | **Not confirmed installed** |

## Settings

| Setting | Value | Evidence |
|---|---|---|
| Sampler | `DPM++ SDE` | `[E1, Ep01 193:13–193:26]` |
| Steps | `5` | `[E1, Ep01 193:02–193:12]` |
| CFG | `1` (CFG 1 ignores the negative prompt) | `[E1, Ep01 193:04–193:19]` |
| Scheduler | `beta` | `[E1, Ep01 193:13–193:28]` |
| Model sampling shift | `3` on `model sampling Aura flow (as transcribed)` | `[E1, Ep01 193:42–193:46]` |
| Dimensions | Start `768 x 768` on 8 GB; `~1024 or lower` only if VRAM allows | `[E1, Ep01 192:31–192:37; 187:11–191:48]` |
| Denoise | `not stated in evidence` | — |
| Seed | `not stated in evidence`; fixed seed repeats the same image, seed changes give smaller variation on Z-Image Turbo | `[E1, Ep01 79:12–80:04; 198:02–198:24]` |
| Batch settings | `not stated in evidence` for this workflow; higher batch uses more VRAM | `[E1, Ep01 226:11–226:24]` |
| Frames | Not applicable (text-to-image, not video) | — |

## Prompts

- **Positive prompt (crafted from the user's stated goal; no exact mug prompt exists in the transcript):**
  `clean studio product photo of a single ceramic mug, pale neutral background, soft even diffused light, gentle contact shadow, sharp focus, minimal composition, centered subject`
- **Negative prompt:** none. The negative conditioning is neutralised by `conditioning zero out`; CFG `1` means the negative prompt is ignored `[E1, Ep01 193:15–193:19, 195:39–196:24]`.
- **Prompt wording rules from evidence:** put the core subject first and details after `[E1, Ep01 133:00–133:12]`; use longer, precise descriptions rather than relying on seed changes `[E1, Ep01 196:28–198:24]`; explain literal details plainly because the model can take prompts literally `[E1, Ep01 197:25–197:37]`; avoid camera-literal phrases such as `photo taken with a DSLR camera`, which produced a literal camera in the transcript `[E1, Ep01 250:16–250:20]`; put any exact text the image must show in quotes `[E1, Ep01 199:04–199:13]` — no text was requested here.

## Steps

1. Confirm ComfyUI is running with its standard nodes; workflow 5A needs no custom nodes, and no third-party node packs are used in this plan `[E1, Ep01 200:56–201:04]`.
2. Download the Z image turbo FP8 AIO small checkpoint from the model links referenced by workflow 5A `[E1, Ep01 187:16–189:52]`. Exact filename is `not stated in evidence`; use the file offered by the documented source and record its name in the run report.
3. Place the file in `models/checkpoints/Z image` and press `R` in ComfyUI to refresh node definitions so the dropdown sees it `[E1, Ep01 189:12–189:44, 190:27–190:42]`.
4. Build the graph from the wiring table above. As a shortcut, open `Templates → image generation → Z image turbo text-to-image` and confirm each node matches the table; the template's missing-model message should list the same folders `[E1, Ep01 112:02–112:07, 111:52–112:40]`.
5. Set `Load Checkpoint` to the FP8 AIO checkpoint; set `empty SD3 latent` to `768 x 768`; set `KSampler` to steps `5`, CFG `1`, `DPM++ SDE`, `beta`; set `model sampling Aura flow (as transcribed)` shift to `3`; leave the negative `CLIP Text Encode` empty and routed through `conditioning zero out`.
6. Paste the positive prompt, leave seed as-is (or fix it for repeatability), and run the queue.
7. Inspect the saved image. If VRAM permits, retry at `~1024` width/height; do not jump straight to `1600`, which the transcript ties to a newer model and a larger GPU `[E1, Ep01 191:12–191:31]`.
8. Report the run details in the Verification contract block below. No promotion to `verified` happens in this document.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

**Preflight checks (from user-provided evidence only):**

| Check | Result |
|---|---|
| Required checkpoint file exists with exact filename | `unknown from provided evidence` — no inventory supplied |
| File is in `models/checkpoints/Z image` | `unknown from provided evidence` — instruction supplied, placement not confirmed |
| Required custom nodes installed/enabled | No custom nodes required for AIO 5A `[E1, Ep01 200:56–201:04]`; user states none installed, so no conflict |
| ComfyUI version supports node/model family | `unknown from provided evidence` |
| VRAM and OS compatible with chosen model size | Windows + 8 GB NVIDIA is within the documented low-VRAM branch only if the FP8 small checkpoint is used at `768` (`E1`); run success not confirmed |
| Paid/external API nodes labelled | None used; no API calls in this plan |

**Smallest run report needed:**

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

## Warnings and fallbacks

- **Negative prompt removal:** removing the negative prompt input can break the graph; keep `conditioning zero out` in place `[E1, Ep01 195:08–196:24]`.
- **FP8 trade-off:** FP8 may slightly reduce stability/detail; AIO cannot swap text encoder or VAE `[E1, Ep01 181:04–181:08, 201:06–201:16]`.
- **VRAM:** bigger images raise VRAM use and higher batch sizes use more VRAM `[E1, Ep01 227:16–227:21, 226:11–226:24]`; oversized models can load in parts, slow generation, or crash ComfyUI `[E1, Ep01 216:25–216:39]`; best speed depends on GPU, drivers, and VRAM and must be personally tested `[E1, Ep01 208:45–209:00]`.
- **Licensing:** Z-Image Turbo is recorded as allowing any use in the snapshot, but the exact file's model card controls; some Hugging Face models need sign-in and have terms or country limits `[E1, Ep01 183:08–183:20]`. No paid-work claim is made for an unsupplied exact filename.
- **Prompt behaviour:** the model can be literal and seed variation is small, so describe the pale background and mug explicitly rather than relying on random seeds `[E1, Ep01 197:25–197:37, 198:02–198:24]`.
- **Fallback model/wiring A:** if the AIO checkpoint does not fit 8 GB, switch to modular workflow 5B (`load diffusion model` + `load clip` + `load VAE`, type `Lumina 2`) `[E1, Ep01 219:40–221:33]`.
- **Fallback model/wiring B:** workflow 5C with `Z image turbo Q4_K_S GGUF` plus a GGUF text encoder lowers memory further; Q8 GGUF is clearer but ~7 GB `[E1, Ep01 211:33–215:43, 215:55–218:07]`. Do not use a SafeTensors text encoder in the GGUF CLIP loader `[E1, Ep01 215:09–215:18]`.
- **Fallback workflow:** Ep39 *Realism Pass / Z-Image Turbo* can make an existing generated image look more photographic `[E1, Ep39 04:12–05:59]`, and Ep39 *Product Ad* builds a finished ad from a product image `[E1, Ep39 24:48–25:41]`. Both need an existing image and are not the default for this text-only request.

## User action request

Run the graph above and return the smallest run report in the Verification contract block. If the first run fails on 8 GB, include the error text and the exact checkpoint filename; that is the one missing fact needed to move this plan from `proposed` toward `E4 user-run verified`.

## Eval metadata

Trigger decision: fire
Refs loaded: module_router.md, intake_contract.md, fast_lookup.md, workflow_catalog.md, ep01.md, model_registry.md, prompt_patterns.md, node_registry.md, evidence_status.md, wiring_format.md, troubleshooting.md, verification_contract.md
Run-without-edits self-assessment: complete
Notes: Z-Image Turbo is E1-evidenced in Ep01; plan stays proposed until a user run.
