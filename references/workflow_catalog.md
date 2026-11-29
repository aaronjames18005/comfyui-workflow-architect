# Workflow catalog

Every named workflow in the 44 episode notes. Snapshot date: `2026-11-29`. Use this when a user describes a desired outcome and you need to select a starting graph. Search by episode or workflow name; do not load the whole catalog when a narrow section can answer the request.

Evidence tiers follow `evidence_status.md`. A catalog entry is a proposed graph, not an importable JSON file and not a verified run. Use `wiring_format.md` for graph output and `verification_contract.md` before claiming success.

## Ep01 — ComfyUI Course - Learn ComfyUI From Scratch | Full 5 Hour Course (Ep01)
- URL: https://www.youtube.com/watch?v=HkoRkNLWQzY
- **Evidence:** `watch-reports/01_HkoRkNLWQzY_ComfyUI_Course_-_Learn_ComfyUI_From_Scratch___Full_5_Hour_Course__Ep01.md` (timestamped transcript)

### Juggernaut Reborn (ready-made workflow #1)

- **Purpose:** First ready-made workflow to test; text-to-image via checkpoint
- **Inputs:** checkpoint model, prompt, seed
- **Outputs:** generated image in output folder
- **Key settings / steps:** open from getting started folder; load checkpoint needed; refresh with R after placing model; run
- **Evidence timestamps:** [21:07], [22:33], [24:23], [25:11], [25:45]

### Load image → Image crop → Save image

- **Purpose:** Demonstrate nodes, connections, parameters without AI
- **Inputs:** uploaded image; crop X/Y/width/height
- **Outputs:** cropped image saved to output folder
- **Key settings / steps:** double-click canvas to add nodes; connect same-color image outputs/inputs; crop 512x512 from X/Y=0; save image exports
- **Evidence timestamps:** [29:21], [29:41], [31:35], [32:08], [37:54]–[38:21]

### Invert → invert → crop → save (branching)

- **Purpose:** Show workflow branches and multiple operations
- **Inputs:** one image
- **Outputs:** inverted-then-restored/cropped saved image
- **Key settings / steps:** copy nodes with Alt-drag or Ctrl+C/Ctrl+V; Ctrl+Shift+V pastes with links; two inverts restore original image; drag connection and release to get suggested nodes
- **Evidence timestamps:** [41:13]–[42:11], [42:29]–[42:57], [43:06]–[43:44]

### Math int → Preview as text (with bypass and groups)

- **Purpose:** Demonstrate parameters, preview nodes, bypass, groups
- **Inputs:** A=5, B=3, operation add; second node A from first result (8), B=3, operation multiply
- **Outputs:** 8, then 24
- **Key settings / steps:** math int with A/B/operation; preview as text; change operation to multiply; bypass node; add group
- **Evidence timestamps:** [45:15]–[48:55], [49:12]

### Load image → Image crop → Preview image / Save image

- **Purpose:** Recap basics; loading, cropping, previewing vs saving
- **Inputs:** image selected from input folder; crop X/Y/width/height
- **Outputs:** preview in node / saved image in output folder
- **Key settings / steps:** double-click canvas, search `load`, choose file, add `image crop`, connect left-to-right output to input; remove/re-add links; use `preview image` for testing or `save image` to save
- **Evidence timestamps:** [55:45]–[58:12]

### Load image → Upscale image by → Save image

- **Purpose:** Demonstrate default values and upscaling
- **Inputs:** image; upscale value; upscale method
- **Outputs:** saved upscaled image
- **Key settings / steps:** `upscale image by` default scale 1 leaves image unchanged; set to 2 doubles resolution; methods nearest exact, bilinear, area, bicubic, Lanczos
- **Evidence timestamps:** [61:15]–[62:43]

### Concatenate strings → Preview as text

- **Purpose:** Show text-node chaining for prompt building
- **Inputs:** string A, string B, delimiter
- **Outputs:** joined string displayed as text
- **Key settings / steps:** A=`home`, B=`car`; delimiter space, then comma+space; duplicate concatenate nodes and chain outputs into fields; final result `home, car, flower`
- **Evidence timestamps:** [50:26]–[52:54]

### Primitive → Concatenate / Math int

- **Purpose:** Manual values injected into fields, adapting to field type
- **Inputs:** primitive string or int
- **Outputs:** value fed into text or integer field
- **Key settings / steps:** primitive text changes type to string when connected to concatenate field; primitive int changes to integer when connected to math int; field A grayed out when linked; changing value reruns all workflows on canvas
- **Evidence timestamps:** [53:00]–[55:23]

### Three-corner crop branches

- **Purpose:** Reuse copied nodes to crop multiple regions from one image
- **Inputs:** one image; crop X/Y settings per branch
- **Outputs:** three preview images (top-left, bottom-right, bottom-left)
- **Key settings / steps:** Ctrl+C/Ctrl+Shift+V to duplicate crop+preview with links; change X/Y per branch; homework: add fourth bottom-right crop
- **Evidence timestamps:** [69:38]–[70:30]

### Model → Prompt → Latent → K Sampler → VAE Decode → Save Image

- **Purpose:** Core text-to-image generation workflow explained with photo studio analogy
- **Inputs:** model/checkpoint, positive prompt, negative prompt, width/height, sampler settings, seed
- **Outputs:** generated image saved to disk
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** [72:38]–[78:59]

### Build the same workflow from scratch

- **Purpose:** Recreate core workflow manually
- **Inputs:** Juggernaut Reborn, prompts, 512x512 latent, sampler settings
- **Outputs:** saved image
- **Key settings / steps:** double-click canvas, search `load`, select load checkpoint, add clip text encode twice, clone/Alt-drag second, connect CLIP to both, add empty latent image, add K sampler, connect model/positive/negative/latent, add VAE decode, add save image, set recommended settings, run
- **Evidence timestamps:** [80:05]–[84:50]

### Seed / prompt experiments

- **Purpose:** Show reproducibility and prompt influence
- **Inputs:** negative prompt `cat`, fixed seed
- **Outputs:** cat vs dog variations; fixed-same output
- **Key settings / steps:** changing negative prompt to "do not want a cat" can produce dog; random seed gives new photo; fixed seed with same prompt/settings repeats exact image; ComfyUI skips generation when unchanged; changing seed enables new image
- **Evidence timestamps:** [79:12]–[80:04]

### Large image size experiment

- **Purpose:** Demonstrate training-resolution mismatch
- **Inputs:** image size doubled from 512x512 and increased further
- **Outputs:** deformations, missing subject, double heads, repeated objects
- **Key settings / steps:** doubled size may not produce pet; more processing/time; bigger images not always better unless model trained for that size
- **Evidence timestamps:** [85:00]–[86:16]

### Prompt refinement experiment

- **Purpose:** Improve result with specific prompts
- **Inputs:** positive `beautiful dog`, negative `ugly`
- **Outputs:** more beautiful dog
- **Key settings / steps:** negative prompt pushes away from ugly; positive prompt more specific
- **Evidence timestamps:** [86:16]–[86:31]

### Save / organize / reload workflows

- **Purpose:** Store workflows and reuse them
- **Inputs:** workflow state, file name, optional folder prefix
- **Outputs:** .json workflow file in workflows folder or exported anywhere
- **Key settings / steps:** unsaved workflow indicator; file → save, save as, export, API; export allows desktop; JSON stores nodes, connections, settings, parameters; no images/models; refresh workflows after manual folder changes; bookmark favorites
- **Evidence timestamps:** [87:43]–[91:37]

### Image metadata workflow recovery

- **Purpose:** Recover exact generation workflow from saved image
- **Inputs:** generated image dragged onto ComfyUI canvas
- **Outputs:** workflow loaded with original seed/settings, regenerate exact image
- **Key settings / steps:** ComfyUI embeds workflow JSON in generated image; Notepad shows code at beginning followed by image data; drag robot image loads robot workflow
- **Evidence timestamps:** [91:39]–[92:44]

### Save image prefix / subfolder

- **Purpose:** Control filenames and output organization
- **Inputs:** save image prefix field
- **Outputs:** filenames like `ComfyUI_...` or `Pixar_...`; subfolder like `my images/...`
- **Key settings / steps:** default prefix `ComfyUI`; hover for formatting help including date; use `folder/` before prefix to save inside subfolder
- **Evidence timestamps:** [92:46]–[93:39]

### Disk organization tour

- **Purpose:** Explain where models/images/workflows/custom nodes go
- **Inputs:** easy install folder structure
- **Outputs:** understanding of important user-facing folders
- **Key settings / steps:** main folder contains ComfyUI, Python embedded, add-ons, batch files; ComfyUI folder contains models, input, output, custom_nodes, user
- **Evidence timestamps:** [94:22]–[98:47]

### Update / downgrade / custom node management

- **Purpose:** Keep ComfyUI updated safely and manage custom nodes
- **Inputs:** bat files, manager, add-ons/tools version switcher
- **Outputs:** updated/downgraded ComfyUI, installed/tested custom node
- **Key settings / steps:** close ComfyUI before updating; use bat files for dependencies; check command window; version switcher toggles 0.7/0.6/master; custom nodes manager installs align node as test
- **Evidence timestamps:** [98:52]–[109:08]

### Install, verify, and uninstall a custom node via manager

- **Purpose:** Demonstrate complete custom node lifecycle with Align node
- **Inputs:** Manager, custom nodes manager, selected version
- **Outputs:** Installed node, verified folder, then uninstalled node
- **Key settings / steps:** search align; click entry to see GitHub; read info/requirements; install latest version; wait for restart button; restart and confirm; search again to see uninstall button; import failed indicates failure; custom nodes folder contains node code; delete folder manually uninstalls; manager uninstall + restart removes node
- **Evidence timestamps:** [108:19]–[111:17]

### Install missing custom nodes from a downloaded workflow

- **Purpose:** Fix workflows that use custom nodes not installed locally
- **Inputs:** Downloaded workflow, manager install missing custom nodes button
- **Outputs:** Missing node list and installation option
- **Key settings / steps:** open workflow with missing nodes; if subgraphs hide missing nodes, enter subgraph via square/arrow icon; manager detects node and offers install; works for many nodes; Nunchaku needs extra dependencies/setup; instructor prefers manual installs and note nodes stating required custom nodes
- **Evidence timestamps:** [111:19]–[113:47]

### Open a template workflow and handle missing models

- **Purpose:** Show ComfyUI templates and model requirements
- **Inputs:** Templates → image generation → Z image turbo text-to-image
- **Outputs:** Missing-model message listing folders/model names/download links
- **Key settings / steps:** templates created by ComfyUI team; missing models must be downloaded and placed in correct folders; workflow should work if enough VRAM; no missing nodes in this example
- **Evidence timestamps:** [111:52]–[112:40]

### Visualize diffusion steps with primitive node and run instant

- **Purpose:** Show image formation step-by-step
- **Inputs:** Basic text-to-image workflow, fixed seed, primitive node connected to steps, steps increment
- **Outputs:** Sequence of images becoming clearer as steps increase
- **Key settings / steps:** 35 steps produced clear robot; steps=1 unclear; steps=2 subtle change; steps=3 something forming; step=4 almost a face; primitive → steps; set control_after_generate to increment; run dropdown → run instant; more steps slow generation; stop by switching back to run; ~35 recommended, some results good at ~20
- **Evidence timestamps:** [117:28]–[119:54]

### Observe diffusion using live preview

- **Purpose:** Watch low-resolution preview during generation
- **Inputs:** Settings preview option, random seed, 30 steps, larger image sizes
- **Outputs:** Preview showing noise being removed and image resolving
- **Key settings / steps:** settings → preview → live preview method = auto; random seed; steps 30; very large image can crash or be very slow; smaller but still large image updates every few seconds; preview speed influenced by sampler and scheduler; turn preview back to default because it can slow generation; F5 refresh if preview remains; refresh only current workflow, unsaved other workflows lost
- **Evidence timestamps:** [120:01]–[122:21]

### Text-to-image workflow recap

- **Purpose:** Explain workflow that starts from pure noise and text only
- **Inputs:** Model, prompt, empty latent image size, K Sampler, VAE decode
- **Outputs:** Saved generated image
- **Key settings / steps:** no input image; model holds learned info; prompt describes desired image; empty latent defines resolution; K Sampler removes noise guided by prompt; VAE decode makes visible image; save to disk; ideal for concept art, experimentation, prompt/style testing
- **Evidence timestamps:** [135:15]–[136:28]

### Image-to-image workflow

- **Purpose:** Start from existing image and control how much it changes
- **Inputs:** Load image, VAE encode, prompt, K Sampler denoise, VAE decode
- **Outputs:** Modified image close to or farther from input
- **Key settings / steps:** remove empty latent image; add load image and choose robot; drag link to create VAE encode; connect VAE to VAE encode; denoise default 1 changes image too much; 0.2 very close to original; 0.5 more robot face changes; 0.1 very similar; 0.9 big variation; preferred start ~0.7, reduce to 0.5 if too much; input image size controls output size; ComfyUI rounds to multiple of 8 (511 → 504); use upscale image node to change size
- **Evidence timestamps:** [136:28]–[141:20]

### Sampler / scheduler comparison

- **Purpose:** Show how sampler and scheduler change final image
- **Inputs:** Same prompt, seed, prompt, steps; multiple K Sampler nodes
- **Outputs:** Multiple images revealing subtle/finger-count differences
- **Key settings / steps:** fixed seed; compare default sampler/scheduler to Euler and simple scheduler; copy three nodes with Control+drag and Control+Shift+V to retain links; use three K samplers with same seed/prompt and different samplers/schedulers; differences can be small; switching schedulers alone can change five fingers vs six; add primitive step control linked to all K Sampler steps
- **Evidence timestamps:** [141:24]–[145:45]

### Sampler / scheduler step comparison with primitive control

- **Purpose:** Compare how samplers/schedulers reach usable images at different step counts
- **Inputs:** Three K Samplers with same seed/prompt, primitive node connected to steps
- **Outputs:** Multiple images showing different speeds of structure formation
- **Key settings / steps:** steps 1 similar; 3 differences; 4 clearer; 5 shapes; 6 eyes/structure; 8 middle almost fully formed; 10 most usable for concepts; 20 enough detail; some schedulers noisy while others already form shape
- **Evidence timestamps:** [145:45]–[146:28]

### Create a subgraph from an existing workflow

- **Purpose:** Collapse many nodes into one reusable block
- **Inputs:** Juggernaut text-to-image workflow; select nodes except save image/export node
- **Outputs:** One subgraph node; can unpack back to original nodes
- **Key settings / steps:** Control+drag selects nodes; convert selection to subgraph; right-click unpack subgraph; rename title; edit subgraph widgets to hide parameters; go inside via tab/icon; expose model, positive prompt, negative prompt, width, height, K Sampler parameters by dragging links from input/output dots; rename exposed widgets; verify runs
- **Evidence timestamps:** [146:51]–[151:36]

### Save a subgraph or node selection as template

- **Purpose:** Reuse custom nodes/subgraphs from any workflow
- **Inputs:** Selected subgraph/node
- **Outputs:** Template available in node templates
- **Key settings / steps:** right-click canvas → save selected as template; name it; open new workflow; right-click canvas → node templates; manage templates removes; saved template adds nodes/connections/settings; any node or combination can be template
- **Evidence timestamps:** [151:44]–[153:14]

### Nested subgraphs

- **Purpose:** Group nodes inside subgraphs or group subgraphs with other nodes
- **Inputs:** Existing subgraph plus simple nodes
- **Outputs:** New higher-level subgraph
- **Key settings / steps:** subgraphs can be inside subgraphs; links can be disconnected/removed; unpack via icon or right-click; icon indicates subgraph; dots reorder exposed widget parameters
- **Evidence timestamps:** [153:15]–[154:24]

### LoRA cake-style workflow

- **Purpose:** Modify base model behavior with small LoRA add-on
- **Inputs:** Base checkpoint, LoRA model, trigger word, prompt/robot
- **Outputs:** Robot cake when LoRA active; normal robot when bypassed
- **Key settings / steps:** open workflow 3; download cake style LoRA; place in `models/loras/SD15`; refresh with R; select LoRA; trigger word in prompt; fixed seed; bypass LoRA to compare; re-enable to see effect
- **Evidence timestamps:** [155:41]–[159:46]

### Add LoRA manually to basic text-to-image

- **Purpose:** Learn LoRA wiring between model and K Sampler
- **Inputs:** Basic workflow, LoRA loader model only
- **Outputs:** LoRA-conditioned generation
- **Key settings / steps:** add LoRA loader model only between model output and K Sampler model input; fixed seed; add trigger word `cake style`; color node blue for recognition; note node for trigger word
- **Evidence timestamps:** [159:47]–[161:17]

### Stack multiple LoRAs

- **Purpose:** Combine multiple LoRA effects
- **Inputs:** Multiple LoRA loader model only nodes
- **Outputs:** Combined LoRA influence into K Sampler
- **Key settings / steps:** alt-drag clone loader; chain output of one LoRA loader model into next; add all trigger words; avoid same LoRA twice; reduce strengths when stacking; instructor personally uses no more than three or four
- **Evidence timestamps:** [161:19]–[162:17]

### Power Lora loader workflow

- **Purpose:** Load/toggle multiple LoRAs in one RG3 node
- **Inputs:** Model, CLIP, LoRA entries
- **Outputs:** Model to K Sampler and CLIP to positive/negative prompt encoders
- **Key settings / steps:** route model and CLIP through power Lora loader; CLIP output to both prompt nodes; add multiple LoRA entries; right-click remove; show info; fetch from Civit AI; toggle all/individual; strength around 0.55–0.6 for tested LoRA
- **Evidence timestamps:** [162:48]–[164:32]

### ControlNet Canny workflow

- **Purpose:** Guide generation using bunny sketch edges
- **Inputs:** Text-to-image workflow, Canny ControlNet model, Canny preprocessor, bunny sketch image
- **Outputs:** Image following sketch structure
- **Key settings / steps:** download Canny model into `models/controlnet` organized by base model; refresh R; add Apply ControlNet, load ControlNet model, load image, AIO preprocessor set to Canny edge; preview image after preprocessor; match preprocessor and model; adjust prompt from robot to watercolor painting of bunny; reduce strength/end percent; choose seed; result follows sketch when correct Canny model selected
- **Evidence timestamps:** [167:37]–[173:34]

### ControlNet depth workflow

- **Purpose:** Preserve depth/composition of 3D text image
- **Inputs:** 3D text image, depth ControlNet model, depth preprocessor
- **Outputs:** Golden text in snow composition following depth map
- **Key settings / steps:** change model to depth; prompt `golden text in snow`; change preprocessor to depth; first use may download preprocessor model from Hugging Face; if long path error run long path enabler; depth map dark=far, light=close; output follows depth/composition
- **Evidence timestamps:** [173:38]–[175:10]

### ControlNet OpenPose workflow

- **Purpose:** Reuse a reference pose
- **Inputs:** Pose reference image, OpenPose/DW Pose ControlNet and preprocessor
- **Outputs:** Generated person with similar pose
- **Key settings / steps:** add pose image; change prompt; switch model to OpenPose; preprocessor creates colored skeleton; first use downloads model; prompts like `woman in a sumo yoga pose`, `fit woman`, without `sumo`, `businesswoman`, `warrior woman`; adjust preprocessor resolution; portrait frames produce better faces than distant people
- **Evidence timestamps:** [176:35]–[179:24]

### Find/download models from Hugging Face

- **Purpose:** Understand model sources and licenses
- **Inputs:** Hugging Face models tab, search/sort by text-to-image
- **Outputs:** Model card info, files/versions downloads
- **Key settings / steps:** sort text-to-image; check sign-in/terms/license/country availability; read model card; open files and versions; check model size/system compatibility; instructor usually includes direct model links in workflows
- **Evidence timestamps:** [182:21]–[184:04]

### Find/download models from Civitai

- **Purpose:** Use beginner-friendly model browser with type/base filters
- **Inputs:** Civitai models tab
- **Outputs:** Checkpoints, LoRAs, ControlNets filtered by base model
- **Key settings / steps:** filter by model type; filter by base model SD1.5/SDXL/Flux Dev; search Juggernaut; choose version; read info; download to correct folder; use gallery/info buttons for prompts and settings; sign in to reveal more models
- **Evidence timestamps:** [184:07]–[187:00]

### Run Z image turbo AIO workflow 5A

- **Purpose:** Use newer AIO model with few steps and strong prompt following
- **Inputs:** Z image turbo FP8 AIO, simple prompt, workflow 5A
- **Outputs:** Higher-detail robot/image
- **Key settings / steps:** download FP8 small or BF16; put in `models/checkpoints/Z image`; refresh R; select model; first run slower; use ~1024 or lower if VRAM limited; can try 1600 with newer model
- **Evidence timestamps:** [187:11]–[191:48]

### Recreate Z image turbo workflow from basic text-to-image

- **Purpose:** Convert old workflow for Z image turbo
- **Inputs:** First workflow, Z image model, empty SD3 latent, model sampling node, conditioning zero out
- **Outputs:** Working Z image turbo generation
- **Key settings / steps:** load Z image checkpoint; replace empty latent with empty SD3 latent; remove/collapse negative prompt; steps 5; CFG 1; DPM++ SDE; beta scheduler; model sampling Aura flow shift 3 inserted between model and K Sampler; conditioning zero out into negative input
- **Evidence timestamps:** [191:48]–[196:28]

### Prompt-following tests with Z image turbo

- **Purpose:** Test realistic images, complex prompts, literal detail, and seed variation
- **Inputs:** Cat with hat, detailed LLM prompts, rose/T-shirt prompt, cartoon/ninja bunny
- **Outputs:** Images following instructions closely; different seeds look similar
- **Key settings / steps:** use longer precise prompts; use ChatGPT/Gemini/local LLM for detail; explain literal details clearly; compare seed variation
- **Evidence timestamps:** [196:28]–[198:24]

### Z image turbo vs Juggernaut comparison

- **Purpose:** Compare newer model quality and instruction following
- **Inputs:** Same long prompt and fixed seed; images pasted into compare workflow; text-generation prompt; object-relationship prompt
- **Outputs:** Z image more detailed, better text, better object relationships; Juggernaut smaller/less detailed and loses instructions
- **Key settings / steps:** fixed seed; copy images; load image nodes; image comparer; text in quotes; red sphere/green cube/black car test
- **Evidence timestamps:** [198:24]–[200:14]

### AIO vs modular workflow

- **Purpose:** Compare bundled checkpoint vs split diffusion model/clip/VAE
- **Inputs:** Workflow 5A and 5B
- **Outputs:** Same image pipeline with different modularity
- **Key settings / steps:** 5A uses load checkpoint containing diffusion model, text encoder, VAE; 5B uses load diffusion model + load clip + load VAE; modular saves disk and allows swapping components; AIO easier and fewer nodes
- **Evidence timestamps:** [200:14]–[202:58]

### Download/setup modular Z image turbo components

- **Purpose:** Run modular workflow with separate components
- **Inputs:** FP8 scaled SafeTensors diffusion model, text encoder, VAE
- **Outputs:** Modular Z image workflow result
- **Key settings / steps:** main model to `models/diffusion_models/Z image`; text encoder to `models/text_encoders`; VAE to `models/vae`; refresh R; select diffusion model, clip, VAE; run
- **Evidence timestamps:** [203:17]–[206:22]

### Label model comparison images with ITools Add Text Overlay

- **Purpose:** Avoid confusion when testing many models
- **Inputs:** Generated images, ITools Add Text Overlay node
- **Outputs:** Images labeled with model/format name under or over image
- **Key settings / steps:** insert after VAE Decode before Save Image; set text, background color, font size, overlay mode; disable overlay to put text under image; copy/paste node to other workflows
- **Evidence timestamps:** [206:24]–[208:05]

### Speed/quality comparison AIO vs modular

- **Purpose:** Test load/generation speed and visual difference
- **Inputs:** Workflow 5A/5B, fixed seed 50, bottom panel timing, unload/clear cache buttons, image comparer
- **Outputs:** System-dependent speed results; slightly different images due different text encoder
- **Key settings / steps:** same settings both workflows; unload/cache clear before each run; AIO first run ~8s, second/third ~3.57s; modular loaded slower but second/third faster; on older PC modular was faster; use same text encoder for closer results
- **Evidence timestamps:** [208:05]–[210:55]

### GGUF workflow 5C

- **Purpose:** Run Z image turbo with GGUF quantized model/text encoder
- **Inputs:** Q4_K_S GGUF diffusion model, GGUF text encoder, same VAE, workflow 5C
- **Outputs:** Working result, Q4 result good; first run slower, then ~5s
- **Key settings / steps:** download Q4 model to `models/diffusion_models/Z image`; GGUF text encoder to `models/text_encoders`; VAE already in `models/vae`; refresh R; select GGUF loader models; run
- **Evidence timestamps:** [211:33]–[215:43]

### GGUF Q4 vs Q8 comparison

- **Purpose:** Compare lower and higher quantization
- **Inputs:** Fixed seed; Q4 and Q8 models; image comparer
- **Outputs:** Q8 seems clearer/fewer mistakes; Q4 good but lower quality
- **Key settings / steps:** Q8 around 7 GB; instructor has 24 GB VRAM; change only model; copy images to new workflow; rename nodes Q4/Q8; compare
- **Evidence timestamps:** [215:55]–[218:07]

### Q4 vs Q8 GGUF quality/speed comparison

- **Purpose:** Decide which GGUF quantization to keep
- **Inputs:** Q4 and Q8 Z image GGUF models, same seed/settings, bolts/object image
- **Outputs:** Q8 better details/fewer errors; Q4 smaller but slower after first run on instructor system
- **Key settings / steps:** compare side-by-side, change seeds, check bottom panel timing
- **Evidence timestamps:** [218:09]–[219:37]

### Adapt AIO workflow 5A into modular workflow 5B

- **Purpose:** Replace load checkpoint with separate diffusion model, clip, VAE
- **Inputs:** workflow 5A, Z image model, text encoder, VAE
- **Outputs:** working modular text-to-image workflow
- **Key settings / steps:** add load diffusion model, load clip, load VAE; type Lumina 2; reconnect model/clip/VAE; delete load checkpoint
- **Evidence timestamps:** [219:40]–[221:33]

### Convert modular workflow into GGUF workflow 5C

- **Purpose:** Run lower-VRAM GGUF models/text encoder
- **Inputs:** 5B workflow, GGUF U-Net loader, GGUF text encoder, union/VAE as needed
- **Outputs:** working Z image workflow with GGUF components
- **Key settings / steps:** replace load diffusion model with U-Net loader GGUF; replace load clip with CLIP loader GGUF; set type Lumina 2; reconnect
- **Evidence timestamps:** [221:34]–[223:04]

### FP8 / FP16 / FP8 scaled / GGUF Q8 comparison

- **Purpose:** Decide which Z image format to keep
- **Inputs:** portrait, Viking, bunny prompts, same seed/settings
- **Outputs:** FP8 close to FP16, FP8 scaled close to FP8, Q8 slightly clearer; differences subtle
- **Key settings / steps:** image comparer; note text encoder differences; choose faster/smaller when quality close
- **Evidence timestamps:** [223:46]–[225:41]

### Batch generation in empty latent

- **Purpose:** Generate multiple images per run
- **Inputs:** batch value in empty latent
- **Outputs:** 2, 4, or 8 images at once
- **Key settings / steps:** batch default 1; higher batch uses more VRAM; faster if GPU can handle; inspect output folder; right-click save
- **Evidence timestamps:** [225:41]–[227:37]

### Batch count from run options

- **Purpose:** Run workflow multiple times without increasing latent batch VRAM
- **Inputs:** run arrow batch count
- **Outputs:** sequential images
- **Key settings / steps:** batch count 4 = four separate runs; slower but less VRAM; compare timing
- **Evidence timestamps:** [227:37]–[228:21]

### Run modes

- **Purpose:** Auto-run workflow on changes or continuously
- **Inputs:** run on change, run instant
- **Outputs:** automated generations
- **Key settings / steps:** random seed can keep generating; fixed seed stops after one run; switch back to run to stop
- **Evidence timestamps:** [228:21]–[229:01]

### Prompt batching with iTools line loader

- **Purpose:** Generate multiple prompts in order or random order
- **Inputs:** line loader, text encoder, prompt list, seed/control after generate
- **Outputs:** one image per prompt line
- **Key settings / steps:** zero-index prompt list; randomize or increment; set batch equal to prompt count; stop after N generations
- **Evidence timestamps:** [229:01]–[231:32]

### Prompt loading from text file

- **Purpose:** Load prompts from external `prompts.txt`
- **Inputs:** iTools prompt loader, file path
- **Outputs:** random prompt from file
- **Key settings / steps:** edit file in ComfyUI/custom_nodes/ComfyUI iTools/examples; add own prompts; change path if file elsewhere; use run instant if desired
- **Evidence timestamps:** [231:32]–[233:05]

### Style templates with iTools prompt styler

- **Purpose:** Combine short prompt with predefined art style templates
- **Inputs:** base prompt, style YAML file, template name
- **Outputs:** styled image
- **Key settings / steps:** select file first, then template; `{prompt}` placeholder inserts user prompt; positive/negative prompts in YAML
- **Evidence timestamps:** [233:08]–[237:57]

### Multi-style random combination with prompt styler extra

- **Purpose:** Combine multiple style files/templates randomly or manually
- **Inputs:** multiple files/templates, optional preview as text
- **Outputs:** unexpected style combinations
- **Key settings / steps:** set files/templates to random or choose manually; use `used templates` output to inspect
- **Evidence timestamps:** [238:01]–[240:12]

### LoRA workflow 6

- **Purpose:** Add extra training to Z image model
- **Inputs:** workflow 6, LoRA loader model only, trigger words note, LoRA file
- **Outputs:** character/object/style-specific results
- **Key settings / steps:** download compatible LoRA; place in `models/LoRAs/Z image`; R refresh; include trigger word; set model strength
- **Evidence timestamps:** [240:13]–[245:50]

### Z image ControlNet workflow 7

- **Purpose:** Control generated images with depth/canny/pose using union ControlNet patch
- **Inputs:** input image, model patch loader, AIO/preprocessor, diff synth ControlNet, prompt
- **Outputs:** generated image following edges/depth/pose
- **Key settings / steps:** model patch to `models/model_patches`; preprocessor to correct format; strength 0.8; VAE to VAE decode; compare output
- **Evidence timestamps:** [245:51]–[253:50]

### Recreate Z image ControlNet from workflow 5A

- **Purpose:** Practice building ControlNet workflow manually
- **Inputs:** workflow 5A, Qwen image diff synth ControlNet, model patch loader, load image, AIO preprocessor
- **Outputs:** working ControlNet setup
- **Key settings / steps:** connect model through ControlNet node to K Sampler; add union model patch; add image preprocessor; connect processed image to ControlNet; add preview; adjust prompt/size
- **Evidence timestamps:** [250:54]–[253:50]

### ChatGPT prompt-generation API workflow

- **Purpose:** Generate long text prompts from a short instruction
- **Inputs:** short instruction string, OpenAI API model selection
- **Outputs:** string prompt via preview as text
- **Key settings / steps:** add ChatGPT API node, connect to preview as text, sign in, buy credits, refine instruction to request a single prompt
- **Evidence timestamps:** [254:38]–[258:42]

### ChatGPT prompt feeding local Z image workflow

- **Purpose:** Use API-generated prompt with local image model
- **Inputs:** ChatGPT string output, Z image turbo workflow
- **Outputs:** local image generated from API prompt
- **Key settings / steps:** copy/paste or connect string output to positive prompt; Z image likes long prompts; optional preview shows generated prompt
- **Evidence timestamps:** [258:42]–[259:52]

### Concatenate + ChatGPT prompt-template workflow

- **Purpose:** Separate editable subject from fixed prompt formula
- **Inputs:** string A subject, string B formula, ChatGPT node, preview
- **Outputs:** detailed generated prompt
- **Key settings / steps:** concatenate with comma + space delimiter; change only first prompt; save as template for reuse
- **Evidence timestamps:** [259:52]–[263:09]

### ChatGPT vision description workflow

- **Purpose:** Describe an uploaded image and use that as prompt
- **Inputs:** load image, vision-capable ChatGPT node, instruction
- **Outputs:** descriptive prompt and generated image
- **Key settings / steps:** connect image to `images` input; ask for a single descriptive prompt; run multiple seeds if needed
- **Evidence timestamps:** [263:09]–[264:13]

### Nano Banana Pro image-edit workflow

- **Purpose:** Edit an image with API image model
- **Inputs:** load image, prompt, resolution/aspect ratio, save image
- **Outputs:** edited image and optional text output
- **Key settings / steps:** choose Nano Banana Pro/Gemini 3 Pro image; set 2K and 9:16; connect save image; inspect text output
- **Evidence timestamps:** [264:13]–[267:07]

### Partner-node template workflows

- **Purpose:** Explore prebuilt API workflows
- **Inputs:** templates → partner nodes; optional load image
- **Outputs:** example workflows such as coloring sketches or product-to-video
- **Key settings / steps:** filtering by model; opening costs nothing, running costs credits
- **Evidence timestamps:** [267:07]–[268:42]

### Help/resources and error-diagnosis workflow

- **Purpose:** Find documentation, community help, and diagnose errors
- **Inputs:** workflow screenshot, hardware/OS details, error text
- **Outputs:** suggested fix, GitHub issue search, community help
- **Key settings / steps:** use custom ChatGPT, Discord, forum, Reddit, GitHub issues
- **Evidence timestamps:** [269:21]–[282:14]

## Ep02 — ComfyUI Nunchaku Tutorial: Install, Models, and Workflows Explained (Ep02)
- URL: https://www.youtube.com/watch?v=LDqD9Fp8J6g
- **Evidence:** `watch-reports/02_LDqD9Fp8J6g_ComfyUI_Nunchaku_Tutorial__Install__Models__and_Workflows_Explained__E.md` (timestamped transcript)

### Nunchaku install and workflow setup

- **Purpose:** Install Nunchaku, update dependencies, and place downloaded workflows where ComfyUI can load them.
- **Inputs:** Easy Installer/ComfyUI update BAT files, Nunchaku BAT script, Discord episode 2 workflow zip.
- **Outputs:** Working Nunchaku custom node, Nunchaku nodes in canvas search, episode 2 workflows visible in ComfyUI.
- **Key settings / steps:** Update Easy Installer and ComfyUI, run the Nunchaku BAT, verify all checks are green, download workflows from Discord, extract to `Comfy UI/user/default/workflows`, remove extra folder levels, refresh workflows panel.
- **Evidence timestamps:** [00:48]–[04:10], [04:16]–[05:55].

### Nunchaku Z image text-to-image

- **Purpose:** Generate images quickly with a Nunchaku INT4/FP4 Z image model from a text prompt.
- **Inputs:** Nunchaku Z image model, Z image text encoder, Z image VAE, prompt, sampler settings.
- **Outputs:** Generated image; test bunny output used for speed/quality comparison.
- **Key settings / steps:** Use `nunchaku loader` instead of `load diffusion model`; choose FP4 for RTX 50 series or INT4 for RTX 40/30/older; choose R-number model by quality/VRAM; place model in `models/diffusion models/Z image`, text encoder in `models/text encoders`, VAE in `models/VAE`; press R; select models; run.
- **Evidence timestamps:** [06:00]–[09:44], [10:13]–[10:47].

### Nunchaku Qwen image text-to-image

- **Purpose:** Generate illustration/stylized images with Nunchaku Qwen image and compare quality/speed with Z image.
- **Inputs:** Nunchaku Qwen image model, Qwen text encoder, Qwen VAE, prompt, K Sampler steps.
- **Outputs:** Generated image from Qwen image workflow.
- **Key settings / steps:** Use `nunchaku Qwen image loader`; load CLIP with type "Image" (as transcribed); choose 4-step version 1.0 or 8-step version 1.1; adapt K Sampler steps; place model in `models/diffusion models/Qwen`, text encoder in `models/text encoders`, VAE in `models/VAE`; add `image crop` between VAE decode and save image for exact full HD.
- **Evidence timestamps:** [10:56]–[15:58], [21:12]–[21:22].

### Nunchaku Flux 1 Dev text-to-image

- **Purpose:** Generate images with Nunchaku Flux 1 Dev because no Nunchaku Flux 2 version existed at recording time.
- **Inputs:** Nunchaku Flux model, T5/Q8 GGUF text encoder, CLIP L, Flux VAE, prompt, flux guidance, steps.
- **Outputs:** Generated image with more seed-driven variation than Z image/Qwen.
- **Key settings / steps:** Use `Nunchaku Flux Loader`; use `dual clip loader` or GGUF dual clip loader; set dual clip type to Flux; use T5 for language/long prompts and CLIP L for style/visual keywords; keep flux guidance around 2–5, default 3.5; use 20–35 steps and raise to 30–35 if blurry.
- **Evidence timestamps:** [16:05]–[20:00], [21:02]–[21:53].

## Ep03 — ComfyUI Qwen VL3: Creating Prompts from Images and Text (Ep03)
- URL: https://www.youtube.com/watch?v=1PjDwD3P67Y
- **Evidence:** `watch-reports/03_1PjDwD3P67Y_ComfyUI_Qwen_VL3__Creating_Prompts_from_Images_and_Text__Ep03_.md` (timestamped transcript)

### QwenVL text-only prompt generation

- **Purpose:** Generate a text prompt or description from text instructions without image input.
- **Inputs:** Optional text formula, QwenVL normal/safetensors model, prompt-presets dropdown, max tokens.
- **Outputs:** String response shown with `preview as text`.
- **Key settings / steps:** Use the normal QwenVL node, explicitly ask for a prompt, optionally append `only give me the prompt`, allow the first-run auto-download of 10 files, preview the string output.
- **Evidence timestamps:** [01:49]–[05:20].

### QwenVL image-to-prompt

- **Purpose:** Read an image and generate tags, descriptions, analysis, summaries, stories, or custom prompts from it.
- **Inputs:** `load image`, QwenVL node, preset formula/custom formula, optional video input.
- **Outputs:** Text description or image-generation prompt derived from the image.
- **Key settings / steps:** Connect image output to QwenVL, choose presets such as tags, detailed description, ultra detailed description, detailed analysis, video summary, or short story; use detailed/custom formulas for longer prompts; use `only give me the prompt` when needed.
- **Evidence timestamps:** [05:29]–[10:13], [12:13]–[13:31].

### QwenVL prompt-to-image handoff

- **Purpose:** Feed generated prompt text directly into an image-generation workflow such as Z image or Nunchaku.
- **Inputs:** QwenVL string response, text encoder node, Z image workflow 5A/Nunchaku workflow, image seed.
- **Outputs:** New image generated from the QwenVL prompt.
- **Key settings / steps:** Drag the string output into the text encoder input, let the text field become disabled, change seeds or fixed seed as needed; the process is prompt generation plus new image creation, not image-to-image.
- **Evidence timestamps:** [10:26]–[13:19].

### QwenVL multi-image prompt

- **Purpose:** Combine several reference images so QwenVL can describe and prompt from all of them.
- **Inputs:** Two or more images, `batch images` node, QwenVL node, custom formula.
- **Outputs:** Prompt describing multiple subjects together in one scene.
- **Key settings / steps:** Connect first image to image zero, second to image one, and so on; connect batch output to QwenVL; ask it to identify each animal and rewrite as one long prompt; add shared attributes such as a pink hat or specific outfit details.
- **Evidence timestamps:** [14:38]–[16:19].

