# ComfyUI Workflow Architect — Troubleshooting: `value not in list` after installing a new model

## Intake summary

| Field | Value supplied by user |
|---|---|
| Goal / output | Diagnose a failed prompt execution in ComfyUI after installing a new model; console reports `value not in list`. Explicitly: "Do not build a new workflow unless you must." |
| Environment | ComfyUI + Easy Installer named. Version, Desktop/Cloud/portable variant, OS, GPU, VRAM: not stated → assumed unknown. |
| Installed inventory | Not supplied. Model filename, folder, and node pack are `unknown from provided evidence`; model is **not confirmed installed**. |
| Source assets | Not applicable (troubleshooting, not a generation request). |
| Workflow JSON | None supplied. No graph grounded in a file. |
| New evidence | Console error text only: `prompt execution failed` / `value not in list`. No screenshot, no full traceback, no node label. |
| Run result | Failed run reported; no output, no settings, no successful report → cannot promote anything. |
| Constraints | No new workflow requested; troubleshooting-only scope. |

Assumptions (labelled, not confirmed): the newly installed file may have been added while ComfyUI was already open, the download may not have completed before selection, or the selected dropdown value may be a placeholder that does not exist in the current list. These are the documented causes of this exact error; no single cause is confirmed for this user.

Mode: **D (failed run result supplied)** with no inventory, so verification stays at `proposed`. Intake template not shown — the smallest missing facts are requested in "User action request" below.

## Selected workflow

No workflow is selected and no new workflow is proposed. This is the **troubleshooting-only** route from `module_router.md` (`troubleshooting.md` first, cited episode note only as needed; `workflow_catalog.md` and `prompt_patterns.md` skipped).

Documented entries used:

- `value not in the list` / `prompt execution failed` definition — `[E1, Ep01 21:53–22:15]`
- Auto-download / stale dropdown variant of the same error — `[E1, Ep10 03:36–05:20]`, fix at `[E1, Ep10 06:11–06:40]`
- Refresh-after-adding-model and wrong-folder notes — `[E1, Ep01 25:06–25:16]`, `[E1, Ep01 96:08–96:19]`

Evidence tier for all of the above: **E1 transcript** (snapshot `2026-11-29`, not a live current-version claim). No `E2`/`E3`/`E4` evidence was supplied by the user.

## Why this fits

- The exact quoted error string is documented in Ep01: it means a specific value, object, or file was not found — commonly a checkpoint name that was not downloaded or is in the wrong folder `[E1, Ep01 21:53–22:15]`.
- "After installing a new model" matches the Ep10 case, where a displayed FP8 option was not in the dropdown until the auto-download variant was run, node definitions were refreshed with `R`, and the downloaded model was selected `[E1, Ep10 03:36–06:40]`.
- "I use Easy Installer" matches the documented Easy Installer behaviors: it may look/behave differently on ComfyUI Desktop or Cloud `[E1, Ep01 06:47–06:54]`, and an outdated installer/version can leave nodes or models missing `[E1, Ep08 00:57–01:03]`.
- The user's constraint is satisfied: workflow JSONs never contain models or images `[E1, Ep01 22:18–22:32]`, so rebuilding the graph cannot fix a missing-file or stale-selection error. No catalog entry was opened and no wiring was invented.

## Graph wiring table

Not applicable — **no node or connection changes are proposed**. The error is a model/file selection and refresh problem, not a wiring problem.

| Item | Action | Status tag |
|---|---|---|
| Loader node in the existing workflow | Inspect its model-selection widget; exact node label unknown from provided evidence | `[E1, Ep01 21:53–22:15]` |
| Existing connections | Leave unchanged | No evidence of a connection fault |
| New nodes / rewiring / JSON patch | None proposed | `proposed`, no graph edit |

Do not delete, bypass, or mute nodes to work around this error: bypass/mute cuts or passes through connections and can itself cause errors when a following node expects input `[E1, Ep01 64:01–64:44]`.

## Models and files

Model name, exact filename, and folder are **not supplied** → **not confirmed installed**; availability is `unknown from provided evidence`.

Folder expectations documented for loaders (verify against your own install; do not move files on paper evidence alone):

| Role | Folder from evidence | Evidence |
|---|---|---|
| Checkpoint for Load Checkpoint | `models/checkpoints/<family>` (Z image example) | `[E1, Ep01]` |
| Diffusion model / text encoder / VAE | `models/diffusion_models/<family>`, `models/text_encoders`, `models/vae` | `[E1, Ep01]` |
| LoRA | `models/loras/<family>` (SD15 and Z image examples) | `[E1, Ep01]` |
| ControlNet | downloaded into `models/controlnet` by base model; note a ControlNet model may belong in the model patches folder, not the normal ControlNet folder | `[E1, Ep01]`, `[E1, Ep14 247:48–248:06]` |

