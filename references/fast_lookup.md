# Fast lookup

Start from the matching intent row, then open the cited workflow in `workflow_catalog.md` and the episode note in `../notes/`. If several rows match, combine their graphs only when the user wants both outcomes.

## Install, setup, updates, custom nodes

- **Ep14 / Workflow — Identify ComfyUI, Easy Installer, and custom node ownership** — Explain what ComfyUI, Easy Installer, and Pixel Roma nodes are, and where to report issues/suggestions ([00:15]–[01:24]; [02:28]–[05:14]).
- **Ep01 / Install, verify, and uninstall a custom node via manager** — Demonstrate complete custom node lifecycle with Align node
- **Ep02 / Nunchaku install and workflow setup** — Install Nunchaku, update dependencies, and place downloaded workflows where ComfyUI can load them.
- **Ep13 / Easy Installer update and ComfyUI desktop tooling** — Update Easy Installer and ComfyUI, then use the desktop window utilities before installing nodes ([00:12]–[01:45]).
- **Ep23 / Workflow — Update Easy Installer, ComfyUI and Sage Attention** — Make the environment compatible before using the new models and nodes ([00:15]–[00:18]; [00:50]–[00:58]).
- **Ep14 / Workflow — Update Easy Installer, ComfyUI, and use desktop/browser launcher** — Keep Easy Installer, Pixel Roma nodes, and ComfyUI updated and launch with desired options ([06:12]–[08:14]).
- **Ep16 / Workflow: Update/install Pixel Roma nodes and episode workflows** — Get the latest Pixel Roma nodes and episode workflows ready in ComfyUI [00:13]–[01:21].
- **Ep01 / Update / downgrade / custom node management** — Keep ComfyUI updated safely and manage custom nodes

## Text-to-image generation

- **Ep02 / Nunchaku Z image text-to-image** — Generate images quickly with a Nunchaku INT4/FP4 Z image model from a text prompt.
- **Ep02 / Nunchaku Flux 1 Dev text-to-image** — Generate images with Nunchaku Flux 1 Dev because no Nunchaku Flux 2 version existed at recording time.
- **Ep25 / Boogu INT8 text-to-image workflow** — Generate images from text with the INT8 Boogu turbo hotfix ConvRot model ([02:39]–[05:43]).
- **Ep36 / Text-to-image base workflow** — Generate images from a long detailed prompt with Qwen Image 2.1 [01:25]–[01:44], [03:22]–[03:44].
- **Ep36 / Transparent-background text-to-image workflow** — Generate images with transparent backgrounds [11:35]–[11:45].
- **Ep01 / Text-to-image workflow recap** — Explain workflow that starts from pure noise and text only
- **Ep01 / Add LoRA manually to basic text-to-image** — Learn LoRA wiring between model and K Sampler
- **Ep01 / Recreate Z image turbo workflow from basic text-to-image** — Convert old workflow for Z image turbo

## Image editing, inpaint, outpaint, restore

- **Ep38 / Restore old photos workflow** — Clean up and color faded old photos folder-wide [12:02]–[12:08].
- **Ep39 / Restore Old Photo** — Improve an old photograph while keeping its identity and composition.
- **Ep22 / Workflow — Mask editor painting and adjustment** — Define the region to inpaint and the context the AI sees, then adjust or repaint it ([02:47]–[07:28]).
- **Ep04 / Flux 2 Klein inpainting** — Change only a masked area of an image while keeping the rest of the original.
- **Ep09 / Inpaint workflow** — Change only a masked part of a portrait while keeping the rest identical ([06:08]–[07:42]).
- **Ep25 / Flux Klein 9B INT8 inpaint workflow** — Change only a masked area such as a hat while keeping the rest of the image ([16:19]–[17:29]).
- **Ep36 / Inpaint workflow 3 / inpaint-and-crop workflow** — Keep the original image and attach only the edited part [17:01]–[17:07].
- **Ep36 / Sketch Pixarroma annotated-editing workflow** — Add annotations to an image so the AI knows what to edit [19:14]–[19:28].