### Paid API fallback prompt generation

- **Purpose:** Generate prompts through a paid node when local VRAM is insufficient.
- **Inputs:** Paid ChatGPT API node, different reference image, prompt formula, ComfyUI API sign-in, credits.
- **Outputs:** Prompt text copied into an image workflow such as Z image.
- **Key settings / steps:** Sign in with email or Google, verify credits, run the paid node, accept server-side VRAM use and response wait, copy the generated prompt into the downstream image workflow.
- **Evidence timestamps:** [17:40]–[19:48].

## Ep04 — AI Image Editing in ComfyUI: Flux 2 Klein (Ep04)
- URL: https://www.youtube.com/watch?v=kNap0VWP1xs
- **Evidence:** `watch-reports/04_kNap0VWP1xs_AI_Image_Editing_in_ComfyUI__Flux_2_Klein__Ep04_.md` (timestamped transcript)

### Flux 2 Klein text-to-image

- **Purpose:** Generate a new image from text using Flux 2 Klein 4B or 9B distilled models.
- **Inputs:** Flux 2 Klein diffusion model, matching Qwen 3 text encoder, Flux 2 VAE, text prompt, sampler settings.
- **Outputs:** Generated image saved with `save image`.
- **Key settings / steps:** Load diffusion model, load clip with type Flux 2, load VAE, clip text encode, use `conditioning zero out` for the negative input, use `Empty Flux 2 latent`, K Sampler at 4 steps and CFG 1, VAE decode, save image.
- **Evidence timestamps:** [05:32]–[07:43], [07:25]–[07:40].

### Flux 2 Klein one-image editing

- **Purpose:** Edit a single reference image while preserving composition, style, or character identity.
- **Inputs:** Source image, reference latent setup, Flux 2 Klein model, text edit prompt, VAE, image size controls.
- **Outputs:** Edited image with requested changes.
- **Key settings / steps:** Add two reference latent nodes, load image, `image scale to total pixels` to about 1 megapixel, VAE encode into reference latent, `get image size` to match Empty Flux 2 latent dimensions; prompt what to change first and what to keep; optionally use RG3 image compare.
- **Evidence timestamps:** [08:36]–[13:51], [13:53]–[21:09].

### Flux 2 Klein inpainting

- **Purpose:** Change only a masked area of an image while keeping the rest of the original.
- **Inputs:** Source image, mask painted in mask editor, in-painting crop/conditioning/stitch nodes, Flux 2 Klein model, prompt.
- **Outputs:** Original image with only the masked region replaced.
- **Key settings / steps:** Right-click loaded image → open in mask editor; paint with mask option and opacity 1, slightly larger than exact area; in-painting crop adds context around mask; save mask creates clip space folder; stitch node resizes generated crop and places it behind masked image.
- **Evidence timestamps:** [21:24]–[25:50].

### Flux 2 Klein multi-image editing

- **Purpose:** Use up to four reference images to guide an edit.
- **Inputs:** Two to four reference images, reference latent nodes, Flux 2 Klein model, manual latent size controls, prompt.
- **Outputs:** Edited image combining references.
- **Key settings / steps:** Connect multiple reference images through reference latent setup; set output size manually because input ratios and sizes may differ; use for logo/collar/product examples; expect lower reliability than single-image editing.
- **Evidence timestamps:** [25:52]–[27:37].

## Ep05 — How to Upscale Images in ComfyUI (Ep05)
- URL: https://www.youtube.com/watch?v=BRHodz0_Uc4
- **Evidence:** `watch-reports/05_BRHodz0_Uc4_How_to_Upscale_Images_in_ComfyUI__Ep05_.md` (timestamped transcript)

### Workflow 1: plain resize upscale

- **Purpose:** Make an image larger without AI-generated detail, similar to Photoshop resize.
- **Inputs:** Source image, `upscale image by node` scale factor.
- **Outputs:** Larger saved image and before/after comparison.
- **Key settings / steps:** Load image, set upscale factor such as 4, save image, compare with RG3 image compare; runs in about 2–3 seconds and adds no details.
- **Evidence timestamps:** [01:52]–[03:16], [16:45]–[16:50].

### Workflow 2: model-based upscale

- **Purpose:** Use a trained `.pth` upscale model to enlarge and slightly sharpen an image without diffusion.
- **Inputs:** Source image, upscale model loader, upscale-by-model node, `.pth` model from upscale models folder.
- **Outputs:** Larger image with model-guessed fine details.
- **Key settings / steps:** Load model, set `scale by` according to model factor; 4x model with `scale by 1` gives 4x, 8x with `0.5` gives 4x or `0.25` gives 2x, 2x with `1` gives 2x; try different models for photos vs illustrations.
- **Evidence timestamps:** [03:22]–[06:20], [16:53]–[17:01].

### Workflow 3: Z Image Turbo diffusion upscale

- **Purpose:** Rebuild a larger image with diffusion using Z Image Turbo, an upscale model, and tiled diffusion.
- **Inputs:** Source image, Z Image Turbo model, upscale model, tiled diffusion settings, K Sampler, VAE decode tiled.
- **Outputs:** Larger generated image that stays close to the source while adding detail.
- **Key settings / steps:** Resize source down to 1 megapixel, upscale by model at `0.5` for 2x, use tiled diffusion with low-VRAM tile batch 1 and 512 tile width/height, use tiled VAE decode, tune denoise from about 0.05 to 0.4; too-high denoise creates tile seams and mistakes.
- **Evidence timestamps:** [06:24]–[09:43], [17:57]–[18:12].

### Workflow 4: Nunchaku Flux Mania diffusion upscale

- **Purpose:** Use modified Flux 1 Dev through Nunchaku for a diffusion upscale that preserves skin texture and similarity.
- **Inputs:** Nunchaku Flux Mania model matched to GPU series, two CLIP models, VAE, upscaler, source image, denoise/seed.
- **Outputs:** 2x upscaled image with improved texture in tests.
- **Key settings / steps:** Install/use Nunchaku nodes, download 50-series or 40-series-or-lower model as appropriate, use denoise around 0.8–0.9 in the workflow scheduler/sampler setup; raise scale by to 0.75 or 1 for more upscale but slower generation or crashes.
- **Evidence timestamps:** [09:48]–[11:05], [18:13]–[18:20].

### Workflow 5: SeedVR2 upscale

- **Purpose:** Upscale with SeedVR2 using its own model and VAE loaders.
- **Inputs:** Source image, SeedVR2 model, SeedVR2 VAE, resolution setting, optional blocks-to-swap and Sage Attention.
- **Outputs:** Sharper, clearer, bigger upscaled image.
- **Key settings / steps:** Install SeedVR2 via Easy Installer update or Manager, select model for VRAM level, allow first-use auto-download, set resolution for shortest edge, unload models if VRAM errors occur, use blocks to swap for less VRAM at the cost of speed.
- **Evidence timestamps:** [11:12]–[14:20], [18:20]–[18:32].

### Workflow 6: Nano Banana Pro paid API upscale

- **Purpose:** Get high-quality 4K upscales through a paid API node when local VRAM is insufficient.
- **Inputs:** Source image, Nano Banana Pro node, signed-in account, credits, prompt/resolution/aspect-ratio settings.
- **Outputs:** 4K upscaled image returned by the paid service.
- **Key settings / steps:** Sign in under settings → user, add credits if needed, keep aspect ratio `auto`, choose 4K for more detail or 2K for cheaper runs, use the default prompt or edit it; about 51 credits per run and about 1–2 minutes wait.
- **Evidence timestamps:** [14:29]–[15:54], [17:30]–[17:37].

### Workflow 7: Recraft paid creative upscale

- **Purpose:** Use a paid creative upscaler when a more imaginative version is desired.
- **Inputs:** Source image, Recraft paid node, signed-in account, credits.
- **Outputs:** Clean, detailed, realistic or creative variation of the input.
- **Key settings / steps:** Add the Recraft paid node, sign in, run with no settings, expect about 53 credits and 1–3 minutes; useful for creative detail but can add white-background imperfections.
- **Evidence timestamps:** [15:56]–[16:43], [17:41]–[17:53].

## Ep06 — ComfyUI Video Models: InfiniteTalk + Wan 2.2 + SCAIL + LTX-2 (Ep06)
- URL: https://www.youtube.com/watch?v=Z8JlJdXdVg4
- **Evidence:** `watch-reports/06_Z8JlJdXdVg4_ComfyUI_Video_Models__InfiniteTalk___Wan_2.2___SCAIL___LTX-2__Ep06_.md` (timestamped transcript)

### Wan 2.2 basic image-to-video

- **Purpose:** Animate a still image with subject motion, camera movement, and lighting described in a prompt.
- **Inputs:** High/low Wan 2.2 GGUF models, text encoder, VAE, source image, positive prompt, video size, duration.
- **Outputs:** Saved video with movement requested in the prompt.
- **Key settings / steps:** Download two GGUF models, place text encoder and VAE, refresh with `R`, use two UNet GGUF loaders and two K Sampler Advanced nodes, load image, write a detailed prompt, choose an HD-or-lower size, set 1–5 seconds, enable save output if desired.
- **Evidence timestamps:** [05:45]–[10:08], [10:31]–[12:15].

### Wan 2.2 LoRA workflow

- **Purpose:** Add LoRA-trained actions or styles to Wan 2.2 video generation.
- **Inputs:** Same Wan 2.2 models as basic workflow, high/low LoRAs, trigger words, prompt, source image.
- **Outputs:** Video influenced by the LoRA, such as the demonstrated close eye zoom.
- **Key settings / steps:** Move model nodes aside, add Load LoRA nodes between model output and model sampling, duplicate for low-noise path, bypass unused LoRA with `Control+B`, place LoRA in `models/LoRAs/Wan 2.2`, refresh, use trigger words in prompt, set short duration like 3 seconds for testing.
- **Evidence timestamps:** [12:24]–[14:27].

### Wan Animate character replacement

- **Purpose:** Replace a person in a reference video while preserving the original movement and pose.
- **Inputs:** SAM 3, detection models, Wan Animate FP8 model, five LoRAs, VAE, CLIP vision, text encoder, character image, reference video, mask prompt.
- **Outputs:** Video where the supplied character performs the reference video's movements.
- **Key settings / steps:** Download all models into specified folders, install missing nodes, match image/video ratio and composition, adjust video resolution, set mask prompt such as `person`, run, optionally keep source audio.
- **Evidence timestamps:** [15:14]–[20:32].

### Wan Animate character and background replacement

- **Purpose:** Replace both the character and the background from a reference-image style while copying video motion.
- **Inputs:** Same Wan Animate models, a character/background image such as the bunny example, reference video such as kung fu panda.
- **Outputs:** Generated video with character, background, motion, and source audio from the reference.
- **Key settings / steps:** Use the character-and-background workflow, upload image and video, keep same ratio/composition, run.
- **Evidence timestamps:** [20:34]–[21:07].

### Wan Scale cartoon/animation workflow

- **Purpose:** Animate cartoon or non-realistic characters using a real-person movement reference.
- **Inputs:** Detection models, Wan Scale FP8/BF16 model, LoRA, reused CLIP vision/text encoder, ControlNet control model, cartoon image, real-person reference video, prompt.
- **Outputs:** Cartoon character dancing or otherwise moving like the reference.
- **Key settings / steps:** Place models in diffusion models/LoRAs/ControlNet folders, refresh with `R`, load a portrait image and same-ratio real-person video, use 512-trained resolutions such as portrait 9:16, set number of people, add prompt such as `the cartoon character is dancing`, expect slow generation and possible glitches.
- **Evidence timestamps:** [21:09]–[24:58].

### InfiniteTalk 6-second talking-head workflow

- **Purpose:** Make a still character speak using a voiceover audio file.
- **Inputs:** InfiniteTalk 1.2.1 base model, LoRA, InfiniteTalk FP16 patch, audio encoder, text encoder, VAE, audio file, portrait image with visible mouth, prompt, video size/duration.
- **Outputs:** Six-second talking-head video with lip movement and generated speech motion.
- **Key settings / steps:** Place models in their folders, refresh with `R`, set audio start time and duration, load mouth-visible image, use prompt like `the woman is talking`, choose HD if VRAM allows, generate base and extension segments, enable trim to audio if needed.
- **Evidence timestamps:** [24:59]–[28:13].

### InfiniteTalk manual extension workflow

- **Purpose:** Extend talking-head videos to 7, 8, 9, or longer durations by repeating 3-second extension nodes without quality downgrade.
- **Inputs:** Existing InfiniteTalk workflow nodes, audio duration, previous-frame/batch-image links.
- **Outputs:** Longer single combined video.
- **Key settings / steps:** Select extension nodes, use `Control+Shift+V` to paste with links, connect last batch images to previous frame and image zero, enable save output only on the final video combine node, use duration groups for 6/9/11+ seconds.
- **Evidence timestamps:** [28:13]–[29:56].

### InfiniteTalk easy-extend workflow

- **Purpose:** Simplify duration selection to one click instead of enabling multiple groups.
- **Inputs:** Same InfiniteTalk workflow with RG3 node collectors, chosen duration.
- **Outputs:** Video of the selected length with other extension options automatically disabled.
- **Key settings / steps:** Select desired duration such as 9 or 20 seconds, let the workflow deactivate other options, load audio/image, match ratio, set prompt, run.
- **Evidence timestamps:** [30:01]–[31:12].

### LTX2 image-to-video with audio

- **Purpose:** Generate larger-resolution video, sometimes faster than LTX1, with built-in audio generation.
- **Inputs:** LTX2 checkpoint in checkpoints/LTX2, text encoders, latent upscale model, Gemma, image, prompt, frame count, size.
- **Outputs:** Video with audio and latent upscale pass.
- **Key settings / steps:** Put checkpoint in correct folder, refresh with `R`, upload image, match ratio, use dimensions divisible by 32, use frame counts divisible by 8 plus one extra frame at 25 FPS, describe desired motion, run sampler and upscale stages.
- **Evidence timestamps:** [31:14]–[35:48].

### LTX2 custom audio workflow

- **Purpose:** Generate a character singing or talking from custom audio.
- **Inputs:** Different LTX2 models, image, singing/talking audio, prompt, duration equal to audio length.
- **Outputs:** Video synchronized to custom audio.
- **Key settings / steps:** Download models into the correct folders, upload image and audio, use prompt like `a woman is singing`, set duration to the audio's length such as 9 seconds, run.
- **Evidence timestamps:** [35:48]–[37:18].

### SeedVR2 video upscale

- **Purpose:** Increase generated video resolution and add sharpness/detail inside ComfyUI.
- **Inputs:** Loaded video, SeedVR2 model, SeedVR2 VAE, resolution setting, attention mode.
- **Outputs:** Bigger, sharper upscaled video.
- **Key settings / steps:** Load video, select model based on VRAM, allow first-use model/VAE download, choose full-HD-or-smaller size, use SDPA if Sage Attention errors, run and compare side by side.
- **Evidence timestamps:** [37:18]–[38:40].

### Running Hub cloud workflows

- **Purpose:** Run ComfyUI video workflows in the cloud without local model downloads, node installs, or high-VRAM hardware.
- **Inputs:** Cloud workflow link, image, audio, prompt, duration, resolution, cloud tier.
- **Outputs:** Completed video saved in the cloud or downloaded manually.
- **Key settings / steps:** Open a workflow page, launch in cloud, upload required inputs, set duration and size, choose standard 24 GB or plus 48 GB, run, download via three-dot menu or save preview.
- **Evidence timestamps:** [38:43]–[44:36].

### Cloud frame-rate doubler

- **Purpose:** Smooth choppy video by doubling the frame rate.
- **Inputs:** Uploaded video, target frame rate double the source, math node multiplying by two.
- **Outputs:** Video saved at double FPS, such as 16 FPS to 32 FPS.
- **Key settings / steps:** Upload video, set target to exactly double the original instead of a nearby value, run the cloud workflow.
- **Evidence timestamps:** [44:33]–[45:26].

## Ep07 — Free AI voice in Comfy UI, Qwen3-TTS Clone Voice and Custom Voice Design (Ep07)
- URL: https://www.youtube.com/watch?v=pZgaBQpjAhI
- **Evidence:** `watch-reports/07_pZgaBQpjAhI_Free_AI_voice_in_Comfy_UI__Qwen3-TTS_Clone_Voice_and_Custom_Voice_Desi.md` (timestamped transcript)

### Workflow 1 — Custom voice with preset speaker

- **Purpose:** Generate speech from text using a preset speaker and optional voice direction ([03:04]–[03:06]).
- **Inputs:** Text to speak, preset speaker, optional voice direction, model, device, precision, language, max tokens, top P, top K, temperature, repetition penalty, attention, unload-model toggle ([03:26]–[05:15]).
- **Outputs:** Previewed audio and MP3 audio saved directly ([05:21]–[05:30]).
- **Key settings / steps:** Add text; select a speaker such as Ryan or Serena; optionally add voice direction; choose 1.7B or 0.6B model; use CUDA and BF16; reduce max new tokens to 512 for shorter/faster generation; generate multiple times for variations ([03:26]–[06:14]).
- **Evidence timestamps:** [03:04]–[06:35].

### Workflow 2 — Voice design from written description

- **Purpose:** Create a custom voice from scratch by describing how it should sound ([06:40]–[07:07]).
- **Inputs:** Text to speak and voice direction description ([06:44]–[06:50]).
- **Outputs:** Generated audio saved in the audio output folder with a configurable prefix ([07:18]–[07:41]).
- **Key settings / steps:** Replace preset-speaker selection with a voice-direction description; play with the description for unique results; set the output prefix, default “voice” ([07:07]–[07:41]).
- **Evidence timestamps:** [06:40]–[09:37].

### Workflow 3 — Voice cloning from uploaded audio

- **Purpose:** Clone a voice from a clean one-speaker audio sample ([09:38]–[09:45]).
- **Inputs:** Uploaded audio sample, optional text spoken in the sample, and target text to generate ([09:42]–[10:21]).
- **Outputs:** Speech in the cloned voice ([10:32]–[11:48]).
- **Key settings / steps:** Use a 10–20 second clean sample with one speaker and no noise or music; optionally add reference transcript text; try with and without it; adjust target text; test X-vector options if generation is slow ([09:42]–[11:28]).
- **Evidence timestamps:** [09:38]–[11:48].

### Workflow 4 — Clone a voice and save it locally

- **Purpose:** Clone a voice and save the resulting voice for reuse ([11:50]–[12:17]).
- **Inputs:** Same inputs as the previous cloning workflow, plus a voice name ([11:55]–[12:21]).
- **Outputs:** Saved voice files, including sample audio and a JSON file with reference text ([13:41]–[13:54]).
- **Key settings / steps:** Use the two extra nodes to extract and save the voice; change the voice name before saving, because the same name replaces the previous voice ([12:09]–[12:25]).
- **Evidence timestamps:** [11:50]–[13:55].

### Workflow 5 — Save a designed voice

- **Purpose:** Generate a designed voice and save it locally ([13:55]–[14:08]).
- **Inputs:** Text to speak, voice direction, output voice name ([13:58]–[14:12]).
- **Outputs:** Designed voice saved in the voices folder ([14:19]–[14:37]).
- **Key settings / steps:** Make the text speak for about 10–20 seconds for best results; set a distinct voice name; generate; if the name is unchanged, the saved voice is replaced ([14:01]–[14:26]).
- **Evidence timestamps:** [13:55]–[14:37].

### Workflow 6 — Generate with a previously saved voice

- **Purpose:** Select a saved voice and generate new speech in that voice ([14:37]–[14:53]).
- **Inputs:** Saved voice selection and text to speak ([14:44]–[14:55]).
- **Outputs:** Speech using the selected saved voice ([15:24]–[15:45]).
- **Key settings / steps:** Refresh or restart if the saved voice does not appear; device set to CUDA; max tokens reduced to 512; X vector enabled in the shown run ([14:44]–[15:24]).
- **Evidence timestamps:** [14:37]–[15:45].

### Workflow 7 — Multi-voice dialogue from saved voices

- **Purpose:** Create dialogue using two or more saved voices ([15:45]–[16:03]).
- **Inputs:** Saved voices, prompt slots, role labels, and formatted dialogue text ([16:05]–[16:50]).
- **Outputs:** Multi-speaker dialogue audio ([17:10]–[17:25]).
- **Key settings / steps:** Connect each saved voice to a prompt slot; give each voice a role such as “man” or “woman”; format dialogue as `role: text`; keep role names consistent with the dialogue; add `role three: text` for a third voice ([16:05]–[17:01]).
- **Evidence timestamps:** [15:45]–[17:39].

### Workflow 8 — Multi-voice dialogue from voice design

- **Purpose:** Generate each voice with voice-design groups, organize roles, then produce dialogue ([17:39]–[18:20]).
- **Inputs:** One voice-design group per voice, different text and voice directions, role bank, dialogue text ([17:39]–[17:57]).
- **Outputs:** Saved dialogue audio ([18:20]–[18:42]).
- **Key settings / steps:** Duplicate the voice-design group for each voice; use the role bank node to organize roles; use the VRAM cleanup node if needed and bypass it with enough VRAM ([17:45]–[19:06]).
- **Evidence timestamps:** [17:39]–[19:07].

## Ep08 — ComfyUI for Image Manipulation: Remove BG, Combine Images, Adjust Colors (Ep08)
- URL: https://www.youtube.com/watch?v=CloE39WpHg8
- **Evidence:** `watch-reports/00_CloE39WpHg8_ComfyUI_for_Image_Manipulation__Remove_BG__Combine_Images__Adjust_Colo.md` (timestamped transcript)

### Workflow — Fast group switching and navigation

- **Purpose:** Organize many workflows inside one graph and switch between them with group toggles and switches ([01:44]–[05:48]).
- **Inputs:** Canvas groups, group names, group colors, switch properties, navigation arrows ([01:59]–[05:29]).
- **Outputs:** A single graph where only the desired workflow group is active or where several groups can be enabled at once ([03:49]–[05:24]).
- **Key settings / steps:** Create a group from selected nodes; duplicate groups; rename groups; enable eye toggles in RG3 settings; add Fast Group Muter; use always-one or default restriction; use match color or match title filters; use arrows to jump between groups ([01:59]–[05:48]).
- **Evidence timestamps:** [01:44]–[05:48].

### Workflow — Basic background removal

- **Purpose:** Remove the background from one uploaded image and save a transparent PNG ([01:40]–[06:40]).
- **Inputs:** Uploaded image, background-removal model, optional blur/solid color settings ([06:22]–[07:17]).
- **Outputs:** PNG with transparent background or solid-color background ([06:29]–[07:14]).
- **Key settings / steps:** Load image; run remove background node; save image; models download automatically on first use; use alpha by default or switch to color and choose a color; right-click and fix node to reset defaults ([06:22]–[07:27]).
- **Evidence timestamps:** [01:40]–[07:29].

### Workflow — Background removal with mask output and refinement

- **Purpose:** Save the cutout image plus a mask and try mask/inversion/refinement options ([07:31]–[08:31]).
- **Inputs:** Image, background-removal node outputs, mask image, inverted output, refined foreground option ([07:31]–[08:31]).
- **Outputs:** Image without background, mask image, inverted background with a hole, refined foreground ([07:31]–[08:31]).
- **Key settings / steps:** Save mask image; remember mask images must be converted to and from mask format for nodes; invert output when the background with a hole is needed; enable refined foreground to remove a subtle one-pixel contour ([07:31]–[08:31]).
- **Evidence timestamps:** [07:31]–[08:31].

### Workflow — Batch background removal from a folder

- **Purpose:** Remove backgrounds from all images in a folder or a limited number of them ([08:33]–[10:01]).
- **Inputs:** Folder path, image cap, output prefix ([08:37]–[09:53]).
- **Outputs:** Processed images saved to the output folder ([09:50]–[10:01]).
- **Key settings / steps:** Copy the folder path from the OS address bar; paste it into Load Images From Path; set image cap to 2 for the first two images or 0 for unlimited; change output prefix; navigate saved images from the bottom-right preview ([08:45]–[09:58]).
- **Evidence timestamps:** [08:33]–[10:01].

### Workflow — Background removal with crop to object

- **Purpose:** Remove the background and crop the image to the subject instead of preserving the original full frame ([10:06]–[10:44]).
- **Inputs:** Original image with background, background-removal output ([10:06]–[10:24]).
- **Outputs:** Full-size cutout and cropped cutout sized to the object ([10:24]–[10:44]).
- **Key settings / steps:** Enable the crop-to-object node; compare original size with cropped bunny or smaller cat subject ([10:24]–[10:44]).
- **Evidence timestamps:** [10:06]–[10:46].

### Workflow — SAM 3 prompt-based selection

- **Purpose:** Use SAM 3 segmentation to select and isolate objects by text prompt ([10:48]–[12:37]).
- **Inputs:** Image containing multiple objects, prompts such as bottle, crown, helmet, or blue gems ([11:05]–[12:25]).
- **Outputs:** Image containing the selected object, plus optional crop output ([11:22]–[12:25]).
- **Key settings / steps:** Wait for SAM 3 model download on first run; enter prompt; refine prompt when multiple similar objects are selected; keep only the save or crop node needed ([10:56]–[12:32]).
- **Evidence timestamps:** [10:48]–[12:37].

### Workflow — Transparent-object background removal with SD mat

- **Purpose:** Improve removal for transparent subjects such as glass or ice ([12:39]–[13:57]).
- **Inputs:** Transparent object image, normal background-removal output, SD mat node, sensitivity/refinement settings ([12:39]–[13:55]).
- **Outputs:** Cleaner transparent subject with visible background through transparent areas ([13:29]–[13:57]).
- **Key settings / steps:** Bypass SD mat to compare normal removal; enable SD mat; download model on first run; preview transparency with a purple save-node background; adjust sensitivity; turn off transparency if not wanted ([12:52]–[13:57]).
- **Evidence timestamps:** [12:39]–[13:57].

### Workflow — Combine foreground over background

- **Purpose:** Place a transparent foreground object over a background image like Photoshop layers ([14:02]–[15:53]).
- **Inputs:** Foreground image, background image, RMBG Load Image node, image combine node, scale, X/Y position ([14:02]–[15:43]).
- **Outputs:** Composite image with the object positioned over the background ([14:46]–[15:43]).
- **Key settings / steps:** Rename load nodes as foreground and background; remove background from foreground; combine with background; use scale 1.5 for larger or 0.5 for smaller; use X/Y position; switch to run on change for live positioning, then switch back ([14:07]–[15:43]).
- **Evidence timestamps:** [14:02]–[15:53].

### Workflow — Transparent-object combine

- **Purpose:** Repeat foreground/background compositing for transparent objects using SD mat ([15:55]–[16:54]).
- **Inputs:** Transparent foreground, background, SD mat node, scale/resize settings ([15:55]–[16:54]).
- **Outputs:** Transparent object composited over the background and ready for AI editing ([16:05]–[16:54]).
- **Key settings / steps:** Enable SD mat for transparent objects; bypass it for non-transparent objects; adjust position and scale; set the longest-side resize value for a specific size ([16:01]–[16:54]).
- **Evidence timestamps:** [15:55]–[16:54].

### Workflow — Advanced image blending

- **Purpose:** Use another node pack for blending with more controls than the simple combine node ([16:56]–[18:05]).
- **Inputs:** Background, foreground with removed background, blend/merge node, rotate, scale, aspect ratio, mirror, opacity, blending modes ([16:56]–[18:02]).
- **Outputs:** Composite image with advanced layer effects and textures ([17:17]–[18:05]).
- **Key settings / steps:** Feed background first and foreground second; merge them; adjust rotation, aspect ratio, mirror, opacity, and Photoshop-style blending modes; use before or after AI generation for textures and overlays ([17:05]–[18:05]).
- **Evidence timestamps:** [16:56]–[18:05].

### Workflow — Image comparison

- **Purpose:** Compare before/after images with sliders, circle previews, side-by-side labels, and size-base controls ([18:07]–[19:35]).
- **Inputs:** Two images, optional text labels, label colors, background, size-base settings ([18:09]–[19:33]).
- **Outputs:** Interactive comparison or presentation-style side-by-side image ([18:32]–[19:35]).
- **Key settings / steps:** Use RG3 image compare for slider comparison; use iTools image compare for circle preview or A/B keys; use a text image comparer for presentations; adjust text, color, background, and size base ([18:13]–[19:35]).
- **Evidence timestamps:** [18:07]–[19:37].

### Workflow — Image stitch

- **Purpose:** Place images next to each other in one combined image ([19:39]–[20:41]).
- **Inputs:** Two or four images, direction, spacing, spacing color, megapixel, max width/height ([19:41]–[20:41]).
- **Outputs:** Stitched horizontal/vertical image with manageable size for AI ([19:48]–[20:41]).
- **Key settings / steps:** Use the default ComfyUI image stitch for two images; use the four-image node when more images are needed; set spacing and spacing color; use megapixel or max width/height to control final size ([19:41]–[20:41]).
- **Evidence timestamps:** [19:39]–[20:44].

### Workflow — Filters and color adjustments

- **Purpose:** Apply Photoshop-like filters and color correction through nodes ([20:44]–[25:28]).
- **Inputs:** Image, effect node, image comparer, preview node, effect settings ([20:51]–[21:36]).
- **Outputs:** Filtered image preview that can be saved by right-clicking when good ([21:21]–[21:36]).
- **Key settings / steps:** Use the switch to select an effect; try soft light, Gaussian blur, HDR, skin beauty, film, color map, grain, motion blur, channel shake, halftone, invert, brightness/contrast, auto adjust, levels, exposure, shadow/highlight color, color balance, and temperature; chain nodes such as multiply paper overlay, film grain, brightness/contrast, and color balance into a reusable filter template ([21:36]–[24:19]).
- **Evidence timestamps:** [20:44]–[25:30].

### Workflow — Image transformations

- **Purpose:** Crop, rotate, flip, and transform image geometry ([25:30]–[27:00]).
- **Inputs:** Image, crop width/height and X/Y, rotation, flip, scale, mirror, aspect ratio ([25:33]–[26:55]).
- **Outputs:** Cropped, rotated, mirrored, scaled, or stretched image ([25:45]–[26:57]).
- **Key settings / steps:** Use default Image Crop for width/height/coordinates; use separate rotation and flip nodes; use the all-in-one transform node for coordinates plus mirror, scale, rotation, and aspect ratio ([25:33]–[26:57]).
- **Evidence timestamps:** [25:30]–[27:00].

### Workflow — Image scale and size control

- **Purpose:** Read image size and resize images to match AI workflow requirements ([27:00]–[29:42]).
- **Inputs:** Image, Get Image Size output, Empty Latent, maximum size, exact width/height, crop or stretch option, scale factor, megapixels, device, resize method ([27:03]–[29:39]).
- **Outputs:** Image at original size, maximum size, exact size, scaled size, or megapixel-target size ([27:24]–[29:39]).
- **Key settings / steps:** Connect width/height from Get Image Size into Empty Latent to generate at the same size; keep ratio for maximum size; crop to center for exact size instead of stretching; upscale by 1.5, 1.2, or 2; target 1–2 megapixels; choose CPU/GPU and a supported resize method ([27:19]–[29:39]).
- **Evidence timestamps:** [27:00]–[29:42].

### Workflow — LaMa object removal

- **Purpose:** Remove selected objects from an image using a mask and large mask inpainting ([29:42]–[31:13]).
- **Inputs:** Image, LaMa remover node, painted mask, remover settings ([29:44]–[30:38]).
- **Outputs:** Image with masked objects removed ([30:17]–[31:06]).
- **Key settings / steps:** Right-click image and open mask editor; zoom with mouse wheel; adjust brush size; paint object; save mask; run workflow; edit mask and try settings if result is smudged ([30:01]–[31:06]).
- **Evidence timestamps:** [29:42]–[31:13].

### Workflow — Full product composite with Flux edit and final corrections

- **Purpose:** Build a chained product-photo workflow that composites a product, AI-edits it, adds further edits, and applies final color corrections ([31:13]–[34:40]).
- **Inputs:** Background image, product image, background removal, image blend, Flux edit group, prompts, fixed seed, later edit groups, final correction group ([31:20]–[33:14]).
- **Outputs:** Finished edited product image with shadows, cap, label, warning light, color changes, and final filters ([31:53]–[33:14]).
- **Key settings / steps:** Remove product background and blend onto background; enable Flux edit group after positioning; connect prior composite into the edit workflow; use fixed seed so later groups continue from the current result; change prompts for shadows, labels, warning lights, and flower color; enable final color correction group; reuse the same model across groups to limit VRAM ([31:20]–[33:14]).
- **Evidence timestamps:** [31:13]–[34:40].

## Ep09 — FLUX.2 Klein 9B KV: Speed and Image Consistency in ComfyUI (Ep09)
- URL: https://www.youtube.com/watch?v=H63glyD3Tkw
- **Evidence:** `watch-reports/00_H63glyD3Tkw_FLUX.2_Klein_9B_KV__Speed_and_Image_Consistency_in_ComfyUI__Ep09_.md` (timestamped transcript)

### Basic reference-image edit / background replacement

- **Purpose:** Use the KV model to replace a background or subject in a single reference image ([02:45]–[04:12]).
- **Inputs:** Loaded image such as a bunny, a text prompt, model/CLIP/VAE, KV node, and about 1-megapixel image scaling ([02:45]–[04:01]).
- **Outputs:** Edited image with a new background or replaced subject, plus before/after comparison ([03:21]–[03:38]).
- **Key settings / steps:** Download models, refresh definitions, load models, load image, enter prompt, connect KV node after model load and before K Sampler, keep the image near 1 megapixel, generate multiple times ([02:49]–[04:38]).
- **Evidence timestamps:** [02:45]–[04:38].

### Custom-ratio workflow

- **Purpose:** Generate the edit at any chosen aspect ratio instead of inheriting the reference image size ([04:59]–[06:02]).
- **Inputs:** Resolution selector node, custom ratio, megapixel value, and empty latent ([05:09]–[05:32]).
- **Outputs:** Wide, ultrawide, 1.5-megapixel, and 4:3 edited images ([05:34]–[06:02]).
- **Key settings / steps:** Remove the get-image-size path, add the built-in resolution selector, connect it to the empty latent, choose ratio and megapixels, and generate ([05:01]–[05:49]).
- **Evidence timestamps:** [04:59]–[06:02].

### Inpaint workflow

- **Purpose:** Change only a masked part of a portrait while keeping the rest identical ([06:08]–[07:42]).
- **Inputs:** Portrait, mask painted in the mask editor, extend factor, and a prompt such as adding a pearl necklace ([06:13]–[07:11]).
- **Outputs:** Portrait with the masked area changed, for example a pearl or gold necklace, with the face unchanged ([07:14]–[07:38]).
- **Key settings / steps:** Right-click image to open in mask editor, choose brush size, mask slightly larger than the target, save mask, set extend factor for context, change prompt, rerun for alternatives ([06:15]–[07:38]).
- **Evidence timestamps:** [06:08]–[07:42].

### Outpaint workflow

- **Purpose:** Expand a square image to a wider or portrait ratio while filling new space with a coherent background ([07:44]–[09:49]).
- **Inputs:** Original image, chosen ratio, image pad node producing gray bars, and a background prompt ([07:56]–[08:24]).
- **Outputs:** Wider or portrait image with the bars replaced by generated background ([08:26]–[09:13]).
- **Key settings / steps:** Select ratio, run the image pad node, prompt for a coherent background or explicitly add missing details such as snowflakes, optionally raise megapixels, or replace the pad node with a pre-made colored-rectangle image ([08:02]–[09:49]).
- **Evidence timestamps:** [07:44]–[09:49].

### Two-image editing workflow

- **Purpose:** Combine two reference images, such as a dog and a logo or a dog and a sketch, in one generation ([09:49]–[12:24]).
- **Inputs:** Two loaded images scaled to about 1 megapixel, encoded with duplicated reference latent nodes for positive and negative prompts, a ratio, and a prompt describing the interaction ([09:52]–[10:27]).
- **Outputs:** Dog with a logo collar, style-transferred dog, dog on a black background, or other combined results ([10:27]–[12:24]).
- **Key settings / steps:** Duplicate reference latent nodes for each image, describe both subjects and the desired result in the prompt, add exclusions when unwanted objects appear, and try several seeds ([09:56]–[12:11]).
- **Evidence timestamps:** [09:49]–[12:24].

### Pose-transfer prompt workflow

- **Purpose:** Transfer a pose from a reference figure to a different subject by getting a detailed prompt from another AI ([12:26]–[14:45]).
- **Inputs:** Screenshots or separate uploads of the two images, a chat AI such as ChatGPT or Gemini or a Qwen VL node, and a request for an instructive prompt ([12:30]–[13:49]).
- **Outputs:** A long detailed prompt that keeps the pose more consistently, with better results after rerunning for different hands ([13:52]–[14:38]).
- **Key settings / steps:** Mention image one or figure one and describe what is in each image, end with an explicit statement of what to show, ask the other AI to rewrite the prompt, paste it into the ComfyUI prompt, and try new seeds ([12:30]–[14:38]).
- **Evidence timestamps:** [12:26]–[14:45].

### Three- and four-image editing workflow

- **Purpose:** Combine a couple and a dog, or a man holding a dog and a woman holding a cat ([14:45]–[15:45]).
- **Inputs:** Three or four loaded reference images, an extra set of reference latent nodes per image, and a ratio suited to the subjects ([14:45]–[15:10]).
- **Outputs:** Group compositions, with occasional bad hands ([15:11]–[15:45]).
- **Key settings / steps:** Add one reference latent set per additional image, adjust ratio, accept that more subjects increase errors, and try different seeds ([14:48]–[15:24]).
- **Evidence timestamps:** [14:45]–[15:45].

### Blend-then-Flux workflow

- **Purpose:** Place a cut-out subject on a chosen background and let Flux make it fit before optional further edits ([15:46]–[18:26]).
- **Inputs:** Background image, subject image, background-removal node, blend node, position/scale controls, a switch for the Flux group, and prompts ([15:53]–[17:51]).
- **Outputs:** Subject integrated into the background with transparency, shadows and reflections, plus variants with labels, caps, and extra objects ([16:21]–[18:24]).
- **Key settings / steps:** Remove subject background, blend over chosen background, move subject with position values such as 30 instead of 50, copy/paste for multiple subjects, reduce scale for smaller copies, toggle the Flux group, and write explicit prompts including the exact number of subjects ([16:01]–[18:24]).
- **Evidence timestamps:** [15:46]–[18:26].

### Blender screenshot guidance workflow

- **Purpose:** Use a quick Blender arrangement as a composition guide for the model ([18:26]–[20:52]).
- **Inputs:** Blender screenshot pasted into a Load Image node, plus a prompt describing realism, lighting, and materials ([19:42]–[20:16]).
- **Outputs:** A rendered-looking image that keeps the rough arrangement of the 3D shapes ([20:17]–[20:31]).
- **Key settings / steps:** Download and install Blender, clear the default scene, add and move primitive shapes, optionally hide the grid, export the preview or take a screenshot, paste into the Load Image node, and refine the prompt to stop the AI adding extra shapes ([18:46]–[20:31]).
- **Evidence timestamps:** [18:26]–[20:52].

### Load 3D node workflow

