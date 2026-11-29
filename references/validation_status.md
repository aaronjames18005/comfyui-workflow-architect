# Validation status

Use independent status axes. A good-looking graph is not a run, and a successful prompt submission is not output quality confirmation.

## Axes

| Axis | Tier | Meaning |
|---|---|---|
| Evidence | `E0 unverified` | No attached evidence |
| Evidence | `E1 transcript` | Timestamped note or watch report says it |
| Evidence | `E2 visual/OCR` | On-screen frame text or user documentation |
| Evidence | `E3 local inventory` | User supplied installed files, nodes, or Manager screenshot |
| Evidence | `E4 user-run verified` | User reports a successful run with enough detail to check it |
| Validation | `V0 not checked` | The workflow could not be parsed or a required check failed |
| Validation | `V1 syntax/schema` | The file parses and has no structural errors |
| Validation | `V2 local node definitions` | Parsed and checked against a supplied `/object_info` snapshot |
| Validation | `V3 server response` | Parsed with supplied `/object_info`; a user-supplied server response has `prompt_id` and no errors |
| Execution | `X0 not executed` | No user run report |
| Execution | `X1 successful execution` | User reports the graph ran without errors |
| Execution | `X2 quality confirmed` | User reports the expected output and confirms quality |

## Required status line

```text
Evidence status: E0 | E1 | E2 | E3 | E4
Validation status: V0 | V1 | V2 | V3
Execution status: X0 | X1 | X2
Owner of run: user
Skill may promote: no, until E4 and X2 with V2 or V3
```

Keep the older overall line when producing a plan:

```text
Verification status: proposed | preflight-passed | E4 user-run verified
```

## Validation report

Run:

```bash
python3 validators/graph_validator.py \
  --workflow path/to/workflow.json \
  --object-info path/to/object_info.json \
  --server-response path/to/server_response.json \
  --model-compat knowledge/model_compatibility.json \
  --json --out path/to/validation_report.json
```

Omit `--object-info` when no local node definitions were supplied; the report then stays at `V1` or lower. Omit `--server-response` unless the user supplied an actual ComfyUI response. The validator must not submit prompts.

`V3` requires all of:

- a supplied `object_info` snapshot from `object_info_usage.md`
- a supplied response that is a JSON object
- no `error` and no `node_errors`
- a non-empty `prompt_id`

A server response with `prompt_id` is not `X1`; only a user run report can set `X1` or `X2`.

## Interpretation rules

- `pass`: the check found no problem.
- `warn`: a non-blocking caveat must be shown with the plan.
- `skip`: no evidence was supplied for that check; never imply it passed.
- `fail`: a hard error blocks the structural pass.
- Unreachable nodes are warnings, not proof of failure, because they may be intentional.
- Widget values in UI workflows are positional; type warnings there are caveats, not hard errors, unless the file is API format.
- Unknown node types are hard errors only when `/object_info` was supplied. Without it, the skill cannot know the node exists.

## Promotion gate

Promote to `default` only when all are true:

- Evidence is `E4`.
- Validation is `V2` or `V3`.
- Execution is `X2`.
- The user confirmed output quality.
- The exact model files, settings, and node versions from that run are recorded.

Otherwise keep the item as a documented variant with its status line attached.

## Related references

- `workflow_format.md` — detect and parse UI or API workflow JSON before validation.
- `object_info_usage.md` — save, inspect, and supply node definitions for `V2`.
- `structured_spec.md` — record fields, gates, and manifest checks in machine-readable form.
- `verification_contract.md` — end every plan with the status lines and user run request.
