# Structured specification

Use a structured specification when the user asks for a machine-readable workflow contract, status manifest, or promotion record. The Markdown plan stays human-readable; this file is the source of truth for exact fields, tiers, and gates.

## Files

- `schemas/workflow_spec.schema.json` — structural contract for the specification.
- `schemas/validation_report.schema.json` — structural contract for `graph_validator.py` output.
- `validators/manifest.py` — creates a template and checks tier gates.
- `schemas/hardware_fit_request.schema.json` — contract for hardware, workload, and candidate input.
- `schemas/hardware_fit_report.schema.json` — contract for fit-tier output.
- `validators/hardware_fit.py` — creates a request template and checks fit tiers and planning bands.
- `knowledge/model_compatibility.json` — loader extension and required-input rules.
- `knowledge/hardware_fit_rules.json` — size bands and workload pressure adjustments.

## Commands

```bash
python3 validators/manifest.py new --out path/to/workflow-spec.json
python3 validators/manifest.py check --file path/to/workflow-spec.json
python3 validators/manifest.py check --file path/to/workflow-spec.json --json
python3 validators/hardware_fit.py template --out path/to/hardware-fit.json
python3 validators/hardware_fit.py check \
  --file path/to/hardware-fit.json \
  --json --out path/to/hardware-fit-report.json
```

`new` writes a valid placeholder manifest with `E0`, `V0`, `X0`, and `documented-variant`. Fill the fields from supplied evidence. A structurally valid placeholder is not a verified workflow.

`check` exits non-zero when a hard gate fails. Warnings are printed but do not block the manifest.

## Required top-level fields

| Field | Meaning |
|---|---|
| `schema_version` | Must be `1.0` |
| `workflow_id` | Stable identifier for the workflow variant |
| `workflow_name` | Human-readable name from the source or plan |
| `task` | Goal such as text-to-image, edit, upscale, or video |
| `format` | `ui`, `api`, or `unspecified` from `workflow_format.md` |
| `source_files` | Paths or attachment names that supplied the workflow |
| `model` | Architecture, exact filename, format, loader, encoder, VAE, dependencies, hardware, licence, evidence |
| `dependencies` | Core nodes, custom nodes, model files, Python packages, and external APIs |
| `nodes` | Exact node ids, types, titles, settings, and status tags |
| `connections` | Exact `source -> target` links with output and input names |
| `settings` | Sampler, steps, CFG, scheduler, dimensions, frames, denoise, seeds, and batch settings |
| `compatibility` | ComfyUI version, custom nodes, and caveats |
| `evidence` | `E0`–`E4`, sources, and optional user run report |
| `validation` | `V0`–`V3`, object info source, server response source, checks, and date |
| `execution` | `X0`–`X2`, run report, output path, quality confirmation, and date |
| `promotion` | `documented-variant` or `default` |

## Model fields

Record `architecture`, `family`, `exact_filename`, `format`, `loader`, `text_encoder`, `vae`, `dependencies`, `min_comfyui_version`, `hardware`, `licence`, `evidence_date`, and `evidence`. Use `null` when unknown. Do not replace a missing value with a family name or guess.

Format values are `safetensors`, `gguf`, `ckpt`, `bin`, `pt`, `pth`, `unknown`, or `null`. A filename with no declared format produces a warning, not a pass.

## Dependency fields

Each dependency has `name`, `type`, `version`, `repository`, `commit`, and `evidence`. Types are `core-node`, `custom-node`, `model-file`, `python-package`, and `external-api`. External APIs without an evidence source produce a warning and must stay labelled.

## Node and connection fields

Nodes use `id`, `type`, `title`, `settings`, and `status`. Connections use `source`, `source_output`, `target`, `target_input`, and `status`.

Write every connection as an exact `SourceNode.output -> TargetNode.input`. Mark inferred links as `inferred`. If a value is missing or not legible, write `not stated in evidence` or `not legible in sampled frames` in the Markdown plan; keep the machine-readable field `null` rather than inventing a value.

## Tier gates

- `evidence.tier` must be `E0`–`E4`. `E4` requires `evidence.user_run_report`.
- `validation.tier` must be `V0`–`V3`. `V2` and `V3` require `validation.object_info_source`. `V3` also requires `validation.server_response`.
- `execution.tier` must be `X0`–`X2`. `X1` and `X2` require `execution.run_report` and `evidence.tier` `E4`. `X2` also requires `execution.output_path` and `execution.quality_confirmed_by` set to `user`.
- `promotion.status` `default` requires `E4`, `X2`, and `V2` or `V3`.
- A server response does not set `X1`. A successful structural validation does not set `E4` or `X2`.

## Validation report

Run `graph_validator.py --json` with the workflow and any supplied evidence, then copy the report path and check summary into `validation.sources` and `validation.checks`. See `validation_status.md` and `object_info_usage.md`.

## Hardware fit report

Run `hardware_fit.py --json` for hardware or candidate-selection requests. Keep the report separate from the manifest. If a fit result informs a spec, record the exact filenames, hardware facts, and report path in `model.hardware`, `compatibility.caveats`, or `validation.checks` as appropriate. Do not encode `F` tiers into `evidence`, `validation`, or `execution` tiers. See `hardware_fit.md`.

## Rules

- Keep the supplied workflow file unchanged.
- Do not invent exact filenames, node versions, settings, links, or run results.
- Do not write “verified”, “tested”, or “works” from a parsed file, registry row, snapshot, generated manifest, or fit report.
- Do not change a tier by editing JSON alone; tiers follow the evidence described in `evidence_status.md` and `validation_status.md`.
- Do not promote a fit estimate to a measurement. Only the user can supply `F3` with observed peak VRAM.
- Do not include secrets, API keys, or private credentials in the manifest.
