# Hardware fit and VRAM planning

Use this reference when the user asks which model or workflow fits a machine, which candidate to try first on limited VRAM, or how much VRAM a planned job may need. This is planner-only evidence work. It estimates planning bands; it does not measure memory, install files, run ComfyUI, or prove that a model or node pack is compatible.

## Fit tiers

Keep these tiers separate from `E`, `V`, and `X` tiers:

- `F0 not assessed` — no usable estimate. Supply the exact model file, quantization, and either a VRAM requirement or a known size class.
- `F1 heuristic planning band` — the estimate comes from the skill's size bands and workload pressure rules. It is not measured and is not a compatibility claim.
- `F2 supplied requirement` — a requirement or recommendation was supplied with the candidate. Record its source and evidence tier; do not treat it as measured on the user's machine.
- `F3 user-run confirmed` — the user supplied a successful run report with observed peak VRAM. Only the user can create this tier; the validator does not award it.

`F1` and `F2` do not change `E`, `V`, or `X`. A user run report may add `F3` and `E4`, but promotion still requires `X2` plus `V2` or `V3`.

## Intake fields

Use `schemas/hardware_fit_request.schema.json` as the field contract. Start from a template:

```bash
python3 validators/hardware_fit.py template --out hardware-fit.json
```

Fill these fields before checking:

- `hardware.vram_gb` — total VRAM, supplied by the user or local system information.
- `hardware.available_vram_gb` — optional typical free VRAM at run time; if omitted, total VRAM is used.
- `hardware.system_ram_gb` — optional total system RAM; required for honest Apple Silicon unified-memory warnings.
- `hardware.peak_vram_gb` — optional measured peak from a user run; without it, MPS asks for peak unified-memory pressure.
- `hardware.backend_profile` — `auto`, `cuda`, `mps`, `rocm`, `cpu`, `other`, or `unknown`. `auto` infers from GPU name and OS when possible; an explicit profile wins. The report records `profile_source` as `request` or `inferred`.
- `hardware.evidence` — usually `E3` for local inventory, or `E4` if the user has a run report.
- `hardware.precision_support` — precision modes confirmed by the user or local environment.
- `hardware.installed_loaders` — loader nodes confirmed installed.
- `workload` — task, width, height, batch size, frames, and tiled settings.
- `candidates` — exact model files or named candidates, each with source, evidence tier, optional supplied `vram_required_gb` and `vram_recommended_gb`, and optional `size_class` when no requirement is known.

Allowed `size_class` values are `small`, `medium`, `large`, `video`, and `upscale`. Use them only when the candidate is already named in supplied evidence; do not guess a class for an unknown model.

## Check command

```bash
python3 validators/hardware_fit.py check \
  --file hardware-fit.json \
  --json --out hardware-fit-report.json
```

The command exits non-zero when the request is structurally invalid. It never connects to ComfyUI.

The report contains:

- `fit_tier` — highest tier used by any candidate estimate.
- `fit_status_line` — the F-tier line to copy into the plan.
- `backend` — resolved profile, source, memory model, VRAM adjustments, and backend notes.
- `workload_pressure` — `light`, `standard`, `heavy`, or `very-heavy`, with reasons.
- `candidates` — verdict, estimate band, estimate basis, tier, and notes for each candidate.
- `ranking` — fit-only order.
- `next_user_facts` — the smallest missing facts that would improve the estimate.

Verdicts are `fits`, `tight`, `unknown`, `over-budget`, and `incompatible`. Ranking is by fit, then confirmed-install status, then estimate band. It is not a quality or speed ranking. Do not write “best”, “fastest”, or “works” from this report.

## Estimation rules

- If `vram_required_gb` is supplied, use it as a `F2` point estimate.
- If `vram_recommended_gb` is also supplied, available VRAM at or above the recommendation is `fits`; at or above the minimum but below the recommendation is `tight`; below the minimum is `over-budget`.
- If no requirement is supplied but a `size_class` is present, use `knowledge/hardware_fit_rules.json` to produce an `F1` band.
- Workload pressure widens the band for larger outputs, batches, frames, video, and upscale tasks.
- Backend profile adjustments apply only to `F1` bands. They never alter a supplied `F2` requirement.
- On `mps`, treat memory as Apple Silicon unified memory shared between CPU and GPU. The `F1` band uses the MPS adjustment, warns when `vram_gb` exceeds `system_ram_gb`, and asks for peak unified-memory pressure from a real run.
- Tiling is recorded as a reason or warning, not as a guaranteed VRAM reduction.
- Unknown precision support or an uninstalled loader becomes a warning; a required precision that is explicitly unsupported becomes `incompatible`.

The numbers in `knowledge/hardware_fit_rules.json` are planning bands, not benchmarks, model-card facts, or measured peaks. Say `planning band only; not a measured or compatibility claim` whenever reporting an `F1` result.

## Output wording

Include a `Hardware fit report` section only when a fit check was run. Keep it short:

```text
Hardware fit report
- Fit tier: F1 heuristic planning band
- Hardware: user-supplied GPU, 8 GB total VRAM
- Workload pressure: standard
- Candidate order: model-a > model-b
- Estimate basis: planning bands from size classes; not a measured or compatibility claim
- Next user facts: exact model files, installed loaders
```

Add the mandatory `E/V/X` status line from `validation_status.md` as usual. The fit line does not replace it.