- **Purpose:** Load an exported 3D model directly in ComfyUI and rotate it without keeping Blender open ([20:52]–[22:10]).
- **Inputs:** Wavefront OBJ exported from Blender, Load 3D node, Preview Image node, image scale node, and a styling prompt ([20:54]–[21:48]).
- **Outputs:** Styled images such as a robot head or alien spaceship that keep the 3D shape from different angles ([21:26]–[22:08]).
- **Key settings / steps:** Delete the Load Image node, add Load 3D, connect its image output to the scale node and a preview node, upload the OBJ, orbit with left click/mouse wheel/right click, optionally hide the grid, run, rotate, and rerun ([20:54]–[22:08]).
- **Evidence timestamps:** [20:52]–[22:10].

### Two-image outfit swap workflow

- **Purpose:** Make a woman from one image wear a dress from a second image while keeping identity, pose, and environment ([22:10]–[23:18]).
- **Inputs:** Woman image, dress image, portrait ratio, and a prompt naming both images and the required changes ([22:14]–[22:39]).
- **Outputs:** Woman wearing the red dress with a bow, then a version with purse and jeans removed, looking at the camera with hands on hips, and a white-background version ([22:40]–[23:18]).
- **Key settings / steps:** Choose portrait ratio, reference image one and image two by name, keep identity/pose/environment, add exclusions for jeans, purse, and hand placement, try other seeds, then replace the background ([22:24]–[23:18]).
- **Evidence timestamps:** [22:10]–[23:18].

## Ep10 — How to Use Fish Audio S2 Text to Speech in ComfyUI (Ep10)
- URL: https://www.youtube.com/watch?v=yUYB8p6zhoE
- **Evidence:** `watch-reports/10_yUYB8p6zhoE_How_to_Use_Fish_Audio_S2_Text_to_Speech_in_ComfyUI__Ep10_.md` (timestamped transcript)

### Fish text-to-speech workflow

- **Purpose:** Turn typed text with tags into speech with the Fish S2 model ([01:53]–[09:02]).
- **Inputs:** Speech text, tag-rich prompt, selected model, language, device, attention, seed, and keep-model-loaded setting ([03:01]–[05:05]).
- **Outputs:** MP3 files saved in the `audio` output folder with the `voice` prefix ([05:36]–[05:57]).
- **Key settings / steps:** Update Easy Installer or install the node manually, paste workflows, restart ComfyUI if needed, select the auto-download model on first run, refresh with R, then select the downloaded model and run ([00:52]–[06:40]).
- **Evidence timestamps:** [01:53]–[09:02].

### Tag-prompt preparation workflow

- **Purpose:** Get better emotional delivery by asking ChatGPT or Gemini for prompts containing Fish Audio tags ([03:18]–[08:48]).
- **Inputs:** Screenshot of the two nodes, examples of tags, and a request for tagged text ([07:27]–[07:45]).
- **Outputs:** Tagged movie-trailer or emotional prompt text that can be pasted into the node ([07:43]–[08:48]).
- **Key settings / steps:** Screenshot nodes, paste into ChatGPT or Gemini, ask for text with tags, paste the result, run several seeds, and revise if the mood is not captured ([07:27]–[08:48]).
- **Evidence timestamps:** [03:18]–[03:29]; [07:27]–[08:48].

### Voice cloning workflow

- **Purpose:** Clone a voice from an uploaded sample and make it speak new tagged text ([09:38]–[12:07]).
- **Inputs:** Downloaded model, voice sample upload, start time, duration, reference transcript, and new text with tags ([09:41]–[10:41]).
- **Outputs:** New speech in the cloned voice, such as the Pixaroma-style sample ([10:42]–[10:57]).
- **Key settings / steps:** Use the same downloaded model, upload a 10–30 second sample or a shorter AI sample, set start/duration, add the reference transcript, connect audio to reference audio input, add target text, and run ([09:41]–[11:00]).
- **Evidence timestamps:** [09:38]–[12:07].

### Multiple-speakers workflow

- **Purpose:** Generate a conversation with two or more speakers ([12:07]–[12:59]).
- **Inputs:** One voice sample per speaker, tagged speaker text, speaker count up to 10, pause duration, and reference text per speaker ([12:12]–[12:44]).
- **Outputs:** Multi-speaker dialogue such as the “What are we doing today?” sample ([12:46]–[12:59]).
- **Key settings / steps:** Load first and second voices, label each line as speaker one or speaker two, repeat for more speakers, select the model, set pauses, set speaker count, add reference text, and run ([12:14]–[12:44]).
- **Evidence timestamps:** [12:07]–[12:59].

## Ep11 — I Went Full Mad Scientist in ComfyUI - Pixaroma Nodes (Ep11)
- URL: https://www.youtube.com/watch?v=Lmxf8pK-H1k
- **Evidence:** `watch-reports/11_Lmxf8pK-H1k_I_Went_Full_Mad_Scientist_in_ComfyUI_-_Pixaroma_Nodes__Ep11_.md` (timestamped transcript)

### Install the PixARoma node pack

- **Purpose:** Get the newly created nodes into ComfyUI ([00:15]–[02:52]).
- **Inputs:** ComfyUI startup registry fetch, custom nodes manager search term “PixARoma,” optional git clone command, update easy installer bat file ([00:17]–[02:22]).
- **Outputs:** PixARoma nodes installed and visible in the manager and in the canvas node search ([00:46]–[03:02]).
- **Key settings / steps:** Let the registry fetch finish and wait for all startup tasks; search PixARoma in custom nodes manager and install; click the title for the GitHub page; if the manager fails because the node is new, run git clone in the custom nodes folder; alternatively run update easy installer to get current and future nodes and fix dependencies; press any key to exit; restart ComfyUI; turn “nodes two” off in the ComfyUI menu ([00:17]–[02:52]).
- **Evidence timestamps:** [00:15]–[02:52].

### Test a node with text output previews

- **Purpose:** Preview a node's image output and its width and height outputs ([03:05]–[03:49]).
- **Inputs:** A PixARoma node such as 3D Builder, Preview Image or Save Image, and Simple Show Text nodes ([03:05]–[03:41]).
- **Outputs:** A rendered image plus visible width and height values, or a default black image when nothing is present ([03:36]–[03:49]).
- **Key settings / steps:** Double-click the canvas and search PixARoma; add 3D Builder; connect its image to Preview Image or Save Image; connect width and height to two duplicated Simple Show Text nodes; run the workflow ([03:02]–[03:49]).
- **Evidence timestamps:** [03:02]–[03:49].

### 3D Builder feeding a Flux 9B edit workflow

- **Purpose:** Build a reference scene quickly and make it look real with an edit model ([03:49]–[09:23]).
- **Inputs:** 3D builder canvas and objects, background color or image, light settings, width and height outputs, empty latent, VAE encode, and a prompt ([03:49]–[07:15]).
- **Outputs:** A saved 3D-style reference image and the AI-edited result after the workflow runs ([07:07]–[09:23]).
- **Key settings / steps:** Use the episode-four edit workflow with Flux 9B or any edit model; delete the load image nodes and connect the builder image to VAE encode and width/height to the empty latent; select a 3D object, adjust its settings, then add it; reduce a cone to four sides for a pyramid and lower its height; change object and background colors, light angle, light height and intensity, and canvas size; pan with right mouse; save and run with the prompt “make it look real” ([05:07]–[07:15]).
- **Evidence timestamps:** [03:49]–[09:23].

### Image compare for before and after

- **Purpose:** Compare the original reference with the generated image in several modes ([07:18]–[08:08]).
- **Inputs:** Original image as image one and the VAE decode output as image two ([07:26]–[07:41]).
- **Outputs:** A slider comparison plus overlay and difference views ([07:41]–[08:08]).
- **Key settings / steps:** Add the Image Compare node; connect image one and image two; run the workflow; move the slider left/right and up/down; switch to overlay to slowly fade between images and to difference to show changed portions when images are similar ([07:18]–[08:08]).
- **Evidence timestamps:** [07:18]–[08:08].

### Image Composer with AI background removal

- **Purpose:** Compose images like Photoshop layers and then guide the edit model with the result ([09:27]–[13:28]).
- **Inputs:** Document ratio and pixel value, added images, transform and flip controls, background-removal button, eraser with brush hardness, and prompts ([09:47]–[12:46]).
- **Outputs:** A composed reference image saved to the node and the prompt-driven edited result ([11:08]–[12:47]).
- **Key settings / steps:** Reconnect the composer to VAE encode, image compare image one, and width/height; set the document ratio in document setup and adjust pixel value, applying with enter or tab; add and move images, resize from corners while keeping ratio, rotate from the top, stretch from the sides, undo a limited number of moves, duplicate or delete layers, use fit width/height and flip sliders; add a bunny, fit its height, remove its background, wait for the model download, move/rotate it, and save to node; use prompts to add shadows and make it hold the bottle; use the eraser to remove parts, then remove the eraser mask to restore them ([09:37]–[13:18]).
- **Evidence timestamps:** [09:27]–[13:28].

### Paint node for prompt-guided sketch editing

- **Purpose:** Draw or place shapes to control what the edit model produces ([13:30]–[18:03]).
- **Inputs:** Brush, opacity and brush shape, layers, fill tool, eyedropper, shapes with fill and stroke, loaded image, and prompts ([13:42]–[17:50]).
- **Outputs:** A saved painted reference and edited images such as a house in the desert, a soccer ball, and a black cat ([16:08]–[17:53]).
- **Key settings / steps:** Connect the paint image output, width and height, and image compare input; paint on layers, flatten or clear all; change document size; draw a straight line by clicking a dot then shift-clicking; use fill on closed shapes; use the eyedropper for exact colors; load an image, match the canvas ratio, and use fit buttons; add shapes on new layers and move/resize them; prompt to replace a red circle with a soccer ball and a green rectangle with a black cat ([13:30]–[17:57]).
- **Evidence timestamps:** [13:30]–[18:03].

### Image Crop node in the edit workflow

- **Purpose:** Crop a reference image to a chosen area and ratio before editing ([18:04]–[19:19]).
- **Inputs:** Loaded image, crop handles, multiple constraint, crop ratio, width/height swap, and exact-value sliders ([18:04]–[19:04]).
- **Outputs:** A cropped reference and edited results such as a red image and red hair ([18:38]–[19:17]).
- **Key settings / steps:** Reconnect the node outputs; load a bottle image; resize the crop area with the surrounding squares; constrain to a multiple such as 64 for models that like multiples of eight or 64; pick a crop ratio; swap width and height; save to the workflow and run with prompts ([18:04]–[19:17]).
- **Evidence timestamps:** [18:04]–[19:19].

### Edit a workflow label

- **Purpose:** Customize labels placed on the ComfyUI canvas ([19:19]–[20:26]).
- **Inputs:** Double-clicked label, text, fonts, font size, text color, background color, emoji, multiple lines, alignment, and a transparent-background option ([19:34]–[20:20]).
- **Outputs:** An updated label in the workflow ([19:52]–[20:20]).
- **Key settings / steps:** Double-click the label to open the edit interface; type text; try different fonts; increase font size; change text and background colors; add emoji and arrows; add multiple lines and align them; use extra sliders for appearance; choose the transparent background option ([19:34]–[20:20]).
- **Evidence timestamps:** [19:19]–[20:26].

## Ep12 — Vibe Code Your First ComfyUI Custom Node Step by Step (Ep12)
- URL: https://www.youtube.com/watch?v=oiiCkrX8hq4
- **Evidence:** `watch-reports/12_oiiCkrX8hq4_Vibe_Code_Your_First_ComfyUI_Custom_Node_Step_by_Step__Ep12_.md` (timestamped transcript)

### Understand node anatomy and where nodes are stored

- **Purpose:** Learn what custom nodes are made of and where ComfyUI loads them from ([00:14]–[03:19]).
- **Inputs:** Canvas with random nodes, custom nodes manager, ComfyUI folder, default node folders, and `custom_nodes` folders ([00:19]–[02:26]).
- **Outputs:** An understanding of pack names, node titles, inputs/outputs, widgets, `.py` files, and the required init file ([00:46]–[03:14]).
- **Key settings / steps:** Compare standard nodes on the left with installed custom nodes on the right; identify pack names in the top right; note that titles are editable but revert to the code default when recreated; distinguish input/output dots from widget controls; open the ComfyUI folder and inspect `.py` files; open `custom_nodes` and note pack folders such as ComfyUI Manager, nunchaku nodes, and Pixaroma; check for an init file and occasional `nodes` folder ([00:38]–[03:19]).
- **Evidence timestamps:** [00:14]–[03:19].

### Create a new custom node pack folder

- **Purpose:** Make a folder where the new pack and its files will live ([01:44]–[03:44]).
- **Inputs:** ComfyUI folder, `custom_nodes` folder, and chosen pack name ([01:56]–[03:39]).
- **Outputs:** A folder named with the `ComfyUI-<pack>` pattern, here `ComfyUI-Pixab Bunny` (as transcribed) ([03:26]–[03:44]).
- **Key settings / steps:** Work in a portable ComfyUI or an existing installation; open `custom_nodes`; create a new folder; add `comfy UI`, a line, and the pack name; plan to add the init file and other Python files the AI suggests ([01:46]–[03:44]).
- **Evidence timestamps:** [01:44]–[03:44].

### Choose and brief the coding AI

- **Purpose:** Pick an AI and give it enough context to generate working node code ([03:47]–[06:33]).
- **Inputs:** ChatGPT, Gemini free or pro, Claude, ComfyUI Settings → About screenshot, operating system, pack name, and node request ([03:52]–[06:10]).
- **Outputs:** An AI response with step-by-step instructions and code for the first node ([06:35]–[07:02]).
- **Key settings / steps:** Start with Gemini free if new; choose a model with code or math in its name or description; screenshot Settings → About so the AI knows the ComfyUI version and VRAM; say you have portable ComfyUI, give the OS, say you do not know how to code, and supply the pack name; request a node called “pixaf frame” (as transcribed) between Load Image and Save Image that adds a frame and outputs the image; optionally describe buttons and sliders or show a “nano banana” (as transcribed) UI mockup ([03:47]–[06:33]).
- **Evidence timestamps:** [03:47]–[06:33].

### Build the simple frame node from Gemini's two files

- **Purpose:** Create the Python node file and init file by copy-paste ([06:35]–[09:37]).
- **Inputs:** Gemini's exact filenames and code blocks, Windows file extension setting, text documents, Notepad or Notepad++ ([07:15]–[09:20]).
- **Outputs:** A node logic `.py` file and an `__init__.py` file inside the pack folder ([08:36]–[09:37]).
- **Key settings / steps:** Copy the exact filename including extension; enable Windows file name extensions; right-click → New → Text Document; select the whole name and paste the `.py` filename; confirm the extension change; open with Notepad or install Notepad++ and set it as always open; copy the code with the copy button and paste it; save; repeat with the exact init filename ending in `.py`, not `.txt`, and paste the init code that loads the node name and imports the Python file ([06:54]–[09:37]).
- **Evidence timestamps:** [06:35]–[09:37].

### Restart and test the simple node

- **Purpose:** Verify the node imports and works in a workflow ([09:40]–[11:35]).
- **Inputs:** New node, Load Image, Save Image, frame thickness and RGB color widgets ([09:47]–[11:08]).
- **Outputs:** Saved framed image in the outputs folder ([11:04]–[11:15]).
- **Key settings / steps:** Close ComfyUI and the command window; restart; check the command window for the new node and no import failed message; double-click the canvas and search for the node; add Load Image and Save Image; connect Load Image → frame node → Save Image; run; change frame thickness and colors and rerun ([09:40]–[11:35]).
- **Evidence timestamps:** [09:40]–[11:35].

### Switch to Claude Desktop and understand usage limits

- **Purpose:** Use a stronger coding model for complex nodes and bugs ([11:49]–[13:41]).
- **Inputs:** Claude Desktop installer from claude.com, Claude account, usage settings, Sonnet and Opus models, subscription choices ([12:08]–[13:41]).
- **Outputs:** A working Claude Desktop code tab with a chosen model and subscription ([12:08]–[13:41]).
- **Key settings / steps:** Search Google for Claude Desktop and make sure the link is from claude.com; install and log in; open the code tab; check settings showing usage resets every five hours plus weekly use; note $20 pro was spent in the first 20 minutes with a five-hour wait; choose Max at about $100 for much higher limits; use Sonnet for regular work because it consumes five times fewer credits and Opus for complex code or bugs ([11:49]–[13:41]).
- **Evidence timestamps:** [11:49]–[13:41].

### Prompt Claude to build the Pixa cool frames node with a plan

- **Purpose:** Generate a more complex node with a JavaScript editor through direct folder access ([13:41]–[16:21]).
- **Inputs:** `Pixa tools` folder, Claude Desktop Select Folder, plan-first prompt, frame styles wood/gold/silver, texture answers ([13:56]–[15:52]).
- **Outputs:** Generated node files inside a `.claude` workspace and then instructions after the done message ([15:56]–[16:21]).
- **Key settings / steps:** Close ComfyUI; create the Pixa tools pack folder; in Claude Desktop choose Select Folder and point it at that folder; prompt for a custom node titled “Pixa cool frames” (as transcribed), asking for a plan first, placement between Load Image and Save Image, an Open in Frame Editor button, wood/gold/silver frames, size and look controls, a save button, and the framed image on run; answer planning questions by naming the created folder, saying there are no prepared art images, choosing wood/gold/silver, and saying “do what it thinks will be best” for unknowns; allow command permissions for things inside the folder; wait for the done message ([13:41]–[16:21]).
- **Evidence timestamps:** [13:41]–[16:21].

### Fix the import failure after Claude generation

- **Purpose:** Get Claude's generated files into the folder ComfyUI actually reads ([16:44]–[17:23]).
- **Inputs:** ComfyUI command window showing import failed, screenshot, bug description, Claude permission prompt ([16:44]–[17:17]).
- **Outputs:** Node files present in the pack folder and a successful import after restart ([17:17]–[18:03]).
- **Key settings / steps:** Note that Claude generated files inside its Claude environment and did not copy them into the node folder; give a screenshot and describe what is happening; ask Claude to copy the files so ComfyUI can see them; allow the copy permission; close and reopen ComfyUI; confirm the init file, `web` folder, Python file, and JavaScript file are present ([16:44]–[17:23]).
- **Evidence timestamps:** [16:44]–[17:23].

### Use the JavaScript frame editor and refine its interface

- **Purpose:** Preview frame changes live and make the editor look and behave better ([18:00]–[21:25]).
- **Inputs:** Pixa tools node, Open in Frame Editor button, screenshot annotations, theme request, logo, settings sliders ([18:15]–[21:18]).
- **Outputs:** A framed image using saved settings that adapts to another loaded image ([21:15]–[21:25]).
- **Key settings / steps:** Delete the first simple frame node and add the Pixa tools node; run as a simple node or click Open in Frame Editor; move sliders for live preview; save settings and run; paste a screenshot and ask for a top-left title like “pixel frame editor” (as transcribed), a gray modern theme with orange accents, color codes or logo inspiration, and more realistic results; wait through apparent pauses until the done message; close ComfyUI, use the fix node option, and restart to avoid cache; review sliders for frames and inner padding, note corner radius and bevel issues, ask for more wood sliders or AI-generated wood texture and color swatches; save and run with another image ([18:00]–[21:25]).
- **Evidence timestamps:** [18:00]–[21:25].

### Publish or share a custom node pack

- **Purpose:** Make a stable node available through the manager or directly as a folder ([21:25]–[23:30]).
- **Inputs:** ComfyUI registry account, publishing nodes documentation, `pyproject.toml` (“pipro.toml” as transcribed), GitHub repository, README, version file, pack folder ([21:52]–[23:30]).
- **Outputs:** A registered node that appears in manager after version updates, or a folder another user can drop into `custom_nodes` ([21:52]–[23:30]).
- **Key settings / steps:** Sign up or log in at the ComfyUI registry; open the publishing nodes documentation and its small video tutorial; add a `pyproject.toml` file with details and a version number so changes update in ComfyUI; ask Claude for help; for unregistered sharing, give the folder to another user who places it in `custom_nodes` and starts ComfyUI; delete the Claude folder, keep the `web` folder, init file, and Python file, and optionally delete the `pi` file and `pi cache` folder; for registered packs, keep a GitHub repository and edit the version file so new versions appear in manager ([21:25]–[23:30]).
- **Evidence timestamps:** [21:25]–[23:30].

## Ep13 — ComfyUI Pixaroma Nodes Update 2: Better Composer, 3D Builder, Paint (Ep13)
- URL: https://www.youtube.com/watch?v=DnKM-Np0fFw
- **Evidence:** `watch-reports/13_DnKM-Np0fFw_ComfyUI_Pixaroma_Nodes_Update_2__Better_Composer__3D_Builder__Paint__E.md` (timestamped transcript)

### Easy Installer update and ComfyUI desktop tooling

- **Purpose:** Update Easy Installer and ComfyUI, then use the desktop window utilities before installing nodes ([00:12]–[01:45]).
- **Inputs:** Updated `update easy install` bat file, ComfyUI easy desktop shortcut or `start ComfyUI` bat file, existing ComfyUI installation ([00:12]–[00:51]).
- **Outputs:** Updated ComfyUI interface with output folder, screenshot, settings, system info, add-ons tab, and Easy Install GitHub link ([01:08]–[01:45]).
- **Key settings / steps:** Run update bat file, start ComfyUI from the shortcut or bat file, click update when prompted, allow restart, reopen if auto-open fails, resize the desktop window if needed ([00:12]–[01:05]).
- **Evidence timestamps:** [00:12]–[00:25]; [00:25]–[00:51]; [00:51]–[01:05]; [01:08]–[01:45].

### Pixaroma nodes install / update workflow

- **Purpose:** Install or update Pixaroma nodes through ComfyUI Manager, with GitHub documentation and manual-install fallback ([01:47]–[02:35]).
- **Inputs:** ComfyUI Manager custom nodes manager, search term `Pixel Roma (as transcribed)` / `Pic Saroma (as transcribed)`, internet access to GitHub page ([01:47]–[02:22]).
- **Outputs:** Updated Pixaroma node pack with rebuilt node interfaces and extra functions requested on Discord ([02:28]–[02:49]).
- **Key settings / steps:** Open custom nodes manager, search, install/update, click the node title to open its GitHub page for screenshots/descriptions, use manual install if Manager fails, double-click nodes on canvas to open them ([01:47]–[02:35]).
- **Evidence timestamps:** [01:47]–[02:00]; [02:05]–[02:12]; [02:13]–[02:22]; [02:28]–[02:35]; [02:38]–[02:49].

### Paint node sketch-to-image workflow

- **Purpose:** Sketch or paint a rough composition and use it to generate a finished image ([03:00]–[04:28]; [12:49]–[18:44]).
- **Inputs:** Paint node canvas, optional input image/new layer, brush/shape tools, canvas ratio/size, background color, prompt, Flux Klein / Flux client (as transcribed) image-edit workflow ([03:00]–[03:53]; [12:56]–[14:18]).
- **Outputs:** Generated image that follows the sketch and prompt ([04:05]–[04:28]; [14:45]–[18:44]).
- **Key settings / steps:** Connect Paint node width/height to Empty Latent, use canvas ratio and size, draw or paste an image, choose brush size/color/opacity, clear canvas as needed, prompt for the target look, run generation ([03:46]–[04:24]; [12:56]–[14:18]; [15:05]–[18:44]).
- **Evidence timestamps:** [03:00]–[03:31]; [03:46]–[04:24]; [12:49]–[13:21]; [13:23]–[14:18]; [14:45]–[18:44].

### Image compare workflow

- **Purpose:** Compare generated images or original versus generated images with the new comparison node ([03:57]–[07:10]).
- **Inputs:** Two images; comparison mode; slider orientation; optional reverse direction ([04:05]–[07:10]).
- **Outputs:** Side-by-side slider, up/down comparison, overlay, or difference preview ([04:05]–[06:44]).
- **Key settings / steps:** Plug two images into the node, use `show image one` or `show image two`, use left-right or right-left slider, up-down, overlay, or diff; change defaults directly in the node, recreate the node for new defaults after saving the workflow, or look for `Pix Aroma (as transcribed)` in application settings to find default show image settings ([04:05]–[07:10]).
- **Evidence timestamps:** [03:57]–[04:06]; [04:05]–[04:37]; [04:40]–[06:13]; [06:15]–[07:10].

### Image composer with Flux Klein

- **Purpose:** Compose multiple images, remove backgrounds, and generate a new image from the composed canvas ([04:37]–[12:47]).
- **Inputs:** One or more Load Image nodes or placeholder image inputs, composer layers, background-removal model choices, canvas size/ratio, prompt, Flux Klein workflow ([04:37]–[05:07]; [09:15]–[12:38]).
- **Outputs:** Generated image based on composed layers and prompt, potentially with transparent layer PNGs saved locally ([08:08]–[12:47]; [27:34]–[27:57]).
- **Key settings / steps:** Add images/layers, resize/move/rotate/flip/fit, adjust layer order/opacity/blending, remove background with one of three models, set canvas ratio/size, save into workflow or save to disk, run generation; keep canvas under full HD ([05:07]–[08:53]; [09:15]–[12:47]).
- **Evidence timestamps:** [04:37]–[05:21]; [05:21]–[07:07]; [07:22]–[08:43]; [08:43]–[08:53]; [09:15]–[12:47].

### Label editor workflow

- **Purpose:** Add a label on the ComfyUI canvas and edit its appearance ([19:06]–[19:36]).
- **Inputs:** Label node/header, text, colors, font size, radius, padding ([19:06]–[19:36]).
- **Outputs:** Customized label positioned on the canvas ([19:36]–[19:40]).
- **Key settings / steps:** Double-click the label header, edit text/colors/font size/radius/padding, save, move the label by dragging ([19:06]–[19:36]).
- **Evidence timestamps:** [19:06]–[19:36].

### 3D Builder composition workflow

- **Purpose:** Build a 3D scene from primitives, arrange it, save the canvas, and generate an image that follows the composition ([18:46]–[30:26]).
- **Inputs:** 3D Builder node, primitives or custom models, move/rotate/scale transforms, align/distribute tools, camera views, grid/shadow/gizmo toggles, canvas ratio/background color/background image, prompt ([20:03]–[25:31]; [28:02]–[29:24]).
- **Outputs:** Saved 3D composition and generated image inspired by that composition ([22:13]–[22:28]; [25:31]–[25:53]; [29:24]–[30:26]).
- **Key settings / steps:** Add objects, duplicate with Ctrl+D, move/rotate/scale, drop to floor, align/distribute, choose camera view or field of view, set ratio and background, save, adjust prompt, run generation; use fixed seed and detailed prompt for consistency ([20:03]–[22:28]; [22:44]–[23:57]; [25:31]–[26:12]).
- **Evidence timestamps:** [18:46]–[20:03]; [20:03]–[21:12]; [21:37]–[22:28]; [22:44]–[23:57]; [25:31]–[26:12]; [28:02]–[30:26].

### Load 3D model workflow

- **Purpose:** Import user-supplied GLB or OBJ 3D models into 3D Builder and use them in generation ([26:17]–[27:31]).
- **Inputs:** GLB or OBJ file up to 50 MB; for OBJ, MTL and image textures are also needed ([26:17]–[27:06]).
- **Outputs:** Model preview in the node, model loaded into the 3D scene, and generated image with textures after saving/adjusting prompt/running ([26:25]–[27:31]).
- **Key settings / steps:** Use `load 3D model`, select files, disable original material if materials fail, change color, delete/reload object, save, adjust prompt, run workflow ([26:17]–[27:31]).
- **Evidence timestamps:** [26:17]–[26:42]; [26:50]–[27:06]; [27:10]–[27:31].

### Transparent background save workflow

- **Purpose:** Save a generated/composed image locally with transparency for use in other projects ([27:34]–[27:57]).
- **Inputs:** Transparent background for save to disk toggle, save to disk button, generated/composed image ([27:34]–[27:46]).
- **Outputs:** Local PNG with transparent background ([27:46]–[27:57]).
- **Key settings / steps:** Enable transparent background for save to disk, use save to disk rather than normal save, expect normal save to put images into workflows where transparency is not handled well ([27:34]–[27:57]).
- **Evidence timestamps:** [27:34]–[27:57].

### Background image perspective-matching workflow

- **Purpose:** Place a 3D object into a 2D background image by matching perspective and generating a stylistically consistent result ([28:02]–[30:26]).
- **Inputs:** Square ratio, background image such as the bunny character, 3D object such as lamp post or crystal, grid/shadow toggles, transform sliders, prompt ([28:02]–[29:24]; [29:48]–[30:15]).
- **Outputs:** Generated image with a vintage lamp post or levitating emerald gem placed in the scene ([29:24]–[30:26]).
- **Key settings / steps:** Upload background image, fit/flip/move/scale it, hide or show grid, turn grid on to match one-point perspective lines toward the horizon, use Y-axis rotation slider, adjust prompt for style/object changes, save and run ([28:02]–[29:24]; [29:48]–[30:26]).
- **Evidence timestamps:** [28:02]–[28:48]; [28:55]–[29:24]; [29:35]–[30:26].

## Ep14 — Ernie Model in ComfyUI - Worth It? + New Nodes Guide (Ep14)
- URL: https://www.youtube.com/watch?v=XCgmEodQlIU
- **Evidence:** `watch-reports/14_XCgmEodQlIU_Ernie_Model_in_ComfyUI_-_Worth_It____New_Nodes_Guide__Ep14_.md` (timestamped transcript)

### Workflow — Identify ComfyUI, Easy Installer, and custom node ownership

- **Purpose:** Explain what ComfyUI, Easy Installer, and Pixel Roma nodes are, and where to report issues/suggestions ([00:15]–[01:24]; [02:28]–[05:14]).
- **Inputs:** GitHub pages, usernames/owners, node labels/titles, manager listings, custom nodes folder ([00:50]–[01:24]; [02:40]–[03:43]; [05:16]–[05:35]).
- **Outputs:** Correct understanding of ownership and correct place to report issues/discussions ([02:28]–[02:38]; [04:15]–[05:14]).
- **Key settings / steps:** Use LEGO analogy: ComfyUI core, Easy Installer setup/scripts, Pixel Roma extra nodes ([00:23]–[00:48]); check GitHub owners (comfy.org, Travis one/Ivo as transcribed, Pixel Roma) ([01:01]–[01:16]); identify custom nodes by top-right labels; core ComfyUI nodes often lack that label with exceptions ([02:46]–[03:20]); post issues on the correct repository/discussions/issues tab ([04:07]–[05:14]).
- **Evidence timestamps:** [00:15]–[05:53].

### Workflow — Update Easy Installer, ComfyUI, and use desktop/browser launcher

- **Purpose:** Keep Easy Installer, Pixel Roma nodes, and ComfyUI updated and launch with desired options ([06:12]–[08:14]).
- **Inputs:** Easy Installer update, ComfyUI update button, desktop easy icon/launcher, optional Sage/Flash Attention bat installs ([06:12]–[06:45]; [07:19]–[07:43]).
- **Outputs:** Latest scripts/nodes, updated ComfyUI, and launch in desktop or browser mode with optional attention shortcut ([06:25]–[06:30]; [07:31]–[07:52]; [08:11]–[08:14]).
- **Key settings / steps:** Update Easy Installer to get latest scripts/desktop easy and update Pixel Roma nodes to latest version ([06:12]–[06:30]); launcher shows normal or Sage Attention buttons only if installed; Flash Attention also mentioned ([06:35]–[06:57]); desktop is faster/less RAM but lacks some browser-related features; browser version opens in default browser ([06:57]–[07:25]); update ComfyUI separately and keep dependencies like NumPy/Nunchaku needs (as transcribed) ([07:31]–[07:48]); refresh/console/output behavior noted ([07:52]–[08:11]).
- **Evidence timestamps:** [06:12]–[08:14].

### Workflow — Create rich notes with Pixel Roma note node

- **Purpose:** Add and format notes in workflows using the new Pixel Roma note node ([08:16]–[14:12]).
- **Inputs:** Note node from canvas search, node color/background settings, editor controls, button/icon/grid/link settings ([09:01]–[09:05]; [09:10]–[09:37]; [12:40]–[13:56]).
- **Outputs:** Styled notes with formatted text, colors, lists, links, code blocks, separators, grids, icons, and buttons ([09:37]–[14:06]).
- **Key settings / steps:** Add "Pixabay" note (as transcribed) from double-click search; resize note; node color doubles as background for editing ([09:01]–[09:28]); use preview/code editor, bold/italic/underline/strikethrough, clear formatting, headings 1-3, text/highlight colors ([08:31]–[10:00]; [10:02]–[10:38]); use bulleted/numbered lists, HTTP links, code block with copy button, horizontal separators, grid up to 4 columns and 10 rows with optional header ([10:47]–[11:39]); change line/grid colors and icon behavior (icon takes size/color of cursor text context; delete/re-add if buggy) ([11:39]–[12:39]); insert download/page/YouTube/Discord buttons and configure label/folder/model size/link/button color ([12:40]–[13:56]).
- **Evidence timestamps:** [08:16]–[14:12].

### Workflow — Use Pixel Roma resolution node

- **Purpose:** Quickly set image ratios and sizes for AI workflows ([14:14]–[14:48]; [16:30]–[16:47]).
- **Inputs:** Resolution PixelRoma node, ratio/size selection, custom width/height, snap multiples, empty latent node ([14:20]–[14:46]; [16:38]–[16:47]).
- **Outputs:** Width and height values connected to empty latent for generation ([14:26]–[14:32]; [16:43]–[16:47]).
- **Key settings / steps:** Search for resolution Pix-A-Roma (as transcribed); click ratio then size; or set custom values and swap; preview ratio; snap to multiples like divisible by 16 or 64 for AI models ([14:17]–[14:48]); connect width-to-width and height-to-height into empty latent; default square ratio works well with most models ([16:30]–[16:52]).
- **Evidence timestamps:** [14:14]–[14:48]; [16:30]–[16:52].

### Workflow — Ernie image text-to-image in ComfyUI

- **Purpose:** Run the Ernie image workflow in ComfyUI and test its quality/speed/behavior ([14:48]–[21:54]).
- **Inputs:** Ernie GGUF diffusion model, clip/text encoder, VAE, prompt, K sampler, conditioning zero out, empty latent/resolution node, selected size/ratio ([15:04]–[16:47]).
- **Outputs:** Generated images (square by default; larger/full HD 16:9 tested) and comparison observations ([16:50]–[21:29]).
- **Key settings / steps:** Download GGUF Q8 (or smaller Q6/Q4 if low VRAM; FP16 tested but no quality improvement seen) into diffusion models/Ernie folder; download clip to text encoders; VAE to VAE folder ([15:07]–[15:57]); press R to refresh nodes and select downloaded model/clip/VAE ([15:59]–[16:15]); workflow uses prompt, K sampler, 8 steps, CFG1, conditioning zero out (no negative prompt), empty latent fed by resolution node ([16:15]–[16:47]); default square ratio; full HD 16:9 used often by creator but can cause text/layout issues ([16:47]–[17:41]; [19:53]–[20:34]); use long detailed prompts from ChatGPT/Gemini; seed variation not very big ([17:48]–[18:25]); compare with Z image Turbo, Nano Banana 2, Chat GPT images 2 (as transcribed) ([18:48]–[19:08]).
- **Evidence timestamps:** [14:48]–[21:54].

## Ep15 — Make Images React to Music in ComfyUI + ACE-Step AI Music (Ep15)
- URL: https://www.youtube.com/watch?v=uszvBj1Uiwc
- **Evidence:** `watch-reports/15_uszvBj1Uiwc_Make_Images_React_to_Music_in_ComfyUI___ACE-Step_AI_Music__Ep15_.md` (timestamped transcript)

### Z image workflow with Preview Image

- **Purpose:** Preview an image instead of saving it, then decide whether to save the result ([01:32]–[02:38]).
- **Inputs:** Output of any image-generating workflow, e.g. a Z image workflow (as transcribed), plus the Pixroma Preview Image node and its file-name prefix ([01:42]–[02:11]).
- **Outputs:** A preview only when running the workflow, or a saved image when Save to Output or Save to Disk is used ([02:11]–[02:49]).
- **Key settings / steps:** Double-click the canvas, search Preview Image, choose the one with Pixroma in the name, connect the image input and output, change the prefix for the file name, regenerate when unhappy, use Save to Output or Save to Disk to keep a result ([01:57]–[02:49]).
- **Evidence timestamps:** [01:32]–[02:49].

### Preview, crop, second preview

- **Purpose:** Judge the first generation, crop it, and judge the cropped image before saving either one ([02:51]–[03:20]).
- **Inputs:** Generated image, Preview Image node, Crop node, second Preview Image node ([02:54]–[03:09]).
- **Outputs:** First preview and second preview, each savable independently ([03:11]–[03:20]).
- **Key settings / steps:** Connect Preview Image after the generation, add a Crop node after it, add another Preview Image after the crop, run the workflow, and save only what is liked ([02:55]–[03:20]).
- **Evidence timestamps:** [02:51]–[03:20].

### Audio React image-to-video

- **Purpose:** Make one image react to music and export an MP4 from the resulting image frames ([03:22]–[07:49]).
- **Inputs:** One image and one audio file, one of a few supported audio formats, frames per second, motion, overlay, audio band, export size, Loop Safe, aspect ratio, and optional chroma shift ([03:44]–[05:19]; [06:45]–[07:06]; [09:41]–[09:46]).
- **Outputs:** An MP4 video with audio, saved in the output folder or previewed and downloaded ([07:26]–[07:42]).
- **Key settings / steps:** Add Audio React via search, Pixroma, or Add node menu; add the MP4 video-save node; connect image frames and audio; set frames per second; open the settings interface; upload one image and one audio; preview with play/pause/stop; adjust motion, overlay, audio band, export size, Loop Safe, and aspect ratio; save or preview and download ([03:22]–[07:49]).
- **Evidence timestamps:** [03:22]–[07:49].

### Audio React with Load Image and Load Audio

- **Purpose:** Replace image and audio from outside the node while keeping the Audio React settings ([07:49]–[09:18]).
- **Inputs:** Load Image node, Load Audio node, a new image such as the heart image or bunny explorer (as transcribed), and audio from the input folder ([07:56]–[09:06]).
- **Outputs:** A new video using the replacement image or song with the same settings ([08:01]–[09:06]).
- **Key settings / steps:** Add Load Image and connect image input and output; add Load Audio and connect audio; run the workflow; set aspect ratio back to the default original so the video matches the new image size; use Fix Node Recreate when default settings are wanted ([07:56]–[09:18]).
- **Evidence timestamps:** [07:49]–[09:18].

### One song, different images, assembled in a video editor

- **Purpose:** Generate several videos from the same song with different images and cut between them later ([09:18]–[09:31]).
- **Inputs:** One song, multiple images or logos and illustrations, and a video editor ([09:18]–[09:31]).
- **Outputs:** A non-static short that changes image at the chosen points ([09:27]–[09:31]).
- **Key settings / steps:** Generate with the same song for different images, then edit in a video editor to switch when the next video should start ([09:23]–[09:31]).
- **Evidence timestamps:** [09:18]–[09:31].

### CapCut twelve-video project

