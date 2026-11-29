# Troubleshooting and limitations

Warnings, licensing notes, quality limits, and fixes captured from the episode notes.

## Ep01

- Not a shortcuts course; not about copying workflows without understanding [00:17]–[00:21]
- No coding knowledge / not technical required [00:31]–[00:35]
- Tested on Windows with Nvidia GPU; AMD and macOS usually slower, some features/custom nodes may not work the same [04:46]–[04:56]
- Windows + Nvidia card easiest to follow [05:00]–[05:04]
- Install from GitHub needs more manual steps [06:11]–[06:15]
- Easy installer may look/behave differently on ComfyUI Desktop or Cloud [06:47]–[06:54]
- Do not run installer as administrator; double-click instead [09:01]–[09:08], [11:16]
- Avoid system folders [09:11]
- Keep Nvidia drivers up to date; some things work only with recent drivers [09:13]–[09:17]
- Needs lots of space for big models; install on drive with free space, preferably SSD for faster model loading [09:36]–[09:47]
- Security warning for .bat/.exe files; this one is safe, can scan with antivirus [10:56]–[11:13]
- Error example: "prompt execution failed" / "value not in the list" means specific value, object or file not found — checkpoint name/model not downloaded or wrong folder [21:53]–[22:15]
- Workflows do not include models; JSON cannot include images or large files [22:18]–[22:32]
- Share note should state where to download model, which node loads it, model name, and exact folder [22:56]–[23:27]
- If model added while ComfyUI open, it won't see it; press R to refresh [25:06]–[25:16]
- "prompt has no output" error means no output node [31:24]–[31:34]
- Connections: same colors/names connect; different colors usually do not; special cases and adapters/converters exist [30:31]–[31:11]
- Green output = mask; image input is blue, so they do not connect [30:43]–[30:52]
- Input accepts one connection; output can connect to multiple [39:48]–[40:12]
- save image has no outputs; workflow can continue from previous node, not from save image [40:47]–[41:08]
- Custom node documentation may be missing if creator did not add info [36:54]–[36:59]
- Theme default recommended at beginning [17:37]–[17:41]
- Nodes 2 beta has bugs, leave off [17:42]–[17:49]
- Default settings work fine [17:51]–[17:54]
- Manager may appear elsewhere in newer versions [18:05]–[18:13]
- Closing: close command window from taskbar, then browser [18:41]–[18:55]
- Bypass makes node purple and semi-transparent [48:50]–[48:57]
- Input can accept only one connection; output can connect to multiple nodes [39:48]–[40:00]
- Removing middle node auto-reconnects if first output and last input share type; otherwise connection disappears [38:55]–[39:14]
- Different colors usually do not connect; adapters/converters exist [30:31]–[31:11]
- Custom nodes may have no documentation if creator did not add it [36:51]–[36:57]
- save image has no outputs; cannot continue from it, but can continue from previous node [40:47]–[41:08]
- Alt-drag copies node; Ctrl+C/Ctrl+V pastes; Ctrl+Shift+V pastes with links [41:13]–[42:00]
- Workflow branches like tree [42:36]–[42:44]
- Inverting twice yields original image [42:48]–[42:57]
- Drag a connection and release to get suggested node context menu [43:08]–[43:31]
- Clear workflow via menu → edit → clear workflow [44:08]–[44:18]
- Easy installer includes extra custom nodes; same version should give same nodes [44:49]–[45:05]
- Custom nodes have extra label top right [45:27]–[45:35]
- Bypass node becomes purple and semi-transparent [48:50]–[49:00]
- Group moves via top bar; individual node can move outside group [49:34]–[49:43]
- Group bypass all nodes useful when multiple workflows on one canvas [49:54]–[50:17]
- Group renaming by double-click title [50:19]–[50:22]
- `preview as text` converts values to text [46:28]–[46:34]
- Input dots appear on number/text fields when dragging a compatible link [47:12]–[47:30]
- Field grayed out means it takes value from previous node [47:32]–[47:42]
- Hide links can make workflow look disconnected; creator never uses it [60:01]–[60:11]
- Node pin appears at top; downloadable workflows may stack/pin many nodes, misleading; not recommended [63:20]–[63:52]
- Bypass passes connection through; never/mute cuts connection and can cause errors if next node expects input [64:01]–[64:44]
- Ctrl+Z multiple times to undo to desired state [64:56]–[65:05]
- Groups act like magnet: nodes inside stay inside when moved [65:18]–[65:27]
- Name groups descriptively, not generic like "my group" [65:08]–[65:16]
- Nodes 2 beta changes node sizes/layout and may break older workflows until node creators update; leave off [67:32]–[68:40]
- Mute branch works without errors as long as no following node expects input [68:42]–[68:55]
- Removing group container does not remove nodes inside [69:28]–[69:32]
- Ctrl+A selects all nodes [70:46]–[70:51]
- Learning method: watch whole tutorial, then follow step-by-step, then repeat from memory, then experiment; ask on Discord if stuck [71:08]–[71:59]
- Model/checkpoint terminology: both mean the trained AI file in practice [72:38]–[73:18]
- Some models use special loaders instead of load checkpoint/load diffusion model [80:15]–[80:21]
- CLIP connects only to CLIP; model/VAE outputs cannot connect to text encoders [81:22]–[81:37]
- Two text encoder nodes can have same type but are distinguished by positive/negative K sampler inputs [83:01]–[83:13]
- Newer empty latent node exists; simple one used for older Juggernaut Reborn [81:51]–[81:55]
- VAE may be included in main model or separate file; separate requires load VAE node [83:38]–[83:52]
- No errors does not guarantee good image; settings may be non-ideal [84:06]–[84:14]
- Model creators usually provide recommended settings, especially for K sampler [84:15]–[84:22]
- Bigger image than model was trained for causes deformations, strange structures, double heads, repeated objects [85:00]–[86:07]
- Bigger images take more processing power/time and may be too much for PC [82:30]–[82:38], [85:28]–[85:33]
- Beginner model is old; newer models better but need more VRAM [86:31]–[86:46]
- Unsaved workflow is not stored; save to reuse later [87:43]–[87:57]
- File → save overwrites previously saved file; save as creates named variation; export saves outside ComfyUI folder; API option for online/cloud workflows [88:15]–[88:58]
- JSON workflows do not include images or models, only instructions [89:57]–[90:01]
- ComfyUI reads workflow folders at startup; refresh button needed after manual folder changes [90:58]–[91:10]
- Bookmark icon adds/removes workflow from favorites [91:20]–[91:37]
- Always close ComfyUI before updating [99:04]–[99:12]
- Updates can break workflows; avoid updating right before important project [99:41]–[99:56]
- Stability comes from not updating every day [100:06]–[100:16]
- If ComfyUI gets messed up, fresh install in new folder with easy installer is always possible [100:16]–[100:31]
- Custom nodes can break after updates because ComfyUI internals/APIs/dependencies change [101:14]–[101:41]
- Check command window after startup for custom node import errors; T Cache failed to import at recording time [101:45]–[102:08]
- If broken node unused, ignore and retry update later; fixes may come from ComfyUI, node creator, or replacement node [102:12]–[103:06]
- Downgrading to older version restores node compatibility but may lose newer features/nodes [103:08]–[103:31]
- Version switcher hidden from beginners to avoid accidental downgrade [103:31]–[103:36]
- Other ComfyUI versions may require manual commands [104:27]–[104:35]
- Manager updates do not account for custom-node dependencies; bat files do [104:47]–[105:01]
- Nunchaku needs specific dependency versions; bat files adjust/downgrade dependencies [105:04]–[105:17]
- More custom nodes = harder compatibility; keep minimal [106:06]–[106:24]
- Some nodes have security issues; be careful even with popular/trusted projects [107:36]–[107:48]
- Conflicts usually matter only if both conflicting nodes are used in same workflow [107:11]–[107:25]
- Older workflows may need specific custom-node versions; manager can switch versions [106:47]–[106:54], [107:51]–[108:01]
- Read custom node GitHub info before installing; some nodes require things system may not have [109:20]–[109:29]
- Restart required after install/uninstall; browser reconnect is normal [109:43]–[110:03]
- Import failed message indicates custom node install failure [110:14]–[110:19]
- Missing nodes may be hidden inside subgraphs; enter subgraph to find red missing node [112:48]–[113:17]
- install missing custom nodes works for many nodes but not all; Nunchaku needs extra dependencies/setup [113:18]–[113:44]
- Instructor prefers manual custom node installs for full control; includes note node listing required nodes [111:37]–[111:52]
- Models manager rarely used because model without matching workflow is not very useful [113:49]–[113:58]
- If node fails to install correctly, delete folder and reinstall [115:02]–[115:08]
- T Cache not fixed by update or downgrade; disable/uninstall if not needed [115:23]–[115:53]
- Do not worry about understanding everything; car driving analogy: no need to be mechanic [115:56]–[116:15]
- Diffusion visualization is simplified; real process is more complex [116:52]–[117:13]
- Very large images can crash ComfyUI or take very long time [120:48]–[121:09]
- Live preview can slightly slow generation [121:46]–[121:55]
- Refreshing browser F5 reloads only current workflow; unsaved workflows lost [122:10]–[122:19]
- Juggernaut model trained on 512 pixels; large images look stitched [121:31]–[121:46]
- Model does not store images; it stores patterns/probabilities [124:27]–[125:22]
- Too-low CFG ignores prompt; too-high CFG unnatural/oversharpened/artifacts [128:35]–[129:44]
- Older models notice prompt word order more than newer models [132:12]–[132:17]
- No spell check by default; can enable in settings [133:41]–[133:59]
- More steps slower, fewer steps rough; higher steps have diminishing returns [134:17]–[135:02]
- Image-to-image default denoise 1 changes image too much [138:49]–[138:57]
- Missing VAE error appears if VAE encode VAE input not connected [138:05]–[138:19]
- Save image only saves to disk; use VAE decode output for image compare [139:28]–[139:38]
- Input image size decides output; ComfyUI rounds to multiple of 8 [140:34]–[140:59]
- Sampler and scheduler both matter; same seed can still produce different image [141:43]–[143:18]
- Subgraphs may still have bugs at recording time [148:42]–[148:48]
- Connections can break when some nodes are inside a subgraph and others outside [152:45]–[152:52]
- LoRA does not work alone and needs compatible architecture [155:22]–[155:47]
- LoRA files not included in workflow text files; must download separately [156:28]–[156:42]
- ComfyUI already open may not see newly downloaded models; press R to refresh [158:02]–[158:16], [169:18]–[169:26]
- Always read LoRA description for trigger words [158:39]–[158:41]
- Using same LoRA twice makes effect too strong [161:48]–[161:54]
- High LoRA strength can break image/deform faces/unstable styles [162:30]–[162:38]
- ControlNet is extra control, not a replacement for model or prompt [166:12]–[166:27]
- ControlNet expects specific processed images; normal sketch/image may need preprocessor [171:35]–[172:18]
- Bad ControlNet result checks: prompt match, reduce strength/end percent, seed, model type, preprocessor match [172:43]–[173:34]
- Long path issues can make models incomplete; run long path enabler [174:10]–[174:51]
- Preprocessor/model mismatch causes wrong guidance; Canny vs depth must match [173:24]–[173:34], [173:53]–[175:10]
- Close faces usually produce better faces than distant people with older model [178:08]–[178:18]
- Beginner mistakes: wrong ControlNet/base model, missing downloads, high strength, expecting bad prompt fix, using ControlNet when unnecessary [179:33]–[179:54]
- ControlNet is a tool, not magic fix [179:50]–[179:54]
- FP8 may reduce stability/detail slightly [181:04]–[181:08]
- AIO less flexible for component swapping [181:22]–[181:26]
- Formats do not change what the model knows [181:42]–[181:52]
- Hugging Face has many non-image/incompatible/too-large models [182:35]–[182:56]
- Some Hugging Face models require sign-in/terms and have license/country restrictions [183:08]–[183:20]
- Civitai country restrictions may require VPN [184:13]–[184:22]
- Different base models require compatible workflows [184:52]–[185:08]
- Removing negative prompt input can break workflow; use conditioning zero out [195:08]–[196:24]
- Z image can take prompts literally; explain details clearly [197:25]–[197:37]
- Different seeds produce similar results; rely on precise prompts [198:02]–[198:24]
- Older Juggernaut struggles with text and multi-object relationships [199:21]–[199:59]
- Modular setup can be misconfigured [202:01]–[202:09]
- AIO less flexible and duplicates components [201:06]–[201:16], [202:31]–[202:35]
- Do not download/keep every model if disk space matters [203:00]–[203:16]
- Wait for large downloads before refreshing [205:55]–[205:59], [214:49]–[214:56]
- Press R after adding models so ComfyUI sees them [190:27]–[190:42], [205:59]–[206:03], [214:53]–[214:59]
- AIO and modular comparisons differ if text encoders differ [209:44]–[209:57]
- Using SafeTensors text encoder in GGUF clip loader may not error but gives unexpected results [215:09]–[215:18]
- Lower GGUF Q number reduces quality [213:16]–[213:22]
- Oversized models can load in parts, slow generation, or crash ComfyUI [216:25]–[216:39]
- Best model/speed depends on GPU, VRAM, drivers; test personally [208:45]–[209:00], [215:38]–[216:04]
- Test all quantization/model variants personally; best depends on GPU/VRAM/drivers [219:06]–[219:37]
- Higher batch uses more VRAM; lower batch count may be needed [226:11]–[226:24], [226:54]–[226:56]
- Bigger images increase VRAM needs [227:16]–[227:21]
- Run instant must be stopped manually [228:52]–[229:01]
- Run on change with random seed may generate continuously; fixed seed stops after run [228:31]–[228:52]
- Prompt loader needs correct file path if file is outside examples [232:54]–[233:03]
- Style YAML editing must preserve format or it will not work [236:22]–[236:26]
- Each model interprets style prompts differently [236:57]–[237:03]
- Not all LoRAs are good; community training varies and is never perfect [244:54]–[245:12]
- LoRA base model must match Z image turbo [242:40]–[242:52], [243:06]–[243:16]
- UK Civit.ai restrictions require VPN [242:29]–[242:37]
- ControlNet model must go to model patches folder, not normal ControlNet folder [247:48]–[248:06]
- Check for newer ControlNet versions [248:11]–[248:18]
- Input image cannot connect directly to Z image ControlNet; needs preprocessor [251:49]–[252:01]
- Depth/Canny ControlNet follows structure, not exact image; edit models give more control later [253:31]–[253:48]
- Prompt terms like DSLR can be interpreted literally [250:16]–[250:42]
- API nodes cost credits and can spend them quickly [264:37]–[264:44], [268:29]–[268:42]
- Be careful which API nodes/video models are used [264:37]–[264:44]
- Some API calls depend on internet and usage limits [258:12]–[258:25]
- If Nano Banana Pro has no output, add a save image node [265:52]–[266:06]
- ChatGPT image descriptions may not be perfectly identical; better formulas improve closeness [263:57]–[264:05]
- Custom ChatGPT can hallucinate; ask it to “Look online” to double-check [279:56]–[280:32]
- Official GitHub issues are for ComfyUI core nodes, not custom nodes [282:03]–[282:08]
- Error shown in VAE decode may actually be caused by model/VAE architecture mismatch upstream [282:24]–[282:46]
- Discord rules must be followed; hacked/spam accounts may be banned [271:44]–[272:01]
- Some Discord channels are read-only for most users [275:54]–[276:02]
- Quick help in ComfyUI channel may be ignored; forum is for longer-term discussion [272:54]–[273:19]
- Verify PixelRoma username and display name; imitators exist [278:03]–[278:20]
- New tutorials should be preferred because old ones may be outdated [270:02]–[270:12]
- Do not chase every new model; find a few that fit style/hardware [284:29]–[284:36]
**Comparisons and results:**

