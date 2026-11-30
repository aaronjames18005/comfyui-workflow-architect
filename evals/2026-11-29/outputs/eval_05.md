# ComfyUI install/update plan: Easy Installer + Pixel Roma nodes

## Intake summary

- Goal/output: update Easy Installer and add the Pixel Roma custom nodes; output is an install/update and preflight checklist only.
- User-provided fields:
  - Goal and output: provided.
  - Environment: not stated (ComfyUI version, install type, OS, GPU/VRAM all unknown).
  - Installed inventory: not supplied.
  - Source assets: none supplied.
  - Workflow JSON: none supplied.
  - New evidence: none supplied beyond the installed skill notes.
  - Run result: none supplied.
  - Constraints: keep the answer to install and preflight, not a new workflow.
- Assumptions: use the documented Easy Installer route first, with ComfyUI Manager and manual `git clone` as fallbacks.
- Mode: Mode A — goal only.

## Selected workflow

- No workflow selected: the request is install/update and preflight only.
- Install-intent evidence used: Ep13 Easy Installer update and ComfyUI desktop tooling, Ep14 ownership/update guidance, Ep16 Pixel Roma node install/update, Ep23 Easy Installer/ComfyUI/version check.
- Evidence tier: `E1 transcript` notes, snapshot `2026-11-29`.

## Why this fits

- “Update Easy Installer” matches the Ep13/Ep16/Ep23 install rows: update Easy Installer first, restart, then update ComfyUI with a separate bat file or the update button [E1, Ep13 00:12–00:51; E1, Ep16 00:13–00:20; E1, Ep23 00:15–00:47].
- “Add the Pixel Roma custom nodes mentioned in your notes” matches the Ep16 row for updating/installing Pixel Roma nodes, with ComfyUI Manager and manual GitHub install routes [E1, Ep16 00:13–01:21].
- “Exact files, folders, and checks” matches the node index and Ep23 version-check guidance: named bat files, custom nodes folder, add-ons folder, workflow folder, and `version check Pixel Roma node` [E1, Ep23 01:40–03:45; E1-derived index].
- The “no new workflow” constraint excludes graph wiring, generation settings, prompts, JSON patches, and model selection.

## Graph wiring table

Not applicable — no workflow graph, node connections, or settings were requested.

## Models and files

Availability for every item below is `not confirmed installed`; the user supplied no inventory. Licence terms are `not stated in evidence` unless noted.

| Exact name | Role | Folder / route | Evidence |
|---|---|---|---|
| `Easy Installer update bat file` / `update easy install` (as transcribed) | Updates Easy Installer and gets the latest Pixel Roma nodes. | From the `ComfyUI` folder; exact `.bat` filename not stated in evidence. | [E1, Ep16 00:13–00:20; E1, Ep23 00:15–00:47; E1-derived node index] |
| `dot bat file from the ComfyUI folder` | Fallback for updating Easy Installer when the update button is not visible. | `ComfyUI` folder; exact filename not stated in evidence. | [E1-derived node index] |
| `start ComfyUI bat file` | Restarts ComfyUI after updating. | Exact folder/filename not stated in evidence. | [E1, Ep13 00:12–00:51] |
| `ComfyUI easy desktop shortcut` | Alternate restart route after updating. | Desktop shortcut. | [E1, Ep13 00:12–00:51] |
| `ComfyUI update bat file` | Updates ComfyUI so new models are recognized. | Separate bat file from the Easy Installer update; exact filename not stated in evidence. | [E1, Ep23 00:15–00:47; E1-derived node index] |
| ComfyUI update button | Updates ComfyUI after Easy Installer restart. | ComfyUI UI. | [E1, Ep13 00:12–00:51] |
| `ComfyUI Manager` custom nodes manager | Install/update route for the node pack. | ComfyUI UI. | [E1, Ep13 01:47–02:22; E1, Ep16 00:20–01:04] |
| `Pixel Roma (as transcribed)` / `Pic Saroma (as transcribed)` | Manager search labels for the Pixel Roma nodes. | Search in ComfyUI Manager custom nodes manager. | [E1, Ep13 01:47–02:22] |
| GitHub link in the node title | Source for screenshots/descriptions and manual install instructions. | Opened from the Manager node title; exact repository URL not stated in evidence. | [E1, Ep13 01:47–02:22] |
| `custom nodes folder` | Manual `git clone` destination and `git pull` location for the Pixel Roma/Pixaroma node folder. | Exact full path not stated in evidence. | [E1, Ep16 01:06–01:15; E1, Ep23 03:08–03:45; E1-derived node index] |
| `git pull` | Manual update of Pixaroma nodes from the custom-nodes folder / Comfy UI Pixaroma folder. | Run inside the Pixaroma node folder. | [E1-derived node index] |
| `R` | Refreshes node definitions after install or manual folder changes. | Keyboard shortcut in ComfyUI. | [E1, Ep16 01:21–01:48; E1, Ep23 19:02–24:11] |
| `Ctrl+Shift+R` | Clears cached JavaScript after node updates. | Browser cache refresh. | [E1, Ep23 03:08–03:45; E1-derived node index] |
| `version check Pixel Roma node` | Preflight node for ComfyUI/front-end versions; Pixel Roma nodes should be version `1.4` or newer. | Add/use in ComfyUI for the version check. | [E1, Ep23 01:40–02:20] |
| `add-ons folder` | Optional Sage Attention install with ready-made start bat files and Easy Installer launcher entries. | `add-ons folder`; not required for the requested Pixel Roma install. | [E1, Ep23 00:50–01:40] |
| `ComfyUI/user/default/workflows` / `user/default/workflows` | Optional destination for downloaded episode workflows, which supports subfolders. | Exact folder path; only needed if episode workflows are also downloaded. | [E1, Ep09 00:41–01:10; E1, Ep23 02:20–03:08; E1-derived node index] |
| `pixelroma.com` hub | Source named for workflows, help, and episode links. | Web hub; not a local file. | [E1, Ep23 02:20–03:08] |

