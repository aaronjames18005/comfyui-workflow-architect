# ComfyUI Workflow Spec — Wan 2.2 image-to-video on 8 GB VRAM

## Intake summary

| Field | Value |
|---|---|
| Goal and output | Short Wan video animated from one still image. "Short" is interpreted as a 3-second test clip inside the documented 1–5 s range [E1, Ep06 09:55–10:01; 14:14–14:20]. |
| Environment | 8 GB VRAM (user-stated). OS, GPU model, system RAM, ComfyUI version, install type: not stated in evidence. |
| Installed inventory | Not supplied. All model files and custom nodes are `not confirmed installed`; no `E3 local inventory` exists. |
| Source assets | One still image (user-stated); filename/path not supplied. No prompt text supplied. |
| Workflow JSON | Not supplied. |
| New evidence | None beyond the user's constraints. |
| Run result | None; no `E4 user-run verified` status is available. |
| Constraints | Documented playlist only; 8 GB VRAM; full implementation spec; explicitly identify what is not verified. |
| Mode | Mode A — Goal only, with assumptions labelled. Do not block on an intake form. |

Assumptions (stated, not treated as evidence): local ComfyUI rather than the documented paid cloud fallback; basic Wan 2.2 workflow with no LoRA; no paid or external API nodes; HD-or-lower output size; 16 FPS; positive prompt with no negative prompt. These assumptions do not change node roles, but the exact link endpoints remain inferred until the documented workflow JSON is supplied.

## Selected workflow

- Episode: **Ep06 — ComfyUI Video Models: InfiniteTalk + Wan 2.2 + SCAIL + LTX-2 (Ep06)** [catalog entry; source watch-report `06_Z8JlJdXdVg4_..._Ep06_.md`, timestamped transcript].
- Workflow: **Wan 2.2 basic image-to-video** [E1, Ep06 05:45–10:08 and 10:31–12:15].
- Evidence tier: `E1 transcript` snapshot as of 2026-11-29. It is not `E2 OCR`, not `E3 local inventory`, and not `E4 user-run verified`.
- Priority family: Wan / Hunyuan video is listed in `SKILL.md` as evidenced in Ep06. Wan 2.2 is not on the watchlist, but it also has no `E4` promotion.

## Why this fits

| User intent / constraint | Mapping to evidence |
|---|---|
| One still image in, video out | Purpose of the basic workflow: animate a still image with subject motion, camera movement, and lighting described in a prompt [E1, Ep06 05:45–10:08]. |
| Wan specifically (not another video family) | Named Wan 2.2 image-to-video, with two GGUF diffusion models [E1, Ep06 05:45–06:07]. |
| 8 GB VRAM | "Some Wan 2.2 GGUF setups can run on 8 GB VRAM" [E1, Ep06 00:49–01:00]; "an 8 GB card was reported to run Q4" [E1, Ep06 06:28–06:37]. This is a report, not a verified user run. |
| Short clip | Duration range 1–5 seconds [E1, Ep06 09:55–10:01]; 3-second duration used for testing [E1, Ep06 14:14–14:20]. |
| Documented playlist only | Ep06 is in the playlist; no outside model release claims or unlisted workflows are used. |
| State what is not verified | Entire plan is `E1`; no inventory, no JSON, no run result, and several numeric values are absent from evidence. |

Not selected: Wan 2.2 LoRA workflow (adds LoRAs and trigger words; not requested), Wan Animate and Wan Scale (need a reference video, extra models/LoRAs and more VRAM/time [E1, Ep06 15:14–24:58]), InfiniteTalk (needs audio and "needs much more" VRAM [E1, Ep06 00:49–01:00]), LTX2 and MiniMax H3 (different documented families, not Wan).

## Graph wiring table