## Ep02

- Check Discord for changing Nunchaku dependency requirements [01:46]–[01:51].
- If CUDA is older than 13, update graphics drivers; the card must support CUDA 13 [01:57]–[02:16].
- Installer output must be green/all versions supported; missing items mean unsupported card or outdated drivers [02:44]–[02:53].
- Manager installation requires exact version/wheel knowledge and may not always work; beginner-friendly script is preferred [03:12]–[03:28].
- Downloaded zip contains only workflows, not models [05:02]–[05:08].
- ComfyUI was already open when workflows were added, so refresh workflows panel is needed [05:43]–[05:50].
- Nunchaku loads only Nunchaku INT4/FP4 models; normal Z image will not work [06:33]–[06:36], [10:01]–[10:09].
- Higher R-number models give better quality but use more VRAM [07:07]–[07:13], [12:28]–[12:33].
- First runs are slower while loading models [08:36]–[08:41], [14:37]–[14:41].
- Quality differences are hard to judge; test FP8, GGUF, and Nunchaku on your machine [09:31]–[09:49].
- Qwen image 2512 was not available for Nunchaku at recording time [11:05]–[11:13].
- Flux 2 had no Nunchaku version at recording time [16:05]–[16:13].
- INT4 may work on RTX 50 series but FP4 should give better speed [16:50]–[16:55].
- Smaller GGUF Q versions are less capable [17:46]–[17:51].
- Make sure dual clip loader type is set to Flux [19:06]–[19:09].
- If Flux output looks broken, try the other data type (Bfloat16 vs float16) [21:25]–[21:44].
- Wrong model combinations such as wrong VAE can cause similar issues [21:47]–[21:53].
- Delete models you do not like because many models take up hard-drive space [12:02]–[12:11].
- Outro rule: if a model will not load or run, check the model type first [23:09]–[23:16].

## Ep03

- If not using Easy Installer, QwenVL custom node may need manual installation [01:18]–[01:25].
- Check node GitHub/updates for newly supported models [01:32]–[01:42].
- Must explicitly ask for a prompt or the model may say it cannot generate images [04:00]–[04:14].
- First run is slow because it downloads files, loads model, and then generates [04:16]–[04:34].
- Bigger models are smarter but slower and need more VRAM [02:11]–[02:44], [05:03]–[05:10].
- Max tokens too low can cut off answers; higher tokens are slower [07:47]–[08:02].
- Some models can get lost with ultra detailed prompts and only use the first part [08:48]–[08:55].
- It is unclear whether video summary interprets audio or only visual content [09:35]–[09:43].
- The workflow is not image-to-image; it reads image, creates text, then creates a new result [12:32]–[12:45].
- For stronger control, an edit model is needed [13:10]–[13:19].
- Different seeds can produce inconsistent style results because prompt wording changes slightly [13:51]–[13:59].
- Large LLM plus heavy image generation model can exceed VRAM and slow everything [16:22]–[16:34], [17:26]–[17:36].
- A ComfyUI restart may fix unexplained slowness [16:41]–[16:49].
- Out-of-memory/allocation-on-device errors may appear in console [17:49]–[17:58].
- Clean VRAM may help but smaller models are better [17:56]–[18:10].
- Paid API nodes still require waiting for server connection and response [19:02]–[19:13].
- Paid API nodes require sign-in and credits [18:44]–[18:59].
- Qwen image model not ideal for realism [19:30]–[19:37].

## Ep04

- 9B model license is different: cannot use 9B model for commercial work, though generated output images can be used commercially [02:19]–[02:27].
- 9B is slower and needs more VRAM; lower VRAM makes speed difference bigger [02:03]–[02:10], [05:02]–[05:06].
- Wait for model downloads before pressing R/selecting models [04:15]–[04:27].
- First rebuilt workflow looked bad until steps/CFG were changed to 4 and 1 [07:25]–[07:40].
- Very large images can confuse the model; scale to ~1 megapixel [09:37]–[09:46].
- Need to match empty latent size to loaded image manually or automate with get image size [10:18]–[10:53].
- If style is not specified, realistic environments may not match cartoon source style [13:44]–[13:51].
- Image editing is not always perfect; some things are harder to edit [14:12]–[14:19].
- The model does not understand right and left very well, so controlling which hand holds an object is difficult [15:10]–[15:16].
- Replacing outfit may leave parts of old outfit; prompt old outfit removal first and specify hands [15:17]–[15:38].
- Camera changes work sometimes but not always; crop/zoom into face usually works better [15:43]–[15:50].
- 9B is only okay with text and 4B is worse; complex requests like logo plus text may fail [16:01]–[16:20], [16:46]–[16:56].
- Hands are a common problem; Qwen Edit handles hands better but is slower and can reduce realism [17:03]–[17:16], [20:54]–[21:09].
- Sketch colorization without color prompts gives random seed-based colors [18:34]–[18:41].
- For real people, changing one thing at a time keeps face more consistent [19:49]–[19:54], [21:11]–[21:18].
- Emotion changes can alter the face a little [19:54]–[20:01].
- Pose changes depend on pose and subject distance; further away means more mistakes and face changes [20:42]–[20:53].
- Do not expect miracles from pose/environment changes [21:07]–[21:11].
- Mask selection does not need perfect precision; larger than exact area is acceptable [22:21]–[22:34].
- If mask cuts parts of generated item, open mask editor again and adjust mask [25:43]–[25:50].
- Multi-image editing works sometimes but fails sometimes; less reliable than single-image edits [26:48]–[26:55].
- For multiple images with different ratios/sizes, set output size manually [27:05]–[27:34].

## Ep05

