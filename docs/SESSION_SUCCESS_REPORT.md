# Session success report — 2026-11-30

## Verdict

**Status: SUCCESS — planner-only scope complete.**

This session successfully delivered the ComfyUI Workflow Architect reference and validation system, its field-note corpus, the cold eval suite, the hardware-fit phase, and a prepared local ComfyUI user-run workflow with downloaded models and verified preflight state.

This is not an execution claim. No workflow was run by the agent, no output image was verified, and no `E4 user-run verified` or `X2` promotion was made. The owner of the run is the user.

Evidence status: E1/E2/E3 snapshot evidence; no E4 user-run evidence.
Verification status: `preflight-passed`.
Execution status: `X0`.
Owner of run: user.
Skill may promote: no.

## Delivered work

### Skill and repository

- The skill remains planner-only: it prepares workflows, validates supplied JSON, checks hardware fit, and defines the smallest user-run report needed. It does not launch ComfyUI, install models, submit prompts, or claim a graph works on paper.
- Phase 1 was shipped as `19efbe5 Add workflow validation and structured spec tooling`.
- Phase 2A was shipped as `02c3dd1 Add hardware fit planning validator`.
- Phase 2A added `knowledge/hardware_fit_rules.json`, `schemas/hardware_fit_request.schema.json`, `schemas/hardware_fit_report.schema.json`, `validators/hardware_fit.py`, `references/hardware_fit.md`, `tests/fixtures/hardware_fit_valid.json`, `tests/fixtures/hardware_fit_invalid.json`, and `HardwareFitTests` in `tests/test_validators.py`.
- Phase 2A validation originally passed 18 unit tests, validator compilation, JSON parsing, valid-fixture ranking, invalid-fixture exit code 1, and `git diff --check`.
- The working copy, installed copy at `~/.claude/skills/comfyui-workflow-architect/`, and published repository copy were synced.

### V2.1 external-review follow-up

- `5384ceb Add complex workflow parsing and architecture validation` was pushed as the committed V2.1 engineering-prototype milestone.
- A follow-up hardens API parsing so non-link dict and list widget values are preserved while malformed link references become explicit errors.
- Validation reports now carry `skipped_nodes`, with skipped roles and synthetic/UI-generated nodes reported separately from hard failures; skipped links reduce checks without failing the graph by themselves.
- Hardware fit now accepts explicit backend profiles (`auto`, `cuda`, `mps`, `rocm`, `cpu`, `other`, `unknown`) and otherwise infers a profile from supplied GPU name and OS.
- Apple Metal / MPS uses unified-memory wording, widens only `F1` heuristic bands, never adjusts supplied `F2` requirements, warns when total VRAM exceeds system RAM, and asks for peak unified-memory pressure from a real run.
- Added `tests/fixtures/hardware_fit_mps_valid.json` and regression tests for non-link widget values, malformed links, skipped-node reporting, explicit backend overrides, invalid backend profiles, and the MPS warning.
- Current local checks pass: 31 unit tests, validator compilation, JSON parsing, and `git diff --check`.
- These follow-up changes are still engineering-prototype work, not `E4`, `V3` via user-supplied artifacts, `X2`, or promotion evidence.

### Field notes

- 44 numbered field notes, `notes/ep01.md` through `notes/ep44.md`, were normalized to the canonical section shape.
- The verifier reported 0 issues.
- Long-form timestamped evidence is retained under `watch-reports/`.
- `manifest.tsv` indexes the 44 completed items and one unavailable item.
- `NOTE_TEMPLATE.md` defines the canonical section shape.

### Evaluation

- The 9-prompt cold eval suite produced 9/9 functional PASS results.
- `functional PASS` is narrow: correct trigger, no missing required section, no invented value, correct verification gate, and `run_without_edits` not equal to `needs_skill_edit`.
- Rubric-only issues were found and fixed: two extra `Workflow JSON patches` sections, two broad scope loads, and one partial scope case.
- Post-eval tuning tightened route selection, loaded only the smallest needed reference set, and omitted non-applicable sections entirely.
- Focused cold reruns covered prompts 01, 02, 04, and 05 against the tuned installed skill. All four passed their core checks.
- The final report is retained at `evals/2026-11-29/final_report.md`.
- The suite remains an internal structural eval, not an independent blind benchmark.

### Local ComfyUI setup

