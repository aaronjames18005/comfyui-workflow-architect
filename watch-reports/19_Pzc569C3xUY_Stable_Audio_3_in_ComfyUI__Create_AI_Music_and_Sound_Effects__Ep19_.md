[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-v5mse_bn
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=Pzc569C3xUY
- **Title:** Stable Audio 3 in ComfyUI: Create AI Music and Sound Effects (Ep19)
- **Uploader:** pixaroma
- **Duration:** 15:57 (957.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 481 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Welcome to another episode. Today, I
[00:02] Welcome to another episode. Today, I
[00:02] Welcome to another episode. Today, I will show you the new stable audio 3
[00:04] will show you the new stable audio 3
[00:04] will show you the new stable audio 3 model that let you create music and
[00:07] model that let you create music and
[00:07] model that let you create music and sound effects. Are you ready to party?
[00:10] sound effects. Are you ready to party?
[00:10] sound effects. Are you ready to party? But first, you need to update easy
[00:12] But first, you need to update easy
[00:12] But first, you need to update easy installer to get the latest version of
[00:14] installer to get the latest version of
[00:14] installer to get the latest version of the installer and Pixel Roma nodes.
[00:17] the installer and Pixel Roma nodes.
[00:17] the installer and Pixel Roma nodes. After that, you need to update comfy UI
[00:19] After that, you need to update comfy UI
[00:19] After that, you need to update comfy UI because the stable audio 3 models are
[00:21] because the stable audio 3 models are
[00:21] because the stable audio 3 models are new and the old comfy UI nodes do not
[00:24] new and the old comfy UI nodes do not
[00:24] new and the old comfy UI nodes do not recognize the models. You will get a
[00:26] recognize the models. You will get a
[00:26] recognize the models. You will get a dictionary error or something. That way
[00:28] dictionary error or something. That way
[00:28] dictionary error or something. That way you know you need to update. Then you
[00:30] you know you need to update. Then you
[00:30] you know you need to update. Then you can get the workflows for free from
[00:32] can get the workflows for free from
[00:32] can get the workflows for free from Discord or GitHub and then you can place
[00:34] Discord or GitHub and then you can place
[00:34] Discord or GitHub and then you can place them in the workflows folder, like I
[00:36] them in the workflows folder, like I
[00:36] them in the workflows folder, like I have them here in this folder. Then you
[00:38] have them here in this folder. Then you
[00:38] have them here in this folder. Then you can find them on the left in workflows.
[00:41] can find them on the left in workflows.
[00:41] can find them on the left in workflows. You can refresh from here if comfy UI
[00:43] You can refresh from here if comfy UI
[00:43] You can refresh from here if comfy UI was already open. So let me start with a
[00:46] was already open. So let me start with a
[00:46] was already open. So let me start with a simple one that makes audio from simple
[00:48] simple one that makes audio from simple
[00:48] simple one that makes audio from simple text. We need two models. One is the
[00:51] text. We need two models. One is the
[00:51] text. We need two models. One is the stable audio 3 medium model. It has
[00:54] stable audio 3 medium model. It has
[00:54] stable audio 3 medium model. It has around 8 GB in size and you need to
[00:57] around 8 GB in size and you need to
[00:57] around 8 GB in size and you need to download it into the checkpoints folder.
[01:00] download it into the checkpoints folder.
[01:00] download it into the checkpoints folder. To keep it organized, you can make a
[01:02] To keep it organized, you can make a
[01:02] To keep it organized, you can make a folder there called stable audio 3 where
[01:05] folder there called stable audio 3 where
[01:05] folder there called stable audio 3 where you put the model.
[01:06] you put the model.
[01:06] you put the model. The second model is a T5 Gemma model.
[01:09] The second model is a T5 Gemma model.
[01:09] The second model is a T5 Gemma model. That one is smaller and it goes into the
[01:11] That one is smaller and it goes into the
[01:11] That one is smaller and it goes into the text encoders folder. After the download
[01:14] text encoders folder. After the download
[01:14] text encoders folder. After the download is ready, you refresh by pressing the R
[01:16] is ready, you refresh by pressing the R
[01:16] is ready, you refresh by pressing the R key and then you should be able to see
[01:18] key and then you should be able to see
[01:18] key and then you should be able to see the model in the list for stable audio 3
[01:21] the model in the list for stable audio 3
[01:21] the model in the list for stable audio 3 and also the T5 Gemma model in the load
[01:23] and also the T5 Gemma model in the load
[01:23] and also the T5 Gemma model in the load clip node. Load clip uses stable audio
[01:26] clip node. Load clip uses stable audio
[01:26] clip node. Load clip uses stable audio from the drop down in this case, not
[01:28] from the drop down in this case, not
[01:28] from the drop down in this case, not stable diffusion. Then I put the prompt
[01:31] stable diffusion. Then I put the prompt
[01:31] stable diffusion. Then I put the prompt and the duration you want for the audio
[01:33] and the duration you want for the audio
[01:33] and the duration you want for the audio here so they are easy to access, but you
[01:35] here so they are easy to access, but you
[01:35] here so they are easy to access, but you can remove that if you want. You also
[01:38] can remove that if you want. You also
[01:38] can remove that if you want. You also have the duration in the empty latent
[01:40] have the duration in the empty latent
[01:40] have the duration in the empty latent audio node and you can add the prompt in
[01:43] audio node and you can add the prompt in
[01:43] audio node and you can add the prompt in the clip text encode node, but I like to
[01:46] the clip text encode node, but I like to
[01:46] the clip text encode node, but I like to have all the things I need to edit on
[01:48] have all the things I need to edit on
[01:48] have all the things I need to edit on the left and the results on the right.
[01:50] the left and the results on the right.
[01:50] the left and the results on the right. Then for the prompt, you describe the
[01:52] Then for the prompt, you describe the
[01:52] Then for the prompt, you describe the type of music you want. It can only do
[01:55] type of music you want. It can only do
[01:55] type of music you want. It can only do instrumentals, no lyrics, but it can
[01:57] instrumentals, no lyrics, but it can
[01:57] instrumentals, no lyrics, but it can also do sound effects, which other music
[01:59] also do sound effects, which other music
[01:59] also do sound effects, which other music models cannot.
[02:01] models cannot.
[02:01] models cannot. For duration, it can do from 1 to 380
[02:04] For duration, it can do from 1 to 380
[02:04] For duration, it can do from 1 to 380 seconds, but from what I saw, anything
[02:06] seconds, but from what I saw, anything
[02:06] seconds, but from what I saw, anything over 2 minutes starts to use more VRAM,
[02:09] over 2 minutes starts to use more VRAM,
[02:09] over 2 minutes starts to use more VRAM, and it can take more time.
[02:11] and it can take more time.
[02:11] and it can take more time. But if you keep it under 2 minutes, it
[02:13] But if you keep it under 2 minutes, it
[02:13] But if you keep it under 2 minutes, it is quite fast. I will keep it at 30
[02:16] is quite fast. I will keep it at 30
[02:16] is quite fast. I will keep it at 30 seconds for this tutorial.
[02:18] seconds for this tutorial.
[02:18] seconds for this tutorial. Then for the case sampler, these are the
[02:20] Then for the case sampler, these are the
[02:20] Then for the case sampler, these are the settings recommended by the comfy UI
[02:22] settings recommended by the comfy UI
[02:22] settings recommended by the comfy UI team, and they seem to work okay with
[02:24] team, and they seem to work okay with
[02:24] team, and they seem to work okay with these.
[02:25] these.
[02:25] these. The first time you run it, it is slower
[02:28] The first time you run it, it is slower
[02:28] The first time you run it, it is slower because it loads the model, but after
[02:30] because it loads the model, but after
[02:30] because it loads the model, but after that, it should be quite fast. You get
[02:33] that, it should be quite fast. You get
[02:33] that, it should be quite fast. You get the audio result in this node, and you
[02:35] the audio result in this node, and you
[02:35] the audio result in this node, and you can play it.
[02:41] >> [music]
[02:46] >> The resulting audio is saved in the
[02:48] >> The resulting audio is saved in the
[02:48] >> The resulting audio is saved in the output folder, in the audio subfolder,
[02:50] output folder, in the audio subfolder,
[02:50] output folder, in the audio subfolder, but you can rename that. You can also
[02:53] but you can rename that. You can also
[02:53] but you can rename that. You can also rename the prefix for the audio.
[02:55] rename the prefix for the audio.
[02:55] rename the prefix for the audio. So now, if I run it again on my 24 GB
[02:58] So now, if I run it again on my 24 GB
[02:58] So now, if I run it again on my 24 GB VRAM card, it is quite fast.
[03:01] VRAM card, it is quite fast.
[03:01] VRAM card, it is quite fast. >> [music]
[03:08] >> If I go now to the console and look at
[03:09] >> If I go now to the console and look at
[03:09] >> If I go now to the console and look at the time, you can see it takes under 2
[03:12] the time, you can see it takes under 2
[03:12] the time, you can see it takes under 2 seconds for a 30-second audio.
[03:15] seconds for a 30-second audio.
[03:15] seconds for a 30-second audio. But like I said, I usually keep it
[03:17] But like I said, I usually keep it
[03:17] But like I said, I usually keep it around 120 to 150 seconds, because if I
[03:20] around 120 to 150 seconds, because if I
[03:21] around 120 to 150 seconds, because if I put more, it can get stuck sometimes.
[03:24] put more, it can get stuck sometimes.
[03:24] put more, it can get stuck sometimes. I am not sure why.
[03:25] I am not sure why.
[03:25] I am not sure why. You can see it will stay a long time on
[03:28] You can see it will stay a long time on
[03:28] You can see it will stay a long time on VAE decode, and instead of taking 2
[03:31] VAE decode, and instead of taking 2
[03:31] VAE decode, and instead of taking 2 seconds, it can take a minute or more.
[03:33] seconds, it can take a minute or more.
[03:33] seconds, it can take a minute or more. Another thing you can try if this
[03:35] Another thing you can try if this
[03:35] Another thing you can try if this happens to you is to replace the VAE
[03:38] happens to you is to replace the VAE
[03:38] happens to you is to replace the VAE decode audio node that you have now with
[03:40] decode audio node that you have now with
[03:40] decode audio node that you have now with the tiled version.
[03:42] the tiled version.
[03:42] the tiled version. So instead of this node, you use this
[03:45] So instead of this node, you use this
[03:45] So instead of this node, you use this node, and it should work a little better
[03:47] node, and it should work a little better
[03:47] node, and it should work a little better with lower VRAM.
[03:49] with lower VRAM.
[03:49] with lower VRAM. So let me put 120 seconds instead now,
[03:52] So let me put 120 seconds instead now,
[03:52] So let me put 120 seconds instead now, and run it again. You will see it is
[03:54] and run it again. You will see it is
[03:54] and run it again. You will see it is generating quite fast in a few seconds.
[04:01] >> [music]
[04:05] >> I am changing it back to 30 seconds
[04:07] >> I am changing it back to 30 seconds
[04:08] >> I am changing it back to 30 seconds since that is a good duration for
[04:09] since that is a good duration for
[04:09] since that is a good duration for testing. Then, on the left, I made a
[04:12] testing. Then, on the left, I made a
[04:12] testing. Then, on the left, I made a note with prompt examples so you can
[04:15] note with prompt examples so you can
[04:15] note with prompt examples so you can test different types of audio.
[04:17] test different types of audio.
[04:17] test different types of audio. You can use this scroll bar to see all
[04:19] You can use this scroll bar to see all
[04:19] You can use this scroll bar to see all the prompts and to make it easy to copy,
[04:21] the prompts and to make it easy to copy,
[04:21] the prompts and to make it easy to copy, you just hover over the prompt. On the
[04:23] you just hover over the prompt. On the
[04:23] you just hover over the prompt. On the right, you get a copy button that you
[04:25] right, you get a copy button that you
[04:25] right, you get a copy button that you can click.
[04:27] can click.
[04:27] can click. Then, on this node, you can just press
[04:29] Then, on this node, you can just press
[04:29] Then, on this node, you can just press the replace button to replace the prompt
[04:31] the replace button to replace the prompt
[04:31] the replace button to replace the prompt and run it to get an audio file.
[04:56] >> [music]
[05:02] [music]
[05:08] [music]
[05:14] [music]
[05:39] [music]
[05:43] [music]
[05:51] [music]
[05:57] >> Even if this stable audio model is not
[05:59] >> Even if this stable audio model is not
[05:59] >> Even if this stable audio model is not the best when it comes to music, I can
[06:01] the best when it comes to music, I can
[06:01] the best when it comes to music, I can get cool sound effects with it. So, for
[06:03] get cool sound effects with it. So, for
[06:04] get cool sound effects with it. So, for that, it is really worth a try.
[07:03] >> [music]
[07:41] [screaming]
[08:31] >> So, as you can see, it can do a variety
[08:34] >> So, as you can see, it can do a variety
[08:34] >> So, as you can see, it can do a variety of sound effects and can be quite useful
[08:36] of sound effects and can be quite useful
[08:36] of sound effects and can be quite useful for game design, applications, and
[08:39] for game design, applications, and
[08:39] for game design, applications, and adding sound effects to your videos. Let
[08:42] adding sound effects to your videos. Let
[08:42] adding sound effects to your videos. Let me show you another workflow where I
[08:44] me show you another workflow where I
[08:44] me show you another workflow where I added a Gemma 4 model.
[08:46] added a Gemma 4 model.
[08:46] added a Gemma 4 model. For this one, I have a formula for Gemma
[08:48] For this one, I have a formula for Gemma
[08:48] For this one, I have a formula for Gemma 4, similar to what you saw in the
[08:50] 4, similar to what you saw in the
[08:50] 4, similar to what you saw in the previous episode, but this time it will
[08:53] previous episode, but this time it will
[08:53] previous episode, but this time it will create an audio prompt instead of an
[08:55] create an audio prompt instead of an
[08:55] create an audio prompt instead of an image prompt. You have this extra Gemma
[08:57] image prompt. You have this extra Gemma
[08:57] image prompt. You have this extra Gemma model that you need, and that takes
[08:59] model that you need, and that takes
[08:59] model that you need, and that takes another 8 GB, so you need more VRAM to
[09:02] another 8 GB, so you need more VRAM to
[09:02] another 8 GB, so you need more VRAM to run both the audio model and the Gemma
[09:04] run both the audio model and the Gemma
[09:04] run both the audio model and the Gemma model.
[09:05] model.
[09:05] model. You load that Gemma 4 model here.
[09:08] You load that Gemma 4 model here.
[09:08] You load that Gemma 4 model here. So, I gave it a simple piano prompt, and
[09:11] So, I gave it a simple piano prompt, and
[09:11] So, I gave it a simple piano prompt, and then I run the workflow. This text
[09:13] then I run the workflow. This text
[09:13] then I run the workflow. This text generate node will generate a new and
[09:15] generate node will generate a new and
[09:15] generate node will generate a new and better prompt for me, which can be
[09:17] better prompt for me, which can be
[09:17] better prompt for me, which can be previewed in this node.
[09:18] previewed in this node.
[09:18] previewed in this node. Then that prompt is used in the text
[09:20] Then that prompt is used in the text
[09:20] Then that prompt is used in the text encode node, and after that, it will
[09:23] encode node, and after that, it will
[09:23] encode node, and after that, it will generate the audio.
[09:39] >> [music]
[10:13] [music]
[10:18] >> For the next workflow, I did the same
[10:20] >> For the next workflow, I did the same
[10:20] >> For the next workflow, I did the same thing, but I changed the formula so it
[10:23] thing, but I changed the formula so it
[10:23] thing, but I changed the formula so it does not generate music, but sounds
[10:25] does not generate music, but sounds
[10:25] does not generate music, but sounds instead.
[10:26] instead.
[10:26] instead. So, if I put something simple, like the
[10:28] So, if I put something simple, like the
[10:28] So, if I put something simple, like the sound of a man walking in the snow, and
[10:31] sound of a man walking in the snow, and
[10:31] sound of a man walking in the snow, and I run the workflow, I will get a better
[10:33] I run the workflow, I will get a better
[10:33] I run the workflow, I will get a better prompt for that, and then the audio is
[10:35] prompt for that, and then the audio is
[10:35] prompt for that, and then the audio is generated.
[10:54] For the last workflow, I wanted to do an
[10:57] For the last workflow, I wanted to do an
[10:57] For the last workflow, I wanted to do an experiment. So, I was thinking, if Gemma
[11:00] experiment. So, I was thinking, if Gemma
[11:00] experiment. So, I was thinking, if Gemma 4 can do music prompts, what would
[11:02] 4 can do music prompts, what would
[11:02] 4 can do music prompts, what would happen if I loaded an image and got a
[11:04] happen if I loaded an image and got a
[11:04] happen if I loaded an image and got a music prompt based on what it sees in
[11:07] music prompt based on what it sees in
[11:07] music prompt based on what it sees in that image?
[11:08] that image?
[11:08] that image? So, I loaded this bunny image.
[11:10] So, I loaded this bunny image.
[11:11] So, I loaded this bunny image. The text generate node is using this
[11:12] The text generate node is using this
[11:12] The text generate node is using this formula to look at the image and
[11:14] formula to look at the image and
[11:14] formula to look at the image and generate a music prompt that could fit.
[11:17] generate a music prompt that could fit.
[11:17] generate a music prompt that could fit. Then we get the prompt, and when we run
[11:19] Then we get the prompt, and when we run
[11:19] Then we get the prompt, and when we run it, that prompt is used to generate
[11:21] it, that prompt is used to generate
[11:21] it, that prompt is used to generate music.
[11:22] music.
[11:22] music. It is not perfect, but I got some
[11:24] It is not perfect, but I got some
[11:24] It is not perfect, but I got some interesting results.
[11:31] >> [music]
[11:47] [music]
[11:53] [music]
[12:18] [music]
[12:39] [music]
[12:44] [music]
[12:56] [music]
[13:02] >> And some more updates on PixaRoma nodes.
[13:05] >> And some more updates on PixaRoma nodes.
[13:05] >> And some more updates on PixaRoma nodes. Now, when you click on the node and go
[13:07] Now, when you click on the node and go
[13:07] Now, when you click on the node and go to PixaRoma colors, you have a few
[13:09] to PixaRoma colors, you have a few
[13:09] to PixaRoma colors, you have a few folders with color swatches organized by
[13:11] folders with color swatches organized by
[13:11] folders with color swatches organized by color. So, I can select a green one if I
[13:13] color. So, I can select a green one if I
[13:13] color. So, I can select a green one if I want. Another thing that you asked for
[13:16] want. Another thing that you asked for
[13:16] want. Another thing that you asked for was the ability to copy an existing
[13:18] was the ability to copy an existing
[13:18] was the ability to copy an existing color. Then select another node and
[13:21] color. Then select another node and
[13:21] color. Then select another node and paste that color. So, now it is easy to
[13:23] paste that color. So, now it is easy to
[13:23] paste that color. So, now it is easy to just copy and paste colors.
[13:26] just copy and paste colors.
[13:26] just copy and paste colors. You can also still go to the pick custom
[13:28] You can also still go to the pick custom
[13:28] You can also still go to the pick custom option and select the colors you want
[13:30] option and select the colors you want
[13:30] option and select the colors you want for the node. Then you can copy that new
[13:32] for the node. Then you can copy that new
[13:33] for the node. Then you can copy that new color and paste it on one node or on
[13:35] color and paste it on one node or on
[13:35] color and paste it on one node or on more nodes if you selected multiple
[13:37] more nodes if you selected multiple
[13:37] more nodes if you selected multiple nodes. Another thing you can do is save
[13:39] nodes. Another thing you can do is save
[13:39] nodes. Another thing you can do is save up to four favorites. You can see them
[13:41] up to four favorites. You can see them
[13:42] up to four favorites. You can see them here from one to four and then you have
[13:44] here from one to four and then you have
[13:44] here from one to four and then you have those colors easy to access next time.
[13:47] those colors easy to access next time.
[13:47] those colors easy to access next time. So you can just right click, go to color
[13:49] So you can just right click, go to color
[13:49] So you can just right click, go to color and select your favorite color.
[13:51] and select your favorite color.
[13:51] and select your favorite color. It should be really easy to use.
[13:53] It should be really easy to use.
[13:53] It should be really easy to use. I also extended the colors to groups.
[13:56] I also extended the colors to groups.
[13:56] I also extended the colors to groups. Groups can support only one color and
[13:58] Groups can support only one color and
[13:58] Groups can support only one color and have that transparency. So I do not have
[14:00] have that transparency. So I do not have
[14:00] have that transparency. So I do not have too much control over how they look
[14:02] too much control over how they look
[14:02] too much control over how they look except for the color.
[14:04] except for the color.
[14:04] except for the color. Of course, you can copy a group color
[14:06] Of course, you can copy a group color
[14:06] Of course, you can copy a group color and paste it to another group.
[14:09] and paste it to another group.
[14:09] and paste it to another group. You can also go and pick a custom color,
[14:11] You can also go and pick a custom color,
[14:11] You can also go and pick a custom color, but because of that transparency, it
[14:13] but because of that transparency, it
[14:13] but because of that transparency, it might look a little different. And I did
[14:15] might look a little different. And I did
[14:15] might look a little different. And I did some changes to the load image node,
[14:17] some changes to the load image node,
[14:17] some changes to the load image node, too.
[14:18] too.
[14:18] too. One thing to remember after you update
[14:20] One thing to remember after you update
[14:20] One thing to remember after you update Pixel Roma nodes is that some things
[14:22] Pixel Roma nodes is that some things
[14:22] Pixel Roma nodes is that some things might remain in the browser cache. So
[14:24] might remain in the browser cache. So
[14:24] might remain in the browser cache. So you need to press control plus shift
[14:26] you need to press control plus shift
[14:26] you need to press control plus shift plus R maybe a few times to clear that
[14:29] plus R maybe a few times to clear that
[14:29] plus R maybe a few times to clear that cache and see the node updates.
[14:32] cache and see the node updates.
[14:32] cache and see the node updates. You can easily see the input size and
[14:34] You can easily see the input size and
[14:34] You can easily see the input size and ratio and what it will output. If you
[14:36] ratio and what it will output. If you
[14:37] ratio and what it will output. If you click the drop down, you can see the
[14:38] click the drop down, you can see the
[14:39] click the drop down, you can see the images in the input folder, but now with
[14:41] images in the input folder, but now with
[14:41] images in the input folder, but now with a small preview to see what each image
[14:43] a small preview to see what each image
[14:43] a small preview to see what each image is.
[14:44] is.
[14:44] is. On the left, you have the sub folders
[14:46] On the left, you have the sub folders
[14:46] On the left, you have the sub folders found in the input folder. I also added
[14:49] found in the input folder. I also added
[14:49] found in the input folder. I also added a filter, so you can type a word and
[14:51] a filter, so you can type a word and
[14:51] a filter, so you can type a word and filter those images more easily.
[14:53] filter those images more easily.
[14:53] filter those images more easily. Each time you change a size, you will
[14:55] Each time you change a size, you will
[14:55] Each time you change a size, you will see how the output is changing.
[14:58] see how the output is changing.
[14:58] see how the output is changing. For pad, I also added some manual
[15:00] For pad, I also added some manual
[15:00] For pad, I also added some manual options.
[15:02] options.
[15:02] options. So now I put the default color to gray,
[15:04] So now I put the default color to gray,
[15:04] So now I put the default color to gray, but you can click on it to change it and
[15:06] but you can click on it to change it and
[15:06] but you can click on it to change it and then add some pixels on the right side.
[15:09] then add some pixels on the right side.
[15:09] then add some pixels on the right side. When I run the workflow, I get that gray
[15:11] When I run the workflow, I get that gray
[15:11] When I run the workflow, I get that gray part. It can be useful for out painting
[15:14] part. It can be useful for out painting
[15:14] part. It can be useful for out painting and in painting. I can add a few more
[15:16] and in painting. I can add a few more
[15:16] and in painting. I can add a few more pixels on the left if I want and so on.
[15:18] pixels on the left if I want and so on.
[15:18] pixels on the left if I want and so on. You get the idea.
[15:20] You get the idea.
[15:20] You get the idea. You also have a reset button here that
[15:22] You also have a reset button here that
[15:22] You also have a reset button here that resets those values.
[15:26] That is all for today.
[15:29] That is all for today.
[15:29] That is all for today. I hope you like this stable diffusion
[15:31] I hope you like this stable diffusion
[15:31] I hope you like this stable diffusion episode. [music]
[15:33] episode. [music]
[15:33] episode. [music] Thank you, legends.
[15:34] Thank you, legends.
[15:35] Thank you, legends. And everyone who subscribed to the
[15:36] And everyone who subscribed to the
[15:36] And everyone who subscribed to the membership.
[15:38] membership.
[15:38] membership. If you found something useful,
[15:39] If you found something useful,
[15:39] If you found something useful, >> [music]
[15:40] >> [music]
[15:40] >> [music] >> leave a like and a comment to help with
[15:42] >> leave a like and a comment to help with
[15:42] >> leave a like and a comment to help with the YouTube algorithm.
[15:44] the YouTube algorithm.
[15:44] the YouTube algorithm. >> [music]
[15:45] >> [music]
[15:45] >> [music] >> Have a great day.
[15:49] >> [music]
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-v5mse_bn` — delete when done._