- Updating Easy Installer can take about a minute [00:30]–[00:34].
- Workflow 1 is rarely used because better options are available [03:12]–[03:16].
- Built-in ComfyUI image comparer only works with Nodes 2 version, which was turned off in episode 1 [03:03]–[03:12].
- Model-based upscalers can be too sharp depending on the image/model [05:49]–[05:51].
- Try several upscale models because some are better for photos and others for illustration [04:48]–[04:56].
- Too-large images in workflow 3 may not be handled and may crash [07:05]–[07:12].
- Workflow 3 can produce extra nice details or errors depending on image, prompt, seed, and denoise [08:28]–[08:45].
- Denoise too high causes tiles to show and strange textures/mistakes [09:09]–[09:21].
- SeedVR2 high resolution plus previously loaded models caused an out-of-VRAM error [12:29]–[12:44].
- Unload models with penguin icons and lower resolution if SeedVR2 crashes [12:49]–[12:58].
- SeedVR2 can be slow depending on model and requested size [13:15]–[13:21].
- SeedVR2 can make images too sharp [13:01]–[13:05], [18:20]–[18:24].
- 3000-pixel random size gave 3x, but 2x looked better in the helmet example [13:32]–[13:43].
- Nano Banana Pro uses credits and is expensive [14:31]–[14:37], [17:35]–[17:37].
- Nano Banana Pro requires waiting 1–2 minutes [15:22]–[15:28].
- Nano Banana Pro upscales are not perfect every time [15:37]–[15:42].
- Recraft is slower than Nano Banana sometimes and takes 1–3 minutes [16:09]–[16:14].
- Recraft can add imperfections in white backgrounds [16:32]–[16:40].
- Some paid official workflows are not worth money because they are similar to free models [17:46]–[17:53].
- Z Image workflow can mess up textures, so instructor does not use it often [17:57]–[18:06].
- Nunchaku Flux Mania requires finding the right seed and denoise setting [18:13]–[18:20].

## Ep06

- Video models need much more VRAM/time than image models [00:33]–[01:10].
- Sage Attention is not universal and caused black images with Qwen for some systems [02:25]–[03:39].
- Workflows show missing-model popups until models are downloaded; these can be closed [05:28]–[05:35].
- Model downloads can take several minutes because some files are large [07:41]–[07:51].
- Press `R` after downloads or folder changes or models will not appear [07:51]–[07:58].
- Some nodes are complex and the instructor does not fully understand all of them [08:29]–[08:36].
- Workflows were repeatedly corrected during the week before recording, but the instructor hopes most are okay [08:50]–[08:59].
- Wan 2.2 at 24 FPS did not work properly; workflows were adjusted to 16 FPS [09:01]–[09:14].
- Prompt adherence is strong but still limited by what a model was trained for [12:17]–[12:36].
- Wan LoRA trigger words must be included in the prompt [13:30]–[14:11].
- Wan cartoons can glitch; try another seed [15:04]–[15:14].
- Wan Scale workflows are huge and confusing; instructor says viewers do not need to understand everything [19:17]–[19:49].
- Wan Scale skeleton detection failed for some cartoon references; real-person video is needed [21:20]–[21:28].
- Many Wan Scale models are large, so wait for all downloads [18:31]–[18:37].
- Wan Scale can take more than 10 minutes [23:38]–[23:44].
- Multi-character Wan Scale worked only at 9:16 in instructor's tests and failed in landscape [23:49]–[24:14].
- InfiniteTalk is limited to mostly talking animation, not walking/talking or dancing/talking [27:11]–[27:23].
- Saving output on every extension segment creates many videos; save only on the last node or save the final preview manually [28:59]–[29:07] ; [43:12]–[44:20].
- LTX2 has weaker prompt understanding and more mistakes despite being faster [31:16]–[31:34].
- LTX2 checkpoint placed in diffusion models is invisible to Load Checkpoint; move it to checkpoints [31:42]–[32:57].
- LTX2 full HD is theoretically possible with enough VRAM, but instructor's full-HD results were not great [33:25]–[33:36].
- LTX2 audio can sound robotic [34:30]–[34:41].
- LTX2 results vary and can be bad or okay; distilled model may contribute [35:48]–[35:59].
- SeedVR2 needs enough VRAM, and larger sizes increase VRAM use [38:11]–[38:16].
- SeedVR2 attention can fail if Sage Attention is missing; use SDPA [38:19]–[38:26].
- Cloud run may warn about a missing audio file until the audio is uploaded [40:41]–[40:51].
- Cloud task duration cannot exceed 1 hour [41:47]–[41:51].
- Cloud videos are retained only 2 weeks [42:58]–[43:00].
- Cloud credit costs vary by run and hardware [43:42]–[43:50].
- Choppy 16 FPS video can be smoothed by doubling to 32 FPS [44:45]–[45:26].

## Ep07

- The node did not want to install initially; Easy Installer works, but other ComfyUI versions require the user to figure out dependency fixes ([00:36]–[00:50]).
- If workflows do not appear, refresh ComfyUI, check the folder location, or confirm the zip was extracted ([02:50]–[02:59]).
- Shorter text and fewer tokens help when generation is too slow ([03:31]–[03:42]).
- FP32 is much slower than BF16 ([04:22]–[04:32]).
- Unload the model after generation if VRAM is insufficient ([05:11]–[05:15]).
- Each generation produces a different variation, so generate multiple times until the voice sounds right ([05:32]–[05:39]).
- Only 10 languages are supported ([06:16]–[06:21]).
- Voice cloning can be inconsistent; mismatched reference audio or settings caused longer generation ([11:01]–[11:09]).
- The exact usefulness of X vector only was not understood; try combinations such as no reference with X vector only or reference with X vector disabled ([11:21]–[11:28]; [11:58]–[12:05]).
- Voice cloning sounded similar to the original in the shown test ([11:41]–[11:48]).
- Some seeds caused bad pronunciation, gibberish words, and four or five times longer generation; the creator suspected the cloning node, model, or ComfyUI but did not confirm ([12:34]–[12:54]; [13:07]–[13:14]).
- If a saved voice does not appear, refresh or restart ComfyUI ([14:44]–[14:49]).
- Multiple-conversation workflows still had long pauses before the next speaker started ([15:45]–[15:58]).
- Role labels must match the dialogue text exactly ([16:27]–[16:50]).
- Punctuation changes pauses, so how the dialogue is written matters ([17:28]–[17:37]).
- The voice-design dialogue result did not sound good in the shown run; the creator preferred single generations combined manually ([18:42]–[18:53]).
- VRAM cleanup can slow generation when there is enough VRAM because it reloads the model each time ([18:53]–[19:06]).
- Many of the nodes have little documentation ([19:24]–[19:32]).
- Voice-cloning workflows may be slow randomly; the creator hoped it would be fixed later ([19:32]–[19:41]).

## Ep08

- If using a different ComfyUI version or an outdated Easy Installer, nodes may be missing; use workflow notes and ComfyUI Manager ([00:57]–[01:03]; [06:00]–[06:17]).
- If workflows do not appear, refresh ComfyUI after extraction ([01:29]–[01:34]).
- Group switches may conflict; change toggle restriction to default when multiple groups need to be open ([05:10]–[05:24]).
- Background removal can be imperfect on complicated images, though the creator notes Photoshop also fails sometimes ([09:42]–[09:49]).
- SAM 3 first run requires a model download ([10:56]–[11:02]).
- SAM 3 can confuse similar colors or select multiple matching objects; refine the prompt ([11:46]–[12:17]).
- Small-object segmentation edges can be pixelated ([12:25]–[12:32]).
- Transparent-object removal is not perfect but works well in many cases ([13:07]–[13:10]).
- SD mat settings depend on the image; adjust sensitivity and test ([13:47]–[13:50]).
- Switch run mode back from run on change after positioning or it remains in live-adjust mode ([15:38]–[15:43]).
- Different images with different sizes or ratios can break texture overlays unless resized or adjusted ([24:36]–[24:47]).
- A too-small paper texture will not cover the full image; scale it larger ([24:53]–[25:08]).
- Aspect-ratio stretching is useful for some objects but may be bad for characters ([26:46]–[26:50]).
- Exact-size scaling without crop stretches the image, which may be undesirable ([28:09]–[28:21]).
- Lanzos, as transcribed, is not supported on GPU; use another resize method such as nearest exact ([29:20]–[29:31]).
- LaMa-style removal is fast but not as good as an edit model and may look smudged ([30:25]–[30:34]).
- LaMa results can be improved by editing the mask or trying different settings ([30:40]–[31:06]).
- Long chained workflows require enough VRAM; using the same model across groups helps ([32:55]–[33:03]).

## Ep09

- KV is about efficiency, not making the model smarter overall ([00:16]–[00:20]).
- ComfyUI must be updated; the new node appears red if it is not ([00:41]–[00:51]; [04:14]–[04:21]).
- App mode is still in beta ([02:21]–[02:31]).
- Results are not always perfect; generate multiple times until one looks good ([03:38]–[03:45]).
- Outpainting can change the lighting and does not keep the original image as identical as inpainting ([08:32]–[08:38]; [09:16]–[09:19]).
- The model cannot handle very large images ([09:27]–[09:33]).
- Hands and text are weak points, including extra hands with multiple subjects ([10:38]–[10:46]; [14:29]–[14:36]; [15:11]–[15:23]).
- The Qwen model does better hands and text but struggles with realism ([15:23]–[15:30]).
- There are no magic prompts; results depend on the images, and prompts may need more detail ([11:48]–[11:55]).
- More images and subjects mean more errors, especially hands; a reference with the same proportions would work better ([14:48]–[14:55]; [14:38]–[14:45]).
- The AI may add extra shapes to a 3D guide unless the prompt explicitly forbids it ([20:17]–[20:26]).
- Keeping Blender and ComfyUI open together needs more VRAM and RAM ([20:38]–[20:44]).

## Ep10

- Around 20 GB VRAM is reportedly needed, so a powerful computer is required ([00:11]–[00:21]).
- License is research/non-commercial, with commercial use likely requiring a license ([00:21]–[00:45]).
- Skipping installation steps can cause problems ([00:45]–[00:52]).
- Workflow loading may produce a scary message; restart ComfyUI by closing the command window and browser tab ([01:56]–[02:23]).
- If restarting does not work, update ComfyUI ([02:24]–[02:29]).
- First run is slow due to auto-download ([02:31]–[02:38]).
- Tags are not always honored; it depends on the seed ([03:23]–[03:36]).
- FP8 may be displayed even when only the auto-download version exists, causing `value not in the list` ([03:36]–[05:20]).
- After download, rerunning still errors until node definitions are refreshed with R and the downloaded model is selected ([06:11]–[06:40]).
- Follow all steps before asking questions ([06:40]–[06:52]).
- Each seed can produce a different delivery even with the same text ([06:52]–[06:56]).
- Mood may not match what was expected, so try new text and tags ([08:07]–[08:48]).
- Local generation is slower than paid platforms ([09:02]–[09:08]).
- It takes several tries to get both voice and emotion right ([09:34]–[09:40]).
- A laugh at the end of a cloned sample failed to generate; generate it separately and edit audio in post ([11:58]–[12:07]).
- Generated volumes differ and need manual adjustment when presenting examples ([13:10]–[13:17]).

## Ep11