## Exact text, labels, logos, layout

- **Ep39 / Product Label** — Put exact words and branding on a product label or package.
- **Ep40 / Layout Boxes** — Place precise objects and words into predefined regions.
- **Ep01 / Label model comparison images with ITools Add Text Overlay** — Avoid confusion when testing many models
- **Ep11 / Edit a workflow label** — Customize labels placed on the ComfyUI canvas ([19:19]–[20:26]).
- **Ep13 / Label editor workflow** — Add a label on the ComfyUI canvas and edit its appearance ([19:06]–[19:36]).
- **Ep36 / Logo-on-product workflow** — Add a logo to a product image [25:19]–[25:26].
- **Ep37 / Logo design workflow** — Generate logo-design ideas with Ming [11:40]–[11:45].
- **Ep38 / Logo overlay workflow** — Put a logo in the corner of every folder image [08:02]–[08:07].

## Characters, outfits, groups, character sheets

- **Ep39 / Character Sheet** — Make a front, side, back, and face reference sheet from one character image.
- **Ep39 / Character in Scene** — Place the same character into a new environment.
- **Ep41 / Character Sheet with Flux Klein** — Make a face and full-body turnaround sheet for better swaps.
- **Ep26 / Online character LoRA training workflow** — Train a character LoRA from one original character and AI-generated variations ([06:11]–[07:44]).
- **Ep41 / Character Swap in Video** — Replace the person in a video while keeping room, light, camera, moves, and original voice.
- **Ep42 / Character Turnaround** — Create a four-view character sheet from one image.
- **Ep42 / Group Photo** — Combine multiple people or characters into one new group image.
- **Ep06 / Wan Animate character replacement** — Replace a person in a reference video while preserving the original movement and pose.

## ControlNet, pose, depth, edges

- **Ep01 / ControlNet OpenPose workflow** — Reuse a reference pose
- **Ep01 / ControlNet Canny workflow** — Guide generation using bunny sketch edges
- **Ep01 / ControlNet depth workflow** — Preserve depth/composition of 3D text image
- **Ep01 / Z image ControlNet workflow 7** — Control generated images with depth/canny/pose using union ControlNet patch
- **Ep01 / Recreate Z image ControlNet from workflow 5A** — Practice building ControlNet workflow manually
- **Ep09 / Pose-transfer prompt workflow** — Transfer a pose from a reference figure to a different subject by getting a detailed prompt from another AI ([12:26]–[14:45]).
- **Ep11 / Image Composer with AI background removal** — Compose images like Photoshop layers and then guide the edit model with the result ([09:27]–[13:28]).
- **Ep13 / Image composer with Flux Klein** — Compose multiple images, remove backgrounds, and generate a new image from the composed canvas ([04:37]–[12:47]).

## LoRA, model merging, model formats

- **Ep01 / FP8 / FP16 / FP8 scaled / GGUF Q8 comparison** — Decide which Z image format to keep
- **Ep01 / Run Z image turbo AIO workflow 5A** — Use newer AIO model with few steps and strong prompt following
- **Ep01 / LoRA cake-style workflow** — Modify base model behavior with small LoRA add-on
- **Ep01 / AIO vs modular workflow** — Compare bundled checkpoint vs split diffusion model/clip/VAE
- **Ep01 / GGUF workflow 5C** — Run Z image turbo with GGUF quantized model/text encoder
- **Ep01 / GGUF Q4 vs Q8 comparison** — Compare lower and higher quantization
- **Ep01 / Q4 vs Q8 GGUF quality/speed comparison** — Decide which GGUF quantization to keep
- **Ep01 / Adapt AIO workflow 5A into modular workflow 5B** — Replace load checkpoint with separate diffusion model, clip, VAE

## Video generation and animation