The transcript names the nodes and their roles but does not print link endpoints or widget values. Every connection below is therefore marked `inferred`; do not treat it as confirmed wiring. Node labels are kept exactly as in the notes / node registry. Where an exact input slot is not stated, it is written as such rather than invented.

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `UNet loader GGUF` (high-noise) | Loads the high-noise GGUF diffusion model | none (file selector) | `UNet loader GGUF (high).model -> K Sampler Advanced (high).model` (inferred) | Wan 2.2 high-noise GGUF; Q6 used in the recorded workflow; Q4 reported runnable on an 8 GB card; exact filename `not stated in evidence`; folder: diffusion models in an organized folder named `1.2` `(as transcribed)` | `E1, Ep06 05:45–07:03, 08:02–08:16` |
| 2 | `UNet loader GGUF` (low-noise) | Loads the low-noise GGUF diffusion model | none (file selector) | `UNet loader GGUF (low).model -> K Sampler Advanced (low).model` (inferred) | Wan 2.2 low-noise GGUF; save in the same diffusion-model folder as high-noise; exact filename `not stated in evidence` | `E1, Ep06 05:45–07:03, 08:02–08:16` |
| 3 | `K Sampler Advanced` (high-noise) | Samples the high-noise path | `UNet loader GGUF (high).model -> K Sampler Advanced (high).model` (inferred); positive conditioning (exact slot `not stated in evidence`) | `K Sampler Advanced (high).latent -> K Sampler Advanced (low).latent_image` (inferred; exact slot `not stated in evidence`) | steps, CFG, sampler, scheduler, seed, denoise: `not stated in evidence` | `E1, Ep06 08:17–08:25` |
| 4 | `K Sampler Advanced` (low-noise) | Samples the low-noise path | `K Sampler Advanced (high).latent -> K Sampler Advanced (low).latent_image` (inferred); `UNet loader GGUF (low).model -> K Sampler Advanced (low).model` (inferred) | `K Sampler Advanced (low).latent -> Wan image to video.<input not stated in evidence>` (inferred) | steps, CFG, sampler, scheduler, seed, denoise: `not stated in evidence` | `E1, Ep06 08:17–08:25` |
| 5 | `Load Image` (exact label `not stated in evidence`; inferred standard image-loader node) | Supplies the source still frame | none (user upload) | `Load Image.IMAGE -> Wan image to video.<image input not stated in evidence>` (inferred) | source image path not supplied | `E1, Ep06 09:27–10:06` |
| 6 | positive prompt text node (exact label `not stated in evidence`) | Feeds the positive description into both samplers | user text plus the Wan 2.2 text encoder (row 7) | `<prompt node>.CONDITIONING -> K Sampler Advanced (high).positive` and `<prompt node>.CONDITIONING -> K Sampler Advanced (low).positive` (inferred; exact slots `not stated in evidence`) | positive prompt only; no negative prompt [E1, Ep06 11:05–11:11] | `E1, Ep06 11:05–11:11` |
| 7 | Wan 2.2 text encoder loader (exact label `not stated in evidence`) | Converts prompt text for Wan 2.2 | none (file selector) | `text encoder output -> <prompt node>` (inferred) | goes in text encoders folder | `E1, Ep06 07:06–07:14` |
| 8 | Wan 2.2 VAE loader (exact label `not stated in evidence`) | Decodes model data into video frames | none (file selector) | `VAE output -> <video output path, slot not stated in evidence>` (inferred) | goes in VAE folder | `E1, Ep06 07:16–07:19` |
| 9 | `Wan image to video` | Dedicated Wan image-to-video generation node | rows 4, 5 and 6/7/8 via samplers and prompt/VAE (inferred) | `Wan image to video.output -> Video combine.images` (inferred) | video size HD or lower; duration 1–5 s; 16 FPS; exact pixel dimensions and exact input names `not stated in evidence` | `E1, Ep06 08:25–08:29, 09:24–09:27, 09:49–10:01` |
| 10 | `Video combine node` (preferred); alternate `Save video node` | Combines and saves the generated video, replacing a normal save-image node | `Wan image to video.output -> Video combine.images` (inferred) | saved video in output folder when save output is enabled | save output toggle on if the file should be written to the output folder | `E1, Ep06 08:40–08:53, 10:01–10:06` |

Rule applied: a workflow name is not a node name and a model family is not a filename. The only exact node labels evidenced for this workflow are `UNet loader GGUF`, `K Sampler Advanced`, `Wan image to video`, `Save video node`, and `Video combine node`.