- The nodes were vibe coded in a few days, may still have bugs, and larger nodes are harder for AI to find mistakes in ([00:54]–[01:14]).
- The image composer may need a command installed if its background-removal model does not download automatically ([01:37]–[01:48]).
- If the manager cannot install the node because it is new, use git clone in the custom nodes folder ([01:25]–[01:35]).
- Easy Installer is needed to fix dependencies so previously installed items such as Nunchaku still work ([02:15]–[02:20]).
- The pack does not work with “nodes two” (as transcribed); turn that mode off in ComfyUI ([02:29]–[02:39]).
- The creator forgot to connect the before image to image compare but could still show the comparison afterward ([07:15]–[07:24]).
- The eye dropper picks actual pixel colors rather than the exact object color ([08:33]–[08:42]).
- Composer undo is limited rather than unlimited ([10:11]–[10:15]).
- Wait for the background-removal model download on first use; the button changes and the command window shows progress ([10:34]–[11:01]).
- A prompt saying “Make bunny fit the scene.” caused ears to reappear after erasing them; removing that phrase fixed it ([12:28]–[12:46]).
- As edit models get smarter, tools that adjust images before workflows will become more useful ([12:47]–[12:55]).
- The paint node took a while and had bugs that were fixed ([13:48]–[13:56]).
- Editing a paint layer name still has a bug the creator says will be fixed another day ([16:51]–[16:57]).
- The AI interpreted a painted sketch as fire until the prompt was made more specific ([16:02]–[16:14]).
- The label node has difficulty because of how ComfyUI is built after an update: the pack-name title cannot be removed, the same as with the RG3 node label ([19:22]–[19:34]; [20:20]–[20:26]).

## Ep12

- Editing a node title is temporary because fixing or recreating the node restores the default from code ([01:04]–[01:16]).
- Most AI can do simple nodes but will hit a limit; ChatGPT's reset took about two weeks ([03:47]–[04:03]).
- Claude is smarter for coding at the time of recording but more expensive and hits limits very fast ([11:57]–[12:08]).
- The $20 Claude pro subscription was spent in the first 20 minutes, causing a five-hour wait ([12:39]–[12:44]).
- Sonnet should be used for regular work to save credits; Opus is for complex code or bugs ([13:23]–[13:33]).
- More bugs appear as the project grows and some are hard to fix with certain models ([11:44]–[11:49]).
- Without a live-preview interface, every slider change requires rerunning the workflow; ask the AI for a better interface ([11:35]–[11:44]).
- Windows must show file name extensions or `.txt` may remain hidden behind the desired `.py` name ([07:23]–[07:34]).
- Confirm the extension change when renaming the text document ([07:47]–[07:55]).
- Normal Notepad has no formatting or colors, making code harder to read ([08:42]–[08:51]).
- The init file name must be exact or the node will not work ([09:00]–[09:06]).
- Check the command window after restart to make sure the node appears and does not say import failed ([10:08]–[10:15]).
- If you do not specify how color should be chosen, the AI decides for you ([10:40]–[10:47]).
- Allow command permissions mainly for things inside the chosen folder; internet access requests were rare ([15:02]–[15:15]).
- Claude may generate files inside its own environment instead of the node folder, causing import failed; give a screenshot and description and ask it to copy the files ([16:44]–[17:17]).
- Ctrl+F5 only refreshes the canvas for JavaScript changes; Python changes need a full ComfyUI restart ([16:30]–[16:42]).
- The AI may appear to stop while still working; wait for the done message ([19:49]–[20:02]).
- Use the fix node option before checking changes to avoid leftover cache ([20:07]–[20:17]).
- Corner radius did not work well with the chosen frame type and bevel could be improved ([20:36]–[20:43]).
- Wood frames needed more sliders for color and fibers or an AI-generated custom texture ([20:43]–[20:55]).
- Repeatedly opening a color picker is inconvenient; color swatches are suggested ([20:59]–[21:06]).
- Publishing is optional because unregistered folders still work for other users ([21:45]–[21:52]).
- Manager updates require registry registration, a GitHub repository, and a version file change ([22:33]–[23:30]).

## Ep13

- If ComfyUI does not reopen after update, manually start it again with the desktop shortcut or bat file ([00:51]–[00:51]).
- If ComfyUI Manager install fails, use the manual install method ([02:13]–[02:22]).
- If a composer image is missing, reset the node ([04:57]–[05:07]).
- The new nodes are mini apps and may look complex; creator asks viewers to take screenshots and ask on Discord if they cannot figure something out ([04:40]–[04:55]).
- Keep composer canvas under full HD; 2K is too large for Flux client (as transcribed) ([08:43]–[08:48]).
- Default placeholder fill can crop oddly; use contain mode and update preview to fit ([09:46]–[10:14]).
- Auto remove on execute may look hung while the background-removal model downloads and runs ([10:41]–[10:52]).
- Composer may still display a background after removal; remove it manually in the UI when needed ([11:19]–[11:30]).
- There is a subtle bug where the composer does not update correctly, but running the workflow should refresh it ([12:07]–[12:16]).
- Flux client (as transcribed) is not as smart as Nano banana (as transcribed), so results may need multiple generations ([12:35]–[12:43]).
- Paint node pressure support is not full Photoshop, but creator considers it enough for AI image workflows ([14:18]–[14:31]).
- Bad prompt wording can leave a sketch looking like a sketch; specify what to keep/change and preserve style ([15:47]–[16:15]).
- Small shape buttons have a click/release bug: press and release while still on the button; releasing outside does not register ([16:41]–[17:03]).
- Copy/paste into Paint node uses Ctrl+V after copying an image ([17:24]–[17:30]).
- 3D Builder is not Blender and does not support extrude, cut, faces, or vertex editing; creator says putting that into a browser/ComfyUI node would be too much ([21:12]–[21:30]).
- Organic shapes such as flowers are hard to create from code and may only be recognizable approximations ([24:12]–[24:20]).
- Generated windows can look wrong if the prompt does not specify them; composition alone is not enough ([25:34]–[25:45]).
- Different seed plus vague prompt makes it hard to get the exact same house from a different angle; fixed seed and detailed prompt help ([25:58]–[26:12]).
- GLB/OBJ files larger than 50 MB will not work ([26:25]–[26:33]).
- OBJ files do not include materials by default; select MTL and image texture files together, or disable original material and change color if materials fail ([26:50]–[27:18]).
- Normal save does not preserve transparency because workflows do not handle transparency well; use save to disk for transparent PNGs ([27:34]–[27:57]).
- Hiding the grid makes 3D placement into a 2D background harder; keep the grid on and match perspective lines ([28:26]–[28:48]).
- Prompt words such as “vintage” can change the original 3D object shape; say to keep it identical and only change texture when shape fidelity matters ([29:35]–[29:46]).
- For gem/crystal results, use keep-same-shape wording or try several seeds if the generated shape drifts ([30:15]–[30:26]).

## Ep14

- Confusion between ComfyUI, Easy Installer/Desktop Easy, and official ComfyUI Desktop; ask on Discord which is right page if confused ([00:15]–[00:23]; [05:44]–[05:55]).
- Post issues/suggestions on the correct GitHub repository/discussions/issues tab; wrong repo creates extra work and may be closed ([02:28]–[05:14]; [06:00]–[06:12]).
- Desktop Easy lacks some browser-related features: harder to log in, see credit consumption, inspect window; use browser launcher when needed ([06:57]–[07:17]; [08:08]–[08:14]).
- Pixel Roma note node had bugs; creator hopes most fixed; icon color/behavior can be buggy—delete and add new icon if needed ([08:28]–[08:31]; [11:49]–[12:39]).
- Download button text-under-button color linked to line/grid colors setting ([13:17]–[13:24]).
- VAE folder label was initially wrong in note; creator corrected to VAE folder ([15:49]–[15:57]).
- Ernie seed variation not very big; change prompt for variation ([18:19]–[18:25]).
- Ernie long detailed prompts work better; short prompts not very good ([18:01]–[18:08]).
- Full HD can mess up text/layout/centering in flyers and interfaces; try smaller size/sweet spot ([17:36]–[17:41]; [19:47]–[20:34]).
- Ernie tends to generate many Asian people even when asking for European/other nationalities; add details like blonde hair; Z image still better for real people (as transcribed) ([20:44]–[21:26]).
- ComfyUI template Ernie prompt model slows down generation for creator; prefers ChatGPT/Gemini (as transcribed) ([17:52]–[18:01]).

## Ep15

- Different ComfyUI versions or an outdated installer can leave nodes missing; update ComfyUI for the A-Step (as transcribed) workflow ([01:08]–[01:19]).
- Audio React handles only one image and one audio at a time ([04:34]–[04:41]).
- Because it is code rather than an AI model, it cannot do complex 3D animation, only simple 2D transforms ([05:28]–[05:37]).
- Enable Loop Safe to avoid sudden jumps when the video repeats ([05:59]–[06:08]).
- VRAM need for long audio is uncertain; only under a minute was tested, though longer audio should work ([07:14]–[07:26]).
- When adding an external image, restore aspect ratio to the default original or the previous export size is kept and the video will not fit the new image ([08:12]–[08:35]).
- Internal inputs disconnect external ones and vice versa, so only one image or audio is used ([10:09]–[10:31]).
- Use Fix Node Recreate to return Audio React to default settings ([09:07]–[09:18]).
- ACE-Step ("A-Step" as transcribed) is described as still far from Suno AI; all earlier example music was made with Suno AI ([13:18]–[13:26]).
- If models are not visible after download, press R and refresh ComfyUI ([13:53]–[14:17]); both text-encoder models must be downloaded ([13:59]–[14:05]).
- The model does not always read lyrics correctly and can miss words, even in English ([15:13]–[15:19]); short verses were tried to improve this ([19:32]–[19:38]).
- Key scale is for users with more music experience ([15:19]–[15:23]).
- Some seeds and styles sound wrong, so several attempts are needed ([16:03]–[16:11]); long verses without tags were judged too long ("verse one" as transcribed) ([16:49]–[16:58]).
- The first lyric attempt read words like mumbling and was barely understandable; no style explanation is offered for that result ([19:11]–[19:23]).

## Ep16

