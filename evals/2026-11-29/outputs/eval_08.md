# Verification review: MOSS Image 4-step speed LoRA run

## Intake summary

- **Goal and output:** Decide whether the reported MOSS Image 4-step speed-LoRA run can be promoted to verified, and identify the smallest missing facts.
- **Environment supplied by user:** Not supplied. ComfyUI version, install type, OS, GPU/VRAM: unknown from provided evidence.
- **Installed inventory:** Not supplied. Exact model, encoder, VAE, LoRA filenames, and folders are `unknown from provided evidence`; files are **not confirmed installed**.
- **Source assets:** None supplied.
- **Workflow JSON:** None supplied; node labels used in the run are not supplied.
- **New evidence:** User report: output succeeded at `896x1152`, `4 steps`, `CFG 1`, with a “1-second Nunchaku-style speed LoRA”.
- **Run result:** Partial success report only. No output path or screenshot, prompt, exact files, exact LoRA strength, seed, sampler/scheduler, or error field was supplied.
- **Constraints:** Do not promote without `E4 user-run verified`.
- **Assumptions:** The word “succeeded” is accepted only as the user's statement, not as a checked result. “Nunchaku-style” is treated as an unverified label because the notes call it the MOSS speed LoRA / 4-step speed LoRA.
- **Mode:** D — run result supplied but incomplete.

## Selected workflow

- **Episode:** Ep40 — *MOSS Image in ComfyUI | Text to Image, Words & Layout (Ep40)*.
- **Workflow name:** *Speed LoRA* `[E1, Ep40 05:59–06:59]`.
- **Documented settings:** Keep `4 steps` and `CFG 1` because the speed LoRA was made for exactly that `[E1, Ep40 06:34]`; the visible sampler label is `KSampler (4 steps)` `[E1/E2 OCR, Ep40 06:29–06:40]`.
- **Visual-only details:** `896 x 1152` is shown in the source video `[E2 OCR, Ep40 06:18–06:40]`; the Download Models note lists `moss_image_sft_4step_V2.0.safetensors` at `1.19 GB`, to be placed in `ComfyUI/models/loras/moss` `[E2 OCR, Ep40 06:14–06:16]`; Load CLIP shows `Qwen 3.5 9B` `[E2 OCR, Ep40 06:18–06:40]`.
- **Evidence tier:** `E1 transcript` plus `E2 OCR` for source-video details. The user's partial report is not promoted to `E4`.

## Why this fits

- The user explicitly says they ran the MOSS Image 4-step workflow from the notes, so the verification route applies.
- The reported dimensions, step count, and CFG overlap the documented Ep40 speed-LoRA branch, but overlap is not enough for promotion.
- `verification_contract.md` requires an output image/video, prompt, settings, and no errors for `E4 user-run verified`. Those details are missing.
- `evidence_status.md` permits promotion only after `E4 user-run verified`; OCR labels and transcript settings are not run-proof.

## Graph wiring table

No new graph is proposed. This is a verification review of a reported run.

| Item | User report | Evidence check | Status |
|---|---|---|---|
| Workflow | MOSS Image 4-step workflow from the notes | Ep40 *Speed LoRA* `[E1, Ep40 05:59–06:59]` | `E1` documented; user's exact node labels not supplied |
| Dimensions | `896x1152` | `896 x 1152` appears in source video `[E2 OCR, Ep40 06:18–06:40]`; no user output screenshot supplied | `E2` source detail; user output not checked |
| Steps | `4` | `4 steps` and `KSampler (4 steps)` `[E1/E2 OCR, Ep40 06:29–06:40]` | `E1/E2` documented; user settings line not complete |
| CFG | `1` | `[E1, Ep40 06:34]` | `E1` documented; user settings line not complete |
| Speed LoRA | “1-second Nunchaku-style speed LoRA” | `Fast 4 Steps — A speed LoRA, 1 second` is a title card `[E2 OCR, Ep40 06:00–06:02]`; no Nunchaku label is in the notes | `E0` for “Nunchaku-style”; `E2` for the title card; exact LoRA strength `not legible` `[E1, Ep40 06:14–06:35]` |

## Models and files

| Name | Role | Folder / route | Evidence | Availability |
|---|---|---|---|---|
| MOSS Image SFT model | Primary text-to-image model | `diffusion_models/moss` | `[E1, Ep40 01:23–01:49]`; exact filename not stated | **Not confirmed installed** |
| Text encoder | Load CLIP shows `Qwen 3.5 9B` | Text encoders folder | `[E2 OCR, Ep40 06:18–06:40]`; exact filename not stated | **Not confirmed installed** |
| Small Flux 2 VAE | VAE for the MOSS graph | `VAE` folder | `[E1, Ep40 01:41–01:49]`; exact filename not stated | **Not confirmed installed** |
| `moss_image_sft_4step_V2.0.safetensors` | 4-step speed LoRA listed in Download Models | `ComfyUI/models/loras/moss` | `[E2 OCR, Ep40 06:14–06:16]`; 1.19 GB | **Not confirmed installed**; user did not give the exact LoRA filename |