Key rule: a wrong folder means ComfyUI will not see the model `[E1, Ep01 96:08–96:19]`; an LTX2 checkpoint placed in diffusion models is invisible to Load Checkpoint and must be moved to checkpoints `[E1, Ep06 31:42–32:57]`. Some models use special loaders instead of Load Checkpoint `[E1, Ep01 80:15–80:21]`.

Variant trap to check: a value can be displayed in the dropdown while only an "auto download" variant actually exists, producing this error; the fix was to select the auto-download variant, let it download, refresh with `R`, then select the downloaded non-auto-download model `[E1, Ep10 03:36–06:40]`. Manual downloads need all extra configuration files in the same folder, not just the model `[E1, Ep10 04:14–04:28]`.

Licence notes: Hugging Face models may require sign-in/terms and have licence or country restrictions `[E1, Ep01 183:08–183:20]`; Civitai country restrictions may require VPN `[E1, Ep01 184:13–184:22]`. No licence status is claimed for the user's model.

## Settings

Not part of this troubleshooting request. No sampler, steps, CFG, scheduler, dimensions, frames, denoise, seed, or batch value was supplied, and none is stated in the evidence for the user's graph — all remain **not stated in evidence**. Do not change generation settings to fix this error; record only settings actually changed from your normal run in the run report below.

## Prompts

Not part of this troubleshooting request. No positive/negative prompt or exact text was supplied. Nothing to quote or lay out.

## Steps

Numbered check procedure for the user (the skill does not run ComfyUI):

1. Copy the **full** console line and note the exact node label and the exact value reported as not in the list. The documented meaning is: specific value, object, or file not found — checkpoint name/model not downloaded or wrong folder `[E1, Ep01 21:53–22:15]`.
2. Confirm the model download actually finished. Wait for large downloads before refreshing or selecting `[E1, Ep01 205:55–205:59, 214:49–214:56]`. If this model auto-downloads on first use, select the documented "auto download" variant and run it so files are fetched `[E1, Ep10 03:55–05:35]`.
3. Confirm the file sits in the folder the loader expects, with the exact filename and subfolder (checkpoints vs diffusion models, text encoders, VAE, LoRAs, ControlNet/model patches). Wrong folder means ComfyUI will not see it `[E1, Ep01 96:08–96:19]`; see the folder table above. Do not guess a folder — check the model's own instructions.
4. Check the model type matches the loader: some models use special loaders instead of Load Checkpoint `[E1, Ep01 80:15–80:21]`; Nunchaku loads only Nunchaku INT4/FP4 models `[E1, Ep02 06:33–06:36]`. Documented rule: if a model will not load or run, check the model type first `[E1, Ep02 23:09–23:16]`.
5. Press **`R` on the ComfyUI canvas** to refresh node definitions so a model added while ComfyUI was open becomes visible `[E1, Ep01 25:06–25:16, 158:02–158:16, 169:18–169:26]`; this is also required after placing models on disk `[E1, Ep18 01:34–01:42]`. This is **not** `F5`: browser refresh only reloads the current workflow and can lose unsaved work `[E1, Ep01 122:06–122:19]`.
6. After the refresh, **re-select the downloaded model in the loader dropdown**. A stale or placeholder value (e.g. FP8 displayed when only the auto-download variant exists) can keep producing the error until the actual downloaded model is selected `[E1, Ep10 03:36–05:20, 06:11–06:40]`.
7. If it still errors, fully restart ComfyUI (close the command window, then the browser) `[E1, Ep01 18:41–18:55]`; a restart also fixes unexplained slowness `[E1, Ep03 16:41–16:49]`. After startup, read the command window for custom-node import failures `[E1, Ep01 101:45–102:08]`.
8. Verify Easy Installer/ComfyUI version state. Easy Installer may look/behave differently on ComfyUI Desktop or Cloud `[E1, Ep01 06:47–06:54]`; a different or outdated version can leave nodes/models missing `[E1, Ep08 00:57–01:03, Ep18 00:22–00:32]`. Close ComfyUI before updating `[E1, Ep01 99:04–99:12]`; if the installer's update button is missing, use the `.bat` file in the ComfyUI folder `[E1, Ep17 00:23–00:28]`.
9. If the download itself may have failed: check sign-in/terms/licence and country restrictions `[E1, Ep01 183:08–183:20]`, Civitai VPN restrictions `[E1, Ep01 184:13–184:22]`, and long-path issues that leave models incomplete (long path enabler) `[E1, Ep01 174:10–174:51]`. Confirm enough free disk space, preferably SSD `[E1, Ep01 09:36–09:47]`.
10. Do **not** rebuild the workflow. JSON workflows do not include models or images `[E1, Ep01 22:18–22:32, 89:57–90:01]`; placement, refresh, and selection are the documented fix. Only if a custom node itself failed to install (a different symptom, "import failed") should you delete its folder and reinstall `[E1, Ep01 115:02–115:08, 110:14–110:19]`.
11. Re-run the same workflow and report back using the run-check template in the verification contract below.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks (all are `unknown from provided evidence` because no inventory, version, screenshot, or local file list was supplied — none is claimed as passed):

