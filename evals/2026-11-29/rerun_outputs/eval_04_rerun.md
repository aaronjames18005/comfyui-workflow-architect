**Intake summary**
- Goal/output: Diagnose `prompt execution failed` / `value not in list` after installing a new model; keep the existing workflow unless a fix requires otherwise.
- Environment: Easy Installer (user-stated). ComfyUI version, OS, GPU/VRAM: not stated in evidence (Ep01 was tested on Windows with Nvidia GPU [04:46]–[05:04], snapshot only).
- Installed inventory: not supplied; models and node packs are not confirmed installed.
- Source assets: not applicable. Workflow JSON: not supplied.
- New evidence: console text `value not in list`. Run result: failed; no successful run reported.
- Constraints: Easy Installer; do not build a new workflow unless required.
- Mode: D — run result supplied; status stays `proposed`.

**Selected workflow**
No new workflow selected; the user's existing workflow is retained. Troubleshooting cites Ep01 (error meaning, R refresh) and Ep10 (displayed model versus auto-download variant), both E1 transcript.

**Why this fits**
- The console text matches Ep01's documented error example: "prompt execution failed" / "value not in the list" means a specific value, object or file not found — checkpoint name/model not downloaded or wrong folder [21:53]–[22:15].
- Easy Installer is named, so the install/troubleshooting route applies.
- A model added after ComfyUI was opened is not seen until refresh: press R [25:06]–[25:16].
- Ep10 documents `value not in list` when a model is shown in the workflow but only the auto-download version exists [03:36]–[05:20], and that rerunning still errors until node definitions are refreshed with R and the downloaded model is selected [06:11]–[06:40].

**Models and files**
- Exact model filename: not stated by the user; not confirmed installed. Check the value named in the error against the actual downloaded filename and the exact folder the loading node expects (Ep01 [21:53]–[22:15], [22:56]–[23:27]).
- Ep10 example, E1 transcript only: "Fish S2 Pro FP8" is displayed as the default but the dropdown initially finds only "Fish S2 Pro FP8 with auto download" ([03:39]–[03:55], [05:07]–[05:20]); the auto-download selection downloads 11 files into the S2 Pro FP8 folder ([03:55]–[04:02], [05:20]–[05:35]); "Fish S2 Pro FP8 without auto download" is selected after refreshing ([06:21]–[06:40]). Do not assume the user's model is this model.
- Licence: for the Ep10 model family, research/non-commercial, commercial use likely requires a license [00:21]–[00:45]; licence for the user's model is not stated in evidence.

**Steps**
1. Read the exact value named in the error and the affected node's dropdown; per Ep01, `value not in list` means that value, object or file was not found — checkpoint name/model not downloaded or wrong folder [21:53]–[22:15].
2. Confirm the model file finished downloading; wait for large downloads before refreshing (Ep01 [205:55]–[205:59], [214:49]–[214:56]).
3. Verify the file is in the exact folder ComfyUI expects for this install, and that the workflow's model name matches the filename and the loading node (Ep01 [21:53]–[22:15], [22:56]–[23:27]).
4. If the model was added while ComfyUI was open, press R to refresh node definitions [25:06]–[25:16]; refresh with R after placing the model (Ep01 note).
5. Reselect the now-listed model in the dropdown and rerun; a rerun with the stale selection still errors until the downloaded model is selected (Ep10 [06:11]–[06:40]).
6. If the dropdown shows a name that is not actually present, select the auto-download variant first, let it download, refresh with R, then select the non-auto-download model (Ep10 [03:36]–[06:40]).
7. If nodes are missing or an outdated installer is the cause, update via Easy Installer / ComfyUI Manager rather than changing the workflow (Ep13 and Ep23 install entries; Ep10 [00:52]–[01:34]).

**Verification contract**
```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```
Preflight checks from provided evidence:
- Required checkpoint, VAE, CLIP, LoRA, and upscale files exist with exact filenames: unknown from provided evidence.
- Files are in the folders ComfyUI expects for this install: unknown from provided evidence.
- Required custom nodes are installed and enabled: unknown from provided evidence.
- ComfyUI version supports the node/model family, or the version is explicitly unknown: unknown from provided evidence.
- VRAM and OS constraints are compatible with the chosen model size: unknown from provided evidence.
- Paid or external API nodes are labelled and not treated as free/local: unknown from provided evidence.

Smallest run report needed:
```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

**Warnings and fallbacks**
- Workflows do not include models; JSON cannot include images or large files [22:18]–[22:32].
- Easy Installer may look/behave differently on ComfyUI Desktop or Cloud [06:47]–[06:54]; do not run the installer as administrator, double-click instead [09:01]–[09:08], [11:16].
- Skipping installation steps can cause problems (Ep10 [00:45]–[00:52]); first run is slow due to auto-download [02:31]–[02:38].
- If a restart is needed for workflow loading, close the command window and browser tab and restart ComfyUI; if that does not work, update ComfyUI (Ep10 [01:56]–[02:29]).
- Fallback if this model remains unavailable: keep the existing workflow and prior model configuration as the default; a new model stays a documented variant until `E4 user-run verified`.

**User action request**
Report the exact error text, the node label/dropdown involved, and the model filename plus folder you placed it in; that is the smallest set that moves this from `proposed`.

FILES_READ: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, references/troubleshooting.md, notes/ep01.md, notes/ep10.md, references/verification_contract.md
ROUTE: Install or troubleshooting

## Eval metadata
Trigger decision: fire
Refs loaded: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, references/troubleshooting.md, notes/ep01.md, notes/ep10.md, references/verification_contract.md
Run-without-edits self-assessment: complete
Note: The answer was produced from the skill route references only; no workflow was built and no files were read from the eval directory.