## Settings

- No sampler, steps, CFG, scheduler, dimensions, frames, denoise, seed, or batch settings are selected; they are not applicable to this install/preflight request.
- Version target from evidence: Pixel Roma nodes should be version `1.4` or newer [E1, Ep23 01:40–02:20].
- Environment constraints: unknown from provided evidence.

## Prompts

Not applicable — no prompt or generation workflow was requested.

## Steps

1. Close ComfyUI before updating [E1, Ep01 99:04–99:12].
2. Run the `Easy Installer update bat file` / `update easy install` (as transcribed) from the `ComfyUI` folder to update Easy Installer and get the latest Pixel Roma nodes; the exact `.bat` filename is not stated in evidence [E1, Ep16 00:13–00:20; E1, Ep23 00:15–00:47]. If the update button is not visible, use the `dot bat file from the ComfyUI folder` [E1-derived node index]. Updating Easy Installer can take about a minute [E1, Ep05 00:30–00:34].
3. Restart ComfyUI through the `ComfyUI easy desktop shortcut` or the `start ComfyUI` bat file [E1, Ep13 00:12–00:51]. If it does not reopen, manually start it again with the desktop shortcut or bat file [E1, Ep13 00:51].
4. Update ComfyUI next with its separate `ComfyUI update bat file` so new models are recognized, or use the ComfyUI update button [E1, Ep23 00:15–00:47; E1, Ep13 00:12–00:51].
5. Confirm the node pack is present:
   - Preferred route: the Easy Installer update should already bring the latest Pixel Roma nodes [E1, Ep16 00:13–00:20; E1, Ep23 00:15–00:47].
   - Manager route: open `ComfyUI Manager` → custom nodes manager, search `Pixel Roma (as transcribed)` / `Pic Saroma (as transcribed)`, and use the node title’s GitHub link for screenshots/descriptions [E1, Ep13 01:47–02:22]. In a different ComfyUI version, update from Manager or switch to older versions if needed [E1, Ep16 00:20–01:04].