- **Purpose:** Build a more complex short from 12 audio-reactive videos using one constant audio track ([11:09]–[12:01]).
- **Inputs:** Load Image and Load Audio nodes, images created with AI, one constant audio file, CapCut, and about 20 minutes of editing ([11:15]–[11:36]).
- **Outputs:** A cut short that stays in sync with the music while showing only the wanted parts ([11:36]–[13:14]).
- **Key settings / steps:** Keep the audio constant and replace only the image; adjust settings where needed; generate 12 videos from the same audio; add them on different layers in CapCut; mute the audio of each video; cut the portions to keep; optionally add more effects or other AI videos ([11:17]–[11:58]).
- **Evidence timestamps:** [11:09]–[13:14].

### ACE-Step text-to-music

- **Purpose:** Create music from text with the downloaded free ACE-Step ("A-Step" as transcribed) model ([13:16]–[15:37]).
- **Inputs:** Four downloaded models, duration in seconds, fixed seed, BPM/tempo, time signature, language of lyrics, key scale, and optional lyrics ([13:30]–[15:23]).
- **Outputs:** An instrumental song when no lyrics are added, previewed in the Save Audio node and saved in the audio folder inside the output folder ([15:23]–[15:37]).
- **Key settings / steps:** Download the main model into ComfyUI/models/diffusion models/A-Step (as transcribed), both text encoders into text encoders, and the VAE into VAE; refresh ComfyUI or press R; select the models in the three nodes on the right; set duration, seed, BPM, and other settings; run without lyrics for an instrumental result ([13:30]–[15:37]).
- **Evidence timestamps:** [13:16]–[15:37].

### ACE-Step with ChatGPT-generated prompt, lyrics, key scale and BPM

- **Purpose:** Improve ACE-Step results using prompts and lyrics generated in ChatGPT or Gemini, including key scale and BPM ([16:03]–[19:09]).
- **Inputs:** Requested prompt and lyrics, D minor key scale, 140 BPM, a shorter verse with tags such as verse one (as transcribed), and a fixed seed ([16:03]–[17:09]).
- **Outputs:** A generated song with singing; the first version reads words poorly, and short verses with G major and 90 BPM are tried for a country love song ([16:03]–[20:29]).
- **Key settings / steps:** Ask ChatGPT or Gemini for a text-to-music prompt and lyrics with key scale and BPM; paste the prompt at the top of the node; set key scale to D minor and BPM to 140; ask for a shorter verse with tags like verse one (as transcribed); paste lyrics into the lyrics field; run; try another style in G major at 90 BPM with short verses; check the console for timing ([16:11]–[19:38]).
- **Evidence timestamps:** [16:03]–[20:29].

### Suno AI comparison of the same prompt and lyrics

- **Purpose:** Compare the country love song prompt and lyrics in Suno AI against the ACE-Step result ([20:35]–[21:32]).
- **Inputs:** The same prompt and lyrics used in ACE-Step ([20:35]–[20:39]).
- **Outputs:** A Suno AI version of the same song for direct listening comparison ([20:50]–[21:32]).
- **Key settings / steps:** Paste the same prompt and lyrics in Suno AI and listen to the result after the ACE-Step version ([20:35]–[21:32]).
- **Evidence timestamps:** [20:35]–[21:32].

## Ep16 — Qwen 3.5 in ComfyUI + Align Tool & Pixaroma Nodes Updates (Ep16)
- URL: https://www.youtube.com/watch?v=IEH02ZQy0zY
- **Evidence:** `watch-reports/16_IEH02ZQy0zY_Qwen_3.5_in_ComfyUI___Align_Tool___Pixaroma_Nodes_Updates__Ep16_.md` (timestamped transcript)

### Workflow: Update/install Pixel Roma nodes and episode workflows

- **Purpose:** Get the latest Pixel Roma nodes and episode workflows ready in ComfyUI [00:13]–[01:21].
- **Inputs:** Easy Installer update bat file, ComfyUI Manager custom nodes manager, git clone command, GitHub/Discord workflow downloads [00:13]–[01:17].
- **Outputs:** Updated Pixel Roma nodes and downloaded workflows available for use [00:18]–[01:21].
- **Key settings / steps:** Update Easy Installer with bat file; or update nodes from ComfyUI Manager custom nodes manager; switch to older versions if needed; if manager install fails because node is too new, clone manually from GitHub; download workflows from GitHub and Discord [00:13]–[01:17].
- **Evidence timestamps:** [00:13]–[01:21].

### Workflow: Run Flux Klein text-to-image with workflow note

- **Purpose:** Run a simple Flux Klein text-to-image workflow with new nodes and model setup guidance [01:17]–[01:57].
- **Inputs:** Flux Klein workflow, workflow note, downloaded models, model folder locations, node model selections [01:17]–[01:48].
- **Outputs:** Generated image from the Flux Klein text-to-image workflow [01:48]–[01:57].
- **Key settings / steps:** Read workflow note for needed models; download models using buttons and place in indicated folder locations; select models in corresponding nodes by checking node titles; press R to refresh node definitions so nodes see models; run workflow [01:21]–[01:57].
- **Evidence timestamps:** [01:17]–[01:57].

### Workflow: Preview/save images with updated preview node

- **Purpose:** Preview generated images and save only selected ones to output or another folder [01:57]–[02:24]; [17:19]–[17:46].
- **Inputs:** Generated image(s), preview node mode choice, save button click [01:57]–[02:15]; [17:19]–[17:46].
- **Outputs:** Images kept as preview, saved in output folder, or saved to any other chosen folder; selected batch image saved individually [02:03]–[02:21]; [17:41]–[17:46].
- **Key settings / steps:** Set preview node to act as preview image node or save image node; leave on preview and save desired images with button to output folder; optionally save to any other folder like saving images from web; for batches, preview images in node, click to enlarge, navigate with click again or left/right arrow keys, save only selected image [01:57]–[02:24]; [17:19]–[17:46].
- **Evidence timestamps:** [01:57]–[02:24]; [17:19]–[17:46].

### Workflow: Use Resolution Picks Aroma node for ratios and exact sizes

- **Purpose:** Select or create image resolutions/ratios compatible with AI models [02:24]–[03:06].
- **Inputs:** Preset resolutions, custom ratio, swap button, custom resolution pixel size [02:24]–[03:02].
- **Outputs:** Generated image at selected preset ratio, custom ratio, swapped ratio, or custom resolution [02:44]–[03:02].
- **Key settings / steps:** Choose from added resolutions including Instagram ratios; use multiples of eight for AI model compatibility; add custom ratio such as 1:2; use switch button to swap to 2:1; use custom resolution with any pixel size limited to no bigger than 4K [02:24]–[03:06].
- **Evidence timestamps:** [02:24]–[03:06].

### Workflow: Crop generated or pasted images with updated image crop node

- **Purpose:** Crop images visually or by node settings to get exact sizes or desired composition [03:06]–[04:42].
- **Inputs:** Connected image or pasted image via Control+V, crop window adjustments, node crop settings, canvas/ratio [03:06]–[04:30].
- **Outputs:** Cropped image version, including exact center-cropped size after generation [03:20]–[04:35].
- **Key settings / steps:** Input image into crop node or select node and paste with Control+V; optionally use two preview image nodes for normal and cropped versions; crop to remove extra pixels (example: eight extra pixels) for exact size; open crop window to drag corners, move crop, align crop, and save settings to node; adjust directly from node for fewer/less intuitive options; use default center crop settings to auto-adjust ratio crops [03:06]–[04:42].
- **Evidence timestamps:** [03:06]–[04:42].

### Workflow: Text-to-prompt generation with Qwen 3.5

- **Purpose:** Generate a more detailed prompt or text from input text using Qwen 3.5 [04:42]–[06:20].
- **Inputs:** Qwen 3.5 model in text encoders folder, concatenate node formula field, extra text field, seed [05:05]–[05:56].
- **Outputs:** Detailed generated text/prompt in show text preview node [05:34]–[05:43]; [06:12]–[06:20].
- **Key settings / steps:** Download Qwen 3.5 and place in text encoders folder; press R and select it in node; keep formula in concatenate first field and extra text in second field; generate text; to generate a new prompt with same inputs change seed manually; changing formula/text also triggers a new generation [05:05]–[06:20].
- **Evidence timestamps:** [04:42]–[06:20].

### Workflow: Connect Qwen prompt generation to Flux Klein workflow

- **Purpose:** Use Qwen 3.5-generated prompt as the text encoder prompt in a Flux Klein image workflow [06:20]–[08:09].
- **Inputs:** Flux Klein workflow, copied Qwen workflow nodes, generated text from show text preview or text generate node [06:28]–[07:05].
- **Outputs:** Image generated from Qwen-generated prompt through Flux Klein; subsequent runs faster when Qwen prompt is unchanged [07:23]–[07:55].
- **Key settings / steps:** Open Flux Klein workflow; copy Qwen workflow nodes and paste into Flux workflow; connect generated text to Flux Klein text encoder by dragging from top-left dot of text field or from text generate node; run workflow to generate detailed prompt then image; rerun without changing prompt to reuse prompt and generate faster new images/ratios [06:20]–[08:09].
- **Evidence timestamps:** [06:20]–[08:09].

### Workflow: Image-to-prompt generation with Qwen 3.5

- **Purpose:** Generate a prompt description from an input image using Qwen 3.5 [08:09]–[08:51].
- **Inputs:** Load image node connected to text generate node, image-description formula, image [08:27]–[08:48].
- **Outputs:** Prompt generated from the image [08:44]–[08:48].
- **Key settings / steps:** Add load image node and connect it to text generate node; change formula to describe the image instead of generating prompt from text; run to get prompt from image [08:27]–[08:51].
- **Evidence timestamps:** [08:09]–[08:51].

### Workflow: Image-to-prompt Qwen attached to Flux Klein

- **Purpose:** Create new images based on prompts generated from reference images, with optional instruction adjustments [08:51]–[11:06].
- **Inputs:** Reference image, image-to-prompt Qwen workflow attached to Flux Klein or any text-encoder workflow, resolution choice, formula, extra instructions, seeds [08:51]–[10:45].
- **Outputs:** New generated images inspired by reference image/prompt, including modified subject/style variations [09:10]–[11:06].
- **Key settings / steps:** Attach Qwen image-to-prompt workflow to Flux Klein by connecting text output to text encoder; choose resolution and generate; Qwen generates prompt description and Flux generates image; add extra instructions in formula/extra prompt (e.g., replace bunny with panda, watercolor painting); adjust ratio and try a few seeds for better results; use same model family for more similar results when applicable [08:51]–[11:06].
- **Evidence timestamps:** [08:51]–[11:06].

### Workflow: Build/customize notes with updated note node

- **Purpose:** Create personalized workflow notes with icons, colors, buttons, folder locations, grids, and help/code formats [11:11]–[14:28].
- **Inputs:** Note node, icon selections, swatch/custom colors, button settings, folder location button, grid, title/background settings, help/code format [11:31]–[14:26].
- **Outputs:** Personalized note with useful workflow/model/download information [12:47]–[14:28].
- **Key settings / steps:** Insert icons and change their color/size; delete and replace icons; change note background via swatches or custom color/code; add buttons by selecting type, text, link, size hint, then insert; edit buttons later with pencil icon; add folder location suggestion button and edit path; insert grid, set header/colors, type Excel-like, resize note to avoid scrollbar; change title and background color; check help button for icon explanations and code format; optionally use custom GPT/Gemini with text formula from custom nodes assets folder to generate format [11:31]–[14:28].
- **Evidence timestamps:** [11:11]–[14:28].

### Workflow: Use Align PixAroma front-end alignment tool

- **Purpose:** Align and resize nodes precisely on the ComfyUI canvas [14:28]–[16:07].
- **Inputs:** Align PixAroma tool icon/top bar activation, node movement/resize, zoom, settings, Shift key [14:37]–[16:02].
- **Outputs:** Nodes aligned by edges/center/resize with visible guides and snap [14:47]–[15:25].
- **Key settings / steps:** Click Align PixAroma icon near manager to activate (turns orange); move nodes to see alignment guidelines and snap; zoom in for precise control; resize nodes with guides; disable when not needed; adjust on/off and snap distance in Pixel Aroma settings; hold Shift to temporarily bypass align tool [14:28]–[16:07].
- **Evidence timestamps:** [14:28]–[16:07].

## Ep17 — ComfyUI Pixaroma Nodes: New Load Image, Notify & Utility Nodes (Ep17)
- URL: https://www.youtube.com/watch?v=dXH7Qx9pzyc
- **Evidence:** `watch-reports/17_dXH7Qx9pzyc_ComfyUI_Pixaroma_Nodes__New_Load_Image__Notify___Utility_Nodes__Ep17_.md` (timestamped transcript)

### Episode 4 Klein 1 image edit workflow with preview, save and compare updates

- **Purpose:** Demonstrate image editing with the episode 4 Klein 1 image edit workflow, including instructions to replace the background and a before/after comparison ([01:40]–[02:40]).
- **Inputs:** Episode 4 workflow, reference image, instruction to replace the background, models already downloaded or the Pixaroma downloader node, and VAE decode output ([01:40]–[02:38]).
- **Outputs:** Edited image previewed or saved and a before/after comparison ([02:32]–[04:12]).
- **Key settings / steps:** Open the episode 4 workflow; run it; delete the plain Save Image node; add the preview image Pixel Roma version (as transcribed) from VAE decode; select save to always save or use the copy/open buttons; delete the original image compare node; add the image compare Pixaroma version and reconnect VAE decode and the original in either order; compare with left to right mode ([01:40]–[04:12]).
- **Evidence timestamps:** [01:40]–[04:12].

### New Load Image with file-name and date-prefix saving

- **Purpose:** Load images with more input methods and save generations organized by source file name and date ([04:12]–[07:59]).
- **Inputs:** Load Image Pixaroma version, image from button/drag-and-drop/drop-down/clipboard, file-name output, prefix string with date tokens, save buttons ([04:12]–[07:20]).
- **Outputs:** Image saved with prefix IMG, image named bunny explorer, a folder for the year, and a folder for each day ([04:56]–[07:47]).
- **Key settings / steps:** Delete the original Load Image; search load image with an added P to find the Pixaroma version; redo the connection; use the drop-down for multiple input images; connect the file-name output to the file prefix field; use a four-letter year for 2026 or two letters for 26; use a slash to create a folder; use two capital M letters plus two small D letters for per-day folders; ask Chat GPT to write the format from a screenshot ([04:12]–[07:59]).
- **Evidence timestamps:** [04:12]–[07:59].

### Generate at the uploaded image size with the new Load Image node

- **Purpose:** Generate at the same size and ratio as the uploaded image without separate resize and get-image-size nodes ([08:03]–[08:36]).
- **Inputs:** Uploaded image, new Load Image node width and height, Empty Latent ([08:03]–[08:23]).
- **Outputs:** Image at the same size as the upload, with a few pixels difference because Empty Latent works with multiples of 16 ([08:23]–[08:36]).
- **Key settings / steps:** Delete the resize and get-image-size nodes; connect width and height directly to Empty Latent; check the ratio and size shown in the node ([08:03]–[08:58]).
- **Evidence timestamps:** [08:03]–[08:58].

### Size and ratio control options in the new Load Image node

- **Purpose:** Control generation size and ratio with megapixels, snapping, longest side, scaling, upscaling, fit inside, crop options, match aspect ratio and padding ([09:18]–[14:18]).
- **Inputs:** Resize option set to off or max megapixel value, megapixel value, snap constraint, longest-side value, scale-by value, allow upscaling toggle, fit-inside values, crop values, aspect ratio, pad color ([09:18]–[13:20]).
- **Outputs:** Resized image at the checked output size, square crop, portrait ratio, red padding at top and bottom useful for inpainting, and default values after recreating the node ([09:26]–[14:12]).
- **Key settings / steps:** Check the output before running; default 1 megapixel, 1.5 possible, usually 1 or 1.2; snap to 64 for better results; use longest side for video or image generation workflows; scale of 1 with a 64 constraint; turn off allow upscaling to avoid enlarging; fit inside gives live updates; crop options; use 16 or 8 snap when 720 is involved; match aspect ratio; pad version with color; cancel huge generations; right-click recreate node for defaults ([09:18]–[14:18]).
- **Evidence timestamps:** [09:18]–[14:18].

### Reference size versus custom resolution with switches

- **Purpose:** Switch between generating at the exact reference image size and at a custom resolution while the reference image stays unchanged ([14:20]–[17:06]).
- **Inputs:** Load Image width and height, resolution node width and height, WH node manual width and height, width/height switch nodes, Empty Latent ([14:20]–[16:27]).
- **Outputs:** Square result from the reference size, portrait result from the resolution node, and landscape result from the WH node ([15:37]–[16:55]).
- **Key settings / steps:** Add a resolution node and connect its width and height to Empty Latent; select a portrait default or custom ratio; add a switch by searching "switch" for width and height; connect the first set from Load Image and the second from the resolution node; A selects Load Image size and B selects resolution size; add another switch and a WH node to chain three sizes; rarely need more than two sizes ([14:20]–[17:06]).
- **Evidence timestamps:** [14:20]–[17:06].

### Number node int/float and save MP4 example

- **Purpose:** Feed numeric values into width and height and into a frame rate, showing why both int and float outputs are useful ([17:17]–[18:05]).
- **Inputs:** number pixel aroma node (as transcribed), int output, float output, save MP4 node, 16 frames per second, 1 2.2 workflow (as transcribed) ([17:17]–[18:05]).
- **Outputs:** Width and height integer values and a 16-FPS float value connected to save MP4 ([17:27]–[18:05]).
- **Key settings / steps:** Place number nodes for width and height; duplicate one for FPS; connect the int output for width and height; connect the float output for FPS because FPS is not an integer ([17:17]–[18:05]).
- **Evidence timestamps:** [17:17]–[18:05].

### Text node prompt into text encoder and file name

- **Purpose:** Supply a prompt from a text node and also use it as the file-name prefix ([18:07]–[18:43]).
- **Inputs:** text pixel aroma node (as transcribed), text entered by the user, text encoder, file name prefix field ([18:07]–[18:41]).
- **Outputs:** Generated image using that prompt and a saved file name containing the prompt with spaces replaced by underscores ([18:24]–[18:43]).
- **Key settings / steps:** Add the text node; drag a link from it to the text encoder; drag another link to the file name prefix; respect the 99-character limit; run the workflow ([18:07]–[18:43]).
- **Evidence timestamps:** [18:07]–[18:43].

### Image Composer and Image Crop drag-and-drop behavior

- **Purpose:** Show the updated behavior when dragging images onto Image Composer and Image Crop ([18:43]–[19:13]).
- **Inputs:** Images dragged onto the nodes, Image Composer layers, Image Crop without layers ([18:43]–[19:13]).
- **Outputs:** Composed layered image saved inside Image Composer and replaced image in Image Crop ([18:48]–[19:13]).
- **Key settings / steps:** Drag an image onto Image Composer, which opens the node and adds the image on top; press save; drag another image and move or resize it, then save; drag an image onto Image Crop to replace the existing image ([18:43]–[19:13]).
- **Evidence timestamps:** [18:43]–[19:13].

### 1 2.2 workflow frame-rate example (as transcribed)

- **Purpose:** Use a float frame-rate value for a save MP4 example in a video workflow ([17:51]–[18:05]).
- **Inputs:** Number node float output, 16 frames per second, save MP4 node ([17:51]–[18:05]).
- **Outputs:** 16 FPS supplied to save MP4 ([17:51]–[18:05]).
- **Key settings / steps:** Duplicate the number node; set 16 frames per second; connect the float output because FPS is not an integer ([17:51]–[18:05]).
- **Evidence timestamps:** [17:51]–[18:05].

### Audio React RAM check and full HD 1-minute test

- **Purpose:** Check the Audio React node help for RAM requirements and run a full HD, 1-minute example ([19:18]–[21:05]).
- **Inputs:** Audio React node, help panel, audio file length, image size, available free system RAM ([19:18]–[20:34]).
- **Outputs:** RAM estimates and a finished audio-reactive result from the test that took 44 seconds ([19:28]–[21:05]).
- **Key settings / steps:** Open the Audio React node and help; read the RAM needed for the image size and audio length; choose 15-second, 1-minute or 3-minute audio; choose a small, full HD or 2K image; keep enough free RAM; run the full HD 1-minute workflow and check the time ([19:18]–[21:02]).
- **Evidence timestamps:** [19:18]–[21:05].

## Ep18 — Gemma 4 + New ComfyUI Nodes That Make Prompting Easy! (Ep18)
- URL: https://www.youtube.com/watch?v=Q39L_gki2M0
- **Evidence:** `watch-reports/18_Q39L_gki2M0_Gemma_4___New_ComfyUI_Nodes_That_Make_Prompting_Easy___Ep18_.md` (timestamped transcript)

### Gemma 4 prompt expansion from a formula and short prompt

- **Purpose:** Have Gemma 4 turn a short prompt into a new detailed prompt according to a formula ([02:46]–[02:56]).
- **Inputs:** Gemma 4B model in the load clip node, text concatenate node with formula and prompt fields, text generate node, show text node with copy button ([01:21]–[01:44]; [02:03]–[02:46]).
- **Outputs:** Generated text that can be dragged and connected into other workflows ([02:23]–[02:37]).
- **Key settings / steps:** Place the Gemma 4B model in the text encoders folder; restart or press R; select the model; join formula and prompt with text concatenate; connect to text generate; copy result from show text; change the seed manually to rerun unchanged inputs ([01:29]–[01:44]; [02:03]–[02:46]; [03:24]–[03:42]).
- **Evidence timestamps:** [01:10]–[03:42].

### Gemma 4 prompt feeding Z Image Turbo

- **Purpose:** Generate an image from an AI-expanded prompt instead of a simple prompt ([03:42]–[04:43]).
- **Inputs:** Z Image Turbo model and updated note, Gemma 4 workflow, text generate or show text output, clip text encode node, resolution Pix Aroma node ([03:42]–[04:28]).
- **Outputs:** Generated image from the Gemma 4 prompt, with ratio and size chosen by the resolution node ([04:23]–[04:43]).
- **Key settings / steps:** Paste the Gemma workflow under the Z image workflow; connect from text generate or show text to a new clip text encode input near the top left of the field; select ratio and size; run so the prompt is generated first and the image second; optionally set preview save mode ([04:01]–[05:05]).
- **Evidence timestamps:** [03:42]–[05:36].

### Gemma 4 image-to-prompt (workflow 2A)

- **Purpose:** Have Gemma 4 look at an image and create a prompt based on it, then generate a similar image ([05:38]–[07:02]).
- **Inputs:** Load image node, formula connected into text generate, image input on text generate, Gemma 4 model, Z image workflow ([05:38]–[06:54]).
- **Outputs:** Prompt derived from the image and an image generated from that prompt ([06:34]–[07:02]).
- **Key settings / steps:** Start from the earlier workflow; use one formula without an extra prompt or place the formula directly in text generate; add and connect a load image node to the image input; connect the Gemma output to the Z image workflow; change ratio and rerun; keep the seed unchanged to reuse the same prompt ([05:51]–[07:20]).
- **Evidence timestamps:** [05:38]–[07:20].

### Gemma 4 audio transcription

- **Purpose:** Transcribe spoken words from an audio file into text ([07:20]–[07:51]).
- **Inputs:** Load audio node with a woman speaking or another audio file, audio input of text generate, Gemma 4 model ([07:20]–[07:35]).
- **Outputs:** Text of what the voice said in the audio and a new transcription for a different uploaded audio file ([07:35]–[07:51]).
- **Key settings / steps:** Load the audio file; connect it to the audio input of text generate; run; use upload to load another audio file and run again ([07:20]–[07:51]).
- **Evidence timestamps:** [07:20]–[07:51].

### Gemma 4 video prompt and frame description

- **Purpose:** Describe a video as a prompt or as a frame/scene description ([07:51]–[08:55]).
- **Inputs:** Load video node, get video components node, video input of text generate, formula adapted for video prompts or for frame descriptions ([07:51]–[08:20]; [08:40]–[08:55]).
- **Outputs:** Prompt describing the character's clothing and movement, a prompt adapted to a different video, and an actual description of frames and movement ([08:23]–[08:55]).
- **Key settings / steps:** Convert the video into an image batch without audio with get video components; connect to the video input; change the formula when a description rather than a prompt is wanted; accept that only four frames were described ([08:00]–[09:08]).
- **Evidence timestamps:** [07:51]–[09:08].

### Switch Pix-A-Roma input routing

- **Purpose:** Route one or several inputs of any type to a single output through a switch panel ([09:21]–[09:33]).
- **Inputs:** Text, images, or models connected to switch inputs; search term “switch Pix-A-Roma” ([09:33]–[09:44]; [10:24]–[10:43]).
- **Outputs:** The content of whichever single switch is enabled ([09:44]–[09:53]).
- **Key settings / steps:** Add the node and add inputs up to 32; enable only one switch; rename the detected input type labels for clarity; duplicate the node for more examples ([09:33]–[10:43]).
- **Evidence timestamps:** [09:10]–[10:43].

### Prompt stack prompt assembly

- **Purpose:** Combine several labelled text pieces into one long prompt with individual toggles ([10:43]–[11:06]).
- **Inputs:** Text fields such as a bunny/cat subject and an environment field, drag handles, add-row button, separator setting ([10:54]–[11:47]).
- **Outputs:** Joined prompt connected to the clip text encode node, generating images such as a bunny or a cat ([11:56]–[12:11]).
- **Key settings / steps:** Enable the desired fields; drag rows to change order; add or clear rows while keeping labels and on/off states; set the separator in Pixel Aroma settings; turn the environment field off to get a short prompt ([11:06]–[12:23]).
- **Evidence timestamps:** [10:43]–[12:23].

### Prompt pack batch runs

- **Purpose:** Queue a workflow once for each of several prompts ([12:31]–[13:42]).
- **Inputs:** Multiple prompts written on separate lines or separated by blank lines, line or paragraph mode, Z image workflow ([12:39]–[13:47]).
- **Outputs:** Three jobs for three line prompts or three blank-line-separated paragraph prompts, with images such as bunny, panda, and cat ([13:21]–[15:18]).
- **Key settings / steps:** Choose line or paragraph mode; clear history if needed; run and watch the remaining-job count; cancel individual jobs or use cancel all running jobs; press enter twice to separate paragraphs ([13:21]–[15:18]).
- **Evidence timestamps:** [12:23]–[15:18].

### Prompt multi list and Q text prompt placement

- **Purpose:** Keep multiple prompts in one node and choose which prompt goes to which place in the workflow ([15:20]–[16:39]).
- **Inputs:** Prompt multi node with three prompts, prompts output for list mode or text output for Q text, prompt from list index, two clip text encode prompts, Flux edit workflow ([15:39]–[17:09]; [18:27]–[18:43]).
- **Outputs:** Two-step edit that replaces a bunny with a panda and then replaces the background, plus batches of bunny, dog, cat, and unicorn images ([17:12]–[19:24]).
- **Key settings / steps:** Connect the correct output for the active button; select the index for the desired prompt; attach prompts to separate clip text encode nodes; remember that disabling a prompt renumbers the active list; use Q text for one prompt per field and reorder by dragging ([15:53]–[19:24]).
- **Evidence timestamps:** [15:20]–[19:25].

### Read prompt from an existing image

- **Purpose:** Recover the prompt from a generated image when only the prompt is wanted, not the workflow ([19:25]–[19:38]).
- **Inputs:** Image dragged from the output folder, upload image, or input folder dropdown, prompt-reading node ([19:34]–[20:55]).
- **Outputs:** The prompt shown on the node, an output prompt that can be connected to a workflow, or copied text ([20:01]–[20:28]).
- **Key settings / steps:** Drag an image onto the node; run the workflow to output the prompt; use the copy button for a fast paste; upload from the output folder if dragging is not used; note that both prompts from a two-step edit are picked ([20:01]–[21:05]).
- **Evidence timestamps:** [19:25]–[21:05].

### Text overlay on generated images

- **Purpose:** Add text such as a name, settings, or prompts over an image ([21:05]–[23:31]).
- **Inputs:** Image from VAE decode or after preview image node, text field or text node input, coordinates, alignment buttons, editor placement, included Google fonts ([21:25]–[22:51]).
- **Outputs:** Image with text placed at the chosen position, with left/center/right line alignment ([21:25]–[23:31]).
- **Key settings / steps:** Set the text; adjust coordinates or align to bottom and right; open the editor after running the workflow to place and save the position; choose a font; run again to apply; adjust coordinates for different image ratios ([21:25]–[23:17]).
- **Evidence timestamps:** [21:05]–[23:31].

### Background removal with mask or inverted mask

- **Purpose:** Remove the background from an image and optionally output the mask or inverted mask ([23:31]–[23:51]).
- **Inputs:** Pixel Roma girl image or another image, one of three background-removal models in the background removal folder, remove background Pixema node ([23:43]–[25:33]).
- **Outputs:** Image without background, mask, or inverted mask ([23:43]–[24:21]).
- **Key settings / steps:** Update ComfyUI; download and place the models; rename HR and matting models so the node detects their resolution behavior; test the default, HR, and matting models on different images; reuse the models in image composer ([24:25]–[26:18]).
- **Evidence timestamps:** [23:31]–[26:18].

### Node color customization

- **Purpose:** Change node colors and save them in the workflow so others see the same colors without Pixel Roma nodes ([26:18]–[26:34]).
- **Inputs:** Any selected node, Pixel Roma colors right-click menu, dark themes, single colors, pick custom, favorites ([26:50]–[28:34]).
- **Outputs:** Colored nodes with title/body combinations and a reset option back to gray ([27:14]–[28:43]).
- **Key settings / steps:** Right-click a node; choose a theme or color; use pick custom with title and body previews while checking visibility; use favorites across multiple selected nodes; reset individual colors or all nodes ([26:50]–[28:43]).
- **Evidence timestamps:** [26:18]–[28:43].

### Run button and connection effects

- **Purpose:** Change the run button appearance and add connection animations ([28:43]–[29:40]).
- **Inputs:** Pixelrama settings for run button and connections, options including Comfy UI blue, Pixelrama orange, flash with sparks, and ignition ([28:43]–[29:22]).
- **Outputs:** Runs with flashes or ignition effect and connection sparks or particle animations ([28:59]–[29:40]).
- **Key settings / steps:** Open Pixelrama settings; choose a run button style; enable connections; press run or make connections to see the effects ([28:43]–[29:40]).
- **Evidence timestamps:** [28:43]–[29:40].

## Ep19 — Stable Audio 3 in ComfyUI: Create AI Music and Sound Effects (Ep19)
- URL: https://www.youtube.com/watch?v=Pzc569C3xUY
- **Evidence:** `watch-reports/19_Pzc569C3xUY_Stable_Audio_3_in_ComfyUI__Create_AI_Music_and_Sound_Effects__Ep19_.md` (timestamped transcript)

### Workflow — Basic Stable Audio 3 text-to-audio

- **Purpose:** Generate music or sound effects from a simple text description ([00:46]–[02:41]).
- **Inputs:** Stable Audio 3 medium model, T5 Gemma text encoder, prompt text, duration, KSampler settings, Empty Latent Audio duration ([00:48]–[01:50]).
- **Outputs:** Playable audio and a saved audio file in the output/audio subfolder ([02:33]–[02:55]).
- **Key settings / steps:** Download and place both models; refresh with R; Load Clip set to "stable audio"; place prompt and duration on the left; enter prompt describing the music/sound; set duration; use ComfyUI-team KSampler settings; run and play result ([00:48]–[02:55]).
- **Evidence timestamps:** [00:46]–[02:55].

### Workflow — Gemma 4 improved music prompt

- **Purpose:** Turn a simple prompt (e.g. "piano") into a better generated prompt for music generation ([08:44]–[10:13]).
- **Inputs:** Gemma 4 model (extra ~8 GB), simple text prompt, audio model ([08:44]–[09:11]).
- **Outputs:** A generated, better prompt previewed in a node, then used to generate audio ([09:13]–[09:23]).
- **Key settings / steps:** Load Gemma 4; enter simple prompt; run Text Generate node; preview the rewritten prompt; feed it to the text encode node; generate audio ([09:05]–[09:23]).
- **Evidence timestamps:** [08:44]–[10:13].

### Workflow — Gemma 4 sound-effect prompt

- **Purpose:** Same Gemma 4 prompt-generation workflow but with the formula changed to produce sounds instead of music ([10:18]–[10:35]).
- **Inputs:** Gemma 4 model, simple sound description such as "the sound of a man walking in the snow" ([10:20]–[10:31]).
- **Outputs:** A better sound prompt and the generated sound audio ([10:31]–[10:35]).
- **Key settings / steps:** Change the formula so it generates sounds instead of music; enter a simple sound description; run to get a better prompt; generate the audio ([10:20]–[10:35]).
- **Evidence timestamps:** [10:18]–[10:35].

### Workflow — Image-to-music-prompt experiment

- **Purpose:** Load an image and have Gemma 4 write a music prompt based on what it sees in the image ([10:54]–[11:24]).
- **Inputs:** An image (bunny image used), Gemma 4 model, a formula that reads the image and generates a fitting music prompt ([11:00]–[11:17]).
- **Outputs:** A music prompt derived from the image, then music generated from that prompt; described as not perfect but interesting ([11:17]–[11:24]).
- **Key settings / steps:** Load the image; use the Text Generate node with the image-reading formula; obtain the prompt; run to generate music ([11:08]–[11:22]).
- **Evidence timestamps:** [10:54]–[11:24].

## Ep20 — ComfyUI Anima Base & Microsoft Lens + New Pause Image Node (Ep20)
- URL: https://www.youtube.com/watch?v=hX2Fl8GQqQw
- **Evidence:** `watch-reports/20_hX2Fl8GQqQw_ComfyUI_Anima_Base___Microsoft_Lens___New_Pause_Image_Node__Ep20_.md` (timestamped transcript)

### Simple Anima workflow

- **Purpose:** Generate anime illustrations with the Anima Base model ([01:21]–[03:08]; [03:10]–[03:20]).
- **Inputs:** Anima Base, Qwen text encoder, Qwen VAE, Pixai resolution node, positive and negative prompts, K sampler settings ([01:24]–[02:02]; [02:32]–[03:01]; [03:31]–[03:48]).
- **Outputs:** Anime illustrations, with a portrait ratio also tried and described as looking quite nice ([03:02]–[03:20]).
- **Key settings / steps:** Download and place the three models in diffusion models/Anima, text encoders and VAE folders; press R to refresh; use Pixai resolution for ratio and size; write lowercase keyword prompts; try K sampler settings from the model page ([01:54]–[02:28]; [02:32]–[03:48]).
- **Evidence timestamps:** [01:21]–[03:20].

### Gemma prompt-generation workflow

- **Purpose:** Generate a correctly formatted Anima prompt from a short natural-language prompt ([04:21]–[05:14]).
- **Inputs:** Short prompt, Gemma 4 (as transcribed) model, and a formula derived from the model page with ChatGPT ([04:25]–[04:52]).
- **Outputs:** A formatted prompt in the model's style that can be copied ([05:02]–[05:14]).
- **Key settings / steps:** Change the formula by giving ChatGPT the model page, enter a short prompt, generate, copy the resulting prompt, replace the Anima workflow prompt with it and run ([04:42]–[05:21]).
- **Evidence timestamps:** [04:21]–[05:24].

### Combined Gemma + Anima workflow

- **Purpose:** Avoid switching between workflows for users with more VRAM ([05:24]–[05:32]).
- **Inputs:** Short prompt, copied Gemma workflow, Anima workflow, optional Pixai resolution node and text generate seed ([05:32]–[06:17]).
- **Outputs:** An illustration generated from an automatically produced prompt ([05:42]–[05:51]; [06:17]–[06:21]).
- **Key settings / steps:** Copy and paste the Gemma workflow into the Anima workflow, connect the Gemma result to Anima, optionally connect Pixai width and height, change the seed for a different prompt, and rerun with the same prompt to skip Gemma and run faster ([05:32]–[06:28]).
- **Evidence timestamps:** [05:24]–[06:28].

### Anima generate, pause, and upscale workflow

- **Purpose:** Generate an image, pause to review or regenerate it, then upscale only the approved image ([07:37]–[09:57]).
- **Inputs:** Anima workflow, pause image Pixaroma (as transcribed) node, upscale node and model, upscale resolution and attention mode ([09:02]–[10:12]; [11:00]–[11:10]).
- **Outputs:** Paused generated image, saved image, upscaled image and before/after comparison ([09:31]–[09:47]; [11:34]–[12:12]).
- **Key settings / steps:** Run until the workflow stops at the pause node; regenerate if the image is disliked; save, open or copy the image; click continue to run only the upscale; choose resolution and model by VRAM; if slow, restart with Sage or Flash attention and set the workflow attention mode; use pass mode to run through without stopping ([09:17]–[11:31]; [11:15]–[11:24]).
- **Evidence timestamps:** [07:37]–[12:48].

### Microsoft Lens workflow

- **Purpose:** Generate images with Microsoft Lens at up to 1440 pixels ([12:50]–[13:38]; [14:14]–[14:28]).
- **Inputs:** Lens BF16, GPT-OSS (as transcribed) text encoder, flux two VAE (as transcribed), resolution math, model sampling node, sampler custom and prompts ([13:04]–[14:14]).
- **Outputs:** A 1440-pixel image with quality described as quite good, cleaner and with fewer artifacts ([14:14]–[14:28]).
- **Key settings / steps:** Place the three models in diffusion models/Lens, text encoders and VAE folders; use the ComfyUI-team math adapted without subgraphs; keep sizes divisible by eight and pass them to the model sampling node; use sampler custom instead of K sampler; try the two recommended sizes on the model page ([13:04]–[14:46]).
- **Evidence timestamps:** [12:50]–[14:58].

### Lens pause, crop, and second pause workflow

- **Purpose:** Pause after Lens generation, crop to full HD, and pause again so later edits can be run without regenerating ([14:58]–[15:54]).
- **Inputs:** Lens workflow, pause image node, image crop node, second pause image node, crop size and ratio ([15:00]–[15:22]).
- **Outputs:** A real full HD image that can be saved, plus other ratios such as square ([15:28]–[15:48]).
- **Key settings / steps:** Delete the save image node, add a pause image, run once to stop, add image crop and set a perfect full HD size, add a second pause, click continue to run only the crop until the second pause, then change the ratio and continue again ([15:00]–[15:48]).
- **Evidence timestamps:** [14:58]–[15:54].

### Image resize with crop, scale, and pad

- **Purpose:** Apply crop, non-AI scale and padding edits to an image after a pause ([15:55]–[16:35]).
- **Inputs:** Image from the workflow, image resize node options for crop, scale, pad, color and side ([15:55]–[16:33]).
- **Outputs:** Cropped, bigger or padded image, with padding intended for inpainting ([16:07]–[16:35]).
- **Key settings / steps:** Choose crop and click continue to run only that part; choose scale to make the image bigger without AI; use pad with a chosen color added to the top, bottom or left side ([15:55]–[16:35]).
- **Evidence timestamps:** [15:55]–[16:35].

## Ep21 — ComfyUI XY Plot & Find/Replace Nodes + GitHub Suspended My Account (Ep21)
- URL: https://www.youtube.com/watch?v=_M-IGh38UkM
- **Evidence:** `watch-reports/21__M-IGh38UkM_ComfyUI_XY_Plot___Find_Replace_Nodes___GitHub_Suspended_My_Account__Ep.md` (timestamped transcript)

### Workflow — Find and replace node simplified text demo

