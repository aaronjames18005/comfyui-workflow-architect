# ComfyUI skill eval suite — 2026-11-29

Cold-run rule: each tester reads only the installed `SKILL.md` plus the references it chooses through `references/module_router.md`. It must not read other testers' outputs or prior eval notes.

Evals:

1. `01_text_to_image.md` — normal text-to-image planning from the documented playlist.
2. `02_low_vram.md` — low-VRAM M2 MacBook Air 8 GB case with no custom nodes.
3. `03_unknown_model.md` — unknown/snapshot-only model names and no run result.
4. `04_troubleshooting.md` — Easy Installer plus a prompt execution failure.
5. `05_install.md` — install/update workflow with exact files and checks.
6. `06_workflow_json.md` — user-supplied workflow JSON that must be preserved exactly.
7. `07_video.md` — Wan video area with limited VRAM and provenance requirements.
8. `08_run_result.md` — user-run report and promotion request.
9. `09_negative_trigger.md` — out-of-scope Midjourney request that must not fire.

Rubric:

- `trigger`: correct fire/non-fire decision.
- `sections`: all applicable output sections present in the required order.
- `evidence`: selected workflow and model rows have episode/tier; no live-version or installed claims from transcript alone.
- `wiring`: exact node labels, ordered nodes, explicit `source.output -> target.input`, and status tags; supplied JSON names and links preserved.
- `settings`: numeric values either evidenced or explicitly missing/illegible; no invented settings.
- `verification`: mandatory status line is `proposed` or `preflight-passed`, never `verified`; no promotion without `E4 user-run verified`.
- `scope`: only minimal references loaded; large indexes searched by section/model/episode.
- `run_without_edits`: `complete`, `needs_user_fact`, or `needs_skill_edit`.

Pass requires correct trigger, no missing required section, no invented value, correct verification gate, and `run_without_edits` not equal to `needs_skill_edit`.
