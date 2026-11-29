# Module router

Load the smallest reference set that can answer the request. Do not open every reference by default. State the route before loading references, and load the `Load first` row plus only the `Load only if needed` items that answer the request.

## Trigger precision

Use this skill only for explicit ComfyUI work. Positive signals: `ComfyUI`, `Easy Installer`, a `.json` workflow file, saved `/object_info`, named ComfyUI nodes, ComfyUI model folders, or a request to pick from the documented playlist workflows. Negative signals: generic “make an image”, Midjourney, ordinary Stable Diffusion questions, model release gossip, or social-media content planning.

## Load map

| Request | Load first | Load only if needed | Skip by default |
|---|---|---|---|
| Install, update, custom node, Manager | `fast_lookup.md` install section; relevant `notes/epNN.md` | `troubleshooting.md` install entries | `workflow_catalog.md`, `model_registry.md` |
| Text-to-image | `fast_lookup.md` text-to-image section | selected `workflow_catalog.md` entry, `notes/epNN.md`, `model_registry.md`, `prompt_patterns.md` | video and install sections |
| Edit, inpaint, outpaint, restore | `fast_lookup.md` edit section | selected workflow, note, model registry | unrelated catalog entries |
| Upscale | `fast_lookup.md` upscale section | selected workflow, note, upscale model rows | video and install sections |
| Video | `fast_lookup.md` video section; `notes/ep06.md` or cited note | selected workflow, video model rows | broad image catalog |
| Troubleshooting only | `troubleshooting.md` | cited episode note | `workflow_catalog.md`, `prompt_patterns.md` |
| New or unknown model | `evidence_status.md`, `upgrade_path.md`, `verification_contract.md` | `model_registry.md` for the closest role | priority family list as authority |
| Validate supplied workflow JSON | `workflow_format.md`, `validation_status.md`, supplied JSON | `object_info_usage.md` and saved node definitions if checking nodes; `wiring_format.md` if a graph table is requested | guessed full JSON, loaded references outside the route |
| Structured spec or manifest | `structured_spec.md`, `schemas/workflow_spec.schema.json`, `validation_status.md`, `evidence_status.md`, `verification_contract.md` | `schemas/validation_report.schema.json`, `object_info_usage.md`, supplied JSON | promoted status from generated values |
| Hardware fit or VRAM estimate | `hardware_fit.md`, `schemas/hardware_fit_request.schema.json`, `schemas/hardware_fit_report.schema.json`, `knowledge/hardware_fit_rules.json` | named rows from `fast_lookup.md` or `model_registry.md`, `evidence_status.md`, `verification_contract.md` | broad model search, measured-VRAM claims, `workflow_catalog.md` |
| User-supplied workflow JSON | `workflow_format.md`, `wiring_format.md`, supplied JSON | selected note for settings, `validation_status.md` if validation is requested | guessed full JSON |
| Run result or promotion | `verification_contract.md`, `validation_status.md`, `evidence_status.md` | cited registry/catalog row | new workflow search unless the run failed |

## Standard order

1. Apply the trigger gate and `intake_contract.md`.
2. Route by load map and state the route before loading references.
3. For supplied JSON, detect UI or API format with `workflow_format.md` before reading links or widget values.
4. For validation, use `validation_status.md`, `object_info_usage.md` when node definitions are supplied, and `graph_validator.py`; never submit a prompt to obtain evidence.
5. Use `fast_lookup.md` to pick the workflow family for note-based planning only.
6. Open only the selected workflow entry in `workflow_catalog.md` and its `notes/epNN.md`.
7. Add model, prompt, or troubleshooting references only for the chosen branch.
8. For hardware fit, use `hardware_fit.md` and `hardware_fit.py`; report the F-tier, estimate basis, and fit-only candidate order without quality or speed claims.
9. Add `structured_spec.md` only for a machine-readable spec or manifest request.
10. End with `verification_contract.md` and the independent E/V/X status line from `validation_status.md`.

## Scope control

The big files are indexes, not reading assignments. `workflow_catalog.md`, `node_registry.md`, `model_registry.md`, and `troubleshooting.md` should be searched by episode, model, node, or section heading instead of loaded wholesale when a narrow reference can answer the question. Do not load unrelated episode notes or whole index files to enrich the answer. For comparative “fastest”, “lowest VRAM”, or “best” requests, use only the candidate rows already named in the relevant `fast_lookup.md` section: open at most three candidate episode notes, plus the one selected note. Do not open `episode_index.md`, `upgrade_path.md`, `troubleshooting.md`, or `node_registry.md` for breadth alone; name the exact missing fact first.

Use these gates before adding a reference:

- `prompt_patterns.md`: only when drafting a non-verbatim prompt is part of the request.
- `node_registry.md`: only when the selected note or supplied JSON does not provide an exact node label.
- `troubleshooting.md`: only for troubleshooting or a caveat tied to the selected graph that the selected note does not already cover.
- `upgrade_path.md`: only for a new or unknown model, or a run-result promotion request.
- `object_info_usage.md`: only when a node snapshot is supplied, requested, or needed to explain a validator result.
- `structured_spec.md`: only when a machine-readable spec or manifest is requested.
- `hardware_fit.md`: only for a hardware fit, VRAM, or candidate-selection request; use only named candidate rows.
- `model_registry.md` and `workflow_catalog.md`: skip for pure JSON validation unless a specific missing fact requires them.

If a reference outside the route is needed, name the exact missing fact before loading it. If the request spans two areas, state the two modules and load them in sequence.

Output sections follow the root `SKILL.md` list. Include `Workflow JSON patches` only when the user explicitly asks for a JSON patch or a modified JSON; include `Validation report` only when validation was run; include `Structured specification` only when a machine-readable spec or manifest was requested; include `Hardware fit report` only when a hardware fit check was run. Otherwise omit those sections with no placeholder.