- If using different ComfyUI version, update nodes from manager to get updates [00:20]–[00:27].
- If installing from manager does not work because node is too new, use git clone manually from GitHub [01:06]–[01:15].
- After downloading models, must press R to refresh node definitions so nodes can see them [01:44]–[01:48]; [05:09]–[05:12].
- Preview node initially did not show new size after crop during recording; fixed by video release time [03:35]–[03:47].
- Image crop node direct adjustment from node has fewer options and is less intuitive than crop window [04:04]–[04:12].
- Qwen 3.5 needs enough VRAM if later connected to a different image model workflow to generate both prompt and image [04:45]–[04:53].
- Rerunning text generation with unchanged formula/text does nothing; change seed manually or change text/formula [05:43]–[06:20].
- Qwen workflow attached to Flux makes workflow bigger and takes more time, though smarter [07:18]–[07:23].
- Quality is pretty good when it does not mess up hands and other details; generate multiple images until one looks right [07:59]–[08:09].
- Many Qwen model types can be confusing for beginners (Qwen image, Qwen edit, text-only/read-image Qwen models) [08:13]–[08:27].
- Prompt-from-image purpose is not to get exact image but better prompts to use and adjust [10:30]–[10:36].
- Better results may require changing original formula too and trying a few seeds [10:40]–[10:50].
- Note node development had many bugs, especially icons sharing color with other elements and feature additions causing bug loops [11:11]–[11:31].
- Note background color applies when selected to avoid more bugs [12:04]–[12:11].
- After saving grid/note content, adjust note size to fit and avoid scrollbar [13:26]–[13:36].
- Align tool can be harder to use with too many nodes; zoom in helps; keep disabled when not needed because it keeps flashing non-stop [15:16]–[15:34].
- Align tool snap distance depends on screen; default usually works fine [15:43]–[15:53].
- Claude desktop/AI-assisted node development can be difficult without coding knowledge, needs precise explanations, can misunderstand terms, and deep bugs can be time-consuming [16:40]–[17:16].
- Generating multiple images in batches needs more VRAM [17:21]–[17:26].

## Ep17

- If the Easy Installer update button is missing, use the dot bat file from the ComfyUI folder ([00:23]–[00:28]).
- Wait for the ComfyUI update to finish before continuing ([00:36]–[00:40]).
- If some workflows do not appear in the workflows menu, use the refresh button ([01:32]–[01:40]).
- The original Save Image node only saves the image and gives no further options ([02:45]–[02:51]).
- When replacing a node, check where it was connected first so the connections can be redone ([03:39]–[03:51]).
- The info panel cannot be formatted clearly and appears as one long line ([06:11]–[06:27]).
- The file prefix field accepts about 99 characters as the maximum ([05:31]–[05:35]).
- Generated images can differ from the uploaded size by a few pixels because Empty Latent works with multiples of 16 ([08:23]–[08:33]).
- Big images can cause inconsistency, VRAM problems and long times, and the model was not trained on 2K ([09:01]–[09:18]).
- Too-large megapixel values may generate less accurate results ([10:12]–[10:26]).
- An image that is already too big should not be made bigger; turn off allow upscaling ([11:19]–[11:34]).
- Be careful with 64 as a snap value because it can give unexpected values; 720 is not divisible by 64, so use 16 or 8 ([12:24]–[12:39]).
- Match aspect ratio looks good when the image is centered but may not always do so ([13:00]–[13:05]).
- The pad version can produce a huge output size, so check the output before running and cancel the generation if needed ([13:20]–[13:33]).
- Padding a landscape image to portrait adds many pixels; switch to a smaller square image for a manageable size ([13:33]–[13:47]).
- A cartoon prompt makes the pad-version result look cartoonish ([14:00]–[14:05]).
- Different ratios can be harder to compare after switching ([15:53]–[16:00]).
- FPS is not an integer, so the float output of the number node must be used for save MP4 ([17:51]–[18:05]).
- The text-node prompt prefix is limited to 99 characters and spaces are replaced with underscores ([18:29]–[18:43]).
- The Audio React node had bugs, and AI was consulted to understand what was going on ([19:18]–[19:25]).
- If full HD system RAM is unavailable, it probably will not work; use a smaller image or a shorter audio file ([19:44]–[19:53]).
- RAM figures are free RAM, not total RAM ([19:53]–[20:02]).

## Ep18

- ComfyUI must be updated to the creator's version or it will not recognize the nodes and models ([00:22]–[00:32]; [23:35]–[23:43]).
- Refresh the workflows panel when ComfyUI was already open ([01:05]–[01:08]).
- Restart ComfyUI or press R after placing the Gemma 4B model so node definitions refresh ([01:34]–[01:42]).
- The first Gemma run is slower than later runs ([02:55]–[02:58]).
- At least 8 GB of VRAM is needed for Gemma 4, otherwise it is really slow if the model cannot fit in memory ([02:58]–[03:15]).
- No smaller ComfyUI-team model had been released at recording time and GGUF models do not work with these nodes ([03:16]–[03:24]).
- Running Gemma again without changing the prompt or formula does not work; change the seed manually ([03:24]–[03:42]).
- Combining Gemma and Z image loads all models and needs more VRAM than running them separately ([04:18]–[04:21]).
- Similarity to the source image depends on the prompt and on what the image models were trained on ([07:02]–[07:09]).
- Video description takes longer because frames are read ([07:55]–[08:00]).
- Video frames arrive without audio through get video components ([08:12]–[08:20]).
- The frame-description formula produced only four frames and may need improvement ([08:55]–[09:08]).
- Only one switch can be on at a time ([09:21]–[09:33]; [10:20]–[10:24]).
- Prompt stack text can be cleared while labels and on/off states remain ([11:18]–[11:35]).
- Prompt pack paragraph mode needs a blank line between prompts ([12:54]–[12:59]).
- Queued jobs can be cancelled individually or all at once ([14:01]–[14:15]).
- Prompt multi's buttons work with multiple prompts in different ways, so the creator says to pay attention ([15:29]–[15:39]).
- Mouseover help indicates whether to connect the prompts or text output ([15:58]–[16:09]).
- Doing several edits in one prompt does not always work right; separate steps can give better results ([17:24]–[17:37]).
- Disabling a prompt changes which prompt an index refers to ([17:47]–[18:05]).
- The prompt-reading node may not find prompts from certain custom nodes ([19:45]–[20:00]).
- The prompt-reading node's dropdown shows only input folder contents for now ([20:28]–[20:41]).
- The text overlay node was difficult to get right and produced many bugs, so this version does basic overlay only ([21:16]–[21:25]).
- Different image ratios require coordinate adjustment in text overlay ([21:48]–[21:54]).
- The text overlay editor cannot see the connected image until the workflow has been run ([22:51]–[23:03]).
- HR and matting models must be renamed correctly or the node will not detect their resolution setting ([25:00]–[25:19]).
- HR and matting models may need more VRAM, though they should work on most systems ([25:19]–[25:26]).
- Different background-removal models perform differently on different images, so all three should be tested ([25:35]–[26:10]).
- Gray title text cannot be changed in custom node colors, so some combinations make titles invisible ([27:45]–[27:57]).
- Reset all returns nodes to gray rather than their original colors ([28:32]–[28:43]).

## Ep19

- Old ComfyUI nodes do not recognize the new Stable Audio 3 models and produce a dictionary error; update ComfyUI ([00:21]–[00:30]).
- Durations over 2 minutes use more VRAM and take longer; above ~150 seconds the run can get stuck ([02:06]–[03:24]).
- Stuck runs linger on VAE decode and can take a minute or more ([03:25]–[03:33]).
- Use the tiled VAE Decode Audio node for lower VRAM if runs stall ([03:35]–[03:49]).
- The model cannot generate lyrics, only instrumentals ([01:55]–[01:57]).
- Stable Audio 3 is not the best for music but is good for sound effects ([05:57]–[06:04]).
- Gemma 4 prompt workflows need extra VRAM (~8 GB more) ([08:57]–[09:05]).
- The image-to-music-prompt experiment is "not perfect" ([11:22]–[11:24]).
- After updating Pixaroma nodes, browser cache may keep old versions; press Control+Shift+R a few times ([14:18]–[14:32]).
- Group colors support only one color with transparency, so custom colors may look different ([13:56]–[14:15]).

## Ep20

- Models may not work unless ComfyUI and the nodes are updated ([00:23]–[00:30]).
- Browser cache from old nodes can break node preview; clear it with control plus shift plus R a few times ([00:53]–[01:03]).
- Missing buttons or strange-looking nodes should be treated as a cache problem first ([01:07]–[01:14]).
- Nodes two (as transcribed) look different because some things could not be adapted, and many other custom nodes still do not work with nodes two even though Pixaroma nodes do ([00:44]–[00:51]; [07:10]–[07:19]).
- Nodes two are larger and may need resizing to fit the workflow ([07:28]–[07:37]).
- Models will not appear in the lists until R is pressed to refresh node definitions ([02:16]–[02:22]).
- Results depend on the prompts and on K sampler settings, and style choice is personal taste ([03:02]–[03:08]; [03:37]–[03:48]).
- Anima Base is uncensored, so the "safe" tag is needed for safe generations ([03:18]–[03:20]; [04:04]–[04:15]).
- Artist names need "@" in front to work as intended ([04:15]–[04:19]).
- The text generate node keeps using the same prompt unless the seed is changed ([06:08]–[06:17]).
- Pause image regeneration works only with random seeds; a fixed seed returns the same image ([09:23]–[09:31]).
- Continue at a pause node does not rerun the whole workflow until the run button is pressed ([09:49]–[09:57]).
- Upscale resolution and model are limited by available VRAM ([09:57]–[10:10]).
- Upscaling was slow when too many models were loaded in memory and no attention mode was used; the creator cancelled and restarted ComfyUI ([10:14]–[10:29]).
- Attention startup options may not be supported on every computer ([10:44]–[10:51]).
- Some workflows might not work with Flash attention ([14:50]–[14:52]).
- Lens needs more VRAM than Anima because its models are bigger, and the exact requirement was not tested on smaller graphics cards ([12:55]–[13:04]).
- Full HD and above may show duplication because those sizes are larger than the Lens training resolution; use the two recommended sizes from the model page since support is stated up to 1440 pixels ([14:28]–[14:46]).
- Landscape and portrait generation may need megapixels reduced from 2 to 1.5 or similar ([14:52]–[14:58]).
- Image resize scale is plain scaling like Photoshop with no AI involved ([16:16]–[16:22]).

## Ep21

- The GitHub suspension produced many errors during a push, removed access, and gave no email or reason beyond a terms-of-service violation [00:16]–[00:32].
- No reply had arrived by the Monday recording date [00:32]–[00:39].
- Any free or paid subscription on any platform can be lost this way, so backups are advised [00:39]–[00:49].
- Local file backups existed, but the registry publishing steps and automation had to be recreated [00:49]–[01:04].
- It is unknown whether the same problem will happen with GitLab [01:13]–[01:17].
- Manager details such as last-updated date and star count are no longer shown because the projects are not on GitHub [01:22]–[01:33].
- Leaving the replacement field empty deletes the found word rather than changing it [04:26]–[04:30].
- Turning off whole word can turn "dogs" into "mouses", so a separate dogs-to-mice rule may be needed [05:02]–[05:23].
- The help button should be checked for advanced options such as regex [05:26]–[05:41].
- Seed and text generate need to be changed to obtain more prompt variations [06:31]–[06:37].
- Workflows may have negative prompts, so the correct prompt setting must be selected in XY plot [07:37]–[07:42].
- Multiple words on one replacement line count as a single value; only a new line creates a second value [08:19]–[08:27].
- Width and height ranges were expected to be integer values; a decimal-value bug affecting CFG ranges also affected width and height, and was expected to be fixed by release time [10:25]–[10:44].
- The XY plot node can be a little complex to understand at first [11:55]–[12:02].
- Reset XY requires confirmation before clearing values [12:42]–[12:47].
- Test combinations multiply, so adding many settings can generate a very large number of images quickly [13:07]–[13:14].
- With the workflow's steps and CFG, the Karras scheduler did not work so well [13:37]–[13:46].
- One of the selected Z models probably needed more steps to work [14:03]–[14:07].
- Model comparison is slower because each model has to be loaded before generating [14:11]–[14:17].
- The BF16 version was not a Turbo model, so it needed more steps to become fully formed [14:34]–[14:42].
- One step was not enough, and additional steps eventually stopped producing real improvement while costing more time [15:01]–[15:16].

