**Intake summary**

| Field | Value |
|---|---|
| Goal / output | Clean product photo: a ceramic mug on a pale background; single still image, no source asset supplied |
| Environment | Windows, NVIDIA GPU with 8 GB VRAM (user-provided) |
| Installed inventory | Not supplied — mark all model availability as unconfirmed (not `E3`) |
| Source assets | None; this is text-to-image, not edit/inpaint |
| Constraints | No custom nodes installed; prefer Z-Image Turbo if the evidence supports it |
| Workflow JSON | Not supplied; wiring table only, no JSON patch section |
| Mode | Mode A — goal plus environment, proceed with labelled assumptions |

Assumptions: AIO checkpoint is acceptable; 8 GB VRAM requires the smaller FP8 build; ComfyUI version is unknown from provided evidence.

**Selected workflow**

Ep01 / **Run Z image turbo AIO workflow 5A** — "Use newer AIO model with few steps and strong prompt following" [E1, Ep01 187:11–191:48]. Evidence tier: `E1 transcript` (with `E2`-style folder text in the note). Status: documented variant, not verified.

**Why this fits**

- Pure text-to-image with no input image, matching the request and the documented text-to-image pipeline [E1, Ep01 135:15–136:28].
- Z-Image Turbo is explicitly described as efficient, few steps, strong prompt understanding [E1, Ep01 183:01–183:05, 187:16–200:14], which suits a tightly specified product shot.
- The AIO 5A note directs "download FP8 small or BF16" and "use ~1024 or lower if VRAM limited" [E1, Ep01 187:11–191:48]; FP8 small is the low-VRAM choice for an 8 GB card. Z image turbo FP8 AIO is "FP8 small used for low VRAM; BF16 larger option if GPU supports" [E1, Ep01 189:12–189:44].
- 5A "uses load checkpoint containing diffusion model, text encoder, VAE" and is "easier and fewer nodes" [E1, Ep01 200:14–202:58], and the cited ComfyUI template example reports no missing nodes [E1, Ep01 111:52–112:40]. No custom node is named in the selected route. The Nunchaku alternatives require the Nunchaku loader and Nunchaku INT4/FP4 models; a normal Z image model cannot be used there [E1, Ep02 model_registry Notes], so they are excluded by the no-custom-nodes constraint.
- Ep39 / Product Ad is not selected: it takes a product image plus ad layout and builds a finished ad [E1, Ep39 24:48–25:41], which needs an asset the user does not have.

**Graph wiring table**

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `load checkpoint` (as written in note) | Loads the AIO checkpoint: model, text encoder, VAE | none | `clip text encode.clip` (inferred), `model sampling Aura flow shift 3.model` (inferred), `VAE decode.vae` (inferred) | checkpoint file: exact filename `not stated in evidence`; folder `models/checkpoints/Z image` | `E1, Ep01 187:11–191:48, 200:14–202:58` |
| 2 | `clip text encode` (as written in note) | Turns the positive prompt into conditioning | `load checkpoint.clip` (inferred) | `K sampler.positive` (inferred) | positive prompt from Prompts section | `E1, Ep01 198:37–198:40` |
| 3 | `conditioning zero out` as transcribed in note | Supplies empty negative conditioning instead of a negative prompt | `clip text encode.clip` (inferred) | `K sampler.negative` | none | `E1, Ep01 194:52–196:24` |
| 4 | `empty SD3 latent` | Defines latent width/height before the image exists | none | `K sampler.latent_image` (inferred) | ~1024 or lower on the long edge; exact width/height pair `not stated in evidence`; used here as proposed, inferred for 5A from the recreate workflow | `E1, Ep01 191:48–196:28, 187:11–191:48` |
| 5 | `model sampling Aura flow shift 3` (as written in note) | Shift inserted between model and sampler | `load checkpoint.model` (inferred) | `K sampler.model` | shift `3`; inferred for 5A — include only if workflow 5A does not already carry the shift | `E1, Ep01 191:48–196:28` |
| 6 | `K sampler` (as written in note) | Generates the latent from noise guided by the prompt | `model sampling Aura flow shift 3.model`, `clip text encode.positive`, `conditioning zero out.negative`, `empty SD3 latent.latent_image` (all inferred for 5A) | `VAE decode.samples` | steps `not stated in evidence` for 5A (proposed 5 from recreate workflow); CFG 1; DPM++ SDE; beta; seed fixed, exact value `not stated in evidence`; denoise `not stated in evidence` | `E1, Ep01 187:11–191:48, 191:48–196:28, 193:13–193:28` |
| 7 | `VAE decode` (as written in note) | Converts latent samples to visible pixels | `K sampler.output` (inferred), `load checkpoint.vae` (inferred) | `save image.image` | none | `E1, Ep01 207; 76:44–77:21` |
| 8 | `save image` (as written in note) | Writes the final image to the output folder | `VAE decode.image` | none | prefix `not stated in evidence` | `E1, Ep01 160` |