- **Ep35 / Workflow — First frame and last frame to video** — Generate a video that starts on one image and ends on another ([12:13]–[12:24]).
- **Ep06 / Wan 2.2 basic image-to-video** — Animate a still image with subject motion, camera movement, and lighting described in a prompt.
- **Ep29 / MiniMax H3 reference-to-video** — Generate new video from reference images rather than fixed first/last frame [23:51]–[24:18].
- **Ep35 / Workflow — First frame to video** — Animate a supplied first-frame image while controlling the starting subject ([10:36]–[10:51]).
- **Ep41 / Image-to-Video with Action, Camera, Sounds, Music** — Turn one image into a video that follows written action, camera move, sounds, and music.
- **Ep06 / LTX2 image-to-video with audio** — Generate larger-resolution video, sometimes faster than LTX1, with built-in audio generation.
- **Ep15 / Audio React image-to-video** — Make one image react to music and export an MP4 from the resulting image frames ([03:22]–[07:49]).
- **Ep29 / MiniMax H3 text-to-video** — Generate video from text prompt using MiniMax H3 [05:45]–[05:47], [06:14]–[06:17].

## Video editing, swap, talk, sing, timeline

- **Ep06 / InfiniteTalk 6-second talking-head workflow** — Make a still character speak using a voiceover audio file.
- **Ep41 / Video Tools Timeline Join** — Join several looks into one video with their sound.
- **Ep06 / InfiniteTalk manual extension workflow** — Extend talking-head videos to 7, 8, 9, or longer durations by repeating 3-second extension nodes without quality downgrade.
- **Ep41 / Image Talk with Generated Voice** — Make an image talk using typed words and an H3-generated voice.
- **Ep01 / Install missing custom nodes from a downloaded workflow** — Fix workflows that use custom nodes not installed locally
- **Ep01 / Open a template workflow and handle missing models** — Show ComfyUI templates and model requirements
- **Ep01 / Observe diffusion using live preview** — Watch low-resolution preview during generation
- **Ep06 / InfiniteTalk easy-extend workflow** — Simplify duration selection to one click instead of enabling multiple groups.

## Upscale, 4K, quality passes

- **Ep05 / Workflow 6: Nano Banana Pro paid API upscale** — Get high-quality 4K upscales through a paid API node when local VRAM is insufficient.
- **Ep01 / Load image → Upscale image by → Save image** — Demonstrate default values and upscaling
- **Ep01 / Speed/quality comparison AIO vs modular** — Test load/generation speed and visual difference
- **Ep01 / Q4 vs Q8 GGUF quality/speed comparison** — Decide which GGUF quantization to keep
- **Ep05 / Workflow 1: plain resize upscale** — Make an image larger without AI-generated detail, similar to Photoshop resize.
- **Ep05 / Workflow 2: model-based upscale** — Use a trained `.pth` upscale model to enlarge and slightly sharpen an image without diffusion.
- **Ep05 / Workflow 3: Z Image Turbo diffusion upscale** — Rebuild a larger image with diffusion using Z Image Turbo, an upscale model, and tiled diffusion.
- **Ep05 / Workflow 4: Nunchaku Flux Mania diffusion upscale** — Use modified Flux 1 Dev through Nunchaku for a diffusion upscale that preserves skin texture and similarity.

## Batching, automation, queues, APIs

- **Ep23 / Workflow — Loop building a batch of images** — Repeat an image several times to build a batch, as used later for the generated video ([16:02]–[18:22]).
- **Ep18 / Prompt pack batch runs** — Queue a workflow once for each of several prompts ([12:31]–[13:42]).
- **Ep22 / Workflow — Batch resize and invert colors** — Apply a processing node and resizing options across every selected folder image ([17:05]–[17:47]).
- **Ep22 / Workflow — Batch Flux Klein editing with file-name preservation** — Run a Flux Klein edit workflow once per selected image without manually counting runs ([17:47]–[19:51]).
- **Ep23 / Workflow — Loop carrying two values** — Carry two values through the loop at once, such as images and an index ([17:27]–[17:58]).
- **Ep01 / Batch generation in empty latent** — Generate multiple images per run
- **Ep01 / Batch count from run options** — Run workflow multiple times without increasing latent batch VRAM
- **Ep01 / Prompt batching with iTools line loader** — Generate multiple prompts in order or random order