## Models and files

| Exact name | Role | Folder | Licence note | Evidence tier | Availability |
|---|---|---|---|---|---|
| Wan 2.2 high-noise GGUF model — exact filename `not stated in evidence`; Q6 quantization used in the recorded workflow [E1, Ep06 06:15–06:30] | First diffusion model required by Wan 2.2 image-to-video | diffusion models, organized folder named `1.2` `(as transcribed)` [E1, Ep06 05:45–07:03] | `not stated in evidence` | `E1, Ep06 05:45–07:03` | not confirmed installed |
| Wan 2.2 low-noise GGUF model — exact filename `not stated in evidence` | Second diffusion model required by Wan 2.2 image-to-video | same diffusion-model folder as high-noise [E1, Ep06 07:01–07:03] | `not stated in evidence` | `E1, Ep06 05:45–07:03` | not confirmed installed |
| Wan 2.2 text encoder — exact filename `not stated in evidence` | Converts prompt text | text encoders folder [E1, Ep06 07:10–07:14] | `not stated in evidence` | `E1, Ep06 07:06–07:14` | not confirmed installed |
| Wan 2.2 VAE — exact filename `not stated in evidence` | Decoder for the workflow | VAE folder [E1, Ep06 07:16–07:19] | `not stated in evidence` | `E1, Ep06 07:16–07:19` | not confirmed installed |
| Q4 GGUF quantization (size choice, not a separate named file) | Reported option for an 8 GB card | same diffusion-model folders | `not stated in evidence` | `E1, Ep06 06:28–06:37` | not confirmed installed |

Model links are shown on the left side of the documented workflow [E1, Ep06 05:35–05:40]; use those links, not filenames guessed from the transcript.

## Settings

| Setting | Value | Provenance |
|---|---|---|
| Samplers | Two `K Sampler Advanced` nodes, one per noise path | `E1, Ep06 08:17–08:25` |
| Steps | `not stated in evidence` | — |
| CFG | `not stated in evidence` | — |
| Sampler / scheduler names | `not stated in evidence` | — |
| Seed | `not stated in evidence` | — |
| Denoise / strength | `not stated in evidence` | — |
| Batch settings | `not stated in evidence` | — |
| Quantization | Q6 used in the recorded workflow because two models must be loaded; Q4 reported to run on an 8 GB card; lower Q lowers quality but may run | `E1, Ep06 06:15–06:37` |
| System RAM | More than 32 GB helps with loading the two models | `E1, Ep06 06:28–06:37` |
| Video size | HD maximum, not full HD; choose HD or lower; exact pixel dimensions `not stated in evidence` | `E1, Ep06 09:49–09:55` |
| Duration | 1–5 seconds; use 3 seconds for a fast test | `E1, Ep06 09:55–10:01, 14:14–14:20` |
| FPS | 16 FPS; 24 FPS did not work properly in the instructor's workflow and was changed to 16 | `E1, Ep06 09:01–09:14` |
| Negative prompt | None: the fast Wan workflow uses a positive prompt and no negative prompt | `E1, Ep06 11:05–11:11` |
| Save output | Enable save output if the video should be written to the output folder | `E1, Ep06 10:01–10:06` |
| Attention | Sage Attention may reduce VRAM and speed generation, but is optional; see warnings | `E1, Ep06 02:12–04:01` |

## Prompts

Evidence pattern: describe what happens, how the subject moves, how the camera moves, and what the lighting is like [E1, Ep06 09:37–09:46]. An image can be uploaded to ChatGPT/Gemini/custom ChatGPT to ask for a video prompt describing requested changes [E1, Ep06 10:33–10:47]. New elements not visible in the still can be requested, e.g. `a black cat` entering and the woman petting it [E1, Ep06 10:51–11:05]. No negative prompt [E1, Ep06 11:05–11:11].

