[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-pfvgiss_
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=Z8JlJdXdVg4
- **Title:** ComfyUI Video Models: InfiniteTalk + Wan 2.2 + SCAIL + LTX-2 (Ep06)
- **Uploader:** pixaroma
- **Duration:** 45:47 (2747.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 2383 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Are you ready for a new episode? Today,
[00:02] Are you ready for a new episode? Today,
[00:02] Are you ready for a new episode? Today, we're going to have some fun with video
[00:04] we're going to have some fun with video
[00:04] we're going to have some fun with video models. You can even make your
[00:05] models. You can even make your
[00:05] models. You can even make your characters dance if you want, like this.
[00:09] characters dance if you want, like this.
[00:09] characters dance if you want, like this. >> [music]
[00:15] [music]
[00:16] [music]
[00:16] [music] >> Obviously, you can make the character
[00:18] >> Obviously, you can make the character
[00:18] >> Obviously, you can make the character speak, just like I am speaking now using
[00:20] speak, just like I am speaking now using
[00:20] speak, just like I am speaking now using Infinite Talk. Or we can make it sing
[00:22] Infinite Talk. Or we can make it sing
[00:22] Infinite Talk. Or we can make it sing using the LTX model, like this. I
[00:25] using the LTX model, like this. I
[00:25] using the LTX model, like this. I generate videos with [music and singing]
[00:26] generate videos with [music and singing]
[00:26] generate videos with [music and singing] AI. Pixel Roma on the scene, turning
[00:28] AI. Pixel Roma on the scene, turning
[00:28] AI. Pixel Roma on the scene, turning stills into motion. Clean, sharp,
[00:31] stills into motion. Clean, sharp,
[00:31] stills into motion. Clean, sharp, cinematic, and mean.
[00:33] cinematic, and mean.
[00:33] cinematic, and mean. Before we jump in, quick warning, video
[00:36] Before we jump in, quick warning, video
[00:36] Before we jump in, quick warning, video models are way heavier than image
[00:38] models are way heavier than image
[00:38] models are way heavier than image models. A 5-second clip at 30 frames per
[00:40] models. A 5-second clip at 30 frames per
[00:41] models. A 5-second clip at 30 frames per second is basically 150 images stitched
[00:44] second is basically 150 images stitched
[00:44] second is basically 150 images stitched together. So, it needs more VRAM, and it
[00:46] together. So, it needs more VRAM, and it
[00:46] together. So, it needs more VRAM, and it will take longer. Some setups, like 1
[00:49] will take longer. Some setups, like 1
[00:49] will take longer. Some setups, like 1 2.2 with certain GGUF models, can run on
[00:53] 2.2 with certain GGUF models, can run on
[00:53] 2.2 with certain GGUF models, can run on 8 GB, but a lot of the workflows in this
[00:56] 8 GB, but a lot of the workflows in this
[00:56] 8 GB, but a lot of the workflows in this video, like Infinite Talk, need much
[00:58] video, like Infinite Talk, need much
[00:58] video, like Infinite Talk, need much more. I tested everything on 24 GB, and
[01:02] more. I tested everything on 24 GB, and
[01:02] more. I tested everything on 24 GB, and some of it will work on 16 GB. So, don't
[01:05] some of it will work on 16 GB. So, don't
[01:05] some of it will work on 16 GB. So, don't worry if your times are slower, just
[01:07] worry if your times are slower, just
[01:07] worry if your times are slower, just test and see what your GPU can handle.
[01:10] test and see what your GPU can handle.
[01:10] test and see what your GPU can handle. And if your GPU just isn't up for it,
[01:12] And if your GPU just isn't up for it,
[01:13] And if your GPU just isn't up for it, don't click away yet, because at the end
[01:15] don't click away yet, because at the end
[01:15] don't click away yet, because at the end of this video, I'll show you a cheap
[01:16] of this video, I'll show you a cheap
[01:16] of this video, I'll show you a cheap cloud ComfyUI option you can use to
[01:19] cloud ComfyUI option you can use to
[01:19] cloud ComfyUI option you can use to generate videos without upgrading your
[01:21] generate videos without upgrading your
[01:21] generate videos without upgrading your PC. Let's go to the ComfyUI folder, and
[01:24] PC. Let's go to the ComfyUI folder, and
[01:24] PC. Let's go to the ComfyUI folder, and we need a few things before we get
[01:25] we need a few things before we get
[01:26] we need a few things before we get started. I assume you used the ComfyUI
[01:28] started. I assume you used the ComfyUI
[01:28] started. I assume you used the ComfyUI easy install from episode 1. If not, you
[01:31] easy install from episode 1. If not, you
[01:31] easy install from episode 1. If not, you can skip this step. Open update easy
[01:34] can skip this step. Open update easy
[01:34] can skip this step. Open update easy install, and this will do exactly what
[01:36] install, and this will do exactly what
[01:36] install, and this will do exactly what the name says. It updates the easy
[01:39] the name says. It updates the easy
[01:39] the name says. It updates the easy installer, and it will add some extra
[01:41] installer, and it will add some extra
[01:41] installer, and it will add some extra files in your input folder, and some
[01:43] files in your input folder, and some
[01:43] files in your input folder, and some custom nodes that we need to run it. So,
[01:46] custom nodes that we need to run it. So,
[01:46] custom nodes that we need to run it. So, you only need to download the models,
[01:48] you only need to download the models,
[01:48] you only need to download the models, and you can run the workflows easier. I
[01:50] and you can run the workflows easier. I
[01:50] and you can run the workflows easier. I tried to keep the nodes to a minimum. I
[01:53] tried to keep the nodes to a minimum. I
[01:53] tried to keep the nodes to a minimum. I spent a few days trying to figure out
[01:55] spent a few days trying to figure out
[01:55] spent a few days trying to figure out what custom nodes I have and what I can
[01:57] what custom nodes I have and what I can
[01:57] what custom nodes I have and what I can use, so I don't install a bunch of
[01:59] use, so I don't install a bunch of
[01:59] use, so I don't install a bunch of nodes.
[02:00] nodes.
[02:00] nodes. Thanks to ASD user from Discord for all
[02:02] Thanks to ASD user from Discord for all
[02:02] Thanks to ASD user from Discord for all the help with these workflows.
[02:04] the help with these workflows.
[02:04] the help with these workflows. When you see the message press any key
[02:06] When you see the message press any key
[02:06] When you see the message press any key to exit, just press enter or any other
[02:09] to exit, just press enter or any other
[02:09] to exit, just press enter or any other key.
[02:10] key.
[02:10] key. And then let's go to add-ons.
[02:12] And then let's go to add-ons.
[02:12] And then let's go to add-ons. And here we have a file called Sage
[02:14] And here we have a file called Sage
[02:14] And here we have a file called Sage attention.
[02:15] attention.
[02:15] attention. Sage attention is a faster attention
[02:17] Sage attention is a faster attention
[02:17] Sage attention is a faster attention engine using Triton that can make models
[02:20] engine using Triton that can make models
[02:20] engine using Triton that can make models run quicker and often use less VRAM
[02:22] run quicker and often use less VRAM
[02:22] run quicker and often use less VRAM without noticeably changing the result.
[02:25] without noticeably changing the result.
[02:25] without noticeably changing the result. That's why it's especially helpful for
[02:26] That's why it's especially helpful for
[02:26] That's why it's especially helpful for video models that take minutes to
[02:28] video models that take minutes to
[02:28] video models that take minutes to generate, since it can sometimes save a
[02:30] generate, since it can sometimes save a
[02:30] generate, since it can sometimes save a few minutes on longer videos. Just keep
[02:33] few minutes on longer videos. Just keep
[02:33] few minutes on longer videos. Just keep in mind that you need Windows and a good
[02:35] in mind that you need Windows and a good
[02:35] in mind that you need Windows and a good video card.
[02:36] video card.
[02:36] video card. For example, it didn't work for me on an
[02:38] For example, it didn't work for me on an
[02:39] For example, it didn't work for me on an RTX 2060 for some reason, but it worked
[02:41] RTX 2060 for some reason, but it worked
[02:42] RTX 2060 for some reason, but it worked on 30, 40, and 50 series cards.
[02:45] on 30, 40, and 50 series cards.
[02:45] on 30, 40, and 50 series cards. So, the advantage of Sage attention is
[02:47] So, the advantage of Sage attention is
[02:47] So, the advantage of Sage attention is that you can generate faster, but you
[02:49] that you can generate faster, but you
[02:49] that you can generate faster, but you can use the workflows even without it.
[02:52] can use the workflows even without it.
[02:52] can use the workflows even without it. Open the Sage attention bat file and
[02:54] Open the Sage attention bat file and
[02:54] Open the Sage attention bat file and check that everything is in green and
[02:56] check that everything is in green and
[02:56] check that everything is in green and that it says all the versions are
[02:58] that it says all the versions are
[02:58] that it says all the versions are supported.
[02:59] supported.
[02:59] supported. After that, it will install Triton and
[03:02] After that, it will install Triton and
[03:02] After that, it will install Triton and usually it works fine for most people.
[03:04] usually it works fine for most people.
[03:04] usually it works fine for most people. Wait for the message that says press any
[03:06] Wait for the message that says press any
[03:07] Wait for the message that says press any key, then press enter to close it. Now,
[03:10] key, then press enter to close it. Now,
[03:10] key, then press enter to close it. Now, if we go back one folder, you can see we
[03:12] if we go back one folder, you can see we
[03:12] if we go back one folder, you can see we have a new bat file that lets us start
[03:14] have a new bat file that lets us start
[03:14] have a new bat file that lets us start ComfyUI and it has Sage attention in the
[03:17] ComfyUI and it has Sage attention in the
[03:17] ComfyUI and it has Sage attention in the name.
[03:18] name.
[03:18] name. So, each time you want to use Sage
[03:20] So, each time you want to use Sage
[03:20] So, each time you want to use Sage attention, you use this bat instead of
[03:22] attention, you use this bat instead of
[03:22] attention, you use this bat instead of the normal one.
[03:24] the normal one.
[03:24] the normal one. Some models might not be supported on
[03:26] Some models might not be supported on
[03:26] Some models might not be supported on some systems. For example, with the Qwen
[03:29] some systems. For example, with the Qwen
[03:29] some systems. For example, with the Qwen model, some people get black image
[03:31] model, some people get black image
[03:31] model, some people get black image generation, even though it works fine
[03:33] generation, even though it works fine
[03:33] generation, even though it works fine for me.
[03:34] for me.
[03:34] for me. If that happens, just use the normal
[03:37] If that happens, just use the normal
[03:37] If that happens, just use the normal ComfyUI start.
[03:39] ComfyUI start.
[03:39] ComfyUI start. Also, on your desktop, you will have a
[03:41] Also, on your desktop, you will have a
[03:41] Also, on your desktop, you will have a new shortcut now, the one with S and A
[03:43] new shortcut now, the one with S and A
[03:43] new shortcut now, the one with S and A in the name, and that starts Sage
[03:46] in the name, and that starts Sage
[03:46] in the name, and that starts Sage attention.
[03:47] attention.
[03:47] attention. This Sage attention bat file is not that
[03:49] This Sage attention bat file is not that
[03:49] This Sage attention bat file is not that different. If you edit it or open it in
[03:52] different. If you edit it or open it in
[03:52] different. If you edit it or open it in notepad, you will see it has an extra
[03:54] notepad, you will see it has an extra
[03:54] notepad, you will see it has an extra argument here that says use sage
[03:56] argument here that says use sage
[03:56] argument here that says use sage attention.
[03:57] attention.
[03:57] attention. That way, we don't need to add nodes and
[03:59] That way, we don't need to add nodes and
[03:59] That way, we don't need to add nodes and workflows each time we want to use it.
[04:01] workflows each time we want to use it.
[04:01] workflows each time we want to use it. So, it's much easier.
[04:03] So, it's much easier.
[04:03] So, it's much easier. So, let's start ComfyUI with sage
[04:05] So, let's start ComfyUI with sage
[04:05] So, let's start ComfyUI with sage attention. And you can see here it says
[04:07] attention. And you can see here it says
[04:07] attention. And you can see here it says that it is using sage attention, and
[04:10] that it is using sage attention, and
[04:10] that it is using sage attention, and then ComfyUI is opening.
[04:12] then ComfyUI is opening.
[04:12] then ComfyUI is opening. But, we also need some workflows.
[04:14] But, we also need some workflows.
[04:14] But, we also need some workflows. I know some of you complained why I have
[04:16] I know some of you complained why I have
[04:16] I know some of you complained why I have the workflows on Discord, and the reason
[04:18] the workflows on Discord, and the reason
[04:19] the workflows on Discord, and the reason is simple.
[04:20] is simple.
[04:20] is simple. It's free, and I never hit a limit for
[04:22] It's free, and I never hit a limit for
[04:22] It's free, and I never hit a limit for too many downloads.
[04:24] too many downloads.
[04:24] too many downloads. All other free options I tried, I got
[04:26] All other free options I tried, I got
[04:26] All other free options I tried, I got suspended for too many downloads.
[04:28] suspended for too many downloads.
[04:28] suspended for too many downloads. The second reason is that people can
[04:30] The second reason is that people can
[04:30] The second reason is that people can comment and interact in the post where
[04:32] comment and interact in the post where
[04:32] comment and interact in the post where the workflows are. So, I can update them
[04:34] the workflows are. So, I can update them
[04:34] the workflows are. So, I can update them easily, adjust them, and so on.
[04:37] easily, adjust them, and so on.
[04:37] easily, adjust them, and so on. So, I didn't want to use Patreon or
[04:39] So, I didn't want to use Patreon or
[04:39] So, I didn't want to use Patreon or other paid sites to share them.
[04:41] other paid sites to share them.
[04:41] other paid sites to share them. If you don't like Discord, just ask a
[04:43] If you don't like Discord, just ask a
[04:43] If you don't like Discord, just ask a friend who uses Discord to send you the
[04:45] friend who uses Discord to send you the
[04:45] friend who uses Discord to send you the file, since I cannot send individual
[04:47] file, since I cannot send individual
[04:47] file, since I cannot send individual files to 90,000 people.
[04:50] files to 90,000 people.
[04:50] files to 90,000 people. So, download the files for free from
[04:51] So, download the files for free from
[04:51] So, download the files for free from Discord, then go to the ComfyUI folder,
[04:54] Discord, then go to the ComfyUI folder,
[04:54] Discord, then go to the ComfyUI folder, then user, then you will find a folder
[04:57] then user, then you will find a folder
[04:57] then user, then you will find a folder called default, and the last folder is
[04:59] called default, and the last folder is
[04:59] called default, and the last folder is workflows.
[05:00] workflows.
[05:01] workflows. Paste there the zip archive with the
[05:02] Paste there the zip archive with the
[05:02] Paste there the zip archive with the workflows you downloaded from Discord.
[05:04] workflows you downloaded from Discord.
[05:04] workflows you downloaded from Discord. You can extract the files there, and you
[05:06] You can extract the files there, and you
[05:06] You can extract the files there, and you can delete the zip archive after. Now,
[05:09] can delete the zip archive after. Now,
[05:09] can delete the zip archive after. Now, you have the workflows organized for
[05:11] you have the workflows organized for
[05:11] you have the workflows organized for this episode.
[05:12] this episode.
[05:12] this episode. Let's go to ComfyUI.
[05:14] Let's go to ComfyUI.
[05:14] Let's go to ComfyUI. On the left, we have workflows.
[05:17] On the left, we have workflows.
[05:17] On the left, we have workflows. Click refresh, so the folder from
[05:18] Click refresh, so the folder from
[05:18] Click refresh, so the folder from episode six appears.
[05:21] episode six appears.
[05:21] episode six appears. Here are folders for each type of
[05:22] Here are folders for each type of
[05:23] Here are folders for each type of workflows we use today. Let's start with
[05:25] workflows we use today. Let's start with
[05:25] workflows we use today. Let's start with a simple one for Waifu 2.2. Like this
[05:28] a simple one for Waifu 2.2. Like this
[05:28] a simple one for Waifu 2.2. Like this image to video. It says it is missing
[05:30] image to video. It says it is missing
[05:31] image to video. It says it is missing models. You can close that, then close
[05:33] models. You can close that, then close
[05:33] models. You can close that, then close the workflows.
[05:35] the workflows.
[05:35] the workflows. And here on the left, we have links for
[05:36] And here on the left, we have links for
[05:36] And here on the left, we have links for all the models you need.
[05:38] all the models you need.
[05:38] all the models you need. I organized the models in folders. So,
[05:40] I organized the models in folders. So,
[05:40] I organized the models in folders. So, if you don't have a folder, you create
[05:42] if you don't have a folder, you create
[05:42] if you don't have a folder, you create it. The Waifu 2.2 model needs two files
[05:45] it. The Waifu 2.2 model needs two files
[05:45] it. The Waifu 2.2 model needs two files to work. Like ComfyUI wasn't already
[05:47] to work. Like ComfyUI wasn't already
[05:47] to work. Like ComfyUI wasn't already complex enough, you always need a high
[05:49] complex enough, you always need a high
[05:49] complex enough, you always need a high noise and a low noise model to work.
[05:52] noise and a low noise model to work.
[05:52] noise and a low noise model to work. Those go to diffusion models, where we
[05:54] Those go to diffusion models, where we
[05:54] Those go to diffusion models, where we will create a folder for it to stay
[05:55] will create a folder for it to stay
[05:55] will create a folder for it to stay organized.
[05:57] organized.
[05:57] organized. Since we use GGUF, we can have different
[05:59] Since we use GGUF, we can have different
[05:59] Since we use GGUF, we can have different sizes, so it fits your video card VRAM.
[06:02] sizes, so it fits your video card VRAM.
[06:02] sizes, so it fits your video card VRAM. Here you have two folders, one for the
[06:05] Here you have two folders, one for the
[06:05] Here you have two folders, one for the high noise models and one for the low
[06:07] high noise models and one for the low
[06:07] high noise models and one for the low noise models. Let's start with high
[06:09] noise models. Let's start with high
[06:09] noise models. Let's start with high noise.
[06:10] noise.
[06:10] noise. You can see some are bigger and then go
[06:12] You can see some are bigger and then go
[06:12] You can see some are bigger and then go smaller in size as the Q version is
[06:14] smaller in size as the Q version is
[06:14] smaller in size as the Q version is smaller.
[06:15] smaller.
[06:15] smaller. I use Q6 in the workflow because you
[06:17] I use Q6 in the workflow because you
[06:17] I use Q6 in the workflow because you have to consider that you will need two
[06:19] have to consider that you will need two
[06:19] have to consider that you will need two models, not only one.
[06:21] models, not only one.
[06:21] models, not only one. The lower the Q number, the lower the
[06:23] The lower the Q number, the lower the
[06:23] The lower the Q number, the lower the quality, but at least you can run it,
[06:25] quality, but at least you can run it,
[06:25] quality, but at least you can run it, right? Some said an 8 GB VRAM card could
[06:28] right? Some said an 8 GB VRAM card could
[06:28] right? Some said an 8 GB VRAM card could run the Q4 model.
[06:30] run the Q4 model.
[06:30] run the Q4 model. But having more RAM also helps loading
[06:32] But having more RAM also helps loading
[06:32] But having more RAM also helps loading those models. So usually more than 32 GB
[06:35] those models. So usually more than 32 GB
[06:35] those models. So usually more than 32 GB of system RAM is a good idea.
[06:37] of system RAM is a good idea.
[06:37] of system RAM is a good idea. And then for the low noise model, you
[06:39] And then for the low noise model, you
[06:39] And then for the low noise model, you have the same. So get the same Q version
[06:41] have the same. So get the same Q version
[06:41] have the same. So get the same Q version for each type of model.
[06:43] for each type of model.
[06:43] for each type of model. So I download the Q6 version by clicking
[06:46] So I download the Q6 version by clicking
[06:46] So I download the Q6 version by clicking here, go to the ComfyUI folder, then to
[06:50] here, go to the ComfyUI folder, then to
[06:50] here, go to the ComfyUI folder, then to models,
[06:51] models,
[06:51] models, then look for diffusion models, and
[06:53] then look for diffusion models, and
[06:53] then look for diffusion models, and let's create a new folder called 1.2,
[06:57] let's create a new folder called 1.2,
[06:57] let's create a new folder called 1.2, and let's place the model there.
[06:59] and let's place the model there.
[06:59] and let's place the model there. Then we repeat the steps for the low
[07:01] Then we repeat the steps for the low
[07:01] Then we repeat the steps for the low noise version and we save it in the same
[07:03] noise version and we save it in the same
[07:03] noise version and we save it in the same folder.
[07:04] folder.
[07:04] folder. Then we move to the next one, the text
[07:06] Then we move to the next one, the text
[07:06] Then we move to the next one, the text encoder.
[07:08] encoder.
[07:08] encoder. Let's go back to the models folder, look
[07:10] Let's go back to the models folder, look
[07:10] Let's go back to the models folder, look for text encoders, and we save the model
[07:13] for text encoders, and we save the model
[07:13] for text encoders, and we save the model here.
[07:14] here.
[07:14] here. Then we need a VAE model. We go back to
[07:16] Then we need a VAE model. We go back to
[07:16] Then we need a VAE model. We go back to models, look for the VAE folder, and we
[07:19] models, look for the VAE folder, and we
[07:19] models, look for the VAE folder, and we save the model here.
[07:23] So we have the models. The nodes, you
[07:26] So we have the models. The nodes, you
[07:26] So we have the models. The nodes, you already have them if you updated the
[07:28] already have them if you updated the
[07:28] already have them if you updated the easy installer.
[07:29] easy installer.
[07:29] easy installer. If not, you install them from manager if
[07:32] If not, you install them from manager if
[07:32] If not, you install them from manager if you have a different version.
[07:33] you have a different version.
[07:34] you have a different version. Go to manager, then install missing
[07:36] Go to manager, then install missing
[07:36] Go to manager, then install missing custom nodes, and it will show here any
[07:38] custom nodes, and it will show here any
[07:38] custom nodes, and it will show here any missing nodes you have that you can
[07:40] missing nodes you have that you can
[07:40] missing nodes you have that you can install.
[07:41] install.
[07:41] install. So let's go back to the workflows. We
[07:44] So let's go back to the workflows. We
[07:44] So let's go back to the workflows. We have to wait for the models to finish
[07:45] have to wait for the models to finish
[07:45] have to wait for the models to finish downloading since they are quite big.
[07:48] downloading since they are quite big.
[07:48] downloading since they are quite big. After a few minutes, the models are
[07:49] After a few minutes, the models are
[07:49] After a few minutes, the models are downloaded. And if you look in the
[07:51] downloaded. And if you look in the
[07:51] downloaded. And if you look in the nodes, the models don't appear and you
[07:53] nodes, the models don't appear and you
[07:53] nodes, the models don't appear and you need to press R to refresh node
[07:55] need to press R to refresh node
[07:55] need to press R to refresh node definitions and to see the models.
[07:58] definitions and to see the models.
[07:58] definitions and to see the models. Then you can select the right Q version
[07:59] Then you can select the right Q version
[07:59] Then you can select the right Q version you downloaded. So, since we have two
[08:02] you downloaded. So, since we have two
[08:02] you downloaded. So, since we have two models, we need two nodes to load the
[08:04] models, we need two nodes to load the
[08:04] models, we need two nodes to load the diffusion models. It's called Unet
[08:06] diffusion models. It's called Unet
[08:06] diffusion models. It's called Unet loader GGuf.
[08:08] loader GGuf.
[08:08] loader GGuf. It's the same node for both high and
[08:10] It's the same node for both high and
[08:10] It's the same node for both high and low. I just added high and low in the
[08:12] low. I just added high and low in the
[08:12] low. I just added high and low in the name, so you know what to load in each
[08:14] name, so you know what to load in each
[08:14] name, so you know what to load in each one since it is connected in a certain
[08:16] one since it is connected in a certain
[08:16] one since it is connected in a certain way.
[08:17] way.
[08:17] way. And we need two K sampler advanced nodes
[08:20] And we need two K sampler advanced nodes
[08:20] And we need two K sampler advanced nodes for each. One where we connect the high
[08:22] for each. One where we connect the high
[08:22] for each. One where we connect the high model and one for the low noise model.
[08:25] model and one for the low noise model.
[08:25] model and one for the low noise model. And we have an extra node called Wan
[08:27] And we have an extra node called Wan
[08:27] And we have an extra node called Wan image to video. I will not go into extra
[08:29] image to video. I will not go into extra
[08:29] image to video. I will not go into extra details for each node this episode since
[08:31] details for each node this episode since
[08:31] details for each node this episode since some are quite complex and I don't fully
[08:33] some are quite complex and I don't fully
[08:34] some are quite complex and I don't fully understand all the nodes in the
[08:35] understand all the nodes in the
[08:35] understand all the nodes in the workflows.
[08:36] workflows.
[08:36] workflows. As you will see later, some workflows
[08:38] As you will see later, some workflows
[08:39] As you will see later, some workflows are huge.
[08:40] are huge.
[08:40] are huge. And instead of a save image node, we
[08:42] And instead of a save image node, we
[08:42] And instead of a save image node, we have a save video node for ComfyUI.
[08:45] have a save video node for ComfyUI.
[08:45] have a save video node for ComfyUI. But I prefer this video combine node. I
[08:48] But I prefer this video combine node. I
[08:48] But I prefer this video combine node. I modified this workflow and the others
[08:50] modified this workflow and the others
[08:50] modified this workflow and the others from this episode a lot of times in the
[08:52] from this episode a lot of times in the
[08:52] from this episode a lot of times in the last week.
[08:53] last week.
[08:53] last week. I kept finding mistakes and fixing them,
[08:56] I kept finding mistakes and fixing them,
[08:56] I kept finding mistakes and fixing them, so I hope most of them will work okay
[08:58] so I hope most of them will work okay
[08:58] so I hope most of them will work okay now.
[08:59] now.
[08:59] now. While recording, I found out that Wan
[09:01] While recording, I found out that Wan
[09:01] While recording, I found out that Wan 2.2 models don't work as they should
[09:03] 2.2 models don't work as they should
[09:04] 2.2 models don't work as they should with 24 frames per second and they like
[09:06] with 24 frames per second and they like
[09:06] with 24 frames per second and they like only 16 frames per second.
[09:09] only 16 frames per second.
[09:09] only 16 frames per second. So, I paused and adjusted the workflow
[09:11] So, I paused and adjusted the workflow
[09:11] So, I paused and adjusted the workflow to work with 16 frames per second.
[09:14] to work with 16 frames per second.
[09:14] to work with 16 frames per second. And these extra nodes here, you don't
[09:16] And these extra nodes here, you don't
[09:16] And these extra nodes here, you don't need them, but I wanted to make it
[09:18] need them, but I wanted to make it
[09:18] need them, but I wanted to make it easier for you to have everything in one
[09:20] easier for you to have everything in one
[09:20] easier for you to have everything in one place and to know what values to put
[09:23] place and to know what values to put
[09:23] place and to know what values to put where.
[09:24] where.
[09:24] where. So, I connected this node to the Wan
[09:26] So, I connected this node to the Wan
[09:26] So, I connected this node to the Wan image to video node.
[09:27] image to video node.
[09:27] image to video node. So, the workflow is simple.
[09:29] So, the workflow is simple.
[09:30] So, the workflow is simple. Step one, download models.
[09:32] Step one, download models.
[09:32] Step one, download models. Step two, load an image. You can use
[09:35] Step two, load an image. You can use
[09:35] Step two, load an image. You can use this button.
[09:36] this button.
[09:37] this button. Step three, describe in detail what you
[09:39] Step three, describe in detail what you
[09:39] Step three, describe in detail what you want to happen, how the subject moves,
[09:42] want to happen, how the subject moves,
[09:42] want to happen, how the subject moves, how the camera moves, how the lighting
[09:44] how the camera moves, how the lighting
[09:44] how the camera moves, how the lighting is, and so on.
[09:46] is, and so on.
[09:46] is, and so on. Step four, adjust the size. And you have
[09:49] Step four, adjust the size. And you have
[09:49] Step four, adjust the size. And you have here recommended sizes. It can do only
[09:52] here recommended sizes. It can do only
[09:52] here recommended sizes. It can do only max HD resolution, so it cannot do full
[09:55] max HD resolution, so it cannot do full
[09:55] max HD resolution, so it cannot do full HD. And duration, you can do from 1 to 5
[09:59] HD. And duration, you can do from 1 to 5
[09:59] HD. And duration, you can do from 1 to 5 seconds max.
[10:01] seconds max.
[10:01] seconds max. In this node, I enabled save output, so
[10:03] In this node, I enabled save output, so
[10:03] In this node, I enabled save output, so it saves the video in the output folder.
[10:06] it saves the video in the output folder.
[10:06] it saves the video in the output folder. And the result is this one. So, we got
[10:08] And the result is this one. So, we got
[10:08] And the result is this one. So, we got animation for our movement, just like we
[10:10] animation for our movement, just like we
[10:10] animation for our movement, just like we asked in the prompt. You can
[10:12] asked in the prompt. You can
[10:12] asked in the prompt. You can right-click, and you can see at the top
[10:14] right-click, and you can see at the top
[10:14] right-click, and you can see at the top the resolution of the final video and
[10:16] the resolution of the final video and
[10:16] the resolution of the final video and how many frames per second. You can open
[10:18] how many frames per second. You can open
[10:18] how many frames per second. You can open or save this preview wherever you want
[10:20] or save this preview wherever you want
[10:20] or save this preview wherever you want on the hard drive. You also have the
[10:22] on the hard drive. You also have the
[10:22] on the hard drive. You also have the option to pause the preview, and after
[10:25] option to pause the preview, and after
[10:25] option to pause the preview, and after that, you can resume the video. Let me
[10:27] that, you can resume the video. Let me
[10:27] that, you can resume the video. Let me show you how I use it and how I get
[10:29] show you how I use it and how I get
[10:29] show you how I use it and how I get those long prompts. Let me first copy
[10:31] those long prompts. Let me first copy
[10:31] those long prompts. Let me first copy this image.
[10:32] this image.
[10:33] this image. Then you can go to Chat GPT, Gemini, or
[10:35] Then you can go to Chat GPT, Gemini, or
[10:35] Then you can go to Chat GPT, Gemini, or another LLM and ask for a video prompt,
[10:39] another LLM and ask for a video prompt,
[10:39] another LLM and ask for a video prompt, but I created a custom Chat GPT that
[10:41] but I created a custom Chat GPT that
[10:41] but I created a custom Chat GPT that helps me with that.
[10:43] helps me with that.
[10:43] helps me with that. I can share the link in the video
[10:44] I can share the link in the video
[10:44] I can share the link in the video description if you want to try it. So, I
[10:47] description if you want to try it. So, I
[10:47] description if you want to try it. So, I upload the image and then ask for what I
[10:49] upload the image and then ask for what I
[10:49] upload the image and then ask for what I need to happen. And the cool part is
[10:51] need to happen. And the cool part is
[10:51] need to happen. And the cool part is that you can add things in the scene
[10:53] that you can add things in the scene
[10:53] that you can add things in the scene that are not visible. Like I can make a
[10:55] that are not visible. Like I can make a
[10:55] that are not visible. Like I can make a cat enter the scene if I want, like a
[10:57] cat enter the scene if I want, like a
[10:57] cat enter the scene if I want, like a black cat, and then the woman pets that
[10:59] black cat, and then the woman pets that
[10:59] black cat, and then the woman pets that cat. So, now Chat GPT gives me a long
[11:02] cat. So, now Chat GPT gives me a long
[11:02] cat. So, now Chat GPT gives me a long detailed prompt I can copy and paste in
[11:05] detailed prompt I can copy and paste in
[11:05] detailed prompt I can copy and paste in the positive prompt. Because the model
[11:07] the positive prompt. Because the model
[11:07] the positive prompt. Because the model we use to get faster results, we don't
[11:09] we use to get faster results, we don't
[11:09] we use to get faster results, we don't have a negative prompt for this
[11:11] have a negative prompt for this
[11:11] have a negative prompt for this workflow. We run the workflow, and if we
[11:13] workflow. We run the workflow, and if we
[11:14] workflow. We run the workflow, and if we look at the console, we can see how much
[11:15] look at the console, we can see how much
[11:15] look at the console, we can see how much time it takes to generate 5 seconds of
[11:17] time it takes to generate 5 seconds of
[11:17] time it takes to generate 5 seconds of video. I am also recording now, so that
[11:20] video. I am also recording now, so that
[11:20] video. I am also recording now, so that might influence the time a little.
[11:22] might influence the time a little.
[11:22] might influence the time a little. The first time is slower, but the second
[11:24] The first time is slower, but the second
[11:24] The first time is slower, but the second time should be faster. I have this video
[11:27] time should be faster. I have this video
[11:27] time should be faster. I have this video card with 24 GB of VRAM, so the second
[11:30] card with 24 GB of VRAM, so the second
[11:30] card with 24 GB of VRAM, so the second time took 5 seconds less. And let's see
[11:32] time took 5 seconds less. And let's see
[11:32] time took 5 seconds less. And let's see what we got if we can see the cat and
[11:34] what we got if we can see the cat and
[11:34] what we got if we can see the cat and the woman petting the cat.
[11:38] You can increase the resolution to HD if
[11:41] You can increase the resolution to HD if
[11:41] You can increase the resolution to HD if you have enough VRAM to get better
[11:43] you have enough VRAM to get better
[11:43] you have enough VRAM to get better quality. Let's try one more prompt. I
[11:45] quality. Let's try one more prompt. I
[11:45] quality. Let's try one more prompt. I want the woman to turn around and the
[11:47] want the woman to turn around and the
[11:47] want the woman to turn around and the wall behind her to open like a door and
[11:50] wall behind her to open like a door and
[11:50] wall behind her to open like a door and for her to enter a fantasy forest.
[11:53] for her to enter a fantasy forest.
[11:53] for her to enter a fantasy forest. I just saw it kept the cat from the
[11:54] I just saw it kept the cat from the
[11:54] I just saw it kept the cat from the previous prompt. I should have told it I
[11:57] previous prompt. I should have told it I
[11:57] previous prompt. I should have told it I want a different prompt now. So, let's
[11:59] want a different prompt now. So, let's
[11:59] want a different prompt now. So, let's fix it really quick by saying I don't
[12:00] fix it really quick by saying I don't
[12:00] fix it really quick by saying I don't want the cat. So, now we got a long
[12:03] want the cat. So, now we got a long
[12:03] want the cat. So, now we got a long prompt again and let's test it to see if
[12:05] prompt again and let's test it to see if
[12:05] prompt again and let's test it to see if it follows the prompt.
[12:07] it follows the prompt.
[12:07] it follows the prompt. And this is the result.
[12:09] And this is the result.
[12:09] And this is the result. The woman turns, the wall opens,
[12:12] The woman turns, the wall opens,
[12:12] The woman turns, the wall opens, and she is now in a fantasy forest.
[12:15] and she is now in a fantasy forest.
[12:15] and she is now in a fantasy forest. So, Juan is pretty good at prompt
[12:17] So, Juan is pretty good at prompt
[12:17] So, Juan is pretty good at prompt understanding even though there might be
[12:19] understanding even though there might be
[12:19] understanding even though there might be things it cannot do like any AI model if
[12:22] things it cannot do like any AI model if
[12:22] things it cannot do like any AI model if it wasn't trained for that.
[12:24] it wasn't trained for that.
[12:24] it wasn't trained for that. Sometimes you can find LoRAs online like
[12:27] Sometimes you can find LoRAs online like
[12:27] Sometimes you can find LoRAs online like on Civitai or Hugging Face that are
[12:29] on Civitai or Hugging Face that are
[12:29] on Civitai or Hugging Face that are trained for specific things like dancing
[12:32] trained for specific things like dancing
[12:32] trained for specific things like dancing or doing certain stuff that the model
[12:34] or doing certain stuff that the model
[12:34] or doing certain stuff that the model wasn't trained for.
[12:36] wasn't trained for.
[12:36] wasn't trained for. The easiest way to add LoRAs is to move
[12:38] The easiest way to add LoRAs is to move
[12:38] The easiest way to add LoRAs is to move these two nodes to the right, then
[12:40] these two nodes to the right, then
[12:40] these two nodes to the right, then double-click on the canvas and search
[12:41] double-click on the canvas and search
[12:41] double-click on the canvas and search for a load LoRA node.
[12:44] for a load LoRA node.
[12:44] for a load LoRA node. Connect the model to this load LoRA node
[12:46] Connect the model to this load LoRA node
[12:46] Connect the model to this load LoRA node and then connect it to model sampling.
[12:49] and then connect it to model sampling.
[12:49] and then connect it to model sampling. Then duplicate that node and connect
[12:51] Then duplicate that node and connect
[12:51] Then duplicate that node and connect this low noise model also.
[12:53] this low noise model also.
[12:53] this low noise model also. So, that is how you add the nodes and
[12:55] So, that is how you add the nodes and
[12:55] So, that is how you add the nodes and all you need now are LoRAs that most of
[12:58] all you need now are LoRAs that most of
[12:58] all you need now are LoRAs that most of the time also come in a pair, one for
[13:01] the time also come in a pair, one for
[13:01] the time also come in a pair, one for high and one for low.
[13:03] high and one for low.
[13:03] high and one for low. Right now, I don't have any LoRA
[13:05] Right now, I don't have any LoRA
[13:05] Right now, I don't have any LoRA downloaded.
[13:06] downloaded.
[13:06] downloaded. So, let's go to workflows again and this
[13:08] So, let's go to workflows again and this
[13:08] So, let's go to workflows again and this time open the workflow that has LoRA in
[13:10] time open the workflow that has LoRA in
[13:10] time open the workflow that has LoRA in the name. You can see here I already
[13:12] the name. You can see here I already
[13:12] the name. You can see here I already added the same nodes and added high and
[13:15] added the same nodes and added high and
[13:15] added the same nodes and added high and low in the node name so you know which
[13:17] low in the node name so you know which
[13:17] low in the node name so you know which LoRA to load where.
[13:19] LoRA to load where.
[13:19] LoRA to load where. For this example, I found a LoRA that
[13:21] For this example, I found a LoRA that
[13:21] For this example, I found a LoRA that uses only the high LoRA so I bypass this
[13:24] uses only the high LoRA so I bypass this
[13:24] uses only the high LoRA so I bypass this node. You can use control plus B to
[13:27] node. You can use control plus B to
[13:27] node. You can use control plus B to enable and disable that bypass. So, I
[13:30] enable and disable that bypass. So, I
[13:30] enable and disable that bypass. So, I want to test this eye Laura node and
[13:32] want to test this eye Laura node and
[13:32] want to test this eye Laura node and here I added a note to store the trigger
[13:34] here I added a note to store the trigger
[13:34] here I added a note to store the trigger words that we need to use in the prompt.
[13:37] words that we need to use in the prompt.
[13:37] words that we need to use in the prompt. So, I will download this example Laura
[13:39] So, I will download this example Laura
[13:39] So, I will download this example Laura just so you can see it. I have the link
[13:41] just so you can see it. I have the link
[13:41] just so you can see it. I have the link here and instructions on how to rename
[13:43] here and instructions on how to rename
[13:43] here and instructions on how to rename it so it doesn't get confused with other
[13:45] it so it doesn't get confused with other
[13:45] it so it doesn't get confused with other Laura's. Click here to download, go to
[13:48] Laura's. Click here to download, go to
[13:48] Laura's. Click here to download, go to models, then to the Laura's folder,
[13:51] models, then to the Laura's folder,
[13:51] models, then to the Laura's folder, create a new folder named Juan 2.2, then
[13:55] create a new folder named Juan 2.2, then
[13:55] create a new folder named Juan 2.2, then rename the Laura by adding an I and a
[13:57] rename the Laura by adding an I and a
[13:57] rename the Laura by adding an I and a line in front.
[14:00] line in front.
[14:00] line in front. Then we press R to refresh node
[14:02] Then we press R to refresh node
[14:02] Then we press R to refresh node definitions so we can see the Laura and
[14:04] definitions so we can see the Laura and
[14:05] definitions so we can see the Laura and now you can see it here in the node.
[14:07] now you can see it here in the node.
[14:07] now you can see it here in the node. Make sure you use that trigger word in
[14:09] Make sure you use that trigger word in
[14:09] Make sure you use that trigger word in the prompt and then you describe what
[14:11] the prompt and then you describe what
[14:11] the prompt and then you describe what happens. Let's run the workflow, but
[14:14] happens. Let's run the workflow, but
[14:14] happens. Let's run the workflow, but first let's change the seconds. I put 3
[14:17] first let's change the seconds. I put 3
[14:17] first let's change the seconds. I put 3 seconds before for faster testing. And
[14:20] seconds before for faster testing. And
[14:20] seconds before for faster testing. And this is the result. It zooms on the face
[14:23] this is the result. It zooms on the face
[14:23] this is the result. It zooms on the face and then gets really close to the eye.
[14:25] and then gets really close to the eye.
[14:25] and then gets really close to the eye. So, try different Laura's and see what
[14:27] So, try different Laura's and see what
[14:27] So, try different Laura's and see what else you can do.
[14:29] else you can do.
[14:29] else you can do. Here are more tests for Juan 2.2 using
[14:32] Here are more tests for Juan 2.2 using
[14:32] Here are more tests for Juan 2.2 using an HD resolution so I get better
[14:34] an HD resolution so I get better
[14:34] an HD resolution so I get better quality.
[14:36] quality.
[14:36] quality. It takes longer to generate, but the
[14:38] It takes longer to generate, but the
[14:38] It takes longer to generate, but the results are quite nice. Here is one with
[14:40] results are quite nice. Here is one with
[14:40] results are quite nice. Here is one with the woman and the cat.
[14:44] Here is another one with a different
[14:46] Here is another one with a different
[14:46] Here is another one with a different woman and a different cat.
[14:49] woman and a different cat.
[14:49] woman and a different cat. Then the same woman showing the view she
[14:52] Then the same woman showing the view she
[14:52] Then the same woman showing the view she has from the window.
[14:54] has from the window.
[14:54] has from the window. Here I tried to make her do some kung
[14:56] Here I tried to make her do some kung
[14:56] Here I tried to make her do some kung fu.
[14:59] It's quite fun to play with and it can
[15:01] It's quite fun to play with and it can
[15:01] It's quite fun to play with and it can do all kinds of things.
[15:04] do all kinds of things.
[15:04] do all kinds of things. It can also do great things with
[15:06] It can also do great things with
[15:06] It can also do great things with cartoons. You can get some glitches
[15:08] cartoons. You can get some glitches
[15:08] cartoons. You can get some glitches sometimes, but you can always try a
[15:10] sometimes, but you can always try a
[15:10] sometimes, but you can always try a different seed.
[15:14] Let's move to a different Juan model.
[15:17] Let's move to a different Juan model.
[15:17] Let's move to a different Juan model. This time it is called Juan Animate and
[15:20] This time it is called Juan Animate and
[15:20] This time it is called Juan Animate and since it uses a video as a reference, I
[15:22] since it uses a video as a reference, I
[15:22] since it uses a video as a reference, I was able to do both 16 frames per
[15:24] was able to do both 16 frames per
[15:24] was able to do both 16 frames per seconds and also 24 frames per second.
[15:28] seconds and also 24 frames per second.
[15:28] seconds and also 24 frames per second. And you have the option to replace only
[15:30] And you have the option to replace only
[15:30] And you have the option to replace only the character, or you can replace the
[15:32] the character, or you can replace the
[15:32] the character, or you can replace the character and the background. Let's open
[15:34] character and the background. Let's open
[15:34] character and the background. Let's open this one since it is faster to generate
[15:36] this one since it is faster to generate
[15:36] this one since it is faster to generate at 16 frames per second.
[15:39] at 16 frames per second.
[15:39] at 16 frames per second. Close the workflows window and let's
[15:41] Close the workflows window and let's
[15:41] Close the workflows window and let's start with the first step where we
[15:43] start with the first step where we
[15:43] start with the first step where we download the models.
[15:44] download the models.
[15:44] download the models. Let's start with SAM 3. That stands for
[15:47] Let's start with SAM 3. That stands for
[15:47] Let's start with SAM 3. That stands for Segment Anything Model version 3.
[15:50] Segment Anything Model version 3.
[15:50] Segment Anything Model version 3. We will use it to mask our character in
[15:51] We will use it to mask our character in
[15:52] We will use it to mask our character in the video and replace it with our own
[15:53] the video and replace it with our own
[15:53] the video and replace it with our own character.
[15:54] character.
[15:55] character. Click here to download it. Go to models,
[15:57] Click here to download it. Go to models,
[15:57] Click here to download it. Go to models, look for the SAM 3 folder, and create it
[16:00] look for the SAM 3 folder, and create it
[16:00] look for the SAM 3 folder, and create it if you don't have it. Then save the
[16:01] if you don't have it. Then save the
[16:01] if you don't have it. Then save the model there.
[16:03] model there.
[16:03] model there. Then we need some models that can detect
[16:04] Then we need some models that can detect
[16:04] Then we need some models that can detect the body and create a skeleton for it.
[16:07] the body and create a skeleton for it.
[16:07] the body and create a skeleton for it. So let's go to models and create a
[16:09] So let's go to models and create a
[16:09] So let's go to models and create a folder named detection if you don't have
[16:11] folder named detection if you don't have
[16:11] folder named detection if you don't have it already and place the model there.
[16:14] it already and place the model there.
[16:14] it already and place the model there. It also needs this bin file to work. So
[16:16] It also needs this bin file to work. So
[16:16] It also needs this bin file to work. So we save it in the same folder. And we
[16:18] we save it in the same folder. And we
[16:18] we save it in the same folder. And we also need this object detection model
[16:21] also need this object detection model
[16:21] also need this object detection model and we save it in the same folder.
[16:23] and we save it in the same folder.
[16:23] and we save it in the same folder. Then we need the actual animation model.
[16:26] Then we need the actual animation model.
[16:26] Then we need the actual animation model. I would use this FP8 version, but if you
[16:29] I would use this FP8 version, but if you
[16:29] I would use this FP8 version, but if you have a lot of VRAM, you can use the
[16:31] have a lot of VRAM, you can use the
[16:31] have a lot of VRAM, you can use the bigger model also.
[16:33] bigger model also.
[16:33] bigger model also. So click here to download it. Go to the
[16:35] So click here to download it. Go to the
[16:35] So click here to download it. Go to the models folder, look for the diffusion
[16:37] models folder, look for the diffusion
[16:37] models folder, look for the diffusion models folder, and place it in the Waifu
[16:40] models folder, and place it in the Waifu
[16:40] models folder, and place it in the Waifu 2.2 folder.
[16:42] 2.2 folder.
[16:42] 2.2 folder. Then we need five different LoRAs that
[16:44] Then we need five different LoRAs that
[16:44] Then we need five different LoRAs that helps speed up the generation and
[16:45] helps speed up the generation and
[16:45] helps speed up the generation and improve the animation. So you need
[16:47] improve the animation. So you need
[16:47] improve the animation. So you need enough VRAM and RAM to run these.
[16:50] enough VRAM and RAM to run these.
[16:51] enough VRAM and RAM to run these. Let's download all of them
[16:53] Let's download all of them
[16:53] Let's download all of them and place them in the LoRAs folder
[16:55] and place them in the LoRAs folder
[16:55] and place them in the LoRAs folder inside the Waifu 2.2 folder.
[16:58] inside the Waifu 2.2 folder.
[16:58] inside the Waifu 2.2 folder. This relight LoRA helps the video keep
[17:00] This relight LoRA helps the video keep
[17:00] This relight LoRA helps the video keep more consistent and nicer lighting. Then
[17:03] more consistent and nicer lighting. Then
[17:03] more consistent and nicer lighting. Then we repeat the steps for this lighting
[17:04] we repeat the steps for this lighting
[17:05] we repeat the steps for this lighting LoRA that lets you generate with very
[17:07] LoRA that lets you generate with very
[17:07] LoRA that lets you generate with very low steps.
[17:08] low steps.
[17:08] low steps. Repeat for Poussin LoRA that is mainly
[17:11] Repeat for Poussin LoRA that is mainly
[17:11] Repeat for Poussin LoRA that is mainly used to improve and control video
[17:13] used to improve and control video
[17:13] used to improve and control video generation.
[17:14] generation.
[17:15] generation. Then repeat for reward LoRA. It nudges
[17:17] Then repeat for reward LoRA. It nudges
[17:17] Then repeat for reward LoRA. It nudges the video toward results people usually
[17:19] the video toward results people usually
[17:19] the video toward results people usually prefer, like nicer composition, clearer
[17:22] prefer, like nicer composition, clearer
[17:23] prefer, like nicer composition, clearer subjects, and more pleasing frames.
[17:25] subjects, and more pleasing frames.
[17:25] subjects, and more pleasing frames. And the last Laura, it's made to
[17:27] And the last Laura, it's made to
[17:28] And the last Laura, it's made to generate faster, usually by letting you
[17:30] generate faster, usually by letting you
[17:30] generate faster, usually by letting you use fewer steps while still keeping
[17:32] use fewer steps while still keeping
[17:32] use fewer steps while still keeping decent quality.
[17:34] decent quality.
[17:34] decent quality. Then we download the VAE.
[17:36] Then we download the VAE.
[17:36] Then we download the VAE. This VAE is the decoder that turns the 1
[17:39] This VAE is the decoder that turns the 1
[17:39] This VAE is the decoder that turns the 1 models data into clean video frames, and
[17:41] models data into clean video frames, and
[17:41] models data into clean video frames, and we save it in the VAE folder.
[17:44] we save it in the VAE folder.
[17:44] we save it in the VAE folder. Then we have the clip vision model.
[17:46] Then we have the clip vision model.
[17:46] Then we have the clip vision model. This lets comfy UI understand an image,
[17:49] This lets comfy UI understand an image,
[17:49] This lets comfy UI understand an image, so it can match style or content from a
[17:51] so it can match style or content from a
[17:51] so it can match style or content from a reference image.
[17:53] reference image.
[17:53] reference image. Save it in the clip vision folder.
[17:55] Save it in the clip vision folder.
[17:55] Save it in the clip vision folder. And the last model is the text encoder
[17:57] And the last model is the text encoder
[17:57] And the last model is the text encoder model that turns your prompt words into
[18:00] model that turns your prompt words into
[18:00] model that turns your prompt words into something 1 video can understand. So,
[18:02] something 1 video can understand. So,
[18:02] something 1 video can understand. So, save it in the text encoders folder.
[18:05] save it in the text encoders folder.
[18:05] save it in the text encoders folder. For nodes, again, you already have
[18:07] For nodes, again, you already have
[18:07] For nodes, again, you already have everything if you updated easy install.
[18:10] everything if you updated easy install.
[18:10] everything if you updated easy install. If not, go to manager and use install
[18:12] If not, go to manager and use install
[18:13] If not, go to manager and use install missing custom nodes, and install all
[18:15] missing custom nodes, and install all
[18:15] missing custom nodes, and install all the nodes it shows here.
[18:17] the nodes it shows here.
[18:17] the nodes it shows here. Or you can go to custom nodes manager,
[18:19] Or you can go to custom nodes manager,
[18:19] Or you can go to custom nodes manager, search for each node, and install it.
[18:22] search for each node, and install it.
[18:22] search for each node, and install it. Once you have the models downloaded and
[18:24] Once you have the models downloaded and
[18:24] Once you have the models downloaded and the nodes installed, you need to select
[18:26] the nodes installed, you need to select
[18:26] the nodes installed, you need to select the models in the nodes if they are
[18:28] the models in the nodes if they are
[18:28] the models in the nodes if they are different or are in a different folder.
[18:31] different or are in a different folder.
[18:31] different or are in a different folder. Just wait for the models to finish
[18:32] Just wait for the models to finish
[18:32] Just wait for the models to finish downloading, since there are many and
[18:34] downloading, since there are many and
[18:34] downloading, since there are many and some are big. So, we finished step one.
[18:37] some are big. So, we finished step one.
[18:38] some are big. So, we finished step one. Then for step two, you load an image
[18:40] Then for step two, you load an image
[18:40] Then for step two, you load an image here using the upload button, and you
[18:42] here using the upload button, and you
[18:42] here using the upload button, and you upload a video reference that is in the
[18:44] upload a video reference that is in the
[18:44] upload a video reference that is in the same ratio and similar composition if
[18:47] same ratio and similar composition if
[18:47] same ratio and similar composition if you want good results.
[18:48] you want good results.
[18:48] you want good results. You can see my image is a similar
[18:50] You can see my image is a similar
[18:50] You can see my image is a similar portrait image, and both are portrait.
[18:53] portrait image, and both are portrait.
[18:53] portrait image, and both are portrait. Then for step three, you adjust the
[18:55] Then for step three, you adjust the
[18:55] Then for step three, you adjust the video resolution. Change width and
[18:58] video resolution. Change width and
[18:58] video resolution. Change width and height to match the ratio of your image
[19:00] height to match the ratio of your image
[19:00] height to match the ratio of your image and video. You have suggestions here for
[19:02] and video. You have suggestions here for
[19:02] and video. You have suggestions here for each ratio and what sizes to use.
[19:05] each ratio and what sizes to use.
[19:05] each ratio and what sizes to use. Then for step four, you change this if
[19:08] Then for step four, you change this if
[19:08] Then for step four, you change this if it is not a person and it is something
[19:10] it is not a person and it is something
[19:10] it is not a person and it is something else.
[19:11] else.
[19:11] else. This is used to mask the subject we want
[19:13] This is used to mask the subject we want
[19:13] This is used to mask the subject we want to change in our video.
[19:15] to change in our video.
[19:15] to change in our video. Then you press the run button.
[19:17] Then you press the run button.
[19:17] Then you press the run button. I will not explain all this mess at the
[19:19] I will not explain all this mess at the
[19:19] I will not explain all this mess at the end, since it is too much. I mean, I get
[19:22] end, since it is too much. I mean, I get
[19:23] end, since it is too much. I mean, I get headaches trying to make it work, and I
[19:25] headaches trying to make it work, and I
[19:25] headaches trying to make it work, and I didn't build this workflow.
[19:26] didn't build this workflow.
[19:27] didn't build this workflow. The people who make the models and nodes
[19:28] The people who make the models and nodes
[19:28] The people who make the models and nodes come up with these nodes and
[19:30] come up with these nodes and
[19:30] come up with these nodes and combinations. I just reduce the number
[19:32] combinations. I just reduce the number
[19:32] combinations. I just reduce the number of nodes to use what we already have,
[19:34] of nodes to use what we already have,
[19:34] of nodes to use what we already have, and arranged it to be easy to use for
[19:36] and arranged it to be easy to use for
[19:36] and arranged it to be easy to use for beginners.
[19:37] beginners.
[19:38] beginners. So, don't stress if you don't understand
[19:39] So, don't stress if you don't understand
[19:39] So, don't stress if you don't understand everything that is happening, since I
[19:41] everything that is happening, since I
[19:41] everything that is happening, since I don't understand everything that is
[19:43] don't understand everything that is
[19:43] don't understand everything that is happening.
[19:44] happening.
[19:44] happening. But, you don't need to know everything
[19:45] But, you don't need to know everything
[19:45] But, you don't need to know everything that is happening inside a car to be
[19:47] that is happening inside a car to be
[19:47] that is happening inside a car to be able to drive that car.
[19:49] able to drive that car.
[19:49] able to drive that car. So, in short, what it does, it looks at
[19:52] So, in short, what it does, it looks at
[19:52] So, in short, what it does, it looks at the face in your video reference. As you
[19:54] the face in your video reference. As you
[19:54] the face in your video reference. As you can see, it is this kung fu woman. Then
[19:57] can see, it is this kung fu woman. Then
[19:57] can see, it is this kung fu woman. Then it identifies the body and makes that
[19:59] it identifies the body and makes that
[19:59] it identifies the body and makes that skeleton that does the same movements
[20:01] skeleton that does the same movements
[20:01] skeleton that does the same movements like in the reference video. Then it
[20:03] like in the reference video. Then it
[20:03] like in the reference video. Then it masks the character, so we can replace
[20:05] masks the character, so we can replace
[20:05] masks the character, so we can replace it with our own character from the
[20:07] it with our own character from the
[20:07] it with our own character from the image. That is done automatically by the
[20:10] image. That is done automatically by the
[20:10] image. That is done automatically by the prompt we added here, where we defined
[20:12] prompt we added here, where we defined
[20:12] prompt we added here, where we defined what to mask, the person in this case.
[20:15] what to mask, the person in this case.
[20:15] what to mask, the person in this case. And at the end, we get a video where the
[20:17] And at the end, we get a video where the
[20:17] And at the end, we get a video where the kung fu woman is replaced with the woman
[20:20] kung fu woman is replaced with the woman
[20:20] kung fu woman is replaced with the woman in red that does the exact same moves.
[20:23] in red that does the exact same moves.
[20:23] in red that does the exact same moves. And you have the final video in this
[20:25] And you have the final video in this
[20:25] And you have the final video in this node.
[20:26] node.
[20:26] node. Notice how the bracelets move, and how
[20:28] Notice how the bracelets move, and how
[20:28] Notice how the bracelets move, and how the woman is a little closer to match
[20:30] the woman is a little closer to match
[20:30] the woman is a little closer to match the video reference.
[20:32] the video reference.
[20:32] the video reference. Let's go to workflows again, and now
[20:34] Let's go to workflows again, and now
[20:34] Let's go to workflows again, and now let's replace the character and the
[20:35] let's replace the character and the
[20:35] let's replace the character and the background, too. Let's try this
[20:37] background, too. Let's try this
[20:37] background, too. Let's try this workflow. We already have the models, so
[20:40] workflow. We already have the models, so
[20:40] workflow. We already have the models, so let's move to step two, where we load an
[20:42] let's move to step two, where we load an
[20:42] let's move to step two, where we load an image. Let's upload this cute bunny, and
[20:45] image. Let's upload this cute bunny, and
[20:45] image. Let's upload this cute bunny, and for the video, I will use this kung fu
[20:47] for the video, I will use this kung fu
[20:47] for the video, I will use this kung fu panda that I generated with AI.
[20:50] panda that I generated with AI.
[20:50] panda that I generated with AI. And look at the result, how well it
[20:52] And look at the result, how well it
[20:52] And look at the result, how well it replicates the movement. [music]
[20:53] replicates the movement. [music]
[20:53] replicates the movement. [music] And of course, if the original video has
[20:55] And of course, if the original video has
[20:56] And of course, if the original video has audio, the generated video will have
[20:58] audio, the generated video will have
[20:58] audio, the generated video will have [music] the same audio, too.
[21:00] [music] the same audio, too.
[21:00] [music] the same audio, too. So, we got all the elements from our
[21:01] So, we got all the elements from our
[21:01] So, we got all the elements from our original image, not only the character,
[21:04] original image, not only the character,
[21:04] original image, not only the character, we also got the background.
[21:07] we also got the background.
[21:07] we also got the background. Let's move to the next workflow that is
[21:09] Let's move to the next workflow that is
[21:09] Let's move to the next workflow that is really good at animation called Waifu
[21:11] really good at animation called Waifu
[21:11] really good at animation called Waifu Scale. Even though I prefer Waifu
[21:13] Scale. Even though I prefer Waifu
[21:13] Scale. Even though I prefer Waifu realistic generation, I like to use
[21:16] realistic generation, I like to use
[21:16] realistic generation, I like to use scale for cartoons and other animations
[21:18] scale for cartoons and other animations
[21:18] scale for cartoons and other animations that are not realistic.
[21:20] that are not realistic.
[21:20] that are not realistic. But this workflow does need a real
[21:22] But this workflow does need a real
[21:22] But this workflow does need a real person to do the movement since I didn't
[21:24] person to do the movement since I didn't
[21:24] person to do the movement since I didn't see the skeleton for some of the cartoon
[21:26] see the skeleton for some of the cartoon
[21:26] see the skeleton for some of the cartoon videos I used as a reference.
[21:28] videos I used as a reference.
[21:28] videos I used as a reference. So let's see what we have here.
[21:30] So let's see what we have here.
[21:30] So let's see what we have here. We need those detection models that can
[21:32] We need those detection models that can
[21:32] We need those detection models that can see the person's body. So those go to
[21:34] see the person's body. So those go to
[21:34] see the person's body. So those go to the detection folder like before and you
[21:37] the detection folder like before and you
[21:37] the detection folder like before and you can see they are the same from the Waifu
[21:38] can see they are the same from the Waifu
[21:38] can see they are the same from the Waifu workflow from earlier.
[21:40] workflow from earlier.
[21:40] workflow from earlier. So all those three models are the same
[21:42] So all those three models are the same
[21:42] So all those three models are the same from the previous workflow.
[21:44] from the previous workflow.
[21:44] from the previous workflow. Then we need the scale model. Again, I
[21:47] Then we need the scale model. Again, I
[21:47] Then we need the scale model. Again, I will use an FP8 version, but you can use
[21:49] will use an FP8 version, but you can use
[21:49] will use an FP8 version, but you can use BF16 if you have a lot of VRAM.
[21:52] BF16 if you have a lot of VRAM.
[21:52] BF16 if you have a lot of VRAM. So let's download it, go to models, go
[21:55] So let's download it, go to models, go
[21:55] So let's download it, go to models, go to diffusion models, create a new folder
[21:58] to diffusion models, create a new folder
[21:58] to diffusion models, create a new folder and name it scale and save the model
[22:00] and name it scale and save the model
[22:00] and name it scale and save the model there.
[22:01] there.
[22:01] there. Then we need a LoRA. Let's go to the
[22:03] Then we need a LoRA. Let's go to the
[22:03] Then we need a LoRA. Let's go to the models folder then LoRAs and save it in
[22:06] models folder then LoRAs and save it in
[22:06] models folder then LoRAs and save it in the Waifu 2.2 folder.
[22:09] the Waifu 2.2 folder.
[22:09] the Waifu 2.2 folder. The clip vision model we should already
[22:11] The clip vision model we should already
[22:11] The clip vision model we should already have from the previous workflow and it
[22:13] have from the previous workflow and it
[22:13] have from the previous workflow and it goes to the clip vision folder and it is
[22:15] goes to the clip vision folder and it is
[22:15] goes to the clip vision folder and it is the same for text encoders.
[22:18] the same for text encoders.
[22:18] the same for text encoders. When I tried to place it in the text
[22:19] When I tried to place it in the text
[22:19] When I tried to place it in the text encoders folder, I already had it. And
[22:22] encoders folder, I already had it. And
[22:22] encoders folder, I already had it. And we need one more model for control.
[22:25] we need one more model for control.
[22:25] we need one more model for control. So let's go to the models folder again
[22:27] So let's go to the models folder again
[22:27] So let's go to the models folder again and this time we place it in the
[22:29] and this time we place it in the
[22:29] and this time we place it in the ControlNet folder. Make sure you select
[22:32] ControlNet folder. Make sure you select
[22:32] ControlNet folder. Make sure you select the model you downloaded here if it is
[22:34] the model you downloaded here if it is
[22:34] the model you downloaded here if it is different. Same for other nodes if you
[22:36] different. Same for other nodes if you
[22:36] different. Same for other nodes if you use different models or folders.
[22:38] use different models or folders.
[22:38] use different models or folders. Some models are big, so wait for them to
[22:40] Some models are big, so wait for them to
[22:40] Some models are big, so wait for them to download. After that, press R to refresh
[22:44] download. After that, press R to refresh
[22:44] download. After that, press R to refresh node definitions.
[22:45] node definitions.
[22:45] node definitions. Now let's move to step two. We load an
[22:48] Now let's move to step two. We load an
[22:48] Now let's move to step two. We load an image like this cartoon ballerina and
[22:51] image like this cartoon ballerina and
[22:51] image like this cartoon ballerina and then a video in a similar ratio.
[22:53] then a video in a similar ratio.
[22:53] then a video in a similar ratio. Remember, it needs to be a real person
[22:56] Remember, it needs to be a real person
[22:56] Remember, it needs to be a real person since for some cartoons it didn't work
[22:58] since for some cartoons it didn't work
[22:58] since for some cartoons it didn't work for me.
[22:59] for me.
[22:59] for me. Then for step three, for width and
[23:01] Then for step three, for width and
[23:01] Then for step three, for width and height, since it is trained on 512
[23:04] height, since it is trained on 512
[23:04] height, since it is trained on 512 video, it cannot do big videos. So, you
[23:07] video, it cannot do big videos. So, you
[23:07] video, it cannot do big videos. So, you need to use these resolutions.
[23:09] need to use these resolutions.
[23:09] need to use these resolutions. And for my tests, portrait 9:16 ratio
[23:12] And for my tests, portrait 9:16 ratio
[23:12] And for my tests, portrait 9:16 ratio gave me nice results. So, keep that size
[23:15] gave me nice results. So, keep that size
[23:15] gave me nice results. So, keep that size for portrait. Then you add the prompt
[23:17] for portrait. Then you add the prompt
[23:17] for portrait. Then you add the prompt explaining what is happening. In this
[23:19] explaining what is happening. In this
[23:19] explaining what is happening. In this case, the cartoon character is dancing.
[23:23] case, the cartoon character is dancing.
[23:23] case, the cartoon character is dancing. And then I put at the end this mess of
[23:25] And then I put at the end this mess of
[23:25] And then I put at the end this mess of nodes. It is quite hard to organize it
[23:27] nodes. It is quite hard to organize it
[23:27] nodes. It is quite hard to organize it to make it make sense, and also to be
[23:30] to make it make sense, and also to be
[23:30] to make it make sense, and also to be easy to use for beginners.
[23:32] easy to use for beginners.
[23:32] easy to use for beginners. So, you have everything you need in
[23:33] So, you have everything you need in
[23:34] So, you have everything you need in these four steps at the beginning, and
[23:36] these four steps at the beginning, and
[23:36] these four steps at the beginning, and the final video will be generated here.
[23:38] the final video will be generated here.
[23:38] the final video will be generated here. As for speed, it's quite slow, I would
[23:41] As for speed, it's quite slow, I would
[23:41] As for speed, it's quite slow, I would say. It takes more than 10 minutes to
[23:44] say. It takes more than 10 minutes to
[23:44] say. It takes more than 10 minutes to generate, and it can keep the audio from
[23:46] generate, and it can keep the audio from
[23:46] generate, and it can keep the audio from the reference video. So, it gets nice
[23:48] the reference video. So, it gets nice
[23:48] the reference video. So, it gets nice results.
[23:49] results.
[23:49] results. I also tried a landscape video, and it
[23:51] I also tried a landscape video, and it
[23:51] I also tried a landscape video, and it worked okay. But notice how it saw a
[23:53] worked okay. But notice how it saw a
[23:53] worked okay. But notice how it saw a pose in the woman in the painting. So,
[23:56] pose in the woman in the painting. So,
[23:56] pose in the woman in the painting. So, make sure you use videos with a single
[23:57] make sure you use videos with a single
[23:57] make sure you use videos with a single person.
[23:59] person.
[23:59] person. You can do multiple characters using
[24:01] You can do multiple characters using
[24:01] You can do multiple characters using this workflow, but it only worked okay
[24:04] this workflow, but it only worked okay
[24:04] this workflow, but it only worked okay for me with a 9:16 ratio. So, it didn't
[24:07] for me with a 9:16 ratio. So, it didn't
[24:07] for me with a 9:16 ratio. So, it didn't work with landscape. I'm not sure if
[24:09] work with landscape. I'm not sure if
[24:09] work with landscape. I'm not sure if it's a model thing, or if I just didn't
[24:12] it's a model thing, or if I just didn't
[24:12] it's a model thing, or if I just didn't know how to change something in the
[24:14] know how to change something in the
[24:14] know how to change something in the workflow.
[24:15] workflow.
[24:15] workflow. So, for step one, we have the same
[24:16] So, for step one, we have the same
[24:16] So, for step one, we have the same models. And for step two, we need a 9:16
[24:19] models. And for step two, we need a 9:16
[24:19] models. And for step two, we need a 9:16 ratio image that matches the number of
[24:21] ratio image that matches the number of
[24:21] ratio image that matches the number of people from the reference video. So,
[24:23] people from the reference video. So,
[24:23] people from the reference video. So, don't touch the width and height here.
[24:26] don't touch the width and height here.
[24:26] don't touch the width and height here. And here, make sure you add the number
[24:27] And here, make sure you add the number
[24:28] And here, make sure you add the number of people you have. In this case, I have
[24:30] of people you have. In this case, I have
[24:30] of people you have. In this case, I have three.
[24:31] three.
[24:31] three. Then add a prompt describing it. I put
[24:33] Then add a prompt describing it. I put
[24:34] Then add a prompt describing it. I put something like the cartoon characters
[24:35] something like the cartoon characters
[24:35] something like the cartoon characters are dancing, but you can specify more,
[24:38] are dancing, but you can specify more,
[24:38] are dancing, but you can specify more, like the bunny and so on. So, it's more
[24:40] like the bunny and so on. So, it's more
[24:40] like the bunny and so on. So, it's more accurate. And the final result is quite
[24:42] accurate. And the final result is quite
[24:42] accurate. And the final result is quite [music] nice. The bunnies are dancing
[24:45] [music] nice. The bunnies are dancing
[24:45] [music] nice. The bunnies are dancing like in the reference video.
[24:47] like in the reference video.
[24:47] like in the reference video. And like I said, if you try landscape,
[24:49] And like I said, if you try landscape,
[24:49] And like I said, if you try landscape, like I tried with this bunny image, it
[24:51] like I tried with this bunny image, it
[24:51] like I tried with this bunny image, it didn't keep the bunny characters, and it
[24:53] didn't keep the bunny characters, and it
[24:53] didn't keep the bunny characters, and it just kind of removed them [music] and
[24:55] just kind of removed them [music] and
[24:55] just kind of removed them [music] and did other characters instead.
[24:58] did other characters instead.
[24:58] did other characters instead. Let's move to one of my favorite
[24:59] Let's move to one of my favorite
[24:59] Let's move to one of my favorite workflows to use, Infinite Talk. I added
[25:02] workflows to use, Infinite Talk. I added
[25:02] workflows to use, Infinite Talk. I added a few of them here for different
[25:03] a few of them here for different
[25:04] a few of them here for different durations, and you will see why in a
[25:05] durations, and you will see why in a
[25:05] durations, and you will see why in a minute. Let's open this 6-second
[25:08] minute. Let's open this 6-second
[25:08] minute. Let's open this 6-second workflow, close this, and close the
[25:10] workflow, close this, and close the
[25:10] workflow, close this, and close the workflow. With this workflow, I was able
[25:13] workflow. With this workflow, I was able
[25:13] workflow. With this workflow, I was able to organize it better.
[25:14] to organize it better.
[25:15] to organize it better. But, the more seconds we want to
[25:16] But, the more seconds we want to
[25:16] But, the more seconds we want to generate, the more of these nodes we
[25:18] generate, the more of these nodes we
[25:18] generate, the more of these nodes we need, since it extends the video with 3
[25:20] need, since it extends the video with 3
[25:20] need, since it extends the video with 3 seconds. This fixes the problem we used
[25:23] seconds. This fixes the problem we used
[25:23] seconds. This fixes the problem we used to have where it downgraded in quality
[25:25] to have where it downgraded in quality
[25:25] to have where it downgraded in quality the longer it was.
[25:27] the longer it was.
[25:27] the longer it was. So, let's start with step one, the
[25:29] So, let's start with step one, the
[25:29] So, let's start with step one, the models. We use, in this case, a 1.2.1
[25:33] models. We use, in this case, a 1.2.1
[25:33] models. We use, in this case, a 1.2.1 model, and we download it from here.
[25:35] model, and we download it from here.
[25:35] model, and we download it from here. Let's go to the models folder, then to
[25:37] Let's go to the models folder, then to
[25:37] Let's go to the models folder, then to the diffusion models folder. Let's
[25:39] the diffusion models folder. Let's
[25:39] the diffusion models folder. Let's create a 1.2.1 folder and save the model
[25:42] create a 1.2.1 folder and save the model
[25:42] create a 1.2.1 folder and save the model in that folder. Then, we need a Laura.
[25:46] in that folder. Then, we need a Laura.
[25:46] in that folder. Then, we need a Laura. Let's go to models, and if we look at
[25:48] Let's go to models, and if we look at
[25:48] Let's go to models, and if we look at the 1.2.2 Lauras instead of the 2.1, you
[25:52] the 1.2.2 Lauras instead of the 2.1, you
[25:52] the 1.2.2 Lauras instead of the 2.1, you can see we already have it from previous
[25:54] can see we already have it from previous
[25:54] can see we already have it from previous workflows. So, I will use the same one.
[25:57] workflows. So, I will use the same one.
[25:57] workflows. So, I will use the same one. Then, we need the Infinite Talk model. I
[25:59] Then, we need the Infinite Talk model. I
[25:59] Then, we need the Infinite Talk model. I use the FP16 version. Go to models, then
[26:03] use the FP16 version. Go to models, then
[26:03] use the FP16 version. Go to models, then to model patches, and save the model
[26:05] to model patches, and save the model
[26:05] to model patches, and save the model there.
[26:05] there.
[26:06] there. Then, we need this audio encoder. Even
[26:08] Then, we need this audio encoder. Even
[26:08] Then, we need this audio encoder. Even if it says Chinese, it is the right
[26:10] if it says Chinese, it is the right
[26:10] if it says Chinese, it is the right model for this workflow, and it can do
[26:12] model for this workflow, and it can do
[26:12] model for this workflow, and it can do English. So, in the models folder, we
[26:14] English. So, in the models folder, we
[26:14] English. So, in the models folder, we look for audio encoders, and we save the
[26:16] look for audio encoders, and we save the
[26:16] look for audio encoders, and we save the model there.
[26:17] model there.
[26:18] model there. Then, for the text encoder, we should
[26:19] Then, for the text encoder, we should
[26:19] Then, for the text encoder, we should already have it. So, it goes to the text
[26:22] already have it. So, it goes to the text
[26:22] already have it. So, it goes to the text encoders folder, and I will not replace
[26:24] encoders folder, and I will not replace
[26:24] encoders folder, and I will not replace it since I already have it. And the last
[26:26] it since I already have it. And the last
[26:26] it since I already have it. And the last one is the VAE, and we save it in the
[26:29] one is the VAE, and we save it in the
[26:29] one is the VAE, and we save it in the VAE folder. And again, I already have
[26:31] VAE folder. And again, I already have
[26:31] VAE folder. And again, I already have that one.
[26:32] that one.
[26:32] that one. So, step one is done now.
[26:35] So, step one is done now.
[26:35] So, step one is done now. Press R to refresh node definitions,
[26:38] Press R to refresh node definitions,
[26:38] Press R to refresh node definitions, load the right models, and it should see
[26:40] load the right models, and it should see
[26:40] load the right models, and it should see them if you have the same folders and
[26:42] them if you have the same folders and
[26:42] them if you have the same folders and names like I have.
[26:44] names like I have.
[26:44] names like I have. Then, for step two, we need to load an
[26:46] Then, for step two, we need to load an
[26:46] Then, for step two, we need to load an audio file with the voiceover we need. I
[26:49] audio file with the voiceover we need. I
[26:49] audio file with the voiceover we need. I have here a 6-second audio. If you play
[26:52] have here a 6-second audio. If you play
[26:52] have here a 6-second audio. If you play it, you will see it ends at 6 seconds.
[26:55] it, you will see it ends at 6 seconds.
[26:55] it, you will see it ends at 6 seconds. You can use start time to start at a
[26:57] You can use start time to start at a
[26:57] You can use start time to start at a different second than zero. Maybe it
[26:59] different second than zero. Maybe it
[26:59] different second than zero. Maybe it starts talking at second two or
[27:00] starts talking at second two or
[27:00] starts talking at second two or something. And duration is how many
[27:02] something. And duration is how many
[27:02] something. And duration is how many seconds you want. Then we need an image.
[27:05] seconds you want. Then we need an image.
[27:05] seconds you want. Then we need an image. It works well for portrait images where
[27:07] It works well for portrait images where
[27:07] It works well for portrait images where the mouth is visible, like this image
[27:09] the mouth is visible, like this image
[27:09] the mouth is visible, like this image with this woman.
[27:11] with this woman.
[27:11] with this woman. For the prompt, you cannot do much
[27:13] For the prompt, you cannot do much
[27:13] For the prompt, you cannot do much animation. It will move, but you cannot
[27:15] animation. It will move, but you cannot
[27:15] animation. It will move, but you cannot make it walk and talk at the same time
[27:18] make it walk and talk at the same time
[27:18] make it walk and talk at the same time or dance and talk. So, it's more for a
[27:20] or dance and talk. So, it's more for a
[27:20] or dance and talk. So, it's more for a character talking. Then for video size,
[27:23] character talking. Then for video size,
[27:23] character talking. Then for video size, the bigger it is, the more time it
[27:25] the bigger it is, the more time it
[27:25] the bigger it is, the more time it takes, and it can do only HD videos.
[27:29] takes, and it can do only HD videos.
[27:29] takes, and it can do only HD videos. And then this is the part where the
[27:30] And then this is the part where the
[27:30] And then this is the part where the video is generated using a 1 infinite
[27:33] video is generated using a 1 infinite
[27:33] video is generated using a 1 infinite talk-to-video node, a K sampler, and the
[27:36] talk-to-video node, a K sampler, and the
[27:36] talk-to-video node, a K sampler, and the video combine node that saves the video.
[27:39] video combine node that saves the video.
[27:39] video combine node that saves the video. Then it extends the video with another 3
[27:41] Then it extends the video with another 3
[27:41] Then it extends the video with another 3 seconds to get to 6 seconds in total.
[27:44] seconds to get to 6 seconds in total.
[27:44] seconds to get to 6 seconds in total. You can see I enabled it to save only
[27:46] You can see I enabled it to save only
[27:46] You can see I enabled it to save only the final video, not the one with 3
[27:49] the final video, not the one with 3
[27:49] the final video, not the one with 3 seconds. But you can do that if you
[27:50] seconds. But you can do that if you
[27:51] seconds. But you can do that if you want. And if the audio is 4 or 5
[27:53] want. And if the audio is 4 or 5
[27:53] want. And if the audio is 4 or 5 seconds, not 6, you can enable trim to
[27:56] seconds, not 6, you can enable trim to
[27:56] seconds, not 6, you can enable trim to audio so the video is cut to the
[27:58] audio so the video is cut to the
[27:58] audio so the video is cut to the duration of the audio.
[28:00] duration of the audio.
[28:00] duration of the audio. Let's run the workflow. And the result
[28:02] Let's run the workflow. And the result
[28:02] Let's run the workflow. And the result is this one.
[28:03] is this one.
[28:03] is this one. Hey, I'm AI-generated.
[28:06] Hey, I'm AI-generated.
[28:06] Hey, I'm AI-generated. Be honest, do you like my voice and does
[28:09] Be honest, do you like my voice and does
[28:09] Be honest, do you like my voice and does it feel real? So, we saw it at 6
[28:11] it feel real? So, we saw it at 6
[28:11] it feel real? So, we saw it at 6 seconds. Now let me show you one
[28:13] seconds. Now let me show you one
[28:13] seconds. Now let me show you one extended to 9 seconds. It can do either
[28:16] extended to 9 seconds. It can do either
[28:16] extended to 9 seconds. It can do either 7, 8, or 9 seconds video.
[28:20] 7, 8, or 9 seconds video.
[28:20] 7, 8, or 9 seconds video. In the previous workflow, it was
[28:22] In the previous workflow, it was
[28:22] In the previous workflow, it was extended to 6 seconds, and in this one
[28:24] extended to 6 seconds, and in this one
[28:24] extended to 6 seconds, and in this one we extended to 9 seconds, and you can
[28:27] we extended to 9 seconds, and you can
[28:27] we extended to 9 seconds, and you can keep extending it. All you need to do is
[28:29] keep extending it. All you need to do is
[28:29] keep extending it. All you need to do is select all these nodes, then use the
[28:32] select all these nodes, then use the
[28:32] select all these nodes, then use the shortcut control plus shift plus V to
[28:34] shortcut control plus shift plus V to
[28:34] shortcut control plus shift plus V to paste the nodes with links connected.
[28:37] paste the nodes with links connected.
[28:37] paste the nodes with links connected. Move it up, and you can see everything
[28:39] Move it up, and you can see everything
[28:39] Move it up, and you can see everything is connected. We just need to do some
[28:41] is connected. We just need to do some
[28:41] is connected. We just need to do some changes.
[28:42] changes.
[28:42] changes. So, we need the last batch images and
[28:44] So, we need the last batch images and
[28:44] So, we need the last batch images and connect it to previous frame because
[28:47] connect it to previous frame because
[28:47] connect it to previous frame because before it was connected to this one
[28:49] before it was connected to this one
[28:49] before it was connected to this one instead.
[28:50] instead.
[28:50] instead. And then we need to connect the batch
[28:51] And then we need to connect the batch
[28:51] And then we need to connect the batch images to this image zero because before
[28:54] images to this image zero because before
[28:54] images to this image zero because before it was connected to this one. So now our
[28:57] it was connected to this one. So now our
[28:57] it was connected to this one. So now our video is extended. I turn off this
[28:59] video is extended. I turn off this
[28:59] video is extended. I turn off this setting and I enable it in the last node
[29:01] setting and I enable it in the last node
[29:01] setting and I enable it in the last node only since I want it to save only after
[29:03] only since I want it to save only after
[29:04] only since I want it to save only after it combines all those previous videos
[29:06] it combines all those previous videos
[29:06] it combines all those previous videos into one.
[29:07] into one.
[29:07] into one. To make it easier, I created a few
[29:09] To make it easier, I created a few
[29:09] To make it easier, I created a few longer ones up to 34 seconds since I
[29:12] longer ones up to 34 seconds since I
[29:12] longer ones up to 34 seconds since I rarely do longer videos than that
[29:14] rarely do longer videos than that
[29:14] rarely do longer videos than that because it takes over half an hour to do
[29:16] because it takes over half an hour to do
[29:16] because it takes over half an hour to do it. So I have this manual extend and you
[29:19] it. So I have this manual extend and you
[29:19] it. So I have this manual extend and you can see I duplicated those nodes a lot
[29:20] can see I duplicated those nodes a lot
[29:20] can see I duplicated those nodes a lot of times. So now you can do from 3 to 34
[29:23] of times. So now you can do from 3 to 34
[29:23] of times. So now you can do from 3 to 34 seconds easily.
[29:25] seconds easily.
[29:25] seconds easily. Right now, by default, it does 3
[29:27] Right now, by default, it does 3
[29:27] Right now, by default, it does 3 seconds. So if I go and enable this
[29:30] seconds. So if I go and enable this
[29:30] seconds. So if I go and enable this group, it will enable those nodes from
[29:32] group, it will enable those nodes from
[29:32] group, it will enable those nodes from that group that do up to 6 seconds. If I
[29:36] that group that do up to 6 seconds. If I
[29:36] that group that do up to 6 seconds. If I want 9 seconds, I enable both 6 and 9
[29:39] want 9 seconds, I enable both 6 and 9
[29:39] want 9 seconds, I enable both 6 and 9 seconds because if you enable only the 9
[29:42] seconds because if you enable only the 9
[29:42] seconds because if you enable only the 9 seconds, you basically have the base 3
[29:45] seconds, you basically have the base 3
[29:45] seconds, you basically have the base 3 seconds and another 3 seconds extended.
[29:47] seconds and another 3 seconds extended.
[29:47] seconds and another 3 seconds extended. So you need both of those. If you want
[29:50] So you need both of those. If you want
[29:50] So you need both of those. If you want 11 seconds, then you enable the first
[29:52] 11 seconds, then you enable the first
[29:52] 11 seconds, then you enable the first three and so on. So it's easy to adjust
[29:54] three and so on. So it's easy to adjust
[29:54] three and so on. So it's easy to adjust the duration you want for the video
[29:56] the duration you want for the video
[29:56] the duration you want for the video depending on the audio length. And to
[29:59] depending on the audio length. And to
[29:59] depending on the audio length. And to make it even easier and for you to press
[30:01] make it even easier and for you to press
[30:01] make it even easier and for you to press fewer buttons, I did an easy extend
[30:03] fewer buttons, I did an easy extend
[30:03] fewer buttons, I did an easy extend version that took a while to figure out
[30:05] version that took a while to figure out
[30:05] version that took a while to figure out with the help of AST from Discord.
[30:07] with the help of AST from Discord.
[30:07] with the help of AST from Discord. For this one, you just enable the right
[30:09] For this one, you just enable the right
[30:09] For this one, you just enable the right number of seconds you want. So if I want
[30:11] number of seconds you want. So if I want
[30:11] number of seconds you want. So if I want 20, I enable that and it will
[30:13] 20, I enable that and it will
[30:13] 20, I enable that and it will automatically deactivate the other
[30:15] automatically deactivate the other
[30:15] automatically deactivate the other options. So no more multiple nodes
[30:18] options. So no more multiple nodes
[30:18] options. So no more multiple nodes enabled. You just click the duration and
[30:21] enabled. You just click the duration and
[30:21] enabled. You just click the duration and it knows what groups to enable and
[30:22] it knows what groups to enable and
[30:22] it knows what groups to enable and disable. We did that using some tools
[30:25] disable. We did that using some tools
[30:25] disable. We did that using some tools from RG3 like node collectors and so on
[30:28] from RG3 like node collectors and so on
[30:28] from RG3 like node collectors and so on to make it work.
[30:29] to make it work.
[30:29] to make it work. So the process is simple. You load the
[30:32] So the process is simple. You load the
[30:32] So the process is simple. You load the audio file, load the person you want to
[30:34] audio file, load the person you want to
[30:34] audio file, load the person you want to talk, add the prompt like the man is
[30:37] talk, add the prompt like the man is
[30:37] talk, add the prompt like the man is talking, the woman is talking. You can
[30:39] talking, the woman is talking. You can
[30:39] talking, the woman is talking. You can say sometimes what they do with their
[30:41] say sometimes what they do with their
[30:41] say sometimes what they do with their hands maybe.
[30:42] hands maybe.
[30:42] hands maybe. Adjust the ratio to match the image
[30:44] Adjust the ratio to match the image
[30:44] Adjust the ratio to match the image ratio. And if you do an HD video, it
[30:47] ratio. And if you do an HD video, it
[30:47] ratio. And if you do an HD video, it will take more time to generate. Then
[30:49] will take more time to generate. Then
[30:49] will take more time to generate. Then set the duration with a single click,
[30:51] set the duration with a single click,
[30:51] set the duration with a single click, like 9 seconds, and that is all. You can
[30:54] like 9 seconds, and that is all. You can
[30:54] like 9 seconds, and that is all. You can press run and have fun.
[30:56] press run and have fun.
[30:56] press run and have fun. Here are some examples I did.
[30:58] Here are some examples I did.
[30:58] Here are some examples I did. So, quick story. I tried the new
[31:01] So, quick story. I tried the new
[31:01] So, quick story. I tried the new infinite talk workflow and it's looking
[31:03] infinite talk workflow and it's looking
[31:03] infinite talk workflow and it's looking great so far. Hi, I'm Pixie Girl. Today,
[31:06] great so far. Hi, I'm Pixie Girl. Today,
[31:06] great so far. Hi, I'm Pixie Girl. Today, I'm presenting the infinite talk
[31:08] I'm presenting the infinite talk
[31:08] I'm presenting the infinite talk workflow and I'm so happy you're here.
[31:12] workflow and I'm so happy you're here.
[31:12] workflow and I'm so happy you're here. >> [laughter]
[31:12] >> [laughter]
[31:12] >> [laughter] >> Are you ready? Let's move to LTX version
[31:14] >> Are you ready? Let's move to LTX version
[31:14] >> Are you ready? Let's move to LTX version 2 workflows.
[31:16] 2 workflows.
[31:16] 2 workflows. They can do bigger resolution videos and
[31:18] They can do bigger resolution videos and
[31:18] They can do bigger resolution videos and they can be faster than the 1 model. But
[31:21] they can be faster than the 1 model. But
[31:21] they can be faster than the 1 model. But that doesn't mean they are better than 1
[31:22] that doesn't mean they are better than 1
[31:22] that doesn't mean they are better than 1 models.
[31:23] models.
[31:23] models. In fact, because it generates faster, it
[31:26] In fact, because it generates faster, it
[31:26] In fact, because it generates faster, it also makes more mistakes and the prompt
[31:29] also makes more mistakes and the prompt
[31:29] also makes more mistakes and the prompt understanding is not as good as 1, but
[31:31] understanding is not as good as 1, but
[31:31] understanding is not as good as 1, but still they are useful.
[31:34] still they are useful.
[31:34] still they are useful. Let's download the LTX model and then
[31:36] Let's download the LTX model and then
[31:36] Let's download the LTX model and then you need to place it in the checkpoints
[31:37] you need to place it in the checkpoints
[31:37] you need to place it in the checkpoints folder and create an LTX2 folder there
[31:40] folder and create an LTX2 folder there
[31:40] folder and create an LTX2 folder there and place it inside.
[31:42] and place it inside.
[31:42] and place it inside. But let me show you what happens if you
[31:43] But let me show you what happens if you
[31:43] But let me show you what happens if you place it in the wrong folder.
[31:45] place it in the wrong folder.
[31:45] place it in the wrong folder. Let's say I place it in the diffusion
[31:47] Let's say I place it in the diffusion
[31:47] Let's say I place it in the diffusion models folder instead. I create a new
[31:50] models folder instead. I create a new
[31:50] models folder instead. I create a new folder, name it LTX2,
[31:53] folder, name it LTX2,
[31:53] folder, name it LTX2, and I save the model there. Remember,
[31:56] and I save the model there. Remember,
[31:56] and I save the model there. Remember, under each model, I put the folder where
[31:58] under each model, I put the folder where
[31:58] under each model, I put the folder where you need to save it.
[32:00] you need to save it.
[32:00] you need to save it. Then let's get the text encoder model.
[32:02] Then let's get the text encoder model.
[32:02] Then let's get the text encoder model. We go to models, then to text encoders,
[32:05] We go to models, then to text encoders,
[32:05] We go to models, then to text encoders, and we save it there.
[32:07] and we save it there.
[32:07] and we save it there. Then we need a latent upscale model and
[32:09] Then we need a latent upscale model and
[32:09] Then we need a latent upscale model and I just saw I forgot here to change the
[32:11] I just saw I forgot here to change the
[32:11] I just saw I forgot here to change the folder name. That happens when you work
[32:13] folder name. That happens when you work
[32:13] folder name. That happens when you work hours in ComfyUI with all these complex
[32:16] hours in ComfyUI with all these complex
[32:16] hours in ComfyUI with all these complex models, you always forget to change
[32:18] models, you always forget to change
[32:18] models, you always forget to change something.
[32:19] something.
[32:19] something. So, let me edit this really quick so you
[32:20] So, let me edit this really quick so you
[32:20] So, let me edit this really quick so you have the right folder. Instead of VAE,
[32:23] have the right folder. Instead of VAE,
[32:23] have the right folder. Instead of VAE, it is latent upscale models.
[32:26] it is latent upscale models.
[32:26] it is latent upscale models. So, we download the model, go to models,
[32:29] So, we download the model, go to models,
[32:29] So, we download the model, go to models, then to the latent upscale models folder
[32:32] then to the latent upscale models folder
[32:32] then to the latent upscale models folder and save it there.
[32:33] and save it there.
[32:33] and save it there. Now we press refresh to see the models.
[32:36] Now we press refresh to see the models.
[32:36] Now we press refresh to see the models. And when we go to the load checkpoint
[32:38] And when we go to the load checkpoint
[32:38] And when we go to the load checkpoint node, we cannot see the LTX model
[32:40] node, we cannot see the LTX model
[32:40] node, we cannot see the LTX model because as the node says, it looks in
[32:43] because as the node says, it looks in
[32:43] because as the node says, it looks in checkpoints, not in the diffusion models
[32:45] checkpoints, not in the diffusion models
[32:45] checkpoints, not in the diffusion models folder.
[32:46] folder.
[32:46] folder. So, from the diffusion models folder, I
[32:48] So, from the diffusion models folder, I
[32:48] So, from the diffusion models folder, I will cut this LTX2 folder, then I go to
[32:51] will cut this LTX2 folder, then I go to
[32:51] will cut this LTX2 folder, then I go to models, then the checkpoints folder, and
[32:55] models, then the checkpoints folder, and
[32:55] models, then the checkpoints folder, and I paste it there.
[32:57] I paste it there.
[32:57] I paste it there. So, now when we go to ComfyUI again, and
[32:59] So, now when we go to ComfyUI again, and
[32:59] So, now when we go to ComfyUI again, and we refresh node definitions with R, we
[33:02] we refresh node definitions with R, we
[33:02] we refresh node definitions with R, we are able to see that model.
[33:04] are able to see that model.
[33:04] are able to see that model. Now, the same model is loaded also in
[33:06] Now, the same model is loaded also in
[33:06] Now, the same model is loaded also in the audio VAE encoder, and also in the
[33:09] the audio VAE encoder, and also in the
[33:09] the audio VAE encoder, and also in the audio text encoder.
[33:11] audio text encoder.
[33:11] audio text encoder. Then we load the Gemma text encoder and
[33:14] Then we load the Gemma text encoder and
[33:14] Then we load the Gemma text encoder and the upscale model.
[33:15] the upscale model.
[33:15] the upscale model. Step one is done, so let's move to step
[33:18] Step one is done, so let's move to step
[33:18] Step one is done, so let's move to step two. We load the image using the upload
[33:20] two. We load the image using the upload
[33:20] two. We load the image using the upload button, then we adjust the size of the
[33:22] button, then we adjust the size of the
[33:22] button, then we adjust the size of the video to match the ratio of our image.
[33:25] video to match the ratio of our image.
[33:25] video to match the ratio of our image. It can, in theory, do full HD videos if
[33:28] It can, in theory, do full HD videos if
[33:29] It can, in theory, do full HD videos if you have enough VRAM, but the results I
[33:31] you have enough VRAM, but the results I
[33:31] you have enough VRAM, but the results I got weren't that great. I have something
[33:34] got weren't that great. I have something
[33:34] got weren't that great. I have something to tell you.
[33:36] to tell you.
[33:36] to tell you. Are you ready?
[33:38] Are you ready?
[33:38] Are you ready? And all dimensions must be multiples of
[33:40] And all dimensions must be multiples of
[33:40] And all dimensions must be multiples of 32, so try different widths and heights
[33:43] 32, so try different widths and heights
[33:43] 32, so try different widths and heights that fit that 32 multiple. Then, for
[33:46] that fit that 32 multiple. Then, for
[33:46] that fit that 32 multiple. Then, for video duration, since it does 25 frames
[33:49] video duration, since it does 25 frames
[33:49] video duration, since it does 25 frames per second, you need the total frame
[33:52] per second, you need the total frame
[33:52] per second, you need the total frame count to be divisible by eight, plus you
[33:55] count to be divisible by eight, plus you
[33:55] count to be divisible by eight, plus you add an extra frame. And I added here a
[33:58] add an extra frame. And I added here a
[33:58] add an extra frame. And I added here a list with frames you can use up to 15
[34:00] list with frames you can use up to 15
[34:00] list with frames you can use up to 15 seconds. You can calculate more if you
[34:02] seconds. You can calculate more if you
[34:02] seconds. You can calculate more if you need. I'm not sure exactly how many
[34:04] need. I'm not sure exactly how many
[34:04] need. I'm not sure exactly how many seconds it can do, but usually people
[34:07] seconds it can do, but usually people
[34:07] seconds it can do, but usually people don't do that long.
[34:08] don't do that long.
[34:08] don't do that long. Then, you need a prompt.
[34:10] Then, you need a prompt.
[34:10] Then, you need a prompt. You describe what you want to happen,
[34:12] You describe what you want to happen,
[34:13] You describe what you want to happen, and I included a link to a post with a
[34:14] and I included a link to a post with a
[34:14] and I included a link to a post with a guide for how to prompt for LTX.
[34:17] guide for how to prompt for LTX.
[34:17] guide for how to prompt for LTX. Click here, and you can find prompts
[34:19] Click here, and you can find prompts
[34:19] Click here, and you can find prompts with examples of results for those
[34:21] with examples of results for those
[34:21] with examples of results for those prompts. So, you can get inspiration on
[34:24] prompts. So, you can get inspiration on
[34:24] prompts. So, you can get inspiration on how to prompt for it and what might
[34:25] how to prompt for it and what might
[34:25] how to prompt for it and what might help, even if it doesn't follow the
[34:27] help, even if it doesn't follow the
[34:27] help, even if it doesn't follow the prompt all the time. But, the advantage
[34:30] prompt all the time. But, the advantage
[34:30] prompt all the time. But, the advantage of LTX that one doesn't have is audio.
[34:33] of LTX that one doesn't have is audio.
[34:33] of LTX that one doesn't have is audio. It can generate video with audio, even
[34:35] It can generate video with audio, even
[34:35] It can generate video with audio, even if sometimes it can sound a little
[34:36] if sometimes it can sound a little
[34:37] if sometimes it can sound a little robotic.
[34:38] robotic.
[34:38] robotic. Let's hope they fix it in the next
[34:39] Let's hope they fix it in the next
[34:39] Let's hope they fix it in the next models.
[34:41] models.
[34:41] models. Then you run the workflow. After that,
[34:43] Then you run the workflow. After that,
[34:43] Then you run the workflow. After that, you have these nodes where it does the
[34:44] you have these nodes where it does the
[34:44] you have these nodes where it does the magic in the first sampler, then it is
[34:47] magic in the first sampler, then it is
[34:47] magic in the first sampler, then it is upscaled in the second one.
[34:49] upscaled in the second one.
[34:49] upscaled in the second one. So, I didn't play with those settings
[34:51] So, I didn't play with those settings
[34:51] So, I didn't play with those settings since it works as it is, and the final
[34:53] since it works as it is, and the final
[34:53] since it works as it is, and the final video is generated here.
[34:55] video is generated here.
[34:55] video is generated here. So, let me show you a few examples
[34:56] So, let me show you a few examples
[34:57] So, let me show you a few examples generated with it.
[35:03] I have something to tell you.
[35:06] I have something to tell you.
[35:06] I have something to tell you. Are you ready?
[35:08] Are you ready?
[35:08] Are you ready? I have something to tell you.
[35:10] I have something to tell you.
[35:10] I have something to tell you. Are you ready?
[35:16] >> [music]
[35:26] [music]
[35:32] [music]
[35:37] [music]
[35:46] [music]
[35:48] [music]
[35:48] [music] >> So, with LTX, it's kind of a lottery.
[35:50] >> So, with LTX, it's kind of a lottery.
[35:50] >> So, with LTX, it's kind of a lottery. Sometimes you get bad results, sometimes
[35:52] Sometimes you get bad results, sometimes
[35:53] Sometimes you get bad results, sometimes okay results.
[35:54] okay results.
[35:54] okay results. It might also be the model influencing
[35:56] It might also be the model influencing
[35:56] It might also be the model influencing the results since it is a distilled
[35:58] the results since it is a distilled
[35:58] the results since it is a distilled model.
[35:59] model.
[35:59] model. But, my favorite is this one with custom
[36:00] But, my favorite is this one with custom
[36:00] But, my favorite is this one with custom audio. For this workflow, I need
[36:03] audio. For this workflow, I need
[36:03] audio. For this workflow, I need different models. So, make sure you
[36:04] different models. So, make sure you
[36:04] different models. So, make sure you download them in the right folder
[36:06] download them in the right folder
[36:06] download them in the right folder according to this note. Then you load an
[36:08] according to this note. Then you load an
[36:08] according to this note. Then you load an image, and you also load an audio file,
[36:11] image, and you also load an audio file,
[36:11] image, and you also load an audio file, either singing or talking.
[36:13] either singing or talking.
[36:13] either singing or talking. Let's say I use this woman's singing
[36:15] Let's say I use this woman's singing
[36:15] Let's say I use this woman's singing audio.
[36:16] audio.
[36:16] audio. Then for the prompt, you add a woman is
[36:18] Then for the prompt, you add a woman is
[36:18] Then for the prompt, you add a woman is singing and some extra details of what
[36:21] singing and some extra details of what
[36:21] singing and some extra details of what she does if you want, or a woman is
[36:23] she does if you want, or a woman is
[36:23] she does if you want, or a woman is talking and what she does. Then for
[36:26] talking and what she does. Then for
[36:26] talking and what she does. Then for duration, you set the duration of the
[36:28] duration, you set the duration of the
[36:28] duration, you set the duration of the audio. If you play the audio, it should
[36:30] audio. If you play the audio, it should
[36:30] audio. If you play the audio, it should show you how long it is. So, you put
[36:32] show you how long it is. So, you put
[36:32] show you how long it is. So, you put that value here, 9 seconds in my case.
[36:36] that value here, 9 seconds in my case.
[36:36] that value here, 9 seconds in my case. And then you get the result in this
[36:37] And then you get the result in this
[36:37] And then you get the result in this node.
[36:38] node.
[36:38] node. And here are some results I got.
[36:44] >> [music]
[36:48] [laughter]
[36:49] [laughter]
[36:49] [laughter] >> Hi, I'm Pixie Girl. Today, I'm
[36:51] >> Hi, I'm Pixie Girl. Today, I'm
[36:52] >> Hi, I'm Pixie Girl. Today, I'm presenting the Infinite Talk workflow,
[36:54] presenting the Infinite Talk workflow,
[36:54] presenting the Infinite Talk workflow, and I'm so happy you're here.
[36:57] and I'm so happy you're here.
[36:57] and I'm so happy you're here. Are you ready?
[37:03] >> [music]
[37:06] [laughter]
[37:07] [laughter]
[37:07] [laughter] >> Hi, I'm Pixie Girl. Today, I'm
[37:10] >> Hi, I'm Pixie Girl. Today, I'm
[37:10] >> Hi, I'm Pixie Girl. Today, I'm presenting the Infinite Talk workflow,
[37:12] presenting the Infinite Talk workflow,
[37:12] presenting the Infinite Talk workflow, and I'm so happy you're here.
[37:14] and I'm so happy you're here.
[37:14] and I'm so happy you're here. >> [laughter]
[37:15] >> [laughter]
[37:15] >> [laughter] >> Are you ready? And after you have a nice
[37:18] >> Are you ready? And after you have a nice
[37:18] >> Are you ready? And after you have a nice video, you want it bigger, right? I
[37:20] video, you want it bigger, right? I
[37:20] video, you want it bigger, right? I usually use Topaz Video AI, but there
[37:23] usually use Topaz Video AI, but there
[37:23] usually use Topaz Video AI, but there are options in ComfyUI if you have
[37:25] are options in ComfyUI if you have
[37:25] are options in ComfyUI if you have enough VRAM. We can use the Seed VR2
[37:28] enough VRAM. We can use the Seed VR2
[37:29] enough VRAM. We can use the Seed VR2 workflow.
[37:30] workflow.
[37:30] workflow. So, we have a load video node here where
[37:32] So, we have a load video node here where
[37:32] So, we have a load video node here where you load your video, like the small
[37:34] you load your video, like the small
[37:34] you load your video, like the small videos you did with Juan or LTX, and you
[37:37] videos you did with Juan or LTX, and you
[37:37] videos you did with Juan or LTX, and you press the run button.
[37:39] press the run button.
[37:39] press the run button. This workflow downloads the model the
[37:40] This workflow downloads the model the
[37:41] This workflow downloads the model the first time you use it.
[37:42] first time you use it.
[37:42] first time you use it. In this case, it will download the model
[37:44] In this case, it will download the model
[37:44] In this case, it will download the model selected here, but you can try different
[37:47] selected here, but you can try different
[37:47] selected here, but you can try different models depending on how much VRAM you
[37:49] models depending on how much VRAM you
[37:49] models depending on how much VRAM you have.
[37:50] have.
[37:50] have. You can try smaller or bigger models to
[37:53] You can try smaller or bigger models to
[37:53] You can try smaller or bigger models to see if it helps.
[37:54] see if it helps.
[37:54] see if it helps. I put here a list of models you can use
[37:57] I put here a list of models you can use
[37:57] I put here a list of models you can use and the size for each. You can download
[37:59] and the size for each. You can download
[37:59] and the size for each. You can download them from where it says more info.
[38:02] them from where it says more info.
[38:02] them from where it says more info. So, it needs that model to run, and it
[38:05] So, it needs that model to run, and it
[38:05] So, it needs that model to run, and it also needs a VAE model that is
[38:07] also needs a VAE model that is
[38:07] also needs a VAE model that is downloaded automatically.
[38:09] downloaded automatically.
[38:09] downloaded automatically. For the size of the video, if you want
[38:11] For the size of the video, if you want
[38:11] For the size of the video, if you want full HD, use this size. The bigger you
[38:14] full HD, use this size. The bigger you
[38:14] full HD, use this size. The bigger you go, the more VRAM it needs.
[38:16] go, the more VRAM it needs.
[38:16] go, the more VRAM it needs. For attention mode, if you don't have
[38:19] For attention mode, if you don't have
[38:19] For attention mode, if you don't have Sage attention or it gives an error, you
[38:21] Sage attention or it gives an error, you
[38:21] Sage attention or it gives an error, you can use something else like SDPA.
[38:24] can use something else like SDPA.
[38:24] can use something else like SDPA. And then we get the upscaled video. Let
[38:26] And then we get the upscaled video. Let
[38:26] And then we get the upscaled video. Let me put them side by side to compare
[38:28] me put them side by side to compare
[38:28] me put them side by side to compare them.
[38:29] them.
[38:29] them. So, you get a bigger resolution and some
[38:31] So, you get a bigger resolution and some
[38:31] So, you get a bigger resolution and some extra sharpness and detail.
[38:35] Here's another example where I upscale
[38:37] Here's another example where I upscale
[38:37] Here's another example where I upscale these dancers.
[38:39] these dancers.
[38:39] these dancers. >> [music]
[38:43] >> And for those who don't have enough
[38:44] >> And for those who don't have enough
[38:44] >> And for those who don't have enough VRAM, you can use ComfyUI in the cloud.
[38:48] VRAM, you can use ComfyUI in the cloud.
[38:48] VRAM, you can use ComfyUI in the cloud. One cheap option I found is Running Hub
[38:50] One cheap option I found is Running Hub
[38:50] One cheap option I found is Running Hub AI website. Even if I do have 24 GB of
[38:54] AI website. Even if I do have 24 GB of
[38:54] AI website. Even if I do have 24 GB of VRAM, I use this website because it
[38:57] VRAM, I use this website because it
[38:57] VRAM, I use this website because it gives me access to a 48 GB VRAM card on
[39:00] gives me access to a 48 GB VRAM card on
[39:00] gives me access to a 48 GB VRAM card on my subscription, and I can run three
[39:02] my subscription, and I can run three
[39:02] my subscription, and I can run three workflows at the same time.
[39:04] workflows at the same time.
[39:04] workflows at the same time. I will add these links in the video
[39:06] I will add these links in the video
[39:06] I will add these links in the video description if you want to try it. So,
[39:08] description if you want to try it. So,
[39:08] description if you want to try it. So, let's say you access the Infinite Talk
[39:10] let's say you access the Infinite Talk
[39:10] let's say you access the Infinite Talk link.
[39:11] link.
[39:11] link. You have a video preview, a short
[39:13] You have a video preview, a short
[39:13] You have a video preview, a short description, some node information on
[39:15] description, some node information on
[39:15] description, some node information on the right, the option to download a
[39:17] the right, the option to download a
[39:17] the right, the option to download a workflow, and of course, the ability to
[39:20] workflow, and of course, the ability to
[39:20] workflow, and of course, the ability to launch in the cloud. Wait for the
[39:22] launch in the cloud. Wait for the
[39:22] launch in the cloud. Wait for the workflows to load, and then you get the
[39:24] workflows to load, and then you get the
[39:24] workflows to load, and then you get the workflow.
[39:25] workflow.
[39:25] workflow. The advantage is that you don't need to
[39:27] The advantage is that you don't need to
[39:27] The advantage is that you don't need to download any models or install any
[39:29] download any models or install any
[39:29] download any models or install any nodes.
[39:30] nodes.
[39:30] nodes. I selected the right models for you and
[39:32] I selected the right models for you and
[39:32] I selected the right models for you and use the nodes they already have
[39:34] use the nodes they already have
[39:34] use the nodes they already have installed, so you can just run it. So,
[39:36] installed, so you can just run it. So,
[39:36] installed, so you can just run it. So, here you load an audio file with the
[39:38] here you load an audio file with the
[39:38] here you load an audio file with the voiceover, then an image where the lips
[39:41] voiceover, then an image where the lips
[39:41] voiceover, then an image where the lips and face are visible.
[39:43] and face are visible.
[39:43] and face are visible. The prompt, like the character is
[39:45] The prompt, like the character is
[39:45] The prompt, like the character is talking, the video size,
[39:48] talking, the video size,
[39:48] talking, the video size, and since I run it in the cloud, I like
[39:49] and since I run it in the cloud, I like
[39:49] and since I run it in the cloud, I like to use the maximum size, which is HD
[39:52] to use the maximum size, which is HD
[39:52] to use the maximum size, which is HD resolution.
[39:54] resolution.
[39:54] resolution. Then you decide how long you want the
[39:55] Then you decide how long you want the
[39:55] Then you decide how long you want the video to be. So, if I want 14 seconds, I
[39:59] video to be. So, if I want 14 seconds, I
[39:59] video to be. So, if I want 14 seconds, I click on that, and all the groups until
[40:01] click on that, and all the groups until
[40:01] click on that, and all the groups until that 14 seconds are enabled, and you can
[40:04] that 14 seconds are enabled, and you can
[40:04] that 14 seconds are enabled, and you can adjust the size up to 34 seconds.
[40:07] adjust the size up to 34 seconds.
[40:07] adjust the size up to 34 seconds. So, let's say for this test I use 6
[40:09] So, let's say for this test I use 6
[40:09] So, let's say for this test I use 6 seconds. So, only the first group is
[40:11] seconds. So, only the first group is
[40:11] seconds. So, only the first group is enabled. All the time we are here and
[40:14] enabled. All the time we are here and
[40:14] enabled. All the time we are here and playing with nodes doesn't cost
[40:16] playing with nodes doesn't cost
[40:16] playing with nodes doesn't cost anything. It only uses credits when it
[40:18] anything. It only uses credits when it
[40:18] anything. It only uses credits when it runs, and the more seconds the workflow
[40:20] runs, and the more seconds the workflow
[40:20] runs, and the more seconds the workflow runs, the more credits it takes.
[40:23] runs, the more credits it takes.
[40:23] runs, the more credits it takes. You have the standard option that uses a
[40:25] You have the standard option that uses a
[40:25] You have the standard option that uses a 24 GB VRAM video card.
[40:28] 24 GB VRAM video card.
[40:28] 24 GB VRAM video card. Or if you have a plus subscription, you
[40:30] Or if you have a plus subscription, you
[40:30] Or if you have a plus subscription, you can run on a 48 GB VRAM video card,
[40:34] can run on a 48 GB VRAM video card,
[40:34] can run on a 48 GB VRAM video card, which is my favorite since it is faster,
[40:37] which is my favorite since it is faster,
[40:37] which is my favorite since it is faster, but it does take double the credits.
[40:39] but it does take double the credits.
[40:39] but it does take double the credits. So, let's run this.
[40:41] So, let's run this.
[40:41] So, let's run this. So, I got this message that is not an
[40:43] So, I got this message that is not an
[40:43] So, I got this message that is not an error. It just says it didn't find the
[40:46] error. It just says it didn't find the
[40:46] error. It just says it didn't find the audio file since I didn't upload it yet.
[40:48] audio file since I didn't upload it yet.
[40:48] audio file since I didn't upload it yet. So, let's close this.
[40:51] So, let's close this.
[40:51] So, let's close this. You can see the red outline around this
[40:53] You can see the red outline around this
[40:53] You can see the red outline around this node. Choose upload and pick the
[40:55] node. Choose upload and pick the
[40:55] node. Choose upload and pick the voice-over audio, and pick the image you
[40:58] voice-over audio, and pick the image you
[40:58] voice-over audio, and pick the image you want.
[41:00] want.
[41:00] want. Then you click run.
[41:01] Then you click run.
[41:01] Then you click run. Now it is working without problems,
[41:04] Now it is working without problems,
[41:04] Now it is working without problems, since it only needed the image and
[41:06] since it only needed the image and
[41:06] since it only needed the image and audio, no models, no extra nodes. And it
[41:09] audio, no models, no extra nodes. And it
[41:10] audio, no models, no extra nodes. And it shows the time here. And depending on
[41:12] shows the time here. And depending on
[41:12] shows the time here. And depending on the workflow, it can take a few minutes.
[41:15] the workflow, it can take a few minutes.
[41:15] the workflow, it can take a few minutes. If you are curious about the price, I
[41:17] If you are curious about the price, I
[41:17] If you are curious about the price, I would say it is quite cheap compared to
[41:19] would say it is quite cheap compared to
[41:19] would say it is quite cheap compared to other options.
[41:21] other options.
[41:21] other options. I mean, for $17 on the plus one, I can
[41:24] I mean, for $17 on the plus one, I can
[41:24] I mean, for $17 on the plus one, I can generate around 1,000 videos, depending
[41:27] generate around 1,000 videos, depending
[41:27] generate around 1,000 videos, depending if you use the 48 GB VRAM card or the 24
[41:30] if you use the 48 GB VRAM card or the 24
[41:30] if you use the 48 GB VRAM card or the 24 version. But still,
[41:32] version. But still,
[41:32] version. But still, it's a ton of credits you get for the
[41:34] it's a ton of credits you get for the
[41:34] it's a ton of credits you get for the money.
[41:35] money.
[41:35] money. And you only pay when you run the
[41:36] And you only pay when you run the
[41:36] And you only pay when you run the workflow.
[41:37] workflow.
[41:37] workflow. I'm not trying to sell this to you. It's
[41:39] I'm not trying to sell this to you. It's
[41:39] I'm not trying to sell this to you. It's just something I use as an alternative,
[41:42] just something I use as an alternative,
[41:42] just something I use as an alternative, but feel free to use other platforms if
[41:44] but feel free to use other platforms if
[41:44] but feel free to use other platforms if that fits your needs. The task duration,
[41:47] that fits your needs. The task duration,
[41:47] that fits your needs. The task duration, depending on the plan you have, cannot
[41:49] depending on the plan you have, cannot
[41:49] depending on the plan you have, cannot be more than 1 hour.
[41:51] be more than 1 hour.
[41:51] be more than 1 hour. And if you log in daily, you get like
[41:53] And if you log in daily, you get like
[41:53] And if you log in daily, you get like 100 coins, that is like one or two
[41:55] 100 coins, that is like one or two
[41:56] 100 coins, that is like one or two videos per day, maybe.
[41:57] videos per day, maybe.
[41:57] videos per day, maybe. And since I can run three workflows at
[41:59] And since I can run three workflows at
[41:59] And since I can run three workflows at once, let me open another workflow, like
[42:02] once, let me open another workflow, like
[42:02] once, let me open another workflow, like this image to video. Launch it in the
[42:04] this image to video. Launch it in the
[42:04] this image to video. Launch it in the cloud.
[42:05] cloud.
[42:05] cloud. So, we have the image and a prompt.
[42:08] So, we have the image and a prompt.
[42:08] So, we have the image and a prompt. We hit run, and look what happens.
[42:11] We hit run, and look what happens.
[42:11] We hit run, and look what happens. Now I have the previous workflow that is
[42:13] Now I have the previous workflow that is
[42:13] Now I have the previous workflow that is still running in another tab,
[42:15] still running in another tab,
[42:15] still running in another tab, plus this new image-to-video workflow.
[42:18] plus this new image-to-video workflow.
[42:18] plus this new image-to-video workflow. This one is set by default at a lower
[42:20] This one is set by default at a lower
[42:20] This one is set by default at a lower resolution, but let me open the third
[42:22] resolution, but let me open the third
[42:22] resolution, but let me open the third workflow that is set by default at HD
[42:25] workflow that is set by default at HD
[42:25] workflow that is set by default at HD resolution. Launch it in the cloud, and
[42:28] resolution. Launch it in the cloud, and
[42:28] resolution. Launch it in the cloud, and let me run this one, too.
[42:29] let me run this one, too.
[42:29] let me run this one, too. Now we have all three workflows running,
[42:32] Now we have all three workflows running,
[42:32] Now we have all three workflows running, something we cannot do on a local
[42:33] something we cannot do on a local
[42:33] something we cannot do on a local computer. So, I can use a 48 GB VRAM
[42:36] computer. So, I can use a 48 GB VRAM
[42:36] computer. So, I can use a 48 GB VRAM video card and run three workflows at
[42:38] video card and run three workflows at
[42:38] video card and run three workflows at once, so it saves me a lot of time.
[42:41] once, so it saves me a lot of time.
[42:41] once, so it saves me a lot of time. So, the first workflow that finished is
[42:44] So, the first workflow that finished is
[42:44] So, the first workflow that finished is the 1 2.21.
[42:46] the 1 2.21.
[42:46] the 1 2.21. It took 79 coins because I ran it on
[42:49] It took 79 coins because I ran it on
[42:49] It took 79 coins because I ran it on plus. It takes less if you run it on
[42:51] plus. It takes less if you run it on
[42:51] plus. It takes less if you run it on standard. And we got this result. You
[42:54] standard. And we got this result. You
[42:54] standard. And we got this result. You can download the video using these three
[42:56] can download the video using these three
[42:56] can download the video using these three dots and choosing download. It is kept
[42:58] dots and choosing download. It is kept
[42:58] dots and choosing download. It is kept in the cloud for 2 weeks.
[43:00] in the cloud for 2 weeks.
[43:00] in the cloud for 2 weeks. It took 3 minutes and 16 seconds, but
[43:03] It took 3 minutes and 16 seconds, but
[43:03] It took 3 minutes and 16 seconds, but the second time would be faster.
[43:05] the second time would be faster.
[43:05] the second time would be faster. For infinite talk, it is still running,
[43:07] For infinite talk, it is still running,
[43:07] For infinite talk, it is still running, depending on the length you set here and
[43:09] depending on the length you set here and
[43:09] depending on the length you set here and the resolution you use.
[43:11] the resolution you use.
[43:11] the resolution you use. If you want it to be saved
[43:12] If you want it to be saved
[43:12] If you want it to be saved automatically, enable save output before
[43:15] automatically, enable save output before
[43:15] automatically, enable save output before you run it on the last video combine
[43:17] you run it on the last video combine
[43:17] you run it on the last video combine node.
[43:18] node.
[43:18] node. I didn't enable it because if I have 34
[43:20] I didn't enable it because if I have 34
[43:20] I didn't enable it because if I have 34 seconds, it will save a video for each 3
[43:23] seconds, it will save a video for each 3
[43:23] seconds, it will save a video for each 3 seconds, and I didn't want a bunch of
[43:25] seconds, and I didn't want a bunch of
[43:25] seconds, and I didn't want a bunch of videos. So, either enable save output
[43:28] videos. So, either enable save output
[43:28] videos. So, either enable save output for the last node or wait until the end
[43:30] for the last node or wait until the end
[43:30] for the last node or wait until the end and right click on your video and choose
[43:32] and right click on your video and choose
[43:32] and right click on your video and choose save preview so you can save it on your
[43:34] save preview so you can save it on your
[43:34] save preview so you can save it on your disk.
[43:35] disk.
[43:35] disk. The second video that is ready is the HD
[43:38] The second video that is ready is the HD
[43:38] The second video that is ready is the HD resolution one. That took 108 credits.
[43:42] resolution one. That took 108 credits.
[43:42] resolution one. That took 108 credits. That took 108 credits, but these credits
[43:45] That took 108 credits, but these credits
[43:45] That took 108 credits, but these credits vary, sometimes less, sometimes more,
[43:48] vary, sometimes less, sometimes more,
[43:48] vary, sometimes less, sometimes more, depending if it is the first time and
[43:50] depending if it is the first time and
[43:50] depending if it is the first time and other factors. So, it took 4 minutes and
[43:53] other factors. So, it took 4 minutes and
[43:53] other factors. So, it took 4 minutes and 28 seconds compared with the smaller
[43:56] 28 seconds compared with the smaller
[43:56] 28 seconds compared with the smaller video that took around 3 seconds.
[43:58] video that took around 3 seconds.
[43:58] video that took around 3 seconds. The infinite talk one is still running
[44:00] The infinite talk one is still running
[44:00] The infinite talk one is still running since it is HD resolution and has more
[44:03] since it is HD resolution and has more
[44:03] since it is HD resolution and has more seconds. And it finished and cost 187
[44:06] seconds. And it finished and cost 187
[44:06] seconds. And it finished and cost 187 credits in this case.
[44:08] credits in this case.
[44:08] credits in this case. And you notice no video was saved in the
[44:10] And you notice no video was saved in the
[44:10] And you notice no video was saved in the task list. Like I said, I didn't enable
[44:13] task list. Like I said, I didn't enable
[44:13] task list. Like I said, I didn't enable save output. So, you can just right
[44:15] save output. So, you can just right
[44:15] save output. So, you can just right click and save it from here. Or enable
[44:18] click and save it from here. Or enable
[44:18] click and save it from here. Or enable save output before you run it on the
[44:20] save output before you run it on the
[44:20] save output before you run it on the last node.
[44:21] last node.
[44:21] last node. So, if let's say you have 17 seconds
[44:23] So, if let's say you have 17 seconds
[44:23] So, if let's say you have 17 seconds audio,
[44:25] audio,
[44:25] audio, you enable that, go to the last node,
[44:28] you enable that, go to the last node,
[44:28] you enable that, go to the last node, enable save output and trim to audio,
[44:31] enable save output and trim to audio,
[44:31] enable save output and trim to audio, and then you hit the run button.
[44:33] and then you hit the run button.
[44:33] and then you hit the run button. Let's try a video upscaler workflow
[44:35] Let's try a video upscaler workflow
[44:35] Let's try a video upscaler workflow really quick. Launch it in the cloud.
[44:37] really quick. Launch it in the cloud.
[44:37] really quick. Launch it in the cloud. You upload here the video you want to
[44:39] You upload here the video you want to
[44:39] You upload here the video you want to make larger. You set the resolution
[44:41] make larger. You set the resolution
[44:41] make larger. You set the resolution here, and run the workflow to get
[44:43] here, and run the workflow to get
[44:44] here, and run the workflow to get something like this.
[44:45] something like this.
[44:45] something like this. And if the animation is not that smooth,
[44:47] And if the animation is not that smooth,
[44:47] And if the animation is not that smooth, like maybe you use the 1 2.2 workflow
[44:50] like maybe you use the 1 2.2 workflow
[44:50] like maybe you use the 1 2.2 workflow and it has only 16 frames per second,
[44:53] and it has only 16 frames per second,
[44:53] and it has only 16 frames per second, you can double that using this workflow.
[44:56] you can double that using this workflow.
[44:56] you can double that using this workflow. You upload the video,
[44:57] You upload the video,
[44:57] You upload the video, and I noticed you get better results
[44:59] and I noticed you get better results
[44:59] and I noticed you get better results when it is double the value.
[45:02] when it is double the value.
[45:02] when it is double the value. So, instead of 30 frames per seconds, I
[45:04] So, instead of 30 frames per seconds, I
[45:04] So, instead of 30 frames per seconds, I put 32 frames per seconds because it is
[45:07] put 32 frames per seconds because it is
[45:07] put 32 frames per seconds because it is double of 16 frames per second.
[45:10] double of 16 frames per second.
[45:10] double of 16 frames per second. As you can see in this math node, I
[45:12] As you can see in this math node, I
[45:12] As you can see in this math node, I multiplied by two.
[45:14] multiplied by two.
[45:14] multiplied by two. So, now it will save it as 32 frames per
[45:17] So, now it will save it as 32 frames per
[45:17] So, now it will save it as 32 frames per second.
[45:18] second.
[45:18] second. It's hard to see in this recording, but
[45:20] It's hard to see in this recording, but
[45:20] It's hard to see in this recording, but if your motion is not smooth, using this
[45:22] if your motion is not smooth, using this
[45:22] if your motion is not smooth, using this workflow can fix the motion.
[45:26] workflow can fix the motion.
[45:26] workflow can fix the motion. If you found this video helpful, please
[45:28] If you found this video helpful, please
[45:28] If you found this video helpful, please leave a like and a comment to help with
[45:29] leave a like and a comment to help with
[45:30] leave a like and a comment to help with the YouTube algorithm. Thank you legends
[45:32] the YouTube algorithm. Thank you legends
[45:32] the YouTube algorithm. Thank you legends for your support and everyone who
[45:34] for your support and everyone who
[45:34] for your support and everyone who subscribed to the membership. Have a
[45:36] subscribed to the membership. Have a
[45:36] subscribed to the membership. Have a great day, and I will see you on
[45:38] great day, and I will see you on
[45:38] great day, and I will see you on Discord.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-pfvgiss_` — delete when done._
