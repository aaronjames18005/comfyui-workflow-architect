# Implementation spec: user-supplied ComfyUI workflow JSON

## Intake summary

- **Goal/output:** Turn the supplied workflow JSON into an implementation spec with exact wiring; preserve every node title, value, and connection; add no nodes, no renames, no value changes.
- **Environment:** Not supplied. ComfyUI version, install type, OS, GPU/VRAM: unknown from provided evidence.
- **Installed inventory:** Not supplied. No model files, node packs, or `extra_model_paths.yaml` provided.
- **Source assets:** Workflow JSON only. Prompt text is embedded in the JSON nodes.
- **Workflow JSON:** `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/evals/2026-11-29/workflow_fixture.json` (locally read; 7 nodes, 9 connections).
- **New evidence:** None beyond the JSON.
- **Run result:** None. No ComfyUI run has been performed or reported.
- **Constraints:** Exact preservation of titles/values/connections; no added nodes, no renamed nodes, no changed values.
- **Mode:** **C — Workflow JSON supplied.** Graph is grounded in the supplied JSON; no wiring is inferred or invented.
- **Assumptions:** None that change the graph. Widget-slot-to-name mapping in the Settings section is read from the literal value arrays by value type; the JSON does not provide named widget keys.

## Selected workflow

- **Source:** User-supplied workflow JSON (not a catalog episode). No `workflow_catalog.md` entry or episode note is claimed for this graph.
- **Workflow name:** No named workflow is present in the JSON; this is the JSON's own text-to-image graph: checkpoint → two CLIP text encodes + empty latent → KSampler → VAE decode → save image.
- **Evidence tier:** `E2 user JSON` (local file read, 2026-11-29). This is not `E1`, not `E3` installed inventory, and not `E4 user-run verified`.

## Why this fits

- The user named ComfyUI and supplied a local workflow `.json`, which is a positive trigger under the trigger gate.
- Intake Mode C requires grounding the graph in the supplied JSON rather than selecting or substituting a documented playlist workflow.
- The request is for exact wiring preservation, so the wiring table and connection list are transcribed from the JSON's `nodes[].title`, `nodes[].type`, `nodes[].values`, and `connections` arrays with no additions, renames, or value changes.
- No episode note, model registry row, or prompt-pattern reference is needed to answer this request; the JSON supplies all node labels, values, and links.

## Graph wiring table

Node order follows the JSON `nodes` array. Settings reproduce `values` exactly, in the JSON's array order.

| Order | Node label | Exact role (JSON `type`) | Inputs from | Outputs to | Settings (exact `values`) | Status |
|---|---|---|---|---|---|---|
| 1 | `Load Checkpoint` | `CheckpointLoaderSimple` | none | `Load Checkpoint.CLIP -> CLIP Text Encode (Prompt).CLIP`; `Load Checkpoint.CLIP -> CLIP Text Encode (Negative).CLIP`; `Load Checkpoint.MODEL -> KSampler.model`; `Load Checkpoint.VAE -> VAE Decode.vae` | `["v1-5-pruned-emaonly.safetensors"]` | `E2 user JSON` |
| 2 | `CLIP Text Encode (Prompt)` | `CLIPTextEncode` | `Load Checkpoint.CLIP -> CLIP Text Encode (Prompt).CLIP` | `CLIP Text Encode (Prompt).CONDITIONING -> KSampler.positive` | `["a red bicycle in rain"]` | `E2 user JSON` |
| 3 | `CLIP Text Encode (Negative)` | `CLIPTextEncode` | `Load Checkpoint.CLIP -> CLIP Text Encode (Negative).CLIP` | `CLIP Text Encode (Negative).CONDITIONING -> KSampler.negative` | `["blurry, lowres"]` | `E2 user JSON` |
| 4 | `Empty Latent Image` | `EmptyLatentImage` | none | `Empty Latent Image.LATENT -> KSampler.latent_image` | `[512, 512, 1]` | `E2 user JSON` |
| 5 | `KSampler` | `KSampler` | `Load Checkpoint.MODEL -> KSampler.model`; `CLIP Text Encode (Prompt).CONDITIONING -> KSampler.positive`; `CLIP Text Encode (Negative).CONDITIONING -> KSampler.negative`; `Empty Latent Image.LATENT -> KSampler.latent_image` | `KSampler.LATENT -> VAE Decode.samples` | `[42, "randomize", "euler", "normal", 20, 7, 2]` | `E2 user JSON` |
| 6 | `VAE Decode` | `VAEDecode` | `Load Checkpoint.VAE -> VAE Decode.vae`; `KSampler.LATENT -> VAE Decode.samples` | `VAE Decode.IMAGE -> Save Image.images` | `[]` | `E2 user JSON` |
| 7 | `Save Image` | `SaveImage` | `VAE Decode.IMAGE -> Save Image.images` | none | `["eval"]` | `E2 user JSON` |

