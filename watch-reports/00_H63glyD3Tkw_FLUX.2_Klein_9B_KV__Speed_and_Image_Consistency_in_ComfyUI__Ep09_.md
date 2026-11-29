[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-_i04ch75
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=H63glyD3Tkw
- **Title:** FLUX.2 Klein 9B KV: Speed and Image Consistency in ComfyUI (Ep09)
- **Uploader:** pixaroma
- **Duration:** 23:42 (1422.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1292 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Today, I'm testing again the Flux 2
[00:02] Today, I'm testing again the Flux 2
[00:02] Today, I'm testing again the Flux 2 Klein, but a faster, optimized version
[00:05] Klein, but a faster, optimized version
[00:05] Klein, but a faster, optimized version that uses KV caching to speed up
[00:07] that uses KV caching to speed up
[00:07] that uses KV caching to speed up reference-based image editing.
[00:09] reference-based image editing.
[00:09] reference-based image editing. We talked in episode 4 about the 9B
[00:12] We talked in episode 4 about the 9B
[00:12] We talked in episode 4 about the 9B version, but this one has KV in the
[00:14] version, but this one has KV in the
[00:14] version, but this one has KV in the name. So, what actually changes with the
[00:16] name. So, what actually changes with the
[00:16] name. So, what actually changes with the KV version? It is not really about
[00:18] KV version? It is not really about
[00:18] KV version? It is not really about making the model smarter overall. It is
[00:20] making the model smarter overall. It is
[00:20] making the model smarter overall. It is more about efficiency. Instead of
[00:23] more about efficiency. Instead of
[00:23] more about efficiency. Instead of reprocessing the same reference images
[00:25] reprocessing the same reference images
[00:25] reprocessing the same reference images at every step, the KV model processes
[00:28] at every step, the KV model processes
[00:28] at every step, the KV model processes them once, caches that information, and
[00:31] them once, caches that information, and
[00:31] them once, caches that information, and reuses it. That is why KV mainly
[00:33] reuses it. That is why KV mainly
[00:33] reuses it. That is why KV mainly improves reference-based editing speed,
[00:36] improves reference-based editing speed,
[00:36] improves reference-based editing speed, especially when you are working with one
[00:38] especially when you are working with one
[00:38] especially when you are working with one or more reference images. You will need
[00:41] or more reference images. You will need
[00:41] or more reference images. You will need to update your ComfyUI. If you have easy
[00:43] to update your ComfyUI. If you have easy
[00:43] to update your ComfyUI. If you have easy installer, use this bat file, or if you
[00:46] installer, use this bat file, or if you
[00:46] installer, use this bat file, or if you did not update in a while, you can
[00:48] did not update in a while, you can
[00:48] did not update in a while, you can update ComfyUI and the nodes as well.
[00:51] update ComfyUI and the nodes as well.
[00:51] update ComfyUI and the nodes as well. Then update easy installer using this
[00:53] Then update easy installer using this
[00:53] Then update easy installer using this bat file. After that, you get the
[00:55] bat file. After that, you get the
[00:55] bat file. After that, you get the workflows from Discord or GitHub for
[00:57] workflows from Discord or GitHub for
[00:57] workflows from Discord or GitHub for free, and go to the user folder, then
[01:00] free, and go to the user folder, then
[01:00] free, and go to the user folder, then default, then workflows. Extract the
[01:03] default, then workflows. Extract the
[01:03] default, then workflows. Extract the archive, and you should have a folder
[01:05] archive, and you should have a folder
[01:05] archive, and you should have a folder like this for episode 9, and inside it
[01:08] like this for episode 9, and inside it
[01:08] like this for episode 9, and inside it you have all the workflows. Then you
[01:10] you have all the workflows. Then you
[01:10] you have all the workflows. Then you start ComfyUI. I usually start with Sage
[01:13] start ComfyUI. I usually start with Sage
[01:13] start ComfyUI. I usually start with Sage attention to speed things up.
[01:15] attention to speed things up.
[01:15] attention to speed things up. With this new update, if you
[01:17] With this new update, if you
[01:17] With this new update, if you double-click on the canvas, the way you
[01:19] double-click on the canvas, the way you
[01:19] double-click on the canvas, the way you add nodes has changed a little. You can
[01:22] add nodes has changed a little. You can
[01:22] add nodes has changed a little. You can see more info about the nodes, and then
[01:24] see more info about the nodes, and then
[01:24] see more info about the nodes, and then you have more categories on the left.
[01:26] you have more categories on the left.
[01:26] you have more categories on the left. So, I can select ComfyUI and see only
[01:29] So, I can select ComfyUI and see only
[01:29] So, I can select ComfyUI and see only the nodes that come with ComfyUI by
[01:31] the nodes that come with ComfyUI by
[01:31] the nodes that come with ComfyUI by default, or if you choose partner nodes,
[01:34] default, or if you choose partner nodes,
[01:34] default, or if you choose partner nodes, it shows those API nodes like Flux,
[01:36] it shows those API nodes like Flux,
[01:36] it shows those API nodes like Flux, Context, Nano Banana, and so on. So,
[01:40] Context, Nano Banana, and so on. So,
[01:40] Context, Nano Banana, and so on. So, play around with it a little to learn
[01:41] play around with it a little to learn
[01:41] play around with it a little to learn how things are arranged.
[01:43] how things are arranged.
[01:43] how things are arranged. You also have a way to sort by input.
[01:46] You also have a way to sort by input.
[01:46] You also have a way to sort by input. For example, let's say you have a node
[01:49] For example, let's say you have a node
[01:49] For example, let's say you have a node that has an image output. You will look
[01:51] that has an image output. You will look
[01:51] that has an image output. You will look for a node that has an image input, so
[01:53] for a node that has an image input, so
[01:53] for a node that has an image input, so you are able to connect it. So, now it
[01:56] you are able to connect it. So, now it
[01:56] you are able to connect it. So, now it shows only the nodes with an image
[01:57] shows only the nodes with an image
[01:57] shows only the nodes with an image input. If you click on X, you can remove
[02:01] input. If you click on X, you can remove
[02:01] input. If you click on X, you can remove that filter. And let's say we need a
[02:03] that filter. And let's say we need a
[02:03] that filter. And let's say we need a node that has an image output. Now, all
[02:05] node that has an image output. Now, all
[02:05] node that has an image output. Now, all of them are sorted to show only those
[02:07] of them are sorted to show only those
[02:07] of them are sorted to show only those nodes.
[02:08] nodes.
[02:08] nodes. Let's go to workflows. And if the
[02:10] Let's go to workflows. And if the
[02:10] Let's go to workflows. And if the workflows do not appear, you can use the
[02:13] workflows do not appear, you can use the
[02:13] workflows do not appear, you can use the refresh button.
[02:14] refresh button.
[02:14] refresh button. Then you have the workflows here.
[02:16] Then you have the workflows here.
[02:16] Then you have the workflows here. Let's start with the first workflow.
[02:18] Let's start with the first workflow.
[02:18] Let's start with the first workflow. There is also this new icon that says
[02:21] There is also this new icon that says
[02:21] There is also this new icon that says enter app mode. So, if you open a
[02:24] enter app mode. So, if you open a
[02:24] enter app mode. So, if you open a workflow and it looks like this, you
[02:26] workflow and it looks like this, you
[02:26] workflow and it looks like this, you will know it is in this mode. I will
[02:28] will know it is in this mode. I will
[02:28] will know it is in this mode. I will play more with it maybe when it is out
[02:31] play more with it maybe when it is out
[02:31] play more with it maybe when it is out of beta.
[02:32] of beta.
[02:32] of beta. Basically, it lets you make the workflow
[02:34] Basically, it lets you make the workflow
[02:34] Basically, it lets you make the workflow look like an app with fields instead of
[02:36] look like an app with fields instead of
[02:36] look like an app with fields instead of nodes.
[02:37] nodes.
[02:38] nodes. You can go back to workflow using this
[02:39] You can go back to workflow using this
[02:39] You can go back to workflow using this button or using this button from here.
[02:42] button or using this button from here.
[02:42] button or using this button from here. So, let's begin with the first workflow.
[02:45] So, let's begin with the first workflow.
[02:45] So, let's begin with the first workflow. We had a very similar workflow in
[02:46] We had a very similar workflow in
[02:46] We had a very similar workflow in episode four. So, let's see what is
[02:49] episode four. So, let's see what is
[02:49] episode four. So, let's see what is different. As always, check the Pixai
[02:51] different. As always, check the Pixai
[02:51] different. As always, check the Pixai Roma node on the left and download and
[02:53] Roma node on the left and download and
[02:53] Roma node on the left and download and install the models.
[02:55] install the models.
[02:55] install the models. This uses a KV model. It is around 9 GB,
[02:58] This uses a KV model. It is around 9 GB,
[02:58] This uses a KV model. It is around 9 GB, so make sure you download it from here
[03:00] so make sure you download it from here
[03:00] so make sure you download it from here and you save it in the diffusion folder
[03:02] and you save it in the diffusion folder
[03:02] and you save it in the diffusion folder inside the flux two folder. You do the
[03:04] inside the flux two folder. You do the
[03:05] inside the flux two folder. You do the same for clip and VAE.
[03:07] same for clip and VAE.
[03:07] same for clip and VAE. Then you press the R key to refresh node
[03:10] Then you press the R key to refresh node
[03:10] Then you press the R key to refresh node definitions, so you can see the models.
[03:12] definitions, so you can see the models.
[03:12] definitions, so you can see the models. Then you just load the models in these
[03:14] Then you just load the models in these
[03:14] Then you just load the models in these nodes. But if you have the same model
[03:16] nodes. But if you have the same model
[03:16] nodes. But if you have the same model and the same folder structure, it should
[03:19] and the same folder structure, it should
[03:19] and the same folder structure, it should already be selected. So, we load an
[03:21] already be selected. So, we load an
[03:21] already be selected. So, we load an image like I have here, this bunny. Let
[03:24] image like I have here, this bunny. Let
[03:24] image like I have here, this bunny. Let me run the workflow so you can see.
[03:27] me run the workflow so you can see.
[03:27] me run the workflow so you can see. I put in the prompt that I want to
[03:28] I put in the prompt that I want to
[03:28] I put in the prompt that I want to replace the background of this bunny
[03:30] replace the background of this bunny
[03:30] replace the background of this bunny with a snowy forest trail, and we got
[03:32] with a snowy forest trail, and we got
[03:32] with a snowy forest trail, and we got something like this. You can compare
[03:34] something like this. You can compare
[03:34] something like this. You can compare before and after, and it did a really
[03:36] before and after, and it did a really
[03:36] before and after, and it did a really nice job for this one.
[03:38] nice job for this one.
[03:38] nice job for this one. It is not always perfect, but generate
[03:41] It is not always perfect, but generate
[03:41] It is not always perfect, but generate multiple times until you get one that
[03:43] multiple times until you get one that
[03:43] multiple times until you get one that looks good.
[03:45] looks good.
[03:45] looks good. So, let's say we replace the prompt.
[03:47] So, let's say we replace the prompt.
[03:47] So, let's say we replace the prompt. Maybe I want to replace the bunny with a
[03:49] Maybe I want to replace the bunny with a
[03:49] Maybe I want to replace the bunny with a panda.
[03:50] panda.
[03:50] panda. Now, I got a panda, and if I run it
[03:52] Now, I got a panda, and if I run it
[03:52] Now, I got a panda, and if I run it again, you can see I do not even finish
[03:54] again, you can see I do not even finish
[03:54] again, you can see I do not even finish speaking, and at the end we get a new
[03:56] speaking, and at the end we get a new
[03:56] speaking, and at the end we get a new version. So, it is quite fast, even
[03:59] version. So, it is quite fast, even
[03:59] version. So, it is quite fast, even faster than it was before.
[04:01] faster than it was before.
[04:01] faster than it was before. So, let me check how fast it is. If we
[04:03] So, let me check how fast it is. If we
[04:03] So, let me check how fast it is. If we go to the console, you can see it takes
[04:06] go to the console, you can see it takes
[04:06] go to the console, you can see it takes around 3 seconds on my RTX 4090. I wish
[04:10] around 3 seconds on my RTX 4090. I wish
[04:10] around 3 seconds on my RTX 4090. I wish all models would generate that fast. So,
[04:12] all models would generate that fast. So,
[04:12] all models would generate that fast. So, besides the model, there's also this
[04:14] besides the model, there's also this
[04:14] besides the model, there's also this node that was added, and if you see it
[04:16] node that was added, and if you see it
[04:16] node that was added, and if you see it in red, that means your ComfyUI was not
[04:19] in red, that means your ComfyUI was not
[04:19] in red, that means your ComfyUI was not updated. So, just after the model is
[04:21] updated. So, just after the model is
[04:21] updated. So, just after the model is loaded, you connect that node, and that
[04:24] loaded, you connect that node, and that
[04:24] loaded, you connect that node, and that node is connected to K Sampler. So, it
[04:27] node is connected to K Sampler. So, it
[04:27] node is connected to K Sampler. So, it is that simple.
[04:28] is that simple.
[04:28] is that simple. After the image is loaded, there is this
[04:30] After the image is loaded, there is this
[04:30] After the image is loaded, there is this node that makes the image around 1
[04:32] node that makes the image around 1
[04:32] node that makes the image around 1 megapixel. Sometimes it can handle a
[04:34] megapixel. Sometimes it can handle a
[04:34] megapixel. Sometimes it can handle a little bigger, like 1.5 megapixels. So,
[04:38] little bigger, like 1.5 megapixels. So,
[04:38] little bigger, like 1.5 megapixels. So, play around with it. Then, I used this
[04:41] play around with it. Then, I used this
[04:41] play around with it. Then, I used this get image size node to get the actual
[04:44] get image size node to get the actual
[04:44] get image size node to get the actual size, and that is connected to this
[04:46] size, and that is connected to this
[04:46] size, and that is connected to this empty latent. So, if you do not want the
[04:48] empty latent. So, if you do not want the
[04:48] empty latent. So, if you do not want the image to keep the same ratio as your
[04:50] image to keep the same ratio as your
[04:50] image to keep the same ratio as your original image, you can delete this
[04:52] original image, you can delete this
[04:52] original image, you can delete this node, and then here you can add the
[04:54] node, and then here you can add the
[04:55] node, and then here you can add the width and height you want. But, to make
[04:57] width and height you want. But, to make
[04:57] width and height you want. But, to make that easier, I did the second workflow.
[04:59] that easier, I did the second workflow.
[04:59] that easier, I did the second workflow. So, if I go to workflows again and open
[05:01] So, if I go to workflows again and open
[05:01] So, if I go to workflows again and open this one that has custom ratio in the
[05:03] this one that has custom ratio in the
[05:03] this one that has custom ratio in the name, you will see that it does not take
[05:06] name, you will see that it does not take
[05:06] name, you will see that it does not take the size of the reference image anymore.
[05:09] the size of the reference image anymore.
[05:09] the size of the reference image anymore. And instead, we have this resolution
[05:10] And instead, we have this resolution
[05:10] And instead, we have this resolution selector node that we have now in
[05:12] selector node that we have now in
[05:12] selector node that we have now in ComfyUI. So, we do not need custom nodes
[05:15] ComfyUI. So, we do not need custom nodes
[05:15] ComfyUI. So, we do not need custom nodes for that anymore.
[05:17] for that anymore.
[05:17] for that anymore. You can easily add it now from ComfyUI
[05:19] You can easily add it now from ComfyUI
[05:19] You can easily add it now from ComfyUI nodes. So, it is quite a useful node to
[05:21] nodes. So, it is quite a useful node to
[05:21] nodes. So, it is quite a useful node to have.
[05:22] have.
[05:22] have. I connected that node to the empty
[05:24] I connected that node to the empty
[05:24] I connected that node to the empty latent node. Now, I can just select the
[05:27] latent node. Now, I can just select the
[05:27] latent node. Now, I can just select the custom ratio I want and the megapixel
[05:29] custom ratio I want and the megapixel
[05:29] custom ratio I want and the megapixel size, and when I generate, I get a new
[05:32] size, and when I generate, I get a new
[05:32] size, and when I generate, I get a new image in that ratio, which is quite nice
[05:34] image in that ratio, which is quite nice
[05:34] image in that ratio, which is quite nice because you can get any ratio you want.
[05:37] because you can get any ratio you want.
[05:37] because you can get any ratio you want. Let's try an ultra-wide one to see if it
[05:39] Let's try an ultra-wide one to see if it
[05:39] Let's try an ultra-wide one to see if it can do it. We got a nice wide image. It
[05:41] can do it. We got a nice wide image. It
[05:41] can do it. We got a nice wide image. It looks pretty good.
[05:44] looks pretty good.
[05:44] looks pretty good. If I add a 1.5 megapixel value and run
[05:46] If I add a 1.5 megapixel value and run
[05:47] If I add a 1.5 megapixel value and run again, I can get a bigger image.
[05:49] again, I can get a bigger image.
[05:49] again, I can get a bigger image. So, for the speed we get, it is worth a
[05:51] So, for the speed we get, it is worth a
[05:51] So, for the speed we get, it is worth a try. Even if it is not as good as Nano
[05:54] try. Even if it is not as good as Nano
[05:54] try. Even if it is not as good as Nano Banana 2, maybe. But, we work with what
[05:56] Banana 2, maybe. But, we work with what
[05:56] Banana 2, maybe. But, we work with what we have. Let's try one more ratio, like
[05:59] we have. Let's try one more ratio, like
[05:59] we have. Let's try one more ratio, like 4:3, maybe. And it works just fine.
[06:02] 4:3, maybe. And it works just fine.
[06:02] 4:3, maybe. And it works just fine. But, sometimes you have an image and you
[06:04] But, sometimes you have an image and you
[06:04] But, sometimes you have an image and you do not want to regenerate the entire
[06:06] do not want to regenerate the entire
[06:06] do not want to regenerate the entire image, only a portion of it. For that,
[06:08] image, only a portion of it. For that,
[06:08] image, only a portion of it. For that, we have this inpaint workflow. So, I
[06:11] we have this inpaint workflow. So, I
[06:11] we have this inpaint workflow. So, I loaded this portrait here.
[06:13] loaded this portrait here.
[06:13] loaded this portrait here. To prepare it for inpainting, we need to
[06:15] To prepare it for inpainting, we need to
[06:15] To prepare it for inpainting, we need to right-click on the image and open it in
[06:17] right-click on the image and open it in
[06:17] right-click on the image and open it in mask editor. Then, from here, we can
[06:19] mask editor. Then, from here, we can
[06:19] mask editor. Then, from here, we can select the brush size.
[06:21] select the brush size.
[06:21] select the brush size. You can see by default it is on mask
[06:23] You can see by default it is on mask
[06:23] You can see by default it is on mask mode. So, let's mask an area around the
[06:25] mode. So, let's mask an area around the
[06:25] mode. So, let's mask an area around the neck, since I want to add a necklace.
[06:28] neck, since I want to add a necklace.
[06:28] neck, since I want to add a necklace. I make the mask a little bigger than I
[06:29] I make the mask a little bigger than I
[06:29] I make the mask a little bigger than I want my object to be, so it has space to
[06:32] want my object to be, so it has space to
[06:32] want my object to be, so it has space to put the necklace there. And then, you
[06:34] put the necklace there. And then, you
[06:34] put the necklace there. And then, you click save to save that mask. So, now
[06:36] click save to save that mask. So, now
[06:37] click save to save that mask. So, now you can see my image has a hole in it,
[06:39] you can see my image has a hole in it,
[06:39] you can see my image has a hole in it, and the AI will generate an image behind
[06:41] and the AI will generate an image behind
[06:41] and the AI will generate an image behind it, so we can see it through that hole.
[06:43] it, so we can see it through that hole.
[06:43] it, so we can see it through that hole. So, we do not touch the original image,
[06:45] So, we do not touch the original image,
[06:45] So, we do not touch the original image, only that masked part. We have this node
[06:48] only that masked part. We have this node
[06:48] only that masked part. We have this node that gets an image in this size, a
[06:50] that gets an image in this size, a
[06:50] that gets an image in this size, a little bigger than the mask, so it
[06:52] little bigger than the mask, so it
[06:52] little bigger than the mask, so it understands what is there.
[06:54] understands what is there.
[06:54] understands what is there. It is using this extend factor to make
[06:56] It is using this extend factor to make
[06:56] It is using this extend factor to make the mask bigger. So, now we can see the
[06:58] the mask bigger. So, now we can see the
[06:58] the mask bigger. So, now we can see the neck and the blouse. So, it should be
[07:00] neck and the blouse. So, it should be
[07:00] neck and the blouse. So, it should be enough to understand what it is about.
[07:03] enough to understand what it is about.
[07:03] enough to understand what it is about. If you make the extend factor bigger, it
[07:05] If you make the extend factor bigger, it
[07:05] If you make the extend factor bigger, it will include more context. Then, for the
[07:08] will include more context. Then, for the
[07:08] will include more context. Then, for the prompt, I added instructions to add a
[07:10] prompt, I added instructions to add a
[07:10] prompt, I added instructions to add a pearl necklace,
[07:11] pearl necklace,
[07:11] pearl necklace, and we got our woman with the necklace.
[07:14] and we got our woman with the necklace.
[07:14] and we got our woman with the necklace. You can see the woman is identical. The
[07:16] You can see the woman is identical. The
[07:16] You can see the woman is identical. The only part that is different is the neck
[07:18] only part that is different is the neck
[07:18] only part that is different is the neck area where we masked.
[07:20] area where we masked.
[07:20] area where we masked. Let's change the prompt to a gold
[07:21] Let's change the prompt to a gold
[07:21] Let's change the prompt to a gold necklace.
[07:23] necklace.
[07:23] necklace. So, now in that mask, we have a gold
[07:25] So, now in that mask, we have a gold
[07:25] So, now in that mask, we have a gold necklace. And you can run it a few times
[07:27] necklace. And you can run it a few times
[07:27] necklace. And you can run it a few times until you get a version that you like.
[07:30] until you get a version that you like.
[07:30] until you get a version that you like. As you saw, there are no changes on the
[07:32] As you saw, there are no changes on the
[07:32] As you saw, there are no changes on the face. It all looks the same, since we
[07:34] face. It all looks the same, since we
[07:34] face. It all looks the same, since we did not mask that area. So, it is a
[07:36] did not mask that area. So, it is a
[07:36] did not mask that area. So, it is a really useful workflow that I use all
[07:38] really useful workflow that I use all
[07:38] really useful workflow that I use all the time. Let's check the next workflow.
[07:42] the time. Let's check the next workflow.
[07:42] the time. Let's check the next workflow. I made a workflow here for out painting.
[07:44] I made a workflow here for out painting.
[07:44] I made a workflow here for out painting. And it is not perfect, but it can be
[07:47] And it is not perfect, but it can be
[07:47] And it is not perfect, but it can be useful.
[07:48] useful.
[07:48] useful. It did not work with the previous in
[07:50] It did not work with the previous in
[07:50] It did not work with the previous in painting node to keep the original image
[07:52] painting node to keep the original image
[07:52] painting node to keep the original image and just expand it. So, I had to do
[07:54] and just expand it. So, I had to do
[07:54] and just expand it. So, I had to do something else instead.
[07:56] something else instead.
[07:56] something else instead. So, I have this bunny in the winter
[07:57] So, I have this bunny in the winter
[07:57] So, I have this bunny in the winter here. So, let's say I want a wide ratio
[08:00] here. So, let's say I want a wide ratio
[08:00] here. So, let's say I want a wide ratio instead of the square one it has now.
[08:02] instead of the square one it has now.
[08:02] instead of the square one it has now. You can select the ratio you want from
[08:04] You can select the ratio you want from
[08:04] You can select the ratio you want from here.
[08:05] here.
[08:05] here. Then, if I run this workflow, it will
[08:08] Then, if I run this workflow, it will
[08:08] Then, if I run this workflow, it will use this image pad out painting node to
[08:10] use this image pad out painting node to
[08:10] use this image pad out painting node to add some gray bars to the side like you
[08:12] add some gray bars to the side like you
[08:12] add some gray bars to the side like you see here.
[08:13] see here.
[08:13] see here. Then, for the background, I asked it to
[08:15] Then, for the background, I asked it to
[08:15] Then, for the background, I asked it to replace those bars with a coherent
[08:17] replace those bars with a coherent
[08:17] replace those bars with a coherent background and composition that fits the
[08:18] background and composition that fits the
[08:18] background and composition that fits the image.
[08:19] image.
[08:19] image. You can improve the prompt to say
[08:21] You can improve the prompt to say
[08:21] You can improve the prompt to say exactly what you want instead of those
[08:22] exactly what you want instead of those
[08:22] exactly what you want instead of those gray bars.
[08:24] gray bars.
[08:24] gray bars. So, let's see what we got.
[08:26] So, let's see what we got.
[08:26] So, let's see what we got. In those gray parts, the AI replaced
[08:28] In those gray parts, the AI replaced
[08:28] In those gray parts, the AI replaced them and made it look continuous like it
[08:30] them and made it look continuous like it
[08:30] them and made it look continuous like it does without painting.
[08:32] does without painting.
[08:32] does without painting. Just as you can see, it is not perfect.
[08:34] Just as you can see, it is not perfect.
[08:34] Just as you can see, it is not perfect. The light might be a little different,
[08:36] The light might be a little different,
[08:36] The light might be a little different, but at least you get that extra space
[08:38] but at least you get that extra space
[08:38] but at least you get that extra space you need on the side.
[08:40] you need on the side.
[08:40] you need on the side. If I run the workflow again, you can see
[08:42] If I run the workflow again, you can see
[08:42] If I run the workflow again, you can see that each time I run it, I get a
[08:43] that each time I run it, I get a
[08:43] that each time I run it, I get a different forest behind it, which is
[08:45] different forest behind it, which is
[08:45] different forest behind it, which is nice. And I can keep generating until I
[08:48] nice. And I can keep generating until I
[08:48] nice. And I can keep generating until I get one that looks good.
[08:49] get one that looks good.
[08:49] get one that looks good. You can also try to increase the
[08:51] You can also try to increase the
[08:51] You can also try to increase the megapixel value maybe to 1.5, and let's
[08:54] megapixel value maybe to 1.5, and let's
[08:54] megapixel value maybe to 1.5, and let's try with a different ratio, maybe
[08:56] try with a different ratio, maybe
[08:56] try with a different ratio, maybe portrait this time.
[08:57] portrait this time.
[08:57] portrait this time. So, now I got the gray parts all around
[08:59] So, now I got the gray parts all around
[08:59] So, now I got the gray parts all around the image, and now the result includes
[09:01] the image, and now the result includes
[09:01] the image, and now the result includes that out painted area.
[09:03] that out painted area.
[09:03] that out painted area. For this seed, it removed the
[09:04] For this seed, it removed the
[09:04] For this seed, it removed the snowflakes. So, maybe add snowflakes in
[09:07] snowflakes. So, maybe add snowflakes in
[09:07] snowflakes. So, maybe add snowflakes in the prompt, or just run it again to get
[09:09] the prompt, or just run it again to get
[09:09] the prompt, or just run it again to get a different version like this one that
[09:11] a different version like this one that
[09:12] a different version like this one that has snowflakes.
[09:13] has snowflakes.
[09:13] has snowflakes. So, it can be useful, but we cannot keep
[09:16] So, it can be useful, but we cannot keep
[09:16] So, it can be useful, but we cannot keep the image identical like we had with in
[09:18] the image identical like we had with in
[09:18] the image identical like we had with in painting.
[09:19] painting.
[09:19] painting. If you want more control over the final
[09:21] If you want more control over the final
[09:21] If you want more control over the final image size, you can remove this
[09:23] image size, you can remove this
[09:23] image size, you can remove this resolution selector node, and now you
[09:25] resolution selector node, and now you
[09:25] resolution selector node, and now you can put in whatever width and height you
[09:27] can put in whatever width and height you
[09:27] can put in whatever width and height you want. Just do not make it too big, since
[09:30] want. Just do not make it too big, since
[09:30] want. Just do not make it too big, since the model cannot handle images that are
[09:32] the model cannot handle images that are
[09:32] the model cannot handle images that are very large.
[09:33] very large.
[09:33] very large. You could also use this trick without
[09:34] You could also use this trick without
[09:35] You could also use this trick without the image pad node.
[09:36] the image pad node.
[09:36] the image pad node. You just load an image with some
[09:38] You just load an image with some
[09:38] You just load an image with some rectangles like white, gray, red, or
[09:41] rectangles like white, gray, red, or
[09:41] rectangles like white, gray, red, or some other color that you do not already
[09:43] some other color that you do not already
[09:43] some other color that you do not already have in the image and just ask it to
[09:45] have in the image and just ask it to
[09:45] have in the image and just ask it to replace that area with something you
[09:47] replace that area with something you
[09:47] replace that area with something you want. Let's move to the next workflow
[09:49] want. Let's move to the next workflow
[09:49] want. Let's move to the next workflow that lets us edit two images.
[09:52] that lets us edit two images.
[09:52] that lets us edit two images. For this workflow, we have two images
[09:54] For this workflow, we have two images
[09:54] For this workflow, we have two images loaded, a dog and a logo.
[09:56] loaded, a dog and a logo.
[09:56] loaded, a dog and a logo. Each image is scaled down to 1
[09:58] Each image is scaled down to 1
[09:58] Each image is scaled down to 1 megapixel, then the image is encoded,
[10:01] megapixel, then the image is encoded,
[10:01] megapixel, then the image is encoded, and it uses that reference latent node
[10:03] and it uses that reference latent node
[10:03] and it uses that reference latent node so the model knows to use that reference
[10:05] so the model knows to use that reference
[10:05] so the model knows to use that reference image. You will also need the same node
[10:07] image. You will also need the same node
[10:07] image. You will also need the same node for the negative prompt.
[10:09] for the negative prompt.
[10:09] for the negative prompt. The second image is identical in setup
[10:12] The second image is identical in setup
[10:12] The second image is identical in setup and it has those reference latent nodes
[10:14] and it has those reference latent nodes
[10:14] and it has those reference latent nodes duplicated. From here, you select the
[10:16] duplicated. From here, you select the
[10:16] duplicated. From here, you select the ratio you want.
[10:18] ratio you want.
[10:18] ratio you want. In the prompt, you mention how those two
[10:20] In the prompt, you mention how those two
[10:20] In the prompt, you mention how those two subjects should interact and what you
[10:22] subjects should interact and what you
[10:22] subjects should interact and what you want. For example, the dog to have a
[10:25] want. For example, the dog to have a
[10:25] want. For example, the dog to have a collar with my logo. Let's test it.
[10:27] collar with my logo. Let's test it.
[10:27] collar with my logo. Let's test it. Everything looks good and again, try to
[10:30] Everything looks good and again, try to
[10:30] Everything looks good and again, try to generate a few times to see if you get
[10:32] generate a few times to see if you get
[10:32] generate a few times to see if you get better versions.
[10:33] better versions.
[10:33] better versions. Let's try it now with a different ratio,
[10:35] Let's try it now with a different ratio,
[10:35] Let's try it now with a different ratio, maybe portrait. Everything seems to work
[10:37] maybe portrait. Everything seems to work
[10:37] maybe portrait. Everything seems to work just fine.
[10:38] just fine.
[10:38] just fine. It does have a problem with hands as we
[10:41] It does have a problem with hands as we
[10:41] It does have a problem with hands as we will see later and with text, it is also
[10:44] will see later and with text, it is also
[10:44] will see later and with text, it is also not so good, but there are many other
[10:46] not so good, but there are many other
[10:46] not so good, but there are many other things it is good at.
[10:48] things it is good at.
[10:48] things it is good at. Let's replace the second image with a
[10:49] Let's replace the second image with a
[10:49] Let's replace the second image with a sketch like this one
[10:51] sketch like this one
[10:51] sketch like this one and let's go to the prompt and say
[10:52] and let's go to the prompt and say
[10:52] and let's go to the prompt and say something like change the art style of
[10:55] something like change the art style of
[10:55] something like change the art style of the dog in image one to match the art
[10:57] the dog in image one to match the art
[10:57] the dog in image one to match the art style of image two
[10:59] style of image two
[10:59] style of image two and let's test it to see if it works.
[11:01] and let's test it to see if it works.
[11:01] and let's test it to see if it works. That seems to work. Even if it might not
[11:03] That seems to work. Even if it might not
[11:03] That seems to work. Even if it might not work for every art style, it is good to
[11:06] work for every art style, it is good to
[11:06] work for every art style, it is good to know we have that option.
[11:08] know we have that option.
[11:08] know we have that option. Let me see what happens if I use
[11:09] Let me see what happens if I use
[11:09] Let me see what happens if I use something more abstract like this.
[11:11] something more abstract like this.
[11:11] something more abstract like this. Okay, there is a problem.
[11:14] Okay, there is a problem.
[11:14] Okay, there is a problem. It tried to keep the cube and sphere
[11:15] It tried to keep the cube and sphere
[11:15] It tried to keep the cube and sphere from the second image here, but many
[11:17] from the second image here, but many
[11:17] from the second image here, but many times things can be fixed in the prompt
[11:19] times things can be fixed in the prompt
[11:19] times things can be fixed in the prompt if you provide more details.
[11:21] if you provide more details.
[11:21] if you provide more details. If you want to tell a robot how to get
[11:23] If you want to tell a robot how to get
[11:23] If you want to tell a robot how to get something from the fridge, for example,
[11:26] something from the fridge, for example,
[11:26] something from the fridge, for example, there are more things you need to
[11:27] there are more things you need to
[11:27] there are more things you need to describe first like open the door first,
[11:30] describe first like open the door first,
[11:30] describe first like open the door first, then grab the food, then close the door,
[11:33] then grab the food, then close the door,
[11:33] then grab the food, then close the door, and so on, step by step. It is the same
[11:36] and so on, step by step. It is the same
[11:36] and so on, step by step. It is the same with prompting. Let's see if that prompt
[11:38] with prompting. Let's see if that prompt
[11:38] with prompting. Let's see if that prompt change helped. Okay, so now I got more
[11:41] change helped. Okay, so now I got more
[11:41] change helped. Okay, so now I got more of that blender type look.
[11:43] of that blender type look.
[11:43] of that blender type look. Let's try with something else, like this
[11:45] Let's try with something else, like this
[11:45] Let's try with something else, like this helmet.
[11:46] helmet.
[11:46] helmet. So, you need to experiment to see if it
[11:48] So, you need to experiment to see if it
[11:48] So, you need to experiment to see if it works, because it depends on the images
[11:51] works, because it depends on the images
[11:51] works, because it depends on the images you have. There are no magic prompts.
[11:54] you have. There are no magic prompts.
[11:54] you have. There are no magic prompts. Chat GPT can help you get better
[11:55] Chat GPT can help you get better
[11:55] Chat GPT can help you get better prompts. For this one, you can see again
[11:58] prompts. For this one, you can see again
[11:58] prompts. For this one, you can see again that I got the object there instead of
[11:59] that I got the object there instead of
[11:59] that I got the object there instead of only the art style.
[12:01] only the art style.
[12:01] only the art style. So, let's go and tell it not to add
[12:03] So, let's go and tell it not to add
[12:03] So, let's go and tell it not to add those things. To show only the dog and
[12:06] those things. To show only the dog and
[12:06] those things. To show only the dog and not include the helmet. Now, the helmet
[12:08] not include the helmet. Now, the helmet
[12:08] not include the helmet. Now, the helmet disappears and I get only the dog.
[12:11] disappears and I get only the dog.
[12:11] disappears and I get only the dog. So, again, it is not perfect, but it is
[12:14] So, again, it is not perfect, but it is
[12:14] So, again, it is not perfect, but it is something to play around with. Maybe I
[12:16] something to play around with. Maybe I
[12:17] something to play around with. Maybe I replace the background, too, and make it
[12:18] replace the background, too, and make it
[12:18] replace the background, too, and make it black. Now, we got the dog on a black
[12:21] black. Now, we got the dog on a black
[12:21] black. Now, we got the dog on a black background, which looks a little better.
[12:24] background, which looks a little better.
[12:24] background, which looks a little better. Let's try this bunny now, and let me see
[12:26] Let's try this bunny now, and let me see
[12:26] Let's try this bunny now, and let me see if I can borrow that yoga pose and put
[12:28] if I can borrow that yoga pose and put
[12:28] if I can borrow that yoga pose and put the bunny in that pose.
[12:30] the bunny in that pose.
[12:30] the bunny in that pose. I noticed that many times you can
[12:31] I noticed that many times you can
[12:31] I noticed that many times you can mention image one or figure one and so
[12:34] mention image one or figure one and so
[12:34] mention image one or figure one and so on in the prompt to reference the
[12:36] on in the prompt to reference the
[12:36] on in the prompt to reference the images, but it also helps to include
[12:38] images, but it also helps to include
[12:38] images, but it also helps to include details about what is in those images,
[12:41] details about what is in those images,
[12:41] details about what is in those images, like that it is a bunny or whatever it
[12:43] like that it is a bunny or whatever it
[12:43] like that it is a bunny or whatever it is. At the end, I also mention what to
[12:46] is. At the end, I also mention what to
[12:46] is. At the end, I also mention what to show, so I do not get extra things.
[12:48] show, so I do not get extra things.
[12:49] show, so I do not get extra things. So, my prompt was not detailed enough
[12:51] So, my prompt was not detailed enough
[12:51] So, my prompt was not detailed enough for it to understand, or maybe the pose
[12:53] for it to understand, or maybe the pose
[12:53] for it to understand, or maybe the pose was already quite similar. If I try
[12:55] was already quite similar. If I try
[12:55] was already quite similar. If I try again, same problem. And also that issue
[12:58] again, same problem. And also that issue
[12:58] again, same problem. And also that issue with hands that happens sometimes.
[13:00] with hands that happens sometimes.
[13:00] with hands that happens sometimes. This one is better, but it is still not
[13:03] This one is better, but it is still not
[13:03] This one is better, but it is still not that pose. So, the problem is most
[13:05] that pose. So, the problem is most
[13:05] that pose. So, the problem is most likely my prompt, and it did not
[13:07] likely my prompt, and it did not
[13:07] likely my prompt, and it did not understand what I wanted to say.
[13:10] understand what I wanted to say.
[13:10] understand what I wanted to say. So, how do we fix that? How can we tell
[13:12] So, how do we fix that? How can we tell
[13:12] So, how do we fix that? How can we tell this AI to do what we need?
[13:14] this AI to do what we need?
[13:14] this AI to do what we need? There is a possibility that it does not
[13:16] There is a possibility that it does not
[13:16] There is a possibility that it does not know how to do it because it was not
[13:17] know how to do it because it was not
[13:18] know how to do it because it was not trained for that. But, what if we can
[13:20] trained for that. But, what if we can
[13:20] trained for that. But, what if we can use another AI to write the prompt for
[13:22] use another AI to write the prompt for
[13:22] use another AI to write the prompt for us, since AI kind of talks in its own
[13:24] us, since AI kind of talks in its own
[13:24] us, since AI kind of talks in its own language, right? What I like to do is
[13:27] language, right? What I like to do is
[13:27] language, right? What I like to do is take a screenshot of those two images or
[13:30] take a screenshot of those two images or
[13:30] take a screenshot of those two images or upload them separately in a chat like
[13:32] upload them separately in a chat like
[13:32] upload them separately in a chat like chat GPT or Gemini or maybe use a Qwen
[13:35] chat GPT or Gemini or maybe use a Qwen
[13:35] chat GPT or Gemini or maybe use a Qwen VL node and so on and ask for a prompt
[13:38] VL node and so on and ask for a prompt
[13:38] VL node and so on and ask for a prompt for this
[13:39] for this
[13:39] for this to have the bunny in the same pose as
[13:41] to have the bunny in the same pose as
[13:41] to have the bunny in the same pose as the woman and to give me an instructive
[13:44] the woman and to give me an instructive
[13:44] the woman and to give me an instructive prompt. It gives me a long detailed
[13:47] prompt. It gives me a long detailed
[13:47] prompt. It gives me a long detailed prompt that should work better than my
[13:49] prompt that should work better than my
[13:49] prompt that should work better than my simple prompt. But let's test it. I
[13:52] simple prompt. But let's test it. I
[13:52] simple prompt. But let's test it. I paste the prompt and run it again.
[13:55] paste the prompt and run it again.
[13:55] paste the prompt and run it again. We got a generation that is more like
[13:56] We got a generation that is more like
[13:56] We got a generation that is more like what I wanted and you can try a few
[13:58] what I wanted and you can try a few
[13:58] what I wanted and you can try a few times and it keeps the pose more
[14:00] times and it keeps the pose more
[14:00] times and it keeps the pose more consistent and maybe find one with
[14:02] consistent and maybe find one with
[14:02] consistent and maybe find one with better hands that look like bunny hands.
[14:05] better hands that look like bunny hands.
[14:05] better hands that look like bunny hands. So it acts like a ControlNet with a pose
[14:07] So it acts like a ControlNet with a pose
[14:07] So it acts like a ControlNet with a pose preprocessor if you give it a detailed
[14:09] preprocessor if you give it a detailed
[14:09] preprocessor if you give it a detailed prompt. So it is pretty cool.
[14:11] prompt. So it is pretty cool.
[14:11] prompt. So it is pretty cool. Let's try one more complex pose like
[14:13] Let's try one more complex pose like
[14:13] Let's try one more complex pose like this one.
[14:14] this one.
[14:14] this one. The body proportions are different from
[14:16] The body proportions are different from
[14:16] The body proportions are different from woman to bunny, but we will see if it
[14:18] woman to bunny, but we will see if it
[14:18] woman to bunny, but we will see if it can do it. In the same chat, I ask it to
[14:21] can do it. In the same chat, I ask it to
[14:21] can do it. In the same chat, I ask it to redo the prompt for the new pose.
[14:23] redo the prompt for the new pose.
[14:23] redo the prompt for the new pose. I get a long prompt again. Paste it and
[14:26] I get a long prompt again. Paste it and
[14:26] I get a long prompt again. Paste it and run it. The result is this. So I got too
[14:29] run it. The result is this. So I got too
[14:29] run it. The result is this. So I got too many hands. That is the problem with
[14:31] many hands. That is the problem with
[14:31] many hands. That is the problem with this flex model, but since it is fast,
[14:34] this flex model, but since it is fast,
[14:34] this flex model, but since it is fast, we can always try a new seed.
[14:36] we can always try a new seed.
[14:36] we can always try a new seed. This one looks better.
[14:38] This one looks better.
[14:38] This one looks better. But probably if I had a reference image
[14:40] But probably if I had a reference image
[14:40] But probably if I had a reference image with the same proportions as my bunny,
[14:42] with the same proportions as my bunny,
[14:42] with the same proportions as my bunny, it would have worked even better.
[14:45] it would have worked even better.
[14:45] it would have worked even better. Let's try one with three images, but you
[14:48] Let's try one with three images, but you
[14:48] Let's try one with three images, but you should know that the more things are
[14:49] should know that the more things are
[14:49] should know that the more things are involved, the more errors you get,
[14:51] involved, the more errors you get,
[14:51] involved, the more errors you get, especially if the subjects have hands.
[14:55] especially if the subjects have hands.
[14:55] especially if the subjects have hands. For this one, I want the woman and the
[14:56] For this one, I want the woman and the
[14:56] For this one, I want the woman and the man as a couple and to hold the dog. So
[14:59] man as a couple and to hold the dog. So
[14:59] man as a couple and to hold the dog. So now we have an extra set of reference
[15:01] now we have an extra set of reference
[15:01] now we have an extra set of reference latent nodes since we have three images
[15:03] latent nodes since we have three images
[15:03] latent nodes since we have three images and you do the same for more images if
[15:05] and you do the same for more images if
[15:05] and you do the same for more images if you need. You can also change the ratio
[15:08] you need. You can also change the ratio
[15:08] you need. You can also change the ratio to fit those characters better in the
[15:10] to fit those characters better in the
[15:10] to fit those characters better in the image.
[15:11] image.
[15:11] image. So the result is this, but again, it has
[15:13] So the result is this, but again, it has
[15:14] So the result is this, but again, it has some bad hands there. So we are back
[15:15] some bad hands there. So we are back
[15:16] some bad hands there. So we are back like in the old days when we prompted
[15:17] like in the old days when we prompted
[15:17] like in the old days when we prompted things with hands hidden from view. This
[15:20] things with hands hidden from view. This
[15:20] things with hands hidden from view. This seed is a little better.
[15:21] seed is a little better.
[15:21] seed is a little better. Let's hope they fix it in future
[15:23] Let's hope they fix it in future
[15:23] Let's hope they fix it in future versions. The Kwen model does better
[15:25] versions. The Kwen model does better
[15:25] versions. The Kwen model does better hands and text, but it also struggles
[15:28] hands and text, but it also struggles
[15:28] hands and text, but it also struggles with realism. Maybe they can learn from
[15:30] with realism. Maybe they can learn from
[15:30] with realism. Maybe they can learn from each other and make a better model.
[15:33] each other and make a better model.
[15:33] each other and make a better model. So for this one with four images, I
[15:35] So for this one with four images, I
[15:35] So for this one with four images, I wanted the man to hold a dog and the
[15:37] wanted the man to hold a dog and the
[15:37] wanted the man to hold a dog and the woman to hold the cat. We got something
[15:39] woman to hold the cat. We got something
[15:39] woman to hold the cat. We got something like this, so it depends on the
[15:41] like this, so it depends on the
[15:41] like this, so it depends on the situation.
[15:42] situation.
[15:42] situation. Sometimes you get lucky and get nice
[15:44] Sometimes you get lucky and get nice
[15:44] Sometimes you get lucky and get nice results.
[15:45] results.
[15:46] results. For this workflow, I wanted to blend
[15:48] For this workflow, I wanted to blend
[15:48] For this workflow, I wanted to blend some images before I edit them, like you
[15:50] some images before I edit them, like you
[15:50] some images before I edit them, like you saw in the previous episode, something
[15:52] saw in the previous episode, something
[15:52] saw in the previous episode, something similar.
[15:53] similar.
[15:53] similar. So I loaded this background image.
[15:56] So I loaded this background image.
[15:56] So I loaded this background image. Here I have the subject I want, like
[15:58] Here I have the subject I want, like
[15:58] Here I have the subject I want, like that bottle.
[15:59] that bottle.
[15:59] that bottle. I use this node to remove the background
[16:01] I use this node to remove the background
[16:01] I use this node to remove the background from the bottle so I can see the
[16:03] from the bottle so I can see the
[16:03] from the bottle so I can see the background I want behind it. I use this
[16:05] background I want behind it. I use this
[16:05] background I want behind it. I use this blend node to combine the images, and
[16:08] blend node to combine the images, and
[16:08] blend node to combine the images, and when I run it, the bottle is on the
[16:09] when I run it, the bottle is on the
[16:09] when I run it, the bottle is on the background I chose.
[16:11] background I chose.
[16:11] background I chose. Then I added here a switch that you can
[16:13] Then I added here a switch that you can
[16:13] Then I added here a switch that you can use to turn this flux workflow on and
[16:16] use to turn this flux workflow on and
[16:16] use to turn this flux workflow on and off.
[16:17] off.
[16:17] off. For the prompt, I use something like,
[16:19] For the prompt, I use something like,
[16:19] For the prompt, I use something like, "Make the subject fit the environment."
[16:22] "Make the subject fit the environment."
[16:22] "Make the subject fit the environment." So what I got was the bottle more
[16:23] So what I got was the bottle more
[16:23] So what I got was the bottle more transparent, so I can see my new
[16:25] transparent, so I can see my new
[16:25] transparent, so I can see my new background, and also shadows and
[16:27] background, and also shadows and
[16:27] background, and also shadows and reflections from the bottle on the
[16:28] reflections from the bottle on the
[16:28] reflections from the bottle on the ground, so it looks more like it belongs
[16:30] ground, so it looks more like it belongs
[16:30] ground, so it looks more like it belongs there.
[16:31] there.
[16:31] there. But you can be more precise in your
[16:33] But you can be more precise in your
[16:33] But you can be more precise in your prompt.
[16:34] prompt.
[16:34] prompt. Maybe I want also a vintage label on the
[16:36] Maybe I want also a vintage label on the
[16:36] Maybe I want also a vintage label on the bottle and an orange cap and maybe a
[16:39] bottle and an orange cap and maybe a
[16:39] bottle and an orange cap and maybe a glass of whiskey next to it. Let's see
[16:42] glass of whiskey next to it. Let's see
[16:42] glass of whiskey next to it. Let's see if those are too many instructions or if
[16:44] if those are too many instructions or if
[16:44] if those are too many instructions or if it can do it. It got a nice result.
[16:46] it can do it. It got a nice result.
[16:46] it can do it. It got a nice result. Maybe the glass could be a little
[16:47] Maybe the glass could be a little
[16:47] Maybe the glass could be a little different. Let's try a few seeds to see
[16:50] different. Let's try a few seeds to see
[16:50] different. Let's try a few seeds to see what we get. So the good part is that we
[16:52] what we get. So the good part is that we
[16:52] what we get. So the good part is that we can also move the subjects on that
[16:54] can also move the subjects on that
[16:54] can also move the subjects on that background. Maybe instead of 50, like in
[16:57] background. Maybe instead of 50, like in
[16:57] background. Maybe instead of 50, like in the middle, I put 30 and run the
[16:59] the middle, I put 30 and run the
[16:59] the middle, I put 30 and run the workflow again, so it is more to the
[17:01] workflow again, so it is more to the
[17:01] workflow again, so it is more to the left.
[17:02] left.
[17:02] left. So now the bottle is in this position
[17:04] So now the bottle is in this position
[17:05] So now the bottle is in this position and it goes again through the workflow
[17:07] and it goes again through the workflow
[17:07] and it goes again through the workflow and we got the bottle with the label and
[17:08] and we got the bottle with the label and
[17:08] and we got the bottle with the label and the glass.
[17:10] the glass.
[17:10] the glass. Let's say I try with this bunny instead.
[17:12] Let's say I try with this bunny instead.
[17:12] Let's say I try with this bunny instead. I will turn off the group so I can move
[17:14] I will turn off the group so I can move
[17:14] I will turn off the group so I can move the position without waiting to generate
[17:16] the position without waiting to generate
[17:16] the position without waiting to generate the rest. So now when I run it, I have
[17:18] the rest. So now when I run it, I have
[17:18] the rest. So now when I run it, I have the bunny there.
[17:20] the bunny there.
[17:20] the bunny there. I can move it to a different position if
[17:21] I can move it to a different position if
[17:21] I can move it to a different position if I want.
[17:23] I want.
[17:23] I want. Let's say now I want to copy that image,
[17:25] Let's say now I want to copy that image,
[17:25] Let's say now I want to copy that image, then I select the background and paste
[17:27] then I select the background and paste
[17:27] then I select the background and paste that new image, and now for the bunny I
[17:30] that new image, and now for the bunny I
[17:30] that new image, and now for the bunny I want to have another copy of it, but
[17:31] want to have another copy of it, but
[17:31] want to have another copy of it, but more to the left. So, now we got that
[17:34] more to the left. So, now we got that
[17:34] more to the left. So, now we got that bunny, but we can also change sizes and
[17:36] bunny, but we can also change sizes and
[17:36] bunny, but we can also change sizes and so on like you saw in episode 8. So, I
[17:39] so on like you saw in episode 8. So, I
[17:39] so on like you saw in episode 8. So, I can reduce that scale value and now it
[17:41] can reduce that scale value and now it
[17:41] can reduce that scale value and now it is smaller.
[17:42] is smaller.
[17:42] is smaller. Let's enable the flux workflow and then
[17:45] Let's enable the flux workflow and then
[17:45] Let's enable the flux workflow and then we need to change the prompt. Let's see
[17:47] we need to change the prompt. Let's see
[17:47] we need to change the prompt. Let's see if I just say, "Make the bunnies fit the
[17:50] if I just say, "Make the bunnies fit the
[17:50] if I just say, "Make the bunnies fit the environment."
[17:51] environment."
[17:51] environment." I got the bunnies to fit, but I got
[17:53] I got the bunnies to fit, but I got
[17:53] I got the bunnies to fit, but I got three for some reason. With another
[17:55] three for some reason. With another
[17:55] three for some reason. With another seed, it again seems to be a problem.
[17:58] seed, it again seems to be a problem.
[17:58] seed, it again seems to be a problem. So, when that happens, I revisit the
[18:00] So, when that happens, I revisit the
[18:00] So, when that happens, I revisit the prompt and give it more details and say,
[18:02] prompt and give it more details and say,
[18:03] prompt and give it more details and say, "Dear stupid AI,
[18:06] "Dear stupid AI,
[18:06] "Dear stupid AI, there are only two bunnies, and maybe
[18:08] there are only two bunnies, and maybe
[18:08] there are only two bunnies, and maybe add the light coming from the left side,
[18:10] add the light coming from the left side,
[18:10] add the light coming from the left side, nice soft shadows on the floor, and keep
[18:13] nice soft shadows on the floor, and keep
[18:13] nice soft shadows on the floor, and keep the bunny pose and identity." Then we
[18:15] the bunny pose and identity." Then we
[18:15] the bunny pose and identity." Then we run it again and hope for the best.
[18:17] run it again and hope for the best.
[18:18] run it again and hope for the best. Now it works. We got nice light and
[18:19] Now it works. We got nice light and
[18:19] Now it works. We got nice light and shadows and it kept the bunny. Let's try
[18:21] shadows and it kept the bunny. Let's try
[18:21] shadows and it kept the bunny. Let's try a different seed also. Yeah, that looks
[18:24] a different seed also. Yeah, that looks
[18:24] a different seed also. Yeah, that looks good now.
[18:26] good now.
[18:26] good now. And let me show you one more thing that
[18:28] And let me show you one more thing that
[18:28] And let me show you one more thing that you can play with.
[18:29] you can play with.
[18:29] you can play with. You probably heard about Blender by now.
[18:31] You probably heard about Blender by now.
[18:31] You probably heard about Blender by now. It is a free software that lets you do
[18:33] It is a free software that lets you do
[18:33] It is a free software that lets you do 3D things.
[18:35] 3D things.
[18:35] 3D things. There are some good tutorials for it on
[18:37] There are some good tutorials for it on
[18:37] There are some good tutorials for it on YouTube. Just search for Blender Guru,
[18:40] YouTube. Just search for Blender Guru,
[18:40] YouTube. Just search for Blender Guru, but I just want to show you how you can
[18:42] but I just want to show you how you can
[18:42] but I just want to show you how you can use 3D things to guide the AI really
[18:45] use 3D things to guide the AI really
[18:45] use 3D things to guide the AI really quickly as well.
[18:46] quickly as well.
[18:46] quickly as well. Since I reinstalled Windows when I
[18:48] Since I reinstalled Windows when I
[18:48] Since I reinstalled Windows when I created this new series, I do not have
[18:50] created this new series, I do not have
[18:50] created this new series, I do not have Blender anymore. So, let's download it
[18:52] Blender anymore. So, let's download it
[18:52] Blender anymore. So, let's download it really quickly to see that even a
[18:54] really quickly to see that even a
[18:54] really quickly to see that even a beginner can use this program for basic
[18:56] beginner can use this program for basic
[18:56] beginner can use this program for basic things.
[18:57] things.
[18:57] things. I save that file, and now I go to that
[19:00] I save that file, and now I go to that
[19:00] I save that file, and now I go to that folder and run it. Click next and you
[19:02] folder and run it. Click next and you
[19:02] folder and run it. Click next and you can choose the location where to save
[19:04] can choose the location where to save
[19:04] can choose the location where to save it. Then click next and next until it is
[19:06] it. Then click next and next until it is
[19:06] it. Then click next and next until it is installed.
[19:08] installed.
[19:08] installed. After that, it should appear in the
[19:09] After that, it should appear in the
[19:09] After that, it should appear in the start menu if you search for Blender.
[19:12] start menu if you search for Blender.
[19:12] start menu if you search for Blender. The first time you run it, you can
[19:13] The first time you run it, you can
[19:13] The first time you run it, you can configure it, click continue, and you
[19:16] configure it, click continue, and you
[19:16] configure it, click continue, and you get the default scene with a cube,
[19:18] get the default scene with a cube,
[19:18] get the default scene with a cube, camera, and lights.
[19:20] camera, and lights.
[19:20] camera, and lights. You can press the A key to select all
[19:22] You can press the A key to select all
[19:22] You can press the A key to select all and then delete.
[19:24] and then delete.
[19:24] and then delete. If you go to add in mesh, you can add an
[19:26] If you go to add in mesh, you can add an
[19:26] If you go to add in mesh, you can add an object. So, let's add a cube and maybe
[19:29] object. So, let's add a cube and maybe
[19:29] object. So, let's add a cube and maybe also add a cone.
[19:31] also add a cone.
[19:31] also add a cone. We can use the move tool to move the
[19:33] We can use the move tool to move the
[19:33] We can use the move tool to move the cone on top of the cube and so on. Check
[19:36] cone on top of the cube and so on. Check
[19:36] cone on top of the cube and so on. Check tutorials on YouTube for Blender, like I
[19:38] tutorials on YouTube for Blender, like I
[19:38] tutorials on YouTube for Blender, like I said, if you want to learn more, since
[19:40] said, if you want to learn more, since
[19:40] said, if you want to learn more, since this is not the point of this tutorial.
[19:42] this is not the point of this tutorial.
[19:42] this is not the point of this tutorial. You can also get 3D model files for free
[19:45] You can also get 3D model files for free
[19:45] You can also get 3D model files for free from the internet and load them in
[19:46] from the internet and load them in
[19:46] from the internet and load them in Blender and move them how you want. You
[19:48] Blender and move them how you want. You
[19:48] Blender and move them how you want. You can hide that grid if you want. So, the
[19:51] can hide that grid if you want. So, the
[19:51] can hide that grid if you want. So, the point is that you have 3D objects in the
[19:54] point is that you have 3D objects in the
[19:54] point is that you have 3D objects in the position you want and you can export
[19:56] position you want and you can export
[19:56] position you want and you can export that preview or just take a screenshot
[19:59] that preview or just take a screenshot
[19:59] that preview or just take a screenshot of it. And then in ComfyUI, let me open
[20:02] of it. And then in ComfyUI, let me open
[20:02] of it. And then in ComfyUI, let me open the first workflow.
[20:04] the first workflow.
[20:04] the first workflow. I will select the load image node and I
[20:06] I will select the load image node and I
[20:06] I will select the load image node and I will paste that screenshot there. Now, I
[20:09] will paste that screenshot there. Now, I
[20:09] will paste that screenshot there. Now, I can just prompt it make it more
[20:10] can just prompt it make it more
[20:10] can just prompt it make it more realistic. Golden hour, professional
[20:13] realistic. Golden hour, professional
[20:13] realistic. Golden hour, professional photo, red roof, and let's see if it
[20:15] photo, red roof, and let's see if it
[20:15] photo, red roof, and let's see if it works.
[20:16] works.
[20:17] works. It added some extra things to make the
[20:18] It added some extra things to make the
[20:18] It added some extra things to make the house complete. Let's change the prompt
[20:21] house complete. Let's change the prompt
[20:21] house complete. Let's change the prompt to not add extra shapes. The house is in
[20:23] to not add extra shapes. The house is in
[20:23] to not add extra shapes. The house is in the desert. Now, it looks like it keeps
[20:26] the desert. Now, it looks like it keeps
[20:26] the desert. Now, it looks like it keeps the shapes.
[20:27] the shapes.
[20:27] the shapes. I try a different seed and this one
[20:29] I try a different seed and this one
[20:29] I try a different seed and this one looks interesting. But now, if you want
[20:31] looks interesting. But now, if you want
[20:31] looks interesting. But now, if you want to rotate those 3D objects, you cannot
[20:34] to rotate those 3D objects, you cannot
[20:34] to rotate those 3D objects, you cannot do that there.
[20:36] do that there.
[20:36] do that there. So, option one is to do it in Blender.
[20:38] So, option one is to do it in Blender.
[20:38] So, option one is to do it in Blender. But we know that having Blender open and
[20:40] But we know that having Blender open and
[20:40] But we know that having Blender open and ComfyUI open needs more VRAM and RAM.
[20:42] ComfyUI open needs more VRAM and RAM.
[20:42] ComfyUI open needs more VRAM and RAM. So, let's go to save and I will export
[20:44] So, let's go to save and I will export
[20:44] So, let's go to save and I will export this as a 3D model like Wavefront OBJ.
[20:48] this as a 3D model like Wavefront OBJ.
[20:48] this as a 3D model like Wavefront OBJ. I will save it in a folder on the
[20:50] I will save it in a folder on the
[20:50] I will save it in a folder on the desktop for this example.
[20:52] desktop for this example.
[20:52] desktop for this example. Now, back to ComfyUI. I am deleting this
[20:54] Now, back to ComfyUI. I am deleting this
[20:54] Now, back to ComfyUI. I am deleting this load image node and I search for load 3D
[20:57] load image node and I search for load 3D
[20:57] load image node and I search for load 3D and add this node on the canvas.
[21:01] and add this node on the canvas.
[21:01] and add this node on the canvas. From the image output, we drag a link
[21:03] From the image output, we drag a link
[21:03] From the image output, we drag a link and connect it to the image scale node.
[21:05] and connect it to the image scale node.
[21:05] and connect it to the image scale node. I will drag another link and use a
[21:07] I will drag another link and use a
[21:07] I will drag another link and use a preview image so we can see what this
[21:09] preview image so we can see what this
[21:09] preview image so we can see what this load 3D node exports.
[21:12] load 3D node exports.
[21:12] load 3D node exports. Then I can go and upload the model I
[21:14] Then I can go and upload the model I
[21:14] Then I can go and upload the model I saved earlier and now you can use left
[21:16] saved earlier and now you can use left
[21:16] saved earlier and now you can use left click, mouse wheel, and right click to
[21:18] click, mouse wheel, and right click to
[21:18] click, mouse wheel, and right click to move things around. I can hide the grid
[21:20] move things around. I can hide the grid
[21:21] move things around. I can hide the grid if I want. Let's say I arrange it like
[21:23] if I want. Let's say I arrange it like
[21:23] if I want. Let's say I arrange it like this. Now I run the workflow. We can see
[21:26] this. Now I run the workflow. We can see
[21:26] this. Now I run the workflow. We can see that preview here and we got our house
[21:29] that preview here and we got our house
[21:29] that preview here and we got our house again based on that 3D model.
[21:32] again based on that 3D model.
[21:32] again based on that 3D model. Let's say keeping the same shape and
[21:34] Let's say keeping the same shape and
[21:34] Let's say keeping the same shape and forms, just add texture to make it look
[21:36] forms, just add texture to make it look
[21:36] forms, just add texture to make it look like a robot head.
[21:38] like a robot head.
[21:38] like a robot head. We got something like this, but probably
[21:40] We got something like this, but probably
[21:40] We got something like this, but probably I should prompt for something that looks
[21:42] I should prompt for something that looks
[21:42] I should prompt for something that looks more like that shape. Let's make it look
[21:44] more like that shape. Let's make it look
[21:44] more like that shape. Let's make it look like an alien spaceship in the desert.
[21:48] like an alien spaceship in the desert.
[21:48] like an alien spaceship in the desert. I could add more details on how it
[21:49] I could add more details on how it
[21:49] I could add more details on how it should look, but it keeps the shape
[21:51] should look, but it keeps the shape
[21:51] should look, but it keeps the shape consistent just like ControlNet.
[21:54] consistent just like ControlNet.
[21:54] consistent just like ControlNet. Now I can go to the 3D model and rotate
[21:56] Now I can go to the 3D model and rotate
[21:56] Now I can go to the 3D model and rotate it to a new position, generate again,
[21:59] it to a new position, generate again,
[21:59] it to a new position, generate again, and get this image. Let me try another
[22:01] and get this image. Let me try another
[22:01] and get this image. Let me try another angle, maybe something like this.
[22:04] angle, maybe something like this.
[22:04] angle, maybe something like this. The result is this one and I keep
[22:06] The result is this one and I keep
[22:06] The result is this one and I keep generating and having fun.
[22:08] generating and having fun.
[22:08] generating and having fun. Let me close this workflow and show you
[22:10] Let me close this workflow and show you
[22:10] Let me close this workflow and show you one more thing in the workflow that uses
[22:12] one more thing in the workflow that uses
[22:12] one more thing in the workflow that uses two images.
[22:14] two images.
[22:14] two images. So for the first image I have this woman
[22:17] So for the first image I have this woman
[22:17] So for the first image I have this woman and for the second image I have this
[22:19] and for the second image I have this
[22:19] and for the second image I have this dress and I want the woman to try that
[22:21] dress and I want the woman to try that
[22:21] dress and I want the woman to try that dress. Let's try maybe a portrait ratio
[22:24] dress. Let's try maybe a portrait ratio
[22:24] dress. Let's try maybe a portrait ratio for this one. Then for the prompt I say
[22:26] for this one. Then for the prompt I say
[22:26] for this one. Then for the prompt I say to make the woman from image one wear
[22:28] to make the woman from image one wear
[22:29] to make the woman from image one wear the red dress with a bow from image two,
[22:31] the red dress with a bow from image two,
[22:31] the red dress with a bow from image two, keep the woman's identity, pose, and
[22:34] keep the woman's identity, pose, and
[22:34] keep the woman's identity, pose, and environment and just replace her outfit
[22:36] environment and just replace her outfit
[22:36] environment and just replace her outfit so she wears the new dress and let's see
[22:39] so she wears the new dress and let's see
[22:39] so she wears the new dress and let's see if it works.
[22:40] if it works.
[22:40] if it works. We got the woman with that dress. Let's
[22:42] We got the woman with that dress. Let's
[22:42] We got the woman with that dress. Let's try a different seed.
[22:44] try a different seed.
[22:44] try a different seed. For this one it kept the jeans as well
[22:46] For this one it kept the jeans as well
[22:46] For this one it kept the jeans as well so those jeans seem to influence the
[22:48] so those jeans seem to influence the
[22:48] so those jeans seem to influence the generation so maybe we can do something
[22:50] generation so maybe we can do something
[22:50] generation so maybe we can do something about that and also the pose since I do
[22:53] about that and also the pose since I do
[22:53] about that and also the pose since I do not want her with her hand in the dress
[22:55] not want her with her hand in the dress
[22:55] not want her with her hand in the dress pocket. So let's add to the prompt to
[22:57] pocket. So let's add to the prompt to
[22:58] pocket. So let's add to the prompt to remove the purse and the jeans, have her
[23:00] remove the purse and the jeans, have her
[23:00] remove the purse and the jeans, have her look at the camera, and put her hands on
[23:02] look at the camera, and put her hands on
[23:03] look at the camera, and put her hands on her hips.
[23:04] her hips.
[23:04] her hips. Let's see if that helps. It actually
[23:06] Let's see if that helps. It actually
[23:06] Let's see if that helps. It actually came out great. What do you think? Maybe
[23:08] came out great. What do you think? Maybe
[23:08] came out great. What do you think? Maybe I try to remove that background and add
[23:10] I try to remove that background and add
[23:10] I try to remove that background and add a white background instead.
[23:14] a white background instead.
[23:14] a white background instead. Now the woman is on a white background.
[23:18] That is all for today. Thanks for
[23:20] That is all for today. Thanks for
[23:20] That is all for today. Thanks for watching.
[23:21] watching.
[23:21] watching. If you found something useful, leave a
[23:23] If you found something useful, leave a
[23:23] If you found something useful, leave a like and a comment to help with the
[23:24] like and a comment to help with the
[23:24] like and a comment to help with the YouTube algorithm.
[23:26] YouTube algorithm.
[23:26] YouTube algorithm. Thank you legends and everyone who
[23:28] Thank you legends and everyone who
[23:28] Thank you legends and everyone who subscribed to the membership. Have a
[23:30] subscribed to the membership. Have a
[23:30] subscribed to the membership. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-_i04ch75` — delete when done._
