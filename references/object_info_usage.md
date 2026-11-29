# Object info usage

`object_info` is a read-only snapshot of the node definitions installed in a ComfyUI runtime. It is the evidence that moves a workflow check from `V1 syntax/schema` to `V2 local node definitions`. It is not a run result, not proof of output quality, and not permission to submit a prompt.

## When to use it

- The user supplies a saved `object_info.json`, or explicitly asks the skill to read their local ComfyUI endpoint.
- The user asks whether node names, required inputs, output slots, or widget values match the installed nodes.
- A structured specification needs `validation.object_info_source` for `V2` or `V3`.

Do not fetch a snapshot silently. Do not send model files, prompts, images, API keys, or secrets to `/object_info`. The skill never calls `POST /prompt`.

## Commands

```bash
python3 validators/object_info.py fetch --out path/to/object_info.json
python3 validators/object_info.py fetch --url http://127.0.0.1:8188/object_info --timeout 10 --out path/to/object_info.json
python3 validators/object_info.py inspect --file path/to/object_info.json
python3 validators/object_info.py inspect --file path/to/object_info.json --node KSampler
```

`fetch` performs a read-only `GET /object_info` and saves the raw response. The default endpoint is `http://127.0.0.1:8188/object_info`. If ComfyUI is not running, or the endpoint cannot be reached, ask the user for a saved snapshot instead of inventing node definitions.

`inspect` prints the snapshot count or one normalized node definition.

## Normalized fields

| Field | Meaning |
|---|---|
| `source` | Path to the supplied snapshot |
| `count` | Number of node definitions read |
| `nodes[node_type].required` | Required inputs with type, options, and default when present |
| `nodes[node_type].optional` | Optional inputs with the same fields |
| `nodes[node_type].output` | Output slot types in order |
| `nodes[node_type].output_name` | Output slot names when supplied |
| `nodes[node_type].output_node` | Whether ComfyUI marks the node as an output node |
| `nodes[node_type].python_module` | Python module that registered the node, when supplied |

Input types include `INT`, `FLOAT`, `STRING`, `BOOLEAN`, and `COMBO`. `COMBO` options are preserved exactly. Widget order is derived from primitive required inputs first, then primitive optional inputs. UI workflows store widget values positionally; API workflows store them by input name.

## Graph validation

```bash
python3 validators/graph_validator.py \
  --workflow path/to/workflow.json \
  --object-info path/to/object_info.json \
  --model-compat knowledge/model_compatibility.json \
  --json --out path/to/validation_report.json
```

With a supplied snapshot, `graph_validator.py` checks:

- node types exist in that snapshot
- required inputs are present
- link endpoints and output slots resolve
- linked input names exist
- known linked types are compatible
- widget values match declared primitive types
- model loader file inputs match the compatibility rules

An accepted model loader extension or widget value is not proof that the file exists. Keep inventory checks separate.

## Status rules

- Without `object_info`, the report stays at `V1` or lower. Unknown node names cannot be judged.
- A supplied snapshot with no hard failures can support `V2`.
- `V3` requires both a supplied snapshot and a user-supplied server response that is a JSON object with no `error` or `node_errors` and a non-empty `prompt_id`.
- `V2` and `V3` are validation tiers only. Execution stays `X0` until the user reports a run, and quality stays unverified until `X2`.

## Limits

- A snapshot can be stale; record the date and ComfyUI version if the user supplies them.
- Node definitions do not prove that exact model files are installed.
- A node name missing from the snapshot is a hard error only when the snapshot was supplied.
- Unknown custom nodes stay unknown; do not guess their inputs or outputs from memory.
- A snapshot does not make a proposed graph importable, runnable, or verified.