## Ep22

- Full-image editing is seed-dependent and can change more than the intended object, including subtle bunny changes ([00:56]–[01:07]).
- Large images are reduced to the size the model was trained on when set on the empty latent ([01:10]–[01:19]).
- The in-paint mask editor is a little different from the standard ComfyUI mask editor ([02:52]–[02:57]).
- The AI may need more context than the masked object to edit it correctly ([03:24]–[03:34]).
- Cropped generation size depends on the workflow model; the phrase "if you use free, you actually use the size of that mask and context area (as transcribed)" is uncertain ([04:00]–[04:05]).
- No mask preview was included, even though the mask is saved ([04:24]–[04:27]).
- AI models can generate differently or make subtle changes that produce bad blending when the patch is masked back ([05:11]–[05:22]).
- The technique fails visually when a change alters proportions or position, such as turning only a masked hat into a panda head; mask the whole head instead ([06:31]–[06:44]).
- Red masks are hard to see on red objects; change mask color or opacity ([07:01]–[07:10]).
- Loading or dragging a new image into the mask editor disconnects an existing connected image ([07:17]–[07:25]).
- An imperfect removal can leave a darker halo; try different seeds ([07:47]–[08:02]).
- Color match does not always work and depends on the image and its colors ([09:01]–[09:07]; [10:31]–[10:36]).
- A too-small mask when adding an object can place parts outside the masked area ([09:43]–[09:49]).
- A too-small crop or context area may prevent the AI from recognizing what it is editing ([09:57]–[10:04]).
- Rerunning after a setting change runs the entire workflow, not just the last part ([11:04]–[11:11]).
- The AI cannot process overly large images, so background replacement produces a smaller image ([11:58]–[12:07]).
- Softness zero gives a harder, more pixelated edge with a smaller blend area ([12:28]–[12:38]).
- Recommended softness values depend on the image ([12:44]–[12:48]).
- For inverted-mask background replacement, the inverted mask option must be used and no mask may be selected in the editor ([13:24]–[13:36]).
- Setting all mask blur and softness values to zero only works well with a perfect mask and depends on the subject ([14:40]–[14:55]).
- When resize options are off, the original image size is used and other nodes must handle changes ([17:38]–[17:47]).
- A maximum megapixel value is needed to keep folder images suitable for the AI model ([18:06]–[18:14]).
- Width/height must be disconnected from the empty latent if all generations need a fixed size ([18:23]–[18:31]).

## Ep23

- Things must be updated first or it will not work ([00:15]–[00:20]).
- Sage Attention might not work on all computers; red items mean it might not work on that computer ([00:50]–[01:18]).
- The bat files only apply to Windows and Nvidia video cards ([01:13]–[01:18]).
- Older ComfyUI versions than the tested one might not work ([01:50]–[01:54]).
- Front-end version is important, and older versions will probably not work ([01:54]–[02:20]).
- Pixel Roma nodes below version 1.4 will probably not work ([02:09]–[02:20]).
- If the manager or manager cache is not updated, installation might not work; git clone is the fallback ([03:18]–[03:30]).
- People forget the browser cache; nodes use JavaScript, so clear cache with Ctrl+Shift+R a few times even after updating a node ([03:35]–[03:45]).
- For node bugs use the Pixel Roma nodes Discord channel ([03:48]–[03:56]).
- The big Scale Two workflow is huge and complex, and the creator does not understand all nodes completely ([04:09]–[04:35]).
- Only two custom node packs are used to avoid too many conflicts and problems ([04:35]–[04:42]).
- ComfyUI groups have limited color options; dark colors make the title invisible ([09:19]–[09:28]).
- Changing body color deactivates the title-to-body color link ([09:57]–[10:05]).
- Running only a group requires an output node in that group ([11:37]–[11:43]).
- Group selection with nodes only works if the selection covers the entire group ([12:13]–[12:19]).
- The compact group hiding is not a subgraph, just a way to hide things ([13:26]–[13:32]).
- The first image in Combine Pix Aroma decides the format; reversing the order changes the result ([14:18]–[14:43]).
- Batch items must share the same format ([14:44]–[14:52]).
- Loop nodes are for advanced workflows, not simple ones, and help sections should be checked ([15:01]–[15:09]; [17:06]–[17:13]).
- The creator has only basic coding knowledge and suggests asking ChatGPT or an LLM for a better explanation ([15:52]–[16:04]).
- Some online platforms do not allow loops to run in the cloud ([17:21]–[17:27]).
- One model cannot do more than 5 seconds, hence the multi-pass approach ([18:26]–[18:33]).
- Models are big and need a lot of VRAM; less than about 16 GB means very slow generation or failure ([19:46]–[20:24]).
- The Guff (as transcribed) version was much slower than FP8 ([20:17]–[20:20]).
- The first run is slower than later runs ([24:05]–[24:11]).
- The workflow can be stopped after the first preview if that preview does not look right ([24:39]–[24:43]).
- Longer videos than the tested 15 seconds were not tried, though the creator expects them to work ([24:11]–[24:19]).
- A 5-second reference showed only the first 3 seconds animated at the first-preview stage, with looping needed for the rest ([27:02]–[27:15]).

## Ep24

- Ideogram was not covered because it was free for personal use only ([00:07]–[00:13]).
- ComfyUI nodes did not yet recognize Krea 2, so ComfyUI had to be updated ([00:38]–[00:42]).
- Black images with Sage focus can be fixed by running ComfyUI in normal mode ([00:47]–[00:53]).
- If a model is reported missing, press R to refresh node definitions ([03:05]–[03:11]).
- The Krea 2 amplifier node can be deleted if the user does not want to use it ([03:22]–[03:25]).
- The prompt formula worked most of the time but can fail on some prompts because the text encoder is not very smart ([07:22]–[07:28]).
- A contradictory prompt asking for both a messy and a clean bedroom confused generation ([13:22]–[13:49]).
- During recording, the model interpreted a request as asking it to generate an image rather than generate hints ([13:51]–[14:09]).
- Taking "untidy" literally made the room messy; "realistic" alone produced a 3D-render look ([13:17]–[13:20]; [14:46]–[14:58]).
- One game-interface image had a damaged letter in the settings button; changing the text-generation seed fixed it ([15:03]–[15:18]).
- A pencil-style old witch retained a slight plastic look, similar to a problem seen with Qwen's model when mentioning dust particles ([15:45]–[16:06]).
- A frog-and-lamb image initially did not have the frog holding the umbrella, and a later version added an extra hand ([17:01]–[17:26]).
- Overall, results depend on whether the model has seen something similar during training ([17:37]–[17:45]).

## Ep25

- INT8 is not always better; it depends on the model and GPU support ([00:53]–[00:58]).
- Updates are required or models will not be recognized ([01:10]–[01:16]).
- Missing buttons after update require Control+Shift+R, then F12 → network → disable cache and refresh ([01:52]–[02:20]).
- Oversized Boogu images can duplicate heads, people, or objects ([05:00]–[05:23]).
- Prompt generation is slow and can fail; the Qwen text encoder sometimes cannot generate prompts, so an "obliterated" version was used ([10:40]–[10:45]; [19:01]–[19:07]).
- Always check the Show text node to confirm the generated prompt instead of an error message ([19:09]–[19:15]).
- Boogu is good at keeping things in place but struggles with changing positions and poses ([14:02]–[14:26]).
- Boogu can add a second cat instead of changing the existing cat's pose ([14:11]–[14:26]).
- Flux Klein is better than Boogu for pose changes, but Boogu is better with text ([14:40]–[14:42]; [15:43]–[16:02]).
- Flux Klein is not as good with multiple images as Nano Banana ([14:51]–[14:54]).
- JPG saving cannot include the workflow; only PNG can ([09:28]–[09:36]).
- The save-folder open button cannot bring the folder in front of ComfyUI due to security, so the taskbar must be checked ([09:08]–[09:17]).

## Ep26

- Fal AI LoRAs may not work in ComfyUI without conversion ([02:43]–[03:00]; [09:43]–[09:49]).
- The Fal website should have warned users that the LoRA is only compatible with its platform ([02:50]–[02:58]).
- Krea LoRA Converter PixAroma only works for Krea 2 LoRAs from Fal AI ([10:20]–[10:27]).
- Converter may say it cannot convert unrelated LoRAs ([10:20]–[10:24]).
- ComfyUI and PixelRoma nodes should be same or newer versions; update via Easy Installer if older ([07:58]–[08:09]).
- Too many LoRAs clutter menus; RG3 nesting is recommended ([08:46]–[09:20]).
- More training steps do not necessarily improve quality because of overtraining ([04:21]–[04:31]).
- Same clothes in every training image can cause generated images to always include those clothes ([06:47]–[06:55]).
- LoRA may need prompt/strength experimentation if overtrained or undertrained ([13:12]–[13:20]).
- Run timer history and seed history are limited to last 10 entries ([17:07]–[17:12]; [17:39]–[17:42]).

## Ep27

- Use at least the recorded ComfyUI and PixelRoma node versions or newer ([00:30]–[00:41]).
- Only PixelRoma nodes are needed; no extra custom nodes ([01:27]–[01:38]).
- The generated image and gray-bar image may not be exactly the same size because of Flux Klein dimension/megapixel constraints ([03:36]–[04:04]).
- Increasing to 2 or 3 megapixels can cause alignment errors and slower runs ([04:06]–[04:16]).
- Custom ratio needs by-side mode if the desired ratio is unavailable ([04:35]–[04:43]).
- Very specific prompts in small outpaint areas can place objects on the blurred edge and affect transition quality ([11:52]–[12:04]).
- A fixed seed means rerunning without changes produces the same result ([13:55]–[14:04]).
- Sometimes transition edges are visible; adjust feather, color match, seed, or bypass stitching ([13:27]–[15:28]).
- Full-regeneration bypass mode blends better but the output is not exactly identical to the original ([15:12]–[15:28]).
- Some LoRAs do not contain trigger words; add custom triggers manually ([07:51]–[08:00]).
- Civitai lookup may say it cannot reach Civitai; click the button again ([08:13]–[08:20]).
- Deleting a category is different from deleting all tags/categories in the prompt library context is not in this episode; for LoRA info, erase only deletes the local Civitai metadata file ([08:52]–[09:05]).

## Ep28