Fill-in template (not an evidenced verbatim prompt; the user's own subject and action must be supplied):

```text
[subject from the still image] [specific subject motion], camera [slow push-in / pan / static],
[lighting description], [setting detail], [optional new element entering and the interaction],
smooth natural motion, short self-contained clip
```

Do not copy the `the cartoon character is dancing` example [E1, Ep06 23:17–23:25] into this workflow; it belongs to the Wan Scale cartoon workflow. Do not add LoRA trigger words unless a LoRA workflow is chosen [E1, Ep06 13:30–14:11].

## Steps

1. If using Easy Installer, run `update easy install` from the ComfyUI folder; this adds input files and custom nodes so only models remain to be downloaded [E1, Ep06 01:26–02:10]. Otherwise install missing custom nodes via Manager [E1, Ep06 07:29–07:40].
2. Obtain the Ep06 Wan 2.2 workflow from the documented Discord Pixaroma workflows channel; paste the zip into `ComfyUI/user/default/workflows`, extract there, delete the zip, and refresh workflows if ComfyUI was already open [E1, Ep06 04:14–05:21]. Do not invent a replacement graph from this spec alone.
3. Using the model links on the left of the workflow, download both Wan 2.2 GGUF models, the text encoder, and the VAE [E1, Ep06 05:35–07:19].
4. Place the high-noise and low-noise GGUF files in the diffusion-models folder, in the organized folder named `1.2` `(as transcribed)`; text encoder in text encoders; VAE in VAE [E1, Ep06 05:45–07:19]. For an 8 GB card, prefer a lower-Q GGUF such as Q4 over the demonstrated Q6, accepting lower quality [E1, Ep06 06:15–06:37].
5. Press `R` to refresh node/model definitions after downloads or folder changes; missing-model popups can be closed until models are present [E1, Ep06 07:51–07:58; 05:28–05:35].
6. Open the Wan 2.2 basic image-to-video workflow and load the source still image [E1, Ep06 09:27–10:06].
7. Write the positive prompt using the pattern in Prompts; leave no negative prompt [E1, Ep06 09:37–11:11].
8. Set size to HD or lower, duration to 3 seconds for the test, and confirm 16 FPS rather than 24 [E1, Ep06 09:01–10:01; 14:14–14:20].
9. Enable save output if the result should be written to the output folder [E1, Ep06 10:01–10:06].
10. Run the graph; a preview can be right-clicked to see resolution and FPS and to open, save, pause, or resume it [E1, Ep06 10:12–10:27].
11. Report back with the run report below so status can move from `proposed` toward `E4 user-run verified`.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks (skill can check only from user-provided material):

| Check | Result from supplied evidence |
|---|---|
| Required GGUF models, text encoder and VAE exist with exact filenames | `unknown from provided evidence` (no filenames supplied) |
| Files are in the folders this workflow expects | `unknown from provided evidence` (folders documented, files not confirmed) |
| Required custom nodes installed and enabled | `unknown from provided evidence` |
| ComfyUI version supports this node/model family | `unknown from provided evidence` (version not stated) |
| VRAM and OS compatible with chosen model size | `unknown from provided evidence` — 8 GB VRAM is user-stated; Q4 is only reported to run on 8 GB [E1, Ep06 06:28–06:37]; OS and GPU not stated |
| Paid or external API nodes labelled | None used in this plan; the documented cloud fallback is labelled paid/optional |

Smallest run report needed:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: a model, node, setting, or workflow is promoted to default only after `E4 user-run verified`. Until then it stays a documented variant with its `E1` tier. If the run fails, keep the documented workflow as-is and record the failure; if it succeeds with different settings, update the plan to the reported settings and keep the original evidence timestamps. Do not write "verified", "tested", or "works" from a transcript, OCR, registry row, or generated wiring table.

## Warnings and fallbacks

- 8 GB VRAM is supported only by a report: "some Wan 2.2 GGUF setups can run on 8 GB VRAM" [E1, Ep06 00:49–01:00] and "an 8 GB card was reported to run Q4" [E1, Ep06 06:28–06:37]. The instructor tested on 24 GB and says some workflows may work on 16 GB [E1, Ep06 01:02–01:10]. There is no `E4` result for 8 GB.
- Video models are much heavier than image models: 5 seconds at 30 FPS is described as roughly 150 images stitched together, so more VRAM and time are needed [E1, Ep06 00:33–00:49]. First generation is slower; a second run was about 5 seconds faster on 24 GB [E1, Ep06 11:22–11:32].
- Wan 2.2 at 24 FPS did not work properly; the workflow was adjusted to 16 FPS [E1, Ep06 09:01–09:14]. Keep 16 FPS.
- Wan 2.2 maxes out at HD, not full HD, and lasts 1–5 seconds [E1, Ep06 09:49–10:01]. Larger HD output improves quality but takes longer [E1, Ep06 11:38–11:45].
- Sage Attention may speed generation and often use less VRAM, but requires Windows and a good GPU, failed on RTX 2060 in the instructor's tests, worked on 30/40/50 series cards, and caused black images with Qwen for some systems; fall back to a normal ComfyUI start if that happens [E1, Ep06 02:12–04:01; troubleshooting Ep06].
- Missing-model popups appear until downloads finish; downloads can take several minutes; press `R` after downloads or folder changes [E1, Ep06 05:28–05:35, 07:41–07:58].
- Prompt adherence is strong but limited by model training [E1, Ep06 12:17–12:36]; Wan cartoons can glitch, so try another seed [E1, Ep06 15:04–15:14].
- Some nodes are complex and not fully understood by the instructor; workflows were repeatedly corrected before recording [E1, Ep06 08:29–08:59]. This is another reason not to treat inferred wiring as confirmed.
- Fallback 1 (same workflow, lighter): lower GGUF quantization (Q4), HD-or-lower or sub-HD size, 3-second duration, 16 FPS, and more than 32 GB system RAM if available [E1, Ep06 06:15–06:37, 09:49–10:01].
- Fallback 2 (documented, paid, external): Running Hub cloud ComfyUI offers standard 24 GB and plus 48 GB cards on a credit-based plan; models and nodes are preinstalled and only runs cost credits [E1, Ep06 38:43–41:09]. This is not a free/local option and requires a user decision.
- Fallback 3 (documented, different family): Ep35 first-frame-to-video [E1, Ep35 10:36–10:51]. It is not Wan and its 8 GB behavior is not evidenced here; use only if the user relaxes the Wan constraint.

### What is not verified

- No `E4 user-run verified` result exists: the skill has not run ComfyUI and does not claim this graph works, on 8 GB or otherwise.
- Exact GGUF filenames, quantization release identifiers, text-encoder filename, and VAE filename are not stated in evidence; model availability is not confirmed installed.
- Exact link endpoints and input slot names for the two-loader / two-sampler chain, prompt node, image loader, text encoder, and VAE are inferred from prose, not shown in the transcript.
- Exact node labels for the image loader, prompt node, text-encoder loader, and VAE loader are not stated in evidence.
- Steps, CFG, sampler, scheduler, seed, denoise, batch settings, and exact pixel dimensions are not stated in evidence.
- ComfyUI version, OS, GPU model, system RAM, custom-node packs, and install type are unknown from provided evidence.
- Licence terms for all Wan 2.2 model files are not stated in evidence.
- The 8 GB Q4 claim is an instructor report at [E1, Ep06 06:28–06:37], not a verified user run on the user's machine.
- Sage Attention compatibility with the user's GPU and OS is unverified; the RTX 2060 failure and Qwen black-image issue are recorded warnings, not a suitability test for this setup.
- Cloud pricing and tier details are a 2026-11-29 snapshot [E1, Ep06 40:14–40:39], not a live price check.

## User action request

To move this from inferred wiring to a grounded plan, supply the documented Wan 2.2 basic workflow JSON (from the Ep06 Discord workflow zip) and confirm the source still-image path. These are the smallest facts that would change the wiring table and enable real preflight checks; no secrets or API keys are needed.

## Eval metadata

Trigger decision: fire
Refs loaded: module_router.md, intake_contract.md, fast_lookup.md, workflow_catalog.md, ep06.md, model_registry.md, node_registry.md, evidence_status.md, wiring_format.md, prompt_patterns.md, troubleshooting.md, verification_contract.md
Run-without-edits self-assessment: complete
Notes: ComfyUI and Wan named; E1-only Ep06 plan, inferred links, 8 GB Q4 caveat, no E4 claim.