- **Purpose:** Show, in a simplified workflow, how the find and replace node changes or deletes words in a text prompt ([03:48]–[03:52]).
- **Inputs:** Find and replace Pix Aroma node, Text Pix Aroma node with a simple prompt about a dog and a cat, Show text node, and Text and code node holding the positive prompt ([03:55]–[04:17]).
- **Outputs:** Unchanged prompt with no rules; prompt with dog removed; prompt with dog replaced by mouse; prompt with cat replaced by chicken; "mouses" when whole word is disabled ([04:20]–[05:22]).
- **Key settings / steps:** Search for the node by name; add a text/string node; connect to Show text and to the positive prompt; put "dog" in the find box; leave replacement empty to delete; add "mouse" to replace; add a second rule cat to chicken; toggle rules on and off; remove a rule with the X; enable whole word; keep case; check the help button for regex ([03:55]–[05:41]).
- **Evidence timestamps:** [03:48]–[05:41].

### Workflow — Find and replace on an AI-generated image prompt

- **Purpose:** Convert a detailed generated prompt for one animal into prompts for other animals and generate the resulting images ([05:43]–[06:48]).
- **Inputs:** Z image turbo combined with Gemma 4, a long detailed prompt about a cute cartoon bunny, and replacements bunny to panda, turtle, or chicken ([05:43]–[06:42]).
- **Outputs:** A cute panda image, a turtle result, and a chicken result ([06:18]–[06:44]).
- **Key settings / steps:** Run the workflow to get a detailed prompt; find "bunny" and replace with "panda" (found twice in the prompt); feed the rewritten prompt to the Z image workflow; for other animals change the replacement and rerun so only the later part continues; change seed and text generate to obtain more prompts ([05:45]–[06:46]).
- **Evidence timestamps:** [05:43]–[06:48].

### Workflow — XY plot grid setup

- **Purpose:** Test multiple settings at once by producing a grid instead of a single preview or saved image ([06:50]–[07:17]).
- **Inputs:** A Z image turbo workflow with VAE decode, the XY plot Pixel Roma node in place of preview/save image, a chosen setting from the drop-down, filter or arrow navigation, and the small selection preview ([06:54]–[07:48]).
- **Outputs:** A grid with X across the columns and Y down the rows, labeled with the tested values, which can be opened for inspection ([07:12]–[09:26]).
- **Key settings / steps:** Replace the save image node with XY plot; select a setting from the drop-down (available settings depend on the workflow); filter or step through settings with arrows; choose the correct prompt such as positive text in code prompt rather than negative prompt; use full list or find and replace; toggle labels; choose grid theme; use preview grid; enable save cells with save output; reset XY when needed; consult the help section ([07:05]–[15:49]).
- **Evidence timestamps:** [06:50]–[12:47]; [15:47]–[15:49].

### Workflow — XY plot prompt find-and-replace sweep on the X axis

- **Purpose:** Compare prompt variants by replacing one word with several values along the X axis ([07:56]–[09:26]).
- **Inputs:** Positive text in code prompt containing "robot", find value "robot", and replacement values cat, dog, mouse, and elephant entered one per line, with robot added first to keep the original prompt ([08:06]–[08:59]).
- **Outputs:** A single image when one replacement value is entered, and four images in a grid with the values shown in grid labels when four values are entered ([08:14]–[09:16]).
- **Key settings / steps:** Select positive text in code prompt; use the simpler find and replace mode; enter one replacement per line, noting that extra text on the same line is still one value; press Enter for each new value; check the grid preview button; include the original value first; run so images are generated one by one into the grid; disable labels if desired; open the grid to see that only the X axis was used ([07:56]–[09:26]).
- **Evidence timestamps:** [07:48]–[09:26].

### Workflow — XY plot full-list prompts on the Y axis

- **Purpose:** Test whole prompts directly as grid values instead of replacing words ([09:28]–[09:53]).
- **Inputs:** X reset with the reset buttons and a full list of short prompts: cat, dog, and mouse ([09:30]–[09:47]).
- **Outputs:** Three generated images in order, cat, dog, and mouse, displayed as a grid ([09:44]–[09:53]).
- **Key settings / steps:** Reset X; switch to full list; put one prompt per line; note that these short texts become the prompts themselves rather than word replacements; run the workflow ([09:30]–[09:53]).
- **Evidence timestamps:** [09:28]–[09:53].

### Workflow — XY plot width and height grid

- **Purpose:** Test different widths and heights and create different banner sizes or social media formats from the chosen combinations ([09:53]–[12:29]).
- **Inputs:** Width on X using range or list, height on Y using range or list, a workflow height of 512 pixels, three width values, and two height values ([09:55]–[11:37]).
- **Outputs:** Three images with different widths at fixed 512-pixel height; six images from three X columns and two Y rows; a grid image plus a folder of six individual images when save cells is enabled ([10:46]–[12:19]).
- **Key settings / steps:** Select width; choose list with comma-separated values or range with start, end, and number of steps; apply the step-count rule where 1 step uses the first value, 2 uses first and last, 3 uses first, middle, and last, and 4 creates four values; use three steps for three widths; add a second height value for six images; read the grid like a table with height on the left and width on top; enable save cells and save output ([09:55]–[12:19]).
- **Evidence timestamps:** [09:53]–[12:29].

### Workflow — XY plot sampler and scheduler comparison

- **Purpose:** Test sampler and scheduler combinations to see which settings work best for a model ([12:49]–[13:49]).
- **Inputs:** Three selected samplers, scheduler values including simple and Karras, and the workflow's existing steps and CFG ([12:53]–[13:18]).
- **Outputs:** Nine images from three schedulers times three samplers, reduced to six after removing one value; examples shown include Euler with simple, Heun with simple, and Heun with Karras; Karras is judged not to work so well with these steps and CFG ([13:14]–[13:49]).
- **Key settings / steps:** Pick three samplers; add simple and Karras schedulers; keep in mind that combinations multiply; remove one value to reduce images and run faster; run the workflow; compare results; choose the preferred settings for the workflow ([13:00]–[13:49]).
- **Evidence timestamps:** [12:49]–[13:49].

### Workflow — XY plot diffusion model comparison with locked seed

- **Purpose:** Compare diffusion models with the same settings or different LoRA strengths and see the differences between models ([13:51]–[14:42]).
- **Inputs:** Searched Z image models including Turbo and the BF16 version, the workflow's few steps, and the lock seed option against a normally random seed ([13:53]–[14:28]).
- **Outputs:** Turbo worked fine with only a few steps, while the BF16 version was not a Turbo model and needed more steps to become fully formed ([14:28]–[14:42]).
- **Key settings / steps:** Reset the previous test; search for Z and select two models; run, accepting that it is slower because the first model is loaded, an image is generated, then the second model is loaded and generated; enable lock seed so the same seed is used for easier comparison ([13:49]–[14:28]).
- **Evidence timestamps:** [13:49]–[14:42].

### Workflow — XY plot step-count sweep

- **Purpose:** See how an image forms at different step counts and find a balance between quality and speed ([14:45]–[15:19]).
- **Inputs:** A steps range starting at one and ending at seven, producing seven images ([14:45]–[14:54]).
- **Outputs:** Seven images where one step is not enough, around five steps starts to look good, and later steps add detail until there is no real improvement ([14:56]–[15:19]).
- **Key settings / steps:** Reset; set start 1 and end 7 with seven steps; run; open the grid larger to inspect each step; enable save cells and save output to browse images one by one; optionally make a GIF animation of the image forming ([14:45]–[15:47]).
- **Evidence timestamps:** [14:45]–[15:47].

## Ep22 — ComfyUI Inpainting + Batch Load Images from a Folder (Ep22)
- URL: https://www.youtube.com/watch?v=Hg_XzAD4N28
- **Evidence:** `watch-reports/22_Hg_XzAD4N28_ComfyUI_Inpainting___Batch_Load_Images_from_a_Folder__Ep22_.md` (timestamped transcript)

### Workflow — Full-image Flux Klein edit and its limitations

- **Purpose:** Show the baseline single-image edit workflow and why a targeted in-paint approach is needed ([00:50]–[01:24]).
- **Inputs:** One loaded image, red-hat prompt, empty latent with the model's trained size, seed ([00:50]–[01:19]).
- **Outputs:** A regenerated image where the hat is replaced but other details also change ([00:54]–[01:09]).
- **Key settings / steps:** Run the workflow to replace the hat color with a red hat; observe seed dependence and subtle changes on the bunny; note that a 2,000-pixel source becomes smaller because generation uses the model-trained size set on the empty latent ([00:54]–[01:19]).
- **Evidence timestamps:** [00:50]–[01:24].

### Workflow — In-paint crop, edit, and stitch back

- **Purpose:** Edit only a masked portion of an image and place the generated portion back into the untouched original ([01:24]–[06:31]).
- **Inputs:** Load Image, in-paint crop Pixel Roma (as transcribed), Flux VAE encode, empty latent sized from crop width/height, prompt, fixed seed, in-paint stitch Pixel Roma (as transcribed), crop info ([01:26]–[02:42]).
- **Outputs:** Cropped input preview, regenerated crop preview, stitched final image, and a before/after comparison ([01:38]–[05:56]).
- **Key settings / steps:** Delete the pre-built crop/stitch nodes and rewire them; connect Load Image into in-paint crop then VAE encode; connect a preview to see what the AI sees; connect VAE decode into in-paint stitch; connect crop width/height into the empty latent; open the mask editor, paint the area, save the mask, add a prompt, and run; preview after VAE decode to inspect raw generation and blending ([01:26]–[05:22]).
- **Evidence timestamps:** [01:24]–[06:31].

### Workflow — Mask editor painting and adjustment

- **Purpose:** Define the region to inpaint and the context the AI sees, then adjust or repaint it ([02:47]–[07:28]).
- **Inputs:** Image in the editor, brush, eraser, bracket keys or brush-size slider, context slider, mask color/opacity controls, restore-to-default button, optional separately loaded or dragged-in image ([02:47]–[07:25]).
- **Outputs:** A saved mask, a dashed white inpaint rectangle, a larger orange context box, and a crop whose ratio approximates the painted area ([03:12]–[04:27]).
- **Key settings / steps:** Select brush and paint slightly larger than the target; use the dashed white rectangle for the inpainted area and the orange box for context; adjust context with the slider; keep the default longest side around 1,024 pixels or force a square ratio; save the mask; reopen and adjust with eraser or clear and repaint; change mask color or opacity when the mask is hard to see ([02:47]–[07:15]).
- **Evidence timestamps:** [02:47]–[07:28].

### Workflow — Object removal with seed and color-match troubleshooting

- **Purpose:** Remove an unrecognized round object and fix a darker halo in the generated patch ([06:58]–[09:20]).
- **Inputs:** Existing mask, eraser or cleared-and-repainted mask, prompt "Remove the round thing.", seed node, color match, softness ([06:58]–[09:20]).
- **Outputs:** A replacement patch that is initially darker, then improved with different seeds, color match strong/subtle, and higher softness ([07:37]–[09:20]).
- **Key settings / steps:** Save the mask; prompt for the object; inspect the regenerated crop; try different seeds because the halo persists; use fixed random to pick and hold a new seed; change color match from strong to subtle and compare with off; increase softness to blur the edge ([07:28]–[09:20]).
- **Evidence timestamps:** [06:58]–[09:20].

### Workflow — Add a pearl necklace with a larger mask and context

- **Purpose:** Add a new object (a pearl necklace) that needs surrounding context to be placed correctly ([09:20]–[11:27]).
- **Inputs:** Pixel girl image, cleared mask, brush selection around the neck, large context area, crop preview, necklace prompt ([09:20]–[10:17]).
- **Outputs:** A generated necklace blended into the original, with a before/after comparison and save options ([10:17]–[11:27]).
- **Key settings / steps:** Clear the old mask; zoom with the mouse wheel; paint an area bigger than the necklace location so the AI has space; check the crop preview to confirm the AI sees a woman's neck; run; if color change makes the inpainting visible, try a new seed or adjust softness; set softness to minus one to inherit the crop-node value; use show one/show two and save from the compare node ([09:26]–[11:27]).
- **Evidence timestamps:** [09:20]–[11:27].

### Workflow — Background replacement from a transparent PNG's own mask

- **Purpose:** Replace the background of an image that already has transparency without manually masking the subject ([11:27]–[12:54]).
- **Inputs:** Transparent PNG, cleared and saved editor mask, image-attached mask, background prompt, crop/size and softness settings ([11:33]–[12:48]).
- **Outputs:** Character preserved on a new background with a softened edge ([12:11]–[12:54]).
- **Key settings / steps:** Open the mask editor, clear any existing mask and save so the image's own mask is used; change the prompt to describe the new background; run with no crop because the entire image is used; accept the smaller generated size; compare before/after; try softness zero for a harder edge or 16 pixels or more for more blending ([11:33]–[12:52]).
- **Evidence timestamps:** [11:27]–[12:54].

### Workflow — Background replacement without a PNG using inverted mask

- **Purpose:** Replace the background of a normal image with background removal feeding an inverted mask ([12:54]–[15:22]).
- **Inputs:** Non-transparent image, Remove Background Pixel Roma (as transcribed), in-paint crop Pixel Roma (as transcribed) with inverted mask option, empty editor mask, background prompt, softness settings ([13:03]–[14:51]).
- **Outputs:** Original subject composited with a generated beach or winter background, with adjustable edge softness ([13:45]–[14:55]).
- **Key settings / steps:** Connect the image through Remove Background into in-paint crop; use inverted mask rather than mask so the background is selected; make sure no mask is selected in the editor; run to remove background and generate at AI-compatible size; swap the background prompt from beach to winter; increase softness for a larger, softer edge; minus one inherits the crop-node value; with a perfect mask, set mask blur and softness to zero to use the actual image mask ([13:08]–[14:55]); check the orange help buttons on nodes ([15:03]–[15:22]).
- **Evidence timestamps:** [12:54]–[15:22].

### Workflow — Batch crop to square with Load Images From Folder

- **Purpose:** Run several images through a simple crop-to-square workflow without loading them one by one ([15:26]–[17:05]).
- **Inputs:** Test folder on the desktop, selected portrait images, crop-to-square-at-a-size option, preview node, save node, file-name output ([15:30]–[16:50]).
- **Outputs:** Three images cropped to the requested square size, with names kept similar to the originals ([16:38]–[16:50]).
- **Key settings / steps:** Replace Load Image with Load Images From Folder; click browse or paste the folder path; click pick images and select three portrait images; optionally include subfolders or sort; click done; connect image and file-name outputs to the save node; run, and the workflow runs three times ([15:32]–[16:50]).
- **Evidence timestamps:** [15:26]–[17:05].

### Workflow — Batch resize and invert colors

- **Purpose:** Apply a processing node and resizing options across every selected folder image ([17:05]–[17:47]).
- **Inputs:** Selected folder images, image invert color node, megapixel/longest-side resize options, maximum longest side of 512 pixels, save node ([17:05]–[17:47]).
- **Outputs:** Images scaled down and then color-inverted, or original-size images when resize options are off ([17:30]–[17:47]).
- **Key settings / steps:** Insert an image invert color node between load and save; run to process all selected images; set a maximum longest side (512-pixel example) or a target megapixel value; turn resize options off and add other nodes to work at original size ([17:05]–[17:47]).
- **Evidence timestamps:** [17:05]–[17:47].

### Workflow — Batch Flux Klein editing with file-name preservation

- **Purpose:** Run a Flux Klein edit workflow once per selected image without manually counting runs ([17:47]–[19:51]).
- **Inputs:** Load Images From Folder connected to VAE encode, maximum megapixel value, width/height into empty latent, file-name output, background prompt, folder with four selected images ([17:52]–[18:49]).
- **Outputs:** Four edited images saved to the output folder with original names retained in their names ([19:11]–[19:35]).
- **Key settings / steps:** Replace the single Load Image with Load Images From Folder; set a maximum megapixel value so images are not too large; keep width/height wired for original aspect ratio or disconnect it to force one size; wire file-name output into save; browse the test folder; pick four images; run and observe one run per image with batch and number-of-runs both at one; change the prompt to a summer scene or to turn all subjects into cats and rerun; cancel if needed ([17:53]–[19:49]).
- **Evidence timestamps:** [17:47]–[19:51].

## Ep23 — ComfyUI Scail 2 Video: WiFi Nodes, New Groups & Loops (Ep23)
- URL: https://www.youtube.com/watch?v=GTC2FfZT7TE
- **Evidence:** `watch-reports/23_GTC2FfZT7TE_ComfyUI_Scail_2_Video__WiFi_Nodes__New_Groups___Loops__Ep23_.md` (timestamped transcript)

### Workflow — Update Easy Installer, ComfyUI and Sage Attention

- **Purpose:** Make the environment compatible before using the new models and nodes ([00:15]–[00:18]; [00:50]–[00:58]).
- **Inputs:** Easy Installer update bat file, ComfyUI update bat file, Sage Attention bat file in the add-ons folder ([00:18]–[01:05]).
- **Outputs:** Latest Easy Installer and Pixel Roma nodes, updated ComfyUI and front end, optional Sage Attention acceleration ([00:22]–[01:09]).
- **Key settings / steps:** Run the Easy Installer bat and press any key when done; run the update ComfyUI bat and close the window; optionally run Sage Attention and check that everything is green with all versions supported ([00:18]–[01:20]).
- **Evidence timestamps:** [00:15]–[01:40].

### Workflow — Verify versions and start with Sage Attention

- **Purpose:** Confirm the installed ComfyUI/front-end version and node version before running the workflow ([01:40]–[02:20]).
- **Inputs:** Version check Pixel Roma node, tested version shown on screen, Pixel Roma nodes version 1.4 or newer ([01:40]–[02:15]).
- **Outputs:** A verified environment, or the new bat files / desktop launcher entries to start ComfyUI with Sage Attention ([01:23]–[01:40]; [02:11]–[02:20]).
- **Key settings / steps:** Double-click canvas, search version check Pixel Roma; compare front end and ComfyUI versions with the tested version; use the new bat files or Easy Installer launcher for desktop/browser Sage Attention ([01:40]–[02:20]).
- **Evidence timestamps:** [01:23]–[02:20].

### Workflow — Wi-Fi set/get signal routing

- **Purpose:** Send any information across a large workflow without long links and keep groups clean ([05:09]–[07:37]).
- **Inputs:** Load Image, set Pixel Roma nodes with names and colors, get Pixel Roma nodes, optional Preview Image ([05:05]–[06:44]).
- **Outputs:** Wireless transmission of images, masks, models, prompts or other info to any part of the workflow ([06:34]–[07:37]).
- **Key settings / steps:** Connect anything to a set node; name it (for example "reference image" or "my mask"); change its color; add get nodes and pick the signal from the dropdown; use add paired get, select all get links, or jump to set node; connect directly when nodes are close ([05:09]–[08:32]).
- **Evidence timestamps:** [05:05]–[08:32].

### Workflow — Pixel Roma group coloring and folding

- **Purpose:** Control group and node colors, fold groups, hide their links, mute them, or run only one group ([08:37]–[12:40]).
- **Inputs:** ComfyUI group, PixAI Aroma group (as transcribed), right-click color menu or backslash shortcut, Pixel Roma settings, group buttons ([08:44]–[11:41]).
- **Outputs:** Separately colored title and body with visible dynamic text, collapsed and link-free groups, and isolated group runs ([09:33]–[12:00]).
- **Key settings / steps:** Right-click group and open color control; set title color, optionally link it to body color, then change body color to break the link; set title/body opacity and font size; save swatches to favorites with plus and remove with right-click; fold, hide nodes while folded, mute, or run group with an output node inside ([09:00]–[12:00]).
- **Evidence timestamps:** [08:37]–[12:40].

### Workflow — Compact workflow organization with "extra nodes"

- **Purpose:** Make the compact version of the Scale Two workflow look clean by hiding all the complex supporting nodes ([12:53]–[13:32]).
- **Inputs:** Compact Scale Two workflow, PixAI Aroma group named "extra nodes", collapsed group with hidden links ([12:53]–[13:08]).
- **Outputs:** Workflow with only essential settings and previews visible; messy nodes and links appear when unfolded ([12:57]–[13:32]).
- **Key settings / steps:** Put all unwanted nodes in a PixAI Aroma group; name it "extra nodes"; collapse it and hide links while folded; note it is not a subgraph, only hidden under the carpet ([13:01]–[13:32]).
- **Evidence timestamps:** [04:45]–[05:00]; [12:53]–[13:32].

### Workflow — Combine images into a batch

- **Purpose:** Combine two images or values into a single batch instead of running them one by one ([13:41]–[14:52]).
- **Inputs:** Two empty images (orange and blue) or two Load Image nodes with different images, Combine Pix Aroma node ([13:46]–[14:16]).
- **Outputs:** Both images running together as a batch ([14:01]–[14:18]).
- **Key settings / steps:** Feed images into Combine Pix Aroma; remember the first image decides the format and size of the second; reverse the order to change which format dominates ([14:18]–[14:50]).
- **Evidence timestamps:** [13:41]–[14:52].

### Workflow — Loop building a list of numbers with an index

- **Purpose:** Show how Loop Start, Combine and Loop End build a list of values such as an index ([15:11]–[15:52]).
- **Inputs:** Loop Start set to five or three iterations, Combine node collecting the index, Loop End ([15:11]–[15:33]).
- **Outputs:** A list of five or three index values starting at zero ([15:36]–[15:52]).
- **Key settings / steps:** Set loop count on Loop Start; connect the index into Combine; run and observe values collected until the list is complete ([15:22]–[15:52]).
- **Evidence timestamps:** [15:11]–[15:56].

### Workflow — Loop building a batch of images

- **Purpose:** Repeat an image several times to build a batch, as used later for the generated video ([16:02]–[18:22]).
- **Inputs:** Loop Start set to four, an empty or real image on value one, Combine node, Loop End ([16:02]–[16:55]).
- **Outputs:** Four copies of the image collected in value one and output from the loop ([16:40]–[16:55]).
- **Key settings / steps:** Connect a value into Loop Start; let Combine collect it on each pass; Loop End checks the count and loops again until four images are collected; values can come from the workflow and be connected elsewhere ([16:18]–[18:22]).
- **Evidence timestamps:** [16:02]–[18:22].

### Workflow — Loop carrying two values

- **Purpose:** Carry two values through the loop at once, such as images and an index ([17:27]–[17:58]).
- **Inputs:** Two images for value one and value two, top Combine node collecting images, second Combine node collecting index, Loop Start/Loop End ([17:27]–[18:17]).
- **Outputs:** A batch of four images and four index numbers output from value one and value two ([17:34]–[17:53]).
- **Key settings / steps:** Feed an image into value one and another value into value two; run four times; connect outputs wherever needed; can do multiple upscale passes or repeat images to match the duration of the reference video ([17:31]–[18:22]).
- **Evidence timestamps:** [17:27]–[18:22].

### Workflow — Scale Two long video (full workflow)

- **Purpose:** Generate a long video by transferring motion from a reference video to a character image, first generating a short part and then looping to the full duration ([18:22]–[18:52]).
- **Inputs:** Five downloaded models, orientation setting, character image, motion-reference video ([19:02]–[23:50]).
- **Outputs:** A final exported video saved in the output folder ([25:36]–[26:10]).
- **Key settings / steps:** Download and select all five models; set portrait/landscape; load character image and video; run the first pass; check the first three-second preview; let the loop generate remaining parts; final loop end combines frames and saves the final video ([19:02]–[25:42]).
- **Evidence timestamps:** [18:22]–[26:15].

### Workflow — Compact Scale Two video test

- **Purpose:** Run the same video generation in a compact layout and test a different, shorter reference video ([26:15]–[27:22]).
- **Inputs:** Compact workflow, a 5-second dancer video for the same character, a ballerina image in a different pose, portrait orientation ([26:24]–[26:45]).
- **Outputs:** First three seconds generated, then looping part completed; final result checked after the loop ([27:02]–[27:22]).
- **Key settings / steps:** Choose another video and image; keep orientation set to portrait; run; watch the folded group turn green while the sampler runs; check the three-second preview and then the looping result ([26:24]–[27:22]).
- **Evidence timestamps:** [26:15]–[27:22].

## Ep24 — ComfyUI Krea 2 Workflows for Better Text to Image Results (Ep24)
- URL: https://www.youtube.com/watch?v=r1D_6pcDbV8
- **Evidence:** `watch-reports/24_r1D_6pcDbV8_ComfyUI_Krea_2_Workflows_for_Better_Text_to_Image_Results__Ep24_.md` (timestamped transcript)

### Simple Krea 2 text-to-image workflow

- **Purpose:** Generate an image from text using Krea 2 with minimal setup ([01:16]–[05:14]).
- **Inputs:** Krea 2 FP8 checkpoint, Qwen text encoder, Qwen image VAE, short/long text prompt, resolution and seed ([01:56]–[04:14]).
- **Outputs:** Generated image; first run shown stopping the timer at 15 seconds ([04:28]–[04:36]).
- **Key settings / steps:** Update Easy Install/PixelRoma/ComfyUI, place models in their folders, install PixelRoma and Krea 2 amplifier, use 8 steps, CFG 1, no negative prompt, ERSD E or Euler, simple scheduler, and a resolution node ([00:30]–[04:14]).
- **Evidence timestamps:** [01:16]–[01:26]; [02:39]–[03:11]; [03:43]–[04:14]; [04:28]–[05:14].

### LoRA workflow with vintage Tarot LoRA

- **Purpose:** Show how a Krea 2 LoRA changes the output style and how to toggle it on and off ([05:15]–[06:49]).
- **Inputs:** Krea 2 model, ComfyUI team LoRA, RG3 power LoRA loader, stored trigger words, text prompt ([05:26]–[06:14]).
- **Outputs:** Image without LoRA compared with image with LoRA; LoRA-on version takes a little longer and produces a vintage Tarot card look ([06:15]–[06:49]).
- **Key settings / steps:** Put LoRA in a Krea 2 folder inside the LoRA folder, connect the power LoRA loader between model and amplifier, add trigger words separately, and bypass/toggle the loader for comparison ([05:36]–[06:35]).
- **Evidence timestamps:** [05:15]–[05:36]; [05:43]–[06:14]; [06:15]–[06:49].

### AI prompt-improvement workflow

- **Purpose:** Use the text encoder itself to turn a short hint into a longer, more detailed prompt ([06:51]–[07:54]).
- **Inputs:** Short hint, formula created with GPT chat and tooltip, text generation node, text encoder, seed ([07:11]–[08:37]).
- **Outputs:** Generated detailed prompt shown in the Show text node, then used by CLIP text encode to produce the image ([07:41]–[07:50]).
- **Key settings / steps:** Connect the text encoder to the text generation node, use the custom formula, feed the result into Show text and CLIP text encode, and change the text-generation seed or a word in the short query to force a new prompt ([07:11]–[08:37]).
- **Evidence timestamps:** [06:51]–[07:02]; [07:11]–[07:54]; [08:00]–[08:37].

### Low-VRAM workflow with VAE tiled decoding

- **Purpose:** Make Krea 2 usable on low-VRAM cards and reduce crash risk ([08:39]–[09:26]).
- **Inputs:** Same Krea 2 model and settings as the simple workflow, plus a VAE tiled decoding node ([08:39]–[09:06]).
- **Outputs:** Image generated in less than a minute on the 6GB test machine ([09:09]–[09:15]).
- **Key settings / steps:** Try smaller image sizes first, use VAE tiled decoding, and accept slower generation on low VRAM ([08:50]–[09:06]).
- **Evidence timestamps:** [08:39]–[08:49]; [08:50]–[09:06]; [09:09]–[09:26].

### Extra-pass detail workflow

- **Purpose:** Add more detail and produce a larger image by upscaling after the first sample and running a second sample ([09:28]–[10:27]).
- **Inputs:** First KSampler output, hidden 1.5 scaling, second KSampler ([09:40]–[10:07]).
- **Outputs:** Larger image with more detail; presenter says Krea 2 handles hands and fingers well ([10:19]–[10:31]).
- **Key settings / steps:** Set scaling to 1.5, use 4 steps on the second sampler, and set denoise/noise reduction around 0.4–0.5 ([09:40]–[09:58]).
- **Evidence timestamps:** [09:28]–[09:47]; [09:50]–[10:17]; [10:19]–[10:31].

### Extra-pass workflow with LoRA, bottom image, and hint booster

- **Purpose:** Keep a consistent style or character across both samplers and expand the prompt before generation ([10:32]–[12:26]).
- **Inputs:** Power LoRA loader connected to both KSamplers, LoRA/bottom image, hint booster, short hint ([10:40]–[11:43]).
- **Outputs:** 2K images with textures and detail; examples shown in 42, 41, and 40 seconds ([11:44]–[13:17]).
- **Key settings / steps:** Use the power LoRA loader on both samplers, add the third-pass hint booster, and optionally paste a prompt from GPT chat to save VRAM ([10:40]–[11:43]).
- **Evidence timestamps:** [10:32]–[11:00]; [11:10]–[11:43]; [11:44]–[12:26]; [12:45]–[13:17].

## Ep25 — ComfyUI INT8 Performance Boost! Boogu, Krea2 & Z-Image (Ep25)
- URL: https://www.youtube.com/watch?v=Mjbl-ll-OSo
- **Evidence:** `watch-reports/25_Mjbl-ll-OSo_ComfyUI_INT8_Performance_Boost__Boogu__Krea2___Z-Image__Ep25_.md` (timestamped transcript)

### Boogu INT8 text-to-image workflow

- **Purpose:** Generate images from text with the INT8 Boogu turbo hotfix ConvRot model ([02:39]–[05:43]).
- **Inputs:** Boogu INT8 model, CLIP, Flux VAE, prompt, resolution node, random seed ([03:28]–[04:22]).
- **Outputs:** Generated image; first run 12 seconds and second run 2 seconds on a 24GB VRAM card ([04:30]–[04:58]).
- **Key settings / steps:** Place model/CLIP/VAE in folders, press R to refresh, use long detailed prompts, 4 steps and CFG 1, and no negative prompt ([03:28]–[05:43]).
- **Evidence timestamps:** [02:39]–[03:53]; [04:03]–[04:58]; [05:00]–[05:43].

### Boogu prompt-enhancer workflow

- **Purpose:** Turn a simple prompt and formula into a long detailed prompt before generation ([10:11]–[11:39]).
- **Inputs:** Simple prompt, formula, Text Generate node, Qwen text encoder from Load CLIP, seed ([10:13]–[10:40]).
- **Outputs:** Long prompt shown in Show text and used by CLIP Text Encode; 19 seconds with prompt generation, faster on repeat with fixed seed ([10:40]–[10:55]).
- **Key settings / steps:** Connect prompt/formula to Text Generate, feed output to CLIP Text Encode, mute/unmute the group to switch between short and long prompts, and change the small prompt or seed to regenerate ([10:55]–[11:39]).
- **Evidence timestamps:** [10:11]–[10:55]; [10:55]–[11:27]; [11:27]–[11:39].

### Boogu edit workflow

- **Purpose:** Edit an existing image using the separate Boogu edit model ([11:52]–[14:42]).
- **Inputs:** Boogu edit model, same CLIP and Flux VAE, Load Image node capped at 1 MP, instructive prompt, Text Encode Boogu Edit, ModelSamplingAura ([12:09]–[13:05]).
- **Outputs:** Before/after edited image; first run 14 seconds ([13:03]–[13:12]).
- **Key settings / steps:** Load an image or pick from input folder, write an instructive prompt such as replacing the background, then run with the edit-specific nodes ([12:24]–[13:05]).
- **Evidence timestamps:** [11:52]–[12:20]; [12:21]–[13:05]; [13:05]–[14:42].

### Flux Klein 9B INT8 image-generation workflow

- **Purpose:** Test INT8 Flux Klein for fast text-to-image generation ([14:42]–[15:23]).
- **Inputs:** Flux Klein 9B INT8 model, prompt, standard workflow ([14:45]–[15:08]).
- **Outputs:** Generated image in 13 seconds first run and 1 second second run on 24GB VRAM ([15:06]–[15:23]).
- **Key settings / steps:** Run first as image generation rather than edit ([15:04]–[15:08]).
- **Evidence timestamps:** [14:42]–[15:08]; [15:08]–[15:23].

### Flux Klein 9B INT8 edit workflow

- **Purpose:** Edit one image, including pose changes, with Flux Klein INT8 ([15:26]–[16:18]).
- **Inputs:** Loaded image capped at 1 MP, prompt requesting background replacement ([15:30]–[15:41]).
- **Outputs:** Edited cat image with beach background; second run took 3 seconds ([15:41]–[16:18]).
- **Key settings / steps:** Load the image, run the edit workflow, and optionally enable Sage attention ([15:30]–[16:18]).
- **Evidence timestamps:** [15:26]–[15:43]; [15:43]–[16:18].

### Flux Klein 9B INT8 inpaint workflow

- **Purpose:** Change only a masked area such as a hat while keeping the rest of the image ([16:19]–[17:29]).
- **Inputs:** Uploaded image, inpaint crop node, mask editor, prompt, fixed seed ([16:22]–[17:09]).
- **Outputs:** Cropped area edited and placed back into the original image so only the hat differs ([16:52]–[17:02]).
- **Key settings / steps:** Paint a mask slightly larger than the target, save the mask, add a prompt, adjust mask blur and softness, and use N for a new seed ([16:36]–[17:28]).
- **Evidence timestamps:** [16:19]–[16:52]; [16:52]–[17:29].

### Krea 2 INT8 simple workflow

- **Purpose:** Generate images with the INT8 Krea 2 model ([17:31]–[18:12]).
- **Inputs:** Krea 2 INT8 model, prompt, ratio/size ([17:45]–[17:51]).
- **Outputs:** Nice image; first run 17 seconds, second 5 seconds; full HD portrait in about 11 seconds ([17:46]–[18:10]).
- **Key settings / steps:** Use the INT8 version instead of the FP8 model from episode 24 ([17:36]–[17:45]).
- **Evidence timestamps:** [17:31]–[17:45]; [17:45]–[18:12].

### Krea 2 image-to-prompt workflow

- **Purpose:** Generate a prompt from an image and use it to create a new image ([18:14]–[19:21]).
- **Inputs:** Loaded image, ratio/size, formula-based prompt enhancement, Qwen text encoder from Load CLIP ([18:21]–[18:45]).
- **Outputs:** Generated prompt in Show text and a new image made from that prompt ([18:46]–[19:01]).
- **Key settings / steps:** Load image, run Text Generate, check Show text for errors, and try the "obliterated" version if the encoder fails ([19:01]–[19:21]).
- **Evidence timestamps:** [18:14]–[18:46]; [18:46]–[19:01]; [19:01]–[19:21].

### Krea 2 prompt-enhancer and extra-pass workflows

- **Purpose:** Add prompt enhancement and/or an extra KSampler pass for bigger, more detailed images ([19:22]–[20:01]).
- **Inputs:** Krea 2 INT8, prompt enhancer, optional extra KSampler, 1.5 upscale ([19:22]–[19:51]).
- **Outputs:** Bigger image with more detail, described as looking like a real photo ([19:32]–[19:59]).
- **Key settings / steps:** Use the extra-pass variant with 1.5 upscale before the second KSampler ([19:32]–[19:54]).
- **Evidence timestamps:** [19:22]–[19:41]; [19:41]–[20:01].

### Z Image Turbo INT8 workflow

- **Purpose:** Test the INT8 version of Z Image Turbo ([20:04]–[20:43]).
- **Inputs:** Z Image Turbo INT8 model, prompt ([20:04]–[20:14]).
- **Outputs:** Generated image; first run 9 seconds, later 4 seconds, or 3 seconds with Sage attention ([20:12]–[20:21]).
- **Key settings / steps:** Reuse the episode 1 workflow with the INT8 model and optionally Sage attention ([20:06]–[20:21]).
- **Evidence timestamps:** [20:04]–[20:21]; [20:21]–[20:43].

## Ep26 — Train Krea 2 LoRA Online, Use It Locally in ComfyUI (Ep26)
- URL: https://www.youtube.com/watch?v=XyMuTsDsvEY
- **Evidence:** `watch-reports/26_XyMuTsDsvEY_Train_Krea_2_LoRA_Online__Use_It_Locally_in_ComfyUI__Ep26_.md` (timestamped transcript)

### Online style LoRA training workflow

- **Purpose:** Train a reusable digital-painting style LoRA ([01:52]–[05:20]).
- **Inputs:** 20 consistent style images, unique trigger word, 1,000 steps, highest resolution, learning rate `0.0001` ([02:02]–[05:03]).
- **Outputs:** Downloadable LoRA file; training took about 8 minutes and cost $3 ([05:27]–[06:09]).
- **Key settings / steps:** Use ordered filenames, optionally TXT captions with matching names, upload images, set trigger/steps/resolution/learning rate, and start training ([03:07]–[05:20]).
- **Evidence timestamps:** [01:52]–[02:32]; [03:07]–[05:20]; [05:27]–[06:09].

### Online character LoRA training workflow

- **Purpose:** Train a character LoRA from one original character and AI-generated variations ([06:11]–[07:44]).
- **Inputs:** 16 images, unique trigger word, 700 steps, max resolution, learning rate `0.0001` ([06:17]–[07:38]).
- **Outputs:** Downloadable character LoRA ([05:27]–[05:33]; [07:38]–[07:44]).
- **Key settings / steps:** Vary poses and outfits so the learned pattern is the face, not the clothing ([06:37]–[07:02]).
- **Evidence timestamps:** [06:17]–[07:02]; [07:07]–[07:44].

### Krea workflow with LoRA download links

- **Purpose:** Provide a Krea 2 test workflow with both FP8 and INT8 Krea 2 models and a LoRA download link ([08:12]–[08:40]).
- **Inputs:** FP8 or INT8 Krea 2 model, shared style LoRA, prompt, trigger word ([08:19]–[08:43]).
- **Outputs:** Generated test images from selected LoRA and model ([08:40]–[09:35]).
- **Key settings / steps:** Use INT8 for speed, organize LoRAs in folders, and enable nested LoRA menus through RG3 ([08:24]–[09:20]).
- **Evidence timestamps:** [08:12]–[08:30]; [08:40]–[09:20].

### Krea LoRA conversion workflow

- **Purpose:** Make Fal AI Krea 2 LoRAs usable in ComfyUI ([09:43]–[10:47]).
- **Inputs:** Unsupported Fal AI Krea 2 LoRA, optional output name ([10:08]–[10:39]).
- **Outputs:** New LoRA file with `ComfyUI` in the name or custom name ([10:30]–[10:56]).
- **Key settings / steps:** Add Krea LoRA Converter PixAroma unconnected, select the LoRA, confirm green compatibility detection, optionally name it, click convert, then remove the node and select the converted LoRA ([09:55]–[10:56]).
- **Evidence timestamps:** [09:53]–[10:27]; [10:30]–[10:56]; [14:08]–[14:41]; [16:14]–[16:28].

### LoRA strength XY plot testing workflow

- **Purpose:** Compare multiple LoRA strengths in one workflow run ([11:55]–[13:34]).
- **Inputs:** Power LoRA Loader with a single LoRA, XY plot node, list of strength values ([12:02]–[12:46]).
- **Outputs:** Seven-image comparison grid showing strength impact ([12:35]–[12:59]).
- **Key settings / steps:** Add XY plot after VAE decode, choose `LoRA strength`, list values including `0`, `0.2`, `0.5`, `0.75`, `1`, and higher, and run each value ([11:55]–[12:55]).
- **Evidence timestamps:** [11:55]–[12:46]; [12:49]–[13:34].