Explicit connections, verbatim from the JSON `connections` array (source.output -> target.input), with exact case and labels:

1. `Load Checkpoint.CLIP -> CLIP Text Encode (Prompt).CLIP`
2. `Load Checkpoint.CLIP -> CLIP Text Encode (Negative).CLIP`
3. `Load Checkpoint.MODEL -> KSampler.model`
4. `Load Checkpoint.VAE -> VAE Decode.vae`
5. `CLIP Text Encode (Prompt).CONDITIONING -> KSampler.positive`
6. `CLIP Text Encode (Negative).CONDITIONING -> KSampler.negative`
7. `Empty Latent Image.LATENT -> KSampler.latent_image`
8. `KSampler.LATENT -> VAE Decode.samples`
9. `VAE Decode.IMAGE -> Save Image.images`

No connection above is marked `inferred`: all nine are explicitly present in the supplied JSON. No nodes were added, removed, or renamed, and no value was changed.

## Models and files

| Exact name from JSON | Role | Folder | Licence note | Evidence tier |
|---|---|---|---|---|
| `v1-5-pruned-emaonly.safetensors` | Checkpoint supplying `MODEL`, `CLIP`, and `VAE` to `Load Checkpoint` | Not stated in JSON; expected checkpoint placement for this install is unknown from provided evidence | Not stated in evidence | `E2 user JSON` as a referenced filename; **not confirmed installed**; no `E3 user inventory` supplied |

- The filename convention suggests an SD 1.x-family checkpoint, but the family, version, licence, and VAE contents are not confirmed from the supplied evidence; keep the exact filename rather than substituting another file.
- No LoRA, separate CLIP, separate VAE, controlnet, upscale model, custom node pack, or external/paid API node appears in the JSON.
- Installation status of every required node is `unknown from provided evidence`; the JSON lists node types but does not confirm they are installed or enabled.

## Settings

Values below are the literal arrays from the JSON. The named reading is derived from the value types and the node's roles; the JSON supplies positional arrays, not named widget keys.

- `Load Checkpoint` values: `["v1-5-pruned-emaonly.safetensors"]` — checkpoint filename.
- `CLIP Text Encode (Prompt)` values: `["a red bicycle in rain"]` — positive prompt text.
- `CLIP Text Encode (Negative)` values: `["blurry, lowres"]` — negative prompt text.
- `Empty Latent Image` values: `[512, 512, 1]` — width `512`, height `512`, batch size `1` (read from the literal values in this order).
- `KSampler` values: `[42, "randomize", "euler", "normal", 20, 7, 2]` — seed `42`, control-after-generate `"randomize"`, sampler `"euler"`, scheduler `"normal"`, steps `20`, CFG `7`, denoise `2` (read from the literal values in this order; widget-slot names are not stated in the JSON, so this mapping is a reading, not a supplied key/value pair).
- `VAE Decode` values: `[]` — no widget values supplied.
- `Save Image` values: `["eval"]` — output prefix `eval`.
- Frames: not stated in evidence (no video or frame-count node is present).
- Seeds/batch: seed `42` with `"randomize"` control-after-generate; batch size `1` from `Empty Latent Image`; no other batch settings stated in evidence.

## Prompts

