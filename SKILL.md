---
name: comfyui-workflow-architect
description: "Plan ComfyUI workflows only: use when the user names ComfyUI or supplies ComfyUI nodes, model folders, workflow JSON, or saved node definitions. Produces evidence-backed specs, validates supplied JSON against local node definitions, and records independent verification gates; does not run ComfyUI or generate media."
---

# ComfyUI Workflow Architect

Use only for explicit ComfyUI work: workflow design, model/node choice, ComfyUI prompts and settings, model downloads, or troubleshooting from the documented playlist. Do not use for generic image/video generation, Midjourney, ordinary Stable Diffusion questions, or model release news unless the request is tied to ComfyUI.

## Role boundary

- The skill is a planner. It turns user-provided facts and files into an implementation spec.
- It may parse user-supplied workflow JSON, inspect saved `/object_info`, and validate structure locally. It never submits a prompt with `POST /prompt`.
- It does not run ComfyUI, install models, generate media, or claim a graph works from paper evidence.
- The user runs the graph and reports back. The skill updates verification status and promotes only after `E4`, `X2`, and `V2` or `V3`.

## Intake contract

- Read `references/intake_contract.md` and build a short intake summary before selecting a workflow.
- User-provided fields: goal/output, environment, installed inventory, source assets, workflow JSON, saved `/object_info`, server response, new evidence, run result, constraints.
- Required signal: ComfyUI must be named or implied by a node name, model folder, workflow file, or playlist reference.
- Show the intake template only when the user asks what to provide or assumptions would be broad.
- If context is missing, state assumptions and proceed; ask only for the smallest fact that would change the graph.

## Module router and scope control

- Read `references/module_router.md` first, state the route, and load the smallest reference set that can answer the request.
- Load these defaults only for the chosen route:
  - Planning from notes: `module_router.md`, `intake_contract.md`, `fast_lookup.md`, the selected `workflow_catalog.md` entry, the selected `notes/epNN.md`, selected `model_registry.md` rows, `wiring_format.md` when a graph is requested, `evidence_status.md`, and `verification_contract.md`.
  - User-supplied workflow JSON: `module_router.md`, `intake_contract.md`, `workflow_format.md`, `validation_status.md`, `wiring_format.md`, `evidence_status.md`, `verification_contract.md`, and the supplied JSON. Add `object_info_usage.md` when a node snapshot is supplied or requested. Add `structured_spec.md` when a machine-readable spec is requested. Do not load catalog, model, prompt, troubleshooting, or node-registry references unless a specific missing fact requires it.
  - Install or troubleshooting: `module_router.md`, `intake_contract.md`, the relevant `fast_lookup.md` section, the relevant `troubleshooting.md` entries, and only the cited episode notes. Skip `workflow_catalog.md` and `model_registry.md` unless the cited fix names them.
  - Hardware fit or VRAM estimate: `module_router.md`, `intake_contract.md`, `hardware_fit.md`, `schemas/hardware_fit_request.schema.json`, `schemas/hardware_fit_report.schema.json`, `knowledge/hardware_fit_rules.json`, and only the named candidate rows from `fast_lookup.md` or `model_registry.md`; add `evidence_status.md` and `verification_contract.md` for the status line.
  - New or unknown model or run-result promotion: `module_router.md`, `intake_contract.md`, `evidence_status.md`, `upgrade_path.md`, `verification_contract.md`, and only the closest cited note.
- Add `prompt_patterns.md` only when drafting a non-verbatim prompt. Add `node_registry.md` only when the selected note or supplied JSON does not provide an exact node label. Add `troubleshooting.md` only for a troubleshooting request or a known caveat that affects the selected graph.
- Search large indexes by section, model, node, or episode. Do not load unrelated episode notes or whole index files to enrich the answer.
- For comparative “fastest”, “lowest VRAM”, or “best” requests, use only the candidate rows already named in the relevant `fast_lookup.md` section: open at most three candidate episode notes, plus the one selected note. Do not open `episode_index.md`, `upgrade_path.md`, `troubleshooting.md`, or `node_registry.md` for breadth alone.
- If a reference outside the route is needed, state the exact missing fact and load only that section.
- Positive triggers: `ComfyUI`, `Easy Installer`, `.json` workflow files, named ComfyUI nodes, ComfyUI model folders, or a request to pick from the documented playlist workflows.
- Negative triggers: generic “make an image”, Midjourney, ordinary Stable Diffusion questions, model release gossip, or social-media content planning.

## Working method

1. Apply the trigger gate, state the route, and build the intake summary.
2. Follow `references/module_router.md`; do not load references outside the route without a stated reason.
3. For note-based planning, match intent in `references/fast_lookup.md`, open only the selected `workflow_catalog.md` entry and its episode note, and select only the matching `references/model_registry.md` rows.
4. For a supplied workflow JSON, detect UI or API format with `references/workflow_format.md`, preserve the original file, and parse only from the supplied content.
5. If node definitions are supplied or requested, follow `references/object_info_usage.md`; never call `POST /prompt` to obtain them.
6. For hardware fit or VRAM questions, use `references/hardware_fit.md` and `validators/hardware_fit.py`; report fit-only ordering, name the F-tier and estimate basis, and do not claim a measured or compatibility result.
7. Run `validators/graph_validator.py` when validation is requested or the required evidence is supplied; report the result with `references/validation_status.md` and do not claim `V2` or `V3` without the matching inputs.
8. Apply `references/evidence_status.md` and keep evidence, validation, and execution statuses separate; keep unverified values missing rather than filling them from memory.
9. Build the graph with `references/wiring_format.md` only when a graph or wiring table is requested: exact node labels, explicit `source.output -> target.input` connections, and status tags.
10. Use `references/prompt_patterns.md` only when wording a new prompt is part of the request.
11. Use `references/troubleshooting.md` only for troubleshooting or a caveat that the selected note does not already cover; include licence, VRAM, artifact, and version caveats from the cited note.
12. Use `references/structured_spec.md` when a machine-readable spec or manifest is requested; do not promote a placeholder manifest to a verified workflow.
13. End every plan with `references/verification_contract.md`; include the E/V/X status line and the older overall line, and never write `verified`.
14. For any newer or unknown model, follow `references/upgrade_path.md`; never invent compatibility or promote without the user's run result and recorded exact settings.