- Need recorded ComfyUI/PixelRoma versions or newer for the workflow ([00:30]–[00:37]).
- Default CLIP model sometimes refuses prompts; replacement model avoids that in presenter's use ([00:54]–[01:02]).
- When `All` is selected, new tags still need a category chosen or they go to default text category ([03:20]–[03:55]).
- Deleting a category only moves tags to default text; deleting category with tags removes both ([08:20]–[08:39]).
- Deleting the entire library cannot be undone ([08:40]–[08:51]).
- JSON import file is a library file, not a workflow ([08:57]–[09:03]).
- Red tags no longer exist in the library and are treated as plain text ([09:49]–[10:02]).
- High-specificity prompts can have stronger influence and change more parts of the image ([15:22]–[15:33]).
- Fixed seed does not mean every image detail remains the same after prompt changes ([15:34]–[15:44]).
- RTX 50 series users can try FP4; others should test INT8/FP8 for best speed ([16:03]–[16:20]).
- Planned settings button and searchable help were not yet available at recording time ([14:07]–[14:18]).

## Ep29

- Update ComfyUI because MiniMax nodes are new; older ComfyUI may not have them [01:57]–[02:12].
- Sage Attention: if started with startup args, avoid extra Sage Attention nodes in workflow; if nodes used, start ComfyUI normally [02:49]–[03:11].
- Use this version or newer of ComfyUI/Pixel Roma nodes as shown in version check [03:36]–[03:40].
- License territories excluded as transcribed: EU, UK, Korea, USA not covered by license; users responsible for compliance/use [06:54]–[08:38].
- MiniMax node/workflow error fixed by removing disabled dynamic VRAM argument / enabling dynamic VRAM through add-ons tool [14:25]–[15:20].
- Higher resolution increases generation time significantly; 15s at higher res can be very slow [16:08]–[16:32], [21:04]–[21:14].
- Reference workflow: max 9 images/3 short clips/12 combined files mentioned, but creator had trouble getting 9 images working properly; long generation times [24:52]–[25:07].
**Results / claims:**
**Not mentioned:**
**Open questions / follow-ups:**

## Ep30

- Crea 2 edit is not a true edit model; it uses LoRA and nodes [00:34]–[00:46].
- Red nodes mean missing custom nodes; install Pixel Roma nodes, Crea 2 enhancer, Crea 2 identity node [00:48]–[01:09].
- Update Crea 2 enhancer via Manager if error occurs; restart/reload ComfyUI [06:16]–[06:49].
- 2MP uses more VRAM and takes longer [05:12]–[05:35].
- Keep prompt model and Minimax model in memory together may be too much VRAM; enable free VRAM [14:31]–[14:44].
**Results / claims:**
**Not mentioned:**
**Open questions / follow-ups:**

## Ep31

- Update ComfyUI and Pixel Roma nodes before using new nodes/workflows [00:25]–[00:43].
- If a model is missing, download/select it before running formula [03:41]–[03:46].
- Some clip models do not support prompting; connecting incompatible text encoder to AI prompt node will not work [01:31]–[01:35], [13:25]–[13:31].
- Low VRAM: enable free VRAM to unload models after runs, slower but usable [03:51]–[04:00], [09:28]–[09:36].
- Instrumental song actual duration can be somewhat random despite max duration setting [12:51]–[13:03].
**Results / claims:**
**Not mentioned:**
**Open questions / follow-ups:**

## Ep32

- If using kitchen/Sage attention startup args, do not add extra attention nodes in workflow; use args or nodes, not both [00:67]–[01:01].
- Older ComfyUI/Pixel-a-Roma versions may cause issues; use version check [01:01]–[01:12].
- 4 steps can degrade audio quality [03:00]–[03:08], [06:01]–[06:07].
- Free VRAM node can slow runs on high-VRAM systems because model reloads [05:10]–[05:19].
- Recent ComfyUI cache buildup could run out of memory; free VRAM node at end helped [05:04]–[05:12].
**Results / claims:**
**Not mentioned:**
**Open questions / follow-ups:**

## Ep33

- Pixel-Roma nodes manager registry may lag behind latest version; manual update may be needed [00:15]–[01:45].
- Update ComfyUI for new 3D nodes required by 3D workflows [00:35]–[00:41].
- After downloading models, press R to refresh node definitions; select correct model paths if placed differently [03:52]–[04:03].
- More complex images can cause more mistakes [07:56]–[08:02].
**Results / claims:**
**Not mentioned:**
**Open questions / follow-ups:**

## Ep34

- Pixaroma nodes update behind the manager, so manual updating is required ([00:37]–[00:58]).
- These versions or newer of ComfyUI and Pixaroma nodes are needed for everything to work correctly ([01:46]–[01:52]).
- Generated models are not perfect: bad spots and holes persist no matter how the workflow is adjusted, largely because of how the AI model was trained ([04:18]–[04:35]).
- Hole-fixing nodes recreated parts of the geometry, so Blender and plugins are the real solution ([04:56]–[05:20]).
- Quad GPT looks promising but has no released code; 10 cent's projects are unusable in Europe because of licensing (as transcribed) ([05:38]–[06:05]).
- More geometric detail in the input image causes more generation errors; use cleaner 3D-looking images with simpler surfaces ([06:31]–[06:42]).
- Using only one view gives less control and makes the AI invent the other sides ([06:54]–[07:18]).
- A clean design without side/back views can still produce big holes; results may be fine for rendering but not for games or 3D printing ([07:26]–[07:49]).
- More triangles give more detail but also more holes and broken edges ([08:23]–[08:38]).
- Saved models can come in with the wrong position; use center, snap-to-ground, and rotate with the front arrow to align ([08:47]–[09:12]).
- Vertex colors look smudged and jagged because each triangle gets one color ([09:41]–[10:17]).
- Textured results still have holes around areas such as the neck for some seeds ([11:15]–[11:31]).
- Zooming too far in the render workflow loses pose and detail consistency ([13:32]–[13:46]).
- A low denoise keeps imperfections from the original image; tune noise, seed, and prompt ([14:03]–[14:55]).
- Perfect 3D models are not fully achieved yet, though the direction is considered promising ([16:53]–[17:00]).

## Ep35

- In some regions the model is unavailable unless a license is requested; episode 29 has more information ([03:04]–[03:13]).
- Do not start ComfyUI with kitchen attention enabled for these workflows; use normal startup ([02:06]–[02:12]).
- If not using Easy Installer, update Pixaroma nodes manually with Git pull and check the website help section ([01:54]–[02:06]).
- After model downloads, press R to refresh node definitions or select models manually if folders or versions differ ([03:47]–[03:58]).
- Gemini may try to generate a video instead of only a prompt unless told clearly to produce only a prompt ([04:59]–[05:14]).
- Low-quality results can happen rarely for certain prompt/style/seed combinations ([06:42]–[06:49]).
- If quality is low, try a different seed, different prompt, or higher resolution ([06:49]–[06:56]).
- For dialogue, omit music by default so speech stays clear ([09:28]–[09:37]).
- Landscape dialogue tests sometimes took longer than expected, possibly because of updates or memory ([09:50]–[10:04]).
- The cloud default 24 GB VRAM option was not tested with full HD for 15 seconds ([14:47]–[14:58]).
- Running Hub requires login, gives a few free runs daily, and has a subscription; the creator receives extra credits when workflows are run but says this transparently ([14:24]–[15:42]).

## Ep36

- Qwen Image 2.1 uses a non-commercial license for personal projects, with commercial use requiring a license request by email [01:49]–[02:18].
- Presenter says they emailed for commercial permission but had not received a response by recording time [02:14]–[02:18].
- Prompt contradictions can produce bad hands and strange results because the model tries to follow instructions too closely [03:25]–[03:39].
- Bigger image sizes can introduce oversharpening, too much texture, lack of contrast, and more imperfections [06:02]–[06:16], [06:36]–[06:52].
- Text rendering can be weak; short words may work but more complex or graffiti-style text can be exaggerated [07:02]–[07:42].
- Mentioning something multiple times can create duplicates [07:50]–[08:00].
- Arms and feet are specifically said to need improvement [07:16]–[07:19].
- Qwen is described as stronger at editing than text-to-image [05:44]–[05:53], [14:20]–[14:34].
- Transparent-generation results can make mistakes with small textures such as small leaves, producing unwanted patterns or smudged edges [12:31]–[12:38], [13:39]–[14:10].
- Turbo Lora-style workflows can reduce quality a little in some cases [12:38]–[12:44].
- For inpainting, pose-moving edits will not fit the mask hole; edits should be done in place [17:19]–[17:33].
- Try several inpainting seeds because the result is not always correct immediately [17:43]–[17:47].
- Background removal can leave imperfect fur edges [18:34]–[18:38].
- Sketch annotations are only guides and do not mask the edited area [20:00]–[20:12].
- Annotations can cover important image details, causing the model to invent what was underneath [20:59]–[21:15].
- Use inpaint workflow 3 when exact local control is required [21:18]–[21:28].
- Consistency Lora-style models should not be used for changing poses [22:14]–[22:16].
- Character sheets may invent missing body parts when the reference is a portrait [16:18]–[16:30].
- Object inputs can be misinterpreted as characters if the character-sheet prompt is left unchanged [16:32]–[16:50].
- Try-on ratio changes can crop the person [24:18]–[24:28].
- Try-on can introduce subtle movement; consistency Laura can reduce it [24:44]–[25:17].
- Scene insertion can struggle with proportions and can move the scene to make room [26:04]–[26:11], [26:30]–[26:45].
- Mentioning nonexistent objects such as a plastic chair can cause the model to add them [26:16]–[26:28].
- Pose-copy results are similar but not identical and may enlarge the head [27:06]–[27:17].
- More reference images increase the chance of mistakes [27:49]–[28:03].
- Four-image result hid hands, possibly to avoid hand-rendering problems [28:17]–[28:25].

## Ep37

- The workflows need the latest Pixaroma nodes and an updated ComfyUI [00:26]–[00:33].
- Use the help page update steps and version-check node to confirm compatible versions [00:33]–[00:42], [01:28]–[01:40].
- Refresh node definitions with R after installing models [03:23]–[03:28].
- Not every seed produces perfect text; one seed made a mistake and a new seed fixed it [04:40]–[04:49], [05:26]–[05:38].
- Gemini Gems may change because Google discussed changing gems into plugins [06:02]–[06:10].
- Local prompt generation is slower and uses extra VRAM or RAM [07:59]–[08:08].
- Transparent PNG generation is not consistent at small sizes and can still fail at larger sizes [09:44]–[10:18].
- Short prompts produced two versions for one seed and another attempt retained a little background [10:18]–[10:36].
- Logo results vary heavily with prompt and seed; Ming is not always smart enough to create a good logo [19:19]–[19:32].
- Ming starts to fail more when images are made too realistic [19:53]–[19:57].
- Realistic images can fail more often; illustrations and design are recommended [21:03]–[21:12].
- Lower-VRAM cards struggle more with image editing than text-to-image [22:08]–[22:13].
- Realistic mug textures rarely improve with a new seed [22:44]–[22:56].
- The presenter says Create 2 is still available for realistic-image work [22:58]–[23:03].

