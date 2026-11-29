[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-fkimbfoi
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=vPY1tG4XnCY
- **Title:** ComfyUI MiniMax H3 Speed LoRA + VRAM Monitor Nodes (Ep32)
- **Uploader:** pixaroma
- **Duration:** 17:02 (1022.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 856 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] MiniMax H3 is powerful, but video
[00:02] MiniMax H3 is powerful, but video
[00:02] MiniMax H3 is powerful, but video generation can be slow. Today, I'll show
[00:05] generation can be slow. Today, I'll show
[00:05] generation can be slow. Today, I'll show you how to speed it up with a Laura and
[00:06] you how to speed it up with a Laura and
[00:06] you how to speed it up with a Laura and how to keep an eye on your VRAM at the
[00:08] how to keep an eye on your VRAM at the
[00:08] how to keep an eye on your VRAM at the same time.
[00:10] same time.
[00:10] same time. First, we need to do some updates. If
[00:13] First, we need to do some updates. If
[00:13] First, we need to do some updates. If you have the easy installer, it is easy
[00:16] you have the easy installer, it is easy
[00:16] you have the easy installer, it is easy to do from the launcher. If not, you can
[00:18] to do from the launcher. If not, you can
[00:18] to do from the launcher. If not, you can use the bat files for updates.
[00:20] use the bat files for updates.
[00:21] use the bat files for updates. First, update easy install so you get
[00:23] First, update easy install so you get
[00:23] First, update easy install so you get the latest version. This will also
[00:25] the latest version. This will also
[00:25] the latest version. This will also update the Pixel-a-Roma nodes. You can
[00:27] update the Pixel-a-Roma nodes. You can
[00:27] update the Pixel-a-Roma nodes. You can also do a get pull if you want to update
[00:29] also do a get pull if you want to update
[00:29] also do a get pull if you want to update them manually.
[00:30] them manually.
[00:30] them manually. Then update ComfyUI since recently we
[00:32] Then update ComfyUI since recently we
[00:32] Then update ComfyUI since recently we had some updates that fixed a few bugs.
[00:35] had some updates that fixed a few bugs.
[00:35] had some updates that fixed a few bugs. After that, you can start ComfyUI either
[00:37] After that, you can start ComfyUI either
[00:37] After that, you can start ComfyUI either in the browser or desktop version. I
[00:39] in the browser or desktop version. I
[00:39] in the browser or desktop version. I recommend starting with kitchen
[00:40] recommend starting with kitchen
[00:40] recommend starting with kitchen attention since it is now incorporated
[00:42] attention since it is now incorporated
[00:42] attention since it is now incorporated into ComfyUI. Sage attention is similar
[00:45] into ComfyUI. Sage attention is similar
[00:45] into ComfyUI. Sage attention is similar in speed. Just keep in mind that if you
[00:48] in speed. Just keep in mind that if you
[00:48] in speed. Just keep in mind that if you start ComfyUI like this, do not add
[00:50] start ComfyUI like this, do not add
[00:50] start ComfyUI like this, do not add extra nodes for Sage attention or
[00:52] extra nodes for Sage attention or
[00:52] extra nodes for Sage attention or kitchen attention inside the workflow.
[00:54] kitchen attention inside the workflow.
[00:54] kitchen attention inside the workflow. It is either starting with the arguments
[00:56] It is either starting with the arguments
[00:56] It is either starting with the arguments like I do or adding the nodes and
[00:58] like I do or adding the nodes and
[00:58] like I do or adding the nodes and starting ComfyUI normally. Then you can
[01:01] starting ComfyUI normally. Then you can
[01:01] starting ComfyUI normally. Then you can add a version check node to see if you
[01:03] add a version check node to see if you
[01:03] add a version check node to see if you have the same version of ComfyUI and
[01:05] have the same version of ComfyUI and
[01:05] have the same version of ComfyUI and Pixel-a-Roma nodes as me or a newer
[01:07] Pixel-a-Roma nodes as me or a newer
[01:07] Pixel-a-Roma nodes as me or a newer version. If yours is older, some things
[01:10] version. If yours is older, some things
[01:10] version. If yours is older, some things might not work correctly. If you
[01:12] might not work correctly. If you
[01:12] might not work correctly. If you downloaded the free workflows and place
[01:14] downloaded the free workflows and place
[01:14] downloaded the free workflows and place them in the workflows folder, you can
[01:16] them in the workflows folder, you can
[01:16] them in the workflows folder, you can access them from this menu, which is
[01:17] access them from this menu, which is
[01:18] access them from this menu, which is part of the Pixel-a-Roma nodes, or from
[01:20] part of the Pixel-a-Roma nodes, or from
[01:20] part of the Pixel-a-Roma nodes, or from the normal workflows menu on the left
[01:22] the normal workflows menu on the left
[01:22] the normal workflows menu on the left that everyone has.
[01:23] that everyone has.
[01:23] that everyone has. Here we have the MiniMax workflows I
[01:25] Here we have the MiniMax workflows I
[01:25] Here we have the MiniMax workflows I made for today and you can adapt the
[01:27] made for today and you can adapt the
[01:27] made for today and you can adapt the setup for more H3 workflows once you see
[01:29] setup for more H3 workflows once you see
[01:29] setup for more H3 workflows once you see how it is done.
[01:30] how it is done.
[01:30] how it is done. So, let me start with text to video
[01:32] So, let me start with text to video
[01:32] So, let me start with text to video first. I explained the installation in
[01:34] first. I explained the installation in
[01:34] first. I explained the installation in more detail in episode 29, but in this
[01:37] more detail in episode 29, but in this
[01:37] more detail in episode 29, but in this note you have all the models you need to
[01:39] note you have all the models you need to
[01:39] note you have all the models you need to download and where to place them. What
[01:41] download and where to place them. What
[01:41] download and where to place them. What is different from episode 29 is this
[01:43] is different from episode 29 is this
[01:43] is different from episode 29 is this Laura. This will help us speed up
[01:45] Laura. This will help us speed up
[01:45] Laura. This will help us speed up generation by reducing the number of
[01:47] generation by reducing the number of
[01:47] generation by reducing the number of steps from 20 to only four or eight. So,
[01:50] steps from 20 to only four or eight. So,
[01:50] steps from 20 to only four or eight. So, download this Laura and place it in the
[01:52] download this Laura and place it in the
[01:52] download this Laura and place it in the H3 folder inside the Laura's folder. In
[01:55] H3 folder inside the Laura's folder. In
[01:55] H3 folder inside the Laura's folder. In the workflow, to add it, I just added
[01:58] the workflow, to add it, I just added
[01:58] the workflow, to add it, I just added this Laura loader after the diffusion
[01:59] this Laura loader after the diffusion
[01:59] this Laura loader after the diffusion model is loaded and before the K
[02:01] model is loaded and before the K
[02:01] model is loaded and before the K sampler.
[02:03] sampler.
[02:03] sampler. Claude also found that this Laura was
[02:04] Claude also found that this Laura was
[02:04] Claude also found that this Laura was trained with a shift of six. So, instead
[02:07] trained with a shift of six. So, instead
[02:07] trained with a shift of six. So, instead of 12, which is the default in ComfyUI,
[02:11] of 12, which is the default in ComfyUI,
[02:11] of 12, which is the default in ComfyUI, I use six here.
[02:12] I use six here.
[02:12] I use six here. I changed the names of the nodes to make
[02:14] I changed the names of the nodes to make
[02:14] I changed the names of the nodes to make more sense, but you can always find the
[02:16] more sense, but you can always find the
[02:16] more sense, but you can always find the original node name if you duplicate the
[02:18] original node name if you duplicate the
[02:18] original node name if you duplicate the node, right click it, then choose fix
[02:20] node, right click it, then choose fix
[02:20] node, right click it, then choose fix node recreate. You can see how the node
[02:23] node recreate. You can see how the node
[02:23] node recreate. You can see how the node looks by default and what values and
[02:25] looks by default and what values and
[02:25] looks by default and what values and title it originally has. I tried
[02:28] title it originally has. I tried
[02:28] title it originally has. I tried different shift values and with these
[02:29] different shift values and with these
[02:29] different shift values and with these settings it worked well for me.
[02:31] settings it worked well for me.
[02:31] settings it worked well for me. So, you just pick the size you want for
[02:33] So, you just pick the size you want for
[02:33] So, you just pick the size you want for the video.
[02:34] the video.
[02:34] the video. Start small and see how much your video
[02:36] Start small and see how much your video
[02:36] Start small and see how much your video card can handle, and you can try both
[02:38] card can handle, and you can try both
[02:38] card can handle, and you can try both landscape and portrait. I put some stars
[02:41] landscape and portrait. I put some stars
[02:41] landscape and portrait. I put some stars next to the sizes I usually use.
[02:43] next to the sizes I usually use.
[02:43] next to the sizes I usually use. Then you choose the duration in seconds,
[02:45] Then you choose the duration in seconds,
[02:45] Then you choose the duration in seconds, up to 15 seconds.
[02:47] up to 15 seconds.
[02:47] up to 15 seconds. Here you add the detailed prompt. It
[02:49] Here you add the detailed prompt. It
[02:50] Here you add the detailed prompt. It needs to be written in a certain way.
[02:52] needs to be written in a certain way.
[02:52] needs to be written in a certain way. Then for samplers, schedulers, and
[02:53] Then for samplers, schedulers, and
[02:53] Then for samplers, schedulers, and steps, I put all the best settings I
[02:55] steps, I put all the best settings I
[02:55] steps, I put all the best settings I tested into this node. The best result
[02:58] tested into this node. The best result
[02:58] tested into this node. The best result for me was Euler and simple with eight
[03:00] for me was Euler and simple with eight
[03:00] for me was Euler and simple with eight steps. With four steps, it is even
[03:02] steps. With four steps, it is even
[03:02] steps. With four steps, it is even faster, but the audio does not have
[03:04] faster, but the audio does not have
[03:04] faster, but the audio does not have enough time in only four steps to sound
[03:05] enough time in only four steps to sound
[03:05] enough time in only four steps to sound good. So, with many seeds, I got lower
[03:08] good. So, with many seeds, I got lower
[03:08] good. So, with many seeds, I got lower quality audio. So, if audio quality is
[03:10] quality audio. So, if audio quality is
[03:10] quality audio. So, if audio quality is not important to you, you can use four
[03:12] not important to you, you can use four
[03:12] not important to you, you can use four steps. With eight steps, the audio is
[03:15] steps. With eight steps, the audio is
[03:15] steps. With eight steps, the audio is much better. And for the best quality,
[03:17] much better. And for the best quality,
[03:17] much better. And for the best quality, you can run without the Laura at 20
[03:19] you can run without the Laura at 20
[03:19] you can run without the Laura at 20 steps.
[03:20] steps.
[03:20] steps. If you are wondering what this node is,
[03:22] If you are wondering what this node is,
[03:22] If you are wondering what this node is, I will show you.
[03:23] I will show you.
[03:23] I will show you. It is the drop down pixel Roman node,
[03:25] It is the drop down pixel Roman node,
[03:25] It is the drop down pixel Roman node, which got an update this week.
[03:27] which got an update this week.
[03:27] which got an update this week. If you go to settings, you can now have
[03:29] If you go to settings, you can now have
[03:30] If you go to settings, you can now have up to four outputs, so you can put
[03:32] up to four outputs, so you can put
[03:32] up to four outputs, so you can put different values there from text to
[03:34] different values there from text to
[03:34] different values there from text to numbers. You can add those values for
[03:36] numbers. You can add those values for
[03:36] numbers. You can add those values for each item in the drop down. In my case,
[03:39] each item in the drop down. In my case,
[03:39] each item in the drop down. In my case, I added samplers, schedulers, and steps.
[03:43] I added samplers, schedulers, and steps.
[03:43] I added samplers, schedulers, and steps. You can also use models, sizes, prompts,
[03:46] You can also use models, sizes, prompts,
[03:46] You can also use models, sizes, prompts, and all kinds of other things. Check the
[03:48] and all kinds of other things. Check the
[03:48] and all kinds of other things. Check the help section for the node to learn more.
[03:51] help section for the node to learn more.
[03:51] help section for the node to learn more. That is how I added five items to the
[03:53] That is how I added five items to the
[03:53] That is how I added five items to the drop down, and each of those items has
[03:55] drop down, and each of those items has
[03:55] drop down, and each of those items has three values for the outputs. You can
[03:57] three values for the outputs. You can
[03:57] three values for the outputs. You can add more items with the plus sign and
[03:59] add more items with the plus sign and
[03:59] add more items with the plus sign and press the X to remove one.
[04:01] press the X to remove one.
[04:01] press the X to remove one. So, I will run it now and see what we
[04:03] So, I will run it now and see what we
[04:03] So, I will run it now and see what we get.
[04:04] get.
[04:04] get. You might have noticed that I have a
[04:06] You might have noticed that I have a
[04:06] You might have noticed that I have a monitor node here that shows VRAM, RAM,
[04:09] monitor node here that shows VRAM, RAM,
[04:09] monitor node here that shows VRAM, RAM, temperature, and so on.
[04:11] temperature, and so on.
[04:11] temperature, and so on. If you go to settings, you have more
[04:13] If you go to settings, you have more
[04:13] If you go to settings, you have more options, and you can decide which values
[04:15] options, and you can decide which values
[04:15] options, and you can decide which values to keep or hide from the node.
[04:17] to keep or hide from the node.
[04:17] to keep or hide from the node. I made it as a node so you can move it
[04:19] I made it as a node so you can move it
[04:19] I made it as a node so you can move it wherever you want and remove it whenever
[04:21] wherever you want and remove it whenever
[04:21] wherever you want and remove it whenever you want.
[04:22] you want.
[04:22] you want. For the layout, you also have a strip
[04:24] For the layout, you also have a strip
[04:24] For the layout, you also have a strip version that is more minimalist.
[04:26] version that is more minimalist.
[04:26] version that is more minimalist. Again, from settings, you can adjust
[04:28] Again, from settings, you can adjust
[04:29] Again, from settings, you can adjust what you want to see until you get a
[04:30] what you want to see until you get a
[04:30] what you want to see until you get a small version at the size you want.
[04:32] small version at the size you want.
[04:32] small version at the size you want. You also have control over which buttons
[04:34] You also have control over which buttons
[04:34] You also have control over which buttons you want to appear on the node, so it
[04:36] you want to appear on the node, so it
[04:36] you want to appear on the node, so it should have enough settings to get
[04:37] should have enough settings to get
[04:37] should have enough settings to get something useful for monitoring VRAM.
[04:40] something useful for monitoring VRAM.
[04:40] something useful for monitoring VRAM. So, choose the format you want and scale
[04:42] So, choose the format you want and scale
[04:42] So, choose the format you want and scale it bigger or smaller, however you like.
[04:46] And there is another node for VRAM. You
[04:48] And there is another node for VRAM. You
[04:48] And there is another node for VRAM. You can add this one after the node where
[04:50] can add this one after the node where
[04:50] can add this one after the node where you want to clear VRAM.
[04:52] you want to clear VRAM.
[04:52] you want to clear VRAM. For example, maybe you generate a prompt
[04:54] For example, maybe you generate a prompt
[04:54] For example, maybe you generate a prompt with a different model and want to clear
[04:55] with a different model and want to clear
[04:55] with a different model and want to clear the memory after that so you have enough
[04:57] the memory after that so you have enough
[04:57] the memory after that so you have enough space to load the normal workflow for
[04:59] space to load the normal workflow for
[04:59] space to load the normal workflow for video generation. In my case, I put it
[05:02] video generation. In my case, I put it
[05:02] video generation. In my case, I put it at the end of the workflow after the VAE
[05:04] at the end of the workflow after the VAE
[05:04] at the end of the workflow after the VAE decode because with some recent ComfyUI
[05:06] decode because with some recent ComfyUI
[05:06] decode because with some recent ComfyUI updates, the cache kept building up
[05:08] updates, the cache kept building up
[05:08] updates, the cache kept building up until it ran out of memory, and this
[05:10] until it ran out of memory, and this
[05:10] until it ran out of memory, and this prevented that. The disadvantage is that
[05:12] prevented that. The disadvantage is that
[05:12] prevented that. The disadvantage is that if you already have enough VRAM, you
[05:14] if you already have enough VRAM, you
[05:14] if you already have enough VRAM, you lose a little time because the model has
[05:16] lose a little time because the model has
[05:16] lose a little time because the model has to load into memory again. So, let me
[05:18] to load into memory again. So, let me
[05:19] to load into memory again. So, let me see what I got.
[05:20] see what I got.
[05:20] see what I got. >> I really enjoy my morning coffee.
[05:25] I really enjoy my morning coffee.
[05:28] I really enjoy my morning coffee.
[05:28] I really enjoy my morning coffee. >> On the right, you have another note with
[05:29] >> On the right, you have another note with
[05:30] >> On the right, you have another note with some tests I did.
[05:31] some tests I did.
[05:31] some tests I did. For this workflow, I did 54 tests with
[05:33] For this workflow, I did 54 tests with
[05:33] For this workflow, I did 54 tests with Claude using different samplers and
[05:35] Claude using different samplers and
[05:35] Claude using different samplers and schedulers to see what worked best.
[05:38] schedulers to see what worked best.
[05:38] schedulers to see what worked best. In this case, for text-to-video, Euler
[05:40] In this case, for text-to-video, Euler
[05:40] In this case, for text-to-video, Euler with simple scored the best, so that is
[05:42] with simple scored the best, so that is
[05:42] with simple scored the best, so that is what I use by default.
[05:44] what I use by default.
[05:44] what I use by default. But, depending on the style and the
[05:46] But, depending on the style and the
[05:46] But, depending on the style and the prompt, you can try some of the other
[05:48] prompt, you can try some of the other
[05:48] prompt, you can try some of the other combinations that also worked well.
[05:50] combinations that also worked well.
[05:50] combinations that also worked well. Some combinations gave really bad
[05:52] Some combinations gave really bad
[05:52] Some combinations gave really bad results, so I would avoid those.
[05:55] results, so I would avoid those.
[05:55] results, so I would avoid those. Then for the steps, I tested again with
[05:57] Then for the steps, I tested again with
[05:57] Then for the steps, I tested again with different settings, and I got a good
[05:58] different settings, and I got a good
[05:58] different settings, and I got a good balance between sound quality and speed
[06:01] balance between sound quality and speed
[06:01] balance between sound quality and speed at eight steps. Four steps is faster,
[06:04] at eight steps. Four steps is faster,
[06:04] at eight steps. Four steps is faster, but it can mess up the audio, so I
[06:05] but it can mess up the audio, so I
[06:05] but it can mess up the audio, so I recommend eight steps.
[06:07] recommend eight steps.
[06:07] recommend eight steps. 12 steps can improve the quality more,
[06:10] 12 steps can improve the quality more,
[06:10] 12 steps can improve the quality more, but if you really want the best quality,
[06:12] but if you really want the best quality,
[06:12] but if you really want the best quality, then do not use the Laura at all and use
[06:14] then do not use the Laura at all and use
[06:14] then do not use the Laura at all and use 20 steps instead.
[06:15] 20 steps instead.
[06:15] 20 steps instead. These are more like informative nodes,
[06:17] These are more like informative nodes,
[06:17] These are more like informative nodes, so you can keep only what you need. You
[06:19] so you can keep only what you need. You
[06:19] so you can keep only what you need. You can delete all three if you want. Feel
[06:21] can delete all three if you want. Feel
[06:21] can delete all three if you want. Feel free to adjust the workflow however you
[06:23] free to adjust the workflow however you
[06:23] free to adjust the workflow however you like.
[06:24] like.
[06:24] like. Let me do one more test with this
[06:25] Let me do one more test with this
[06:25] Let me do one more test with this workflow. This time I will use Gemini
[06:27] workflow. This time I will use Gemini
[06:27] workflow. This time I will use Gemini for prompting since it gave me good
[06:29] for prompting since it gave me good
[06:29] for prompting since it gave me good results and it is fast. You have the
[06:31] results and it is fast. You have the
[06:31] results and it is fast. You have the link here. It is free, and you can log
[06:33] link here. It is free, and you can log
[06:33] link here. It is free, and you can log in with any Google account.
[06:35] in with any Google account.
[06:35] in with any Google account. So I tell it that I want a prompt for
[06:37] So I tell it that I want a prompt for
[06:37] So I tell it that I want a prompt for text to video. I give it the duration,
[06:39] text to video. I give it the duration,
[06:40] text to video. I give it the duration, and then I describe what I want to get.
[06:43] and then I describe what I want to get.
[06:43] and then I describe what I want to get. In a few seconds, I get a long prompt.
[06:47] In a few seconds, I get a long prompt.
[06:47] In a few seconds, I get a long prompt. And I can just use this replace button
[06:49] And I can just use this replace button
[06:49] And I can just use this replace button to replace the prompt. It is quick and
[06:52] to replace the prompt. It is quick and
[06:52] to replace the prompt. It is quick and easy.
[06:53] easy.
[06:53] easy. Then for the duration, I will go with 5
[06:55] Then for the duration, I will go with 5
[06:55] Then for the duration, I will go with 5 seconds since that is what I prompted
[06:57] seconds since that is what I prompted
[06:57] seconds since that is what I prompted for. Maybe I will use a landscape
[06:59] for. Maybe I will use a landscape
[06:59] for. Maybe I will use a landscape orientation this time.
[07:01] orientation this time.
[07:01] orientation this time. And now I run the workflow.
[07:03] And now I run the workflow.
[07:03] And now I run the workflow. You can see in the monitor Pixabay node,
[07:05] You can see in the monitor Pixabay node,
[07:05] You can see in the monitor Pixabay node, since that is the name of the node, how
[07:07] since that is the name of the node, how
[07:07] since that is the name of the node, how much VRAM it is using and all those
[07:09] much VRAM it is using and all those
[07:09] much VRAM it is using and all those other values that can be helpful.
[07:11] other values that can be helpful.
[07:11] other values that can be helpful. Because I have this free VRAM node at
[07:13] Because I have this free VRAM node at
[07:13] Because I have this free VRAM node at the end, the VRAM will be cleared when
[07:15] the end, the VRAM will be cleared when
[07:15] the end, the VRAM will be cleared when the workflow finishes. If you do not
[07:17] the workflow finishes. If you do not
[07:17] the workflow finishes. If you do not want that, just remove the node or right
[07:20] want that, just remove the node or right
[07:20] want that, just remove the node or right click it and choose bypass.
[07:22] click it and choose bypass.
[07:22] click it and choose bypass. The same value that enters the node also
[07:24] The same value that enters the node also
[07:24] The same value that enters the node also exits it, so you can place it between
[07:26] exits it, so you can place it between
[07:26] exits it, so you can place it between other nodes and keep the workflow
[07:27] other nodes and keep the workflow
[07:27] other nodes and keep the workflow connected. It does not change the value.
[07:30] connected. It does not change the value.
[07:30] connected. It does not change the value. It only clears the VRAM.
[07:32] It only clears the VRAM.
[07:32] It only clears the VRAM. So this workflow took 55 seconds, and
[07:34] So this workflow took 55 seconds, and
[07:34] So this workflow took 55 seconds, and you can see how it cleared the VRAM. Now
[07:37] you can see how it cleared the VRAM. Now
[07:37] you can see how it cleared the VRAM. Now it is using only around 2 GB, and let me
[07:40] it is using only around 2 GB, and let me
[07:40] it is using only around 2 GB, and let me see if it followed the prompt.
[07:50] >> [music]
[07:53] >> The result came out great, just like I
[07:54] >> The result came out great, just like I
[07:54] >> The result came out great, just like I asked, and it was quite fast.
[07:57] asked, and it was quite fast.
[07:57] asked, and it was quite fast. But keep in mind that higher resolution
[07:59] But keep in mind that higher resolution
[07:59] But keep in mind that higher resolution means more generation time.
[08:01] means more generation time.
[08:01] means more generation time. Resolution has the biggest impact on
[08:03] Resolution has the biggest impact on
[08:03] Resolution has the biggest impact on speed. After that, duration also affects
[08:06] speed. After that, duration also affects
[08:06] speed. After that, duration also affects the speed, but not as much as
[08:07] the speed, but not as much as
[08:07] the speed, but not as much as resolution. Let me move now to the first
[08:10] resolution. Let me move now to the first
[08:10] resolution. Let me move now to the first frame to video workflow.
[08:11] frame to video workflow.
[08:12] frame to video workflow. You can see that for this workflow, I
[08:13] You can see that for this workflow, I
[08:13] You can see that for this workflow, I added the same Laura and shift as in the
[08:15] added the same Laura and shift as in the
[08:15] added the same Laura and shift as in the previous workflow. I also did some tests
[08:18] previous workflow. I also did some tests
[08:18] previous workflow. I also did some tests on this one because we need to keep the
[08:19] on this one because we need to keep the
[08:20] on this one because we need to keep the first frame consistent. The results were
[08:22] first frame consistent. The results were
[08:22] first frame consistent. The results were very close, but the best score for me
[08:24] very close, but the best score for me
[08:24] very close, but the best score for me was with Euler and beta, so I chose that
[08:26] was with Euler and beta, so I chose that
[08:26] was with Euler and beta, so I chose that one by default. Euler and simple came in
[08:29] one by default. Euler and simple came in
[08:29] one by default. Euler and simple came in second.
[08:30] second.
[08:30] second. And for the steps, again, since we have
[08:32] And for the steps, again, since we have
[08:32] And for the steps, again, since we have sound, I got better results with eight
[08:34] sound, I got better results with eight
[08:34] sound, I got better results with eight steps. So, I will run this workflow. You
[08:37] steps. So, I will run this workflow. You
[08:37] steps. So, I will run this workflow. You can see the prompt is long, and I asked
[08:39] can see the prompt is long, and I asked
[08:39] can see the prompt is long, and I asked the same Google Gemini gem to generate a
[08:42] the same Google Gemini gem to generate a
[08:42] the same Google Gemini gem to generate a first frame to video prompt, and told it
[08:44] first frame to video prompt, and told it
[08:44] first frame to video prompt, and told it what I want to happen.
[08:46] what I want to happen.
[08:46] what I want to happen. Another thing I did in the save MP4 node
[08:48] Another thing I did in the save MP4 node
[08:48] Another thing I did in the save MP4 node was add this audio fade at the beginning
[08:50] was add this audio fade at the beginning
[08:50] was add this audio fade at the beginning of the video. Many Mini Max videos have
[08:53] of the video. Many Mini Max videos have
[08:53] of the video. Many Mini Max videos have a strong sound right at the start, so
[08:55] a strong sound right at the start, so
[08:55] a strong sound right at the start, so adding a 120 ms fade can fix some of
[08:57] adding a 120 ms fade can fix some of
[08:57] adding a 120 ms fade can fix some of those problems. And the result is this
[09:00] those problems. And the result is this
[09:00] those problems. And the result is this one.
[09:01] one.
[09:01] one. >> Do you like my hair?
[09:04] >> Do you like my hair?
[09:04] >> Do you like my hair? >> [music]
[09:07] >> Do you like my hair?
[09:10] >> Do you like my hair?
[09:10] >> Do you like my hair? >> [music]
[09:11] >> [music]
[09:11] >> [music] >> It took 48 seconds to generate 5 seconds
[09:14] >> It took 48 seconds to generate 5 seconds
[09:14] >> It took 48 seconds to generate 5 seconds of video.
[09:15] of video.
[09:15] of video. If you want to test different settings
[09:16] If you want to test different settings
[09:16] If you want to test different settings that are not in this drop down, you can
[09:18] that are not in this drop down, you can
[09:18] that are not in this drop down, you can just delete it and set the values
[09:20] just delete it and set the values
[09:20] just delete it and set the values however you want, like 20 steps and no
[09:22] however you want, like 20 steps and no
[09:22] however you want, like 20 steps and no Laura.
[09:23] Laura.
[09:23] Laura. Now, I will try one for first frame and
[09:25] Now, I will try one for first frame and
[09:25] Now, I will try one for first frame and last frame, so we can control what frame
[09:27] last frame, so we can control what frame
[09:27] last frame, so we can control what frame it ends with. So, I gave Gemini both
[09:30] it ends with. So, I gave Gemini both
[09:30] it ends with. So, I gave Gemini both images and asked for a first frame and
[09:32] images and asked for a first frame and
[09:32] images and asked for a first frame and last frame 5-second video prompt.
[09:35] last frame 5-second video prompt.
[09:35] last frame 5-second video prompt. I wanted something like a pirouette,
[09:37] I wanted something like a pirouette,
[09:37] I wanted something like a pirouette, ending with the character changed into
[09:38] ending with the character changed into
[09:38] ending with the character changed into jeans instead of the red dress. For this
[09:41] jeans instead of the red dress. For this
[09:41] jeans instead of the red dress. For this workflow, I got different results again.
[09:44] workflow, I got different results again.
[09:44] workflow, I got different results again. In this case, Euler and simple worked
[09:46] In this case, Euler and simple worked
[09:46] In this case, Euler and simple worked better. So, samplers and schedulers can
[09:49] better. So, samplers and schedulers can
[09:49] better. So, samplers and schedulers can affect the results a lot. And after 55
[09:51] affect the results a lot. And after 55
[09:51] affect the results a lot. And after 55 seconds, I got this result.
[09:56] >> [music]
[10:02] >> The resolution of the video is decided
[10:04] >> The resolution of the video is decided
[10:04] >> The resolution of the video is decided by this longest side setting. The higher
[10:06] by this longest side setting. The higher
[10:06] by this longest side setting. The higher you go, the longer it will take, and it
[10:08] you go, the longer it will take, and it
[10:09] you go, the longer it will take, and it might crash if you do not have enough
[10:10] might crash if you do not have enough
[10:10] might crash if you do not have enough VRAM. On my video card, the peak was
[10:13] VRAM. On my video card, the peak was
[10:13] VRAM. On my video card, the peak was around 22 GB, and I can reset that value
[10:16] around 22 GB, and I can reset that value
[10:16] around 22 GB, and I can reset that value from here.
[10:17] from here.
[10:17] from here. Sometimes, you might also want to open a
[10:19] Sometimes, you might also want to open a
[10:19] Sometimes, you might also want to open a new workflow and clear the VRAM first if
[10:21] new workflow and clear the VRAM first if
[10:21] new workflow and clear the VRAM first if you are going to use different models.
[10:24] you are going to use different models.
[10:24] you are going to use different models. Now, I want to try a workflow that lets
[10:26] Now, I want to try a workflow that lets
[10:26] Now, I want to try a workflow that lets a character sing using an audio track
[10:28] a character sing using an audio track
[10:28] a character sing using an audio track you upload. The purpose of this workflow
[10:30] you upload. The purpose of this workflow
[10:30] you upload. The purpose of this workflow is to keep the exact audio instead of
[10:32] is to keep the exact audio instead of
[10:32] is to keep the exact audio instead of regenerating something similar.
[10:34] regenerating something similar.
[10:34] regenerating something similar. First, you decide the duration of the
[10:36] First, you decide the duration of the
[10:36] First, you decide the duration of the video. Depending on what you set here,
[10:38] video. Depending on what you set here,
[10:38] video. Depending on what you set here, it will crop the audio you upload in
[10:40] it will crop the audio you upload in
[10:40] it will crop the audio you upload in this node. So, you click upload, and
[10:43] this node. So, you click upload, and
[10:43] this node. So, you click upload, and whatever audio you add here will be
[10:44] whatever audio you add here will be
[10:44] whatever audio you add here will be cropped to around 6 seconds in my case.
[10:47] cropped to around 6 seconds in my case.
[10:47] cropped to around 6 seconds in my case. >> I can sing. I can talk.
[10:50] >> I can sing. I can talk.
[10:50] >> I can sing. I can talk. >> Then, you upload the character you want
[10:51] >> Then, you upload the character you want
[10:51] >> Then, you upload the character you want to sing. I included all these inputs
[10:54] to sing. I included all these inputs
[10:54] to sing. I included all these inputs with the workflows.
[10:55] with the workflows.
[10:55] with the workflows. For the prompt, I did a lot of testing
[10:57] For the prompt, I did a lot of testing
[10:57] For the prompt, I did a lot of testing and created this universal prompt that
[10:59] and created this universal prompt that
[10:59] and created this universal prompt that worked well most of the time. Feel free
[11:01] worked well most of the time. Feel free
[11:01] worked well most of the time. Feel free to adjust it however you want, but this
[11:03] to adjust it however you want, but this
[11:03] to adjust it however you want, but this one helped keep the image more
[11:04] one helped keep the image more
[11:05] one helped keep the image more consistent. Anything you mention in the
[11:07] consistent. Anything you mention in the
[11:07] consistent. Anything you mention in the prompt might change your character
[11:09] prompt might change your character
[11:09] prompt might change your character because this is not first frame to
[11:10] because this is not first frame to
[11:10] because this is not first frame to video. It is reference to video, so it
[11:13] video. It is reference to video, so it
[11:13] video. It is reference to video, so it uses a different model. I want to keep
[11:16] uses a different model. I want to keep
[11:16] uses a different model. I want to keep the image as close as possible to the
[11:17] the image as close as possible to the
[11:17] the image as close as possible to the original instead of getting a different
[11:19] original instead of getting a different
[11:19] original instead of getting a different character, different clothes, and so on.
[11:22] character, different clothes, and so on.
[11:22] character, different clothes, and so on. That is why I use this longer prompt.
[11:24] That is why I use this longer prompt.
[11:24] That is why I use this longer prompt. Then, you choose the longest side from
[11:26] Then, you choose the longest side from
[11:26] Then, you choose the longest side from here, and you can run it. For this
[11:28] here, and you can run it. For this
[11:28] here, and you can run it. For this workflow, because we are not generating
[11:30] workflow, because we are not generating
[11:30] workflow, because we are not generating audio and we are using an existing audio
[11:32] audio and we are using an existing audio
[11:32] audio and we are using an existing audio track, I do not need eight steps for
[11:35] track, I do not need eight steps for
[11:35] track, I do not need eight steps for better audio quality. Four steps is much
[11:37] better audio quality. Four steps is much
[11:37] better audio quality. Four steps is much faster, so I use that instead.
[11:40] faster, so I use that instead.
[11:40] faster, so I use that instead. I also did not use the audio fade
[11:42] I also did not use the audio fade
[11:42] I also did not use the audio fade because I am using my own custom audio,
[11:44] because I am using my own custom audio,
[11:44] because I am using my own custom audio, which already sounds good. I explain a
[11:46] which already sounds good. I explain a
[11:46] which already sounds good. I explain a few more things in the note, so you can
[11:48] few more things in the note, so you can
[11:48] few more things in the note, so you can read more there. You can collapse or
[11:50] read more there. You can collapse or
[11:50] read more there. You can collapse or delete the note afterward if you want.
[11:52] delete the note afterward if you want.
[11:52] delete the note afterward if you want. Let me check the result.
[11:55] Let me check the result.
[11:55] Let me check the result. >> I can sing, I can [music] talk, I can be
[11:57] >> I can sing, I can [music] talk, I can be
[11:58] >> I can sing, I can [music] talk, I can be anything I want. [singing]
[12:01] anything I want. [singing]
[12:01] anything I want. [singing] >> So here is something interesting. I
[12:03] >> So here is something interesting. I
[12:03] >> So here is something interesting. I tested this and it worked okay at a
[12:05] tested this and it worked okay at a
[12:05] tested this and it worked okay at a smaller size, but when I made it bigger,
[12:08] smaller size, but when I made it bigger,
[12:08] smaller size, but when I made it bigger, it started to change things.
[12:10] it started to change things.
[12:10] it started to change things. >> I can sing, I can talk, I can be
[12:13] >> I can sing, I can talk, I can be
[12:13] >> I can sing, I can talk, I can be anything [music and singing]
[12:14] anything [music and singing]
[12:14] anything [music and singing] I want.
[12:16] I want.
[12:16] I want. >> So there is a certain point and at
[12:18] >> So there is a certain point and at
[12:18] >> So there is a certain point and at certain sizes where it does not follow
[12:20] certain sizes where it does not follow
[12:20] certain sizes where it does not follow the prompt as accurately. What works
[12:22] the prompt as accurately. What works
[12:22] the prompt as accurately. What works well at a smaller size might not work as
[12:24] well at a smaller size might not work as
[12:24] well at a smaller size might not work as well at a bigger size, at least when
[12:26] well at a bigger size, at least when
[12:26] well at a bigger size, at least when using the reference model I use.
[12:28] using the reference model I use.
[12:28] using the reference model I use. It seems that the first frame model we
[12:30] It seems that the first frame model we
[12:30] It seems that the first frame model we used before follows the prompt better,
[12:33] used before follows the prompt better,
[12:33] used before follows the prompt better, while the reference model is more
[12:34] while the reference model is more
[12:34] while the reference model is more creative and can take audio and images
[12:36] creative and can take audio and images
[12:36] creative and can take audio and images and so on, but it might not be as exact.
[12:39] and so on, but it might not be as exact.
[12:39] and so on, but it might not be as exact. Moving now to the workflow that lets us
[12:41] Moving now to the workflow that lets us
[12:41] Moving now to the workflow that lets us speak. It is the same workflow, just the
[12:43] speak. It is the same workflow, just the
[12:44] speak. It is the same workflow, just the long prompt is made for speaking, so it
[12:46] long prompt is made for speaking, so it
[12:46] long prompt is made for speaking, so it does not dance and the camera stays
[12:47] does not dance and the camera stays
[12:47] does not dance and the camera stays fixed and so on. But again, feel free to
[12:50] fixed and so on. But again, feel free to
[12:50] fixed and so on. But again, feel free to try it. Just keep in mind that anything
[12:52] try it. Just keep in mind that anything
[12:52] try it. Just keep in mind that anything you mention in the prompt might get
[12:53] you mention in the prompt might get
[12:53] you mention in the prompt might get added there.
[12:55] added there.
[12:55] added there. Even if you say do not add a black
[12:56] Even if you say do not add a black
[12:56] Even if you say do not add a black background, it might still add it. So be
[12:59] background, it might still add it. So be
[12:59] background, it might still add it. So be careful with prompting and try different
[13:02] careful with prompting and try different
[13:02] careful with prompting and try different seeds and sizes.
[13:03] seeds and sizes.
[13:03] seeds and sizes. Let me see what I got.
[13:06] Let me see what I got.
[13:06] Let me see what I got. >> Do you think I look ready for an
[13:07] >> Do you think I look ready for an
[13:07] >> Do you think I look ready for an adventure? Or should I fix my ears
[13:10] adventure? Or should I fix my ears
[13:10] adventure? Or should I fix my ears first? Do you think I look ready for an
[13:13] first? Do you think I look ready for an
[13:13] first? Do you think I look ready for an adventure? Or should I fix my ears
[13:15] adventure? Or should I fix my ears
[13:15] adventure? Or should I fix my ears first?
[13:16] first?
[13:16] first? >> For the longest side, I added some
[13:17] >> For the longest side, I added some
[13:18] >> For the longest side, I added some buttons here, but if you go to settings,
[13:20] buttons here, but if you go to settings,
[13:20] buttons here, but if you go to settings, you can add your favorite sizes there.
[13:22] you can add your favorite sizes there.
[13:22] you can add your favorite sizes there. So if you have enough VRAM, you can even
[13:24] So if you have enough VRAM, you can even
[13:24] So if you have enough VRAM, you can even do full HD if you want. I also made some
[13:27] do full HD if you want. I also made some
[13:27] do full HD if you want. I also made some updates to the pixaroma.com website. As
[13:29] updates to the pixaroma.com website. As
[13:29] updates to the pixaroma.com website. As you know, this course is free, so you
[13:31] you know, this course is free, so you
[13:31] you know, this course is free, so you can access all the episodes and
[13:33] can access all the episodes and
[13:33] can access all the episodes and everything that comes with them from
[13:34] everything that comes with them from
[13:34] everything that comes with them from here.
[13:35] here.
[13:35] here. We usually have a new episode each week,
[13:37] We usually have a new episode each week,
[13:37] We usually have a new episode each week, except during holidays or when I go on
[13:38] except during holidays or when I go on
[13:38] except during holidays or when I go on vacation.
[13:40] vacation.
[13:40] vacation. So, next week I will not have a new
[13:41] So, next week I will not have a new
[13:41] So, next week I will not have a new episode because I'm going on vacation.
[13:43] episode because I'm going on vacation.
[13:43] episode because I'm going on vacation. Also, check episode 29 for more
[13:45] Also, check episode 29 for more
[13:45] Also, check episode 29 for more workflows.
[13:47] workflows.
[13:47] workflows. Then for the workflows, all of them are
[13:48] Then for the workflows, all of them are
[13:49] Then for the workflows, all of them are free and you can get them from here. As
[13:51] free and you can get them from here. As
[13:51] free and you can get them from here. As soon as I upload the video, I will also
[13:53] soon as I upload the video, I will also
[13:53] soon as I upload the video, I will also add the workflow here for today's
[13:55] add the workflow here for today's
[13:55] add the workflow here for today's episode. Then you have the cloud
[13:57] episode. Then you have the cloud
[13:57] episode. Then you have the cloud workflows on running hub and also the
[13:59] workflows on running hub and also the
[13:59] workflows on running hub and also the gems, like the ones I used today to
[14:01] gems, like the ones I used today to
[14:01] gems, like the ones I used today to generate prompts. So, give those a try
[14:03] generate prompts. So, give those a try
[14:03] generate prompts. So, give those a try since they are free.
[14:05] since they are free.
[14:05] since they are free. The only part that is not free is the
[14:06] The only part that is not free is the
[14:06] The only part that is not free is the membership on YouTube and Discord. I
[14:09] membership on YouTube and Discord. I
[14:09] membership on YouTube and Discord. I added it here because many people wanted
[14:10] added it here because many people wanted
[14:10] added it here because many people wanted to help support the channel, but did not
[14:12] to help support the channel, but did not
[14:12] to help support the channel, but did not know how to join or what membership
[14:14] know how to join or what membership
[14:14] know how to join or what membership tiers are available.
[14:16] tiers are available.
[14:16] tiers are available. The highest tier, the one you see at the
[14:18] The highest tier, the one you see at the
[14:18] The highest tier, the one you see at the end of the videos, is legends. That one
[14:20] end of the videos, is legends. That one
[14:20] end of the videos, is legends. That one helps the channel the most and also
[14:22] helps the channel the most and also
[14:22] helps the channel the most and also comes with more perks.
[14:23] comes with more perks.
[14:23] comes with more perks. You can use this button to see more.
[14:26] You can use this button to see more.
[14:26] You can use this button to see more. YouTube now also offers free trials, so
[14:28] YouTube now also offers free trials, so
[14:28] YouTube now also offers free trials, so you might want to check if that is
[14:30] you might want to check if that is
[14:30] you might want to check if that is available for your account.
[14:31] available for your account.
[14:32] available for your account. Then you just connect your Discord
[14:33] Then you just connect your Discord
[14:33] Then you just connect your Discord account to YouTube with the membership
[14:35] account to YouTube with the membership
[14:35] account to YouTube with the membership and you get access to Discord and the
[14:37] and you get access to Discord and the
[14:37] and you get access to Discord and the roles for each tier.
[14:38] roles for each tier.
[14:38] roles for each tier. Now, I will leave you with a thank you
[14:40] Now, I will leave you with a thank you
[14:40] Now, I will leave you with a thank you to the legends and then some more demo
[14:42] to the legends and then some more demo
[14:42] to the legends and then some more demo videos I made with the Minimax H3 model
[14:45] videos I made with the Minimax H3 model
[14:45] videos I made with the Minimax H3 model at HD size. So, they are not too big,
[14:47] at HD size. So, they are not too big,
[14:47] at HD size. So, they are not too big, but they still look quite good.
[14:49] but they still look quite good.
[14:49] but they still look quite good. >> I hope you enjoy the speed. That is all
[14:52] >> I hope you enjoy the speed. That is all
[14:52] >> I hope you enjoy the speed. That is all [music] for today.
[14:53] [music] for today.
[14:53] [music] for today. Thank you, legends, and everyone who
[14:55] Thank you, legends, and everyone who
[14:55] Thank you, legends, and everyone who subscribed to the membership. If you
[14:57] subscribed to the membership. If you
[14:57] subscribed to the membership. If you enjoyed [singing and music] today's
[14:58] enjoyed [singing and music] today's
[14:58] enjoyed [singing and music] today's video, leave a like and a comment to
[15:01] video, leave a like and a comment to
[15:01] video, leave a like and a comment to help with the YouTube algorithm. Have a
[15:03] help with the YouTube algorithm. Have a
[15:03] help with the YouTube algorithm. Have a great day.
[15:11] >> [music]
[15:17] [music]
[15:21] [music]
[15:32] [music]
[15:43] [music]
[15:49] [music]
[16:04] [music]
[16:11] [music]
[16:16] [music]
[16:35] [music]
[16:47] >> Are you still here?
[16:48] >> Are you still here?
[16:48] >> Are you still here? Nothing left. You can change to another
[16:51] Nothing left. You can change to another
[16:51] Nothing left. You can change to another episode now.
[16:56] >> [music]
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-fkimbfoi` — delete when done._
