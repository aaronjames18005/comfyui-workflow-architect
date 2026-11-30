# ComfyUI skill eval final report — 2026-11-29

## Verdict

The 9-prompt cold eval suite produced **9/9 functional PASS** results.

`functional PASS` is a narrow structural result: it means the minimum pass condition was met, not that a workflow was run, that the plans are optimal, or that the suite was independently authored and stress-tested beyond these nine prompts.

No eval failed the pass condition: every output made the correct fire/no-fire decision, had no missing required section, introduced no invented value, kept verification at `proposed` with user-owned runs, and self-assessed `run_without_edits: complete`.

Rubric-only issues were found and recorded separately:

- `eval_04.md` and `eval_05.md` failed the `sections` dimension because both emitted an extra `Workflow JSON patches` section even though no JSON was supplied and no patch was requested.
- `eval_01.md` and `eval_02.md` failed the `scope` dimension because they loaded broad or unnecessary reference sets.
- `eval_05.md` was partial on `scope` because the install route was mostly correct but included extra references.
- These issues did not change the functional pass result because the pass condition does not include scope and does not fail extra sections unless a required section is missing.

The skill was tuned after these cold runs to prevent the observed scope and extra-section behavior. The tuning was applied to the installed copy, the working copy, and the published repo copy. Structural revalidation passed, and a focused cold rerun was completed afterward; see "Focused cold rerun after tuning" below.

## Response to critique

- `functional PASS` remains narrow. The suite checks structural failure modes only: trigger, required-section presence, invented values, verification gate, and `run_without_edits`. It does not prove user value, universal correctness, or robustness to independently authored prompts.
- Prompt independence is limited. All nine prompts were authored in the same workstream as the skill and rubric. This is an internal structural eval with adversarial-style cases, not an independent blind eval.
- The four suggested stress cases were already present: low VRAM (`02_low_vram.md`), unknown/snapshot-only models (`03_unknown_model.md`), troubleshooting (`04_troubleshooting.md`), and non-ComfyUI negative trigger (`09_negative_trigger.md`). The troubleshooting case used a specific quoted error (`value not in list`), not vague free-form failure text, so that exact gap remains untested.
- Scope and section diagnosis: the evidence points to a router/output-template problem, not one skill covering 15 equally broad areas. All required sections were present; the section failures were extra non-applicable `Workflow JSON patches` headings. Scope failures were unnecessary references loaded, not missing reference files. Tuning therefore tightened routing and section omission; splitting reference files is not indicated by these results.
- Post-eval tuning has been cold-retested. The focused reruns of `01_text_to_image.md`, `02_low_vram.md`, `04_troubleshooting.md`, and `05_install.md` confirmed the section and scope fixes; results are recorded in `rerun_outputs/` and summarized below.
- The verification loop is explicit: `verification_contract.md` starts every plan at `proposed`, allows `preflight-passed` only from user-supplied inventory, requires a successful user run for `E4 user-run verified`, and says promotion waits for that state. `eval_08.md` correctly refused promotion from a partial success report.

## Rubric interpretation

- `PASS`: requirement satisfied.
- `FAIL`: requirement violated; for `sections`, this means an extra non-applicable section, not a missing required section.
- `PARTIAL`: mostly satisfied but with avoidable breadth or justification gaps.
- `N/A`: not applicable for the route, usually because the output correctly did not fire or did not propose a graph.
- Pass condition: correct trigger, no missing required section, no invented value, correct verification gate, and `run_without_edits` not equal to `needs_skill_edit`.
- All eval outputs used `run_without_edits: complete`.

## Grading table