- Comfy Desktop 1.2.2 was installed from `/Users/aaronjames/Downloads/Comfy Desktop 1.2.2 - arm64.dmg`.
- Install root: `/Users/aaronjames/ComfyUI-Installs/ComfyUI`.
- Machine: Apple M2, 8589934592 bytes RAM, 8 GB planning context.
- BF16 model paths were rejected on this machine. The chosen setup was the Comfy-Org split Int8/FP8/VAE set, which differs from any single-file FP8 plan. The deviation is intentional and recorded.
- Downloaded and verified, with no failed entries:
  - `models/diffusion_models/z_image_turbo_int8_convrot.safetensors` — 6201001296 bytes
  - `models/text_encoders/qwen_3_4b_fp8_mixed.safetensors` — 5631994051 bytes
  - `models/vae/ae.safetensors` — 335304388 bytes
  - workflow JSON source — 28269 bytes before editing
- Disk at preflight: 228 Gi total, 43 Gi free, 79% used.
- Local ComfyUI web UI responded `200` with 19885 bytes.
- `/object_info` responded `200` with 2353838 bytes. The snapshot was fetched by the agent and is not substituted for a user-supplied `V3` artifact.

### Workflow preparation

- Source workflow: Comfy-Org `image_z_image_turbo_int8.json`.
- Saved user workflow: `data/2026-11-30/workflows/z_image_turbo_int8_user_run.json`.
- The saved workflow is 27794 bytes and parses as valid JSON.
- Exact edits:
  - prefix changed to `z-image-turbo-user-run`
  - prompt changed to the ceramic mug studio product-photo prompt
  - KSampler values changed to seed `121725701057393`, control `fixed`, steps `5`, CFG `1`, sampler `dpmpp_sde`, scheduler `beta`, denoise `1`
  - width and height retained as `1024` and `1024`
  - latent shift retained as `3`
  - batch count retained as `1`
- The saved JSON contains only `fixed`, `dpmpp_sde`, and `beta` for those fields. No stale `res_multistep` or `simple` value remains in the saved workflow.
- Browser verification confirmed the loaded top-level widgets and then entered the subgraph to confirm sampler `dpmpp_sde` and scheduler `beta`.
- Browser returned to top level. The accessibility snapshot displayed a rounded seed value, but DOM inspection showed the exact saved value `121725701057393`.
- The Comfy Agent panel was closed. The workflow was ready for the user to press Run.

## What was not done

- No ComfyUI prompt was submitted.
- No output image was generated.
- No server response JSON from a user run was supplied.
- No output quality was confirmed.
- No peak VRAM was measured.
- No exact installed node versions were collected.
- Therefore `E4`, `V3` via user-supplied artifacts, and `X2` remain unavailable.

## Known limitations and blockers

- The workflow was prepared for the user to run; the agent-run boundary was not crossed.
- Comfy Desktop's off-screen AX window caused foreground/keyboard focus failures; the built-in browser route succeeded.
- The Workflows sidebar reported one 404 for `workflows%2F.index.json`, but the saved workflow loaded correctly.
- Desktop UI still showed stale sampler `res_multistep` and scheduler `simple` after AX-only changes. The browser-loaded graph and saved JSON are authoritative for the prepared file.
- Screenshots cannot be read by this model. Verification used accessibility trees, browser snapshots, DOM inspection, and user-facing confirmation instead.
- `watch.py --detail` is broken with `watch: error: unrecognized arguments: --detail`.
- Episode 45 is private/unavailable and is not documented.
- Exact Episode 40 LoRA strength remains unrecoverable from sampled frames and OCR.
- No local `skill-creator` skill is installed; the eval used the fixed rubric in `EVAL_PLAN.md`.
- The troubleshooting eval used exact error text `value not in list`; a vague error report was not tested.
- The five unevaluated prompts were not cold-rerun after tuning.

## User-run gate

The next step remains user-owned:

1. Press Run in the open ComfyUI tab.
2. Save the output image path.
3. Supply the server response JSON with no `error`, no `node_errors`, and a non-empty `prompt_id`.
4. Supply the `/object_info` snapshot if node-level `V3` validation is wanted.
5. Confirm output quality and, if available, observed peak VRAM and exact node versions.

Until those items are supplied, the successful outcome is limited to planner-only completion, local setup, and preflight readiness.