### Style LoRA fixed-seed comparison workflow

- **Purpose:** Compare unconverted and converted style LoRA with the same seed and prompt ([13:37]–[14:47]).
- **Inputs:** Quest Paint LoRA, trigger words, simple hammer prompt, fixed seed ([13:42]–[13:58]).
- **Outputs:** After conversion, the expected painted style with texture and detail ([14:35]–[14:47]).
- **Key settings / steps:** Use a fixed seed so the LoRA effect is clear, then convert the Fal LoRA and rerun ([13:49]–[14:41]).
- **Evidence timestamps:** [13:37]–[14:03]; [14:08]–[14:47].

### Prompt pack multi-prompt testing workflow

- **Purpose:** Test many prompts from a list in one workflow ([17:15]–[17:35]).
- **Inputs:** ChatGPT-generated list of 20 prompts, prompt pack node connected to prompt path with trigger word retained ([17:15]–[17:30]).
- **Outputs:** One workflow run per prompt, 20 runs total ([17:30]–[17:35]).
- **Key settings / steps:** Connect prompt pack node so all generated prompts keep the lower trigger word in place ([17:23]–[17:32]).
- **Evidence timestamps:** [17:15]–[17:35].

## Ep27 — How to Outpaint in ComfyUI + New Control Panel, Run Log & Text Join (Ep27)
- URL: https://www.youtube.com/watch?v=mlpAQOCoy1E
- **Evidence:** `watch-reports/27_mlpAQOCoy1E_How_to_Outpaint_in_ComfyUI___New_Control_Panel__Run_Log___Text_Join__E.md` (timestamped transcript)

### Square-to-landscape outpaint workflow

- **Purpose:** Extend a square image into a landscape while keeping the original intact ([01:46]–[02:16]).
- **Inputs:** Square image, Flux Klein 9B INT8 model, text encoder, outpaint LoRA, VAE, prompt, ratio or side gray bars ([00:47]–[02:31]).
- **Outputs:** Landscape outpainted image with original pasted back and edge blur ([01:53]–[02:11]).
- **Key settings / steps:** Choose ratio or manually drag side gray bars, run, then use outpaint stitch to preserve original content ([02:31]–[03:33]).
- **Evidence timestamps:** [01:46]–[03:33].

### By-side custom outpaint workflow

- **Purpose:** Add different amounts of gray area to individual sides ([02:44]–[03:04]).
- **Inputs:** Image, by-side mode, dragged gray bars on right/bottom/left/top ([02:44]–[03:04]).
- **Outputs:** Outpainted image with generated content only in added gray areas ([03:15]–[03:33]).
- **Key settings / steps:** Use edge arrows to drag bars; top can remain unchanged; snap-to-multiple rounds custom values to 16 ([02:48]–[05:16]).
- **Evidence timestamps:** [02:44]–[03:04]; [05:00]–[05:16].

### LoRA trigger-word prompt workflow

- **Purpose:** Combine LoRA trigger words with a normal prompt for outpainting ([09:25]–[11:24]).
- **Inputs:** LoRA Loader Pixaroma text output, optional manual trigger words, prompt text, Text Join node ([09:25]–[10:45]).
- **Outputs:** Joined prompt connected to text encode node ([11:20]–[11:24]).
- **Key settings / steps:** Select trigger words in LoRA info, connect the LoRA loader text output to Text Join, add prompt text, rename labels, and set separator such as comma ([07:20]–[11:20]).
- **Evidence timestamps:** [07:20]–[08:00]; [09:25]–[11:24].

### Bunny portrait-to-landscape prompted outpaint workflow

- **Purpose:** Extend a portrait bunny image into a landscape room and optionally force a panda into the generated area ([11:26]–[12:37]).
- **Inputs:** Bunny image, `3:2` ratio, left-side added space, trigger words, prompt such as "there is also a panda on the left" or "large panda on the left", fixed seed ([11:26]–[12:24]).
- **Outputs:** Landscape room with generated rest of room and panda variation ([11:38]–[12:31]).
- **Key settings / steps:** Keep seed fixed when comparing prompt changes; remove object prompt afterward to avoid it appearing in every scene ([12:10]–[12:37]).
- **Evidence timestamps:** [11:26]–[12:37].

### Dancer seam/feather comparison workflow

- **Purpose:** Test visible transition edges and improve blending with feather and color match ([13:13]–[14:32]).
- **Inputs:** Dancer image with vignette, landscape ratio, side gray bars, fixed seed, feather and color-match settings ([13:13]–[14:32]).
- **Outputs:** Outpainted result with adjustable transition quality ([13:27]–[14:32]).
- **Key settings / steps:** Use new fixed seed to compare results; increase feather for more blur; try color match values; use Fix node to reset to feather `64` and color match `100` ([13:35]–[14:32]).
- **Evidence timestamps:** [13:13]–[14:32].

### Bypass-stitch full regeneration workflow

- **Purpose:** Compare original-preserving stitched output with full-image regeneration for smoother transitions ([14:34]–[15:46]).
- **Inputs:** Same outpaint workflow, bypass switch for outpaint stitch, new seed for comparison ([14:34]–[15:12]).
- **Outputs:** Non-stitched output with same input/output size and better transitions, but original may be slightly recreated ([15:02]–[15:28]).
- **Key settings / steps:** Disable original-image stitching to bypass outpaint stitch; re-enable to return to stitched mode ([14:45]–[15:46]).
- **Evidence timestamps:** [14:34]–[15:46].

### Cat bottom-extension workflow

- **Purpose:** Extend only the bottom of a cat image to show more of the cat's body ([16:02]–[16:18]).
- **Inputs:** Cat image, bottom-only gray bars, fixed/new seed trials ([16:02]–[16:18]).
- **Outputs:** Image with generated missing lower cat body ([16:11]–[16:18]).
- **Key settings / steps:** Add gray only at the bottom instead of all sides; try multiple seeds ([16:07]–[16:18]).
- **Evidence timestamps:** [16:02]–[16:18].

### Person outpaint and run-log workflow

- **Purpose:** Add side and bottom space around a person and record run times ([17:00]–[17:00]; [16:20]–[17:00]).
- **Inputs:** Man image, side gray bars, bottom gray bar, Run Log Pixaroma, optional notes ([17:00]–[17:24]; [20:36]–[21:05]).
- **Outputs:** Outpainted person image and log of up to 10 run times/notes ([17:08]–[17:24]; [20:36]–[21:05]).
- **Key settings / steps:** Consider 1 megapixel instead of 1.5 if original is much smaller than outpaint version; export log as TXT if needed ([17:14]–[17:24]; [21:03]–[21:05]).
- **Evidence timestamps:** [16:20]–[17:24]; [20:36]–[21:05].

### Control-panel demonstration workflow

- **Purpose:** Control many workflow values from one node ([17:27]–[20:33]).
- **Inputs:** Control Panel Pixaroma connected to steps, CFG, sampler name, boolean enable-mask setting, and seed ([17:52]–[20:33]).
- **Outputs:** Central sliders/switches that drive those inputs ([18:02]–[20:33]).
- **Key settings / steps:** Add controls, open Control settings, rename labels, set min/max and step size, filter sampler list, rename boolean labels, change colors, remove controls ([18:28]–[20:19]).
- **Evidence timestamps:** [17:27]–[20:33].

## Ep28 — Pause LLM Text and Create a Reusable Prompt Library in ComfyUI (Ep28)
- URL: https://www.youtube.com/watch?v=MxDXleDkVvM
- **Evidence:** `watch-reports/28_MxDXleDkVvM_Pause_LLM_Text_and_Create_a_Reusable_Prompt_Library_in_ComfyUI__Ep28_.md` (timestamped transcript)

### Krea 2 text-to-image prompt-library workflow

- **Purpose:** Demonstrate inserting saved tags into a simple text-to-image workflow ([00:41]–[01:18]).
- **Inputs:** Krea 2 workflow, replacement CLIP/text encoder, Prompt PixelRoma with tags, prompt from library ([00:41]–[01:34]).
- **Outputs:** Image generated from tag-based prompt ([01:07]–[01:13]; [04:17]–[04:33]).
- **Key settings / steps:** Connect Prompt PixelRoma to prompt input, type `@`, select tags, and run ([01:13]–[02:03]; [04:02]–[04:17]).
- **Evidence timestamps:** [00:41]–[01:49]; [04:02]–[04:33].

### Text-category tag-combination workflow

- **Purpose:** Build reusable single-prompt tags in categories such as styles and characters ([02:14]–[04:02]).
- **Inputs:** Tag names, longer prompts, selected category, inserted `@` tags ([02:22]–[04:00]).
- **Outputs:** Combined prompts such as bunny with watercolor or oil-painting style ([04:02]–[04:33]).
- **Key settings / steps:** Create category, create tags with short names and long prompts, insert tags with `@`, replace style tags to compare results ([02:22]–[04:33]).
- **Evidence timestamps:** [02:14]–[04:33].

### Random-category and list-combination workflow

- **Purpose:** Generate varied prompts by randomizing categories and list items ([04:44]–[07:10]).
- **Inputs:** `*` category tags, `#` list tags, list mode (shuffle/random/order), run count such as 10 ([04:44]–[07:01]).
- **Outputs:** Multiple images using different random style/item combinations ([05:08]–[07:10]).
- **Key settings / steps:** Add a steampunk style tag, use `@bunny` plus `*styles`, create a cute-animals list with one animal per line, then use `#cute animals` plus a random style ([04:36]–[07:04]).
- **Evidence timestamps:** [04:44]–[07:10].

### Wired-text prompt-order workflow

- **Purpose:** Combine library text with text from other nodes such as LoRA trigger words ([07:12]–[08:10]).
- **Inputs:** Prompt PixelRoma library text, wired text node, Mine first/Wired first setting, separator setting ([07:12]–[08:10]).
- **Outputs:** Joined prompt sent into the workflow ([07:47]–[07:53]).
- **Key settings / steps:** Connect wired text, choose which text comes first, and choose separator such as comma or pipe ([07:31]–[08:10]).
- **Evidence timestamps:** [07:12]–[08:10].

### Krea 2 prompt enhancer with Pause Text workflow

- **Purpose:** Generate an LLM prompt, pause for editing, then continue to image generation ([11:00]–[14:01]).
- **Inputs:** Krea 2 workflow, Text Join with formula, user prompt, Qwen/Kwen Text Generate, Pause Text node ([11:02]–[11:45]).
- **Outputs:** LLM-generated prompt that can be regenerated, edited, reset, copied, or continued into an image ([12:22]–[13:48]).
- **Key settings / steps:** Add Pause Text after Text Generate, use pass mode for no pause or pause mode for editing, use Regenerate for a new prompt, edit text, then Continue/Run/Keep as needed ([11:38]–[13:48]).
- **Evidence timestamps:** [11:00]–[14:01].

### Image-to-prompt edit-and-continue workflow

- **Purpose:** Generate a prompt from a reference image, edit it, and generate a similar image ([14:21]–[15:32]).
- **Inputs:** Reference image, prompt enhancer, Text Generate, Pause Text, edited color/object text, optional fixed seed, Keep option ([14:21]–[15:20]).
- **Outputs:** Similar image with controlled changes such as orange/purple/yellow top cube ([14:46]–[15:20]).
- **Key settings / steps:** Load reference, generate prompt, edit in Pause Text, use Continue; use fixed seed and Keep when only small prompt changes should vary ([14:26]–[15:20]).
- **Evidence timestamps:** [14:21]–[15:44].

### Prompt-only-from-image workflow

- **Purpose:** Generate prompts from images separately for use in other workflows ([15:45]–[16:01]).
- **Inputs:** Image, random seed node, image-to-prompt workflow ([15:45]–[15:54]).
- **Outputs:** Text prompt that can feed Z Image, Qwen, or any other text-prompt workflow ([15:54]–[16:01]).
- **Key settings / steps:** Seed is random by default so each run generates a new prompt ([15:45]–[15:54]).
- **Evidence timestamps:** [15:45]–[16:01].

## Ep29 — ComfyUI MiniMax H3: Best Video Generation Workflows (Ep29)
- URL: https://www.youtube.com/watch?v=267y00jaOUc
- **Evidence:** `watch-reports/29_267y00jaOUc_ComfyUI_MiniMax_H3__Best_Video_Generation_Workflows__Ep29_.md` (timestamped transcript)

### MiniMax H3 text-to-video

- **Purpose:** Generate video from text prompt using MiniMax H3 [05:45]–[05:47], [06:14]–[06:17].
- **Inputs:** Text prompt; MiniMax H3 model, text encoder, required models/files per workflow note [06:10]–[06:17], [09:04]–[09:10], [13:49]–[14:08].
- **Outputs:** Generated video [14:18]–[14:23], [15:20]–[16:00].
- **Key settings / steps:** Use pruned INT8 model; KSampler 20 steps, CFG 1, no negative prompt, res multi step sampler, simple or beta scheduler; higher resolution increases time nonlinearly [06:32]–[06:43], [14:08]–[14:25], [16:08]–[16:32].
- **Evidence timestamps:** [05:45]–[06:49], [13:49]–[16:32]

### MiniMax H3 first-frame-to-video

- **Purpose:** Animate a chosen image as the first frame [17:33]–[17:41].
- **Inputs:** First frame image; prompt; duration; MiniMax H3 first-last-frame model [17:44]–[17:56], [19:37]–[20:02].
- **Outputs:** Generated video starting from provided image [20:13]–[20:25].
- **Key settings / steps:** Image connected to MiniMax node first-frame input; longest-side node makes dimensions multiples of 32, preserves ratio, optional crop position; duration scales roughly linearly [17:47]–[18:33], [18:36]–[19:35], [20:52]–[21:11].
- **Evidence timestamps:** [17:33]–[21:23]

### MiniMax H3 first-last-frame / last-frame-to-video

- **Purpose:** Control video ending image or both first and last frames [22:xx not fully transcribed in notes], [23:24]–[23:51].
- **Inputs:** Last frame image (and optionally first frame); prompt; MiniMax first-last-frame model [23:24]–[23:28], [23:45]–[23:51].
- **Outputs:** Video ending on chosen image [23:28]–[23:44].
- **Key settings / steps:** Connect image to last-frame input; leave first-frame empty to let model invent beginning [23:24]–[23:30].
- **Evidence timestamps:** [23:24]–[23:51]

### MiniMax H3 reference-to-video

- **Purpose:** Generate new video from reference images rather than fixed first/last frame [23:51]–[24:18].
- **Inputs:** 2-3+ reference images; prompt; MiniMax reference-to-video model [23:53]–[24:06], [24:18]–[24:31], [24:48]–[24:56].
- **Outputs:** Generated video inspired by references [24:31]–[24:45].
- **Key settings / steps:** Use reference model; screenshot references and prompt ChatGPT for reference-to-video; can connect more images (max 9 mentioned) and 3 short clips / 12 files combined mentioned; custom ratios/portrait-landscape selection [23:53]–[25:31], [25:42]–[25:50].
- **Evidence timestamps:** [23:51]–[25:50]

## Ep30 — ComfyUI Krea 2 Edit + MiniMax H3 Prompts Generated Locally (Ep30)
- URL: https://www.youtube.com/watch?v=rGVf3m19yM8
- **Evidence:** `watch-reports/30_rGVf3m19yM8_ComfyUI_Krea_2_Edit___MiniMax_H3_Prompts_Generated_Locally__Ep30_.md` (timestamped transcript)

### Crea 2 edit workflow (LoRA/node-based)

- **Purpose:** Edit images using Crea 2 LoRA/nodes, not a true edit model [00:34]–[00:46].
- **Inputs:** Source image; prompt/edit instruction; Crea 2 model, clip, edit LoRA, VAE; required custom nodes [00:48]–[01:54], [02:21]–[02:32].
- **Outputs:** Edited image [03:17]–[03:26].
- **Key settings / steps:** Install Pixel Roma nodes, Crea 2 enhancer, Crea 2 identity node; load edit LoRA strength 1; load image max 1MP; image info feeds width/height to empty latent; prompt outfit change example; seed/settings affect result [00:48]–[02:32], [01:57]–[03:26], [04:49]–[05:12].
- **Evidence timestamps:** [00:17]–[05:35]

### Crea 2 custom resolution workflow

- **Purpose:** Edit with manual output dimensions rather than image-derived dimensions [05:42]–[05:53].
- **Inputs:** Character image and/or background image depending on variant; prompt; resolution settings [05:42]–[06:34].
- **Outputs:** Edited/composited image [06:18]–[06:24].
- **Key settings / steps:** Uses resolution node for width/height; example places character into specific background via two load image nodes [05:44]–[06:34].
- **Evidence timestamps:** [05:42]–[06:34]

### Local AI prompt generation for Minimax

- **Purpose:** Generate Minimax-ready prompts locally in text-to-video, first-frame, and first-last-frame formats [13:42]–[14:18], [15:04]–[15:14].
- **Inputs:** Short idea prompt; optional first/last frame images; duration [13:55]–[14:14], [15:06]–[15:14].
- **Outputs:** Generated prompt formatted for Minimax; preview/copy/edit before running Minimax workflow [13:42]–[13:47], [15:00]–[15:06].
- **Key settings / steps:** Connect first-frame/last-frame inputs to switch prompt mode; enable free VRAM when used inside bigger workflow; fixed or random seed; add short prompt, choose duration, generate; can edit manually before using in Minimax workflow from episode 29 [14:00]–[14:56], [15:00]–[15:14].
- **Evidence timestamps:** [13:20]–[15:31]

## Ep31 — MiniMax Music 3 + Local AI Prompt Generator (Ep31)
- URL: https://www.youtube.com/watch?v=IsMHkddDNxk
- **Evidence:** `watch-reports/31_IsMHkddDNxk_MiniMax_Music_3___Local_AI_Prompt_Generator__Ep31_.md` (timestamped transcript)

### Local AI prompt generator (text/image/video/audio capable node family)

- **Purpose:** Generate prompts locally for workflows/models using selectable formulas/models [01:17]–[02:05].
- **Inputs:** Short idea/prompt; optional image/video/audio depending on formula; model/formula selection [02:39]–[02:47], [07:51]–[08:09].
- **Outputs:** Detailed prompt text [02:47]–[03:04].
- **Key settings / steps:** Match formula to model; fixed seed reuses result; random seed regenerates; copy/show output; save prompts; free VRAM unloads model after run; can chain nodes [01:58]–[03:29], [03:51]–[04:00], [05:24]–[05:35].
- **Evidence timestamps:** [01:17]–[05:35], [07:51]–[09:41]

### MiniMax Music 3 caption and lyrics generator

- **Purpose:** Generate music caption and lyrics for MiniMax Music 3 [09:49]–[10:05].
- **Inputs:** Idea, duration, verses mode, voice/instrumental mode [11:09]–[11:24].
- **Outputs:** Caption and lyrics (or instrumental marker) [11:28]–[11:52], [12:40]–[12:51].
- **Key settings / steps:** Uses music prompt Pix Aroma node; formula built around 3.5 4B model; runs twice for voice (caption then lyrics), once for instrumental; duration up to 300s custom; reroll changes seed; free VRAM available [10:09]–[10:28], [11:27]–[12:18], [12:31]–[12:51].
- **Evidence timestamps:** [09:42]–[13:08]

### MiniMax Music 3 generation workflow

- **Purpose:** Generate music from caption/lyrics using MiniMax Music 3 [13:08]–[13:15].
- **Inputs:** Caption, lyrics, duration; diffusion model and text encoder [13:11]–[13:29], [29:01]–[29:12].
- **Outputs:** Generated music/audio [29:51]–[31:13].
- **Key settings / steps:** Small diffusion model, FP16 alternative available, INT8 preferred when available; larger text encoder cannot be used for prompt generation; cloud RunningHub option has simple caption/lyrics/duration inputs and quality tiers/credits [13:11]–[13:31], [28:47]–[29:29].
- **Evidence timestamps:** [13:08]–[13:31], [28:47]–[31:13]

## Ep32 — ComfyUI MiniMax H3 Speed LoRA + VRAM Monitor Nodes (Ep32)
- URL: https://www.youtube.com/watch?v=vPY1tG4XnCY
- **Evidence:** `watch-reports/32_vPY1tG4XnCY_ComfyUI_MiniMax_H3_Speed_LoRA___VRAM_Monitor_Nodes__Ep32_.md` (timestamped transcript)

### MiniMax H3 text-to-video with speed LoRA

- **Purpose:** Speed up MiniMax H3 text-to-video generation by using speed LoRA and fewer steps [00:00]–[00:10], [01:30]–[01:52].
- **Inputs:** Prompt; MiniMax H3 models from episode 29; speed LoRA [01:32]–[01:52], [02:50]–[02:55].
- **Outputs:** Generated video faster than 20-step baseline [05:19]–[05:30], [07:32]–[07:57].
- **Key settings / steps:** Update easy install/Pixel-a-Roma nodes/ComfyUI; start with kitchen attention args or use nodes but not both; add LoRA loader after diffusion model before K sampler; shift 6 instead of default 12; Euler+simple 8 steps best balance; 4 steps faster but worse audio; best quality without LoRA at 20 steps [00:13]–[01:01], [01:55]–[02:15], [02:55]–[03:20].
- **Evidence timestamps:** [00:00]–[07:57]

## Ep33 — Image to 3D Made Easy: Trellis 2 + Pixal3D in ComfyUI (Ep33)
- URL: https://www.youtube.com/watch?v=BVpE-g39SZU
- **Evidence:** `watch-reports/33_BVpE-g39SZU_Image_to_3D_Made_Easy__Trellis_2___Pixal3D_in_ComfyUI__Ep33_.md` (timestamped transcript)

### Trellis 2 image-to-3D

- **Purpose:** Turn a flat image into a 3D model in ComfyUI [00:01]–[00:05], [02:56]–[03:00].
- **Inputs:** Source image; Trellis model; clip vision model; shape VAE; texture VAE; remove-background model [03:16]–[03:49], [05:04]–[05:12].
- **Outputs:** 3D model preview in ComfyUI; GLB file saved to output/3D with trellis two prefix [05:19]–[05:36], [06:24]–[07:09].
- **Key settings / steps:** Update ComfyUI/Pixel-Roma nodes; download required models; create diffusion_models/3D folder; press R to refresh node definitions; upload image, choose seed, run; workflow crops square, removes background, generates blob/form/refine/upscale/color/cleanup stages [00:24]–[00:41], [03:19]–[04:03], [05:04]–[06:24].
- **Evidence timestamps:** [00:01]–[07:58]

### Pixal3D / Pixel3D image-to-3D (mentioned)

- **Purpose:** Alternative image-to-3D workflow family mentioned alongside Trellis 2 [00:05]–[00:11].
- **Inputs:** - none mentioned
- **Outputs:** Quick 3D model/renders without full 3D app [00:09]–[00:13].
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** [00:05]–[00:13]

## Ep34 — Pixal3D Multiview in ComfyUI | Load & Save 3D Nodes (Ep34)
- URL: https://www.youtube.com/watch?v=LSDLengs4hY
- **Evidence:** `watch-reports/34_LSDLengs4hY_Pixal3D_Multiview_in_ComfyUI___Load___Save_3D_Nodes__Ep34_.md` (timestamped transcript)

### Workflow — Fast multiview 3D without colors or textures

- **Purpose:** Generate a quicker 3D model from up to four views with no colors or textures ([02:03]–[02:17]).
- **Inputs:** Front, back, and side images, Pixal3D multiview model, background-removal models, workflow notes, seed ([02:17]–[03:56]).
- **Outputs:** A rotatable 3D model with geometry only ([04:12]–[04:24]).
- **Key settings / steps:** Update Pixaroma nodes and ComfyUI; download required models; press R to refresh node definitions; load each view; switch off views you do not have; run the workflow, which removes backgrounds, crops to square, adds a black background, and builds/refines geometry in stages ([00:13]–[04:12]).
- **Evidence timestamps:** [02:03]–[07:49].

### Workflow — Higher-geometry multiview 3D

- **Purpose:** Create more detailed geometry from the same four views at higher quality ([07:49]–[08:07]).
- **Inputs:** Same four views, higher upsample triangle count ([07:55]–[08:09]).
- **Outputs:** A more detailed model with more pieces, open edges, and broken edges ([08:12]–[08:43]).
- **Key settings / steps:** Set the upsample triangle count; the creator got better results with a moderate size than a bigger one; expect around three times longer generation ([07:58]–[08:18]).
- **Evidence timestamps:** [07:49]–[09:37].

### Workflow — Save 3D with colors

- **Purpose:** Save a 3D model together with vertex colors as a base for a clean render ([09:37]–[10:30]).
- **Inputs:** Generated 3D model, color-saving branch of the workflow ([09:39]–[10:30]).
- **Outputs:** Colored model that can be used as base information for a Flux Klein render ([10:18]–[10:30]).
- **Key settings / steps:** Use this workflow when a cheap colored base is useful; accept smudged, jagged colors because each triangle holds one color and there are no clean loops ([09:41]–[10:17]).
- **Evidence timestamps:** [09:37]–[10:30].

### Workflow — Textured 3D models (low and high quality)

- **Purpose:** Create textured rather than merely colored 3D models that resemble the original images ([10:30]–[11:31]).
- **Inputs:** Robot or other subject, all four views, higher quality texture option, seed ([10:49]–[11:26]).
- **Outputs:** Textured 3D model, with some holes in geometry depending on seed ([11:10]–[11:31]).
- **Key settings / steps:** Enable all four views so the AI does not guess sides; choose the high-quality texture option; generation took 2 minutes 41 seconds on a 24 GB VRAM card; try different seeds to reduce holes ([10:51]–[11:31]).
- **Evidence timestamps:** [10:30]–[11:31].

### Workflow — Flux Klein render from a 3D model

- **Purpose:** Turn any own, generated, or downloaded 3D model into a clean AI image with controllable view and size ([11:31]–[13:30]).
- **Inputs:** Loaded 3D model, view selection, size, universal prompt, seed ([11:43]–[12:41]).
- **Outputs:** AI-rendered image in around 3 seconds that can be compared with the raw model ([12:32]–[13:15]).
- **Key settings / steps:** Load the model with the load 3D Pixaroma node; switch views; choose square or set portrait/landscape before running; adapt the universal prompt to the subject; upload models from the 3D folder sorted by date; regenerate for a different seed when needed ([11:45]–[13:30]).
- **Evidence timestamps:** [11:31]–[14:14].

### Workflow — Angle-preserving render with lower denoise

- **Purpose:** Keep the angle and details closer to the original 3D view at the cost of creativity ([13:46]–[14:14]).
- **Inputs:** 3D model view, denoise setting 0.7, prompt, seed ([13:46]–[14:29]).
- **Outputs:** Render that preserves pose and details, sometimes also preserving imperfections ([13:57]–[14:55]).
- **Key settings / steps:** Reduce denoise to 0.7 to keep more from the original image; raise it toward 1 for more freedom and behavior like the previous workflow; play with noise, seed, and prompts ([14:14]–[14:55]).
- **Evidence timestamps:** [13:46]–[14:55].

### Workflow — Simple tiki project from model to final image

- **Purpose:** Demonstrate a full small project from a generated 3D model to a finished themed render ([14:55]–[17:00]).
- **Inputs:** Tiki 3D model from the first workflow, render workflow, personalized prompt, fixed seed, background choices ([14:55]–[16:26]).
- **Outputs:** Studio, jungle, and rock renders of the tiki head with optional added ruby eyes ([15:45]–[16:51]).
- **Key settings / steps:** Rename the model to find it later; generate with the first workflow; upload it in the render workflow and set the exact pose by zooming; change the prompt to a tiki made of brown-orange wood and remove previous color information; try a jungle background; keep a liked seed and change angle; add details not present in the geometry ([14:57]–[16:51]).
- **Evidence timestamps:** [14:55]–[17:00].

## Ep35 — MiniMax FastH3 in ComfyUI | Text to Video and Image to Video (Ep35)
- URL: https://www.youtube.com/watch?v=aetgyCY7UOc
- **Evidence:** `watch-reports/35_aetgyCY7UOc_MiniMax_FastH3_in_ComfyUI___Text_to_Video_and_Image_to_Video__Ep35_.md` (timestamped transcript)

### Workflow — Text to video

- **Purpose:** Generate a video from a long structured prompt alone ([02:36]–[02:40]).
- **Inputs:** Orientation and size, duration, prompt, fixed or random seed ([04:00]–[04:50]).
- **Outputs:** A generated video with speech, sound effects, and optional music ([05:25]–[05:40]).
- **Key settings / steps:** Start ComfyUI normally; use the workflow's attention nodes; choose portrait or landscape; use starred sizes for speed or full HD with enough VRAM; choose 4 to 15 seconds; paste the AI-generated prompt; run and change seed or resolution if quality is low ([02:36]–[06:56]).
- **Evidence timestamps:** [02:36]–[10:34].

### Workflow — First frame to video

- **Purpose:** Animate a supplied first-frame image while controlling the starting subject ([10:36]–[10:51]).
- **Inputs:** Uploaded image, longest-side size, keep ratio, first-frame connection, prompt, optional free-VRAM node ([10:42]–[11:49]).
- **Outputs:** An animated image-based video; the example took 47 seconds ([11:49]–[12:03]).
- **Key settings / steps:** Upload the image; set the longest side to a compatible multiple of 32; use keep ratio; use the separate gem formula for this workflow; connect the image as the first frame in the MiniMax H3 node; bypass free VRAM if unwanted ([10:51]–[11:49]).
- **Evidence timestamps:** [10:36]–[12:13].

### Workflow — First frame and last frame to video

- **Purpose:** Generate a video that starts on one image and ends on another ([12:13]–[12:24]).
- **Inputs:** First image, last image, crop/match node, prompt mentioning both pictures, duration ([12:13]–[12:37]).
- **Outputs:** A transition video ending on the last frame; the first test took 50 seconds ([13:01]–[13:16]).
- **Key settings / steps:** Connect both images; use the crop/match node for the last frame; use the separate gem formula that knows how to end on the last frame; upload both images to Gemini or provide a screenshot when generating the prompt ([12:31]–[13:44]).
- **Evidence timestamps:** [12:13]–[13:58].

### Workflow — Cloud versions on Running Hub

- **Purpose:** Run the same three workflows in the cloud without local model or dependency setup ([14:00]–[14:16]).
- **Inputs:** Login, chosen workflow, orientation, size, duration, generated prompt, run option ([14:22]–[15:08]).
- **Outputs:** Cloud-generated videos visible in the task list ([15:09]–[15:24]).
- **Key settings / steps:** Open the Pixaroma site, find Running Hub cloud workflows, sort by text-to-video or image-to-video, log in, launch on cloud, choose orientation and size, add the long prompt, click run ([14:02]–[15:08]).
- **Evidence timestamps:** [14:00]–[15:49].

## Ep36 — ComfyUI Qwen Image 2.1 Tutorial | Generate, Edit, Inpaint & More (Ep36)
- URL: https://www.youtube.com/watch?v=OBZDYDFay9o
- **Evidence:** `watch-reports/36_OBZDYDFay9o_ComfyUI_Qwen_Image_2.1_Tutorial___Generate__Edit__Inpaint___More__Ep36.md` (timestamped transcript)

### Text-to-image base workflow

- **Purpose:** Generate images from a long detailed prompt with Qwen Image 2.1 [01:25]–[01:44], [03:22]–[03:44].
- **Inputs:** Main diffusion model, text encoder, VAE [02:23]–[02:42]; orientation/size [02:53]–[03:10]; long prompt [03:22]–[03:34]; fixed or random seed [03:39]–[03:44].
- **Outputs:** A generated image, demonstrated with a bunny result [03:54]–[03:57].
- **Key settings / steps:** Update Easy Install, Pixaroma nodes, and ComfyUI first [00:17]–[00:39]; refresh node definitions after model placement [02:42]–[02:49]; use the kitchen attention node or launch with attention enabled [03:13]–[03:22]; use 25 steps [04:04]–[04:13].
- **Evidence timestamps:** [00:17]–[04:28].

### Text-to-image with Gemini-generated prompt

- **Purpose:** Avoid writing long prompts manually by generating them with a Gemini Gem [04:33]–[05:14].
- **Inputs:** Short idea entered into the Gemini Gem [05:00]–[05:08], included Gemini formula [04:42]–[04:49], workflow prompt area [05:08]–[05:14].
- **Outputs:** A copied long detailed prompt that is pasted into the workflow and then an image [05:06]–[05:23].
- **Key settings / steps:** Copy the generated prompt [05:06]–[05:10], use the replace button [05:08]–[05:14], regenerate for another prompt if needed [05:21]–[05:23], and try different seeds [05:35]–[05:44].
- **Evidence timestamps:** [04:33]–[05:44].

### Low-VRAM text-to-image workflow

- **Purpose:** Provide a smaller, faster version of the text-to-image setup [08:00]–[08:08].
- **Inputs:** Same main model setup with fewer available sizes [08:00]–[08:08].
- **Outputs:** Generated images with size-dependent generation time [08:10]–[08:27].
- **Key settings / steps:** Choose among fewer sizes [08:00]–[08:08]; presenter reports about 6 seconds locally but over a minute on an older 6 GB VRAM card at larger sizes [08:17]–[08:27].
- **Evidence timestamps:** [08:00]–[08:29].

### Local AI prompt-enhancer text-to-image workflow

- **Purpose:** Generate long prompts locally using the included Qwen text encoder instead of Gemini or similar services [08:29]–[08:37].
- **Inputs:** Short idea into the AI prompt Pixaroma node [08:37]–[08:40], adjustable formula settings/presets [08:42]–[08:49], and the existing text encoder [08:49]–[08:56].
- **Outputs:** A long prompt that feeds the text-to-image workflow [08:53]–[09:00].
- **Key settings / steps:** Select the preset added by the presenter [08:46]–[08:49]; use the roll button for another prompt [09:03]–[09:15]; prompt-generator seed stays fixed while image generation uses a different sampler seed [09:13]–[09:22].
- **Evidence timestamps:** [08:29]–[10:15].

### Image-to-prompt text-to-image workflow

- **Purpose:** Generate a prompt from an image and then use that prompt for a new text-to-image result [10:17]–[10:26].
- **Inputs:** An image used only for prompt derivation [10:17]–[10:28], a different AI prompt Pixaroma preset/formula [10:28]–[10:40].
- **Outputs:** A new image inspired by the prompt, such as a new cat with a similar background and pose [11:04]–[11:13].
- **Key settings / steps:** Use the default formula already selected in each workflow [10:35]–[10:44]; understand that the actual image is not seen by the model in this workflow [10:44]–[11:02].
- **Evidence timestamps:** [10:17]–[11:13].

### Prompt-only-from-image workflow

- **Purpose:** Extract a reusable long prompt from an image [11:13]–[11:26].
- **Inputs:** Loaded image [11:19]–[11:22] and the Qwen text encoder [11:17]–[11:22].
- **Outputs:** A long prompt that can be copied into other workflows [11:22]–[11:28].
- **Key settings / steps:** Use the AI prompt Pixaroma formula to describe the image [11:19]–[11:26]; click roll for a new prompt seed [11:28]–[11:33].
- **Evidence timestamps:** [11:13]–[11:33].

### Transparent-background text-to-image workflow

- **Purpose:** Generate images with transparent backgrounds [11:35]–[11:45].
- **Inputs:** Same base text-to-image workflow plus prompt terms such as RGBA and alpha channel [11:43]–[11:55], or a Gemini prompt requesting a transparent PNG [12:01]–[12:19].
- **Outputs:** Character or object images with the background removed [11:55]–[12:10].
- **Key settings / steps:** Mention RGBA or alpha channel explicitly [11:45]–[11:55]; Gemini prompts that request transparent PNG produce prompts containing RGBA [12:08]–[12:16].
- **Evidence timestamps:** [11:35]–[12:38].

### Turbo transparent-background workflow

- **Purpose:** Speed up transparent-background generation with a Lora-style turbo model [12:38]–[12:48].
- **Inputs:** Base transparent workflow, Laura loader node, downloadable Laura [12:38]–[12:48], advanced sampler [12:51]–[13:00].
- **Outputs:** Faster transparent PNG-style images [13:34]–[13:39].
- **Key settings / steps:** Use fewer steps, 6 instead of 25 [13:07]–[13:23]; presenter reports around 1 second instead of around 6 seconds in some cases [13:00]–[13:09]; bigger images save more time but may become overly textured [13:16]–[13:30].
- **Evidence timestamps:** [12:38]–[14:11].

### Single-image editing workflow

- **Purpose:** Edit one image with a prompt describing the desired change [14:22]–[14:56].
- **Inputs:** One loaded image [14:37]–[14:42], optional output size [14:42]–[14:50], edit prompt [14:50]–[14:56].
- **Outputs:** Edited image such as a night-scene conversion or a cat added to a chair [14:54]–[15:16].
- **Key settings / steps:** Default output size is 1 megapixel [14:44]–[14:50]; precise instructions work better when the model understands what is present [15:10]–[15:16].
- **Evidence timestamps:** [14:22]–[15:19].

### Turbo single-image editing workflow

- **Purpose:** Faster one-image editing [15:16]–[15:19].
- **Inputs:** A different image and a short edit instruction such as adding a golden star to a mug [15:19]–[15:25].
- **Outputs:** A similar regenerated image with the requested edit [15:25]–[15:46].
- **Key settings / steps:** Presenter says generation/edit took around 3 seconds [15:33]–[15:38]; model creates a new similar image rather than changing isolated pixels [15:38]–[15:46].
- **Evidence timestamps:** [15:16]–[15:46].

### Character-sheet workflow

- **Purpose:** Create multiple views of a character from one reference image [15:46]–[16:11].
- **Inputs:** Character image [15:46]–[15:52], landscape ratio for pose space [15:50]–[15:52], longer prompt split into editable parts [15:52]–[16:02].
- **Outputs:** A sheet with different views of the character [16:02]–[16:11].
- **Key settings / steps:** Use landscape ratio to leave room for other poses [15:50]–[15:52]; prompts are said to work with most images even without changes [15:58]–[16:04]; portraits may cause the model to invent the body [16:18]–[16:30]; low-VRAM version limits image size [16:52]–[16:59].
- **Evidence timestamps:** [15:46]–[16:59].

### Inpaint workflow 3 / inpaint-and-crop workflow

- **Purpose:** Keep the original image and attach only the edited part [17:01]–[17:07].
- **Inputs:** Image to edit [17:05]–[17:09], inpaint and crop node opened in mask editor [17:07]–[17:16], painted mask [17:15]–[17:21].
- **Outputs:** Image where only the masked area changes, demonstrated by recoloring a tie [17:33]–[17:51].
- **Key settings / steps:** Treat the mask as a hole revealing the edited image [17:19]–[17:26]; edits must stay in place rather than moving pose [17:26]–[17:33]; try a few seeds [17:43]–[17:47].
- **Evidence timestamps:** [17:01]–[17:55].

### Background-removal workflow