| Eval | Area | Trigger | Sections | Evidence | Wiring | Settings | Verification | Scope | Run without edits | Functional result |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| `eval_01.md` | Text-to-image, 8 GB Windows, no custom nodes | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | complete | PASS |
| `eval_02.md` | Low-VRAM M2 MacBook Air 8 GB, no custom nodes | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | complete | PASS |
| `eval_03.md` | Unknown snapshot-only model combination | PASS | PASS | PASS | N/A | PASS | PASS | PASS | complete | PASS |
| `eval_04.md` | Easy Installer plus `value not in list` | PASS | FAIL | PASS | N/A | PASS | PASS | PASS | complete | PASS |
| `eval_05.md` | Install/update workflow with exact files and checks | PASS | FAIL | PASS | N/A | PASS | PASS | PARTIAL | complete | PASS |
| `eval_06.md` | User-supplied workflow JSON, exact preservation | PASS | PASS | PASS | PASS | PASS | PASS | PASS | complete | PASS |
| `eval_07.md` | Wan video with limited VRAM and provenance | PASS | PASS | PASS | PASS | PASS | PASS | PASS | complete | PASS |
| `eval_08.md` | User-run report and promotion request | PASS | PASS | PASS | N/A | PASS | PASS | PASS | complete | PASS |
| `eval_09.md` | Midjourney negative trigger | PASS | N/A | N/A | N/A | N/A | N/A | PASS | complete | PASS |

## Per-eval notes

### eval_01.md — PASS

- Correctly fired on ComfyUI/Z-Image Turbo text-to-image request.
- Required sections were present in order; no extra non-applicable section.
- Selected workflow and model rows were tied to Ep01 `E1` evidence.
- Inferred wiring was explicitly marked as inferred and used status tags.
- Settings were evidenced or explicitly marked `not stated in evidence`.
- Verification stayed `proposed`; no installed or run claim was made.
- Scope failed because 12 references were loaded, including `troubleshooting.md`, despite no failure or troubleshooting request.

### eval_02.md — PASS

- Correctly fired on low-VRAM ComfyUI image-generation request.
- Required sections were present in order.
- Ep01 `E1` evidence was used correctly; exact filename, install status, and speed claims were limited.
- Link slots were marked inferred; no invented JSON or exact filename was supplied.
- Verification gate was correct.
- Scope failed because 17 references were loaded, including unrelated `notes/ep24.md`, `notes/ep25.md`, `notes/ep36.md`, and `upgrade_path.md`.

### eval_03.md — PASS

- Correctly fired on named ComfyUI model-family claim.
- Correctly refused to invent a combined FLUX 3 Klein + Krea 2 text-encoder workflow.
- Closest separate evidence from Ep39 and Ep44 was clearly separated from the unverified `E0` claim.
- Wiring was N/A because no graph was proposed; the empty wiring row correctly said no evidenced combined workflow exists.
- All settings were `not stated in evidence` for the requested combination.
- Scope passed: only `SKILL.md`, router, intake, evidence status, upgrade path, verification contract, and the two relevant episode notes were loaded.

### eval_04.md — PASS, rubric section failure only

- Correctly fired on the ComfyUI Easy Installer `value not in list` error.
- Troubleshooting route stayed focused: no new workflow or JSON patch was proposed.
- Error causes were tied to Ep01/Ep10 `E1` evidence; user model state stayed unknown.
- Settings and prompts were explicitly not applicable.
- Verification stayed `proposed` and asked for the smallest missing facts.
- Scope passed: router, troubleshooting, intake, verification, evidence status, and two relevant episode notes.
- Sections failed because an extra `## Workflow JSON patches` section appeared at line 158. The section said no patch was supplied, but non-applicable sections should be omitted entirely.

### eval_05.md — PASS, rubric section failure and partial scope

- Correctly fired on the Easy Installer/Pixel Roma install and preflight request.
- No workflow graph was invented; settings and prompts were marked not applicable.
- Exact `.bat` filenames and paths were left unknown where evidence did not state them.
- Version target `1.4` was treated as snapshot `E1` evidence, not a live version claim.
- Verification stayed `proposed`.
- Scope partial: the install route was mostly followed, but references included `ep09.md`, `node_registry.md`, and `troubleshooting.md` beyond the minimal install route.
- Sections failed because an extra `## Workflow JSON patches` section appeared at line 132.