The user must supply the exact filenames and folders used in this run. The source-video OCR names are not proof that the same files were present in the user's ComfyUI install.

## Settings

| Setting | Reported / documented value | Evidence |
|---|---|---|
| Dimensions | User: `896x1152` | Source video: `[E2 OCR, Ep40 06:18–06:40]` |
| Steps | User: `4`; documented: `4 steps` | `[E1, Ep40 06:34]`; `[E2 OCR, Ep40 06:29–06:40]` |
| CFG | User: `1`; documented: `CFG 1` | `[E1, Ep40 06:34]` |
| LoRA strength | `not stated in evidence`; numeric slider `not legible in sampled frames` | `[E1, Ep40 06:14–06:35]` |
| “1 second” | Title-card phrase, not a numeric LoRA strength | `[E2 OCR, Ep40 06:00–06:02]` |
| “Nunchaku-style” | `E0, needs source`; notes say MOSS speed LoRA / 4-step speed LoRA | `[E1, Ep40 05:59–06:59]` |
| Sampler / scheduler | `not stated in evidence` for this run | — |
| Seed | `not stated in evidence` for this run | — |
| Denoise | `not stated in evidence` for this run | — |
| Batch settings | `not stated in evidence` for this run | — |

## Prompts

No prompt was supplied. The exact prompt used is required before the run can be checked or reproduced.

## Steps

1. Do not promote this run to `E4 user-run verified` from the current message.
2. Fill in the run report below, including the exact prompt and any settings changed from the Ep40 speed-LoRA plan.
3. Add the exact model, text-encoder, VAE, and LoRA filenames plus the folders they were loaded from.
4. Add the exact numeric LoRA strength, seed, sampler, scheduler, denoise, and batch settings, or state that they were left at the workflow's existing values.
5. Give the output path or screenshot and state that there was no error text.
6. If “Nunchaku-style” is meant literally, supply the model card or node source for that label. Otherwise use the documented name *MOSS speed LoRA*.
7. After the complete report is checked, update the workflow to `E4 user-run verified` only if the output, prompt, settings, and no-error statement are consistent. If settings differ, update the plan to the reported settings and keep the original evidence timestamps.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks:

| Check | Result |
|---|---|
| Exact MOSS SFT, text encoder, VAE, and speed-LoRA files exist with exact filenames | `unknown from provided evidence` |
| Files are in the folders this ComfyUI install expects | `unknown from provided evidence` |
| Required custom nodes installed and enabled | `unknown from provided evidence` |
| ComfyUI version supports this node/model family | `unknown from provided evidence` |
| VRAM and OS constraints compatible with the chosen model size | `unknown from provided evidence` |
| Paid/external API nodes labelled | none named in the reported run; unknown from provided evidence for the user's exact graph |

Smallest run report needed:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Additional detail needed for this run: exact LoRA filename, exact numeric LoRA strength, and a source for “Nunchaku-style” if that label is literal.

Promotion rule: a successful user report becomes `E4 user-run verified` only when it contains enough detail to check the run. Until then, the workflow remains a documented `E1/E2` Ep40 variant at `proposed`.

## Warnings and fallbacks

- The current report lacks the output image/video, prompt, exact files, exact LoRA strength, and no-error confirmation. Promotion is blocked by missing detail, not by a detected failure.
- `1 second` is source-video title-card text `[E2 OCR, Ep40 06:00–06:02]`, not a slider value; the numeric LoRA strength is `not legible in sampled frames` `[E1, Ep40 06:14–06:35]`.
- `Nunchaku-style` is unsupported by the notes; do not silently relabel the documented MOSS speed LoRA as a Nunchaku model.
- `896x1152` in the notes is `E2 OCR` from the source video; it is not evidence of the user's output unless the user supplies a screenshot or path.
- If the run fails on recheck, keep the previous Ep40 text-to-image workflow without the speed LoRA as the fallback and record the failure.
- If the run succeeds with different settings, update the plan to the reported settings while keeping the original evidence timestamps.

## User action request

Please send the six run-report fields above, plus the exact LoRA filename, exact numeric LoRA strength, and a source for `Nunchaku-style` if that is the literal model name. The smallest missing set that can move this to `E4 user-run verified` is: exact prompt, exact model/LoRA files and folders, exact settings, output screenshot/path, and confirmation of no error.

## Eval metadata

Trigger decision: fire
Refs loaded: SKILL.md, module_router.md, intake_contract.md, verification_contract.md, evidence_status.md, ep40.md
Run-without-edits self-assessment: complete
Notes: No promotion; partial run report treated as proposed, with E2 OCR details and E0 Nunchaku label clearly separated.