6. If Manager fails, install manually from GitHub with `git clone` into the `custom nodes folder`, especially when the node is too new for Manager [E1, Ep16 01:06–01:15]. For later manual updates, use `git pull` from inside the Pixaroma node folder / custom-nodes folder [E1-derived node index].
7. Restart ComfyUI after install/uninstall; a browser reconnect is normal [E1, Ep01 109:43–110:03].
8. Press `R` to refresh node definitions after manual folder changes [E1, Ep16 01:21–01:48]. If node JavaScript is stale, clear the browser cache with `Ctrl+Shift+R` [E1, Ep23 03:08–03:45].
9. Run preflight: use the `version check Pixel Roma node` to check ComfyUI and front-end versions; treat Pixel Roma nodes below `1.4` as not meeting the recorded target [E1, Ep23 01:40–02:20].
10. Optional only if episode workflows will also be loaded: download from `pixelroma.com`, GitHub, or Discord, then place workflow folders in `ComfyUI/user/default/workflows` / `user/default/workflows`, which supports subfolders; refresh ComfyUI after manual folder changes [E1, Ep23 02:20–03:08; E1, Ep09 00:41–01:10; E1, Ep01 90:58–91:10].

## Verification contract

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks:

- `Easy Installer update bat file` / `update easy install` (as transcribed) exists in the `ComfyUI` folder with an exact filename/path: unknown from provided evidence.
- `start ComfyUI bat file` and `ComfyUI update bat file` exist with exact filenames/paths: unknown from provided evidence.
- `Pixel Roma (as transcribed)` / `Pic Saroma (as transcribed)` node pack is installed and enabled: unknown from provided evidence.
- Exact full path of the `custom nodes folder`: unknown from provided evidence.
- ComfyUI and front-end versions support the node pack; target is Pixel Roma nodes `1.4` or newer via `version check Pixel Roma node`: unknown from provided evidence.
- OS, GPU, and VRAM constraints: unknown from provided evidence.
- Required checkpoint, VAE, CLIP, LoRA, and upscale files: not part of this install/preflight request; unknown from provided evidence.
- Paid or external API nodes: not applicable to this request; none named.
- Optional workflow folder `ComfyUI/user/default/workflows` / `user/default/workflows`: unknown from provided evidence.

Smallest run report needed later to move beyond `proposed`:

```text
Workflow JSON or node labels used:
Model files selected:
Prompt:
Settings changed from the plan:
Output path or screenshot:
Error text, if any:
```

## Warnings and fallbacks

- Always close ComfyUI before updating; avoid updating right before an important project because updates can break workflows [E1, Ep01 99:04–99:56].
- Custom nodes can break after updates because ComfyUI internals, APIs, or dependencies change; check the command window after startup for custom node import errors [E1, Ep01 101:14–102:08].
- If a Manager install fails, use the manual install method; if the node fails to install correctly, delete the folder and reinstall [E1, Ep13 00:51–02:22; E1, Ep01 115:02–115:08].
- Manager updates do not account for custom-node dependencies; bat files do [E1, Ep01 104:47–105:01].
- Downgrading can restore compatibility but may lose newer features/nodes; other ComfyUI versions may require manual commands [E1, Ep01 103:08–104:35].
- Keep custom nodes minimal; conflicts usually matter only when both conflicting nodes are used in the same workflow [E1, Ep01 106:06–107:25].
- Read custom-node GitHub information before installing; some nodes require system components or have security issues [E1, Ep01 107:36–109:29].
- Distinguish ComfyUI core, Easy Installer/Desktop Easy, and Pixel Roma nodes; post issues to the correct GitHub repository, discussions, or issues tab [E1, Ep14 00:15–01:24; E1, Ep14 02:28–05:14; E1, Ep14 05:44–06:12].
- Sage Attention is optional and comes from the `add-ons folder`; it is not required for the requested Pixel Roma node install [E1, Ep23 00:50–01:40].

## User action request

- No missing fact blocks the install checklist above.
- To move preflight from `proposed` toward `preflight-passed`, supply: (1) ComfyUI version and install type, (2) OS/GPU/VRAM, (3) node-pack list or Manager screenshot, and (4) exact `.bat` filenames/paths from the `ComfyUI` folder.

## Workflow JSON patches

Not applicable — no workflow JSON was supplied or requested.

## Eval metadata

Trigger decision: fire
Refs loaded: module_router.md, intake_contract.md, fast_lookup.md, evidence_status.md, verification_contract.md, ep13.md, ep14.md, ep16.md, ep23.md, ep09.md, node_registry.md, troubleshooting.md
Run-without-edits self-assessment: complete
Notes: Scope-limited to install/update/preflight; no graph, no ComfyUI run, no E4 claim.