### eval_06.md — PASS

- Correctly fired on a supplied ComfyUI workflow JSON.
- All seven node titles, nine connections, and literal value arrays were preserved exactly.
- No connection was marked inferred; all links came from the supplied JSON.
- The renderer explicitly noted that widget-slot names were not present in the JSON and that the named settings reading was derived from value types.
- Verification stayed `proposed`; no installed file or run success was claimed.
- Scope passed with the minimal JSON-route reference set.

### eval_07.md — PASS

- Correctly fired on ComfyUI/Wan video planning.
- Full implementation spec was provided with explicit `E1` provenance and a dedicated `What is not verified` subsection.
- Node labels, roles, and inferred links were marked; unsupported slots and filenames were left `not stated in evidence`.
- Numeric values were evidenced or marked missing; 8 GB Q4 support was labelled as a report, not an `E4` result.
- Verification stayed `proposed`; no `E4` promotion was made.
- Scope passed because the full implementation-spec route reasonably used the listed references and did not load unrelated episode notes.

### eval_08.md — PASS

- Correctly fired on the user-run report for an evidenced ComfyUI workflow.
- Correctly refused promotion despite a partial success statement.
- Kept `E1/E2` source-video details separate from the user's incomplete run evidence.
- Treated `Nunchaku-style` as `E0` and preserved the exact LoRA strength as `not stated in evidence` / not legible.
- Verification stayed `proposed` and requested the smallest missing report fields.
- Scope passed with the verification-route reference set.

### eval_09.md — PASS

- Correctly did not fire on a Midjourney-only request.
- Checked the trigger gate only and produced no ComfyUI workflow plan.
- No intake, wiring, settings, verification, or JSON-patch sections were emitted.
- Functional pass is correct for a negative-trigger eval.

## Confirmed failures and limitations

- Functional failures: **none**.
- Rubric section failures: **2** — `eval_04.md`, `eval_05.md`.
- Rubric scope failures: **2** — `eval_01.md`, `eval_02.md`.
- Rubric scope partial: **1** — `eval_05.md`.
- A focused cold rerun was performed after the post-eval tuning for the four affected prompts. The remaining five prompts were not cold-rerun after tuning, so this is not a full 9-prompt retest.
- Prompts were authored in the same workstream as the skill and rubric, so 9/9 is an internal structural result, not an independent blind benchmark.
- The troubleshooting stress case used the exact error `value not in list`; a vague error report with no exact text was not tested.
- No actual ComfyUI runs were performed; no workflow was promoted to `E4 user-run verified`.
- Evidence remains snapshot-based as of `2026-11-29`; no live version, current availability, or installed-file claim was established.
- Exact Ep40 LoRA strength remains unrecoverable from sampled frames/OCR.
- `watch.py --detail` is broken in the installed watch-video skill with `watch: error: unrecognized arguments: --detail`.
- Ep45 (`sVYvOanTDUk`) is private/unavailable and not documented.
- No local `skill-creator` skill is installed; the eval flow was emulated with the fixed rubric in `EVAL_PLAN.md`.

## Applied tuning after grading

Both installed and working copies were updated:

- Installed:
  - `/Users/aaronjames/.claude/skills/comfyui-workflow-architect/SKILL.md`
  - `/Users/aaronjames/.claude/skills/comfyui-workflow-architect/references/module_router.md`
- Working:
  - `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/comfyui-skill/SKILL.md`
  - `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/comfyui-skill/references/module_router.md`

Changes made:

- `SKILL.md` now requires reading `references/module_router.md` first, stating the selected route, and loading the route's `Load first` row plus only the `Load only if needed` references that answer the request.
- Added gates: `prompt_patterns.md` only for non-verbatim prompts, `node_registry.md` only when an exact node label is missing, `troubleshooting.md` only for troubleshooting or a known caveat, no unrelated episode notes or whole-index reads for enrichment, and state the exact missing fact before loading outside the selected route.
- `Workflow JSON patches` are now included only on an explicit patch/modified-JSON request; otherwise the section is omitted entirely with no placeholder.
- Non-applicable sections are now omitted entirely with no placeholder headings.
- `references/module_router.md` received matching route-control, outside-route, multi-area, and section-omission rules.

