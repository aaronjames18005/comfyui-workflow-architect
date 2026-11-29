# Workflow format

ComfyUI workflow JSON comes in two shapes. Detect it before reading nodes or links; do not guess from the file name.

## Detection

| Format | Signal | Parser |
|---|---|---|
| `ui` | Top-level object has `nodes` as an array, usually with `links` as well | `validators/workflow_format.py` |
| `api` | Top-level object maps node ids to objects that each contain `class_type` | `validators/workflow_format.py` |
| `unknown` | Neither signal is present | Stop and ask for the correct file |

Run:

```bash
python3 validators/workflow_format.py path/to/workflow.json
```

## Normalized parser output

The parser returns one dictionary with:

- `format`: `ui`, `api`, or `unknown`
- `nodes`: normalized node records with `id`, `type`, `title`, `input_names`, `output_names`, and widget values
- `links`: normalized links with `source`, `source_slot`, `target`, `target_slot`, `target_input`, and `type`
- `metadata`: UI-only fields such as `last_node_id`, `last_link_id`, `version`, and `groups`
- `errors`: parser errors that must be fixed before structural validation

In UI workflows, widget values are positional and are mapped by the order in the node definition. In API workflows, widget values are keyed by input name. Link references in API workflows look like `["node_id", output_slot]`.

## Rules

- Keep the supplied file unchanged. Parsing is read-only.
- Every link must resolve to an existing source node and target node.
- UI links must resolve `target_slot` to an input name on the target node.
- Duplicate link ids are a hard error.
- A missing `class_type` or node `type` is a hard error.
- Do not invent links, node ids, or widget values to make a graph complete.
- If the file is `api` format, do not call it a UI graph in the wiring table.
- If the file is `unknown`, ask for the original workflow export rather than fabricating one.

## Relationship to other artifacts

- `wiring_format.md` is the human-readable graph view.
- `validation_status.md` is the status system for validation and execution.
- `structured_spec.md` is the machine-readable specification.
- A parse success is not a structural pass and never implies a successful run.
