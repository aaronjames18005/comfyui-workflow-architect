# Verification contract

Every workflow plan must end with this section. The skill cannot run ComfyUI; the user runs the graph and reports back.

## Required status line

```text
Verification status: proposed | preflight-passed | E4 user-run verified
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Start every new plan at `proposed`. Change to `preflight-passed` only when the user supplied an inventory or local file list that confirms the required models, nodes, folders, and version. Change to `E4 user-run verified` only after the user reports a successful run.

## Preflight checks

The skill can check these only from user-provided material:

- Required checkpoint, VAE, CLIP, LoRA, and upscale files exist with exact filenames.
- Files are in the folders ComfyUI expects for this install.
- Required custom nodes are installed and enabled.
- ComfyUI version supports the node/model family, or the version is explicitly unknown.
- VRAM and OS constraints are compatible with the chosen model size.
- Paid or external API nodes are labelled and not treated as free/local.

If any fact is missing, write `unknown from provided evidence`; do not claim the check passed.

## Run check

Ask the user to report only what is needed to verify:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

## Promotion rule

- A model, node, setting, or workflow is promoted to default only after `E4 user-run verified`.
- Until then it remains a documented variant with its evidence tier.
- If the run fails, keep the previous fallback and add the failure to `troubleshooting.md`.
- If the run succeeds but settings differ from the plan, update the plan to the reported settings and keep the original evidence timestamp.

## Wait rule

Do not write “verified”, “tested”, or “works” from a transcript, OCR, registry row, or generated JSON. Do not ask the user to confirm something the skill can answer from supplied evidence. Ask only for the smallest missing run result that can move the plan from `proposed` or `preflight-passed` to `E4 user-run verified`.