## Seamless patterns and materials

- **Ep44 / Z-Image Turbo Pattern** — Quickly generate commercially usable seamless textures, especially real materials.
- **Ep44 / Seamless Material for Blender** — Apply the five saved maps to an object in Blender.
- **Ep44 / Krea 2 Pattern** — Generate a seamless floral or decorative tile with Krea 2.
- **Ep44 / FLUX 2 Klein Pattern** — Generate the fastest tiles in the episode.
- **Ep44 / FLUX 3 Klein Pattern** — Generate textured fantasy/game tiles with the newest FLUX Klein model.
- **Ep44 / Prompt Each Multi-Pattern** — Generate several seamless patterns in one Run, one for each idea.
- **Ep24 / Low-VRAM workflow with VAE tiled decoding** — Make Krea 2 usable on low-VRAM cards and reduce crash risk ([08:39]–[09:26]).
- **Ep38 / Common batch-edit workflow pattern** — Show the shared controls and processing pattern used by all episode 38 workflows [01:15]–[01:17], [02:44]–[02:48].

## Product shots and advertising

- **Ep39 / Product Ad** — Build a finished product-advertising image.
- **Ep39 / Product Label** — Put exact words and branding on a product label or package.
- **Ep01 / Load image → Image crop → Save image** — Demonstrate nodes, connections, parameters without AI
- **Ep01 / Load image → Image crop → Preview image / Save image** — Recap basics; loading, cropping, previewing vs saving
- **Ep01 / Load image → Upscale image by → Save image** — Demonstrate default values and upscaling
- **Ep01 / Save / organize / reload workflows** — Store workflows and reuse them
- **Ep01 / Find/download models from Hugging Face** — Understand model sources and licenses
- **Ep01 / Find/download models from Civitai** — Use beginner-friendly model browser with type/base filters

## VRAM, speed, low hardware

- **Ep25 / Flux Klein 9B INT8 image-generation workflow** — Test INT8 Flux Klein for fast text-to-image generation ([14:42]–[15:23]).
- **Ep01 / Speed/quality comparison AIO vs modular** — Test load/generation speed and visual difference
- **Ep25 / Boogu INT8 text-to-image workflow** — Generate images from text with the INT8 Boogu turbo hotfix ConvRot model ([02:39]–[05:43]).
- **Ep32 / MiniMax H3 text-to-video with speed LoRA** — Speed up MiniMax H3 text-to-video generation by using speed LoRA and fewer steps [00:00]–[00:10], [01:30]–[01:52].
- **Ep36 / Low-VRAM text-to-image workflow** — Provide a smaller, faster version of the text-to-image setup [08:00]–[08:08].
- **Ep40 / Speed LoRA** — Speed up generation with the MOSS speed LoRA.
- **Ep01 / Q4 vs Q8 GGUF quality/speed comparison** — Decide which GGUF quantization to keep
- **Ep01 / Batch generation in empty latent** — Generate multiple images per run

## Licensing and paid-use limits

- **Ep03 / Paid API fallback prompt generation** — Generate prompts through a paid node when local VRAM is insufficient.
- **Ep05 / Workflow 6: Nano Banana Pro paid API upscale** — Get high-quality 4K upscales through a paid API node when local VRAM is insufficient.
- **Ep05 / Workflow 7: Recraft paid creative upscale** — Use a paid creative upscaler when a more imaginative version is desired.
- **Ep01 / Find/download models from Hugging Face** — Understand model sources and licenses
- **Ep37 / App and website screen workflow** — Create app and website screens with text and interface information [12:06]–[12:10].
- **Ep39 / Models and helper notes** — Install and navigate the Flux 3 Klein model set and Pixaroma helper notes.
- **Ep44 / Z-Image Turbo Pattern** — Quickly generate commercially usable seamless textures, especially real materials.
