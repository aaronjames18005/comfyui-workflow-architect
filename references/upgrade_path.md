# Upgrade path for new models

Use this whenever the user names a model that is not in `model_registry.md`, or asks to make the skill current. This is a proposal workflow, not an execution workflow.

## Rule

- Never invent a workflow for an unknown model. Slot the model into the closest evidence-backed role, then verify before promoting it.
- All claims must come from user-provided docs/links, official model cards, installed node source, or a new timestamped transcript added to the notes. These are `E2` until a user run confirms them.
- Preserve the original evidence and add the new model as a variant, not as a replacement, until `E4` evidence, `X2` execution and `V2`/`V3` validation are recorded.
- Do not promote a model or workflow without the user's successful run report.

## Steps

1. Classify the user input with `intake_contract.md` and `evidence_status.md`; assign a tier and source.
2. Identify the intended role: text-to-image, edit/inpaint, outpaint, video, reference video, upscale, control, LoRA, prompt upsampling, or material/pattern.
3. Find the closest evidence-backed family and workflow in `fast_lookup.md` and `workflow_catalog.md`.
4. Record the new model name, base family, file type, text encoder, VAE, licence, bucket/folder, minimum ComfyUI/node versions, evidence tier, and source.
5. Build the smallest test graph from the cited workflow, changing only the model-loading nodes and required encoders/VAE. Use `wiring_format.md` for exact node labels and connections.
6. Produce a verification contract with preflight checks, then ask the user to run the graph and report the smallest result needed. Wait for that report.
7. On a successful `E4` user-run report with `X2` quality confirmation and `V2`/`V3` validation, add a row to `model_registry.md` with source, role, folders, settings, tier, and date. On failure, keep the fallback and add the failure to `troubleshooting.md`.
8. Add a new workflow variant to `workflow_catalog.md` only after it runs; keep the old variant for rollback.
9. Update `SKILL.md` priority families only when at least one verified workflow exists.

## Priority families already evidenced

Snapshot only, `E1/E2` as of `2026-11-29`. See `evidence_status.md`; this list is not a live current-version claim.

- **FLUX 3 Klein** — Ep37, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **FLUX 2 Klein** — Ep04, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **FLUX Dev / Flux.1** — Ep01
- **Z-Image Turbo** — Ep01, Ep03, Ep05, Ep14, Ep18, Ep21, Ep25, Ep31, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **MiniMax H3** — Ep29, Ep32, Ep35, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **Pruna P-H3 Image** — Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **Krea 2** — Ep24, Ep25, Ep26, Ep28, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **MOSS Image** — Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **Qwen / Kwen** — Ep01, Ep02, Ep03, Ep04, Ep06, Ep07, Ep09, Ep11, Ep16, Ep20, Ep24, Ep25, Ep28, Ep31, Ep36
- **Stable Diffusion 1.5 / SDXL** — Ep01
- **Wan / Hunyuan video** — Ep06

## Promotion criteria

- Evidence tier is `E4`, execution tier is `X2`, and validation tier is `V2`/`V3`, with source and date recorded.
- Model loads with the expected encoder/VAE.
- Graph produces the promised output type.
- Settings and prompts are reproducible.
- Licensing and commercial limits are recorded.
- A fallback model from the same role is documented.

## Watchlist

Snapshot-only names should stay on the watchlist in `evidence_status.md` until the user supplies an installed file, official source, or successful run report.