## Ep38

- Update ComfyUI and Pixeloma nodes before starting, because older versions show red nodes [00:24]–[00:35].
- Use version check node and help page latest-version list to confirm the Pixeloma version [00:35]–[00:54].
- Red nodes or missing models should be handled under help page “fix a problem” [01:05]–[01:09].
- If workflows are missing from the left panel, use help page add instructions [01:26]–[01:30].
- Escape closes Nodes info [01:47]–[01:50].
- Original images are never touched by resizing workflow [03:32]–[03:34].
- Middle-crop social sizes never stretch images [04:00]–[04:03].
- Watermark size should remain percent-based to scale across large/small pictures [04:41]–[04:47].
- To keep only one background-removal version, mute unwanted save node with Control+M [06:07]–[06:12].
- Transparent PNG and white-background JPG are separate saves; choose based on need [05:53]–[06:07].
- First Flux Klein run loads model and takes longer [09:01]–[09:06], [10:26]–[10:34], [12:24]–[12:29], [15:39]–[15:43].
- Paired edit, coloring pages, storyboard, and reimagined style reuse already downloaded models with nothing extra to set up [09:15]–[09:25], [10:02]–[10:07], [17:07]–[17:11], [30:21]–[30:25].
- Outpaint stitch restores original pixels exactly [11:08]–[11:13].
- Old-photo workflow can run unattended because whole folder is done in one run [12:08]–[12:13].
- Prompt pack prompts need blank lines between them in that workflow [14:54]–[15:00].
- Random prompts require Dynamic prompts enabled [15:27]–[15:34].
- Local prompt writing runs on user’s own PC [16:31]–[16:35], [16:42]–[16:45].
- XY grids are not saved until Save output is clicked [21:05]–[21:10], [21:49]–[21:54].
- Draft workflow pauses for review and can regenerate before final render [22:22]–[22:34].
- Switch source flips all wires between A/B jobs [23:35]–[23:41].
- In on/off workflow, only enabled steps run and muted steps are skipped [23:56]–[24:34].
- Only cutout step in on/off workflow needs the small background model [24:01]–[24:08].
- Set/get layout avoids long wires by storing/retrieving named values [26:00]–[26:24].
- Prompt reader only reads prompts from named sources: ComfyUI, Automatic1111, Forge, Civitai [26:51]–[27:00].
- Old images from older models can get fresh new versions [27:23]–[27:27].
- Trigger word is prepended to every AI caption [28:20]–[28:24].
- Same seeing model is reused for captions, names, sorting, and other AI-inspection workflows [28:52]–[28:54], [32:39]–[32:42].
- Caption review is a standalone window, not part of the workflow run [34:08]–[34:14].
- Large folders are easier in parts using skip-already-done [34:51]–[35:04].
- Keep original filenames so folder node can identify completed results [35:23]–[35:27].
- Third run with everything done stops with a notice that nothing is left [35:41]–[35:45].
- Text files must be numbered if processing order matters [36:05]–[36:09].

## Ep39

- **Quality / artifact issues:** Small faces, smooth skin, overly AI-looking output, handwriting, redraws that shift details, outpaint joins, and group-photo identity drift `[23:00]`–`[24:45]`.
- **Prompting / model behavior:** Short prompts can cause handwritten text errors `[23:50]`–`[23:58]`; text edits may change size `[15:06]`–`[15:11]`; restyling can change identity `[15:19]`–`[16:18]`; outpaint can show seams `[20:05]`–`[20:20]`.
- **Hardware / runtime:** RTX 30 users should turn faster writing off `[23:37]`–`[23:41]`; Run Times gives per-workflow durations `[00:53]`–`[00:57]`.
- **Licensing / access:** Hugging Face approval is required `[01:15]`–`[01:42]`; paid work is limited to companies with less than `5 million dollars` yearly revenue `[02:35]`–`[02:46]`.
- **Evidence timestamps:** `[00:53]`–`[01:42]`, `[02:35]`–`[02:46]`, `[15:06]`–`[16:18]`, `[20:05]`–`[20:20]`, `[23:00]`–`[24:45]`.

## Ep40

- **Quality / artifact issues:** Unprompted background text may be made-up letters `[12:15]`–`[12:18]`; spelling can drift with handwritten fonts `[08:01]`–`[08:15]`; direct large generation can change the subject `[12:56]`–`[13:01]`.
- **Prompting / model behavior:** MOSS is a text-to-image model, not an edit model `[01:09]`; edit/restyling attempts changed hair and face `[12:30]`–`[12:35]`; put words in quotes or use the helper `[12:22]`.
- **Hardware / runtime:** First Run loads about `13 GB` of models from disk `[02:09]`–`[02:12]`.
- **Licensing / access:** Apache 2.0 license allows paid use `[01:54]`–`[01:59]`.
- **Evidence timestamps:** `[01:09]`, `[01:54]`–`[02:12]`, `[08:01]`–`[08:15]`, `[12:15]`–`[13:01]`.

## Ep41

- **Quality / artifact issues:** Bigger swaps can start late `[05:16]`; Full HD long twelve-second scene showed a short double image `[35:36]`–`[35:43]`; added person appeared twice in two of six tests `[35:48]`–`[35:52]`; one seed can change a whole scene `[35:59]`.
- **Prompting / model behavior:** Talk keeps the image pose and follows voice more than gesture words `[36:06]`–`[36:11]`; for big moves use Sing or Act `[36:15]`; scene changes should sit in pauses `[23:50]`–`[23:53]`.
- **Hardware / runtime:** Timings from a `24 GB` card `[03:00]`; Full HD fits with Window five seconds but produced an artifact in long scene `[35:32]`–`[35:43]`; HD `960 x 1728` takes about sixteen minutes `[30:33]`.
- **Licensing / access:** MiniMax H3 Community License excludes EU, UK, South Korea, and US by default and needs permission above `20 million dollars` yearly revenue `[02:16]`–`[02:47]`.
- **Evidence timestamps:** `[02:16]`–`[02:47]`, `[03:00]`, `[05:16]`, `[23:50]`–`[23:53]`, `[30:33]`, `[35:32]`–`[36:15]`.

## Ep42

- **Quality / artifact issues:** Pose can change in general edits `[08:09]`–`[08:15]`; restyle can make a person younger or rounder `[11:58]`–`[12:00]`; restored colors are guessed and faces can differ `[12:46]`–`[12:50]`; outpaint can duplicate the middle object `[20:52]`–`[20:55]`; creative upscale can lose face skin detail `[22:01]`–`[22:04]`; old scratches and small handwriting remain weak `[22:19]`–`[22:24]`.
- **Prompting / model behavior:** Small words slip, especially handwriting `[06:47]`–`[06:56]`; keep lines freeze everything named `[14:27]`–`[14:31]`; absent objects can be drawn or recolor nearby things `[14:36]`–`[14:43]`; box edits need to say what goes behind removed objects `[19:39]`–`[19:52]`.
- **Hardware / runtime:** First Run loads models from disk and is slower `[02:52]`; `32GB` system memory caused models to reload each Run and about four times longer times `[03:07]`–`[03:10]`; four-image group Runs took about half a minute `[18:03]`–`[18:04]`.
- **Licensing / access:** MiniMax H3 license applies and country coverage must be checked `[02:26]`–`[02:37]`; RunningHub requires a free account and uses credits `[26:03]`–`[26:06]`.
- **Evidence timestamps:** `[02:26]`–`[03:10]`, `[08:09]`–`[08:15]`, `[12:46]`–`[12:50]`, `[19:39]`–`[19:52]`, `[20:52]`–`[20:55]`, `[22:01]`–`[22:24]`, `[26:03]`–`[26:06]`.

## Ep43

- **Quality / artifact issues:** H3 Image can produce a second see-through armchair and an older-looking face after combining images `[20:10]`–`[20:18]`; edits regenerate the whole image and can shift the background `[20:18]`–`[20:21]`; FIBO 2 stays soft on distant small figures `[20:26]`–`[20:29]`, can float objects in busy scenes `[20:32]`, and can put a jacket front on a person seen from behind `[14:10]`–`[14:21]`.
- **Prompting / model behavior:** H3 Image needs better prompting about what is present and absent `[02:15]`–`[02:17]`; remove requests can fail `[20:23]`; FIBO helpers make things up `[20:38]`; `keep everything else the same` can trigger a full regeneration `[12:09]`–`[12:13]`.
- **Hardware / runtime:** H3 Image first Run loads models `[04:10]`; H3 prompt expander took about one minute `[04:33]`–`[04:37]`; FIBO helper took fifteen to twenty seconds `[08:42]` and Dev images took over twenty seconds `[11:12]`; full-size review is necessary because previews hide small mistakes `[20:40]`–`[20:45]`.
- **Licensing / access:** H3 Image has a separate license and some countries, such as those in Europe, need permission from MiniMax `[01:50]`–`[02:12]`; FIBO 2 is personal/non-commercial only unless licensed from Bria `[07:50]`–`[08:02]`.
- **Evidence timestamps:** `[01:50]`–`[02:17]`, `[04:10]`–`[04:37]`, `[07:50]`–`[08:02]`, `[12:09]`–`[12:13]`, `[14:10]`–`[14:21]`, `[20:10]`–`[20:45]`.

## Ep44

- **Quality / artifact issues:** Long diagonal stripes such as candy cane stripes can join at the edge but bend or break inside the tile because the model cannot count stripes `[11:01]`–`[11:13]`; straight stripes and plaid came out clean `[11:17]`; FLUX 2 Klein can add tiny made-up letters `[06:47]`–`[06:55]`.
- **Prompting / model behavior:** Writing `seamless` alone leaves a visible edge line `[02:10]`–`[02:26]`; the edge check only tests joins, so a cherry pattern with repeated plank stripes still passed `[03:56]`–`[04:07]`; Half-drop and Half-brick previews only work for tiles made for that layout `[03:23]`–`[03:36]`.
- **Hardware / runtime:** Unsupported models get a notice from Seamless Tile `[03:00]`–`[03:02]`; unsupported VAE usage leaves a faint line `[02:48]`–`[02:56]`; Blender requires Node Wrangler to be enabled `[10:10]`–`[10:15]`.
- **Licensing / access:** Krea 2 paid-work limit `[05:39]`–`[05:41]`; Z-Image Turbo allows any use `[05:52]`; FLUX 2 Klein is non-commercial `[06:36]`; FLUX 3 Klein requires free approval and has paid-work limits `[06:59]`–`[07:26]`.
- **Evidence timestamps:** `[02:10]`–`[02:56]`, `[03:00]`–`[04:07]`, `[05:39]`–`[05:52]`, `[06:36]`–`[07:26]`, `[10:10]`–`[10:15]`, `[11:01]`–`[11:17]`.
