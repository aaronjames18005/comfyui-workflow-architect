# ComfyUI workflow review: FLUX 3 Klein with Krea 2 text encoder

## Intake summary

- **Goal and output:** Determine whether there is an evidenced ComfyUI workflow that combines `FLUX 3 Klein` with a `Krea 2 text encoder`; no workflow is being requested or built from this claim alone.
- **Environment supplied by user:** Not supplied. ComfyUI version, install type, OS, GPU/VRAM: unknown from provided evidence.
- **Installed inventory:** Not supplied. No model files, folders, node pack versions, or local screenshots were supplied; all files below are **not confirmed installed**.
- **Source assets:** None. The only source is a friend's verbal claim `[E0, needs source]`.
- **Workflow JSON:** None supplied.
- **New evidence:** None supplied beyond `E0` claim and the documented `2026-11-29` playlist snapshot.
- **Run result:** None supplied. The user explicitly says there are no run results.
- **Constraints:** Do not claim the combination works; do not invent compatibility, filenames, or settings.
- **Assumptions:** None that change a graph. No graph is produced.
- **Mode:** Unknown/new-model compatibility check through the upgrade path; not a build request.

## Selected workflow

- **No evidenced combined workflow exists in the supplied evidence.** The claim that `FLUX 3 Klein` uses a `Krea 2 text encoder` is `[E0, needs source]`.
- Closest separate evidence only:
  - Ep39 *Text-to-Image* uses the FLUX 3 Klein diffusion model in `diffusion_models/flux 3` with FLUX 3 Klein's own text encoder and VAE `[E1, Ep39 01:04–01:42; 02:37–04:05]`.
  - Ep44 *FLUX 3 Klein Pattern* uses FLUX 3 Klein with free Hugging Face approval `[E1, Ep44 06:59–07:32]`.
  - Ep44 *AI Prompt from Image with Krea 2* reuses the Krea 2 text encoder for `AI Prompt Pixaroma` `[E1, Ep44 07:32–08:14; 07:45–07:48]`. That is a separate Krea 2 workflow, not a FLUX 3 Klein graph.
- No note shows the Krea 2 text encoder attached to a FLUX 3 Klein diffusion model, and no note confirms that this encoder/VAE pairing is supported.

## Why this fits

- The user named ComfyUI and two model-family names, so the trigger fires.
- This is a new/unknown model combination with no run result. `upgrade_path.md` says never invent a workflow for an unknown model; classify the claim, find the closest evidenced family, record missing fields, and ask for a run report.
- The priority-family list is snapshot-only `E1/E2` context, not authority for compatibility or current-version claims.
- `FLUX 3 Klein` and `Krea 2` are watchlist names in the snapshot. Without a model card, installed file list, workflow JSON, or successful user run, the combination stays unverified.

## Graph wiring table

No wiring table is produced. There is no evidenced combined graph, no supplied JSON, and no confirmed loader pairing. Producing a node chain here would invent compatibility.

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| — | Not provided | No evidenced combined workflow | none | none | none | `[E0, needs source]` for the combination |

## Models and files

| Name | Role | Folder | Licence / caveat | Evidence | Availability |
|---|---|---|---|---|---|
| `FLUX 3 Klein` | Generation/edit model family in Ep39; pattern model in Ep44 | `diffusion_models/flux 3` in Ep39; matching text encoder and VAE folders | Snapshot-only `E1/E2`; paid work limited below 5 million dollars yearly revenue in Ep39; free Hugging Face approval in Ep44; exact terms not supplied | `[E1, Ep39 01:04–01:42; 02:35–02:46]`; `[E1, Ep44 06:59–07:32]` | **Not confirmed installed**; exact filenames not stated in evidence |
| `Krea 2 text encoder` | Reused by `AI Prompt Pixaroma` in Ep44, not evidenced with FLUX 3 Klein | Krea 2 file destination given by Download Models; exact path not stated in evidence | Snapshot-only `E1/E2`; Krea 2 paid-work limit noted, amount not stated in evidence; exact file not stated | `[E1, Ep44 04:15–04:18; 05:39–05:41; 07:45–07:48]` | **Not confirmed installed**; exact filename not stated in evidence |

