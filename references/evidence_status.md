# Evidence status

Evidence base: 44 playlist videos with timestamped transcripts. Snapshot date: `2026-11-29`. ComfyUI and its model ecosystem change monthly, so this snapshot is a starting library, not a live catalogue.

## Tiers

| Tier | Meaning | Examples | Permitted use |
|---|---|---|---|
| `E0 unverified` | Claim with no attached evidence or outside the notes | Remembered model name, general web claim | Do not put in a default workflow; list only as a question or watchlist item |
| `E1 transcript` | Timestamped note or watch-report says it | `KSampler (4 steps)` at `[06:34]` in Ep40 | Use as the main evidence for documented workflows |
| `E2 visual/OCR` | On-screen frame text captured by `/watch-video` OCR | `896 x 1152`, `Qwen 3.5 9B`, LoRA file placement | Use with an `OCR` label; do not silently upgrade to transcript or user-run evidence |
| `E3 local inventory` | User supplied installed files, node list, or Manager screenshot | `flux2-klein-9B.safetensors` present in the correct folder | Use for availability/preflight only; still not proof of a successful run |
| `E4 user-run verified` | User reports a successful run with enough detail to check it | Output image/video, prompt, settings, no errors | Required before promoting a model or workflow to default |

## Annotation format

Use a compact tag after any claim that could be mistaken for current or verified:

- `[E1, Ep40 06:34]`
- `[E2 OCR, Ep40 06:18]`
- `[E3 user inventory]`
- `[E4 user run, 2026-11-29]`
- `[E0, needs source]`

If no tier is known, write `[tier unknown]` rather than implying evidence.

## Rules

- The priority families in `SKILL.md` are `E1/E2` snapshot entries until a user reports `E4`.
- `model_registry.md`, `node_registry.md`, and `workflow_catalog.md` are indexes of what the evidence mentions, not what is installed or currently supported.
- If a model name cannot be independently verified from the notes or user material, place it in the watchlist below and do not build a default graph around it.
- If a node label is garbled in the transcript, preserve it exactly and mark `(as transcribed)`.
- A missing numeric setting stays missing; write `not legible in sampled frames` instead of inventing a value.
- User-supplied official docs and model cards are `E2` until a run confirms them.
- A saved `/object_info` snapshot is `E3 local inventory` and can support `V2`; it is not `E4`. See `object_info_usage.md`.
- A saved server response with `prompt_id` can support `V3`; it is not `X1` or `X2`. See `validation_status.md`.
- Keep evidence, validation, and execution tiers separate in every plan. A higher validation tier does not raise the evidence tier.

## Watchlist

Names currently treated as snapshot-only and not independently verified from this setup:

- `FLUX 3 Klein`
- `MiniMax H3`
- `Pruna P-H3`
- `Krea 2`
- `MOSS Image`

When the user supplies a model card, installed file, or successful run for one of these, update its status and keep the original snapshot evidence for rollback.