- Positive, exact text in `CLIP Text Encode (Prompt)`: `a red bicycle in rain`
- Negative, exact text in `CLIP Text Encode (Negative)`: `blurry, lowres`
- Quoting/layout: the strings above are reproduced exactly, including the comma-plus-space in the negative text. No prompt weighting, line breaks, or additional text is present in the JSON.

## Steps

1. Open ComfyUI and load the supplied JSON at the path cited above; do not edit node titles, values, or connections.
2. Confirm that the seven node titles and types in the loaded graph match the table exactly: `Load Checkpoint` (`CheckpointLoaderSimple`), `CLIP Text Encode (Prompt)` (`CLIPTextEncode`), `CLIP Text Encode (Negative)` (`CLIPTextEncode`), `Empty Latent Image` (`EmptyLatentImage`), `KSampler` (`KSampler`), `VAE Decode` (`VAEDecode`), `Save Image` (`SaveImage`).
3. Confirm all nine connections match the explicit connection list exactly, including output/input case such as `KSampler.LATENT` and `Save Image.images`.
4. Confirm `v1-5-pruned-emaonly.safetensors` is present in the checkpoint folder for this install before queueing.
5. Confirm the JSON values are unchanged: checkpoint filename, both prompts, `[512, 512, 1]`, `[42, "randomize", "euler", "normal", 20, 7, 2]`, and `["eval"]`.
6. Queue the graph in ComfyUI and observe the result. This skill does not run ComfyUI; the user performs this step.
7. Report back using the run-report fields below so the plan can move from `proposed` toward `E4 user-run verified`.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks (each can be checked only from user-provided material):

| Check | Result from supplied evidence |
|---|---|
| Required checkpoint exists with exact filename `v1-5-pruned-emaonly.safetensors` | unknown from provided evidence |
| File is in the folder ComfyUI expects for this install | unknown from provided evidence |
| Required custom nodes are installed and enabled | unknown from provided evidence; no custom node types are present in the JSON, but installation is not confirmed |
| ComfyUI version supports the node/model family | unknown from provided evidence; version not supplied |
| VRAM and OS constraints compatible with the chosen model size | unknown from provided evidence; GPU/VRAM and OS not supplied |
| Paid or external API nodes labelled and not treated as free/local | none present in the JSON |

Run check — smallest report needed from the user:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: this graph, its nodes, and its settings remain a `E2 user JSON` documented plan until `E4 user-run verified`. No claim of "verified", "tested", or "works" is made here; no ComfyUI run was performed for this spec. If the run fails, keep this JSON as the source of truth and record the failure; if the run succeeds with different settings, update the plan to the reported settings while retaining the original evidence timestamp.

## Warnings and fallbacks

- `KSampler` denoise value `2` is preserved exactly as supplied; it is unusual for a denoise parameter, so check the run result before treating it as intended. Do not change it without user instruction.
- Seed control `"randomize"` means repeated runs will not reproduce the same seed; the literal seed `42` is what is stored in the JSON.
- The checkpoint provides CLIP and VAE in this graph; no separate VAE or CLIP loader exists, so VAE Decode receives `Load Checkpoint.VAE` exactly as wired.
- No installed inventory was supplied, so availability of `v1-5-pruned-emaonly.safetensors` is unconfirmed; this is the smallest fact that could prevent the graph from running, but it does not change the wiring.
- No alternate model or workflow is substituted: the user explicitly required no node or value changes. If the checkpoint is unavailable, report it rather than silently swapping a file.
- Version, VRAM, OS, and licence caveats are `unknown from provided evidence`; no compatibility claim is made.

## User action request

- Please confirm that `v1-5-pruned-emaonly.safetensors` is installed in this ComfyUI's checkpoint folder, and report the run result with the fields in the Verification contract. That is the smallest missing information needed to move verification forward; no graph change is proposed.

## Eval metadata

Trigger decision: fire
Refs loaded: module_router.md, intake_contract.md, wiring_format.md, verification_contract.md, evidence_status.md
Run-without-edits self-assessment: complete
Notes: Exact JSON titles, values, and nine connections preserved; status proposed, no run claimed.