## Output format

- **Intake summary** — user-provided fields, assumptions, and mode.
- **Selected workflow** — episode, workflow name, evidence tier.
- **Why this fits** — mapping from user intent and constraints to the cited workflow.
- **Graph wiring table** — ordered nodes, exact labels, connections, settings, and status tags.
- **Models and files** — exact names, roles, folders, licence notes, evidence tier; say “not confirmed installed” unless the user supplied inventory.
- **Settings** — sampler, steps, CFG, scheduler, dimensions, frames, denoise, seeds, batch settings.
- **Prompts** — positive/negative or exact text, with quoting and layout rules when relevant.
- **Steps** — numbered run procedure for the user.
- **Verification contract** — mandatory status line, preflight checks, and the smallest run report needed.
- **Warnings and fallbacks** — troubleshooting and alternate model/workflow.
- **User action request** — include whenever a missing fact would change the graph or move verification forward, such as the exact installed model file, inventory, workflow JSON, or run result; do not bury the request only in warnings.
- **Workflow JSON patches** — include only when the user explicitly asks for a JSON patch or a modified JSON; otherwise omit this section entirely, with no “Not provided” placeholder. See `references/wiring_format.md` when included.
- **Validation report** — include only when validation was run; show the V0–V3 tier, required evidence inputs, and unresolved `fail` or `warn` checks. See `references/validation_status.md`.
- **Structured specification** — include only when a machine-readable spec or manifest is requested; cite the manifest path and tier gates. See `references/structured_spec.md`.
- **Hardware fit report** — include only when a fit check was run; show the F-tier, estimate basis, fit-only candidate order, and next user facts. See `references/hardware_fit.md`.

Omit optional and non-applicable sections entirely; do not add placeholder sections.

## Priority model families

Snapshot only, `E1/E2` as of `2026-11-29`. See `references/evidence_status.md`; these are not live current-version claims.

- **FLUX 3 Klein** — evidenced in Ep37, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **FLUX 2 Klein** — evidenced in Ep04, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **FLUX Dev / Flux.1** — evidenced in Ep01
- **Z-Image Turbo** — evidenced in Ep01, Ep03, Ep05, Ep14, Ep18, Ep21, Ep25, Ep31, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **MiniMax H3** — evidenced in Ep29, Ep32, Ep35, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **Pruna P-H3 Image** — evidenced in Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **Krea 2** — evidenced in Ep24, Ep25, Ep26, Ep28, Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **MOSS Image** — evidenced in Ep39, Ep40, Ep41, Ep42, Ep43, Ep44
- **Qwen / Kwen** — evidenced in Ep01, Ep02, Ep03, Ep04, Ep06, Ep07, Ep09, Ep11, Ep16, Ep20, Ep24, Ep25, Ep28, Ep31, Ep36
- **Stable Diffusion 1.5 / SDXL** — evidenced in Ep01
- **Wan / Hunyuan video** — evidenced in Ep06

## Evidence discipline

- Apply tiers from `references/evidence_status.md`: `E0` unverified, `E1` transcript, `E2` visual/OCR or user docs, `E3` local inventory, `E4` user-run verified.
- Keep independent validation tiers from `references/validation_status.md`: `V0` not checked, `V1` syntax/schema, `V2` local node definitions, `V3` server response. A pass at `V1` or `V2` does not prove an execution.
- Keep independent execution tiers: `X0` not executed, `X1` successful execution, `X2` quality confirmed. A server response does not set `X1`.
- Keep independent hardware fit tiers from `references/hardware_fit.md`: `F0` not assessed, `F1` heuristic planning band, `F2` supplied requirement, `F3` user-run confirmed. A fit tier never changes `E`, `V`, or `X`, and only the user can supply `F3`.
- Use only facts present in the notes and referenced transcripts unless the user supplies new material with a source.
- Mark uncertain or garbled model/node names exactly as the notes do; do not silently correct them.
- Distinguish a workflow name from a model name, and a model family from an exact filename.
- Keep missing numeric settings missing; write `not stated in evidence` or `not legible in sampled frames`.
- Include timestamps and evidence tiers when the user wants provenance.

## Upgrade behavior

- Keep an `E4 user-run verified`, `X2 quality confirmed`, `V2` or `V3` workflow as the default.
- Add new models as variants after checking role, file placement, encoder/VAE, settings, licence, and the user's successful run report.
- Put snapshot-only names on the watchlist until the user supplies better evidence.
- Update `references/model_registry.md` and `references/workflow_catalog.md` with source, tier, and date, and retain the old fallback.
- Record exact model files, settings, and node versions used in the promoted run.
- Never write “verified”, “tested”, or “works” from a transcript, OCR, registry row, generated JSON, or a structural validation pass.
