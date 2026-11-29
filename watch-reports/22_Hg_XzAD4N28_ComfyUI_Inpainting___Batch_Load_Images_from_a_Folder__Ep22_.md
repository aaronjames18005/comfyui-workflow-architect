[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-cwskii_k
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=Hg_XzAD4N28
- **Title:** ComfyUI Inpainting + Batch Load Images from a Folder (Ep22)
- **Uploader:** pixaroma
- **Duration:** 20:23 (1223.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1106 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Welcome to another ComfyUI episode.
[00:02] Welcome to another ComfyUI episode.
[00:02] Welcome to another ComfyUI episode. Today, I will show you some new in-paint
[00:04] Today, I will show you some new in-paint
[00:04] Today, I will show you some new in-paint nodes that let you edit images more
[00:06] nodes that let you edit images more
[00:06] nodes that let you edit images more easily, plus a new node that lets you
[00:08] easily, plus a new node that lets you
[00:08] easily, plus a new node that lets you load multiple images from a folder, so
[00:10] load multiple images from a folder, so
[00:10] load multiple images from a folder, so it is easier to edit multiple images at
[00:12] it is easier to edit multiple images at
[00:12] it is easier to edit multiple images at once.
[00:14] once.
[00:14] once. Update the easy installer to get the
[00:16] Update the easy installer to get the
[00:16] Update the easy installer to get the latest Pixel Roma nodes, or use Git to
[00:19] latest Pixel Roma nodes, or use Git to
[00:19] latest Pixel Roma nodes, or use Git to clone the nodes. Then download the free
[00:21] clone the nodes. Then download the free
[00:21] clone the nodes. Then download the free workflows, and let me start with an
[00:23] workflows, and let me start with an
[00:23] workflows, and let me start with an in-painting workflow first. I will use
[00:26] in-painting workflow first. I will use
[00:26] in-painting workflow first. I will use Flux Klein for this example, the one we
[00:28] Flux Klein for this example, the one we
[00:29] Flux Klein for this example, the one we used in episode 4. What it has extra is
[00:31] used in episode 4. What it has extra is
[00:31] used in episode 4. What it has extra is the in-painting node I added, like this
[00:34] the in-painting node I added, like this
[00:34] the in-painting node I added, like this crop node that crops a portion of the
[00:36] crop node that crops a portion of the
[00:36] crop node that crops a portion of the image, and this stitch node that
[00:38] image, and this stitch node that
[00:38] image, and this stitch node that stitches that cropped image back to the
[00:40] stitches that cropped image back to the
[00:40] stitches that cropped image back to the original image.
[00:41] original image.
[00:41] original image. But to make it easier, let me delete
[00:43] But to make it easier, let me delete
[00:43] But to make it easier, let me delete those nodes so I can show you how I
[00:45] those nodes so I can show you how I
[00:45] those nodes so I can show you how I actually connected the nodes to the
[00:47] actually connected the nodes to the
[00:47] actually connected the nodes to the workflow. So usually, the workflow looks
[00:50] workflow. So usually, the workflow looks
[00:50] workflow. So usually, the workflow looks something like this for editing one
[00:51] something like this for editing one
[00:51] something like this for editing one image with Flux Klein. And if I run the
[00:54] image with Flux Klein. And if I run the
[00:54] image with Flux Klein. And if I run the workflow for replacing the hat color
[00:56] workflow for replacing the hat color
[00:56] workflow for replacing the hat color with a red hat, you can see it depends
[00:58] with a red hat, you can see it depends
[00:58] with a red hat, you can see it depends on the seed, but it might change more
[01:00] on the seed, but it might change more
[01:00] on the seed, but it might change more things than the hat. Like, it
[01:03] things than the hat. Like, it
[01:03] things than the hat. Like, it regenerated the entire image. So some
[01:05] regenerated the entire image. So some
[01:05] regenerated the entire image. So some things are different on the bunny also,
[01:07] things are different on the bunny also,
[01:07] things are different on the bunny also, like subtle changes. Also, if the image
[01:10] like subtle changes. Also, if the image
[01:10] like subtle changes. Also, if the image was bigger, let's say 2,000 pixels, now
[01:13] was bigger, let's say 2,000 pixels, now
[01:13] was bigger, let's say 2,000 pixels, now the new image is smaller because it
[01:15] the new image is smaller because it
[01:15] the new image is smaller because it generated at a size the AI model was
[01:17] generated at a size the AI model was
[01:17] generated at a size the AI model was trained on, and we set that on the empty
[01:19] trained on, and we set that on the empty
[01:19] trained on, and we set that on the empty latent. So let me show you how useful
[01:22] latent. So let me show you how useful
[01:22] latent. So let me show you how useful these in-painting nodes are.
[01:24] these in-painting nodes are.
[01:24] these in-painting nodes are. Double-click on the canvas, search for
[01:26] Double-click on the canvas, search for
[01:26] Double-click on the canvas, search for in-paint crop Pixel Roma, and add this
[01:28] in-paint crop Pixel Roma, and add this
[01:28] in-paint crop Pixel Roma, and add this node after the load image. So we connect
[01:31] node after the load image. So we connect
[01:31] node after the load image. So we connect it here, and then the image goes to the
[01:33] it here, and then the image goes to the
[01:33] it here, and then the image goes to the VAE encode, so it goes to that Flux
[01:36] VAE encode, so it goes to that Flux
[01:36] VAE encode, so it goes to that Flux Klein workflow. I will connect it to
[01:38] Klein workflow. I will connect it to
[01:38] Klein workflow. I will connect it to this preview to have an idea of how the
[01:40] this preview to have an idea of how the
[01:40] this preview to have an idea of how the cropped image looks, and what image the
[01:42] cropped image looks, and what image the
[01:42] cropped image looks, and what image the AI model sees after this node.
[01:45] AI model sees after this node.
[01:45] AI model sees after this node. Then, after the VAE decode, the image is
[01:48] Then, after the VAE decode, the image is
[01:48] Then, after the VAE decode, the image is generated, and I will add the in-paint
[01:50] generated, and I will add the in-paint
[01:50] generated, and I will add the in-paint stitch Pixel Roma node, and then we can
[01:53] stitch Pixel Roma node, and then we can
[01:53] stitch Pixel Roma node, and then we can connect the VAE decode here. And I can
[01:55] connect the VAE decode here. And I can
[01:55] connect the VAE decode here. And I can get a preview image for that.
[01:58] get a preview image for that.
[01:58] get a preview image for that. And I can connect it to the image
[01:59] And I can connect it to the image
[01:59] And I can connect it to the image compare node to compare the new image
[02:01] compare node to compare the new image
[02:01] compare node to compare the new image with the original image.
[02:03] with the original image.
[02:03] with the original image. Okay, so now, depending on what we mask,
[02:06] Okay, so now, depending on what we mask,
[02:06] Okay, so now, depending on what we mask, the image will be cropped, go to the K
[02:09] the image will be cropped, go to the K
[02:09] the image will be cropped, go to the K sampler, be edited, and then be placed
[02:12] sampler, be edited, and then be placed
[02:12] sampler, be edited, and then be placed back on the original image.
[02:14] back on the original image.
[02:14] back on the original image. So we keep the original image except for
[02:16] So we keep the original image except for
[02:16] So we keep the original image except for the small portion we edit. But to know
[02:18] the small portion we edit. But to know
[02:18] the small portion we edit. But to know how to put it back, we need this crop
[02:20] how to put it back, we need this crop
[02:20] how to put it back, we need this crop info that has information about the mask
[02:23] info that has information about the mask
[02:23] info that has information about the mask and the position it was in. So it knows
[02:25] and the position it was in. So it knows
[02:25] and the position it was in. So it knows how to stitch it back. So basically, the
[02:27] how to stitch it back. So basically, the
[02:27] how to stitch it back. So basically, the mask thing is optional, and we have all
[02:30] mask thing is optional, and we have all
[02:30] mask thing is optional, and we have all the info we need in the crop info.
[02:32] the info we need in the crop info.
[02:32] the info we need in the crop info. Then, for the size, I want to take the
[02:35] Then, for the size, I want to take the
[02:35] Then, for the size, I want to take the size of my cropped image. So I connect
[02:38] size of my cropped image. So I connect
[02:38] size of my cropped image. So I connect the width and height here.
[02:40] the width and height here.
[02:40] the width and height here. So now the workflow is complete.
[02:42] So now the workflow is complete.
[02:42] So now the workflow is complete. All that is left to do is tell it what
[02:44] All that is left to do is tell it what
[02:44] All that is left to do is tell it what area I want to be in painted. So I click
[02:47] area I want to be in painted. So I click
[02:47] area I want to be in painted. So I click on this open in mask editor button.
[02:49] on this open in mask editor button.
[02:49] on this open in mask editor button. This is the interface we use to mask and
[02:51] This is the interface we use to mask and
[02:52] This is the interface we use to mask and crop the area we want. So it is a little
[02:54] crop the area we want. So it is a little
[02:54] crop the area we want. So it is a little different from the comfy UI mask editor.
[02:57] different from the comfy UI mask editor.
[02:57] different from the comfy UI mask editor. We have a brush that we can use to
[02:58] We have a brush that we can use to
[02:58] We have a brush that we can use to paint, and an eraser to remove the brush
[03:01] paint, and an eraser to remove the brush
[03:01] paint, and an eraser to remove the brush strokes we added. So we can select the
[03:03] strokes we added. So we can select the
[03:03] strokes we added. So we can select the brush, and we can use the bracket keys
[03:06] brush, and we can use the bracket keys
[03:06] brush, and we can use the bracket keys or the slider to change the brush size.
[03:09] or the slider to change the brush size.
[03:09] or the slider to change the brush size. And let's say I want to change the color
[03:11] And let's say I want to change the color
[03:11] And let's say I want to change the color of this hat.
[03:12] of this hat.
[03:12] of this hat. I do a selection a little bigger than
[03:14] I do a selection a little bigger than
[03:14] I do a selection a little bigger than the hat itself, and you can see it has
[03:16] the hat itself, and you can see it has
[03:16] the hat itself, and you can see it has an area like this dashed white rectangle
[03:19] an area like this dashed white rectangle
[03:19] an area like this dashed white rectangle for the area that is in painted, and an
[03:21] for the area that is in painted, and an
[03:21] for the area that is in painted, and an orange box that is bigger and gives more
[03:23] orange box that is bigger and gives more
[03:23] orange box that is bigger and gives more context.
[03:24] context.
[03:24] context. Because sometimes the AI needs to see
[03:27] Because sometimes the AI needs to see
[03:27] Because sometimes the AI needs to see more from an image to understand what is
[03:29] more from an image to understand what is
[03:29] more from an image to understand what is there, so it can edit it correctly, so
[03:32] there, so it can edit it correctly, so
[03:32] there, so it can edit it correctly, so it can see the surroundings. And we can
[03:34] it can see the surroundings. And we can
[03:34] it can see the surroundings. And we can change that context area from here using
[03:37] change that context area from here using
[03:37] change that context area from here using this slider.
[03:39] this slider.
[03:39] this slider. You will also notice that it keeps the
[03:40] You will also notice that it keeps the
[03:40] You will also notice that it keeps the image ratio that will go to the AI
[03:43] image ratio that will go to the AI
[03:43] image ratio that will go to the AI similar to the ratio of the things we
[03:45] similar to the ratio of the things we
[03:45] similar to the ratio of the things we painted. And it is set to have the
[03:47] painted. And it is set to have the
[03:47] painted. And it is set to have the longest size around 1,024 pixels, but I
[03:50] longest size around 1,024 pixels, but I
[03:50] longest size around 1,024 pixels, but I can keep it always as a square ratio if
[03:53] can keep it always as a square ratio if
[03:53] can keep it always as a square ratio if I want.
[03:54] I want.
[03:54] I want. And you can decide how big the image is
[03:56] And you can decide how big the image is
[03:56] And you can decide how big the image is that goes to the AI depending on what
[03:58] that goes to the AI depending on what
[03:58] that goes to the AI depending on what model you use in your workflow. And if
[04:00] model you use in your workflow. And if
[04:00] model you use in your workflow. And if you use free, you actually use the size
[04:03] you use free, you actually use the size
[04:03] you use free, you actually use the size of that mask and context area.
[04:05] of that mask and context area.
[04:05] of that mask and context area. But I like the default one. So even if
[04:08] But I like the default one. So even if
[04:08] But I like the default one. So even if the selection is small, the node makes
[04:10] the selection is small, the node makes
[04:10] the selection is small, the node makes it bigger to a size that works well for
[04:12] it bigger to a size that works well for
[04:12] it bigger to a size that works well for inpainting.
[04:13] inpainting.
[04:13] inpainting. And later in the stitch node, it makes
[04:16] And later in the stitch node, it makes
[04:16] And later in the stitch node, it makes it small again so it fits in the
[04:17] it small again so it fits in the
[04:18] it small again so it fits in the original image.
[04:19] original image.
[04:19] original image. When you are ready, you press save to
[04:22] When you are ready, you press save to
[04:22] When you are ready, you press save to save that mask. I didn't include a
[04:24] save that mask. I didn't include a
[04:24] save that mask. I didn't include a preview of the mask, but it is saved.
[04:27] preview of the mask, but it is saved.
[04:28] preview of the mask, but it is saved. Then you add a prompt for the things you
[04:29] Then you add a prompt for the things you
[04:29] Then you add a prompt for the things you want to change, remove, or add and then
[04:32] want to change, remove, or add and then
[04:32] want to change, remove, or add and then run the workflow. Depending on the
[04:34] run the workflow. Depending on the
[04:34] run the workflow. Depending on the settings you used, you will get a
[04:36] settings you used, you will get a
[04:36] settings you used, you will get a cropped image that is a good size to
[04:38] cropped image that is a good size to
[04:38] cropped image that is a good size to work with most AI models that can be
[04:40] work with most AI models that can be
[04:40] work with most AI models that can be used for inpainting, like the edit
[04:42] used for inpainting, like the edit
[04:42] used for inpainting, like the edit models ComfyUI and Flux have.
[04:44] models ComfyUI and Flux have.
[04:44] models ComfyUI and Flux have. So if I open the mask editor again, you
[04:47] So if I open the mask editor again, you
[04:47] So if I open the mask editor again, you can see the mask is still there. And I
[04:49] can see the mask is still there. And I
[04:49] can see the mask is still there. And I can always adjust it however I want if
[04:51] can always adjust it however I want if
[04:51] can always adjust it however I want if the result is not right.
[04:53] the result is not right.
[04:53] the result is not right. So we got the cropped image here. That
[04:55] So we got the cropped image here. That
[04:55] So we got the cropped image here. That image goes to the K Sampler and is
[04:57] image goes to the K Sampler and is
[04:57] image goes to the K Sampler and is edited, then that image is stitched back
[04:59] edited, then that image is stitched back
[04:59] edited, then that image is stitched back to the original.
[05:00] to the original.
[05:00] to the original. But let me show you how the image looks
[05:02] But let me show you how the image looks
[05:02] But let me show you how the image looks before it is stitched. So just after the
[05:05] before it is stitched. So just after the
[05:05] before it is stitched. So just after the VAE decode, I will add a preview to
[05:07] VAE decode, I will add a preview to
[05:07] VAE decode, I will add a preview to understand what the AI is actually
[05:09] understand what the AI is actually
[05:09] understand what the AI is actually generating. So we know if we have a
[05:11] generating. So we know if we have a
[05:11] generating. So we know if we have a problem, since many times the AI model
[05:14] problem, since many times the AI model
[05:14] problem, since many times the AI model generates things differently or makes
[05:16] generates things differently or makes
[05:16] generates things differently or makes subtle changes.
[05:17] subtle changes.
[05:17] subtle changes. And when we mask it back, it might have
[05:20] And when we mask it back, it might have
[05:20] And when we mask it back, it might have blending that does not look right.
[05:22] blending that does not look right.
[05:22] blending that does not look right. Since my seed is fixed, I can run this
[05:24] Since my seed is fixed, I can run this
[05:24] Since my seed is fixed, I can run this and get only that portion generated. So
[05:27] and get only that portion generated. So
[05:27] and get only that portion generated. So you can see the exact image we cropped
[05:29] you can see the exact image we cropped
[05:29] you can see the exact image we cropped is regenerated here with a new hat. And
[05:32] is regenerated here with a new hat. And
[05:32] is regenerated here with a new hat. And it also captured a little red from the
[05:34] it also captured a little red from the
[05:34] it also captured a little red from the backpack.
[05:35] backpack.
[05:35] backpack. But that is not a problem because we did
[05:36] But that is not a problem because we did
[05:37] But that is not a problem because we did the mask with the brush, remember?
[05:39] the mask with the brush, remember?
[05:39] the mask with the brush, remember? So the original crop, then the same
[05:41] So the original crop, then the same
[05:41] So the original crop, then the same image regenerated, then it is placed
[05:44] image regenerated, then it is placed
[05:44] image regenerated, then it is placed back onto the original using the mask,
[05:46] back onto the original using the mask,
[05:46] back onto the original using the mask, and we got our bunny with that
[05:48] and we got our bunny with that
[05:48] and we got our bunny with that generation visible through the mask.
[05:50] generation visible through the mask.
[05:50] generation visible through the mask. So, we can compare before and after, and
[05:53] So, we can compare before and after, and
[05:53] So, we can compare before and after, and in this case, it did a good job blending
[05:55] in this case, it did a good job blending
[05:55] in this case, it did a good job blending the image.
[05:56] the image.
[05:57] the image. Let me try to explain visually what is
[05:58] Let me try to explain visually what is
[05:58] Let me try to explain visually what is happening.
[05:59] happening.
[05:59] happening. So, we did this mask, and that creates a
[06:02] So, we did this mask, and that creates a
[06:02] So, we did this mask, and that creates a crop of the image and a hole in that
[06:04] crop of the image and a hole in that
[06:04] crop of the image and a hole in that image, depending on the brush we used
[06:06] image, depending on the brush we used
[06:06] image, depending on the brush we used and the softness of that brush.
[06:08] and the softness of that brush.
[06:08] and the softness of that brush. Then, using the prompt, it generates a
[06:11] Then, using the prompt, it generates a
[06:11] Then, using the prompt, it generates a new image.
[06:12] new image.
[06:12] new image. And basically, that new image is placed
[06:14] And basically, that new image is placed
[06:14] And basically, that new image is placed behind our first image with the hole.
[06:17] behind our first image with the hole.
[06:17] behind our first image with the hole. So, it goes behind it, and we can see
[06:19] So, it goes behind it, and we can see
[06:19] So, it goes behind it, and we can see that newly generated image through that
[06:21] that newly generated image through that
[06:21] that newly generated image through that hole, and that is then combined with the
[06:23] hole, and that is then combined with the
[06:23] hole, and that is then combined with the original image.
[06:25] original image.
[06:25] original image. So, it works well for adding or removing
[06:27] So, it works well for adding or removing
[06:27] So, it works well for adding or removing things if they remain in place and do
[06:29] things if they remain in place and do
[06:29] things if they remain in place and do not change position.
[06:31] not change position.
[06:31] not change position. Because if I change the head to a panda
[06:33] Because if I change the head to a panda
[06:33] Because if I change the head to a panda and I only masked the hat, it will not
[06:36] and I only masked the hat, it will not
[06:36] and I only masked the hat, it will not look good through that mask because it
[06:38] look good through that mask because it
[06:38] look good through that mask because it has different proportions.
[06:40] has different proportions.
[06:40] has different proportions. So, you would probably need to mask the
[06:42] So, you would probably need to mask the
[06:42] So, you would probably need to mask the entire head to get something that works
[06:44] entire head to get something that works
[06:44] entire head to get something that works properly. Let me go back to the mask
[06:46] properly. Let me go back to the mask
[06:46] properly. Let me go back to the mask editor. And if I click eraser, I can
[06:48] editor. And if I click eraser, I can
[06:48] editor. And if I click eraser, I can adjust that mask by deleting parts of it
[06:50] adjust that mask by deleting parts of it
[06:50] adjust that mask by deleting parts of it or restoring the parts I deleted.
[06:53] or restoring the parts I deleted.
[06:53] or restoring the parts I deleted. But many times, it is easier to just
[06:54] But many times, it is easier to just
[06:54] But many times, it is easier to just clear the mask and use the brush to
[06:56] clear the mask and use the brush to
[06:56] clear the mask and use the brush to paint a new one.
[06:58] paint a new one.
[06:58] paint a new one. So, let's say I want to get rid of that
[06:59] So, let's say I want to get rid of that
[07:00] So, let's say I want to get rid of that round thing.
[07:01] round thing.
[07:01] round thing. Sometimes, you might have red objects,
[07:03] Sometimes, you might have red objects,
[07:03] Sometimes, you might have red objects, and the red mask is not very visible.
[07:05] and the red mask is not very visible.
[07:05] and the red mask is not very visible. So, you can use a different color for
[07:07] So, you can use a different color for
[07:07] So, you can use a different color for the mask or change the opacity to see it
[07:09] the mask or change the opacity to see it
[07:09] the mask or change the opacity to see it better.
[07:10] better.
[07:10] better. You also have a restore to default
[07:12] You also have a restore to default
[07:12] You also have a restore to default button that resets the settings.
[07:15] button that resets the settings.
[07:15] button that resets the settings. And you can even load an image directly
[07:17] And you can even load an image directly
[07:17] And you can even load an image directly or drag and drop an image here. So, you
[07:19] or drag and drop an image here. So, you
[07:20] or drag and drop an image here. So, you can work by loading an image separately,
[07:22] can work by loading an image separately,
[07:22] can work by loading an image separately, but keep in mind that it will disconnect
[07:24] but keep in mind that it will disconnect
[07:24] but keep in mind that it will disconnect the existing image if one is already
[07:25] the existing image if one is already
[07:25] the existing image if one is already connected. So, let me save this mask.
[07:28] connected. So, let me save this mask.
[07:28] connected. So, let me save this mask. Then, I go to the prompt and say,
[07:30] Then, I go to the prompt and say,
[07:30] Then, I go to the prompt and say, "Remove the round thing." I am not sure
[07:32] "Remove the round thing." I am not sure
[07:33] "Remove the round thing." I am not sure what it is called, but let me see if the
[07:35] what it is called, but let me see if the
[07:35] what it is called, but let me see if the AI can figure it out.
[07:37] AI can figure it out.
[07:37] AI can figure it out. I run the workflow, and you can see my
[07:39] I run the workflow, and you can see my
[07:39] I run the workflow, and you can see my new crop here is adjusted to fit the
[07:41] new crop here is adjusted to fit the
[07:41] new crop here is adjusted to fit the mask in context. Then I get a new image
[07:44] mask in context. Then I get a new image
[07:44] mask in context. Then I get a new image and it is replaced in the original.
[07:47] and it is replaced in the original.
[07:47] and it is replaced in the original. And it looks good, but the newly
[07:48] And it looks good, but the newly
[07:48] And it looks good, but the newly generated image is not quite identical.
[07:51] generated image is not quite identical.
[07:51] generated image is not quite identical. It is a little darker.
[07:53] It is a little darker.
[07:53] It is a little darker. I'm not sure if you can see that darker
[07:55] I'm not sure if you can see that darker
[07:55] I'm not sure if you can see that darker Halo or whatever you want to call it. In
[07:58] Halo or whatever you want to call it. In
[07:58] Halo or whatever you want to call it. In that case, you can try different seeds
[08:00] that case, you can try different seeds
[08:00] that case, you can try different seeds until you get one that works.
[08:02] until you get one that works.
[08:02] until you get one that works. So this is a good way to use the seed
[08:04] So this is a good way to use the seed
[08:04] So this is a good way to use the seed pixel Roma node. If you use the random
[08:06] pixel Roma node. If you use the random
[08:06] pixel Roma node. If you use the random button, each time you run the workflow,
[08:08] button, each time you run the workflow,
[08:08] button, each time you run the workflow, it will generate a new random seed. And
[08:11] it will generate a new random seed. And
[08:11] it will generate a new random seed. And if it is set to fixed, it will keep the
[08:13] if it is set to fixed, it will keep the
[08:13] if it is set to fixed, it will keep the same seed.
[08:15] same seed.
[08:15] same seed. And you also have this new fixed random
[08:17] And you also have this new fixed random
[08:17] And you also have this new fixed random button that generates a new seed, but
[08:19] button that generates a new seed, but
[08:19] button that generates a new seed, but keeps it fixed. So it is very useful.
[08:22] keeps it fixed. So it is very useful.
[08:22] keeps it fixed. So it is very useful. And if you have been using random, you
[08:24] And if you have been using random, you
[08:24] And if you have been using random, you can recover the last seed you used.
[08:27] can recover the last seed you used.
[08:27] can recover the last seed you used. Since after generating, it changes the
[08:30] Since after generating, it changes the
[08:30] Since after generating, it changes the seed again, if you want to recreate the
[08:32] seed again, if you want to recreate the
[08:32] seed again, if you want to recreate the same image and only change some prompts
[08:34] same image and only change some prompts
[08:34] same image and only change some prompts or settings, you can do that easily. Let
[08:37] or settings, you can do that easily. Let
[08:37] or settings, you can do that easily. Let me try this new fixed seed.
[08:40] me try this new fixed seed.
[08:40] me try this new fixed seed. So we got that new image, but it is
[08:42] So we got that new image, but it is
[08:43] So we got that new image, but it is still not perfect. In that case, we can
[08:45] still not perfect. In that case, we can
[08:46] still not perfect. In that case, we can also try adjusting some settings from
[08:47] also try adjusting some settings from
[08:47] also try adjusting some settings from this node.
[08:49] this node.
[08:49] this node. Because if I adjust the crop, it will
[08:51] Because if I adjust the crop, it will
[08:51] Because if I adjust the crop, it will regenerate again and I want to do some
[08:53] regenerate again and I want to do some
[08:53] regenerate again and I want to do some tests faster since I am using a fixed
[08:55] tests faster since I am using a fixed
[08:55] tests faster since I am using a fixed seed.
[08:56] seed.
[08:56] seed. I will change color match to strong or
[08:58] I will change color match to strong or
[08:58] I will change color match to strong or subtle and run it again. It will try to
[09:01] subtle and run it again. It will try to
[09:01] subtle and run it again. It will try to match the colors better. It does not
[09:03] match the colors better. It does not
[09:03] match the colors better. It does not always work. It depends on the image,
[09:05] always work. It depends on the image,
[09:05] always work. It depends on the image, but you can see it improved the
[09:07] but you can see it improved the
[09:07] but you can see it improved the blending.
[09:08] blending.
[09:08] blending. And if I change it to off, that color
[09:11] And if I change it to off, that color
[09:11] And if I change it to off, that color difference becomes much stronger.
[09:13] difference becomes much stronger.
[09:13] difference becomes much stronger. You can also try increasing the softness
[09:15] You can also try increasing the softness
[09:15] You can also try increasing the softness value to blur that edge more, so it is
[09:18] value to blur that edge more, so it is
[09:18] value to blur that edge more, so it is less visible. Let me try a different
[09:20] less visible. Let me try a different
[09:20] less visible. Let me try a different image. I will use this pixel girl image
[09:23] image. I will use this pixel girl image
[09:23] image. I will use this pixel girl image and let's see what I can change.
[09:26] and let's see what I can change.
[09:26] and let's see what I can change. I open the mask editor and you can see
[09:28] I open the mask editor and you can see
[09:28] I open the mask editor and you can see it still has the old mask there. So let
[09:31] it still has the old mask there. So let
[09:31] it still has the old mask there. So let me clear it.
[09:32] me clear it.
[09:32] me clear it. You can use the mouse wheel to zoom in.
[09:34] You can use the mouse wheel to zoom in.
[09:34] You can use the mouse wheel to zoom in. And let's say I want to add a pearl
[09:36] And let's say I want to add a pearl
[09:36] And let's say I want to add a pearl necklace around the neck. So, I will
[09:38] necklace around the neck. So, I will
[09:38] necklace around the neck. So, I will select a bigger area to give the AI
[09:40] select a bigger area to give the AI
[09:40] select a bigger area to give the AI enough space to add it. Otherwise, if
[09:43] enough space to add it. Otherwise, if
[09:43] enough space to add it. Otherwise, if the mask is too small, it might try to
[09:45] the mask is too small, it might try to
[09:45] the mask is too small, it might try to add parts of the necklace outside the
[09:47] add parts of the necklace outside the
[09:47] add parts of the necklace outside the masked area.
[09:49] masked area.
[09:49] masked area. Then, I go to the prompt and add the
[09:50] Then, I go to the prompt and add the
[09:51] Then, I go to the prompt and add the necklace I want. And I run the workflow.
[09:54] necklace I want. And I run the workflow.
[09:54] necklace I want. And I run the workflow. You can see it has enough context to
[09:56] You can see it has enough context to
[09:56] You can see it has enough context to understand that there is a woman's neck
[09:57] understand that there is a woman's neck
[09:57] understand that there is a woman's neck there. If the crop or context area was
[10:00] there. If the crop or context area was
[10:00] there. If the crop or context area was too small, it might not figure out that
[10:02] too small, it might not figure out that
[10:02] too small, it might not figure out that it is a woman's neck.
[10:04] it is a woman's neck.
[10:04] it is a woman's neck. That is why I like to have a preview.
[10:06] That is why I like to have a preview.
[10:06] That is why I like to have a preview. Even though we can see the context in
[10:08] Even though we can see the context in
[10:08] Even though we can see the context in the mask editor, it is good to have it
[10:10] the mask editor, it is good to have it
[10:10] the mask editor, it is good to have it outside the node as well, so we can see
[10:12] outside the node as well, so we can see
[10:12] outside the node as well, so we can see exactly what is being sent to the AI.
[10:14] exactly what is being sent to the AI.
[10:15] exactly what is being sent to the AI. And we got the result. We have our
[10:17] And we got the result. We have our
[10:17] And we got the result. We have our necklace there.
[10:18] necklace there.
[10:18] necklace there. And as I said, depending on the AI
[10:20] And as I said, depending on the AI
[10:20] And as I said, depending on the AI model, sometimes there is a slight color
[10:23] model, sometimes there is a slight color
[10:23] model, sometimes there is a slight color change, and that can make the
[10:24] change, and that can make the
[10:24] change, and that can make the in-painting more visible. So, either try
[10:27] in-painting more visible. So, either try
[10:27] in-painting more visible. So, either try a new seed or play with the softness
[10:29] a new seed or play with the softness
[10:29] a new seed or play with the softness settings to make it blend better.
[10:31] settings to make it blend better.
[10:31] settings to make it blend better. For color match, it sometimes works, but
[10:34] For color match, it sometimes works, but
[10:34] For color match, it sometimes works, but it depends on the colors in the image.
[10:36] it depends on the colors in the image.
[10:36] it depends on the colors in the image. Sometimes, by increasing the softness, I
[10:39] Sometimes, by increasing the softness, I
[10:39] Sometimes, by increasing the softness, I can make that edge softer, so it blends
[10:41] can make that edge softer, so it blends
[10:41] can make that edge softer, so it blends better and becomes less obvious.
[10:44] better and becomes less obvious.
[10:44] better and becomes less obvious. If you set softness to minus one, it
[10:46] If you set softness to minus one, it
[10:46] If you set softness to minus one, it will use the softness setting from the
[10:48] will use the softness setting from the
[10:48] will use the softness setting from the crop node. Any other value will override
[10:50] crop node. Any other value will override
[10:50] crop node. Any other value will override the crop node value.
[10:52] the crop node value.
[10:52] the crop node value. So, I can go back to the mask editor,
[10:54] So, I can go back to the mask editor,
[10:54] So, I can go back to the mask editor, and we can see the edge is not very
[10:56] and we can see the edge is not very
[10:56] and we can see the edge is not very soft. I can use the slider to make it
[10:58] soft. I can use the slider to make it
[10:58] soft. I can use the slider to make it softer, so the color transition between
[11:00] softer, so the color transition between
[11:00] softer, so the color transition between the original image and the generated
[11:02] the original image and the generated
[11:02] the original image and the generated image is not so sudden.
[11:04] image is not so sudden.
[11:04] image is not so sudden. Then, I run it again, but that will run
[11:06] Then, I run it again, but that will run
[11:06] Then, I run it again, but that will run the entire workflow, not just the last
[11:08] the entire workflow, not just the last
[11:08] the entire workflow, not just the last part. And we got something different,
[11:11] part. And we got something different,
[11:11] part. And we got something different, but it blends better. So, always play
[11:13] but it blends better. So, always play
[11:13] but it blends better. So, always play with the settings.
[11:15] with the settings.
[11:15] with the settings. And then, from this compare node, you
[11:17] And then, from this compare node, you
[11:17] And then, from this compare node, you can also save the image to disk or save
[11:19] can also save the image to disk or save
[11:19] can also save the image to disk or save it to the output folder.
[11:21] it to the output folder.
[11:21] it to the output folder. You can use show one and show two to
[11:24] You can use show one and show two to
[11:24] You can use show one and show two to compare the images and decide which one
[11:26] compare the images and decide which one
[11:26] compare the images and decide which one you want to save.
[11:27] you want to save.
[11:27] you want to save. And now, let me show you how you can
[11:29] And now, let me show you how you can
[11:29] And now, let me show you how you can replace the background if you have a
[11:30] replace the background if you have a
[11:30] replace the background if you have a transparent PNG image.
[11:33] transparent PNG image.
[11:33] transparent PNG image. So, you can see this image has a
[11:34] So, you can see this image has a
[11:34] So, you can see this image has a transparent background, and I want to go
[11:37] transparent background, and I want to go
[11:37] transparent background, and I want to go to the mask editor, clear any mask I
[11:39] to the mask editor, clear any mask I
[11:39] to the mask editor, clear any mask I had, and save it.
[11:41] had, and save it.
[11:41] had, and save it. Now, I will use the mask that comes with
[11:43] Now, I will use the mask that comes with
[11:43] Now, I will use the mask that comes with this image, and the AI will use that
[11:45] this image, and the AI will use that
[11:45] this image, and the AI will use that mask instead. Then, I change the prompt
[11:48] mask instead. Then, I change the prompt
[11:48] mask instead. Then, I change the prompt and tell it how to replace the
[11:49] and tell it how to replace the
[11:49] and tell it how to replace the background and what to replace it with.
[11:52] background and what to replace it with.
[11:52] background and what to replace it with. So, there will be no crop this time
[11:54] So, there will be no crop this time
[11:54] So, there will be no crop this time because it takes the entire image to
[11:56] because it takes the entire image to
[11:56] because it takes the entire image to change the background.
[11:58] change the background.
[11:58] change the background. But, one thing to remember is that it
[11:59] But, one thing to remember is that it
[11:59] But, one thing to remember is that it will generate a smaller image than the
[12:01] will generate a smaller image than the
[12:01] will generate a smaller image than the original because it needs to go through
[12:03] original because it needs to go through
[12:03] original because it needs to go through the AI and cannot process images that
[12:05] the AI and cannot process images that
[12:05] the AI and cannot process images that are too large.
[12:07] are too large.
[12:07] are too large. So, the size of the image is set here.
[12:09] So, the size of the image is set here.
[12:09] So, the size of the image is set here. Now, it changes the background, and we
[12:11] Now, it changes the background, and we
[12:11] Now, it changes the background, and we can compare the before and after.
[12:14] can compare the before and after.
[12:14] can compare the before and after. So, it kept the character and replaced
[12:16] So, it kept the character and replaced
[12:16] So, it kept the character and replaced the background, and it made the edge
[12:18] the background, and it made the edge
[12:18] the background, and it made the edge softer depending on our crop settings.
[12:20] softer depending on our crop settings.
[12:20] softer depending on our crop settings. You can see it changed the edge a
[12:22] You can see it changed the edge a
[12:22] You can see it changed the edge a little, but that might actually be a
[12:23] little, but that might actually be a
[12:24] little, but that might actually be a good thing because we got that light on
[12:25] good thing because we got that light on
[12:25] good thing because we got that light on the hair, so it makes it blend better.
[12:28] the hair, so it makes it blend better.
[12:28] the hair, so it makes it blend better. If I change the softness to zero and
[12:30] If I change the softness to zero and
[12:30] If I change the softness to zero and generate again, you can see it has a
[12:32] generate again, you can see it has a
[12:32] generate again, you can see it has a harder and more pixelated edge with a
[12:35] harder and more pixelated edge with a
[12:35] harder and more pixelated edge with a much smaller blend area around the
[12:36] much smaller blend area around the
[12:37] much smaller blend area around the selection.
[12:38] selection.
[12:38] selection. So, from my tests, you can try a
[12:40] So, from my tests, you can try a
[12:40] So, from my tests, you can try a softness value of 16 pixels or more to
[12:44] softness value of 16 pixels or more to
[12:44] softness value of 16 pixels or more to get that little bit of blending, but it
[12:46] get that little bit of blending, but it
[12:46] get that little bit of blending, but it depends on your image.
[12:48] depends on your image.
[12:48] depends on your image. You can see that with a softness of 16,
[12:50] You can see that with a softness of 16,
[12:50] You can see that with a softness of 16, it blends a little better, so it looks
[12:52] it blends a little better, so it looks
[12:52] it blends a little better, so it looks more realistic.
[12:54] more realistic.
[12:54] more realistic. But, sometimes you do not have a PNG
[12:56] But, sometimes you do not have a PNG
[12:56] But, sometimes you do not have a PNG image with a transparent background, and
[12:58] image with a transparent background, and
[12:58] image with a transparent background, and you do not want to do all that masking
[13:00] you do not want to do all that masking
[13:00] you do not want to do all that masking around the main subject. So, let's say I
[13:03] around the main subject. So, let's say I
[13:03] around the main subject. So, let's say I use the same image with the background
[13:05] use the same image with the background
[13:05] use the same image with the background this time, and I want to replace the
[13:07] this time, and I want to replace the
[13:07] this time, and I want to replace the background.
[13:08] background.
[13:08] background. I can add the remove background Pixel
[13:10] I can add the remove background Pixel
[13:10] I can add the remove background Pixel Roma node. I explained in more depth
[13:12] Roma node. I explained in more depth
[13:12] Roma node. I explained in more depth what model this node needs in episode
[13:14] what model this node needs in episode
[13:14] what model this node needs in episode 18, so make sure you check that one.
[13:17] 18, so make sure you check that one.
[13:17] 18, so make sure you check that one. So, I will connect the image here
[13:19] So, I will connect the image here
[13:20] So, I will connect the image here and then connect that image to the
[13:21] and then connect that image to the
[13:21] and then connect that image to the inpaint crop Pixel Roma node.
[13:24] inpaint crop Pixel Roma node.
[13:24] inpaint crop Pixel Roma node. And here, you need to use the inverted
[13:26] And here, you need to use the inverted
[13:26] And here, you need to use the inverted mask option, not the mask option. So, it
[13:29] mask option, not the mask option. So, it
[13:29] mask option, not the mask option. So, it selects the background instead of the
[13:31] selects the background instead of the
[13:31] selects the background instead of the subject. Make sure there is no mask
[13:34] subject. Make sure there is no mask
[13:34] subject. Make sure there is no mask selected in the mask editor.
[13:36] selected in the mask editor.
[13:36] selected in the mask editor. Then, you run the workflow.
[13:38] Then, you run the workflow.
[13:38] Then, you run the workflow. It will remove the background, then use
[13:40] It will remove the background, then use
[13:40] It will remove the background, then use that mask together with the entire image
[13:42] that mask together with the entire image
[13:42] that mask together with the entire image at a size the AI can work with.
[13:45] at a size the AI can work with.
[13:45] at a size the AI can work with. And you can see we got a similar result
[13:47] And you can see we got a similar result
[13:47] And you can see we got a similar result to before when we used the mask from the
[13:49] to before when we used the mask from the
[13:49] to before when we used the mask from the actual transparent PNG image.
[13:52] actual transparent PNG image.
[13:52] actual transparent PNG image. Let's try something else. Instead of a
[13:55] Let's try something else. Instead of a
[13:55] Let's try something else. Instead of a beach, I will use a winter scene and run
[13:58] beach, I will use a winter scene and run
[13:58] beach, I will use a winter scene and run the workflow again. Now, if we look at
[14:00] the workflow again. Now, if we look at
[14:00] the workflow again. Now, if we look at the generation, you can see it
[14:02] the generation, you can see it
[14:02] the generation, you can see it regenerated the entire image.
[14:04] regenerated the entire image.
[14:04] regenerated the entire image. Then, when it is stitched together, we
[14:06] Then, when it is stitched together, we
[14:06] Then, when it is stitched together, we have our original image and the newly
[14:08] have our original image and the newly
[14:08] have our original image and the newly generated background with a soft edge
[14:11] generated background with a soft edge
[14:11] generated background with a soft edge that actually shows some snow around the
[14:13] that actually shows some snow around the
[14:13] that actually shows some snow around the edge.
[14:14] edge.
[14:14] edge. So, if that does not look good, you can
[14:16] So, if that does not look good, you can
[14:16] So, if that does not look good, you can make some adjustments.
[14:18] make some adjustments.
[14:18] make some adjustments. If I increase the softness, that edge
[14:20] If I increase the softness, that edge
[14:20] If I increase the softness, that edge becomes softer and larger, and it shows
[14:23] becomes softer and larger, and it shows
[14:23] becomes softer and larger, and it shows more of the snow around it. Since the
[14:25] more of the snow around it. Since the
[14:25] more of the snow around it. Since the seed is fixed, it is quite easy to make
[14:27] seed is fixed, it is quite easy to make
[14:27] seed is fixed, it is quite easy to make adjustments afterward. So, let's try an
[14:29] adjustments afterward. So, let's try an
[14:30] adjustments afterward. So, let's try an even higher softness value. Now, I have
[14:32] even higher softness value. Now, I have
[14:32] even higher softness value. Now, I have an even larger soft area around the
[14:34] an even larger soft area around the
[14:35] an even larger soft area around the edge. And if I set it to minus one, it
[14:37] edge. And if I set it to minus one, it
[14:37] edge. And if I set it to minus one, it takes the value from the crop node.
[14:40] takes the value from the crop node.
[14:40] takes the value from the crop node. If you have a perfect mask, you can try
[14:42] If you have a perfect mask, you can try
[14:42] If you have a perfect mask, you can try setting all the mask blur and softness
[14:44] setting all the mask blur and softness
[14:44] setting all the mask blur and softness values to zero. Then, there should not
[14:46] values to zero. Then, there should not
[14:46] values to zero. Then, there should not be any blending edge, and it will use
[14:49] be any blending edge, and it will use
[14:49] be any blending edge, and it will use the actual mask from the image.
[14:51] the actual mask from the image.
[14:51] the actual mask from the image. So, it depends on how good your mask is
[14:53] So, it depends on how good your mask is
[14:53] So, it depends on how good your mask is and on the subject itself.
[14:55] and on the subject itself.
[14:55] and on the subject itself. If the edge is too hard, you can
[14:57] If the edge is too hard, you can
[14:57] If the edge is too hard, you can increase the softness a little so it
[14:59] increase the softness a little so it
[14:59] increase the softness a little so it blends better.
[15:03] Also, do not forget that all Pixelorama
[15:06] Also, do not forget that all Pixelorama
[15:06] Also, do not forget that all Pixelorama nodes now have this little orange help
[15:08] nodes now have this little orange help
[15:08] nodes now have this little orange help button when the node is selected. You
[15:10] button when the node is selected. You
[15:10] button when the node is selected. You can click it to learn more about the
[15:11] can click it to learn more about the
[15:11] can click it to learn more about the node and how it works.
[15:13] node and how it works.
[15:13] node and how it works. So, make sure you check the other nodes
[15:15] So, make sure you check the other nodes
[15:15] So, make sure you check the other nodes I created and see what information is
[15:18] I created and see what information is
[15:18] I created and see what information is available there. You might find some
[15:19] available there. You might find some
[15:19] available there. You might find some useful features you did not know about.
[15:22] useful features you did not know about.
[15:22] useful features you did not know about. And that is all for inpainting. It is
[15:24] And that is all for inpainting. It is
[15:24] And that is all for inpainting. It is time to move on to the second node that
[15:26] time to move on to the second node that
[15:26] time to move on to the second node that you asked me to create called load
[15:28] you asked me to create called load
[15:28] you asked me to create called load images from folder.
[15:30] images from folder.
[15:30] images from folder. So, let's start simple. Instead of a
[15:32] So, let's start simple. Instead of a
[15:32] So, let's start simple. Instead of a load image node, you use this load
[15:35] load image node, you use this load
[15:35] load image node, you use this load images from folder node when you want to
[15:37] images from folder node when you want to
[15:37] images from folder node when you want to run multiple images through a workflow.
[15:40] run multiple images through a workflow.
[15:40] run multiple images through a workflow. In this case, to show an example,
[15:43] In this case, to show an example,
[15:43] In this case, to show an example, I selected an option to crop all images
[15:45] I selected an option to crop all images
[15:45] I selected an option to crop all images to square images at a certain size.
[15:48] to square images at a certain size.
[15:48] to square images at a certain size. And I have this preview node to see what
[15:50] And I have this preview node to see what
[15:50] And I have this preview node to see what I got.
[15:51] I got.
[15:51] I got. Click on the browse button and it should
[15:53] Click on the browse button and it should
[15:53] Click on the browse button and it should let you navigate to a folder. For
[15:55] let you navigate to a folder. For
[15:55] let you navigate to a folder. For example, I put one on the desktop for
[15:57] example, I put one on the desktop for
[15:57] example, I put one on the desktop for easy access, like this test folder.
[16:00] easy access, like this test folder.
[16:00] easy access, like this test folder. And now it picked up that path. You can
[16:02] And now it picked up that path. You can
[16:02] And now it picked up that path. You can also paste that path directly into this
[16:05] also paste that path directly into this
[16:05] also paste that path directly into this field if that is faster for you.
[16:07] field if that is faster for you.
[16:07] field if that is faster for you. Then you click on the pick images
[16:08] Then you click on the pick images
[16:08] Then you click on the pick images button.
[16:09] button.
[16:09] button. Here, none are selected yet. So, let me
[16:13] Here, none are selected yet. So, let me
[16:13] Here, none are selected yet. So, let me select some that I know are portrait
[16:14] select some that I know are portrait
[16:14] select some that I know are portrait images and not square. So, we can see if
[16:17] images and not square. So, we can see if
[16:17] images and not square. So, we can see if it makes them square as I requested. You
[16:20] it makes them square as I requested. You
[16:20] it makes them square as I requested. You can include subfolders or sort the
[16:22] can include subfolders or sort the
[16:22] can include subfolders or sort the images. And when you are ready, click
[16:25] images. And when you are ready, click
[16:25] images. And when you are ready, click done.
[16:26] done.
[16:26] done. You can see now this node has a
[16:28] You can see now this node has a
[16:28] You can see now this node has a different output that looks like a grid.
[16:30] different output that looks like a grid.
[16:30] different output that looks like a grid. So, I can connect the image output and
[16:32] So, I can connect the image output and
[16:32] So, I can connect the image output and also the file name output if I want to
[16:34] also the file name output if I want to
[16:34] also the file name output if I want to keep a similar file name after
[16:36] keep a similar file name after
[16:36] keep a similar file name after processing.
[16:37] processing.
[16:38] processing. And I connect it to the save node. When
[16:40] And I connect it to the save node. When
[16:40] And I connect it to the save node. When I run it, the workflow will run three
[16:42] I run it, the workflow will run three
[16:42] I run it, the workflow will run three times because we selected three images,
[16:45] times because we selected three images,
[16:45] times because we selected three images, as you can see here.
[16:46] as you can see here.
[16:46] as you can see here. And the result is three images cropped
[16:48] And the result is three images cropped
[16:48] And the result is three images cropped to the size I asked for.
[16:50] to the size I asked for.
[16:51] to the size I asked for. And between the load images from folder
[16:53] And between the load images from folder
[16:53] And between the load images from folder node and the save node, you can put any
[16:55] node and the save node, you can put any
[16:55] node and the save node, you can put any workflow you want from cropping to
[16:58] workflow you want from cropping to
[16:58] workflow you want from cropping to editing to changing things to upscaling,
[17:02] editing to changing things to upscaling,
[17:02] editing to changing things to upscaling, basically anything you need to do to
[17:03] basically anything you need to do to
[17:03] basically anything you need to do to multiple images.
[17:05] multiple images.
[17:05] multiple images. So, let's say I add an image invert
[17:07] So, let's say I add an image invert
[17:07] So, let's say I add an image invert color node and connect it here.
[17:10] color node and connect it here.
[17:10] color node and connect it here. When I run it, it will process all those
[17:12] When I run it, it will process all those
[17:12] When I run it, it will process all those images with that change.
[17:14] images with that change.
[17:14] images with that change. Pretty cool, right?
[17:16] Pretty cool, right?
[17:16] Pretty cool, right? And here you have more options you can
[17:17] And here you have more options you can
[17:17] And here you have more options you can set, like resizing to a certain
[17:20] set, like resizing to a certain
[17:20] set, like resizing to a certain megapixel value or constraining to a
[17:22] megapixel value or constraining to a
[17:22] megapixel value or constraining to a certain longest side.
[17:24] certain longest side.
[17:24] certain longest side. So, if I want a maximum of 512 pixels on
[17:27] So, if I want a maximum of 512 pixels on
[17:27] So, if I want a maximum of 512 pixels on the longest side, I can run the workflow
[17:29] the longest side, I can run the workflow
[17:29] the longest side, I can run the workflow with that setting.
[17:30] with that setting.
[17:30] with that setting. Now, you can see the images were first
[17:32] Now, you can see the images were first
[17:32] Now, you can see the images were first scaled down and then had their colors
[17:34] scaled down and then had their colors
[17:34] scaled down and then had their colors inverted. So, now I have all those
[17:36] inverted. So, now I have all those
[17:36] inverted. So, now I have all those images the way I want it.
[17:38] images the way I want it.
[17:38] images the way I want it. But, you can also set those options to
[17:40] But, you can also set those options to
[17:40] But, you can also set those options to off and add more nodes to do whatever
[17:42] off and add more nodes to do whatever
[17:42] off and add more nodes to do whatever changes you want. When it is off, it
[17:45] changes you want. When it is off, it
[17:45] changes you want. When it is off, it uses the original image size.
[17:47] uses the original image size.
[17:47] uses the original image size. But, let me show you a more complex
[17:49] But, let me show you a more complex
[17:49] But, let me show you a more complex workflow, like this one that uses Flux
[17:52] workflow, like this one that uses Flux
[17:52] workflow, like this one that uses Flux Klein.
[17:53] Klein.
[17:53] Klein. So, instead of a load image node, I have
[17:55] So, instead of a load image node, I have
[17:55] So, instead of a load image node, I have this load images from folder node. That
[17:58] this load images from folder node. That
[17:58] this load images from folder node. That is connected to the VAE encode. So,
[18:01] is connected to the VAE encode. So,
[18:01] is connected to the VAE encode. So, basically it is a normal workflow. Just
[18:03] basically it is a normal workflow. Just
[18:03] basically it is a normal workflow. Just without the load image node that loads a
[18:05] without the load image node that loads a
[18:05] without the load image node that loads a single image.
[18:06] single image.
[18:06] single image. And to keep the images from becoming too
[18:08] And to keep the images from becoming too
[18:08] And to keep the images from becoming too large, I set a maximum megapixel value
[18:11] large, I set a maximum megapixel value
[18:11] large, I set a maximum megapixel value here. So, they are not too large for the
[18:13] here. So, they are not too large for the
[18:13] here. So, they are not too large for the AI model.
[18:14] AI model.
[18:15] AI model. Then, I also added width and height, so
[18:16] Then, I also added width and height, so
[18:16] Then, I also added width and height, so it keeps the original aspect ratio and
[18:19] it keeps the original aspect ratio and
[18:19] it keeps the original aspect ratio and connected those to the empty latent.
[18:21] connected those to the empty latent.
[18:21] connected those to the empty latent. But, if you want all generations to be a
[18:23] But, if you want all generations to be a
[18:23] But, if you want all generations to be a certain size, you can disconnect that
[18:25] certain size, you can disconnect that
[18:25] certain size, you can disconnect that and get all images generated at the same
[18:28] and get all images generated at the same
[18:28] and get all images generated at the same size. And I also connected the file name
[18:31] size. And I also connected the file name
[18:31] size. And I also connected the file name output, so the new generations keep the
[18:33] output, so the new generations keep the
[18:33] output, so the new generations keep the original file name in their names.
[18:35] original file name in their names.
[18:35] original file name in their names. So, let me browse for a folder and I
[18:37] So, let me browse for a folder and I
[18:37] So, let me browse for a folder and I will use this test folder.
[18:40] will use this test folder.
[18:40] will use this test folder. Then, I pick some images. Let's say I
[18:43] Then, I pick some images. Let's say I
[18:43] Then, I pick some images. Let's say I pick these four images.
[18:45] pick these four images.
[18:45] pick these four images. You can see it says four images selected
[18:47] You can see it says four images selected
[18:47] You can see it says four images selected here. Then, I run the workflow and you
[18:49] here. Then, I run the workflow and you
[18:49] here. Then, I run the workflow and you can see it runs once, then again for the
[18:51] can see it runs once, then again for the
[18:51] can see it runs once, then again for the second image and does the same until it
[18:54] second image and does the same until it
[18:54] second image and does the same until it finishes all the images I selected. So,
[18:56] finishes all the images I selected. So,
[18:57] finishes all the images I selected. So, there is no more counting and figuring
[18:58] there is no more counting and figuring
[18:58] there is no more counting and figuring out how many times you need to run it.
[19:01] out how many times you need to run it.
[19:01] out how many times you need to run it. You can see the batch is set to one and
[19:03] You can see the batch is set to one and
[19:03] You can see the batch is set to one and here the number of runs is also one. The
[19:06] here the number of runs is also one. The
[19:06] here the number of runs is also one. The node knows what to do and how many times
[19:08] node knows what to do and how many times
[19:08] node knows what to do and how many times to do it and you can cancel it from
[19:10] to do it and you can cancel it from
[19:10] to do it and you can cancel it from here.
[19:11] here.
[19:11] here. And we got our four edits. It replaced
[19:14] And we got our four edits. It replaced
[19:14] And we got our four edits. It replaced the background with a winter scene for
[19:16] the background with a winter scene for
[19:16] the background with a winter scene for all four images, and we got one
[19:18] all four images, and we got one
[19:18] all four images, and we got one megapixel generations.
[19:20] megapixel generations.
[19:20] megapixel generations. Let me go and change the winter scene to
[19:22] Let me go and change the winter scene to
[19:22] Let me go and change the winter scene to a summer scene.
[19:24] a summer scene.
[19:24] a summer scene. And now when I run it, I get all those
[19:26] And now when I run it, I get all those
[19:26] And now when I run it, I get all those subjects on a summer background.
[19:28] subjects on a summer background.
[19:28] subjects on a summer background. So, I think it is quite a useful node
[19:30] So, I think it is quite a useful node
[19:30] So, I think it is quite a useful node and easy to use.
[19:31] and easy to use.
[19:31] and easy to use. And in the output folder, you can find
[19:34] And in the output folder, you can find
[19:34] And in the output folder, you can find all those generations.
[19:35] all those generations.
[19:35] all those generations. So, you can let it run, take a break,
[19:38] So, you can let it run, take a break,
[19:38] So, you can let it run, take a break, and when you come back, you have a bunch
[19:40] and when you come back, you have a bunch
[19:40] and when you come back, you have a bunch of edited images. You can also prompt it
[19:43] of edited images. You can also prompt it
[19:43] of edited images. You can also prompt it to change all the subjects into a cat,
[19:45] to change all the subjects into a cat,
[19:45] to change all the subjects into a cat, and it replaced all the subjects with a
[19:47] and it replaced all the subjects with a
[19:47] and it replaced all the subjects with a cat while keeping the same style.
[19:49] cat while keeping the same style.
[19:50] cat while keeping the same style. Pretty awesome, right?
[19:51] Pretty awesome, right?
[19:51] Pretty awesome, right? >> That is all for today. Thank you,
[19:54] >> That is all for today. Thank you,
[19:54] >> That is all for today. Thank you, legends, [singing] and everyone who
[19:57] legends, [singing] and everyone who
[19:57] legends, [singing] and everyone who subscribed to the membership.
[20:01] subscribed to the membership.
[20:01] subscribed to the membership. >> [music]
[20:02] >> [music]
[20:02] >> [music] >> I hope you enjoyed today's video and the
[20:05] >> I hope you enjoyed today's video and the
[20:05] >> I hope you enjoyed today's video and the new nodes. [music]
[20:07] new nodes. [music]
[20:07] new nodes. [music] Leave a like and a comment to help with
[20:09] Leave a like and a comment to help with
[20:09] Leave a like and a comment to help with the YouTube algorithm. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-cwskii_k` — delete when done._
