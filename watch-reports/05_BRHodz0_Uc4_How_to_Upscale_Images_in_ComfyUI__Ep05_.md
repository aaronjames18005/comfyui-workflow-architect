[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-tzi3s2qf
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=BRHodz0_Uc4
- **Title:** How to Upscale Images in ComfyUI (Ep05)
- **Uploader:** pixaroma
- **Duration:** 19:23 (1163.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 926 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Are you ready for another video
[00:01] Are you ready for another video
[00:01] Are you ready for another video tutorial? Today we're talking about
[00:03] tutorial? Today we're talking about
[00:03] tutorial? Today we're talking about image upscaling, which is the process of
[00:06] image upscaling, which is the process of
[00:06] image upscaling, which is the process of making an image larger in resolution
[00:08] making an image larger in resolution
[00:08] making an image larger in resolution while keeping it clean and sharp. The
[00:11] while keeping it clean and sharp. The
[00:11] while keeping it clean and sharp. The goal is not to just stretch the pixels,
[00:13] goal is not to just stretch the pixels,
[00:13] goal is not to just stretch the pixels, but to rebuild details so the bigger
[00:15] but to rebuild details so the bigger
[00:16] but to rebuild details so the bigger image still looks natural and high
[00:17] image still looks natural and high
[00:18] image still looks natural and high quality. If you are using the easy
[00:20] quality. If you are using the easy
[00:20] quality. If you are using the easy installer, you can update it quickly and
[00:22] installer, you can update it quickly and
[00:22] installer, you can update it quickly and have everything you need. And if you
[00:24] have everything you need. And if you
[00:24] have everything you need. And if you have another Comfy UI version, I will
[00:26] have another Comfy UI version, I will
[00:26] have another Comfy UI version, I will show you what nodes I use from manager.
[00:28] show you what nodes I use from manager.
[00:28] show you what nodes I use from manager. Let's run the update easy install bat
[00:30] Let's run the update easy install bat
[00:30] Let's run the update easy install bat file. It can take about a minute to
[00:32] file. It can take about a minute to
[00:32] file. It can take about a minute to update. You will see that it will
[00:34] update. You will see that it will
[00:34] update. You will see that it will install for today's episode a custom
[00:37] install for today's episode a custom
[00:37] install for today's episode a custom node called seedvr2 that we will use in
[00:40] node called seedvr2 that we will use in
[00:40] node called seedvr2 that we will use in one of the upscalers.
[00:42] one of the upscalers.
[00:42] one of the upscalers. Then you can press enter or any other
[00:45] Then you can press enter or any other
[00:45] Then you can press enter or any other key to exit. Then on discord I prepared
[00:48] key to exit. Then on discord I prepared
[00:48] key to exit. Then on discord I prepared some workflows for you for free as
[00:50] some workflows for you for free as
[00:50] some workflows for you for free as always from the Pixarroma workflows
[00:52] always from the Pixarroma workflows
[00:52] always from the Pixarroma workflows channel. Just click on episode05.
[00:55] channel. Just click on episode05.
[00:55] channel. Just click on episode05. Here I will update the post and you can
[00:58] Here I will update the post and you can
[00:58] Here I will update the post and you can find the workflows. Let me download the
[01:00] find the workflows. Let me download the
[01:00] find the workflows. Let me download the zip archive really quick and to get easy
[01:03] zip archive really quick and to get easy
[01:03] zip archive really quick and to get easy access to the workflows I will go to
[01:05] access to the workflows I will go to
[01:05] access to the workflows I will go to comfy UI then the user folder then
[01:08] comfy UI then the user folder then
[01:08] comfy UI then the user folder then default and workflows and I'll place the
[01:11] default and workflows and I'll place the
[01:11] default and workflows and I'll place the archive there. Let me navigate to that
[01:13] archive there. Let me navigate to that
[01:13] archive there. Let me navigate to that folder really quick. So I have the
[01:16] folder really quick. So I have the
[01:16] folder really quick. So I have the archive for episode 5. I extract it and
[01:19] archive for episode 5. I extract it and
[01:20] archive for episode 5. I extract it and you should find a folder called
[01:21] you should find a folder called
[01:21] you should find a folder called episode05 upscale workflows. You can
[01:25] episode05 upscale workflows. You can
[01:25] episode05 upscale workflows. You can delete the zip archive after. Inside you
[01:28] delete the zip archive after. Inside you
[01:28] delete the zip archive after. Inside you will find seven different upscale
[01:29] will find seven different upscale
[01:29] will find seven different upscale workflows and I will test all of those
[01:31] workflows and I will test all of those
[01:31] workflows and I will test all of those today. Let's go back to the Comfy UI
[01:34] today. Let's go back to the Comfy UI
[01:34] today. Let's go back to the Comfy UI folder. And now we can start Comfy UI.
[01:37] folder. And now we can start Comfy UI.
[01:37] folder. And now we can start Comfy UI. Now on the left side we can go to
[01:39] Now on the left side we can go to
[01:39] Now on the left side we can go to workflows and then you have the folder
[01:41] workflows and then you have the folder
[01:41] workflows and then you have the folder here. And if your Comfy UI was open, you
[01:44] here. And if your Comfy UI was open, you
[01:44] here. And if your Comfy UI was open, you can click this refresh button. So let's
[01:46] can click this refresh button. So let's
[01:46] can click this refresh button. So let's start with a simple one and then we can
[01:48] start with a simple one and then we can
[01:48] start with a simple one and then we can go more complex. Open the first one. You
[01:52] go more complex. Open the first one. You
[01:52] go more complex. Open the first one. You can see in this note it doesn't use any
[01:54] can see in this note it doesn't use any
[01:54] can see in this note it doesn't use any model only a custom node for comparing
[01:57] model only a custom node for comparing
[01:57] model only a custom node for comparing the images. You can load an image in
[01:59] the images. You can load an image in
[01:59] the images. You can load an image in this node like I have here of this
[02:02] this node like I have here of this
[02:02] this node like I have here of this woman. Then you can add an upscale image
[02:05] woman. Then you can add an upscale image
[02:05] woman. Then you can add an upscale image by node and it lets you choose how many
[02:07] by node and it lets you choose how many
[02:07] by node and it lets you choose how many times to upscale it. I can choose four.
[02:11] times to upscale it. I can choose four.
[02:11] times to upscale it. I can choose four. And now when I run it I get a bigger
[02:13] And now when I run it I get a bigger
[02:13] And now when I run it I get a bigger image and I can compare it in this node.
[02:16] image and I can compare it in this node.
[02:16] image and I can compare it in this node. This is a simple upscale which doesn't
[02:18] This is a simple upscale which doesn't
[02:18] This is a simple upscale which doesn't use AI. It's something similar to a
[02:20] use AI. It's something similar to a
[02:20] use AI. It's something similar to a Photoshop or resize. Since it
[02:23] Photoshop or resize. Since it
[02:23] Photoshop or resize. Since it doesn't use AI, it's quite fast and
[02:26] doesn't use AI, it's quite fast and
[02:26] doesn't use AI, it's quite fast and takes about 2 to 3 seconds, but it
[02:28] takes about 2 to 3 seconds, but it
[02:28] takes about 2 to 3 seconds, but it doesn't add any extra details or fix
[02:30] doesn't add any extra details or fix
[02:30] doesn't add any extra details or fix anything. You can see the original image
[02:33] anything. You can see the original image
[02:33] anything. You can see the original image size here, and here it is four times
[02:35] size here, and here it is four times
[02:35] size here, and here it is four times that size. If I drag this compare node
[02:38] that size. If I drag this compare node
[02:38] that size. If I drag this compare node down, you can see we just loaded the
[02:40] down, you can see we just loaded the
[02:40] down, you can see we just loaded the image, resized the image, and then saved
[02:43] image, resized the image, and then saved
[02:43] image, resized the image, and then saved it again. If you don't have the compare
[02:46] it again. If you don't have the compare
[02:46] it again. If you don't have the compare node, you can go to manager, then custom
[02:49] node, you can go to manager, then custom
[02:49] node, you can go to manager, then custom nodes manager, search for RG3, and
[02:52] nodes manager, search for RG3, and
[02:52] nodes manager, search for RG3, and install this node. I'm telling you that
[02:54] install this node. I'm telling you that
[02:54] install this node. I'm telling you that because if you double click on the
[02:56] because if you double click on the
[02:56] because if you double click on the canvas and search for image compare, you
[02:58] canvas and search for image compare, you
[02:58] canvas and search for image compare, you can see we have the image comparer that
[03:00] can see we have the image comparer that
[03:00] can see we have the image comparer that I use, but there is also one from Comfy
[03:03] I use, but there is also one from Comfy
[03:03] I use, but there is also one from Comfy UI, but that one only works with nodes 2
[03:06] UI, but that one only works with nodes 2
[03:06] UI, but that one only works with nodes 2 version, which if you remember from
[03:09] version, which if you remember from
[03:09] version, which if you remember from episode 1, I turned off that. So, this
[03:12] episode 1, I turned off that. So, this
[03:12] episode 1, I turned off that. So, this one was more for practice. I rarely use
[03:14] one was more for practice. I rarely use
[03:14] one was more for practice. I rarely use this upscaler since we have better
[03:16] this upscaler since we have better
[03:16] this upscaler since we have better options. Let's go to workflows again and
[03:19] options. Let's go to workflows again and
[03:19] options. Let's go to workflows again and this time let's open workflow 2. This
[03:21] this time let's open workflow 2. This
[03:22] this time let's open workflow 2. This one is very similar to the previous one.
[03:24] one is very similar to the previous one.
[03:24] one is very similar to the previous one. But if we look closely, we have two
[03:26] But if we look closely, we have two
[03:26] But if we look closely, we have two extra nodes. One that loads a model and
[03:29] extra nodes. One that loads a model and
[03:29] extra nodes. One that loads a model and one that upscales the image using that
[03:31] one that upscales the image using that
[03:31] one that upscales the image using that model. Now if we compare, we can see
[03:34] model. Now if we compare, we can see
[03:34] model. Now if we compare, we can see that the upscaled image is not only
[03:37] that the upscaled image is not only
[03:37] that the upscaled image is not only bigger but also a little sharper. It
[03:40] bigger but also a little sharper. It
[03:40] bigger but also a little sharper. It uses a trained neural network upscaler,
[03:42] uses a trained neural network upscaler,
[03:42] uses a trained neural network upscaler, not diffusion. It can enhance and
[03:45] not diffusion. It can enhance and
[03:45] not diffusion. It can enhance and reconstruct details during upscaling,
[03:47] reconstruct details during upscaling,
[03:47] reconstruct details during upscaling, but it does not work like a diffusion
[03:49] but it does not work like a diffusion
[03:49] but it does not work like a diffusion image generation model that creates an
[03:51] image generation model that creates an
[03:52] image generation model that creates an image from noise or a prompt. They can
[03:54] image from noise or a prompt. They can
[03:54] image from noise or a prompt. They can add or guess fine detail. So, in a
[03:57] add or guess fine detail. So, in a
[03:58] add or guess fine detail. So, in a sense, they do create new pixels, but
[04:00] sense, they do create new pixels, but
[04:00] sense, they do create new pixels, but they do it in a different way than
[04:01] they do it in a different way than
[04:01] they do it in a different way than diffusion does. There are many upscale
[04:04] diffusion does. There are many upscale
[04:04] diffusion does. There are many upscale models you can try. You can download the
[04:06] models you can try. You can download the
[04:06] models you can try. You can download the one I used from here and place it in the
[04:09] one I used from here and place it in the
[04:09] one I used from here and place it in the upscale models folder. They are in PTH
[04:12] upscale models folder. They are in PTH
[04:12] upscale models folder. They are in PTH format. But if we go to manager and then
[04:15] format. But if we go to manager and then
[04:15] format. But if we go to manager and then we look for model manager, we can sort
[04:18] we look for model manager, we can sort
[04:18] we look for model manager, we can sort by type here and scroll down until you
[04:21] by type here and scroll down until you
[04:21] by type here and scroll down until you find upscale. Here you have a few models
[04:24] find upscale. Here you have a few models
[04:24] find upscale. Here you have a few models you can install that basically just
[04:26] you can install that basically just
[04:26] you can install that basically just download the model into that upscale
[04:28] download the model into that upscale
[04:28] download the model into that upscale models folder. You can see it shows me
[04:30] models folder. You can see it shows me
[04:30] models folder. You can see it shows me that I installed that one even if all I
[04:32] that I installed that one even if all I
[04:32] that I installed that one even if all I did was download it into that folder.
[04:35] did was download it into that folder.
[04:35] did was download it into that folder. Let's say I want to try one like this
[04:36] Let's say I want to try one like this
[04:36] Let's say I want to try one like this ultrasharp. It's very easy to install.
[04:39] ultrasharp. It's very easy to install.
[04:39] ultrasharp. It's very easy to install. And after that, you only click refresh.
[04:42] And after that, you only click refresh.
[04:42] And after that, you only click refresh. Then you can close the windows until you
[04:44] Then you can close the windows until you
[04:44] Then you can close the windows until you get back to your canvas. And now in this
[04:46] get back to your canvas. And now in this
[04:46] get back to your canvas. And now in this node, I can find that new model. Some
[04:48] node, I can find that new model. Some
[04:48] node, I can find that new model. Some models are better for photos, others for
[04:51] models are better for photos, others for
[04:51] models are better for photos, others for illustration, and so on. Try a few and
[04:54] illustration, and so on. Try a few and
[04:54] illustration, and so on. Try a few and see what works for you. So if we look at
[04:56] see what works for you. So if we look at
[04:56] see what works for you. So if we look at the image size and we look at scale by,
[04:59] the image size and we look at scale by,
[04:59] the image size and we look at scale by, we didn't use four times like in the
[05:01] we didn't use four times like in the
[05:01] we didn't use four times like in the first workflow, but we still got a four
[05:04] first workflow, but we still got a four
[05:04] first workflow, but we still got a four times bigger image. That is because we
[05:06] times bigger image. That is because we
[05:06] times bigger image. That is because we used a 4x upscale model. Let me go back
[05:10] used a 4x upscale model. Let me go back
[05:10] used a 4x upscale model. Let me go back to manager and to model manager again.
[05:13] to manager and to model manager again.
[05:13] to manager and to model manager again. If we look at these models, for example,
[05:15] If we look at these models, for example,
[05:15] If we look at these models, for example, this one is 8x. So it upscales an image
[05:18] this one is 8x. So it upscales an image
[05:18] this one is 8x. So it upscales an image eight times if we use one in that
[05:20] eight times if we use one in that
[05:20] eight times if we use one in that upscale buy node. So let's say I install
[05:23] upscale buy node. So let's say I install
[05:23] upscale buy node. So let's say I install this one and let's try one with 2x. It
[05:27] this one and let's try one with 2x. It
[05:27] this one and let's try one with 2x. It should install quite quick. Hit refresh
[05:30] should install quite quick. Hit refresh
[05:30] should install quite quick. Hit refresh and then you can close the windows. Now
[05:32] and then you can close the windows. Now
[05:32] and then you can close the windows. Now let's say I use this 2x model. When I
[05:35] let's say I use this 2x model. When I
[05:35] let's say I use this 2x model. When I run it with scale by one, I get a two
[05:37] run it with scale by one, I get a two
[05:38] run it with scale by one, I get a two times upscale. If I go and choose the 8x
[05:40] times upscale. If I go and choose the 8x
[05:40] times upscale. If I go and choose the 8x model and run the workflow again, I get
[05:43] model and run the workflow again, I get
[05:43] model and run the workflow again, I get a huge image, eight times upscale. Now,
[05:46] a huge image, eight times upscale. Now,
[05:46] a huge image, eight times upscale. Now, depending on the image, some models do a
[05:49] depending on the image, some models do a
[05:49] depending on the image, some models do a good job, but sometimes it can be too
[05:51] good job, but sometimes it can be too
[05:51] good job, but sometimes it can be too sharp. The upscale is quite quick. It
[05:54] sharp. The upscale is quite quick. It
[05:54] sharp. The upscale is quite quick. It can take about 5 to 10 seconds for an
[05:57] can take about 5 to 10 seconds for an
[05:57] can take about 5 to 10 seconds for an upscale with the model depending on the
[05:59] upscale with the model depending on the
[05:59] upscale with the model depending on the model. We can still use an 8x model and
[06:02] model. We can still use an 8x model and
[06:02] model. We can still use an 8x model and reduce the scale by to half using 0.5.
[06:06] reduce the scale by to half using 0.5.
[06:06] reduce the scale by to half using 0.5. And when I run that, we get half of
[06:08] And when I run that, we get half of
[06:08] And when I run that, we get half of eight times, which is four times. If I
[06:11] eight times, which is four times. If I
[06:11] eight times, which is four times. If I put 0.25 25 and run again. I get a two
[06:15] put 0.25 25 and run again. I get a two
[06:15] put 0.25 25 and run again. I get a two times upscale. So that is how you
[06:18] times upscale. So that is how you
[06:18] times upscale. So that is how you control how big you want the image when
[06:19] control how big you want the image when
[06:20] control how big you want the image when you use an upscale model. Let's move to
[06:22] you use an upscale model. Let's move to
[06:22] you use an upscale model. Let's move to the next level. This time let's open
[06:24] the next level. This time let's open
[06:24] the next level. This time let's open workflow 3. This one still has the
[06:27] workflow 3. This one still has the
[06:27] workflow 3. This one still has the upscale by model, but it uses diffusion
[06:29] upscale by model, but it uses diffusion
[06:29] upscale by model, but it uses diffusion also with the Z image model to create a
[06:32] also with the Z image model to create a
[06:32] also with the Z image model to create a new image that is bigger. We used Zimage
[06:35] new image that is bigger. We used Zimage
[06:35] new image that is bigger. We used Zimage before in the first episode. You can
[06:37] before in the first episode. You can
[06:37] before in the first episode. You can check that. You just download these
[06:39] check that. You just download these
[06:39] check that. You just download these models in the right folders, plus the
[06:41] models in the right folders, plus the
[06:41] models in the right folders, plus the upscale model like you saw before. It
[06:43] upscale model like you saw before. It
[06:43] upscale model like you saw before. It also has an extra node called tile
[06:45] also has an extra node called tile
[06:45] also has an extra node called tile diffusion. It comes with the easy
[06:47] diffusion. It comes with the easy
[06:47] diffusion. It comes with the easy installer, but if you don't have it, go
[06:50] installer, but if you don't have it, go
[06:50] installer, but if you don't have it, go to manager, custom nodes manager, search
[06:52] to manager, custom nodes manager, search
[06:52] to manager, custom nodes manager, search for tiled, and install this node that
[06:55] for tiled, and install this node that
[06:55] for tiled, and install this node that has this name. So, let's see what this
[06:57] has this name. So, let's see what this
[06:57] has this name. So, let's see what this workflow does. We load an image using
[07:00] workflow does. We load an image using
[07:00] workflow does. We load an image using the load image node, and we resize it
[07:02] the load image node, and we resize it
[07:02] the load image node, and we resize it down to a 1 megapixel image. We do that
[07:05] down to a 1 megapixel image. We do that
[07:05] down to a 1 megapixel image. We do that because if the image is too big, the
[07:08] because if the image is too big, the
[07:08] because if the image is too big, the model or the workflow might not handle
[07:09] model or the workflow might not handle
[07:09] model or the workflow might not handle it and it might crash. You can try to
[07:12] it and it might crash. You can try to
[07:12] it and it might crash. You can try to increase the megapixel if you have a lot
[07:14] increase the megapixel if you have a lot
[07:14] increase the megapixel if you have a lot of VRAM, but I recommend sticking with
[07:16] of VRAM, but I recommend sticking with
[07:16] of VRAM, but I recommend sticking with the default. Then I use the upscale
[07:18] the default. Then I use the upscale
[07:18] the default. Then I use the upscale model to upscale it and make it bigger.
[07:21] model to upscale it and make it bigger.
[07:21] model to upscale it and make it bigger. And then I use 0.5 for this node. So
[07:24] And then I use 0.5 for this node. So
[07:24] And then I use 0.5 for this node. So basically we get a 2x upscale. I know it
[07:27] basically we get a 2x upscale. I know it
[07:27] basically we get a 2x upscale. I know it might not sound logical to make it
[07:29] might not sound logical to make it
[07:29] might not sound logical to make it smaller and then make it bigger. But
[07:31] smaller and then make it bigger. But
[07:31] smaller and then make it bigger. But this way we get the size we need and we
[07:33] this way we get the size we need and we
[07:34] this way we get the size we need and we also get some extra sharpness. Then that
[07:36] also get some extra sharpness. Then that
[07:36] also get some extra sharpness. Then that goes to the K sampler and it uses the Z
[07:39] goes to the K sampler and it uses the Z
[07:39] goes to the K sampler and it uses the Z image turbo model to generate a new
[07:41] image turbo model to generate a new
[07:42] image turbo model to generate a new image. I added a tiled diffusion node
[07:44] image. I added a tiled diffusion node
[07:44] image. I added a tiled diffusion node that splits the image into tiles so it
[07:47] that splits the image into tiles so it
[07:47] that splits the image into tiles so it can manage the size better. If you don't
[07:49] can manage the size better. If you don't
[07:49] can manage the size better. If you don't have enough VRAM, you can reduce the
[07:51] have enough VRAM, you can reduce the
[07:51] have enough VRAM, you can reduce the tile batch to one and you can even
[07:53] tile batch to one and you can even
[07:53] tile batch to one and you can even reduce the tile width and height to 512
[07:56] reduce the tile width and height to 512
[07:56] reduce the tile width and height to 512 pixels. So this is more like an
[07:59] pixels. So this is more like an
[07:59] pixels. So this is more like an imageto-image workflow. We resize the
[08:02] imageto-image workflow. We resize the
[08:02] imageto-image workflow. We resize the image with the model two times and that
[08:04] image with the model two times and that
[08:04] image with the model two times and that image goes to K sampler where the
[08:06] image goes to K sampler where the
[08:06] image goes to K sampler where the diffusion process happens. The D noiseis
[08:09] diffusion process happens. The D noiseis
[08:09] diffusion process happens. The D noiseis value will affect the result a lot. Let
[08:11] value will affect the result a lot. Let
[08:11] value will affect the result a lot. Let me run the workflow for the prompt. You
[08:14] me run the workflow for the prompt. You
[08:14] me run the workflow for the prompt. You can describe your image to get better
[08:15] can describe your image to get better
[08:16] can describe your image to get better results, but many times it will work
[08:18] results, but many times it will work
[08:18] results, but many times it will work even with this simple prompt. I used a
[08:20] even with this simple prompt. I used a
[08:20] even with this simple prompt. I used a VAE decode tiled here for those with low
[08:23] VAE decode tiled here for those with low
[08:23] VAE decode tiled here for those with low VRAM, but you can use a normal VAE
[08:25] VRAM, but you can use a normal VAE
[08:25] VRAM, but you can use a normal VAE decode if you have enough VRAM. And now
[08:28] decode if you have enough VRAM. And now
[08:28] decode if you have enough VRAM. And now we have a new image that is very similar
[08:30] we have a new image that is very similar
[08:30] we have a new image that is very similar to the original, but bigger. You can see
[08:34] to the original, but bigger. You can see
[08:34] to the original, but bigger. You can see some details have changed. It depends on
[08:36] some details have changed. It depends on
[08:36] some details have changed. It depends on the image and the prompt. Sometimes you
[08:39] the image and the prompt. Sometimes you
[08:39] the image and the prompt. Sometimes you can get some extra nice details and
[08:41] can get some extra nice details and
[08:41] can get some extra nice details and sometimes you can get some errors. So
[08:43] sometimes you can get some errors. So
[08:43] sometimes you can get some errors. So try a few seeds and adjust the D noiseis
[08:45] try a few seeds and adjust the D noiseis
[08:45] try a few seeds and adjust the D noiseis value too. For example, right now I have
[08:48] value too. For example, right now I have
[08:48] value too. For example, right now I have 0.2 two here. If I change it to
[08:50] 0.2 two here. If I change it to
[08:50] 0.2 two here. If I change it to something like 0.05,
[08:53] something like 0.05,
[08:53] something like 0.05, we restrict the creativity more and we
[08:56] we restrict the creativity more and we
[08:56] we restrict the creativity more and we get a version that is more similar to
[08:58] get a version that is more similar to
[08:58] get a version that is more similar to the original, just bigger, of course.
[09:01] the original, just bigger, of course.
[09:01] the original, just bigger, of course. But sometimes you want more details. So
[09:03] But sometimes you want more details. So
[09:03] But sometimes you want more details. So you can increase the D noiseis depending
[09:05] you can increase the D noiseis depending
[09:05] you can increase the D noiseis depending on the image, maybe 0.3 or 0.4.
[09:09] on the image, maybe 0.3 or 0.4.
[09:09] on the image, maybe 0.3 or 0.4. But be careful not to go too high
[09:11] But be careful not to go too high
[09:11] But be careful not to go too high because the tiles will start to show up
[09:14] because the tiles will start to show up
[09:14] because the tiles will start to show up and you get more mistakes like here
[09:16] and you get more mistakes like here
[09:16] and you get more mistakes like here where I got some strange textures on the
[09:18] where I got some strange textures on the
[09:18] where I got some strange textures on the chin. If you want, you can try and
[09:21] chin. If you want, you can try and
[09:21] chin. If you want, you can try and bypass the tile diffusion if you have
[09:22] bypass the tile diffusion if you have
[09:22] bypass the tile diffusion if you have enough VRAMm. That way it will take the
[09:25] enough VRAMm. That way it will take the
[09:25] enough VRAMm. That way it will take the entire image at once, not in small
[09:28] entire image at once, not in small
[09:28] entire image at once, not in small pieces that get stitched back together.
[09:30] pieces that get stitched back together.
[09:30] pieces that get stitched back together. So the image is a little different now,
[09:32] So the image is a little different now,
[09:32] So the image is a little different now, but the D noiseis value is still too
[09:35] but the D noiseis value is still too
[09:35] but the D noiseis value is still too much. But again, depending on the image,
[09:38] much. But again, depending on the image,
[09:38] much. But again, depending on the image, sometimes you will get nice details,
[09:40] sometimes you will get nice details,
[09:40] sometimes you will get nice details, sometimes not so much. That's why you
[09:43] sometimes not so much. That's why you
[09:43] sometimes not so much. That's why you need to play with D noiseis. Let's try
[09:45] need to play with D noiseis. Let's try
[09:45] need to play with D noiseis. Let's try another workflow. This time, workflow 4
[09:48] another workflow. This time, workflow 4
[09:48] another workflow. This time, workflow 4 that uses a nunchaku flux mania model.
[09:52] that uses a nunchaku flux mania model.
[09:52] that uses a nunchaku flux mania model. You need nunchaku nodes for this
[09:54] You need nunchaku nodes for this
[09:54] You need nunchaku nodes for this workflow. So, make sure you check
[09:56] workflow. So, make sure you check
[09:56] workflow. So, make sure you check episode 2 to learn how to get that. And
[09:58] episode 2 to learn how to get that. And
[09:58] episode 2 to learn how to get that. And you will load the model in this node. If
[10:01] you will load the model in this node. If
[10:01] you will load the model in this node. If you have a 50 series Nvidia card, you
[10:04] you have a 50 series Nvidia card, you
[10:04] you have a 50 series Nvidia card, you download this model. If you have 40
[10:06] download this model. If you have 40
[10:06] download this model. If you have 40 series or lower, you download this
[10:09] series or lower, you download this
[10:09] series or lower, you download this model. Then you download these two clip
[10:11] model. Then you download these two clip
[10:11] model. Then you download these two clip models, the VAE and the upscaler we used
[10:14] models, the VAE and the upscaler we used
[10:14] models, the VAE and the upscaler we used earlier. So let's try and run this
[10:17] earlier. So let's try and run this
[10:17] earlier. So let's try and run this workflow for the same portrait image.
[10:19] workflow for the same portrait image.
[10:19] workflow for the same portrait image. It's a similar workflow. It just uses a
[10:22] It's a similar workflow. It just uses a
[10:22] It's a similar workflow. It just uses a flux mania model, which is a modified
[10:24] flux mania model, which is a modified
[10:24] flux mania model, which is a modified flux one dev model. So it uses a flux
[10:27] flux one dev model. So it uses a flux
[10:27] flux one dev model. So it uses a flux workflow. Notice here since we use
[10:30] workflow. Notice here since we use
[10:30] workflow. Notice here since we use different schedulers and samplers, the D
[10:32] different schedulers and samplers, the D
[10:32] different schedulers and samplers, the D noiseis is quite high. So you work more
[10:35] noiseis is quite high. So you work more
[10:35] noiseis is quite high. So you work more with values between 0.8 to 0.9 for this
[10:39] with values between 0.8 to 0.9 for this
[10:39] with values between 0.8 to 0.9 for this workflow. And let's check the results.
[10:41] workflow. And let's check the results.
[10:41] workflow. And let's check the results. It came out quite nice in this case. It
[10:44] It came out quite nice in this case. It
[10:44] It came out quite nice in this case. It actually fixed the skin texture and the
[10:46] actually fixed the skin texture and the
[10:46] actually fixed the skin texture and the image is similar to the original, but of
[10:48] image is similar to the original, but of
[10:48] image is similar to the original, but of course we have only a 2x upscale like
[10:51] course we have only a 2x upscale like
[10:51] course we have only a 2x upscale like you see here. But you can add another
[10:53] you see here. But you can add another
[10:53] you see here. But you can add another upscale with a model if you want to make
[10:55] upscale with a model if you want to make
[10:55] upscale with a model if you want to make it larger now that it has more details.
[10:58] it larger now that it has more details.
[10:58] it larger now that it has more details. Or you can increase the value here to
[11:00] Or you can increase the value here to
[11:00] Or you can increase the value here to 0.75
[11:02] 0.75
[11:02] 0.75 or even one, but it will be much slower
[11:05] or even one, but it will be much slower
[11:05] or even one, but it will be much slower or might crash. But it's worth a try.
[11:08] or might crash. But it's worth a try.
[11:08] or might crash. But it's worth a try. Now let's try a different type of
[11:10] Now let's try a different type of
[11:10] Now let's try a different type of workflow and upscale. Open the fifth
[11:12] workflow and upscale. Open the fifth
[11:12] workflow and upscale. Open the fifth workflow which uses seedvr two nodes.
[11:16] workflow which uses seedvr two nodes.
[11:16] workflow which uses seedvr two nodes. You already have it if you did the
[11:18] You already have it if you did the
[11:18] You already have it if you did the update like I showed you in the
[11:19] update like I showed you in the
[11:19] update like I showed you in the beginning. And if you have the easy
[11:21] beginning. And if you have the easy
[11:21] beginning. And if you have the easy installer, but if you don't have it, go
[11:24] installer, but if you don't have it, go
[11:24] installer, but if you don't have it, go to manager, then custom nodes manager.
[11:27] to manager, then custom nodes manager.
[11:27] to manager, then custom nodes manager. Search for seed and install this node
[11:30] Search for seed and install this node
[11:30] Search for seed and install this node with this title created by this author.
[11:33] with this title created by this author.
[11:33] with this title created by this author. Let's check this workflow.
[11:35] Let's check this workflow.
[11:35] Let's check this workflow. First, we load the image we want to
[11:37] First, we load the image we want to
[11:37] First, we load the image we want to upscale. Then we have three nodes that
[11:39] upscale. Then we have three nodes that
[11:39] upscale. Then we have three nodes that come with the seedvr two node pack. One
[11:42] come with the seedvr two node pack. One
[11:42] come with the seedvr two node pack. One loads the model, one loads the VAE, and
[11:45] loads the model, one loads the VAE, and
[11:45] loads the model, one loads the VAE, and one does the upscale. For the model, you
[11:48] one does the upscale. For the model, you
[11:48] one does the upscale. For the model, you can select one from this list. Depending
[11:51] can select one from this list. Depending
[11:51] can select one from this list. Depending on how much VRAM you have, you can try a
[11:53] on how much VRAM you have, you can try a
[11:53] on how much VRAM you have, you can try a bigger or smaller one. Keep in mind the
[11:57] bigger or smaller one. Keep in mind the
[11:57] bigger or smaller one. Keep in mind the model you select here will be downloaded
[11:59] model you select here will be downloaded
[11:59] model you select here will be downloaded automatically the first time you use it
[12:01] automatically the first time you use it
[12:01] automatically the first time you use it and it will be saved in that folder. I
[12:03] and it will be saved in that folder. I
[12:03] and it will be saved in that folder. I included a note here with the model
[12:05] included a note here with the model
[12:05] included a note here with the model names and the size of each model. If for
[12:09] names and the size of each model. If for
[12:09] names and the size of each model. If for some reason it didn't download, you can
[12:11] some reason it didn't download, you can
[12:11] some reason it didn't download, you can download it manually from one of these
[12:13] download it manually from one of these
[12:13] download it manually from one of these links and place it in that seed VR2
[12:16] links and place it in that seed VR2
[12:16] links and place it in that seed VR2 folder. I got good results with this
[12:18] folder. I got good results with this
[12:18] folder. I got good results with this model, but you might want to try smaller
[12:20] model, but you might want to try smaller
[12:20] model, but you might want to try smaller or bigger depending on your VRAMm. See
[12:23] or bigger depending on your VRAMm. See
[12:23] or bigger depending on your VRAMm. See here where it says resolution? That is
[12:25] here where it says resolution? That is
[12:25] here where it says resolution? That is where you decide the size you want for
[12:27] where you decide the size you want for
[12:27] where you decide the size you want for the shortest edge. So, right now I am
[12:29] the shortest edge. So, right now I am
[12:29] the shortest edge. So, right now I am recording and I also have some of the
[12:31] recording and I also have some of the
[12:31] recording and I also have some of the previous models loaded in memory since I
[12:33] previous models loaded in memory since I
[12:33] previous models loaded in memory since I tested quite a few and it might crash if
[12:36] tested quite a few and it might crash if
[12:36] tested quite a few and it might crash if it's too big. Yep, just like I expected.
[12:39] it's too big. Yep, just like I expected.
[12:39] it's too big. Yep, just like I expected. This beautiful error tells you that you
[12:41] This beautiful error tells you that you
[12:41] This beautiful error tells you that you don't have enough VRAM. Uh, [sighs]
[12:44] don't have enough VRAM. Uh, [sighs]
[12:44] don't have enough VRAM. Uh, [sighs] that hurts.
[12:47] that hurts.
[12:47] that hurts. Let's see what we can do. I will unload
[12:49] Let's see what we can do. I will unload
[12:49] Let's see what we can do. I will unload the models using those two penguin
[12:51] the models using those two penguin
[12:51] the models using those two penguin icons. After that, it will probably
[12:53] icons. After that, it will probably
[12:53] icons. After that, it will probably work, but just in case, let's make it
[12:56] work, but just in case, let's make it
[12:56] work, but just in case, let's make it smaller and try again. Now, it seems to
[12:58] smaller and try again. Now, it seems to
[12:58] smaller and try again. Now, it seems to work. So, let's compare. It made the
[13:01] work. So, let's compare. It made the
[13:01] work. So, let's compare. It made the image sharper and clearer. Maybe a
[13:03] image sharper and clearer. Maybe a
[13:03] image sharper and clearer. Maybe a little too sharp, but the image is
[13:05] little too sharp, but the image is
[13:05] little too sharp, but the image is consistent and bigger. Let's see what we
[13:08] consistent and bigger. Let's see what we
[13:08] consistent and bigger. Let's see what we get if we try with a different image
[13:10] get if we try with a different image
[13:10] get if we try with a different image like this woman. Everything is sharper
[13:12] like this woman. Everything is sharper
[13:12] like this woman. Everything is sharper and clearer. So, many times, this one is
[13:15] and clearer. So, many times, this one is
[13:15] and clearer. So, many times, this one is a good upscaler, but it can be slow
[13:17] a good upscaler, but it can be slow
[13:17] a good upscaler, but it can be slow depending on the model you use and the
[13:19] depending on the model you use and the
[13:19] depending on the model you use and the size you want. Still, it's a good
[13:21] size you want. Still, it's a good
[13:21] size you want. Still, it's a good workflow to have. Let's try with this
[13:24] workflow to have. Let's try with this
[13:24] workflow to have. Let's try with this helmet to see what we get. The result
[13:26] helmet to see what we get. The result
[13:26] helmet to see what we get. The result looks good, sharper, and quite nice.
[13:30] looks good, sharper, and quite nice.
[13:30] looks good, sharper, and quite nice. Let's see if we can do it bigger. I
[13:32] Let's see if we can do it bigger. I
[13:32] Let's see if we can do it bigger. I think you get better results if you use
[13:33] think you get better results if you use
[13:33] think you get better results if you use multiples of 16, but let's try something
[13:36] multiples of 16, but let's try something
[13:36] multiples of 16, but let's try something random like 3,000 and see what we get.
[13:39] random like 3,000 and see what we get.
[13:39] random like 3,000 and see what we get. So, we got a three times upscale, but I
[13:41] So, we got a three times upscale, but I
[13:41] So, we got a three times upscale, but I kind of like the two times upscale
[13:43] kind of like the two times upscale
[13:43] kind of like the two times upscale better. If you run out of VRAM, there
[13:46] better. If you run out of VRAM, there
[13:46] better. If you run out of VRAM, there are still more options you can try in
[13:48] are still more options you can try in
[13:48] are still more options you can try in these nodes. If we go to node info, you
[13:51] these nodes. If we go to node info, you
[13:51] these nodes. If we go to node info, you can see a few options like blocks to
[13:53] can see a few options like blocks to
[13:53] can see a few options like blocks to swap so it uses less VRAM but takes
[13:56] swap so it uses less VRAM but takes
[13:56] swap so it uses less VRAM but takes longer or you can use sage attention and
[14:00] longer or you can use sage attention and
[14:00] longer or you can use sage attention and other settings. You can also inspect all
[14:02] other settings. You can also inspect all
[14:02] other settings. You can also inspect all the properties for each node. I use it
[14:05] the properties for each node. I use it
[14:05] the properties for each node. I use it mostly with default settings so I don't
[14:07] mostly with default settings so I don't
[14:07] mostly with default settings so I don't really need all those options. And the
[14:09] really need all those options. And the
[14:09] really need all those options. And the workflow is quite simple. We load the
[14:12] workflow is quite simple. We load the
[14:12] workflow is quite simple. We load the image. The upscaler node loads the model
[14:14] image. The upscaler node loads the model
[14:14] image. The upscaler node loads the model and the VAE model. Then we save the
[14:17] and the VAE model. Then we save the
[14:17] and the VAE model. Then we save the image and compare it. But we also have
[14:20] image and compare it. But we also have
[14:20] image and compare it. But we also have some cool workflows that use an API and
[14:22] some cool workflows that use an API and
[14:22] some cool workflows that use an API and they are useful if you don't have enough
[14:24] they are useful if you don't have enough
[14:24] they are useful if you don't have enough VRAMm and you still want a highquality
[14:26] VRAMm and you still want a highquality
[14:26] VRAMm and you still want a highquality upscale. Let's try this Nano Banana Pro
[14:29] upscale. Let's try this Nano Banana Pro
[14:29] upscale. Let's try this Nano Banana Pro upscaler. You can see this node uses
[14:31] upscaler. You can see this node uses
[14:31] upscaler. You can see this node uses credits almost 51 credits for a single
[14:34] credits almost 51 credits for a single
[14:34] credits almost 51 credits for a single run, but you get a 4K image with this
[14:37] run, but you get a 4K image with this
[14:37] run, but you get a 4K image with this workflow. But first, you need to be
[14:39] workflow. But first, you need to be
[14:39] workflow. But first, you need to be logged in and have credits. Let's go to
[14:42] logged in and have credits. Let's go to
[14:42] logged in and have credits. Let's go to settings, then user, and use this button
[14:46] settings, then user, and use this button
[14:46] settings, then user, and use this button to sign in. I will just use Google to
[14:49] to sign in. I will just use Google to
[14:49] to sign in. I will just use Google to log in. Now that we are logged in, you
[14:51] log in. Now that we are logged in, you
[14:51] log in. Now that we are logged in, you can see a new button here that shows you
[14:53] can see a new button here that shows you
[14:53] can see a new button here that shows you how many credits you have. You can use
[14:55] how many credits you have. You can use
[14:55] how many credits you have. You can use this add credits button to add more
[14:57] this add credits button to add more
[14:57] this add credits button to add more credits. I think $5 is the minimum you
[15:00] credits. I think $5 is the minimum you
[15:00] credits. I think $5 is the minimum you can add.
[15:02] can add.
[15:02] can add. You can try different prompts here for
[15:03] You can try different prompts here for
[15:03] You can try different prompts here for the upscale, but this default prompt
[15:06] the upscale, but this default prompt
[15:06] the upscale, but this default prompt works okay. Aspect ratio is set to auto,
[15:09] works okay. Aspect ratio is set to auto,
[15:09] works okay. Aspect ratio is set to auto, so it will stay similar to your image.
[15:11] so it will stay similar to your image.
[15:11] so it will stay similar to your image. And the resolution is 4K, so it adds
[15:13] And the resolution is 4K, so it adds
[15:13] And the resolution is 4K, so it adds nice detail. But you can try 2K, which
[15:16] nice detail. But you can try 2K, which
[15:16] nice detail. But you can try 2K, which is cheaper, but I prefer 4K. Let's run
[15:20] is cheaper, but I prefer 4K. Let's run
[15:20] is cheaper, but I prefer 4K. Let's run this workflow. And then we need to wait
[15:22] this workflow. And then we need to wait
[15:22] this workflow. And then we need to wait 1 to 2 minutes until it finishes and we
[15:24] 1 to 2 minutes until it finishes and we
[15:24] 1 to 2 minutes until it finishes and we get a response from the server. And
[15:26] get a response from the server. And
[15:26] get a response from the server. And let's see what we got 2 minutes later.
[15:28] let's see what we got 2 minutes later.
[15:28] let's see what we got 2 minutes later. Look at these details. When other
[15:30] Look at these details. When other
[15:30] Look at these details. When other workflows fail, I use a few credits to
[15:33] workflows fail, I use a few credits to
[15:33] workflows fail, I use a few credits to get this nice upscale with Nano Banana
[15:35] get this nice upscale with Nano Banana
[15:35] get this nice upscale with Nano Banana Pro. Even if there are cases where the
[15:37] Pro. Even if there are cases where the
[15:37] Pro. Even if there are cases where the upscale is not perfect, most of the time
[15:40] upscale is not perfect, most of the time
[15:40] upscale is not perfect, most of the time I get great results with it better than
[15:42] I get great results with it better than
[15:42] I get great results with it better than with the free models. But there are
[15:45] with the free models. But there are
[15:45] with the free models. But there are cases when you don't need it to be
[15:47] cases when you don't need it to be
[15:47] cases when you don't need it to be exactly identical with all the
[15:49] exactly identical with all the
[15:49] exactly identical with all the imperfections. You just need a similar
[15:51] imperfections. You just need a similar
[15:51] imperfections. You just need a similar version that is bigger and nicer. For
[15:54] version that is bigger and nicer. For
[15:54] version that is bigger and nicer. For that, I like to use another paid node
[15:56] that, I like to use another paid node
[15:56] that, I like to use another paid node that uses the recraft model and is more
[15:59] that uses the recraft model and is more
[15:59] that uses the recraft model and is more creative. It's a simple node with no
[16:01] creative. It's a simple node with no
[16:01] creative. It's a simple node with no settings. It takes around 53 credits and
[16:04] settings. It takes around 53 credits and
[16:04] settings. It takes around 53 credits and all it does is a creative upscale of the
[16:07] all it does is a creative upscale of the
[16:07] all it does is a creative upscale of the current image. Sometimes it can be a
[16:09] current image. Sometimes it can be a
[16:09] current image. Sometimes it can be a little slower than Nano Banana, but
[16:11] little slower than Nano Banana, but
[16:11] little slower than Nano Banana, but usually the waiting time is 1 to 3
[16:14] usually the waiting time is 1 to 3
[16:14] usually the waiting time is 1 to 3 minutes. And the result is this. We got
[16:16] minutes. And the result is this. We got
[16:16] minutes. And the result is this. We got a clean variation of this image that has
[16:19] a clean variation of this image that has
[16:19] a clean variation of this image that has nice details and looks quite realistic.
[16:23] nice details and looks quite realistic.
[16:23] nice details and looks quite realistic. Let's try it also with this old man to
[16:25] Let's try it also with this old man to
[16:26] Let's try it also with this old man to see what we can get since it has a lot
[16:28] see what we can get since it has a lot
[16:28] see what we can get since it has a lot of details and we can see what kind of
[16:29] of details and we can see what kind of
[16:30] of details and we can see what kind of variation we get. And this is the
[16:32] variation we get. And this is the
[16:32] variation we get. And this is the result. It has some imperfections in the
[16:35] result. It has some imperfections in the
[16:35] result. It has some imperfections in the white background, but the rest is quite
[16:37] white background, but the rest is quite
[16:37] white background, but the rest is quite incredible. The details it adds and the
[16:40] incredible. The details it adds and the
[16:40] incredible. The details it adds and the nice textures.
[16:43] nice textures.
[16:43] nice textures. So, let's recap really quick. The first
[16:45] So, let's recap really quick. The first
[16:45] So, let's recap really quick. The first workflow just loads an image and it
[16:48] workflow just loads an image and it
[16:48] workflow just loads an image and it makes it bigger without using any model.
[16:50] makes it bigger without using any model.
[16:50] makes it bigger without using any model. The second workflow upscales an image
[16:53] The second workflow upscales an image
[16:53] The second workflow upscales an image using a model, but no diffusion happens.
[16:56] using a model, but no diffusion happens.
[16:56] using a model, but no diffusion happens. You can try different models and you can
[16:58] You can try different models and you can
[16:58] You can try different models and you can control how much to upscale from here.
[17:01] control how much to upscale from here.
[17:01] control how much to upscale from here. You can upscale images using an image to
[17:03] You can upscale images using an image to
[17:03] You can upscale images using an image to image workflow like Z image. You make
[17:06] image workflow like Z image. You make
[17:06] image workflow like Z image. You make the image larger before it enters the K
[17:09] the image larger before it enters the K
[17:09] the image larger before it enters the K sampler and it will generate a new image
[17:11] sampler and it will generate a new image
[17:11] sampler and it will generate a new image depending on the D noiseis settings.
[17:14] depending on the D noiseis settings.
[17:14] depending on the D noiseis settings. This workflow is similar to the previous
[17:16] This workflow is similar to the previous
[17:16] This workflow is similar to the previous one, but it uses a flux mania model and
[17:19] one, but it uses a flux mania model and
[17:19] one, but it uses a flux mania model and sometimes the results are quite nice.
[17:21] sometimes the results are quite nice.
[17:21] sometimes the results are quite nice. The seedvr2 workflow makes images quite
[17:24] The seedvr2 workflow makes images quite
[17:24] The seedvr2 workflow makes images quite sharp and it's a good workflow to have.
[17:27] sharp and it's a good workflow to have.
[17:27] sharp and it's a good workflow to have. The paid ones are quite good, like Nano
[17:30] The paid ones are quite good, like Nano
[17:30] The paid ones are quite good, like Nano Banana Pro, which I use most of the time
[17:33] Banana Pro, which I use most of the time
[17:33] Banana Pro, which I use most of the time when I want a good quality upscale. It's
[17:35] when I want a good quality upscale. It's
[17:36] when I want a good quality upscale. It's quite expensive, but at least you get
[17:37] quite expensive, but at least you get
[17:38] quite expensive, but at least you get nice results. And when I want something
[17:41] nice results. And when I want something
[17:41] nice results. And when I want something more creative, I use the Recraft
[17:43] more creative, I use the Recraft
[17:44] more creative, I use the Recraft workflow. I tested quite a few paid ones
[17:46] workflow. I tested quite a few paid ones
[17:46] workflow. I tested quite a few paid ones from the official workflows, but I think
[17:49] from the official workflows, but I think
[17:49] from the official workflows, but I think these two are worth the money. The rest
[17:51] these two are worth the money. The rest
[17:51] these two are worth the money. The rest kind of do a similar upscale to free
[17:53] kind of do a similar upscale to free
[17:53] kind of do a similar upscale to free models, so they don't really worth it.
[17:55] models, so they don't really worth it.
[17:55] models, so they don't really worth it. Here is another test with a different
[17:57] Here is another test with a different
[17:57] Here is another test with a different image using the workflows I use the
[17:59] image using the workflows I use the
[17:59] image using the workflows I use the most. The Z image workflow sometimes
[18:02] most. The Z image workflow sometimes
[18:02] most. The Z image workflow sometimes works, but sometimes it kind of messes
[18:04] works, but sometimes it kind of messes
[18:04] works, but sometimes it kind of messes up textures, so I don't use it that
[18:06] up textures, so I don't use it that
[18:06] up textures, so I don't use it that often, but it can help with realistic
[18:09] often, but it can help with realistic
[18:09] often, but it can help with realistic images sometimes because of those
[18:10] images sometimes because of those
[18:10] images sometimes because of those imperfections. The Nunchaku Flux Mania
[18:13] imperfections. The Nunchaku Flux Mania
[18:13] imperfections. The Nunchaku Flux Mania workflow I use quite a lot. You just
[18:15] workflow I use quite a lot. You just
[18:16] workflow I use quite a lot. You just need to find the right seed and the
[18:17] need to find the right seed and the
[18:17] need to find the right seed and the right D noiseis setting. Seed VR2 is
[18:20] right D noiseis setting. Seed VR2 is
[18:20] right D noiseis setting. Seed VR2 is also quite good, but for some images it
[18:22] also quite good, but for some images it
[18:22] also quite good, but for some images it can make them too sharp. You can try
[18:24] can make them too sharp. You can try
[18:24] can make them too sharp. You can try different models and it's possible some
[18:27] different models and it's possible some
[18:27] different models and it's possible some are less sharp. For example, with the 3B
[18:30] are less sharp. For example, with the 3B
[18:30] are less sharp. For example, with the 3B model, I got less sharp results. And
[18:32] model, I got less sharp results. And
[18:32] model, I got less sharp results. And Nano Banana Pro, if you can afford it,
[18:35] Nano Banana Pro, if you can afford it,
[18:35] Nano Banana Pro, if you can afford it, gives good results most of the time.
[18:37] gives good results most of the time.
[18:37] gives good results most of the time. Let's hope that over time we get smarter
[18:39] Let's hope that over time we get smarter
[18:39] Let's hope that over time we get smarter free models similar to Nano Banana Pro.
[18:43] free models similar to Nano Banana Pro.
[18:43] free models similar to Nano Banana Pro. And that is all for today.
[18:45] And that is all for today.
[18:45] And that is all for today. I hope it helps you make bigger images
[18:47] I hope it helps you make bigger images
[18:47] I hope it helps you make bigger images with more details. Don't forget to like
[18:49] with more details. Don't forget to like
[18:49] with more details. Don't forget to like and comment to help with the YouTube
[18:51] and comment to help with the YouTube
[18:51] and comment to help with the YouTube algorithm.
[18:53] algorithm.
[18:53] algorithm. Some of you said you hate the songs at
[18:55] Some of you said you hate the songs at
[18:55] Some of you said you hate the songs at [music and singing] the end. But the
[18:56] [music and singing] the end. But the
[18:56] [music and singing] the end. But the tutorial is over. So you can turn it off
[18:58] tutorial is over. So you can turn it off
[18:58] tutorial is over. So you can turn it off if you don't like it. Turn it off.
[19:01] if you don't like it. Turn it off.
[19:01] if you don't like it. Turn it off. [music and singing] Thank you legends
[19:02] [music and singing] Thank you legends
[19:02] [music and singing] Thank you legends legends and everyone who subscribed to
[19:04] legends and everyone who subscribed to
[19:04] legends and everyone who subscribed to membership membership membership. Have a
[19:06] membership membership membership. Have a
[19:06] membership membership membership. Have a great day. Great day. And I will see you
[19:08] great day. Great day. And I will see you
[19:08] great day. Great day. And I will see you [music] on Discord. Discord.
[19:14] [music]
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-tzi3s2qf` — delete when done._