- **Purpose:** Remove backgrounds from existing images using the same Qwen model [17:57]–[18:06].
- **Inputs:** Existing image and a simple removal prompt [18:06]–[18:13].
- **Outputs:** Image with background removed, demonstrated with a bunny [18:13]–[18:19].
- **Key settings / steps:** Same model can handle generation and background removal [18:15]–[18:23]; complex backgrounds also worked in the presenter’s tests [18:25]–[18:34].
- **Evidence timestamps:** [17:57]–[18:38].

### AI-enhanced single-image editing workflow

- **Purpose:** Turn a short editing idea into a more detailed editing prompt before generating the image [18:38]–[18:53].
- **Inputs:** Short edit idea [18:41]–[18:46], prompt-enhancer step [18:46]–[18:53].
- **Outputs:** Image with multiple edits, such as warm lighting and Santa Claus on a chair [18:55]–[19:08].
- **Key settings / steps:** Add multiple requested changes in the short idea [18:57]–[19:04]; ask for more of a missing element if needed [19:06]–[19:12]; try different seeds [19:10]–[19:14].
- **Evidence timestamps:** [18:38]–[19:14].

### Sketch Pixarroma annotated-editing workflow

- **Purpose:** Add annotations to an image so the AI knows what to edit [19:14]–[19:28].
- **Inputs:** Image connected to the Sketch Pixarroma node [19:34]–[19:41], rectangles/circles/sketches/arrows with individual prompts [19:43]–[20:21].
- **Outputs:** Annotated image and adapted prompt that continue into the editing workflow [19:34]–[20:49], with a result containing the requested hat and red tie [20:53]–[20:59].
- **Key settings / steps:** Use delete for a clean image [19:41]–[19:46]; drag shapes to size them [19:49]–[19:53]; use undo for mistakes [19:53]–[19:58]; prompt is automatically adapted with phrases such as “inside the red box” and an instruction to remove marks [20:23]–[20:41]; annotations are guides, not masks [20:00]–[20:12]; avoid covering important parts [20:59]–[21:05]; use inpaint workflow 3 for exact control [21:18]–[21:28].
- **Evidence timestamps:** [19:14]–[21:28].

### Consistency-Lora single-image editing workflow

- **Purpose:** Improve consistency while editing one image [21:28]–[21:37].
- **Inputs:** Edit image, downloaded consistency Laura selected in the node [21:32]–[21:39], edit prompt [21:46]–[21:52].
- **Outputs:** Edited image with less subject movement [21:39]–[22:06].
- **Key settings / steps:** Try new seeds first, then new prompts [21:52]–[21:57]; presenter reports eyes and face move less than in the no-Lora workflow [21:57]–[22:06].
- **Evidence timestamps:** [21:28]–[22:06].

### Consistency-Lora style / clothes / color workflow

- **Purpose:** Change style, clothes, or colors while keeping things in the same place [22:09]–[22:20].
- **Inputs:** Image and consistency Laura [22:09]–[22:12], style prompts such as watercolor or oil painting [22:22]–[22:35].
- **Outputs:** Style-changed images that remain similar to the source [22:22]–[22:51].
- **Key settings / steps:** Do not use this workflow for pose changes [22:14]–[22:16]; add style words such as brush strokes, impasto, and colorful details to strengthen results [22:40]–[22:51].
- **Evidence timestamps:** [22:09]–[22:53].

### Outpainting workflow

- **Purpose:** Expand one or more sides of an image [22:53]–[23:04].
- **Inputs:** Source image [22:55]–[23:02], new ratio or manual side expansion [23:04]–[23:16], final image size [23:16]–[23:20].
- **Outputs:** Expanded image with AI-generated details based on the existing image [23:23]–[23:30].
- **Key settings / steps:** Choose a ratio and the node calculates edge additions [23:04]–[23:12]; or choose the “buy side” option as transcribed and drag/select expansion amount [23:12]–[23:16]; choose final size before running [23:16]–[23:23].
- **Evidence timestamps:** [22:53]–[23:41].

### Two-image try-on / outfit-change workflow

- **Purpose:** Change the outfit on a person using a second outfit-reference image [23:46]–[24:06].
- **Inputs:** Person image [23:57]–[24:01], outfit-only image [24:01]–[24:06], ratio similar to the person [24:06]–[24:12], optional consistency Laura [24:46]–[25:17].
- **Outputs:** Person wearing the referenced outfit, demonstrated with t-shirt/jeans and a jacket [24:12]–[24:44].
- **Key settings / steps:** Similar ratios give better results [24:06]–[24:12]; different ratios may crop the subject [24:18]–[24:28]; adjust the prompt when changing outfit type [24:30]–[24:44]; optional consistency Laura reduces subtle movement [24:46]–[25:17].
- **Evidence timestamps:** [23:46]–[25:19].

### Logo-on-product workflow

- **Purpose:** Add a logo to a product image [25:19]–[25:26].
- **Inputs:** Black mug product image and black logo image [25:22]–[25:29], prompt requesting an orange logo [25:29]–[25:35].
- **Outputs:** Mug with an orange logo [25:35]–[25:38].
- **Key settings / steps:** Change logo color through the prompt when contrast is poor [25:29]–[25:38]; consistency Laura can be added to keep things in place [25:38]–[25:45].
- **Evidence timestamps:** [25:19]–[25:45].

### Add character into scene workflow

- **Purpose:** Place a character into a scene using two reference images [25:45]–[26:04].
- **Inputs:** Scene image and character image [25:57]–[26:04], prompt describing placement [26:11]–[26:28], optional consistency Laura [26:37]–[26:45].
- **Outputs:** Character inserted into the scene, including standing or sitting on an armchair [26:02]–[26:30].
- **Key settings / steps:** Proportions can struggle [26:04]–[26:11]; mention objects already in the scene rather than inventing unsupported objects [26:16]–[26:28]; use consistency Laura and phrases such as “keep the same scene identical” when needed [26:37]–[26:45].
- **Evidence timestamps:** [25:45]–[26:45].

### Copy-pose-from-second-image workflow

- **Purpose:** Make the subject in image one take a pose from image two [26:45]–[27:04].
- **Inputs:** Portrait image and pose-reference image [26:52]–[26:57], prompt referring to image one and image two [26:57]–[27:04].
- **Outputs:** Similar but not identical pose result [27:06]–[27:09].
- **Key settings / steps:** Prompt format explicitly says image one should have the same pose as image two [26:57]–[27:04]; heads can become larger and proportions can struggle [27:09]–[27:17].
- **Evidence timestamps:** [26:45]–[27:17].

### Three-image composition workflow

- **Purpose:** Combine a man, a logo mug, and a home interior into one scene [27:17]–[27:29].
- **Inputs:** Three reference images [27:22]–[27:29] and a prompt explaining each one [27:29]–[27:35].
- **Outputs:** Scene with the right man and mug [27:35]–[27:40].
- **Key settings / steps:** Presenter shows a format for naming each image and describing the desired result [27:29]–[27:35]; sitting/proportions were not perfect, so try many seeds [27:40]–[27:47].
- **Evidence timestamps:** [27:17]–[27:47].

### Four-image composition workflow

- **Purpose:** Combine a woman, cat, dog, and terrace scene [27:47]–[28:08].
- **Inputs:** Four reference images [27:49]–[28:08] and a square ratio matching the exterior scene [28:08]–[28:16].
- **Outputs:** Image containing all requested subjects [28:17]–[28:25].
- **Key settings / steps:** More reference images can produce more mistakes [27:49]–[28:03]; square ratio helps use the exterior scene better [28:08]–[28:16]; result hid hands, possibly to avoid hand problems [28:17]–[28:25].
- **Evidence timestamps:** [27:47]–[28:25].

### Six-image group-photo workflow

- **Purpose:** Create a group photo from six reference people [28:25]–[28:38].
- **Inputs:** Six person-reference images and additional load image nodes connected to the text encode Qwen node [28:28]–[28:34].
- **Outputs:** Group photo with all six people [28:34]–[28:40].
- **Key settings / steps:** Add more images by adding another load image node and connecting it to the text encode Qwen node [28:28]–[28:34].
- **Evidence timestamps:** [28:25]–[28:44].

### Two-image prompt-enhancer editing workflow

- **Purpose:** Use a prompt enhancer with two-image editing to get better edit prompts [28:44]–[28:51].
- **Inputs:** Two reference images [28:47]–[28:51], short edit idea [29:03]–[29:07].
- **Outputs:** More detailed editing prompt and final edited image [29:07]–[29:12].
- **Key settings / steps:** Prompt enhancer produces better prompts for editing [28:48]–[28:51]; result uses image tagging [29:27]–[29:33]; demonstrated with outfit/background changes and then a woman holding a cat in a jungle [29:12]–[29:36].
- **Evidence timestamps:** [28:44]–[29:36].

### Turbo version of first multi-image workflow

- **Purpose:** Provide a faster version of the first workflow with a turbo Lora-style addition [28:51]–[29:03].
- **Inputs:** Same two-image editing setup as the first workflow [28:51]–[28:58].
- **Outputs:** Faster generation [28:58]–[29:03].
- **Key settings / steps:** Presenter does not present it in detail because it is just a faster version [28:56]–[29:03].
- **Evidence timestamps:** [28:51]–[29:03].

## Ep37 — Free AI Model for Design & Text in ComfyUI | Ming Image 0.1 (Ep37)
- URL: https://www.youtube.com/watch?v=QbCeS-VsjGM
- **Evidence:** `watch-reports/37_QbCeS-VsjGM_Free_AI_Model_for_Design___Text_in_ComfyUI___Ming_Image_0.1__Ep37_.md` (timestamped transcript)

### First text-to-image workflow

- **Purpose:** Provide a simple Ming text-to-image workflow for graphic designs with text [01:50]–[01:57], [03:55]–[04:00].
- **Inputs:** Size, prompt, and fixed or random seed [03:55]–[04:04]; tested popular sizes with portrait/landscape selection [04:03]–[04:10].
- **Outputs:** A generated design, demonstrated with correctly rendered text and later changed text [04:38]–[04:43], [05:08]–[05:11].
- **Key settings / steps:** Refresh after model downloads [03:23]–[03:28]; choose a size [04:03]–[04:10]; paste or edit the prompt [04:00]–[04:04]; keep a fixed seed when making subtle prompt changes [04:30]–[04:36].
- **Evidence timestamps:** [01:50]–[07:55].

### Local prompt-generation workflow

- **Purpose:** Generate long JSON-format prompts locally when Google Gems are not wanted [07:57]–[08:06].
- **Inputs:** Short idea prompt [08:36]–[08:40], extra local prompt model [08:11]–[08:29], and optional fixed prompt seed [08:53]–[09:01].
- **Outputs:** A long organized JSON prompt that feeds the image workflow [08:40]–[08:47].
- **Key settings / steps:** Download the chosen model into the mentioned folder and refresh nodes [08:29]–[08:33]; reroll for a different prompt [09:01]–[09:07]; expect slower generation and higher VRAM/RAM use than Gemini [07:59]–[08:08].
- **Evidence timestamps:** [07:57]–[09:11].

### Transparent PNG workflow

- **Purpose:** Generate PNG images with real transparent backgrounds [09:39]–[09:43].
- **Inputs:** User prompt joined with RGBA/transparent-background wording [09:59]–[10:09] and a larger tested size [09:44]–[09:57].
- **Outputs:** Transparent PNG images, with about nine out of ten successful at bigger sizes in testing [09:50]–[09:55].
- **Key settings / steps:** Keep the joined RGBA/transparent words because without them no transparent PNG is produced [10:03]–[10:09]; use bigger sizes for consistency [10:12]–[10:18]; reroll the seed if background remains [10:18]–[10:36]; alternatively generate normally and remove the background with other nodes [10:37]–[10:51].
- **Evidence timestamps:** [09:39]–[10:51].

### YouTube thumbnail workflow

- **Purpose:** Create YouTube thumbnails, covers, and banners with designed text [10:51]–[11:40].
- **Inputs:** Full HD landscape size [11:12]–[11:14], JSON prompt [11:14]–[11:17], and optionally a previous thumbnail given to Gemini to request something similar [11:17]–[11:23].
- **Outputs:** A YouTube-thumbnail-like design [11:23]–[11:27].
- **Key settings / steps:** Use an already prepared workflow version rather than rebuilding the first workflow [10:55]–[11:10]; use Gemini for similar thumbnail ideas [11:17]–[11:21]; Photoshop is used for exact repeatable elements such as episode numbers [11:27]–[11:35].
- **Evidence timestamps:** [10:51]–[11:40].

### Logo design workflow

- **Purpose:** Generate logo-design ideas with Ming [11:40]–[11:45].
- **Inputs:** Simple prompt instead of JSON [11:42]–[11:45].
- **Outputs:** Logo candidates that may require trying different seeds [11:49]–[12:03].
- **Key settings / steps:** Prefer JSON for text-heavy layouts [11:45]–[11:47]; compare with ChatGPT for cleaner/more accurate logo results [11:51]–[12:01]; try multiple seeds with Ming [12:01]–[12:03].
- **Evidence timestamps:** [11:40]–[12:06].

### App and website screen workflow

- **Purpose:** Create app and website screens with text and interface information [12:06]–[12:10].
- **Inputs:** Full HD size [12:10]–[12:13] and long prompt; JSON prompts may work better in some cases [12:15]–[12:20].
- **Outputs:** A screen design with substantial text and information [12:20]–[12:27].
- **Key settings / steps:** Use full HD for detail [12:10]–[12:15]; expect Nano Banana and ChatGPT to be stronger [12:24]–[12:31]; use Ming locally under a permissive license [12:31]–[12:41]; generate ideas first and build the actual interface with another AI [12:51]–[13:00].
- **Evidence timestamps:** [12:06]–[13:14].

### Game screen and icon workflow

- **Purpose:** Generate game screens, hero-selection screens, and icons [13:14]–[13:19].
- **Inputs:** Prompt describing characters, text, and interface, such as choosing a hero [13:34]–[13:41].
- **Outputs:** A combined game screen with characters, text, and interface [13:38]–[13:43].
- **Key settings / steps:** Run locally to avoid online refusals related to trademark, copyright, or platform limits [13:22]–[13:28]; let the workflow run for hours to collect many ideas [13:28]–[13:33].
- **Evidence timestamps:** [13:14]–[13:46].

### Infographic, poster, meme, and text-image workflow

- **Purpose:** Create infographics, posters, memes, and other text-heavy images [13:46]–[13:53].
- **Inputs:** Long prompt for more variation [13:53]–[13:55], or JSON when stable structure is preferred [13:55]–[14:01].
- **Outputs:** Text-heavy images with variable composition [14:04]–[14:10].
- **Key settings / steps:** Longer prompts are usually more accurate [14:08]–[14:10]; JSON tends to keep the same structure and positions [13:55]–[14:01]; switch seeds if text is wrong [14:12]–[14:31].
- **Evidence timestamps:** [13:46]–[14:31].

### Poster text-to-image workflow

- **Purpose:** Create a structured poster with a bunny and correct text [14:31]–[14:37].
- **Inputs:** JSON-format prompt for better structure [14:37]–[14:42].
- **Outputs:** A poster with the bunny and all text correct [14:42]–[14:45].
- **Key settings / steps:** Use prompt wording to control vintage or modern style [14:45]–[14:51].
- **Evidence timestamps:** [14:31]–[14:53].

### Info Pix-A-Roma note workflow

- **Purpose:** Keep workflow notes as small buttons and read them in a persistent help window [15:16]–[15:28].
- **Inputs:** Notes in the workflow, optionally created from starters such as tips [15:48]–[15:57].
- **Outputs:** Info buttons, a list of all notes, and a readable note window [15:21]–[15:34].
- **Key settings / steps:** Right-click empty canvas and add Info Pix-A-Roma [15:41]–[15:48]; click a button to read it [15:24]–[15:28]; change text size with minus/A+ [15:34]–[15:38]; close with Escape or X [15:38]–[15:41]; edit/save [15:58]–[16:16]; drag corner to resize [16:16]–[16:22]; delete or restore with Ctrl+Z [16:22]–[16:33].
- **Evidence timestamps:** [15:16]–[16:42].

### Claude Code Remotion explainer-video workflow

- **Purpose:** Create a short narrated video explaining the info-node workflow [16:49]–[16:54].
- **Inputs:** Node help text [16:54]–[16:58], Cartesia cloned voice [16:58]–[17:04], a temporary copy of the real ComfyUI workflow [17:04]–[17:12], three-times-size screenshots [17:12]–[17:20], and voice-sentence timing [17:20]–[17:25].
- **Outputs:** A Remotion video with camera moves, cursor, orange rings, chapter labels, and retimed pauses [17:25]–[17:45].
- **Key settings / steps:** Ask Claude Code for a Remotion video and describe the explanation [17:53]–[18:00]; request more breathing room if needed [17:38]–[17:45]; drop the finished video into CapCut [17:47]–[17:53].
- **Evidence timestamps:** [16:49]–[18:11].

### Workflow 10: social media post

- **Purpose:** Create a modern social post with clean graphics and good text for Instagram or a blog [18:11]–[18:26].
- **Inputs:** Existing social-post prompt [18:13]–[18:15].
- **Outputs:** A polished graphic with readable text [18:18]–[18:26].
- **Key settings / steps:** Run the workflow and inspect the result [18:15]–[18:18].
- **Evidence timestamps:** [18:11]–[18:26].

### Multiple versions at once workflow

- **Purpose:** Generate several prompt variants in one run [18:26]–[18:34].
- **Inputs:** Four prompts placed in Prompt each Pix Aroma [18:49]–[18:55].
- **Outputs:** Four versions returned at once after 28 seconds [19:01]–[19:09].
- **Key settings / steps:** The node runs the K sampler four times [18:57]–[19:01]; click in the preview corner to move through images [19:09]–[19:14]; close preview with X [19:14]–[19:16]; adjust seed or prompts because logo results vary [19:19]–[19:32].
- **Evidence timestamps:** [18:26]–[19:35].

### 3D text design workflow

- **Purpose:** Make multiple 3D text-design versions for the word Pixar [19:35]–[19:39].
- **Inputs:** Four different prompts in the multi-prompt workflow [19:39]–[19:44].
- **Outputs:** Four 3D text designs ranging from good to older-looking styles [19:44]–[19:53].
- **Key settings / steps:** Use the right prompt [19:50]–[19:53]; avoid overly realistic images because Ming starts to fail there [19:53]–[19:57].
- **Evidence timestamps:** [19:35]–[19:59].

### Single-image text-edit workflow

- **Purpose:** Change text inside an existing image while keeping the art style [20:09]–[20:19].
- **Inputs:** Image containing text and a prompt requesting replacement text [20:15]–[20:22].
- **Outputs:** The same style with new text, demonstrated by changing “love” to “Pixar” [20:21]–[20:29].
- **Key settings / steps:** Try longer replacement words and color changes such as “comfy” in pink [20:29]–[20:37].
- **Evidence timestamps:** [20:09]–[20:40].

### Illustration recolor and scene-edit workflow

- **Purpose:** Recolor or relocate elements in an illustration [20:40]–[20:48].
- **Inputs:** Bunny illustration and prompts such as a red hat or placing the bunny on a mountain [20:42]–[20:59].
- **Outputs:** Edited illustrations; the mountain result looks good, while the hat edit also changed other parts [20:48]–[21:03].
- **Key settings / steps:** Use a more detailed prompt if an edit changes unintended parts [20:54]–[20:57]; prefer illustrations and design over realistic images [21:03]–[21:12].
- **Evidence timestamps:** [20:40]–[21:12].

### Sketch-to-3D-render workflow

- **Purpose:** Turn an architect-like house sketch into a 3D render or photo-like image [21:12]–[21:22].
- **Inputs:** House sketch and editing prompt [21:14]–[21:22].
- **Outputs:** Before/after images where original lines are kept accurately [21:22]–[21:32].
- **Key settings / steps:** Use good prompts [21:30]–[21:32].
- **Evidence timestamps:** [21:12]–[21:32].

### Flat-illustration-to-3D workflow

- **Purpose:** Turn a flat fox-and-ground illustration into a more 3D version while keeping the original design [21:32]–[21:45].
- **Inputs:** Flat illustration and edit prompt [21:39]–[21:45].
- **Outputs:** A before/after result that preserves the design while adding depth [21:45]–[21:50].
- **Key settings / steps:** Inspect each workflow’s adapted nodes to learn how sizes, attention, and VRAM affect results [21:50]–[22:13].
- **Evidence timestamps:** [21:32]–[22:13].

### Multiple-image editing workflow

- **Purpose:** Use more than one image in an edit, demonstrated with a mug and a logo [22:20]–[22:34].
- **Inputs:** Mug image, logo image, and a prompt describing the desired advertising image [22:22]–[22:38].
- **Outputs:** An advertising-style image with the mug and extra text [22:39]–[22:44].
- **Key settings / steps:** Expect strange textures on realistic subjects [22:44]–[22:52]; new seeds rarely fix the texture [22:47]–[22:56]; use Create 2 for realistic images [22:58]–[23:03].
- **Evidence timestamps:** [22:20]–[23:03].

### Social media pack multi-size workflow

- **Purpose:** Create a social media pack with different sizes and ratios from one product image [23:03]–[23:10].
- **Inputs:** Product photo, prompt, and nodes for three size/ratio outputs [23:10]–[23:27].
- **Outputs:** Three images in square, portrait, and landscape ratios [23:22]–[23:32].
- **Key settings / steps:** Add size nodes so the workflow generates the required ratios directly [23:19]–[23:36].
- **Evidence timestamps:** [23:03]–[23:36].

## Ep38 — 50 Free ComfyUI Automation Workflows (Ep38)
- URL: https://www.youtube.com/watch?v=av-xDOxS1rs
- **Evidence:** `watch-reports/38_av-xDOxS1rs_50_Free_ComfyUI_Automation_Workflows__Ep38_.md` (timestamped transcript)

### Common batch-edit workflow pattern

- **Purpose:** Show the shared controls and processing pattern used by all episode 38 workflows [01:15]–[01:17], [02:44]–[02:48].
- **Inputs:** Folder path, selected images, prompt/edit text, and model settings [02:04]–[02:31].
- **Outputs:** Results in ComfyUI’s output folder under the folder named by Save image [02:39]–[02:46].
- **Key settings / steps:** Use Download models, How to use, and Nodes info [01:30]–[01:50]; paste folder path or browse [02:04]–[02:18]; pick images [02:20]–[02:26]; write edit prompt [02:28]–[02:31]; Run once [02:31]–[02:34]; check run timer [02:36]–[02:39].
- **Evidence timestamps:** [01:15]–[02:48].

### Resize folder workflow

- **Purpose:** Resize every image in a folder in one run [02:48]–[02:54].
- **Inputs:** Folder path, selected images, longest-side size, and optional custom sizes [02:54]–[03:12].
- **Outputs:** JPG copies in output/resized, keeping each original filename [03:17]–[03:34].
- **Key settings / steps:** Paste path or browse [02:54]–[02:59]; Pick images and Select all [03:01]–[03:04]; choose Longest side such as 1024 [03:04]–[03:10]; use gear for custom sizes [03:09]–[03:12]; use shapes to crop square/wide [03:12]–[03:17]; Run once [03:22]–[03:28].
- **Evidence timestamps:** [02:48]–[03:37].

### Social media sizes workflow

- **Purpose:** Turn each folder image into square, tall, and story social-media sizes [03:37]–[03:44].
- **Inputs:** Folder path, selected images, and width/height for each resize-crop node [03:44]–[04:02].
- **Outputs:** Three sizes per image under output/social media, one folder per size [04:13]–[04:17].
- **Key settings / steps:** Three Resize crop nodes set the sizes [03:52]–[03:58]; type any width/height [03:58]–[04:00]; crops from the middle and never stretches [04:00]–[04:03]; each size has its own Save image folder [04:03]–[04:08].
- **Evidence timestamps:** [03:37]–[04:20].

### Watermark workflow

- **Purpose:** Put a watermark on every folder image in one run [04:20]–[04:26].
- **Inputs:** Folder path, selected images, watermark text, corner, size, colors, and opacity [04:26]–[04:47].
- **Outputs:** Copies in output/watermarked [04:47]–[04:51].
- **Key settings / steps:** Paste path [04:26]–[04:29]; Pick images/Select all [04:29]–[04:33]; type watermark text [04:33]–[04:36]; pick corner [04:36]–[04:39]; set size, colors, opacity [04:39]–[04:41]; keep size in percent so it looks the same on big and small pictures [04:41]–[04:47].
- **Evidence timestamps:** [04:20]–[04:55].

### Rename and convert workflow

- **Purpose:** Give every image a clean numbered name and convert it to another format [04:55]–[05:03].
- **Inputs:** Folder path, selected images, base name, and WebP/JPG/PNG format [05:03]–[05:24].
- **Outputs:** Numbered copies in output/renamed [05:24]–[05:30].
- **Key settings / steps:** Paste path and select images [05:03]–[05:10]; type new name in the Text node [05:10]–[05:17]; every copy gets that name plus a number [05:13]–[05:17]; pick format [05:21]–[05:24].
- **Evidence timestamps:** [04:55]–[05:30].

### Remove-background workflow

- **Purpose:** Remove backgrounds from every folder image and save two versions [05:30]–[05:37].
- **Inputs:** Folder path, selected images, and the small background-removal model [05:37]–[05:50].
- **Outputs:** Transparent PNG in output/no background and white-background JPG in output/white background for online shops [05:53]–[06:06].
- **Key settings / steps:** Download the small model listed in Download models [05:37]–[05:42]; paste path and select images [05:42]–[05:50]; Remove background cuts out subject [05:50]–[05:56]; mute an unused save with Control+M [06:07]–[06:12].
- **Evidence timestamps:** [05:30]–[06:14].

### Slideshow video workflow

- **Purpose:** Turn all folder images into one slideshow video [06:14]–[06:20].
- **Inputs:** Folder path, selected images, seconds per image, FPS, and video size [06:20]–[06:42].
- **Outputs:** Video saved in output/slideshow and played on the node [06:44]–[06:50].
- **Key settings / steps:** Select folder/images [06:20]–[06:28]; set seconds per image [06:28]–[06:31]; set FPS [06:31]–[06:34]; Math node multiplies them [06:34]–[06:38]; set video size, with square shown for posts [06:38]–[06:42].
- **Evidence timestamps:** [06:14]–[06:54].

### Contact sheet workflow

- **Purpose:** Put every folder image on one contact sheet with its name underneath [06:54]–[07:00].
- **Inputs:** Folder path, selected images, title, columns, size, and background [07:00]–[07:16].
- **Outputs:** Sheet in output/contact sheets [07:16]–[07:23].
- **Key settings / steps:** Select folder/images [07:00]–[07:08]; Image grid sets columns, size, and background [07:08]–[07:13]; type title or leave empty [07:13]–[07:16].
- **Evidence timestamps:** [06:54]–[07:23].

### Upscale folder workflow

- **Purpose:** Make every folder image bigger and sharper with an upscale model [07:23]–[07:30].
- **Inputs:** Folder path, selected images, upscale model, and final-size factor [07:30]–[07:54].
- **Outputs:** Upscaled images in output/upscaled with original names [07:54]–[08:02].
- **Key settings / steps:** Download one small model [07:30]–[07:34]; select folder/images [07:35]–[07:43]; model makes each image four times bigger and adds real detail [07:43]–[07:48]; 0.5 means two times original size [07:48]–[07:54].
- **Evidence timestamps:** [07:23]–[08:02].

### Logo overlay workflow

- **Purpose:** Put a logo in the corner of every folder image [08:02]–[08:07].
- **Inputs:** Folder path, selected images, logo file, and edge distance [08:07]–[08:26].
- **Outputs:** Images in output/with logo [08:26]–[08:33].
- **Key settings / steps:** Load logo, best as transparent PNG [08:15]–[08:19]; number sets edge distance [08:19]–[08:23]; Math nodes compute corner from each image’s own size [08:23]–[08:26].
- **Evidence timestamps:** [08:02]–[08:33].

### Batch edit with Flux Klein workflow

- **Purpose:** Give every folder image the same edit with Flux Klein [08:33]–[08:38].
- **Inputs:** Folder path, selected images, Flux Klein models, and one prompt [08:38]–[08:55].
- **Outputs:** Edited portraits in output/folder edit [09:06]–[09:15].
- **Key settings / steps:** Select folder/images [08:43]–[08:51]; type one edit prompt for every image [08:51]–[08:55]; example turns portraits into cute 3D characters [08:55]–[08:59]; first run loads model, then each image takes about 3 seconds [09:01]–[09:06].
- **Evidence timestamps:** [08:33]–[09:15].

### Paired edit workflow

- **Purpose:** Give each folder image its own prompt and edit all in one run [09:15]–[09:20].
- **Inputs:** Folder path, selected images, one prompt per image, and Flux Klein [09:20]–[09:45].
- **Outputs:** Edited images in output/paired edit [09:52]–[09:57].
- **Key settings / steps:** Reuses downloaded Flux Klein models [09:23]–[09:25]; write one prompt per image in Prompt multi [09:33]–[09:36]; Prompt from list matches prompt number to image number [09:42]–[09:45].
- **Evidence timestamps:** [09:15]–[09:57].

### Coloring pages workflow

- **Purpose:** Turn every photo in a folder into a printable coloring-book page [09:57]–[10:02].
- **Inputs:** Folder path, selected images, Flux Klein setup, and coloring-page prompt [10:02]–[10:21].
- **Outputs:** Clean pages in output/coloring pages [10:32]–[10:41].
- **Key settings / steps:** Reuse prior Flux client setup with new prompt [10:02]–[10:07]; prompt asks for clean black outlines, white, no shading, no color [10:15]–[10:21]; first run loads model, then about 3 seconds per image [10:26]–[10:34].
- **Evidence timestamps:** [09:57]–[10:41].

### Wide-image outpaint workflow

- **Purpose:** Make every folder image wider for widescreen video or banners [10:41]–[10:52].
- **Inputs:** Folder path, selected images, outpaint border, and scene-extension prompt [10:52]–[11:08].
- **Outputs:** Wider images in output/wide [11:18]–[11:23].
- **Key settings / steps:** Out paint adds a gray border to 16:9 [10:59]–[11:03]; prompt tells the model to extend the scene [11:03]–[11:08]; Out paint stitch puts original back pixel for pixel [11:08]–[11:13].
- **Evidence timestamps:** [10:41]–[11:23].

### Product photo workflow

- **Purpose:** Turn plain product photos into clean studio shots with a shop name [11:23]–[11:34].
- **Inputs:** Folder path, selected images, same studio prompt, and text watermark [11:34]–[11:50].
- **Outputs:** Product shots in output/product photos [11:53]–[12:02].
- **Key settings / steps:** Prompt sets same studio scene for every product [11:42]–[11:46]; Text watermark stamps shop name [11:46]–[11:48]; Notify rings when folder is done [11:48]–[11:52].
- **Evidence timestamps:** [11:23]–[12:02].

### Restore old photos workflow

- **Purpose:** Clean up and color faded old photos folder-wide [12:02]–[12:08].
- **Inputs:** Folder path, selected images, restoration prompt, and downloaded Flux Klein models [12:13]–[12:23].
- **Outputs:** Clean, sharp, color photos in output/restored [12:29]–[12:37].
- **Key settings / steps:** Select folder/images [12:13]–[12:19]; prompt says what to fix [12:19]–[12:23]; first run loads model, then about 3 seconds per photo [12:24]–[12:29]; How to use shows words to change for black-and-white output [12:37]–[12:43].
- **Evidence timestamps:** [12:02]–[12:46].

### Prompt-each image generation workflow

- **Purpose:** Generate one image per prompt from a list [12:46]–[12:51].
- **Inputs:** Prompts in Prompt each, one per row, and picture size [12:51]–[13:02].
- **Outputs:** Images in output/prompt each [13:06]–[13:13].
- **Key settings / steps:** Flux Klein uses already downloaded models [12:51]–[12:55]; write prompts one per row [12:55]–[12:59]; pick size [12:59]–[13:01].
- **Evidence timestamps:** [12:46]–[13:13].

### Combinations workflow

- **Purpose:** Generate every combination from bracketed choices [13:13]–[13:17].
- **Inputs:** One prompt with square-bracket choices separated by vertical bars and Flux Klein [13:17]–[13:27].
- **Outputs:** One image per combination in output/combinations [13:33]–[13:44].
- **Key settings / steps:** Three colors and two vehicles make six prompts [13:27]–[13:32]; Show text lists every generated prompt [13:30]–[13:33].
- **Evidence timestamps:** [13:13]–[13:44].

### Six-styles workflow

- **Purpose:** See one subject rendered in six different styles [13:44]–[13:49].
- **Inputs:** Subject typed once in Text join and one style per row in Prompt each [13:53]–[14:02].
- **Outputs:** Six styled images in output/styles [14:02]–[14:12].
- **Key settings / steps:** Each style is appended to the subject [13:58]–[14:02]; Flux Klein draws all six [14:03]–[14:08].
- **Evidence timestamps:** [13:44]–[14:12].

### Many-edits workflow

- **Purpose:** Apply many different edits to one character picture in a single run [14:12]–[14:17].
- **Inputs:** Character image and one edit per row in Prompt each [14:22]–[14:26].
- **Outputs:** One image per edit in output/many edits [14:33]–[14:44].
- **Key settings / steps:** Flux Klein keeps the character consistent [14:17]–[14:22]; examples send the bunny to a beach, snowy village, Tokyo, and magic forest [14:22]–[14:32].
- **Evidence timestamps:** [14:12]–[14:44].

### Prompt pack workflow

- **Purpose:** Work through a long list of prompts from one click [14:44]–[14:48].
- **Inputs:** Prompts separated by blank lines and picture size [14:54]–[15:00].
- **Outputs:** Images in output/prompt pack [15:05]–[15:16].
- **Key settings / steps:** Runs on Flux Klein, a few seconds per picture [14:48]–[14:54]; Prompt pack queues one run per prompt [15:00]–[15:05].
- **Evidence timestamps:** [14:44]–[15:16].

### Random prompts workflow

- **Purpose:** Generate a new random prompt and image on every run while keeping a list of prompts used [15:16]–[15:25].
- **Inputs:** Text prompt with choices in curly brackets and Dynamic prompts enabled [15:27]–[15:34].
- **Outputs:** Images in output/random prompts and saved prompts via Save text [15:34]–[15:48].
- **Key settings / steps:** Every run picks one choice from each set [15:32]–[15:34]; first run takes longest because models load [15:39]–[15:43]; pressing run again gives a new prompt and image [15:43]–[15:47].
- **Evidence timestamps:** [15:16]–[15:53].

### Prompt stack workflow

- **Purpose:** Build prompts from switchable parts [15:53]–[16:02].
- **Inputs:** Prompt parts in rows, each switched on or off, and Flux Klein [16:03]–[16:09].
- **Outputs:** One image in output/prompt stack [16:15]–[16:22].
- **Key settings / steps:** Turning off place 1 and on place 2 changes the setting from a library to a sunny park [16:03]–[16:12]; Show text shows the assembled prompt [16:12]–[16:17].
- **Evidence timestamps:** [15:53]–[16:22].

### Ideas workflow

- **Purpose:** Turn short ideas into full prompts and finished pictures locally [16:22]–[16:28].
- **Inputs:** One short idea per line in Prompt pack, Flux Klein, and the small writer model [16:28]–[16:39].
- **Outputs:** Finished pictures in output/ideas and written prompts in Save text [16:42]–[16:59].
- **Key settings / steps:** Both models are in Download models [16:31]–[16:35]; AI prompt writes detailed prompts on the user’s PC [16:39]–[16:48]; each idea runs separately [16:48]–[16:54].
- **Evidence timestamps:** [16:22]–[16:59].

### Storyboard workflow

- **Purpose:** Turn a short story into a six-scene storyboard [16:59]–[17:06].
- **Inputs:** Story typed in AI prompt, small writer model, style text, and Flux Klein [17:12]–[17:22].
- **Outputs:** Each scene plus finished board in output/storyboard [17:26]–[17:35].
- **Key settings / steps:** AI splits story into six scenes with one prompt each [17:15]–[17:20]; Text join adds the same style to every scene [17:20]–[17:22]; Image grid assembles the storyboard [17:26]–[17:30].
- **Evidence timestamps:** [16:59]–[17:35].

### Character turnaround workflow

- **Purpose:** Make a full front, three-quarter, side, and back character turnaround from one picture [17:35]–[17:46].
- **Inputs:** Character image and one view per row in Prompt each [17:46]–[17:53].
- **Outputs:** Sheet in output/turnaround [18:02]–[18:10].
- **Key settings / steps:** Flux Klein keeps character consistent from every side [17:41]–[17:48]; four views are drawn one after another [17:56]–[18:02]; Image grid lays views side by side [18:02]–[18:05].
- **Evidence timestamps:** [17:35]–[18:10].

### Loop basics workflow

- **Purpose:** Make four versions of the same prompt with a different seed per round [18:10]–[18:18].
- **Inputs:** One prompt, Loop start rounds, Math seed offset, Combine, and Loop end [18:21]–[18:34].
- **Outputs:** Four grouped versions in output/loop basics [18:34]–[18:45].
- **Key settings / steps:** Loop start is set to four rounds [18:21]–[18:26]; Math adds round number to seed [18:23]–[18:29]; Combine collects each image [18:29]–[18:31]; Loop end closes the loop [18:31]–[18:34].
- **Evidence timestamps:** [18:10]–[18:45].

### Loop build-up workflow

- **Purpose:** Build one image step by step, with each round editing the previous result [18:45]–[18:52].
- **Inputs:** Start picture and one change per round in Prompt multi [18:56]–[19:04].
- **Outputs:** Every round in output/loop build up [19:09]–[19:20].
- **Key settings / steps:** Example changes are lemon tree, string lights, a cat, and a sunset [19:01]–[19:06]; Loop end sends each result into the next round [19:04]–[19:09]; final image has all four changes [19:09]–[19:15].
- **Evidence timestamps:** [18:45]–[19:20].

### Photo strip workflow

- **Purpose:** Make one long photo strip from all folder images without an AI model [19:20]–[19:27].
- **Inputs:** Folder path, selected images, Resize crop, Loop start, and Stitch images [19:27]–[19:45].
- **Outputs:** One side-by-side strip in output/photo strip [19:45]–[19:56].
- **Key settings / steps:** Resize crop makes every photo the same size [19:35]–[19:40]; Loop start runs one round per photo [19:37]–[19:43]; Stitch images adds each photo to the right [19:40]–[19:45].
- **Evidence timestamps:** [19:20]–[19:56].

### Comic strip workflow

- **Purpose:** Make a four-panel comic strip with the same character in every panel [19:56]–[20:04].
- **Inputs:** Character image, one panel per row in Prompt multi, and Stitch images [20:06]–[20:18].
- **Outputs:** Finished comic strip in output/comic strip [20:20]–[20:31].
- **Key settings / steps:** Example panels are waking up, breakfast, bike ride, and goodbye at sunset [20:08]–[20:16]; each round appends the new panel to the right [20:16]–[20:20].
- **Evidence timestamps:** [19:56]–[20:31].

### XY plot settings comparison workflow

- **Purpose:** Compare steps and three samplers in one labeled 12-square grid [20:31]–[20:42].
- **Inputs:** Prompt, XY plot across card with steps 1, 2, 4, 8, and down card with three samplers [20:44]–[21:02].
- **Outputs:** Grid in output/XY plot after clicking Save output [21:03]–[21:14].
- **Key settings / steps:** Four steps times three samplers makes 12 images [20:53]–[21:02]; all squares use the same seed [21:01]–[21:05]; grid is not saved until Save output is clicked [21:05]–[21:10].
- **Evidence timestamps:** [20:31]–[21:14].