No evidence supplies the base family, exact file type, text-encoder filename, VAE filename, minimum ComfyUI version, node-pack version, or licence for the requested pairing.

## Settings

No settings are stated for the requested combination.

| Setting | Value |
|---|---|
| Sampler | `not stated in evidence` for this combination |
| Steps | `not stated in evidence` for this combination |
| CFG | `not stated in evidence` for this combination |
| Scheduler | `not stated in evidence` for this combination |
| Dimensions | `not stated in evidence` for this combination |
| Denoise / strength | `not stated in evidence` for this combination |
| Seed / batch | `not stated in evidence` for this combination |

Ep39 size presets and Ep44 tile settings belong to separate workflows and are not transferred to this unverified combination.

## Prompts

No prompt was supplied, and no workflow was selected. No positive or negative prompt text is created for this request.

## Steps

1. Do not build or run a combined graph from the friend's claim.
2. Ask for the smallest source that can change the evidence: an official model card, exact workflow JSON, installed-file list, or timestamped run report showing `FLUX 3 Klein` with the `Krea 2 text encoder` in ComfyUI.
3. If a source is supplied, classify it by evidence tier, record model name, base family, file type, encoder, VAE, licence, folder, and minimum ComfyUI/node versions.
4. Only then build the smallest test graph from the closest evidenced workflow, changing only the model-loading nodes and required encoder/VAE. Keep an evidenced fallback from the same role.
5. Run the test graph as the user and report back with the verification fields below. No `E4` status is granted before that report.

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks:

| Check | Result |
|---|---|
| Exact FLUX 3 Klein model file exists in the expected folder | `unknown from provided evidence` |
| Exact Krea 2 text-encoder file exists in the expected folder | `unknown from provided evidence` |
| Compatible VAE and loader nodes are installed and enabled | `unknown from provided evidence` |
| ComfyUI version supports this node/model combination | `unknown from provided evidence` |
| VRAM and OS constraints are compatible with the model size | `unknown from provided evidence` |
| Paid/external API nodes are labelled | none proposed; no graph produced |

Smallest run report needed if a source and test graph are supplied:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

Promotion rule: the combination remains `E0` until an `E2` source, `E3` inventory, or `E4` successful user run is supplied. Only `E4 user-run verified` can move it to a default workflow.

## Warnings and fallbacks

- A friend's statement is `E0 unverified`; it is not a workflow source and cannot justify a default graph.
- The watchlist entries are snapshot-only from `2026-11-29`, not live current-version claims.
- The Krea 2 text encoder in Ep44 supports `AI Prompt Pixaroma` inside a Krea 2 pattern workflow; that does not make it a FLUX 3 Klein encoder.
- Do not write “verified”, “tested”, or “works” from a registry row, priority-family list, OCR, transcript, or generated wiring.
- Documented fallbacks are separate workflows: Ep39 *FLUX 3 Klein Text-to-Image* and Ep44 *Krea 2 Pattern* / *AI Prompt from Image with Krea 2*. Neither is presented as the requested combination.

## User action request

Supply one source that shows this exact pairing in ComfyUI: an official model card, a workflow JSON, an installed-file list with folders, or a successful run report. The smallest fact needed is a source naming the exact Krea 2 text-encoder file used with the exact FLUX 3 Klein model.

## Eval metadata

Trigger decision: fire
Refs loaded: SKILL.md, module_router.md, intake_contract.md, evidence_status.md, upgrade_path.md, verification_contract.md, ep39.md, ep44.md
Run-without-edits self-assessment: complete
Notes: No evidenced combined workflow; no invented wiring, settings, filenames, compatibility, or run claim.
