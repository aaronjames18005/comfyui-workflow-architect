# Wiring format

Use this format for every graph. Do not return a prose-only list of nodes when a wiring table is possible.

## Default table

| Order | Node label | Exact role | Inputs from | Outputs to | Settings | Status |
|---|---|---|---|---|---|---|
| 1 | `Load Checkpoint` | Loads model, CLIP, VAE | none | `KSampler.model`, `CLIP Text Encode.clip`, `VAE Decode.vae` | checkpoint file | `E1, EpNN` |
| 2 | `KSampler` | Generates latent | model, positive, negative, latent | `VAE Decode.samples` | steps, CFG, sampler, scheduler, seed | `E1, EpNN` |

## Rules

- Use the exact node label from the episode note or `node_registry.md`. If the source is garbled, write the label exactly and add `(as transcribed)`.
- Write every connection as `SourceNode.output -> TargetNode.input`. Never write only “connect to sampler”.
- If a connection is inferred from prose rather than shown or supplied, mark it `inferred`; do not present it as confirmed.
- If a setting is missing or not legible, write `not stated in evidence` or `not legible in sampled frames`.
- Keep `CLIP Text Encode` and `ConditioningZeroOut` distinct from `Load CLIP`; they are different node roles.
- A workflow name is not a node name. A model family is not a filename.
- If multiple workflows could apply, return the chosen one first and list the alternate in fallbacks.

## User-supplied workflow JSON

When the user supplies a workflow JSON:

1. Keep the original file unchanged and cite its path or attachment name.
2. Detect UI or API format with `workflow_format.md` before interpreting links, slots, or widget values.
3. Read exact node types, node titles, widget values, and link connections from the JSON.
4. Build the wiring table from those exact values. Write inferred links as `inferred`; never invent a connection.
5. If node definitions were supplied, use `object_info_usage.md` and `graph_validator.py`; do not submit a prompt to obtain them.
6. Mark rows `E2 user JSON` or `E3 user inventory` only when the file is locally confirmed. Validation status stays separate; see `validation_status.md`.
7. If asked for an importable result, return a patch list: node to add/remove/change, exact input slot, exact value, and link change.
8. Only emit a full JSON file when the user explicitly asks for it and accepts that it is a draft derived from the supplied file; label it `draft, not user-run verified`.

If no source JSON is supplied, do not fabricate a full importable workflow. Provide the wiring table and exact node labels instead, and offer to turn a supplied JSON into a patched copy.

## Minimal JSON patch format

```json
{
  "source_workflow": "path-or-attachment-name",
  "status": "draft",
  "changes": [
    {
      "node_label": "KSampler",
      "node_title": "exact title from source JSON",
      "set": { "steps": 4, "cfg": 1 },
      "connect": { "model": "Load Checkpoint.model" }
    }
  ]
}
```

This patch format is a planning artifact. It is not proof that ComfyUI will import or run the graph.