### XY plot word comparison workflow

- **Purpose:** Compare four styles against three subjects in one labeled grid [21:14]–[21:26].
- **Inputs:** Prompt in Text node, across card with styles replacing “watercolor painting”, down card with red fox, old lighthouse, and little robot [21:26]–[21:41].
- **Outputs:** 12-square grid in output/XY plot after Save output [21:41]–[21:59].
- **Key settings / steps:** Across card swaps one style per line [21:28]–[21:37]; down card holds subjects [21:37]–[21:41]; every style/subject pair uses same seed [21:46]–[21:51].
- **Evidence timestamps:** [21:14]–[21:59].

### Draft then finish workflow

- **Purpose:** Make quick small drafts first and only fully render the chosen one [21:59]–[22:09].
- **Inputs:** Prompt, small draft size, random seed, Pause image, Regenerate, and Continue [22:10]–[22:37].
- **Outputs:** Finished picture in output/draft then finish [22:37]–[22:45].
- **Key settings / steps:** Drafts take about one second [22:11]–[22:16]; Pause image shows draft [22:22]–[22:26]; Regenerate makes another [22:26]–[22:31]; Continue redraws same draft big and sharp [22:31]–[22:37].
- **Evidence timestamps:** [21:59]–[22:45].

### Control panel workflow

- **Purpose:** Turn a normal Flux Klein workflow into a simple app with all controls in one panel [22:45]–[22:51].
- **Inputs:** Control panel rows for prompt, size, steps, and seed wired to other nodes [22:51]–[23:10].
- **Outputs:** Picture in output/control panel [23:10]–[23:17].
- **Key settings / steps:** Under the hood it remains a normal Flux Klein workflow [22:51]–[22:56]; each row is wired to a node such as K sampler steps [23:01]–[23:07].
- **Evidence timestamps:** [22:45]–[23:17].

### Two-job A/B workflow

- **Purpose:** Use one workflow with one shared model for text-to-image job A and image-edit job B [23:17]–[23:29].
- **Inputs:** Job A prompt, job B picture and edit prompt, and Switch source [23:29]–[23:41].
- **Outputs:** Both pictures in output/two jobs [23:46]–[23:56].
- **Key settings / steps:** Flux Klein loads only once [23:23]–[23:29]; Switch source flips all wires with A/B click [23:35]–[23:41]; example B moves bunny to snowy mountain [23:46]–[23:52].
- **Evidence timestamps:** [23:17]–[23:56].

### On/off steps workflow

- **Purpose:** Run only selected folder-processing steps such as cutout, watermark, or story crop [23:56]–[24:08].
- **Inputs:** Folder path, selected images, step preview/save nodes, and Mute switches [24:08]–[24:31].
- **Outputs:** Each enabled step’s copy in its own folder inside output/on off [24:07]–[24:40].
- **Key settings / steps:** Only cutout needs the small background model [24:01]–[24:08]; Mute switch turns each step on/off [24:19]–[24:27]; example has A and C on and B off, so cutout and story size run while watermark is skipped [24:27]–[24:34].
- **Evidence timestamps:** [23:56]–[24:40].

### Style presets workflow

- **Purpose:** Add full style words to a subject from a drop-down preset list [24:40]–[24:51].
- **Inputs:** Subject in Text node, preset choice, Text join, Show text, and Flux Klein [24:51]–[25:03].
- **Outputs:** Styled images in output/style presets [25:03]–[25:20].
- **Key settings / steps:** Anime style makes a bakery anime; switching to 3D clay makes same bakery a clay model [24:53]–[25:17].
- **Evidence timestamps:** [24:40]–[25:20].

### Scale-by-percent workflow

- **Purpose:** Resize every folder image by a percentage while keeping its shape [25:20]–[25:27].
- **Inputs:** Folder path, selected images, percent value, two Math nodes, and Upscale image [25:27]–[25:49].
- **Outputs:** Images in output/scaled with new size in the name [25:49]–[26:00].
- **Key settings / steps:** 50 makes every image half size [25:34]–[25:40]; Math nodes compute new width/height from each image’s own size [25:40]–[25:45]; Show text lists new widths [25:49]–[25:53].
- **Evidence timestamps:** [25:20]–[26:00].

### Set/get clean-layout workflow

- **Purpose:** Avoid long wires across the canvas by passing connections through named set/get nodes [26:00]–[26:10].
- **Inputs:** Set nodes storing model, text encoder, and VAE under names, plus Get nodes reading them back [26:11]–[26:24].
- **Outputs:** Picture in output/set get [26:27]–[26:36].
- **Key settings / steps:** Each Set node stores one thing under a name [26:11]–[26:18]; Get nodes read by the same name [26:18]–[26:22]; loaders stay on left and no wire crosses workflow [26:22]–[26:27].
- **Evidence timestamps:** [26:00]–[26:36].

### Old prompts extraction workflow

- **Purpose:** Read prompts embedded in folder images and collect them in one text file [26:36]–[26:44].
- **Inputs:** Folder path, selected images, and Prompt reader [26:44]–[27:03].
- **Outputs:** Text file in output/old prompts [27:04]–[27:15].
- **Key settings / steps:** Prompt reader reads prompts from ComfyUI, Automatic1111, Forge, or Civitai images [26:51]–[27:00]; Save text collects all prompts [27:00]–[27:04].
- **Evidence timestamps:** [26:36]–[27:15].

### Recreated images workflow

- **Purpose:** Read old image prompts and regenerate each picture with Flux Klein [27:15]–[27:27].
- **Inputs:** Folder path, selected images, Prompt reader, Text join for extra words, and Flux Klein [27:27]–[27:47].
- **Outputs:** New images in output/recreated and old/new comparison via Image compare [27:44]–[27:58].
- **Key settings / steps:** Extra words in Text join change all prompts at once [27:38]–[27:42]; Flux Klein makes each image again in the same shape [27:44]–[27:47].
- **Evidence timestamps:** [27:15]–[27:58].

### Training-set captions workflow

- **Purpose:** Write one caption per image for LoRA training [27:58]–[28:03].
- **Inputs:** Folder path, selected images, vision model that can see pictures, and trigger word [28:03]–[28:24].
- **Outputs:** Caption text files and copied images side by side in output/training set [28:27]–[28:44].
- **Key settings / steps:** AI prompt looks at each picture and writes one caption [28:16]–[28:20]; trigger word goes in front of every caption [28:20]–[28:24]; Save text writes one file per image with same name [28:30]–[28:36].
- **Evidence timestamps:** [27:58]–[28:44].

### Named by AI workflow

- **Purpose:** Give each folder image a descriptive short filename [28:44]–[28:50].
- **Inputs:** Folder path, selected images, same seeing model as captions, and AI prompt [28:52]–[29:11].
- **Outputs:** List of old/new names in Save text and renamed copies in output/named by AI [29:11]–[29:28].
- **Key settings / steps:** AI prompt writes short name per picture [29:02]–[29:08]; Text join combines old and new name for list [29:07]–[29:11]; Save image saves each picture under its new name [29:21]–[29:26].
- **Evidence timestamps:** [28:44]–[29:28].

### AI scenes workflow

- **Purpose:** Give every product in a folder its own scene written by a local AI and drawn by Klein [29:28]–[29:41].
- **Inputs:** Folder path, selected images, seeing model, Flux Klein, and AI prompt [29:41]–[29:57].
- **Outputs:** New product images in output/AI scenes and before/after Image compare [29:57]–[30:14].
- **Key settings / steps:** AI prompt writes an edit suited to each product [29:49]–[29:54]; Save text keeps every edit named like its picture [29:54]–[29:57]; AI writes all edits first then Klein makes all pictures [29:57]–[30:05].
- **Evidence timestamps:** [29:28]–[30:14].

### Reimagined style workflow

- **Purpose:** Give a whole folder a new style from one style instruction [30:14]–[30:21].
- **Inputs:** Folder path, selected images, AI prompt box with new style, and the same model pair as AI scenes [30:21]–[30:43].
- **Outputs:** Restyled images in output/reimagined with Image compare [30:43]–[30:59].
- **Key settings / steps:** Example style is “a cute 3D animated character” [30:34]–[30:39]; Save text keeps each prompt named like its picture [30:39]–[30:43]; AI writes prompts first, then Klein draws [30:43]–[30:51].
- **Evidence timestamps:** [30:14]–[30:59].

### Clay toys comparison-grid workflow

- **Purpose:** Apply one edit to every folder image and show originals above results in one grid [30:59]–[31:08].
- **Inputs:** Folder path, selected images, edit prompt, Flux Klein, and Image grid [31:10]–[31:28].
- **Outputs:** Results in output/clay toys and a JPG grid in the same folder [31:29]–[31:49].
- **Key settings / steps:** Example turns every product into a toy made of clay [31:17]–[31:23]; results keep picture names [31:33]–[31:38]; grid shows filenames and is saved below it [31:38]–[31:45].
- **Evidence timestamps:** [30:59]–[31:49].

### Yes/no sorting workflow

- **Purpose:** Ask one yes/no question about every image and sort by the answer [31:49]–[31:56].
- **Inputs:** Folder path, selected images, vision model, AI prompt question, and Text match [32:00]–[32:21].
- **Outputs:** Yes images in output/with a person and others in output/without a person [32:21]–[32:32].
- **Key settings / steps:** Example asks whether there is a person and expects one word, yes or no [32:08]–[32:15]; Text match routes yes/no to different Save nodes [32:15]–[32:21].
- **Evidence timestamps:** [31:49]–[32:32].

### AI category sorting workflow

- **Purpose:** Sort folder images into subfolders chosen by a local AI from a list [32:32]–[32:42].
- **Inputs:** Folder path, selected images, same seeing model, category list, and Text join [32:43]–[33:04].
- **Outputs:** Copies in output/sorted under category folders [33:04]–[33:18].
- **Key settings / steps:** AI picks one word such as animal, food, or place [32:51]–[32:58]; Text join puts word before filename with slash [32:58]–[33:03]; Show text lists destinations [33:04]–[33:12].
- **Evidence timestamps:** [32:32]–[33:18].

### Caption review workflow

- **Purpose:** Review and fix a folder’s captions in one window before regenerating images [33:18]–[33:25].
- **Inputs:** Folder path in Caption review node and clicking Review captions [33:26]–[33:41].
- **Outputs:** Edited caption text files saved by Save changes [33:59]–[34:07].
- **Key settings / steps:** Each picture shows with same-named text file [33:41]–[33:47]; top line counts pictures needing captions [33:52]–[33:55]; can find a word or show uncaptioned pictures [33:55]–[33:59]; caption review is not run with workflow and is just a checking window [34:08]–[34:14].
- **Evidence timestamps:** [33:18]–[34:14].

### From captions workflow

- **Purpose:** Regenerate every image from its caption in a chosen new style [34:14]–[34:25].
- **Inputs:** Same folder path, selected images, Load texts from folder, caption text files, style text, and Flux Klein [34:16]–[34:35].
- **Outputs:** New images in output/from captions and before/after grid [34:37]–[34:51].
- **Key settings / steps:** Load texts from folder reads each picture’s caption [34:21]–[34:27]; Text join second box gets style such as soft watercolor painting [34:27]–[34:35]; Image grid shows old above new [34:44]–[34:51].
- **Evidence timestamps:** [34:14]–[34:51].

### Skip already done workflow

- **Purpose:** Process a large folder in parts by skipping images that already have results [34:51]–[35:04].
- **Inputs:** Folder path, selected images, Skip pictures already done, and result folder name [35:05]–[35:26].
- **Outputs:** Only missing results in winter products [35:27]–[35:45].
- **Key settings / steps:** Skip pictures already done leaves out pictures with results [35:11]–[35:17]; first run processes only two selected pictures [35:17]–[35:32]; second run with all selected processes only missing two [35:32]–[35:41]; third run stops with nothing left to do [35:41]–[35:45].
- **Evidence timestamps:** [34:51]–[35:45].

### From text files workflow

- **Purpose:** Generate one image per text file, with output named after the file [35:48]–[35:53].
- **Inputs:** Folder of text files, each holding one prompt, loaded through Load texts from folder [35:57]–[36:09].
- **Outputs:** Images in output/from text files named after their text files, plus Image grid with filenames [36:09]–[36:25].
- **Key settings / steps:** Text files can be written in any text editor [35:57]–[36:00]; files are read in name order, so number them if order matters [36:05]–[36:09].
- **Evidence timestamps:** [35:48]–[36:25].

## Ep39 — Flux 3 Klein in ComfyUI | Generate, Edit & Combine Images (Ep39)
- URL: https://www.youtube.com/watch?v=ntxxhO9H3bY
- **Evidence:** `watch-reports/39_ntxxhO9H3bY_Flux_3_Klein_in_ComfyUI___Generate__Edit___Combine_Images__Ep39_.md` (timestamped transcript)

### Models and helper notes

- **Purpose:** Install and navigate the Flux 3 Klein model set and Pixaroma helper notes.
- **Inputs:** ComfyUI `0.41+`, Pixaroma `1.4.223+`, Hugging Face approval, model files.
- **Outputs:** Ready-to-run bundled workflows with models discovered by ComfyUI.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[00:20]`–`[01:42]`.

### Text-to-Image

- **Purpose:** Generate a new image from a Flux 3 Klein prompt.
- **Inputs:** Written prompt, aspect-ratio/size selection, seed.
- **Outputs:** Generated image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[02:37]`–`[04:05]`.

### Realism Pass / Z-Image Turbo

- **Purpose:** Make a generated image look more photographic.
- **Inputs:** Existing generated image, realism prompt.
- **Outputs:** More realistic version of the same image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[04:12]`–`[05:59]`.

### AI Prompt Upsampler

- **Purpose:** Expand a short idea into a detailed text prompt.
- **Inputs:** Short prompt or idea.
- **Outputs:** Longer prompt showing the exact text sent to the model.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[05:59]`–`[07:21]`.

### Product Label

- **Purpose:** Put exact words and branding on a product label or package.
- **Inputs:** Product prompt, label words, placement description.
- **Outputs:** Product image with readable label text.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[07:27]`–`[08:25]`.

### Layout Boxes

- **Purpose:** Generate multiple named variations or layout boxes in one run.
- **Inputs:** Base prompt, layout box list, variation words.
- **Outputs:** Image grid of variations.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:31]`–`[09:56]`.

### Image-to-Prompt Remake

- **Purpose:** Read an existing image and generate a new version from its described contents.
- **Inputs:** Reference image, prompt describing what to keep or change.
- **Outputs:** New image that follows the written interpretation.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[10:02]`–`[11:03]`.

### Edit Picture Whole

- **Purpose:** Redraw an entire image from a sentence while preserving the general scene.
- **Inputs:** Source image, edit sentence.
- **Outputs:** Whole-image edit.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[12:01]`–`[13:05]`.

### Box Edit

- **Purpose:** Change only a selected rectangular area.
- **Inputs:** Source image, drawn box, edit prompt.
- **Outputs:** Locally edited image pasted back into the source.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[13:10]`–`[14:11]`.

### Text Edit

- **Purpose:** Replace or add exact text inside an image.
- **Inputs:** Source image, old text, new text, placement description.
- **Outputs:** Image with edited text.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[14:16]`–`[15:14]`.

### Restyle

- **Purpose:** Produce several style variants while keeping person and pose.
- **Inputs:** Source image, three style descriptions.
- **Outputs:** Three restyled variants in one Run.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[15:19]`–`[16:18]`.

### Relight

- **Purpose:** Change the lighting of an existing image.
- **Inputs:** Source image, new light direction/color description.
- **Outputs:** Relit image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[16:23]`–`[17:19]`.

### Restore Old Photo

- **Purpose:** Improve an old photograph while keeping its identity and composition.
- **Inputs:** Damaged or low-quality photo.
- **Outputs:** Restored version with repaired detail.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[17:25]`–`[18:20]`.

### Character Sheet

- **Purpose:** Make a front, side, back, and face reference sheet from one character image.
- **Inputs:** One full-body character image.
- **Outputs:** Character turnaround sheet.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[18:25]`–`[19:21]`.

### Outpaint

- **Purpose:** Expand an image beyond its original borders.
- **Inputs:** Source image, target aspect ratio, outpaint prompt.
- **Outputs:** Larger image with generated surroundings.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[19:26]`–`[20:20]`.

### Character in Scene

- **Purpose:** Place the same character into a new environment.
- **Inputs:** Character image, scene prompt.
- **Outputs:** Character composited into a generated scene.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[20:25]`–`[21:33]`.

### Outfit Change

- **Purpose:** Replace the clothing while keeping the person and pose.
- **Inputs:** Person image, outfit description.
- **Outputs:** Same person in a new outfit.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[21:38]`–`[22:34]`.

### Logo on Product

- **Purpose:** Put a logo or wordmark onto a product image.
- **Inputs:** Product image, logo/wordmark description.
- **Outputs:** Product with the requested mark.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[22:39]`–`[23:31]`.

### Group Photo

- **Purpose:** Combine several people into one coherent group image.
- **Inputs:** Multiple person images, group scene prompt.
- **Outputs:** Group photo.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[23:37]`–`[24:45]`.

### Product Ad

- **Purpose:** Build a finished product-advertising image.
- **Inputs:** Product image, ad layout prompt.
- **Outputs:** Product ad composition.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[24:48]`–`[25:41]`.

## Ep40 — MOSS Image in ComfyUI | Text to Image, Words & Layout (Ep40)
- URL: https://www.youtube.com/watch?v=l4R96NemQS8
- **Evidence:** `watch-reports/40_l4R96NemQS8_MOSS_Image_in_ComfyUI___Text_to_Image__Words___Layout__Ep40_.md` (timestamped transcript)

### Models and helper notes

- **Purpose:** Install and navigate the MOSS Image model files and helper notes.
- **Inputs:** ComfyUI `0.42+`, Pixaroma `1.4.219+`, MOSS SFT model, text encoder, VAE.
- **Outputs:** Nine ready-to-run workflows with demo assets.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[00:22]`–`[02:30]`.

### Text-to-Image

- **Purpose:** Generate a new image from a detailed written prompt.
- **Inputs:** Prompt, size preset, seed.
- **Outputs:** Generated image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[02:42]`–`[03:57]`.

### Prompt Helper

- **Purpose:** Use AI Prompt and Show Text to write or inspect a model-friendly prompt.
- **Inputs:** Short idea or existing prompt.
- **Outputs:** Expanded prompt exact text.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[04:03]`–`[05:54]`.

### Speed LoRA

- **Purpose:** Speed up generation with the MOSS speed LoRA.
- **Inputs:** Standard text-to-image prompt, speed LoRA strength.
- **Outputs:** Faster generations with comparable prompt following.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[05:59]`–`[06:59]`.

### Exact Words

- **Purpose:** Put exact words into menus, book covers, and ad-like images.
- **Inputs:** Prompt with quoted words, placement descriptions.
- **Outputs:** Image with readable words.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[07:04]`–`[08:30]`.

### Layout Boxes

- **Purpose:** Place precise objects and words into predefined regions.
- **Inputs:** Base image prompt, layout boxes, labels for each box.
- **Outputs:** Single composed image respecting the layout.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:35]`–`[10:45]`.

### New Words / Prompt Each

- **Purpose:** Generate multiple variants that swap names or other words while keeping a layout.
- **Inputs:** Layout, two bracket groups, base prompt.
- **Outputs:** Grid of all combinations.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[10:50]`–`[12:05]`.

### Limitations

- **Purpose:** Document what MOSS Image should not be used for and how to avoid common failures.
- **Inputs:** Previous generated images and edit attempts.
- **Outputs:** Prompting and workflow guidance.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[12:11]`–`[13:09]`.

### Image Remake

- **Purpose:** Use a supplied image to write a detailed prompt and generate a fresh version.
- **Inputs:** Reference image, text encoder, generated prompt.
- **Outputs:** New image inspired by the supplied one.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[13:12]`–`[14:08]`.

### Upscale Own MOSS Image

- **Purpose:** Upscale an image generated by MOSS without changing its composition.
- **Inputs:** Generated MOSS image, upscale model.
- **Outputs:** Larger image with the same subject and prompt.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[14:14]`–`[15:07]`.

### Upscale Own Pictures

- **Purpose:** Upscale arbitrary user-supplied images with the same MOSS upscale setup.
- **Inputs:** Any source image, upscale model.
- **Outputs:** Larger cleaned image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[15:12]`–`[16:54]`.

### Promo

- **Purpose:** Create a promotional image using the MOSS workflow setup.
- **Inputs:** Promo prompt and layout.
- **Outputs:** Promotional image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[17:00]`–`[18:21]`.

## Ep41 — MiniMax H3 in ComfyUI | Character Swap, Talk, Sing & Timeline (Ep41)
- URL: https://www.youtube.com/watch?v=YFDXCq4qor4
- **Evidence:** `watch-reports/41_YFDXCq4qor4_MiniMax_H3_in_ComfyUI___Character_Swap__Talk__Sing___Timeline__Ep41_.md` (timestamped transcript)

### Models and helper notes

- **Purpose:** Install H3 models, helper notes, demo assets, and understand the shared node color/numbering convention.
- **Inputs:** ComfyUI `0.42+`, Pixaroma `1.4.239+`, H3 model files, downloaded workflows.
- **Outputs:** Twenty-five ready-to-run workflows.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[00:17]`–`[03:28]`, `[05:52]`.

### Character Sheet with Flux Klein

- **Purpose:** Make a face and full-body turnaround sheet for better swaps.
- **Inputs:** One character image, prompt.
- **Outputs:** Close-up face plus front, side, and back views.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[03:35]`–`[04:30]`.

### Character Swap in Video

- **Purpose:** Replace the person in a video while keeping room, light, camera, moves, and original voice.
- **Inputs:** Source video, character sheet, Find and Replace description, seconds and size.
- **Outputs:** Video with the new character and original audio/motion.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[04:35]`–`[06:10]`.

### Full HD Swap

- **Purpose:** Combine a reliable small swap with a sharper Full HD second pass.
- **Inputs:** Same inputs as Workflow 2.
- **Outputs:** Quick swap plus Full HD video at `1080 x 1920`.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:15]`–`[07:02]`.

### Head Swap

- **Purpose:** Change only the head while body, clothes, hands, and motion stay.
- **Inputs:** Video with visible face, one clear head image from hair to chin.
- **Outputs:** Video with the new head.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[07:11]`–`[08:05]`.

### Cartoon/Mascot in Video

- **Purpose:** Put a cartoon or mascot into a video with the same moves, place, and music.
- **Inputs:** Video with whole body in shot, character sheet, description of original person.
- **Outputs:** Character performing the same action.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:07]`–`[08:52]`.

### Pose Transfer

- **Purpose:** Put a character in a new place using only the pose/motion from the source video.
- **Inputs:** Motion video, character image, character/action/place prompt.
- **Outputs:** New video with character, place, clothes, and light from prompt/image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:52]`–`[09:45]`.

### VFX Edit from Sentence

- **Purpose:** Change one thing in a video from a sentence, with no image needed.
- **Inputs:** Video, VFX edit sentence.
- **Outputs:** Video with one changed element and everything else preserved.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[09:45]`–`[10:37]`.

### VFX Edit from Reference Images

- **Purpose:** Use photos to specify exact clothing or objects for a video edit.
- **Inputs:** Video, one image per piece of clothing, prompt using image numbers.
- **Outputs:** Video with referenced pieces applied.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[10:37]`–`[12:09]`.

### Style Transfer

- **Purpose:** Redraw a video as a chosen drawn style while preserving motion, framing, and sound.
- **Inputs:** Video, style dropdown choice or custom style sentence.
- **Outputs:** Stylized video.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[12:09]`–`[12:52]`.

### Full HD Upscale/Sharpen

- **Purpose:** Make a soft or small video sharper and larger.
- **Inputs:** Any video; workflow-two small swap is the demo.
- **Outputs:** Full HD `1080 x 1920` video.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[12:52]`–`[13:35]`.

### Video Tools Timeline Join

- **Purpose:** Join several looks into one video with their sound.
- **Inputs:** Up to four clips, cut settings, join settings, optional sound/loop.
- **Outputs:** Single joined video with transitions.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[13:35]`–`[15:11]`.

### Image-to-Video with Action, Camera, Sounds, Music

- **Purpose:** Turn one image into a video that follows written action, camera move, sounds, and music.
- **Inputs:** One image, four Find and Replace boxes.
- **Outputs:** Video where the image is the first frame.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[15:11]`–`[16:06]`.

### Image Talk with Generated Voice

- **Purpose:** Make an image talk using typed words and an H3-generated voice.
- **Inputs:** Chest/waist-up image, exact words, voice description, small action.
- **Outputs:** Talking image video with generated voice.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[16:06]`–`[16:57]`.

### Own Audio with H3 Audio Sync

- **Purpose:** Use your own recording or song and make the mouth follow it.
- **Inputs:** Audio recording, image, seconds, waveform trim.
- **Outputs:** Lip-synced talking or singing video with recorded audio.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[16:57]`–`[18:38]`.

### Outfit Change Image + Video

- **Purpose:** Dress a person in a new outfit with Flux Klein, then make a turn video with H3.
- **Inputs:** Standing person image, outfit description.
- **Outputs:** Video where the person turns and ends in the new outfit.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[18:38]`–`[19:23]`.

### H3 Timeline Song Scenes

- **Purpose:** Make a long music video from multiple scenes, images, and song segments.
- **Inputs:** Song, multiple images, per-scene words/length/mode/blend-cut settings.
- **Outputs:** One long video with scene changes timed to pauses.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[19:23]`–`[22:20]`.

### Own Song/Own Images Walkthrough

- **Purpose:** Apply the timeline workflow to the user’s own song and images.
- **Inputs:** Own song, selected start time, own images, scene lengths.
- **Outputs:** Music video using the supplied song/images.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[22:20]`–`[24:47]`.

### Cut Version

- **Purpose:** Make clean cuts between scenes while the song continues.
- **Inputs:** Timeline workflow with selected scenes set to Cut.
- **Outputs:** Music video with clean scene changes.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[24:47]`–`[25:33]`.

### Different Singers

- **Purpose:** Make each scene a different singer with a cut between them.
- **Inputs:** One image per singer, cut settings, song.
- **Outputs:** Multi-singer music video.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[25:38]`–`[26:56]`.

### Add Person

- **Purpose:** Bring an extra person or character into one scene.
- **Inputs:** Song, scene image set to Add person, clean image of joiner.
- **Outputs:** Video where the added person walks in.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[26:56]`–`[27:41]`.

### Act Mode

- **Purpose:** Make scenes perform written actions with generated quiet sound, no song.
- **Inputs:** Scene action descriptions, mode Act.
- **Outputs:** Action video with H3-created sound.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[27:41]`–`[28:36]`.

### Walk Through Empty Place

- **Purpose:** Make a location change read as walking from one room to another.
- **Inputs:** First scene, empty-place scene, next-place scene.
- **Outputs:** Video with a believable walk-through transition.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[28:36]`–`[29:21]`.

### Keep/Redo One Scene

- **Purpose:** Regenerate only the scene that did not work.
- **Inputs:** Timeline with Keep ticked on good scenes, changed seed.
- **Outputs:** New version with kept scenes unchanged.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[29:21]`–`[30:12]`.

### HD 960×1728

- **Purpose:** Make the music video at a higher resolution that fits a `24 GB` card.
- **Inputs:** Timeline workflow, Window setting.
- **Outputs:** `960 x 1728` video with more detail.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[30:12]`–`[30:56]`.

### 2K Latent Upscale

- **Purpose:** Make a video that starts on one picture and ends on another.
- **Inputs:** First image, last image, change description, sound.
- **Outputs:** Video starting and ending exactly on the supplied images.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[34:26]`–`[35:28]`.

## Ep42 — Pruna P-H3 Image in ComfyUI | MiniMax H3 for 4K Images & Edits (Ep42)
- URL: https://www.youtube.com/watch?v=tchpgNCneQo
- **Evidence:** `watch-reports/42_tchpgNCneQo_Pruna_P-H3_Image_in_ComfyUI___MiniMax_H3_for_4K_Images___Edits__Ep42_.md` (timestamped transcript)

### Text-to-Image 8MP

- **Purpose:** Generate a prompt-controlled image up to eight megapixels.
- **Inputs:** Written prompt, size button, seed.
- **Outputs:** Generated image at the chosen size.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[03:32]`–`[05:04]`.

### Prompt Upsampler

- **Purpose:** Turn a short idea into a long P-H3 Image prompt.
- **Inputs:** Aspect ratio and short request, exact words in quotes.
- **Outputs:** Expanded prompt in Show Text and a generated image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[05:04]`–`[06:15]`.

### Exact Words

- **Purpose:** Put many exact words, such as a bakery menu, into an image.
- **Inputs:** Image prompt with quoted words and placement instructions, size, seed.
- **Outputs:** Image with readable text.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:15]`–`[07:15]`.

### Subject to New Place / General Edit

- **Purpose:** Move a subject to a new place or make broader edits while keeping named details.
- **Inputs:** Source image, edit prompt, size, seed.
- **Outputs:** Edited image and Image Compare result.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[07:15]`–`[09:05]`.

### Time of Day

- **Purpose:** Change a scene's lighting and time while holding composition.
- **Inputs:** Source image, time-of-day prompt, size, seed.
- **Outputs:** Relit image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[09:05]`–`[09:54]`.

### Text Edit

- **Purpose:** Replace or add exact words inside an image.
- **Inputs:** Source image, old/new words in quotes, letter style, size, placement.
- **Outputs:** Image with edited text.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[09:54]`–`[11:10]`.

### Restyle

- **Purpose:** Redraw a whole image in a new style.
- **Inputs:** Source image, style prompt, size, seed.
- **Outputs:** Restyled image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[11:10]`–`[12:07]`.

### Restore Old Family Photo

- **Purpose:** Remove damage and add color to an old family photo in one Run.
- **Inputs:** Damaged photo, prompt naming damage/colors/kept details.
- **Outputs:** Cleaned and colorized image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[12:07]`–`[13:02]`.

### Character Turnaround

- **Purpose:** Create a four-view character sheet from one image.
- **Inputs:** One character image, wide size, view-description prompt.
- **Outputs:** One sheet with front, three-quarter, side, and back views.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[13:02]`–`[13:55]`.

### Outfit Change with Two Images

- **Purpose:** Transfer clothing from a second image onto a person in the first.
- **Inputs:** Person image, clothing image, prompt naming both.
- **Outputs:** Person wearing the second image's clothes.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[14:58]`–`[15:53]`.

### Character in Place

- **Purpose:** Put a character into a new environment.
- **Inputs:** Place image first, character image second, placement prompt.
- **Outputs:** Character composited into the place.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[15:53]`–`[16:45]`.

### Logo on Product

- **Purpose:** Print a second image's logo onto a product while leaving the rest alone.
- **Inputs:** Product image, logo image, placement/material prompt.
- **Outputs:** Product with applied logo.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[16:45]`–`[17:28]`.

### Group Photo

- **Purpose:** Combine multiple people or characters into one new group image.
- **Inputs:** One person/character per Load Image Mini, wide size, group prompt.
- **Outputs:** Coherent group image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[17:28]`–`[18:20]`.

### Inpaint Box

- **Purpose:** Change only a drawn rectangular area.
- **Inputs:** Source image, drawn box, edit prompt.
- **Outputs:** Image with only the box changed.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[18:20]`–`[20:07]`.

### Outpaint

- **Purpose:** Make an image wider or taller by generating new surroundings.
- **Inputs:** Source image, new shape or added side space, outpaint prompt.
- **Outputs:** Expanded image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[20:07]`–`[21:01]`.

### Creative Upscale

- **Purpose:** Generate a larger, sharper version that follows the original image.
- **Inputs:** Small source image, existing generic prompt, seed.
- **Outputs:** Larger generated image, not a pixel stretch.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[21:01]`–`[22:29]`.

### Style Transfer from Style Image

- **Purpose:** Apply a second image's look, colors, and drawing style to a photo.
- **Inputs:** Photo first, style image second, unchanged prompt.
- **Outputs:** Photo restyled with the second image's look.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[22:29]`–`[24:06]`.

### Bonus H3 Video

- **Purpose:** Run six of today's workflows in a browser without a graphics card.
- **Inputs:** RunningHub free account, prompt, size, seed.
- **Outputs:** Cloud-generated image and Task List download.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[25:49]`–`[26:48]`.

## Ep43 — MiniMax H3 Image and FIBO 2 in ComfyUI | 14 Free Workflows (Ep43)
- URL: https://www.youtube.com/watch?v=ep5TQQGtHcI
- **Evidence:** `watch-reports/43_ep5TQQGtHcI_MiniMax_H3_Image_and_FIBO_2_in_ComfyUI___14_Free_Workflows__Ep43_.md` (timestamped transcript)

### H3 Image Text-to-Image

- **Purpose:** Generate a full-size image from a long prompt with exact quoted words.
- **Inputs:** Long written description, quoted words, largest size, seed.
- **Outputs:** Generated image, potentially 4K.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[03:50]`–`[04:26]`.

### H3 Image Long Prompt from Short Idea

- **Purpose:** Write a long H3 Image prompt from a short idea.
- **Inputs:** Short idea, exact words in quotes if they matter.
- **Outputs:** Expanded prompt and generated image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[04:26]`–`[05:06]`.

### H3 Image Edit

- **Purpose:** Change an existing image from a detailed edit prompt.
- **Inputs:** Source image referenced as `Picture 1`, long change prompt, seed.
- **Outputs:** Whole-image edit.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[05:06]`–`[05:53]`.

### H3 Image Two-Image Outfit Change

- **Purpose:** Give a person in one image clothing from a second image.
- **Inputs:** Person image, clothing image, comparison-oriented prompt.
- **Outputs:** Edited person wearing the second image's outfit.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[05:53]`–`[06:03]`.

### H3 Image Combine Multiple Things

- **Purpose:** Combine a place and several subjects or objects into one image.
- **Inputs:** Multiple images and a prompt assigning each one a clear job.
- **Outputs:** Combined image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:03]`–`[06:29]`.

### H3 Image Box Edit

- **Purpose:** Change only a drawn rectangular area and keep the rest of the image as-is.
- **Inputs:** Source image, box drawn on Sketch Pixaroma, edit instruction.
- **Outputs:** Locally edited image pasted back with a soft edge.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:29]`–`[06:56]`.

### H3 Image Brush Edit

- **Purpose:** Change a painted, non-rectangular area.
- **Inputs:** Source image, painted mask, remove/replacement prompt.
- **Outputs:** Locally edited image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:56]`–`[07:22]`.

### FIBO 2 Turbo Text-to-Image with JSON Helper

- **Purpose:** Generate a roughly one-megapixel image from a short idea by first writing a structured JSON prompt.
- **Inputs:** Short idea, aspect-ratio button, seed.
- **Outputs:** JSON prompt and generated image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:51]`–`[11:00]`.

### FIBO 2 Dev Text-to-Image

- **Purpose:** Generate slower but more varied and finer images with the full FIBO 2 Dev model.
- **Inputs:** Same idea as Turbo, Dev model file.
- **Outputs:** Generated image with new pose/kitchen variation and finer small details.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[11:00]`–`[11:30]`.

### FIBO 2 Single Change in Generated Image

- **Purpose:** Regenerate an image from an idea, then change one thing by writing an edit JSON.
- **Inputs:** Idea, single-change instruction, fixed seed for the first image.
- **Outputs:** Image where only the requested part changed.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[11:30]`–`[12:24]`.

### FIBO 2 Single Change / Removal on Own Image

- **Purpose:** Apply a single change or removal to a user-supplied image.
- **Inputs:** Own image in Load Image Mini, change instruction.
- **Outputs:** Edited image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[12:24]`–`[13:25]`.

### FIBO 2 Two-Image Outfit

- **Purpose:** Transfer a jacket from a second image onto a person in the first.
- **Inputs:** Person image first, jacket image second, short sentence naming both as `image 1` and `image 2`.
- **Outputs:** About one-megapixel combined image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[13:25]`–`[15:04]`.

### FIBO 2 Box Edit

- **Purpose:** Edit only a boxed area using FIBO 2's JSON helper and inpaint workflow.
- **Inputs:** Source image, box on Sketch Pixaroma, change prompt.
- **Outputs:** Edited image at original size.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[15:04]`–`[16:12]`.

### FIBO 2 Brush Edit

- **Purpose:** Edit a painted mask area rather than a rectangle.
- **Inputs:** Source image, painted mask, change prompt.
- **Outputs:** Locally edited image.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[16:12]`–`[16:54]`.

## Ep44 — How to Make Seamless Patterns in ComfyUI | Fabric, Wallpaper & Games (Ep44)
- URL: https://www.youtube.com/watch?v=k9j9nZoD-ck
- **Evidence:** `watch-reports/44_k9j9nZoD-ck_How_to_Make_Seamless_Patterns_in_ComfyUI___Fabric__Wallpaper___Games__.md` (timestamped transcript)

### Krea 2 Pattern

- **Purpose:** Generate a seamless floral or decorative tile with Krea 2.
- **Inputs:** Pattern description, print type, colors, tile size, seed.
- **Outputs:** Seamless tile and repeated preview.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[04:11]`–`[05:46]`.

### Z-Image Turbo Pattern

- **Purpose:** Quickly generate commercially usable seamless textures, especially real materials.
- **Inputs:** Texture description, tile aspect ratio, seed.
- **Outputs:** Seamless texture tile.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[05:46]`–`[06:28]`.

### FLUX 2 Klein Pattern

- **Purpose:** Generate the fastest tiles in the episode.
- **Inputs:** Short pattern description, tile choice, seed.
- **Outputs:** Seamless tile.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:28]`–`[06:59]`.

### FLUX 3 Klein Pattern

- **Purpose:** Generate textured fantasy/game tiles with the newest FLUX Klein model.
- **Inputs:** Pattern description, approved FLUX 3 model access, tile size, seed.
- **Outputs:** Seamless tile.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[06:59]`–`[07:32]`.

### AI Prompt from Image with Krea 2

- **Purpose:** Turn a photo, such as a mug with blue tulips, into a new pattern prompt in the same style.
- **Inputs:** Reference photo, optional written wish.
- **Outputs:** Prompt from AI Prompt Pixaroma and a Krea 2 seamless tile.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[07:32]`–`[08:14]`.

### AI Prompt from Idea

- **Purpose:** Turn a few words into a full pattern prompt.
- **Inputs:** Short idea in AI Prompt, optional style words, preset choice.
- **Outputs:** Full generated prompt and seamless tile.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:14]`–`[08:46]`.

### Prompt Each Multi-Pattern

- **Purpose:** Generate several seamless patterns in one Run, one for each idea.
- **Inputs:** One idea per row in Prompt Each, Add row button, tile settings.
- **Outputs:** Image Grid of tiles and individual Seamless Preview views.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[08:46]`–`[09:13]`.

### Seamless Material for Blender

- **Purpose:** Apply the five saved maps to an object in Blender.
- **Inputs:** Five maps from ComfyUI, Blender, Node Wrangler add-on.
- **Outputs:** Repeated 3D material on a plane.
- **Key settings / steps:** - none mentioned
- **Evidence timestamps:** `[10:05]`–`[11:01]`.
