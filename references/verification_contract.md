# Verification contract

Every workflow plan must end with this section. The skill cannot run ComfyUI; the user runs the graph and reports back.

## Required status lines

```text
Evidence status: E0 | E1 | E2 | E3 | E4
Validation status: V0 | V1 | V2 | V3
Execution status: X0 | X1 | X2
Owner of run: user
Skill may promote: no, until E4 and X2 with V2 or V3

Verification status: proposed | preflight-passed | E4 user-run verified
```

Start every new plan at `proposed`. Change to `preflight-passed` only when the user supplied an inventory or local file list that confirms the required models, nodes, folders, and version. Change the overall line to `E4 user-run verified` only after the user reports a successful run. Keep the evidence, validation, and execution lines independent; see `validation_status.md`.

## Preflight checks

The skill can check these only from user-provided material:

- Required checkpoint, VAE, CLIP, LoRA, and upscale files exist with exact filenames.
- Files are in the folders ComfyUI expects for this install.
- Required custom nodes are installed and enabled.
- ComfyUI version supports the node/model family, or the version is explicitly unknown.
- If workflow JSON was supplied, format, links, required inputs, and widget values were checked with `graph_validator.py`.
- If node definitions were supplied, `object_info` was used for `V2`; no prompt was submitted to obtain it.
- VRAM and OS constraints are compatible with the chosen model size.
- Paid or external API nodes are labelled and not treated as free/local.

If any fact is missing, write `unknown from provided evidence`; do not claim the check passed. A `V1` or `V2` structural pass does not move execution to `X1`.

## Run check

Ask the user to report only what is needed to verify:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Saved server response JSON, if any:
Output path or screenshot:
Error text, if any:
```

## Promotion rule

- A model, node, setting, or workflow is promoted to default only with `E4`, `X2`, and `V2` or `V3`.
- Record the exact model files, settings, and node versions from the promoted run.
- Until then it remains a documented variant with its evidence, validation, and execution tiers.
- If the run fails, keep the previous fallback and add the failure to `troubleshooting.md`.
- If the run succeeds but settings differ from the plan, update the plan to the reported settings and keep the original evidence timestamp.

## Wait rule

Do not write “verified”, “tested”, or “works” from a transcript, OCR, registry row, generated JSON, or a `V1`/`V2` structural pass. Do not ask the user to confirm something the skill can answer from supplied evidence. Ask only for the smallest missing run result that can move the plan from `proposed` or `preflight-passed` to `E4 user-run verified` and `X2`.