| Check | Result |
|---|---|
| Required checkpoint/VAE/CLIP/LoRA/upscale files exist with exact filenames | unknown from provided evidence |
| Files are in the folders this install expects | unknown from provided evidence |
| Required custom nodes installed and enabled | unknown from provided evidence |
| ComfyUI version supports the node/model family | unknown from provided evidence |
| VRAM and OS constraints compatible with model size | unknown from provided evidence |
| Paid/external API nodes labelled, not treated as free/local | unknown from provided evidence |

Smallest run report needed from the user:

```text
Full console error text (including the value reported as not in the list):
Node label whose dropdown holds that value:
Model filename selected and folder it sits in:
ComfyUI version / Easy Installer variant (Desktop/Cloud/portable if known):
Was the download complete before you pressed R?
Prompt (only if it was changed):
Settings changed from your normal run:
Output path or screenshot:
```

Promotion rule: a model, node, setting, or workflow becomes a default only after `E4 user-run verified`. Until then it stays a documented variant with its tier. If the run fails again, keep the previous fallback and add the failure to `troubleshooting.md`. If it succeeds with different settings, update the plan to the reported settings and keep the original evidence timestamp.

Wait rule: do not write "verified", "tested", or "works" from a transcript, OCR, registry row, or generated JSON. Ask only for the smallest missing run result that can move the plan from `proposed` to `E4 user-run verified`.

## Warnings and fallbacks

Warnings:

- Evidence is a `2026-11-29` transcript snapshot (`E1/E2`); it is not a live catalogue or a statement of current ComfyUI versions. No compatibility or success claim is made for the user's model.
- Updates can break workflows; avoid updating right before an important project `[E1, Ep01 99:41–99:56]`. Custom nodes can break after updates because internals/APIs/dependencies change `[E1, Ep01 101:14–101:41]`; more custom nodes makes compatibility harder `[E1, Ep01 106:06–106:24]`.
- Bigger models need more VRAM and the best variant depends on GPU/VRAM/drivers `[E1, Ep01 86:31–86:46, 215:38–216:04]`. This error is not evidence of a VRAM problem, so do not treat VRAM tuning as the fix.
- Node/model names that are garbled in the source are preserved as transcribed; missing numbers stay missing.

Fallbacks, in order:

1. `R` refresh did not help → full ComfyUI restart, then re-check the command window `[E1, Ep01 18:41–18:55, 101:45–102:08]`.
2. Model type/loader mismatch → use the correct special loader or the correct model variant rather than editing the graph `[E1, Ep01 80:15–80:21]`; check model type first `[E1, Ep02 23:09–23:16]`.
3. Install path broken → a fresh install in a new folder with Easy Installer is always possible `[E1, Ep01 100:16–100:31]`.
4. Custom node broken after an update → an unused broken node can be ignored; fixes may come later, or downgrade/disable/uninstall `[E1, Ep01 102:12–103:06, 103:08–103:31, 115:23–115:53]`.
5. A different workflow is **not** proposed here; only if a confirmed loader/model-type mismatch cannot be resolved in the existing graph would an alternate documented workflow be considered, after the user reports the exact node and model.

## User action request

To move from `proposed` to a verified result, send the smallest missing facts:

1. The full console error line, including the exact value reported as not in the list and the node label whose dropdown holds it.
2. The exact model filename and the folder you placed it in.
3. Your ComfyUI version and whether this is Easy Installer Desktop/Cloud/portable.
4. Whether the download had finished before you pressed `R` (and whether you pressed `R` on the canvas rather than `F5`).

No secrets or API keys are needed.

## Workflow JSON patches

Not provided — no JSON was supplied and no patch was explicitly requested. No `source.output -> target.input` change, node label change, or settings patch is proposed for this troubleshooting case.

## Eval metadata

Trigger decision: fire
Refs loaded: module_router.md, troubleshooting.md, intake_contract.md, verification_contract.md, evidence_status.md, ep01.md, ep10.md
Run-without-edits self-assessment: complete
Notes: Troubleshooting-only route; no new workflow or JSON proposed; status remains proposed pending a user run report.
