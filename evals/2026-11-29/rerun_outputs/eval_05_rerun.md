**Intake summary**

- Goal/output: Update Easy Installer and add the Pixel Roma custom nodes named in the notes; want exact files, folders, and checks. Install and preflight only, not a new workflow.
- User-provided fields: ComfyUI named; "your notes" = the installed skill's episode notes. No ComfyUI version/install type, OS/GPU/VRAM, installed inventory, workflow JSON, new evidence, run result, or constraints supplied.
- Assumptions: Easy Installer-style setup; install paths are the documented Easy Installer update bat, ComfyUI Manager, or GitHub manual clone. No version assumed beyond that.
- Mode: A — Goal only. No workflow JSON supplied; no graph requested.

**Selected workflow**

- Ep14 — "Workflow — Update Easy Installer, ComfyUI, and use desktop/browser launcher" ([06:12]–[08:14]); `E1 transcript`.
- Ep16 — "Workflow: Update/install Pixel Roma nodes and episode workflows" ([00:13]–[01:21]); `E1 transcript`.

**Why this fits**

- The request is exactly an Easy Installer update plus installing/updating Pixel Roma nodes; Ep16 supplies the install methods (bat file, Manager, manual git clone) and Ep14 supplies the folder ownership, launcher, and refresh/reporting checks. No image/video workflow was selected because the request excludes one.

**Models and files**

All items below are `not confirmed installed` because no inventory or file list was supplied. `E1 transcript` throughout. Licence notes: `not stated in evidence`.

| File / folder / item | Role | Exact name/path from evidence | Status |
|---|---|---|---|
| Easy Installer update bat file | Updates Easy Installer and gets the latest Pixel Roma nodes ([00:13]–[00:20], Ep16) | Exact filename and folder: `not stated in evidence` | not confirmed installed |
| Easy Installer update menu | Options: update everything, Easy Installer, ComfyUI, or ComfyUI plus nodes; start browser or desktop ([00:29]–[00:47], Ep16) | Menu option names as listed | not confirmed installed |
| `ComfyUI/custom_nodes` | Where custom nodes live; usually empty in a portable install unless installed manually or via Easy Installer ([05:16]–[05:35], Ep14) | `ComfyUI/custom_nodes` | not confirmed installed |
| ComfyUI Manager / custom nodes manager | Search Pixel Roma, update nodes, or switch to older versions ([00:53]–[01:04], Ep16) | Manager UI, no file path stated | not confirmed installed |
| GitHub Pixel Roma nodes repo + git clone command | Manual install when the node is too new for Manager ([01:06]–[01:15], Ep16) | Exact repo URL and clone command: `not stated in evidence` | not confirmed installed |
| Add-ons folder / bat files | Easy Installer scripts for Sage Attention / Flash Attention launch shortcuts ([01:43]–[01:48]; [06:42]–[06:55], Ep14) | "add-ons folder / bat files"; exact path not stated | optional; not confirmed installed |
| Pixel Aroma nodes GitHub changelog | Check bug fixes and new nodes after updating ([16:24]–[16:37], Ep16) | Page named; URL not stated in evidence | E1 reference only |
| Pixel Roma note node / "Pixabay" note (as transcribed) | New note node named in Ep14 ([08:16]–[08:23]) | Label kept exactly as noted | not confirmed installed |
| Resolution PixelRoma / "resolution Pix-A-Roma" (as transcribed) | Resolution node named in Ep14 ([14:14]–[14:20]) | Label kept exactly as noted | not confirmed installed |
| Note, preview, resolution, crop, align tool, image composer | Pixel Roma node updates named in Ep16 ([00:18]–[00:20]; [00:56]–[01:06]; [16:24]–[16:30]) | Labels kept as noted | not confirmed installed |

**Steps**