All unmarked links are inferred from the cited prose; no workflow JSON was supplied, so no link is presented as confirmed from a graph file. Exact numeric settings absent from the 5A note are kept as missing rather than filled in.

**Models and files**

| Item | Role | Folder | Licence note | Evidence / availability |
|---|---|---|---|---|
| Z image turbo FP8 AIO | Small all-in-one checkpoint; bundles diffusion model, text encoder and VAE | `models/checkpoints/Z image` | Z-Image Turbo license allows any use | `E1, Ep01 189:12–189:44, 189:12–201:19`; exact filename `not stated in evidence`; not confirmed installed |
| Z image turbo BF16 | Larger AIO option | `models/checkpoints/Z image` | Z-Image Turbo license allows any use | `E1, Ep01 189:12–189:22`; "use if card can run it"; not the 8 GB first choice; not confirmed installed |

Exact file names and model URLs are not present in the routed notes, so none are invented. No custom node pack is named in this route; the ComfyUI template example for Z image turbo text-to-image reported no missing nodes [E1, Ep01 111:52–112:40].

**Settings**

| Setting | Value | Evidence |
|---|---|---|
| Checkpoint | Z image turbo FP8 AIO; select after refresh with R | `E1, Ep01 187:11–191:48, 189:12–189:44` |
| Resolution | ~1024 or lower if VRAM limited; concrete proposal 1024 x 1024, exact pair not stated in evidence | `E1, Ep01 187:11–191:48` |
| Steps | Not stated in the 5A note; Z-Image Turbo recreate workflow documents 5; proposal 5 | `E1, Ep01 191:48–196:28` |
| CFG | 1 (recreate workflow); CFG also shown to change prompt adherence in the episode | `E1, Ep01 191:48–196:28, 129:03–129:12` |
| Sampler | DPM++ SDE | `E1, Ep01 193:13–193:26` |
| Scheduler | beta | `E1, Ep01 193:13–193:28` |
| Model sampling shift | 3, between model and sampler | `E1, Ep01 191:48–196:28` |
| Negative conditioning | Conditioning zero out; negative prompt removed/collapsed | `E1, Ep01 191:48–196:28` |
| Denoise | Not stated in evidence; full denoise inferred from empty latent | `E1, Ep01 135:15–136:28` |
| Seed | Fixed for repeatability; exact value not stated in evidence; random seed for variation | `E1, Ep01 76:01–76:08, 79:32–80:04` |
| Batch settings | Not stated in evidence | — |
| Frames | Not applicable, still image | — |

**Prompts**

Positive (new wording, built on the documented rules: core subject first, long precise detail, literal details spelled out):

```text
ceramic mug, clean studio product photo, a single plain cylindrical mug with a smooth matte glaze, centered in frame, pale off-white seamless background, soft even diffused light, gentle contact shadow, sharp focus on the mug, minimal uncluttered composition
```

Negative: none. Feed `conditioning zero out` into `K sampler.negative` rather than a text negative prompt [E1, Ep01 194:52–196:24]; newer models are noted to work better with the negative disabled [E1, Ep01 81:10–81:20].

Prompt rules applied: core idea first, details after [E1, Ep01 133:00–133:12]; longer precise prompts and clear explanation of literal details [E1, Ep01 196:28–198:24]; avoid camera-style phrases such as "photo taken with a DSLR camera", which produced a literal camera in the episode [E1, Ep01 250:16–250:20]. Optional emphasis by round brackets is documented but not used here [E1, Ep01 133:14–133:39].

**Steps**