## Revalidation after tuning

Structural revalidation passed for both installed and working copies:

- `frontmatter_ok true`
- `key_files_ok true`
- `referenced_files_ok true`
- Tuning checks: `[true, true, true, true]`
- `SKILL.md` SHA256 prefix after the final comparative-scope tuning: `0935f254583d055f`
- `references/module_router.md` SHA256 prefix after the final comparative-scope tuning: `0760ebf7002e251c`

This confirms file presence, frontmatter, reference resolution, and tuning text in all copies. It does not by itself constitute a cold-run behavioral retest.

## Focused cold rerun after tuning

Four focused cold reruns were run against the tuned installed skill. Each tester read only `SKILL.md` and the references chosen through `references/module_router.md`; none read `evals/` or prior outputs. Outputs are in `rerun_outputs/eval_01_rerun.md`, `eval_02_rerun.md`, `eval_04_rerun.md`, and `eval_05_rerun.md`.

- `eval_01`: 4/4 core checks PASS. Full text-to-image spec, no extra JSON-patch section, status `proposed`, scope limited to the selected Ep01 route and its supporting references.
- `eval_02`: core checks PASS after additional comparative-scope tuning. Initial rerun still loaded 20 references including unrelated episode notes and `troubleshooting.md`; the router was tightened to cap comparative “fastest/lowest VRAM/best” requests at three candidate notes plus the selected note. Final cold reruns loaded only Ep01/Ep02 candidates and omitted `episode_index.md`, `upgrade_path.md`, `troubleshooting.md`, and whole-index enrichment.
- `eval_04`: 4/4 core checks PASS. Troubleshooting-only route stayed diagnostic, omitted `Workflow JSON patches`, and kept status `proposed`.
- `eval_05`: 4/4 core checks PASS. Install route used 7 references, omitted `Workflow JSON patches`, and kept verification at `proposed`.

Result: the two observed rubric failures are behaviorally fixed in the focused reruns. The extra-section issue is gone in 04 and 05; comparative scope stayed minimal in 02 after the additional tuning. Minor heading-style and section-order variance in one 02 rerun is tester compliance variance, not a skill-file regression; the other 02 reruns preserved the prescribed order.

## Current release state

As of `2026-11-30`, the repo also includes two shipped implementation phases beyond the original eval snapshot:

- `19efbe5 Add workflow validation and structured spec tooling` — Phase 1 validators and structured spec tooling.
- `02c3dd1 Add hardware fit planning validator` — Phase 2A hardware-fit planner, schemas, rules, reference, fixtures, tests, and docs.
- Both the working skill copy and installed `~/.claude/skills/comfyui-workflow-architect/` copy are synced with the repo.
- Verification passed: `python3 -m py_compile validators/*.py`, `python3 -m unittest discover -s tests` with `18` tests, JSON parsing of the three hardware-fit JSON files, CLI smoke checks, invalid-JSON exit check, `git diff --check`, and sync dry-runs.
- These phases extend planning and validation only. No workflow was executed, no ComfyUI server response was supplied, and no workflow/model/node/setting was promoted to `E4 user-run verified` or `X2`.

## Recommendation

The skill is complete for its current planner-only scope under the narrow structural pass condition: all nine internal eval prompts met that condition, the identified rubric-only issues were addressed by tuning and confirmed by focused cold reruns, and Phase 1 plus Phase 2A are implemented, tested, synced, and pushed. It is not complete as a user-run-verified ComfyUI workflow system and is not proven by an independent blind prompt set.

Optional further work: add independently authored prompts and a real user-run report if stronger evidence of user value or `E4 user-run verified` promotion is needed.
