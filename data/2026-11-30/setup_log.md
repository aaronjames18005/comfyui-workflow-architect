# Setup log — 2026-11-30

## Outcome

Local ComfyUI Desktop setup and user-run workflow preparation completed successfully within planner/preflight scope. Execution remains user-owned and unverified.

## Downloads

- `z_image_turbo_int8_convrot.safetensors`: 6201001296 bytes.
- `qwen_3_4b_fp8_mixed.safetensors`: 5631994051 bytes.
- `ae.safetensors`: 335304388 bytes.
- Workflow source JSON: 28269 bytes before edit.
- Download failures: none.

## Local server

- `http://127.0.0.1:8188/`: status 200, 19885 bytes.
- `http://127.0.0.1:8188/object_info`: status 200, 2353838 bytes.

## Saved workflow

- Source: `https://raw.githubusercontent.com/Comfy-Org/workflow_templates/main/templates/image_z_image_turbo_int8.json`.
- Saved copy: `data/2026-11-30/workflows/z_image_turbo_int8_user_run.json`.
- Saved size: 27794 bytes.
- JSON parse: passed.
- Text check: `fixed`, `dpmpp_sde`, and `beta` present; `res_multistep` and `simple` absent.
- Subgraph sampler/scheduler: `dpmpp_sde` and `beta`.
- Seed in DOM and saved JSON: `121725701057393`.
- Accessibility-tree seed display: `121725698179072`, a rounded display artifact.

## Browser check

- Loaded `z_image_turbo_int8_user_run` from the Workflows sidebar.
- One sidebar request failed with 404 for `workflows%2F.index.json`; the workflow itself loaded.
- Top-level widgets confirmed prefix, prompt, 1024x1024, shift 3, seed fixed, steps 5, CFG 1, denoise 1, batch count 1.
- Comfy Agent panel was closed.
- Subgraph confirmed sampler `dpmpp_sde` and scheduler `beta`.
- Returned to top level ready for the user to press Run.

## User-run gate

- Agent did not submit a prompt.
- No output image, server response JSON, quality confirmation, peak VRAM report, or exact node versions were supplied.
- Status remains `preflight-passed`, `X0`, and `E4` unavailable.