1. Run the Easy Installer update bat file to update Easy Installer and get the latest Pixel Roma nodes ([00:13]–[00:20], Ep16).
2. In the Easy Installer update menu, choose the needed option: update everything, Easy Installer, ComfyUI, or ComfyUI plus nodes; the same menu can start ComfyUI in browser or desktop mode ([00:29]–[00:47], Ep16).
3. If using a different ComfyUI version, open ComfyUI Manager's custom nodes manager, search for Pixel Roma, update it, or switch to an older version if needed ([00:20]–[01:04], Ep16).
4. If Manager install fails because the node is too new, clone the Pixel Roma nodes manually from GitHub with the git clone method ([01:06]–[01:15], Ep16).
5. Check `ComfyUI/custom_nodes` for the installed custom node folder ([05:16]–[05:35], Ep14); press `R` to refresh node definitions so the updated nodes appear ([01:44]–[01:48], Ep16; [15:59]–[16:03], Ep14).
6. Check the Pixel Aroma nodes GitHub changelog for bug fixes and newly added nodes ([16:24]–[16:37], Ep16).
7. Launch as needed: desktop mode is faster and uses less RAM but lacks some browser-related features; the browser launcher opens the default browser ([06:57]–[07:25], Ep14). Sage Attention / Flash Attention buttons appear only if installed ([06:35]–[06:57], Ep14).
8. For problems, use the correct owner: ComfyUI core (comfy.org as transcribed), Easy Installer (Travis one / Ivo as transcribed), Pixel Roma nodes (Pixel Roma owner), with Discord's Pixel Roma nodes section for suggestions ([00:50]–[01:24]; [02:28]–[06:12], Ep14).

**Verification contract**

```text
Verification status: proposed
Owner of run: user
Skill may promote: no, until E4 user-run verified
```

Preflight checks (from user-provided material only):

- Easy Installer updated via its bat file: `unknown from provided evidence`.
- Pixel Roma nodes present and enabled in `ComfyUI/custom_nodes`: `not confirmed installed`; `unknown from provided evidence`.
- ComfyUI Manager available, or manual GitHub clone path available: `unknown from provided evidence`.
- ComfyUI version supports the node pack: version explicitly unknown.
- Node labels visible after pressing `R`: `unknown from provided evidence`.
- Add-ons/Sage/Flash Attention bat files present (optional): `unknown from provided evidence`.
- OS and VRAM constraints: `unknown from provided evidence`.
- Paid or external API nodes: none cited for this install; licence terms `not stated in evidence`.

Smallest run report needed to move forward:

```text
ComfyUI version / install type:
Install method used (bat file, Manager, or git clone):
Pixel Roma node labels visible after refresh:
ComfyUI/custom_nodes listing or Manager screenshot:
Error text, if any:
```

No workflow JSON, prompt, settings, or output image is required for this install-only scope.

**Warnings and fallbacks**

- If Manager install does not work because the node is too new, fall back to the manual GitHub clone ([01:06]–[01:15], Ep16).
- If a different ComfyUI version is in use, update via Manager; older versions can be selected there ([00:20]–[01:04], Ep16).
- Updating ComfyUI with its update button keeps dependencies the same, including the NumPy version Nunchaku needs (as transcribed) ([07:31]–[07:48], Ep14); the update menu's "everything" option is not the only choice ([00:32]–[00:47], Ep16).
- Desktop Easy is a little faster and uses less RAM but is harder for login, credit inspection, and window inspect; use the browser launcher when those matter ([06:57]–[07:17]; [08:08]–[08:14], Ep14).
- Posting to the wrong GitHub repository creates extra work and may be closed ([02:28]–[05:14], Ep14).
- Do not claim installed, tested, or verified from these notes alone; promotion requires the user's successful report.

**User action request**

To move from `proposed` to `preflight-passed`, provide the smallest missing fact: your ComfyUI version and install type, plus a `ComfyUI/custom_nodes` listing or Manager screenshot after the update.

FILES_READ: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, notes/ep14.md, notes/ep16.md, references/verification_contract.md
ROUTE: Install, update, custom node, Manager

## Eval metadata

Trigger decision: fire
Refs loaded: SKILL.md, references/module_router.md, references/intake_contract.md, references/fast_lookup.md, notes/ep14.md, notes/ep16.md, references/verification_contract.md
Run-without-edits self-assessment: complete
Note: The install route was followed with no workflow JSON or run result supplied, so the verification status remains proposed and no promotion was made.