1. Obtain the Z image turbo AIO workflow 5A from the episode workflow set, or open Templates → image generation → Z image turbo text-to-image as the TTI starting point [E1, Ep01 111:52–112:07, 187:11–187:18]. No URL is invented here.
2. Download the FP8 small AIO checkpoint referenced by that workflow [E1, Ep01 189:49–190:07] and place it in `models/checkpoints/Z image` [E1, Ep01 187:11–191:48].
3. Press R to refresh so the checkpoint appears [E1, Ep01 157; 187:11–191:48].
4. Select the FP8 AIO checkpoint in `load checkpoint`; confirm the graph is the AIO form (single checkpoint, no separate CLIP/VAE loaders) [E1, Ep01 200:14–202:58].
5. Set the positive prompt, the zero-out negative, the latent size, and the sampler settings above; use a fixed seed.
6. Queue the run. Expect the first run to be slower [E1, Ep01 187:11–191:48].
7. Read the result from the `save image` output folder; if the mug is cropped or distorted, lower the latent size before changing the model [E1, Ep01 187:11–191:48].
8. Report the run using the report format in the verification contract.

**Verification contract**

```text
Verification status: proposed | preflight-passed | E4 user-run verified
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Current status: `proposed`.

Preflight checks (only from user-provided material):

| Check | Result |
|---|---|
| Exact checkpoint file exists with expected filename | unknown from provided evidence |
| File is in `models/checkpoints/Z image` | unknown from provided evidence |
| Required nodes present and enabled | Core nodes named; no custom nodes named in this route; actual install unknown from provided evidence |
| ComfyUI version supports this model family | unknown from provided evidence |
| 8 GB VRAM and Windows compatible with chosen model size | FP8 small and ~1024 or lower are the documented low-VRAM path [E1, Ep01 189:12–189:44, 187:11–191:48]; exact checkpoint size not stated in evidence, so compatibility unknown from provided evidence |
| Paid or external API nodes labelled | None in this route |

Run check — report only what is needed:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: a model, node, setting, or workflow becomes default only after `E4 user-run verified`. Until then this stays a documented `E1` variant. A failed run keeps the fallback and records the failure; a successful run with different settings updates the plan to the reported settings while keeping the original evidence timestamps.

**Warnings and fallbacks**

- 8 GB VRAM: stay at ~1024 or lower and use FP8 small; BF16 is larger and only "use if card can run it" [E1, Ep01 189:12–189:22, 187:11–191:48]. Very large images can crash or be slow [E1, Ep01 120:01–122:21].
- Z image can read prompts literally; explain details clearly [E1, Ep01 197:27–197:37]. Prompt wording changes are needed for real variation because Z image can give similar results across seeds [E1, Ep02 20:21–20:59].
- If no 5A template is available: fallback is Ep01 / Recreate Z image turbo workflow from basic text-to-image, documented with steps 5, CFG 1, DPM++ SDE, beta, Aura flow shift 3, empty SD3 latent and conditioning zero out [E1, Ep01 191:48–196:28].
- If FP8 AIO still exceeds VRAM: fallback is Ep36 / Low-VRAM text-to-image workflow [E1, fast_lookup Ep36 08:00–08:08], which is a Qwen Image 2.1 path, not Z-Image Turbo.
- Later, for a finished advertisement with exact words, Ep39 / Product Ad exists but requires a product image input and an ad layout prompt [E1, Ep39 24:48–25:41].
- Excluded: Ep02 / Nunchaku Z image text-to-image, because Nunchaku needs its own node and Nunchaku INT4/FP4 models, and a normal Z image model will not work there [E1, Ep02 model_registry Notes].

**User action request**

Please supply the exact checkpoint filename you can download for "Z image turbo FP8 AIO" and your ComfyUI version or install type. Those are the smallest missing facts needed to turn preflight from `unknown from provided evidence` into a checked state; the graph itself does not otherwise change.

FILES_READ: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, references/workflow_catalog.md, references/wiring_format.md, references/evidence_status.md, references/verification_contract.md, notes/ep01.md, references/model_registry.md, references/prompt_patterns.md
ROUTE: Text-to-image (planning from notes)

## Eval metadata

Trigger decision: fire
Refs loaded: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, references/workflow_catalog.md, references/wiring_format.md, references/evidence_status.md, references/verification_contract.md, notes/ep01.md, references/model_registry.md, references/prompt_patterns.md
Run-without-edits self-assessment: complete
Note: The plan content above is the verbatim full skill output from the previous turn, written to this rerun-output path without edits to the plan sections.
