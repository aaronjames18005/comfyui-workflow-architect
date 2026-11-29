[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-mvzg9rj0
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=Mjbl-ll-OSo
- **Title:** ComfyUI INT8 Performance Boost! Boogu, Krea2 & Z-Image (Ep25)
- **Uploader:** pixaroma
- **Duration:** 21:45 (1305.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1179 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Welcome to another ComfyUI episode.
[00:02] Welcome to another ComfyUI episode.
[00:02] Welcome to another ComfyUI episode. Today, I am testing different INT8
[00:04] Today, I am testing different INT8
[00:04] Today, I am testing different INT8 format models. First, I will test a new
[00:07] format models. First, I will test a new
[00:07] format models. First, I will test a new model called Bubu. Then, I will test
[00:09] model called Bubu. Then, I will test
[00:09] model called Bubu. Then, I will test more models like Korea 2 and others. I
[00:12] more models like Korea 2 and others. I
[00:12] more models like Korea 2 and others. I will also show new node updates like
[00:15] will also show new node updates like
[00:15] will also show new node updates like saving images to any folder. Recently,
[00:18] saving images to any folder. Recently,
[00:18] saving images to any folder. Recently, INT8 support was added to ComfyUI. And
[00:20] INT8 support was added to ComfyUI. And
[00:20] INT8 support was added to ComfyUI. And this is exciting because it can make
[00:22] this is exciting because it can make
[00:22] this is exciting because it can make some large models run faster while using
[00:24] some large models run faster while using
[00:24] some large models run faster while using less VRAM. INT8 means the model uses
[00:27] less VRAM. INT8 means the model uses
[00:27] less VRAM. INT8 means the model uses smaller 8-bit integer numbers instead of
[00:29] smaller 8-bit integer numbers instead of
[00:29] smaller 8-bit integer numbers instead of larger formats like FP16 or BF16.
[00:33] larger formats like FP16 or BF16.
[00:33] larger formats like FP16 or BF16. Think of it like compressing the model
[00:35] Think of it like compressing the model
[00:35] Think of it like compressing the model so your GPU has less data to move
[00:37] so your GPU has less data to move
[00:37] so your GPU has less data to move around. Compared to FP8, INT8 is
[00:40] around. Compared to FP8, INT8 is
[00:40] around. Compared to FP8, INT8 is different because FP8 uses 8-bit
[00:42] different because FP8 uses 8-bit
[00:42] different because FP8 uses 8-bit floating-point numbers while INT8 uses
[00:45] floating-point numbers while INT8 uses
[00:45] floating-point numbers while INT8 uses 8-bit whole numbers. FP8 is often very
[00:48] 8-bit whole numbers. FP8 is often very
[00:48] 8-bit whole numbers. FP8 is often very good for AI models, but INT8 can
[00:51] good for AI models, but INT8 can
[00:51] good for AI models, but INT8 can sometimes be faster when the model and
[00:53] sometimes be faster when the model and
[00:53] sometimes be faster when the model and GPU support it properly. So, INT8 is not
[00:56] GPU support it properly. So, INT8 is not
[00:56] GPU support it properly. So, INT8 is not always better, but with the right setup,
[00:58] always better, but with the right setup,
[00:58] always better, but with the right setup, it can give faster generations, lower
[01:01] it can give faster generations, lower
[01:01] it can give faster generations, lower VRAM use, and still keep good image
[01:03] VRAM use, and still keep good image
[01:03] VRAM use, and still keep good image quality. In this tutorial, I will show
[01:06] quality. In this tutorial, I will show
[01:06] quality. In this tutorial, I will show you how it works and how to use it in
[01:08] you how it works and how to use it in
[01:08] you how it works and how to use it in ComfyUI.
[01:10] ComfyUI.
[01:10] ComfyUI. Because this is new, we need to update
[01:12] Because this is new, we need to update
[01:12] Because this is new, we need to update some things to make it work or the
[01:14] some things to make it work or the
[01:14] some things to make it work or the models will not be recognized. I will
[01:16] models will not be recognized. I will
[01:16] models will not be recognized. I will update Easy Installer first so I also
[01:19] update Easy Installer first so I also
[01:19] update Easy Installer first so I also get the updated Pixel-a-Roma nodes. If
[01:21] get the updated Pixel-a-Roma nodes. If
[01:21] get the updated Pixel-a-Roma nodes. If you do not have Easy Installer
[01:23] you do not have Easy Installer
[01:23] you do not have Easy Installer installed, just update the Pixel-a-Roma
[01:25] installed, just update the Pixel-a-Roma
[01:25] installed, just update the Pixel-a-Roma nodes manually. Then, we need to update
[01:27] nodes manually. Then, we need to update
[01:27] nodes manually. Then, we need to update ComfyUI. I will show you in a moment
[01:29] ComfyUI. I will show you in a moment
[01:29] ComfyUI. I will show you in a moment what version I have that worked for me.
[01:32] what version I have that worked for me.
[01:32] what version I have that worked for me. Then, you can start ComfyUI however you
[01:33] Then, you can start ComfyUI however you
[01:33] Then, you can start ComfyUI however you want. If you use Easy Installer, you
[01:36] want. If you use Easy Installer, you
[01:36] want. If you use Easy Installer, you have the launcher. So, now that ComfyUI
[01:38] have the launcher. So, now that ComfyUI
[01:38] have the launcher. So, now that ComfyUI has started, let me show you what
[01:40] has started, let me show you what
[01:40] has started, let me show you what version I have by adding a version check
[01:42] version I have by adding a version check
[01:42] version I have by adding a version check Pixel-a-Roma node in the workflow. You
[01:44] Pixel-a-Roma node in the workflow. You
[01:44] Pixel-a-Roma node in the workflow. You can see my ComfyUI version is 0.27.
[01:47] can see my ComfyUI version is 0.27.
[01:47] can see my ComfyUI version is 0.27. So, if you have that or newer, it should
[01:49] So, if you have that or newer, it should
[01:49] So, if you have that or newer, it should work okay. Since my nodes use
[01:52] work okay. Since my nodes use
[01:52] work okay. Since my nodes use JavaScript, I suggest using this
[01:54] JavaScript, I suggest using this
[01:54] JavaScript, I suggest using this shortcut after the update. Control +
[01:56] shortcut after the update. Control +
[01:56] shortcut after the update. Control + Shift + R. That should clear the cache.
[02:00] Shift + R. That should clear the cache.
[02:00] Shift + R. That should clear the cache. But, if the Pixel Roma nodes are still
[02:01] But, if the Pixel Roma nodes are still
[02:01] But, if the Pixel Roma nodes are still missing buttons and do not look how they
[02:03] missing buttons and do not look how they
[02:03] missing buttons and do not look how they should, you can press F12 and go to the
[02:07] should, you can press F12 and go to the
[02:07] should, you can press F12 and go to the network tab. Then, check the option
[02:09] network tab. Then, check the option
[02:09] network tab. Then, check the option called disable cache and refresh again
[02:12] called disable cache and refresh again
[02:12] called disable cache and refresh again while that window is open. That should
[02:14] while that window is open. That should
[02:14] while that window is open. That should fix any old cache that prevented my
[02:16] fix any old cache that prevented my
[02:16] fix any old cache that prevented my nodes from showing correctly. After
[02:18] nodes from showing correctly. After
[02:18] nodes from showing correctly. After that, you can close that window and
[02:20] that, you can close that window and
[02:20] that, you can close that window and everything should be okay.
[02:22] everything should be okay.
[02:22] everything should be okay. You should have this version or a newer
[02:23] You should have this version or a newer
[02:23] You should have this version or a newer version of the Pixel Roma nodes to get
[02:25] version of the Pixel Roma nodes to get
[02:25] version of the Pixel Roma nodes to get access to the new nodes I made. But,
[02:28] access to the new nodes I made. But,
[02:28] access to the new nodes I made. But, enough talking. Let me test some things.
[02:31] enough talking. Let me test some things.
[02:31] enough talking. Let me test some things. Get your workflows for free and place
[02:33] Get your workflows for free and place
[02:33] Get your workflows for free and place them in the workflows folder, and you
[02:35] them in the workflows folder, and you
[02:35] them in the workflows folder, and you should have everything nicely organized.
[02:37] should have everything nicely organized.
[02:37] should have everything nicely organized. We have a few to test today. Let me
[02:39] We have a few to test today. Let me
[02:39] We have a few to test today. Let me start with the BooGoo model.
[02:41] start with the BooGoo model.
[02:41] start with the BooGoo model. First, I will try the BooGoo image model
[02:44] First, I will try the BooGoo image model
[02:44] First, I will try the BooGoo image model that lets us generate images from text.
[02:46] that lets us generate images from text.
[02:46] that lets us generate images from text. It is quite a simple workflow, like we
[02:49] It is quite a simple workflow, like we
[02:49] It is quite a simple workflow, like we got used to with other models.
[02:51] got used to with other models.
[02:51] got used to with other models. You have everything you need to run the
[02:53] You have everything you need to run the
[02:53] You have everything you need to run the workflow inside the Pixel Roma node.
[02:55] workflow inside the Pixel Roma node.
[02:55] workflow inside the Pixel Roma node. You can see that now, instead of having
[02:57] You can see that now, instead of having
[02:57] You can see that now, instead of having FP8 in the name like we usually use, it
[03:00] FP8 in the name like we usually use, it
[03:00] FP8 in the name like we usually use, it has INT8 and sometimes ConvRot. ConvRot
[03:04] has INT8 and sometimes ConvRot. ConvRot
[03:04] has INT8 and sometimes ConvRot. ConvRot stands for convolution rotation, a
[03:06] stands for convolution rotation, a
[03:06] stands for convolution rotation, a special rotation method that helps keep
[03:08] special rotation method that helps keep
[03:08] special rotation method that helps keep the quality better after quantization.
[03:11] the quality better after quantization.
[03:11] the quality better after quantization. If we look for more versions here, you
[03:13] If we look for more versions here, you
[03:13] If we look for more versions here, you can see there are quite a few with
[03:14] can see there are quite a few with
[03:14] can see there are quite a few with different numbers.
[03:16] different numbers.
[03:16] different numbers. There is also an edit model that we will
[03:17] There is also an edit model that we will
[03:18] There is also an edit model that we will see later, plus base and turbo versions.
[03:21] see later, plus base and turbo versions.
[03:21] see later, plus base and turbo versions. Today, I am using this turbo hotfix INT8
[03:24] Today, I am using this turbo hotfix INT8
[03:24] Today, I am using this turbo hotfix INT8 ConvRot version.
[03:25] ConvRot version.
[03:25] ConvRot version. Use the buttons to download the models.
[03:28] Use the buttons to download the models.
[03:28] Use the buttons to download the models. So, let's say I download this one. Then,
[03:30] So, let's say I download this one. Then,
[03:30] So, let's say I download this one. Then, I go to the ComfyUI folder and the
[03:32] I go to the ComfyUI folder and the
[03:32] I go to the ComfyUI folder and the models folder.
[03:33] models folder.
[03:33] models folder. I look for diffusion models, and there I
[03:35] I look for diffusion models, and there I
[03:35] I look for diffusion models, and there I created a folder called BooGoo to keep
[03:38] created a folder called BooGoo to keep
[03:38] created a folder called BooGoo to keep things organized. Then, I save the model
[03:40] things organized. Then, I save the model
[03:40] things organized. Then, I save the model there.
[03:41] there.
[03:41] there. Then, you repeat the steps for clip and
[03:42] Then, you repeat the steps for clip and
[03:42] Then, you repeat the steps for clip and place it in text encoders, and then
[03:44] place it in text encoders, and then
[03:45] place it in text encoders, and then place the VAE model in the VAE folder.
[03:48] place the VAE model in the VAE folder.
[03:48] place the VAE model in the VAE folder. After the download is finished, press
[03:50] After the download is finished, press
[03:50] After the download is finished, press the R key to refresh the node
[03:51] the R key to refresh the node
[03:51] the R key to refresh the node definitions, so the nodes can see the
[03:53] definitions, so the nodes can see the
[03:53] definitions, so the nodes can see the models.
[03:54] models.
[03:54] models. This workflow uses only one custom node,
[03:57] This workflow uses only one custom node,
[03:57] This workflow uses only one custom node, the Pixai Roma nodes.
[03:59] the Pixai Roma nodes.
[03:59] the Pixai Roma nodes. Then you can select the models in the
[04:00] Then you can select the models in the
[04:00] Then you can select the models in the node, and everything should work.
[04:03] node, and everything should work.
[04:03] node, and everything should work. So, we have three models added, then the
[04:05] So, we have three models added, then the
[04:05] So, we have three models added, then the prompt.
[04:06] prompt.
[04:06] prompt. Long, detailed prompts work nicely.
[04:09] Long, detailed prompts work nicely.
[04:09] Long, detailed prompts work nicely. I added a resolution Pixai Roma node
[04:11] I added a resolution Pixai Roma node
[04:11] I added a resolution Pixai Roma node here, so you can easily select the size
[04:13] here, so you can easily select the size
[04:13] here, so you can easily select the size and ratio, but you can remove it and add
[04:16] and ratio, but you can remove it and add
[04:16] and ratio, but you can remove it and add the values manually if you want. I also
[04:18] the values manually if you want. I also
[04:18] the values manually if you want. I also have a random seed here.
[04:20] have a random seed here.
[04:20] have a random seed here. I will talk about it in a minute, so let
[04:22] I will talk about it in a minute, so let
[04:22] I will talk about it in a minute, so let me run the workflow.
[04:23] me run the workflow.
[04:23] me run the workflow. While it runs, you can see I changed
[04:25] While it runs, you can see I changed
[04:25] While it runs, you can see I changed this timer a little, and it shows how
[04:27] this timer a little, and it shows how
[04:27] this timer a little, and it shows how much time it takes to run the workflow.
[04:30] much time it takes to run the workflow.
[04:30] much time it takes to run the workflow. With in eight models, the first run is
[04:32] With in eight models, the first run is
[04:32] With in eight models, the first run is slower, and after that, it is much
[04:34] slower, and after that, it is much
[04:34] slower, and after that, it is much faster.
[04:35] faster.
[04:35] faster. So, it took 12 seconds on my 24 GB VRAM
[04:38] So, it took 12 seconds on my 24 GB VRAM
[04:38] So, it took 12 seconds on my 24 GB VRAM card the first time, and the quality is
[04:40] card the first time, and the quality is
[04:41] card the first time, and the quality is similar to Z image turbo, but it is
[04:43] similar to Z image turbo, but it is
[04:43] similar to Z image turbo, but it is better with text generation than Z
[04:45] better with text generation than Z
[04:45] better with text generation than Z image.
[04:46] image.
[04:46] image. If I run it a second time, you can see
[04:48] If I run it a second time, you can see
[04:48] If I run it a second time, you can see it takes 2 seconds. So, it is quite
[04:50] it takes 2 seconds. So, it is quite
[04:50] it takes 2 seconds. So, it is quite fast. I am also recording now, but it
[04:53] fast. I am also recording now, but it
[04:53] fast. I am also recording now, but it can take under 2 seconds when I am not
[04:55] can take under 2 seconds when I am not
[04:55] can take under 2 seconds when I am not recording, so it is quite fast. You can
[04:58] recording, so it is quite fast. You can
[04:58] recording, so it is quite fast. You can play with different sizes and ratios to
[05:00] play with different sizes and ratios to
[05:00] play with different sizes and ratios to see how it works, but sometimes, when
[05:03] see how it works, but sometimes, when
[05:03] see how it works, but sometimes, when the image is too big, it can start
[05:05] the image is too big, it can start
[05:05] the image is too big, it can start duplicating things or introduce some
[05:07] duplicating things or introduce some
[05:07] duplicating things or introduce some artifacts.
[05:08] artifacts.
[05:08] artifacts. In this case, it was kind of okay, but
[05:11] In this case, it was kind of okay, but
[05:11] In this case, it was kind of okay, but let me show you what happens when I use
[05:13] let me show you what happens when I use
[05:13] let me show you what happens when I use this size. That is double the size that
[05:16] this size. That is double the size that
[05:16] this size. That is double the size that the model was usually trained on. You
[05:18] the model was usually trained on. You
[05:18] the model was usually trained on. You will see it starts to duplicate things
[05:20] will see it starts to duplicate things
[05:20] will see it starts to duplicate things like heads, people, or objects, so I
[05:23] like heads, people, or objects, so I
[05:23] like heads, people, or objects, so I would not make the image too big.
[05:25] would not make the image too big.
[05:25] would not make the image too big. You can use an upscaler after if you
[05:27] You can use an upscaler after if you
[05:27] You can use an upscaler after if you want it bigger.
[05:28] want it bigger.
[05:28] want it bigger. For this size, you should get consistent
[05:30] For this size, you should get consistent
[05:30] For this size, you should get consistent images that look okay and run quite
[05:33] images that look okay and run quite
[05:33] images that look okay and run quite fast. These are the settings I used for
[05:35] fast. These are the settings I used for
[05:35] fast. These are the settings I used for the case sampler.
[05:36] the case sampler.
[05:36] the case sampler. It only needs four steps, and the CFG is
[05:39] It only needs four steps, and the CFG is
[05:39] It only needs four steps, and the CFG is set to one for this turbo version, so we
[05:41] set to one for this turbo version, so we
[05:41] set to one for this turbo version, so we cannot use negative prompts.
[05:43] cannot use negative prompts.
[05:43] cannot use negative prompts. You can see the run timer is different
[05:45] You can see the run timer is different
[05:45] You can see the run timer is different now. It is smaller, and I removed the
[05:48] now. It is smaller, and I removed the
[05:48] now. It is smaller, and I removed the title and other things, so it is more
[05:50] title and other things, so it is more
[05:50] title and other things, so it is more minimalist. Those titles are very
[05:52] minimalist. Those titles are very
[05:52] minimalist. Those titles are very stubborn and hard to remove, but it
[05:54] stubborn and hard to remove, but it
[05:54] stubborn and hard to remove, but it worked eventually.
[05:56] worked eventually.
[05:56] worked eventually. So now, when you add a run timer, it
[05:58] So now, when you add a run timer, it
[05:58] So now, when you add a run timer, it only shows that clock without the node
[06:00] only shows that clock without the node
[06:00] only shows that clock without the node title and body. You can move it wherever
[06:02] title and body. You can move it wherever
[06:02] title and body. You can move it wherever you want.
[06:03] you want.
[06:04] you want. You can still right-click on it and
[06:05] You can still right-click on it and
[06:05] You can still right-click on it and choose run timer settings. You can try
[06:07] choose run timer settings. You can try
[06:07] choose run timer settings. You can try different colors or play with decimals
[06:09] different colors or play with decimals
[06:09] different colors or play with decimals if you want to see the time more
[06:11] if you want to see the time more
[06:11] if you want to see the time more accurately. But for me, minutes and
[06:13] accurately. But for me, minutes and
[06:13] accurately. But for me, minutes and seconds are okay.
[06:15] seconds are okay.
[06:15] seconds are okay. You will also notice that the seed Pix a
[06:17] You will also notice that the seed Pix a
[06:17] You will also notice that the seed Pix a Roma node looks different. You can
[06:19] Roma node looks different. You can
[06:19] Roma node looks different. You can right-click on it now and get more
[06:20] right-click on it now and get more
[06:20] right-click on it now and get more settings for it. So, when I add a new
[06:23] settings for it. So, when I add a new
[06:23] settings for it. So, when I add a new seed node, you can see that by default,
[06:25] seed node, you can see that by default,
[06:25] seed node, you can see that by default, it is different and larger.
[06:27] it is different and larger.
[06:27] it is different and larger. Some people prefer that, and some want a
[06:29] Some people prefer that, and some want a
[06:29] Some people prefer that, and some want a smaller version, so now there are two
[06:31] smaller version, so now there are two
[06:31] smaller version, so now there are two versions in one. If you want to make it
[06:34] versions in one. If you want to make it
[06:34] versions in one. If you want to make it smaller, you can right-click on it and
[06:36] smaller, you can right-click on it and
[06:36] smaller, you can right-click on it and select seed compact size. Now, it is
[06:39] select seed compact size. Now, it is
[06:39] select seed compact size. Now, it is more minimalist. If you like it bigger,
[06:41] more minimalist. If you like it bigger,
[06:41] more minimalist. If you like it bigger, you can right-click and select full
[06:43] you can right-click and select full
[06:43] you can right-click and select full size.
[06:44] size.
[06:44] size. Let me right-click again.
[06:45] Let me right-click again.
[06:45] Let me right-click again. And this time I will select seed
[06:47] And this time I will select seed
[06:47] And this time I will select seed settings. Here you have the settings for
[06:49] settings. Here you have the settings for
[06:49] settings. Here you have the settings for this node. So, it can be full or
[06:51] this node. So, it can be full or
[06:51] this node. So, it can be full or compact, but you also have global
[06:53] compact, but you also have global
[06:53] compact, but you also have global settings for all new nodes you add from
[06:55] settings for all new nodes you add from
[06:55] settings for all new nodes you add from now on.
[06:56] now on.
[06:56] now on. So, I can select compact and click
[06:58] So, I can select compact and click
[06:58] So, I can select compact and click anywhere on the canvas to close that
[07:00] anywhere on the canvas to close that
[07:00] anywhere on the canvas to close that window. Now, when I add a new seed Pix a
[07:02] window. Now, when I add a new seed Pix a
[07:02] window. Now, when I add a new seed Pix a Roma node, it is already in the compact
[07:05] Roma node, it is already in the compact
[07:05] Roma node, it is already in the compact version by default, so you can use the
[07:07] version by default, so you can use the
[07:07] version by default, so you can use the version you prefer.
[07:08] version you prefer.
[07:08] version you prefer. For the buttons, it has pretty much all
[07:10] For the buttons, it has pretty much all
[07:10] For the buttons, it has pretty much all the buttons except the use last seed
[07:12] the buttons except the use last seed
[07:12] the buttons except the use last seed button in compact version. The random
[07:14] button in compact version. The random
[07:14] button in compact version. The random button is only the letter R here.
[07:17] button is only the letter R here.
[07:17] button is only the letter R here. Fixed is the letter F, and new fixed
[07:19] Fixed is the letter F, and new fixed
[07:19] Fixed is the letter F, and new fixed random is the letter N, which you can
[07:21] random is the letter N, which you can
[07:21] random is the letter N, which you can click to get new seeds.
[07:23] click to get new seeds.
[07:23] click to get new seeds. Instead of a copy button, you can hover
[07:25] Instead of a copy button, you can hover
[07:25] Instead of a copy button, you can hover over the seed, and you get that copy
[07:27] over the seed, and you get that copy
[07:27] over the seed, and you get that copy button that lets you copy the seed.
[07:29] button that lets you copy the seed.
[07:30] button that lets you copy the seed. So, I hope you like the new changes and
[07:31] So, I hope you like the new changes and
[07:31] So, I hope you like the new changes and find them useful.
[07:33] find them useful.
[07:33] find them useful. Another node that you have kept asking
[07:34] Another node that you have kept asking
[07:34] Another node that you have kept asking for is a save image node that lets you
[07:37] for is a save image node that lets you
[07:37] for is a save image node that lets you save the image in any folder you want.
[07:39] save the image in any folder you want.
[07:40] save the image in any folder you want. So, after VAE decode, I will add the
[07:42] So, after VAE decode, I will add the
[07:42] So, after VAE decode, I will add the save image Pix Aroma node. Now, I can
[07:45] save image Pix Aroma node. Now, I can
[07:45] save image Pix Aroma node. Now, I can run the workflow so you can see it saved
[07:47] run the workflow so you can see it saved
[07:47] run the workflow so you can see it saved that image. It shows here, too. It might
[07:50] that image. It shows here, too. It might
[07:50] that image. It shows here, too. It might look big, but once you do the settings,
[07:52] look big, but once you do the settings,
[07:52] look big, but once you do the settings, you can use this button to make it
[07:54] you can use this button to make it
[07:54] you can use this button to make it smaller, so you only have the essential
[07:56] smaller, so you only have the essential
[07:56] smaller, so you only have the essential buttons after that. Then, you can make
[07:58] buttons after that. Then, you can make
[07:58] buttons after that. Then, you can make it big again when you want to change the
[07:59] it big again when you want to change the
[07:59] it big again when you want to change the settings.
[08:01] settings.
[08:01] settings. By default, it saves in the output
[08:03] By default, it saves in the output
[08:03] By default, it saves in the output folder, and you can preview how the
[08:05] folder, and you can preview how the
[08:05] folder, and you can preview how the image name will look. This was always
[08:07] image name will look. This was always
[08:07] image name will look. This was always confusing for me, so I decided to fix
[08:09] confusing for me, so I decided to fix
[08:09] confusing for me, so I decided to fix that. Let me clear that file name and
[08:11] that. Let me clear that file name and
[08:11] that. Let me clear that file name and click the date button. You can see it
[08:13] click the date button. You can see it
[08:13] click the date button. You can see it added the current date from when I was
[08:15] added the current date from when I was
[08:15] added the current date from when I was recording this video as the file name.
[08:17] recording this video as the file name.
[08:17] recording this video as the file name. Then, you can also add your own text
[08:19] Then, you can also add your own text
[08:19] Then, you can also add your own text after it, so you can combine multiple
[08:21] after it, so you can combine multiple
[08:21] after it, so you can combine multiple settings there to get the format you
[08:22] settings there to get the format you
[08:22] settings there to get the format you want.
[08:23] want.
[08:24] want. If you have a Pix Aroma seed node, you
[08:26] If you have a Pix Aroma seed node, you
[08:26] If you have a Pix Aroma seed node, you can add that seed number in the name,
[08:28] can add that seed number in the name,
[08:28] can add that seed number in the name, too. If you press the reset button, it
[08:31] too. If you press the reset button, it
[08:31] too. If you press the reset button, it goes back to the default, which is the
[08:33] goes back to the default, which is the
[08:33] goes back to the default, which is the text image with a date and a counter.
[08:36] text image with a date and a counter.
[08:36] text image with a date and a counter. But, what you wanted was to save to any
[08:38] But, what you wanted was to save to any
[08:38] But, what you wanted was to save to any folder on your computer, so you can
[08:40] folder on your computer, so you can
[08:40] folder on your computer, so you can click browse folder and navigate to your
[08:42] click browse folder and navigate to your
[08:42] click browse folder and navigate to your folder and select it, or you can just
[08:44] folder and select it, or you can just
[08:44] folder and select it, or you can just paste the path to the folder here.
[08:46] paste the path to the folder here.
[08:46] paste the path to the folder here. Now, when I run it, you can see the path
[08:48] Now, when I run it, you can see the path
[08:48] Now, when I run it, you can see the path is now that test folder on my desktop,
[08:50] is now that test folder on my desktop,
[08:50] is now that test folder on my desktop, and the image was saved there. I can
[08:52] and the image was saved there. I can
[08:52] and the image was saved there. I can also select all that and delete it and
[08:54] also select all that and delete it and
[08:54] also select all that and delete it and add a width and height if I want. Maybe
[08:57] add a width and height if I want. Maybe
[08:57] add a width and height if I want. Maybe I put an X between them to make it more
[08:59] I put an X between them to make it more
[08:59] I put an X between them to make it more clear, and now when I run it, it should
[09:01] clear, and now when I run it, it should
[09:01] clear, and now when I run it, it should be saved in that format. If I run it
[09:04] be saved in that format. If I run it
[09:04] be saved in that format. If I run it again, it should get that counter at the
[09:06] again, it should get that counter at the
[09:06] again, it should get that counter at the end and increment it. You also have this
[09:08] end and increment it. You also have this
[09:08] end and increment it. You also have this folder button that lets you open the
[09:10] folder button that lets you open the
[09:10] folder button that lets you open the folder, but because of security, I could
[09:13] folder, but because of security, I could
[09:13] folder, but because of security, I could not make it bring the folder window in
[09:14] not make it bring the folder window in
[09:14] not make it bring the folder window in front of ComfyUI, so check the task bar
[09:17] front of ComfyUI, so check the task bar
[09:17] front of ComfyUI, so check the task bar for the folder. It should be there.
[09:19] for the folder. It should be there.
[09:20] for the folder. It should be there. Here, you can see those two images I
[09:21] Here, you can see those two images I
[09:21] Here, you can see those two images I just saved, so you get control over
[09:23] just saved, so you get control over
[09:23] just saved, so you get control over where to save and what format to use,
[09:26] where to save and what format to use,
[09:26] where to save and what format to use, and it should be easier to use. You can
[09:28] and it should be easier to use. You can
[09:28] and it should be easier to use. You can also save as a JPG file, but that cannot
[09:31] also save as a JPG file, but that cannot
[09:31] also save as a JPG file, but that cannot include the workflow. Only PNG can
[09:34] include the workflow. Only PNG can
[09:34] include the workflow. Only PNG can include it. You can also only preview it
[09:36] include it. You can also only preview it
[09:36] include it. You can also only preview it or use it in safe mode. You can copy an
[09:39] or use it in safe mode. You can copy an
[09:39] or use it in safe mode. You can copy an image or you can use the open button to
[09:41] image or you can use the open button to
[09:41] image or you can use the open button to open the image. Plus, you also have a
[09:44] open the image. Plus, you also have a
[09:44] open the image. Plus, you also have a save option if you right-click on the
[09:46] save option if you right-click on the
[09:46] save option if you right-click on the actual image.
[09:48] actual image.
[09:48] actual image. There are also a few other things I
[09:49] There are also a few other things I
[09:49] There are also a few other things I forgot to record, like the option to not
[09:52] forgot to record, like the option to not
[09:52] forgot to record, like the option to not include the workflow in the PNG
[09:54] include the workflow in the PNG
[09:54] include the workflow in the PNG metadata. If you right-click and choose
[09:56] metadata. If you right-click and choose
[09:56] metadata. If you right-click and choose save image settings, you get something
[09:58] save image settings, you get something
[09:58] save image settings, you get something like this with more options. Plus, all
[10:01] like this with more options. Plus, all
[10:01] like this with more options. Plus, all my Pixel Roma nodes have this help
[10:03] my Pixel Roma nodes have this help
[10:03] my Pixel Roma nodes have this help button that gives more instructions for
[10:04] button that gives more instructions for
[10:05] button that gives more instructions for each node. That is all for the first
[10:07] each node. That is all for the first
[10:07] each node. That is all for the first workflow, plus all the basics explained.
[10:09] workflow, plus all the basics explained.
[10:09] workflow, plus all the basics explained. Let me move to the second one, which
[10:11] Let me move to the second one, which
[10:11] Let me move to the second one, which also has a prompt enhancer.
[10:13] also has a prompt enhancer.
[10:13] also has a prompt enhancer. All you have to do is add a simple
[10:15] All you have to do is add a simple
[10:15] All you have to do is add a simple prompt here.
[10:16] prompt here.
[10:16] prompt here. Then decide on the ratio and size you
[10:18] Then decide on the ratio and size you
[10:18] Then decide on the ratio and size you want, and then run the workflow. What
[10:21] want, and then run the workflow. What
[10:21] want, and then run the workflow. What this does is use a formula together with
[10:23] this does is use a formula together with
[10:23] this does is use a formula together with the prompt you added, and then those go
[10:25] the prompt you added, and then those go
[10:25] the prompt you added, and then those go to the text generate node that uses the
[10:27] to the text generate node that uses the
[10:27] to the text generate node that uses the Quen text encoder from load clip as the
[10:29] Quen text encoder from load clip as the
[10:30] Quen text encoder from load clip as the brain to generate a long, detailed
[10:32] brain to generate a long, detailed
[10:32] brain to generate a long, detailed prompt. That long prompt then goes to
[10:34] prompt. That long prompt then goes to
[10:34] prompt. That long prompt then goes to the clip text encode, where we used to
[10:37] the clip text encode, where we used to
[10:37] the clip text encode, where we used to have the prompt, and it generates a new
[10:38] have the prompt, and it generates a new
[10:38] have the prompt, and it generates a new image from that prompt.
[10:40] image from that prompt.
[10:40] image from that prompt. Now, because that prompt generation is
[10:42] Now, because that prompt generation is
[10:42] Now, because that prompt generation is slow, you need to wait more time. So,
[10:45] slow, you need to wait more time. So,
[10:45] slow, you need to wait more time. So, instead of 2 seconds, it took 19
[10:48] instead of 2 seconds, it took 19
[10:48] instead of 2 seconds, it took 19 seconds. But since the text generate
[10:50] seconds. But since the text generate
[10:50] seconds. But since the text generate seed is fixed, the second time it uses
[10:53] seed is fixed, the second time it uses
[10:53] seed is fixed, the second time it uses the same prompt, so it will be faster.
[10:55] the same prompt, so it will be faster.
[10:55] the same prompt, so it will be faster. You can also bypass that prompt enhancer
[10:57] You can also bypass that prompt enhancer
[10:57] You can also bypass that prompt enhancer if you want. I did not want to
[10:59] if you want. I did not want to
[10:59] if you want. I did not want to complicate it too much with switches and
[11:01] complicate it too much with switches and
[11:01] complicate it too much with switches and so on, but you can drag a link from this
[11:04] so on, but you can drag a link from this
[11:04] so on, but you can drag a link from this prompt to the clip text encode, and then
[11:07] prompt to the clip text encode, and then
[11:07] prompt to the clip text encode, and then from here you can mute the group so it
[11:09] from here you can mute the group so it
[11:09] from here you can mute the group so it ignores those nodes. Now, when I run it,
[11:12] ignores those nodes. Now, when I run it,
[11:12] ignores those nodes. Now, when I run it, it only uses that small prompt, so it is
[11:15] it only uses that small prompt, so it is
[11:15] it only uses that small prompt, so it is much faster that way.
[11:16] much faster that way.
[11:16] much faster that way. If I want to use the prompt enhancer
[11:18] If I want to use the prompt enhancer
[11:18] If I want to use the prompt enhancer again, I can unmute the group, and from
[11:20] again, I can unmute the group, and from
[11:20] again, I can unmute the group, and from this show text node, I drag a link back
[11:22] this show text node, I drag a link back
[11:22] this show text node, I drag a link back to the clip text encode node. And now it
[11:25] to the clip text encode node. And now it
[11:25] to the clip text encode node. And now it uses the long prompt again.
[11:27] uses the long prompt again.
[11:27] uses the long prompt again. If you want a different long prompt for
[11:29] If you want a different long prompt for
[11:29] If you want a different long prompt for it, either change something in the small
[11:31] it, either change something in the small
[11:31] it, either change something in the small prompt to trigger the prompt enhancer or
[11:34] prompt to trigger the prompt enhancer or
[11:34] prompt to trigger the prompt enhancer or change the seed number here and run it
[11:36] change the seed number here and run it
[11:36] change the seed number here and run it again.
[11:37] again.
[11:37] again. And that should generate a new long
[11:38] And that should generate a new long
[11:39] And that should generate a new long prompt. But for this seed, for some
[11:42] prompt. But for this seed, for some
[11:42] prompt. But for this seed, for some reason, it described the bunny in a way
[11:43] reason, it described the bunny in a way
[11:43] reason, it described the bunny in a way that always gave it four ears instead of
[11:46] that always gave it four ears instead of
[11:46] that always gave it four ears instead of two. So, the previous prompt was better
[11:48] two. So, the previous prompt was better
[11:48] two. So, the previous prompt was better in this case, so I will use that one
[11:51] in this case, so I will use that one
[11:51] in this case, so I will use that one instead.
[11:52] instead.
[11:52] instead. For the last BooBoo workflow, we have an
[11:54] For the last BooBoo workflow, we have an
[11:54] For the last BooBoo workflow, we have an actual edit model. Create 2 does not
[11:56] actual edit model. Create 2 does not
[11:57] actual edit model. Create 2 does not have that yet. So, let me see what this
[11:59] have that yet. So, let me see what this
[11:59] have that yet. So, let me see what this one can do and if it is better than the
[12:01] one can do and if it is better than the
[12:01] one can do and if it is better than the flux climb model.
[12:03] flux climb model.
[12:03] flux climb model. You can see it has image edit in the
[12:04] You can see it has image edit in the
[12:04] You can see it has image edit in the name, so you do not confuse it with the
[12:06] name, so you do not confuse it with the
[12:06] name, so you do not confuse it with the model that only has image in the name.
[12:09] model that only has image in the name.
[12:09] model that only has image in the name. You need to download this model to use
[12:10] You need to download this model to use
[12:10] You need to download this model to use it in the workflow since the image model
[12:13] it in the workflow since the image model
[12:13] it in the workflow since the image model will not work here and you place it in
[12:15] will not work here and you place it in
[12:15] will not work here and you place it in the same folder.
[12:16] the same folder.
[12:16] the same folder. It uses the same clip model and the same
[12:18] It uses the same clip model and the same
[12:18] It uses the same clip model and the same flux version of VAE like the previous
[12:20] flux version of VAE like the previous
[12:20] flux version of VAE like the previous workflow.
[12:21] workflow.
[12:21] workflow. So now, what we have here is a load
[12:24] So now, what we have here is a load
[12:24] So now, what we have here is a load image pixel aroma node that loads an
[12:26] image pixel aroma node that loads an
[12:26] image pixel aroma node that loads an image, but it also constrains the size
[12:28] image, but it also constrains the size
[12:28] image, but it also constrains the size to a maximum of 1 megapixel.
[12:31] to a maximum of 1 megapixel.
[12:31] to a maximum of 1 megapixel. You can upload an image from here or
[12:33] You can upload an image from here or
[12:33] You can upload an image from here or pick one from the input folder.
[12:35] pick one from the input folder.
[12:35] pick one from the input folder. Let's say I get this ballerina image.
[12:37] Let's say I get this ballerina image.
[12:38] Let's say I get this ballerina image. Then, you need an instructive prompt for
[12:40] Then, you need an instructive prompt for
[12:40] Then, you need an instructive prompt for what to change.
[12:41] what to change.
[12:41] what to change. So, let's say I replace the background
[12:43] So, let's say I replace the background
[12:43] So, let's say I replace the background with an exotic beach and I run the
[12:45] with an exotic beach and I run the
[12:45] with an exotic beach and I run the workflow. Again, the first time you run
[12:48] workflow. Again, the first time you run
[12:48] workflow. Again, the first time you run it, it is like a warm-up, so it takes
[12:50] it, it is like a warm-up, so it takes
[12:50] it, it is like a warm-up, so it takes more time.
[12:52] more time.
[12:52] more time. Compared with the image model, this one
[12:54] Compared with the image model, this one
[12:54] Compared with the image model, this one uses this text encode BooBoo edit node
[12:57] uses this text encode BooBoo edit node
[12:57] uses this text encode BooBoo edit node plus this model sampling aura node. It
[13:00] plus this model sampling aura node. It
[13:00] plus this model sampling aura node. It also has a different sampler and
[13:01] also has a different sampler and
[13:02] also has a different sampler and scheduler.
[13:03] scheduler.
[13:03] scheduler. So, the first time it took 14 seconds
[13:05] So, the first time it took 14 seconds
[13:05] So, the first time it took 14 seconds and we can compare here before and
[13:07] and we can compare here before and
[13:07] and we can compare here before and after. BooBoo is good at keeping things
[13:10] after. BooBoo is good at keeping things
[13:10] after. BooBoo is good at keeping things consistent in the same place.
[13:12] consistent in the same place.
[13:12] consistent in the same place. So, I can go and pick another image like
[13:15] So, I can go and pick another image like
[13:15] So, I can go and pick another image like this cat and run it again. You can see
[13:17] this cat and run it again. You can see
[13:18] this cat and run it again. You can see it stays in the same place, but there
[13:20] it stays in the same place, but there
[13:20] it stays in the same place, but there can be subtle changes since all AI
[13:22] can be subtle changes since all AI
[13:22] can be subtle changes since all AI models regenerate the image when they
[13:24] models regenerate the image when they
[13:24] models regenerate the image when they edit it. So, it is good at adding and
[13:26] edit it. So, it is good at adding and
[13:26] edit it. So, it is good at adding and replacing things in a scene, and it is
[13:28] replacing things in a scene, and it is
[13:28] replacing things in a scene, and it is quite fast at editing. Using an int8
[13:31] quite fast at editing. Using an int8
[13:31] quite fast at editing. Using an int8 model can speed up the generation, but
[13:33] model can speed up the generation, but
[13:33] model can speed up the generation, but it depends on the computer and video
[13:35] it depends on the computer and video
[13:35] it depends on the computer and video card. For me, it was more like a 20%
[13:37] card. For me, it was more like a 20%
[13:37] card. For me, it was more like a 20% speed increase when I used the int8
[13:39] speed increase when I used the int8
[13:39] speed increase when I used the int8 model compared with the fp8 model. For
[13:42] model compared with the fp8 model. For
[13:42] model compared with the fp8 model. For quality, again, it depends on the model,
[13:45] quality, again, it depends on the model,
[13:45] quality, again, it depends on the model, but many times the quality is closer to
[13:47] but many times the quality is closer to
[13:47] but many times the quality is closer to fp16, so many times it gives better
[13:49] fp16, so many times it gives better
[13:49] fp16, so many times it gives better quality than fp8 and faster speed.
[13:52] quality than fp8 and faster speed.
[13:52] quality than fp8 and faster speed. So, I plan to use int8 versions for my
[13:55] So, I plan to use int8 versions for my
[13:55] So, I plan to use int8 versions for my workflows when they are available to
[13:57] workflows when they are available to
[13:57] workflows when they are available to save time and get better quality since
[13:59] save time and get better quality since
[13:59] save time and get better quality since fp16 models are really slow on my
[14:02] fp16 models are really slow on my
[14:02] fp16 models are really slow on my computer. Since Bugu tries to keep
[14:04] computer. Since Bugu tries to keep
[14:04] computer. Since Bugu tries to keep things consistent, it is kind of hard to
[14:06] things consistent, it is kind of hard to
[14:06] things consistent, it is kind of hard to change positions and poses. Maybe I did
[14:09] change positions and poses. Maybe I did
[14:09] change positions and poses. Maybe I did not do something right, but let me show
[14:11] not do something right, but let me show
[14:11] not do something right, but let me show you an example. If I want the cat to be
[14:13] you an example. If I want the cat to be
[14:13] you an example. If I want the cat to be sleeping on the ground, it adds another
[14:15] sleeping on the ground, it adds another
[14:15] sleeping on the ground, it adds another cat sleeping on the ground instead of
[14:17] cat sleeping on the ground instead of
[14:17] cat sleeping on the ground instead of changing the one I wanted. Let's change
[14:19] changing the one I wanted. Let's change
[14:19] changing the one I wanted. Let's change the prompt to say the same cat, but the
[14:21] the prompt to say the same cat, but the
[14:21] the prompt to say the same cat, but the result was the same. So, maybe it tries
[14:24] result was the same. So, maybe it tries
[14:24] result was the same. So, maybe it tries too hard to keep things consistent, and
[14:26] too hard to keep things consistent, and
[14:26] too hard to keep things consistent, and that makes it hard to change some poses.
[14:28] that makes it hard to change some poses.
[14:28] that makes it hard to change some poses. If I say add a red car behind the cat,
[14:31] If I say add a red car behind the cat,
[14:31] If I say add a red car behind the cat, it will add that car behind it while
[14:33] it will add that car behind it while
[14:33] it will add that car behind it while keeping the cat in the same pose. So, it
[14:35] keeping the cat in the same pose. So, it
[14:35] keeping the cat in the same pose. So, it is difficult to make the cat drive the
[14:37] is difficult to make the cat drive the
[14:37] is difficult to make the cat drive the car or something like that. For that,
[14:40] car or something like that. For that,
[14:40] car or something like that. For that, Flux Klein is still better. And speaking
[14:42] Flux Klein is still better. And speaking
[14:42] Flux Klein is still better. And speaking of Flux, let's try some int8 models.
[14:45] of Flux, let's try some int8 models.
[14:45] of Flux, let's try some int8 models. For editing, Flux Klein 9B is one of my
[14:48] For editing, Flux Klein 9B is one of my
[14:48] For editing, Flux Klein 9B is one of my favorites. It is fast and does an okay
[14:51] favorites. It is fast and does an okay
[14:51] favorites. It is fast and does an okay job. Maybe not as good as Nano Banana or
[14:54] job. Maybe not as good as Nano Banana or
[14:54] job. Maybe not as good as Nano Banana or for multiple images, but for one image,
[14:56] for multiple images, but for one image,
[14:57] for multiple images, but for one image, it does a decent job. And with the int8
[14:59] it does a decent job. And with the int8
[14:59] it does a decent job. And with the int8 model, I get a little boost in speed and
[15:01] model, I get a little boost in speed and
[15:01] model, I get a little boost in speed and maybe a little in quality, too. So, let
[15:04] maybe a little in quality, too. So, let
[15:04] maybe a little in quality, too. So, let me run the workflow first as image
[15:06] me run the workflow first as image
[15:06] me run the workflow first as image generation, not as edit. The first time
[15:08] generation, not as edit. The first time
[15:08] generation, not as edit. The first time it took 13 seconds, and the second time
[15:11] it took 13 seconds, and the second time
[15:11] it took 13 seconds, and the second time 1 second. Well, almost two, but it did
[15:14] 1 second. Well, almost two, but it did
[15:14] 1 second. Well, almost two, but it did not count milliseconds.
[15:16] not count milliseconds.
[15:16] not count milliseconds. I mean, look at this. How cool is that?
[15:20] I mean, look at this. How cool is that?
[15:20] I mean, look at this. How cool is that? Almost instant results on a 24 GB VRAM
[15:23] Almost instant results on a 24 GB VRAM
[15:23] Almost instant results on a 24 GB VRAM card. Now, let me try the edit workflow
[15:26] card. Now, let me try the edit workflow
[15:26] card. Now, let me try the edit workflow instead for one image, since with
[15:28] instead for one image, since with
[15:28] instead for one image, since with multiple images, it is not so good.
[15:30] multiple images, it is not so good.
[15:30] multiple images, it is not so good. Here, I will load an image like this
[15:31] Here, I will load an image like this
[15:31] Here, I will load an image like this cat. It is constrained to a maximum size
[15:34] cat. It is constrained to a maximum size
[15:34] cat. It is constrained to a maximum size of 1 MP. Then, when I run it, I should
[15:37] of 1 MP. Then, when I run it, I should
[15:37] of 1 MP. Then, when I run it, I should get the background replaced with that
[15:39] get the background replaced with that
[15:39] get the background replaced with that beach, like I asked in the prompt. And
[15:41] beach, like I asked in the prompt. And
[15:41] beach, like I asked in the prompt. And the result is quite okay. The good thing
[15:43] the result is quite okay. The good thing
[15:43] the result is quite okay. The good thing is that compared to Bubu, this model
[15:45] is that compared to Bubu, this model
[15:45] is that compared to Bubu, this model lets me change the pose, too. So, why
[15:48] lets me change the pose, too. So, why
[15:48] lets me change the pose, too. So, why are there so many models that do the
[15:49] are there so many models that do the
[15:49] are there so many models that do the same thing then? Well, the training is
[15:52] same thing then? Well, the training is
[15:52] same thing then? Well, the training is different for each model. So, there
[15:54] different for each model. So, there
[15:54] different for each model. So, there might be cases where one model is good
[15:56] might be cases where one model is good
[15:56] might be cases where one model is good at a certain style. For example, Bubu is
[15:59] at a certain style. For example, Bubu is
[15:59] at a certain style. For example, Bubu is better with text than Flux, and so on.
[16:02] better with text than Flux, and so on.
[16:02] better with text than Flux, and so on. Each has strengths and weaknesses, and
[16:05] Each has strengths and weaknesses, and
[16:05] Each has strengths and weaknesses, and depending on what you need, you can try
[16:07] depending on what you need, you can try
[16:07] depending on what you need, you can try different models and see what works for
[16:09] different models and see what works for
[16:09] different models and see what works for your specific case. You can also see
[16:11] your specific case. You can also see
[16:11] your specific case. You can also see that even in edit mode, the second run
[16:13] that even in edit mode, the second run
[16:13] that even in edit mode, the second run is faster, too, only 3 seconds. Maybe
[16:16] is faster, too, only 3 seconds. Maybe
[16:16] is faster, too, only 3 seconds. Maybe with Sage attention, it is even faster.
[16:19] with Sage attention, it is even faster.
[16:19] with Sage attention, it is even faster. For the last Flux workflow, I have this
[16:22] For the last Flux workflow, I have this
[16:22] For the last Flux workflow, I have this in-paint version that uses the Pix2Pix
[16:24] in-paint version that uses the Pix2Pix
[16:24] in-paint version that uses the Pix2Pix in-paint nodes to keep the same image
[16:26] in-paint nodes to keep the same image
[16:26] in-paint nodes to keep the same image and only change the masked area. So,
[16:29] and only change the masked area. So,
[16:29] and only change the masked area. So, first, you upload an image. And after
[16:31] first, you upload an image. And after
[16:31] first, you upload an image. And after that, we have this in-paint crop node
[16:34] that, we have this in-paint crop node
[16:34] that, we have this in-paint crop node that helps us mask and crop an area.
[16:36] that helps us mask and crop an area.
[16:36] that helps us mask and crop an area. Click on open in mask editor. And let's
[16:39] Click on open in mask editor. And let's
[16:39] Click on open in mask editor. And let's say I want to replace the hat. I paint
[16:41] say I want to replace the hat. I paint
[16:41] say I want to replace the hat. I paint the area a little bigger than the hat,
[16:43] the area a little bigger than the hat,
[16:43] the area a little bigger than the hat, but I explain in more detail in episode
[16:45] but I explain in more detail in episode
[16:45] but I explain in more detail in episode 22 how to use this node. Then you save
[16:48] 22 how to use this node. Then you save
[16:48] 22 how to use this node. Then you save that mask, add a prompt for what you
[16:50] that mask, add a prompt for what you
[16:50] that mask, add a prompt for what you want to change, and run the workflow.
[16:52] want to change, and run the workflow.
[16:52] want to change, and run the workflow. Now, you can see it cropped the area
[16:54] Now, you can see it cropped the area
[16:54] Now, you can see it cropped the area around the hat, and that image is edited
[16:57] around the hat, and that image is edited
[16:57] around the hat, and that image is edited and placed back into the original image.
[16:59] and placed back into the original image.
[16:59] and placed back into the original image. So, only the hat is different. I used a
[17:02] So, only the hat is different. I used a
[17:02] So, only the hat is different. I used a fixed seed for this. So, if you want
[17:05] fixed seed for this. So, if you want
[17:05] fixed seed for this. So, if you want another version, click the N button,
[17:07] another version, click the N button,
[17:07] another version, click the N button, then run it again.
[17:09] then run it again.
[17:09] then run it again. I used a fixed seed because if the color
[17:11] I used a fixed seed because if the color
[17:11] I used a fixed seed because if the color does not match, or the mask is not
[17:13] does not match, or the mask is not
[17:13] does not match, or the mask is not blurred enough, I can change the
[17:15] blurred enough, I can change the
[17:15] blurred enough, I can change the settings and run it again to see what
[17:17] settings and run it again to see what
[17:17] settings and run it again to see what works better without running the entire
[17:18] works better without running the entire
[17:18] works better without running the entire workflow.
[17:20] workflow.
[17:20] workflow. Same for the softness, so it does not
[17:22] Same for the softness, so it does not
[17:22] Same for the softness, so it does not get a hard edge around the selection and
[17:24] get a hard edge around the selection and
[17:24] get a hard edge around the selection and it blurs things to match better with the
[17:26] it blurs things to match better with the
[17:26] it blurs things to match better with the original. But check episode 22 to learn
[17:28] original. But check episode 22 to learn
[17:28] original. But check episode 22 to learn more.
[17:29] more.
[17:29] more. And now we are finished with the flux
[17:31] And now we are finished with the flux
[17:31] And now we are finished with the flux model. Let's also try the Korea 2 model.
[17:34] model. Let's also try the Korea 2 model.
[17:34] model. Let's also try the Korea 2 model. Some of the workflows were covered in
[17:36] Some of the workflows were covered in
[17:36] Some of the workflows were covered in detail in episode 24, but this one uses
[17:39] detail in episode 24, but this one uses
[17:39] detail in episode 24, but this one uses the int 8 model instead. And I have some
[17:42] the int 8 model instead. And I have some
[17:42] the int 8 model instead. And I have some bonus workflows for Korea.
[17:45] bonus workflows for Korea.
[17:45] bonus workflows for Korea. Starting with a simple one, you can see
[17:46] Starting with a simple one, you can see
[17:46] Starting with a simple one, you can see it has the int 8 model. When I run the
[17:49] it has the int 8 model. When I run the
[17:49] it has the int 8 model. When I run the workflow, I get a nice image.
[17:51] workflow, I get a nice image.
[17:51] workflow, I get a nice image. The first time it took 17 seconds and
[17:53] The first time it took 17 seconds and
[17:54] The first time it took 17 seconds and the second time it took 5 seconds, which
[17:56] the second time it took 5 seconds, which
[17:56] the second time it took 5 seconds, which is not bad for the Korea model since it
[17:58] is not bad for the Korea model since it
[17:58] is not bad for the Korea model since it gets nice images.
[17:59] gets nice images.
[17:59] gets nice images. So I can go and try a full HD portrait
[18:02] So I can go and try a full HD portrait
[18:02] So I can go and try a full HD portrait image if I want and in about 11 seconds,
[18:05] image if I want and in about 11 seconds,
[18:05] image if I want and in about 11 seconds, I got that full HD image. Pretty cool,
[18:07] I got that full HD image. Pretty cool,
[18:07] I got that full HD image. Pretty cool, right? Nice quality, accurate hands,
[18:10] right? Nice quality, accurate hands,
[18:10] right? Nice quality, accurate hands, everything seems to work nicely.
[18:12] everything seems to work nicely.
[18:12] everything seems to work nicely. You can also try it with the prompt
[18:14] You can also try it with the prompt
[18:14] You can also try it with the prompt enhancer like in episode 24, but what is
[18:16] enhancer like in episode 24, but what is
[18:16] enhancer like in episode 24, but what is new is this workflow that generates a
[18:18] new is this workflow that generates a
[18:18] new is this workflow that generates a prompt from an image and it can be quite
[18:21] prompt from an image and it can be quite
[18:21] prompt from an image and it can be quite useful. Load the image you want to get a
[18:23] useful. Load the image you want to get a
[18:23] useful. Load the image you want to get a prompt for. So let's say this vase of
[18:25] prompt for. So let's say this vase of
[18:25] prompt for. So let's say this vase of flowers. Then you select the ratio and
[18:28] flowers. Then you select the ratio and
[18:28] flowers. Then you select the ratio and size and here we have this part that
[18:30] size and here we have this part that
[18:30] size and here we have this part that enhances the prompt using a formula.
[18:33] enhances the prompt using a formula.
[18:33] enhances the prompt using a formula. I tried to improve it so it works better
[18:35] I tried to improve it so it works better
[18:35] I tried to improve it so it works better and without errors.
[18:36] and without errors.
[18:36] and without errors. If I run the workflow, you can see the
[18:38] If I run the workflow, you can see the
[18:38] If I run the workflow, you can see the image is loaded and the text generate
[18:40] image is loaded and the text generate
[18:40] image is loaded and the text generate node using the model from the load clip
[18:42] node using the model from the load clip
[18:42] node using the model from the load clip node is generating a prompt for that
[18:44] node is generating a prompt for that
[18:45] node is generating a prompt for that image.
[18:46] image.
[18:46] image. That prompt is used in the workflow to
[18:48] That prompt is used in the workflow to
[18:48] That prompt is used in the workflow to generate the final image. So if I change
[18:50] generate the final image. So if I change
[18:50] generate the final image. So if I change the image to this dog and generate
[18:52] the image to this dog and generate
[18:52] the image to this dog and generate again, I get these results. It is not
[18:55] again, I get these results. It is not
[18:55] again, I get these results. It is not bad considering it is not using the
[18:58] bad considering it is not using the
[18:58] bad considering it is not using the image, only the prompt we generated. I
[19:01] image, only the prompt we generated. I
[19:01] image, only the prompt we generated. I had some problems with the text encoder
[19:02] had some problems with the text encoder
[19:02] had some problems with the text encoder because it failed to generate some
[19:04] because it failed to generate some
[19:04] because it failed to generate some prompts. So I used this obliterated
[19:06] prompts. So I used this obliterated
[19:06] prompts. So I used this obliterated version instead to get rid of some of
[19:07] version instead to get rid of some of
[19:07] version instead to get rid of some of those errors.
[19:09] those errors.
[19:09] those errors. But always check the result in this show
[19:10] But always check the result in this show
[19:10] But always check the result in this show text node to see if it gives a prompt or
[19:13] text node to see if it gives a prompt or
[19:13] text node to see if it gives a prompt or if it says it cannot do it or something
[19:15] if it says it cannot do it or something
[19:15] if it says it cannot do it or something like that. I also changed some settings
[19:17] like that. I also changed some settings
[19:17] like that. I also changed some settings in this node to make it listen more to
[19:19] in this node to make it listen more to
[19:19] in this node to make it listen more to the formula. So, try it and see how well
[19:21] the formula. So, try it and see how well
[19:21] the formula. So, try it and see how well it works for you.
[19:22] it works for you.
[19:22] it works for you. I have a few more versions there with an
[19:24] I have a few more versions there with an
[19:24] I have a few more versions there with an extra pass that you can try, and also
[19:26] extra pass that you can try, and also
[19:26] extra pass that you can try, and also this one with the prompt enhancer and
[19:28] this one with the prompt enhancer and
[19:28] this one with the prompt enhancer and extra pass. That means it has an extra K
[19:31] extra pass. That means it has an extra K
[19:31] extra pass. That means it has an extra K sampler.
[19:32] sampler.
[19:32] sampler. So, if I run the workflow, you can see
[19:34] So, if I run the workflow, you can see
[19:34] So, if I run the workflow, you can see it is scaled up a little, and it enters
[19:36] it is scaled up a little, and it enters
[19:36] it is scaled up a little, and it enters the second K sampler. Then we get a
[19:39] the second K sampler. Then we get a
[19:39] the second K sampler. Then we get a bigger image with more details.
[19:41] bigger image with more details.
[19:41] bigger image with more details. So, I can go, for example, and pick this
[19:43] So, I can go, for example, and pick this
[19:43] So, I can go, for example, and pick this size
[19:45] size
[19:45] size and run the workflow. Because I use an
[19:48] and run the workflow. Because I use an
[19:48] and run the workflow. Because I use an upscale of 1.5 here, the final image is
[19:51] upscale of 1.5 here, the final image is
[19:51] upscale of 1.5 here, the final image is bigger and nicer with this new size.
[19:54] bigger and nicer with this new size.
[19:54] bigger and nicer with this new size. If I open it, you can see how nice the
[19:56] If I open it, you can see how nice the
[19:56] If I open it, you can see how nice the details are, like a real photo. So far,
[19:59] details are, like a real photo. So far,
[19:59] details are, like a real photo. So far, Crea 2 is my favorite model.
[20:01] Crea 2 is my favorite model.
[20:01] Crea 2 is my favorite model. And the last model for today is Z image
[20:04] And the last model for today is Z image
[20:04] And the last model for today is Z image turbo. It has a similar workflow to what
[20:06] turbo. It has a similar workflow to what
[20:06] turbo. It has a similar workflow to what we already saw in episode 1, but now we
[20:09] we already saw in episode 1, but now we
[20:09] we already saw in episode 1, but now we use the int 8 model instead. So, if I
[20:12] use the int 8 model instead. So, if I
[20:12] use the int 8 model instead. So, if I run this workflow, the first time it
[20:14] run this workflow, the first time it
[20:14] run this workflow, the first time it takes 9 seconds, and after that it is
[20:16] takes 9 seconds, and after that it is
[20:16] takes 9 seconds, and after that it is faster, only 4 seconds, or down to 3
[20:19] faster, only 4 seconds, or down to 3
[20:19] faster, only 4 seconds, or down to 3 seconds if I use Sage attention. In
[20:21] seconds if I use Sage attention. In
[20:21] seconds if I use Sage attention. In fact, after I finished recording, I
[20:24] fact, after I finished recording, I
[20:24] fact, after I finished recording, I tested all the models again with Sage
[20:26] tested all the models again with Sage
[20:26] tested all the models again with Sage attention, and for the second run, I got
[20:28] attention, and for the second run, I got
[20:28] attention, and for the second run, I got some good speed. Here are the results
[20:30] some good speed. Here are the results
[20:30] some good speed. Here are the results for each model.
[20:32] for each model.
[20:32] for each model. You can pause and check the speed for
[20:34] You can pause and check the speed for
[20:34] You can pause and check the speed for each one. The fastest speed with int 8
[20:36] each one. The fastest speed with int 8
[20:36] each one. The fastest speed with int 8 was from Flux Cline, but my favorite is
[20:39] was from Flux Cline, but my favorite is
[20:39] was from Flux Cline, but my favorite is still Crea 2 for quality, even if it
[20:41] still Crea 2 for quality, even if it
[20:41] still Crea 2 for quality, even if it takes longer.
[20:43] takes longer.
[20:43] takes longer. Do not forget to check pixaroma.com for
[20:45] Do not forget to check pixaroma.com for
[20:45] Do not forget to check pixaroma.com for workflows and help. I added answers to
[20:48] workflows and help. I added answers to
[20:48] workflows and help. I added answers to the most common questions here, and most
[20:50] the most common questions here, and most
[20:50] the most common questions here, and most people have problems with missing
[20:51] people have problems with missing
[20:51] people have problems with missing buttons because of the cache.
[20:53] buttons because of the cache.
[20:53] buttons because of the cache. So, make sure you follow these steps,
[20:55] So, make sure you follow these steps,
[20:55] So, make sure you follow these steps, like pressing F12 and clearing the
[20:57] like pressing F12 and clearing the
[20:57] like pressing F12 and clearing the cache, like it says here.
[20:59] cache, like it says here.
[20:59] cache, like it says here. If you still have problems, check the
[21:01] If you still have problems, check the
[21:01] If you still have problems, check the Discord server and post your problems
[21:03] Discord server and post your problems
[21:03] Discord server and post your problems with the nodes there.
[21:04] with the nodes there.
[21:04] with the nodes there. All workflows are organized, and you
[21:07] All workflows are organized, and you
[21:07] All workflows are organized, and you have links to the episodes and download
[21:08] have links to the episodes and download
[21:08] have links to the episodes and download buttons for them.
[21:10] buttons for them.
[21:10] buttons for them. >> That is all for today.
[21:12] >> That is all for today.
[21:12] >> That is all for today. Thank you, legends, and [music] thank
[21:14] Thank you, legends, and [music] thank
[21:14] Thank you, legends, and [music] thank you to everyone who subscribed to the
[21:16] you to everyone who subscribed to the
[21:16] you to everyone who subscribed to the membership.
[21:18] membership.
[21:18] membership. I hope you enjoyed today's video, and I
[21:20] I hope you enjoyed today's video, and I
[21:20] I hope you enjoyed today's video, and I hope you found the int8 models useful.
[21:23] hope you found the int8 models useful.
[21:23] hope you found the int8 models useful. Please leave [music] a like and leave a
[21:25] Please leave [music] a like and leave a
[21:25] Please leave [music] a like and leave a comment to help with the YouTube
[21:27] comment to help with the YouTube
[21:27] comment to help with the YouTube algorithm.
[21:28] algorithm.
[21:28] algorithm. Thank you for watching.
[21:30] Thank you for watching.
[21:30] Thank you for watching. That is all for today.
[21:32] That is all for today.
[21:32] That is all for today. And have a great
[21:35] And have a great
[21:35] And have a great >> day!
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-mvzg9rj0` — delete when done._
