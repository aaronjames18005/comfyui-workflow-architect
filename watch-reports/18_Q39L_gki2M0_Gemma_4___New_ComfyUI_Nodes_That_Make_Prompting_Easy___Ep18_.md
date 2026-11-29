[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-2s1y4var
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=Q39L_gki2M0
- **Title:** Gemma 4 + New ComfyUI Nodes That Make Prompting Easy! (Ep18)
- **Uploader:** pixaroma
- **Duration:** 30:08 (1808.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1623 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Welcome to another episode. Today, I am
[00:02] Welcome to another episode. Today, I am
[00:02] Welcome to another episode. Today, I am talking about Gemma 4 and how to get
[00:04] talking about Gemma 4 and how to get
[00:04] talking about Gemma 4 and how to get prompts from images, audio, and video.
[00:07] prompts from images, audio, and video.
[00:07] prompts from images, audio, and video. Also, an easy way to remove backgrounds,
[00:09] Also, an easy way to remove backgrounds,
[00:09] Also, an easy way to remove backgrounds, a bunch of new nodes for working with
[00:11] a bunch of new nodes for working with
[00:11] a bunch of new nodes for working with prompts that will make your life easier,
[00:13] prompts that will make your life easier,
[00:13] prompts that will make your life easier, a better switch node, and many more
[00:15] a better switch node, and many more
[00:15] a better switch node, and many more updates. But first, we need to update
[00:18] updates. But first, we need to update
[00:18] updates. But first, we need to update easy installer to get the latest changes
[00:20] easy installer to get the latest changes
[00:20] easy installer to get the latest changes and scripts. And then, because I use
[00:22] and scripts. And then, because I use
[00:22] and scripts. And then, because I use some new models, we need to update
[00:25] some new models, we need to update
[00:25] some new models, we need to update ComfyUI. Because if ComfyUI is not
[00:27] ComfyUI. Because if ComfyUI is not
[00:27] ComfyUI. Because if ComfyUI is not updated to the version I use now, it
[00:30] updated to the version I use now, it
[00:30] updated to the version I use now, it will not work because it will not
[00:31] will not work because it will not
[00:32] will not work because it will not recognize the nodes and models. If you
[00:34] recognize the nodes and models. If you
[00:34] recognize the nodes and models. If you do not have easy installer, just update
[00:37] do not have easy installer, just update
[00:37] do not have easy installer, just update ComfyUI first, then update the Pixel
[00:40] ComfyUI first, then update the Pixel
[00:40] ComfyUI first, then update the Pixel Roma nodes. Then get the free workflows
[00:42] Roma nodes. Then get the free workflows
[00:42] Roma nodes. Then get the free workflows from GitHub or Discord, and you can
[00:44] from GitHub or Discord, and you can
[00:44] from GitHub or Discord, and you can easily access the workflows folder. You
[00:47] easily access the workflows folder. You
[00:47] easily access the workflows folder. You just extract the workflows folder there.
[00:50] just extract the workflows folder there.
[00:50] just extract the workflows folder there. See how I have it? And there are quite a
[00:52] See how I have it? And there are quite a
[00:52] See how I have it? And there are quite a few for today, so make sure you stick
[00:54] few for today, so make sure you stick
[00:54] few for today, so make sure you stick around to learn a few tricks. Let me
[00:56] around to learn a few tricks. Let me
[00:56] around to learn a few tricks. Let me start ComfyUI and we can start testing.
[00:59] start ComfyUI and we can start testing.
[00:59] start ComfyUI and we can start testing. Go to workflows on the left. And for
[01:00] Go to workflows on the left. And for
[01:00] Go to workflows on the left. And for today's episode, if you put them in the
[01:02] today's episode, if you put them in the
[01:02] today's episode, if you put them in the same folder like me, they should appear
[01:05] same folder like me, they should appear
[01:05] same folder like me, they should appear here. Use refresh if ComfyUI was already
[01:08] here. Use refresh if ComfyUI was already
[01:08] here. Use refresh if ComfyUI was already open. Let me start with Gemma since
[01:10] open. Let me start with Gemma since
[01:10] open. Let me start with Gemma since ComfyUI now supports it as it is without
[01:13] ComfyUI now supports it as it is without
[01:14] ComfyUI now supports it as it is without extra nodes. So, as you got used to, you
[01:17] extra nodes. So, as you got used to, you
[01:17] extra nodes. So, as you got used to, you have all the info you need for the
[01:18] have all the info you need for the
[01:18] have all the info you need for the workflow in the Pixel Roma node. For the
[01:21] workflow in the Pixel Roma node. For the
[01:21] workflow in the Pixel Roma node. For the load clip node, you need this Gemma 4B
[01:24] load clip node, you need this Gemma 4B
[01:24] load clip node, you need this Gemma 4B model that the ComfyUI team adapted to
[01:26] model that the ComfyUI team adapted to
[01:26] model that the ComfyUI team adapted to work with ComfyUI. You just download
[01:29] work with ComfyUI. You just download
[01:29] work with ComfyUI. You just download this model and place it in the ComfyUI
[01:31] this model and place it in the ComfyUI
[01:31] this model and place it in the ComfyUI models folder inside the text encoders
[01:34] models folder inside the text encoders
[01:34] models folder inside the text encoders folder. Then restart ComfyUI or press R
[01:37] folder. Then restart ComfyUI or press R
[01:37] folder. Then restart ComfyUI or press R on your keyboard to refresh the node
[01:39] on your keyboard to refresh the node
[01:39] on your keyboard to refresh the node definitions. And now, from the load clip
[01:41] definitions. And now, from the load clip
[01:42] definitions. And now, from the load clip node, you can select that Gemma 4 model.
[01:44] node, you can select that Gemma 4 model.
[01:44] node, you can select that Gemma 4 model. You have a note here about what Gemma
[01:46] You have a note here about what Gemma
[01:46] You have a note here about what Gemma models can do, so you can read that to
[01:49] models can do, so you can read that to
[01:49] models can do, so you can read that to understand the model better. You can
[01:51] understand the model better. You can
[01:51] understand the model better. You can collapse the note from here to save some
[01:53] collapse the note from here to save some
[01:53] collapse the note from here to save some space, or you can delete it after like a
[01:56] space, or you can delete it after like a
[01:56] space, or you can delete it after like a self-destructing note. So, let me check
[01:58] self-destructing note. So, let me check
[01:58] self-destructing note. So, let me check the actual workflow, since it is quite a
[02:00] the actual workflow, since it is quite a
[02:00] the actual workflow, since it is quite a simple one. Beside the model, I added
[02:03] simple one. Beside the model, I added
[02:03] simple one. Beside the model, I added here an easy way to have both a formula
[02:05] here an easy way to have both a formula
[02:05] here an easy way to have both a formula and a prompt. It is just a text
[02:07] and a prompt. It is just a text
[02:07] and a prompt. It is just a text concatenate node that has two fields and
[02:10] concatenate node that has two fields and
[02:10] concatenate node that has two fields and joins those texts into one.
[02:12] joins those texts into one.
[02:12] joins those texts into one. It is easier that way.
[02:14] It is easier that way.
[02:14] It is easier that way. You have a formula here, and you can
[02:16] You have a formula here, and you can
[02:16] You have a formula here, and you can change it. I made it with ChatGPT.
[02:19] change it. I made it with ChatGPT.
[02:19] change it. I made it with ChatGPT. And then here is the prompt that is used
[02:21] And then here is the prompt that is used
[02:21] And then here is the prompt that is used with that formula.
[02:23] with that formula.
[02:23] with that formula. All of that is connected to text
[02:24] All of that is connected to text
[02:24] All of that is connected to text generate, and we can run the workflow.
[02:27] generate, and we can run the workflow.
[02:27] generate, and we can run the workflow. Now, the model and formula enter text
[02:29] Now, the model and formula enter text
[02:29] Now, the model and formula enter text generate, and it outputs text that you
[02:31] generate, and it outputs text that you
[02:31] generate, and it outputs text that you can use in other workflows.
[02:34] can use in other workflows.
[02:34] can use in other workflows. You can just drag from here and connect
[02:35] You can just drag from here and connect
[02:35] You can just drag from here and connect it to a workflow, like you will see in a
[02:37] it to a workflow, like you will see in a
[02:37] it to a workflow, like you will see in a minute. The show text node also now has
[02:40] minute. The show text node also now has
[02:40] minute. The show text node also now has a copy button, so you can easily copy
[02:42] a copy button, so you can easily copy
[02:42] a copy button, so you can easily copy the text, since some of you asked for
[02:44] the text, since some of you asked for
[02:44] the text, since some of you asked for this feature.
[02:46] this feature.
[02:46] this feature. So, you can paste a prompt here, or just
[02:48] So, you can paste a prompt here, or just
[02:48] So, you can paste a prompt here, or just type a short prompt, and Gemma 4 will
[02:50] type a short prompt, and Gemma 4 will
[02:50] type a short prompt, and Gemma 4 will generate a new detailed prompt for you,
[02:52] generate a new detailed prompt for you,
[02:52] generate a new detailed prompt for you, depending on the formula you use. The
[02:54] depending on the formula you use. The
[02:55] depending on the formula you use. The first time is slower, but after that, it
[02:57] first time is slower, but after that, it
[02:57] first time is slower, but after that, it is faster.
[02:58] is faster.
[02:58] is faster. Speaking of speed, it depends on how
[03:00] Speaking of speed, it depends on how
[03:00] Speaking of speed, it depends on how much VRAM you have. I have 24 GB, and
[03:04] much VRAM you have. I have 24 GB, and
[03:04] much VRAM you have. I have 24 GB, and the model uses around 8 GB of VRAM.
[03:07] the model uses around 8 GB of VRAM.
[03:07] the model uses around 8 GB of VRAM. So, to use this model, you need at least
[03:10] So, to use this model, you need at least
[03:10] So, to use this model, you need at least 8 GB of VRAM, or it will be really slow
[03:13] 8 GB of VRAM, or it will be really slow
[03:13] 8 GB of VRAM, or it will be really slow if it cannot fit into memory.
[03:15] if it cannot fit into memory.
[03:16] if it cannot fit into memory. At the moment of this recording, the
[03:17] At the moment of this recording, the
[03:17] At the moment of this recording, the Comfy UI team did not release a smaller
[03:20] Comfy UI team did not release a smaller
[03:20] Comfy UI team did not release a smaller model, and the GGUF models do not work
[03:22] model, and the GGUF models do not work
[03:22] model, and the GGUF models do not work with these nodes.
[03:24] with these nodes.
[03:24] with these nodes. And another thing you should know is
[03:25] And another thing you should know is
[03:25] And another thing you should know is that if you try to run it multiple
[03:27] that if you try to run it multiple
[03:27] that if you try to run it multiple times, and you did not change something
[03:29] times, and you did not change something
[03:29] times, and you did not change something in the prompt or formula, it will not
[03:31] in the prompt or formula, it will not
[03:31] in the prompt or formula, it will not work. You need to change the seed
[03:33] work. You need to change the seed
[03:33] work. You need to change the seed manually in order to run it again.
[03:36] manually in order to run it again.
[03:36] manually in order to run it again. It is made like that, so it can run
[03:37] It is made like that, so it can run
[03:37] It is made like that, so it can run once, and then use the same prompt to
[03:40] once, and then use the same prompt to
[03:40] once, and then use the same prompt to generate multiple images.
[03:42] generate multiple images.
[03:42] generate multiple images. Let me show you an example using Z image
[03:44] Let me show you an example using Z image
[03:44] Let me show you an example using Z image turbo. We use this model since episode
[03:47] turbo. We use this model since episode
[03:47] turbo. We use this model since episode 1, and you have an updated note here
[03:49] 1, and you have an updated note here
[03:49] 1, and you have an updated note here with what it needs to run the workflow,
[03:51] with what it needs to run the workflow,
[03:51] with what it needs to run the workflow, even if you did not use it before.
[03:54] even if you did not use it before.
[03:54] even if you did not use it before. So, we have the normal text to image
[03:55] So, we have the normal text to image
[03:55] So, we have the normal text to image model for Z image, and then under it I
[03:58] model for Z image, and then under it I
[03:58] model for Z image, and then under it I pasted the previous workflow with Gemma
[04:00] pasted the previous workflow with Gemma
[04:00] pasted the previous workflow with Gemma 4.
[04:01] 4.
[04:01] 4. Now, you can connect either from text
[04:03] Now, you can connect either from text
[04:03] Now, you can connect either from text generate or from the show text node to
[04:05] generate or from the show text node to
[04:05] generate or from the show text node to the clip text and code node. It is
[04:07] the clip text and code node. It is
[04:07] the clip text and code node. It is usually an input that appears when you
[04:09] usually an input that appears when you
[04:09] usually an input that appears when you are close to the top left corner of that
[04:11] are close to the top left corner of that
[04:11] are close to the top left corner of that field. So, now the Z image workflow
[04:14] field. So, now the Z image workflow
[04:14] field. So, now the Z image workflow takes the prompt that is generated with
[04:16] takes the prompt that is generated with
[04:16] takes the prompt that is generated with Gemma 4. But, keep in mind that all
[04:18] Gemma 4. But, keep in mind that all
[04:18] Gemma 4. But, keep in mind that all models are loaded, so it needs more VRAM
[04:21] models are loaded, so it needs more VRAM
[04:21] models are loaded, so it needs more VRAM than running each one separately.
[04:23] than running each one separately.
[04:23] than running each one separately. From the resolution Pix Aroma node, you
[04:25] From the resolution Pix Aroma node, you
[04:25] From the resolution Pix Aroma node, you can select the ratio and size you want.
[04:28] can select the ratio and size you want.
[04:28] can select the ratio and size you want. And then, when you run it, it will first
[04:31] And then, when you run it, it will first
[04:31] And then, when you run it, it will first generate the prompt with Gemma 4.
[04:33] generate the prompt with Gemma 4.
[04:33] generate the prompt with Gemma 4. Then the Z image workflow uses that
[04:36] Then the Z image workflow uses that
[04:36] Then the Z image workflow uses that prompt and generates an image.
[04:38] prompt and generates an image.
[04:38] prompt and generates an image. Since it is an AI-made prompt, usually
[04:40] Since it is an AI-made prompt, usually
[04:40] Since it is an AI-made prompt, usually things look better than using simple
[04:42] things look better than using simple
[04:42] things look better than using simple prompts.
[04:43] prompts.
[04:43] prompts. By the way, for the preview node, you
[04:45] By the way, for the preview node, you
[04:45] By the way, for the preview node, you know that you can use preview or save,
[04:48] know that you can use preview or save,
[04:48] know that you can use preview or save, and some asked to decide how it is by
[04:50] and some asked to decide how it is by
[04:50] and some asked to decide how it is by default.
[04:51] default.
[04:51] default. So, in settings, if you go to Pix Aroma
[04:53] So, in settings, if you go to Pix Aroma
[04:53] So, in settings, if you go to Pix Aroma settings and look for preview save mode,
[04:56] settings and look for preview save mode,
[04:56] settings and look for preview save mode, now you can choose save or preview.
[04:59] now you can choose save or preview.
[04:59] now you can choose save or preview. The next time you add a node, it will
[05:01] The next time you add a node, it will
[05:01] The next time you add a node, it will have that value by default, and you can
[05:03] have that value by default, and you can
[05:03] have that value by default, and you can change it from the node anyway.
[05:05] change it from the node anyway.
[05:05] change it from the node anyway. So, let me try a different prompt now.
[05:07] So, let me try a different prompt now.
[05:07] So, let me try a different prompt now. Let me replace the bunny with a dog.
[05:09] Let me replace the bunny with a dog.
[05:09] Let me replace the bunny with a dog. Since I changed something in the prompt,
[05:11] Since I changed something in the prompt,
[05:11] Since I changed something in the prompt, the Gemma 4 workflow is triggered again,
[05:14] the Gemma 4 workflow is triggered again,
[05:14] the Gemma 4 workflow is triggered again, and the result is this one.
[05:15] and the result is this one.
[05:15] and the result is this one. And if I do not touch the seed or the
[05:17] And if I do not touch the seed or the
[05:17] And if I do not touch the seed or the prompt and run it again, only the Z
[05:20] prompt and run it again, only the Z
[05:20] prompt and run it again, only the Z image workflow will run with the same
[05:22] image workflow will run with the same
[05:22] image workflow will run with the same prompt. So, it is faster since it does
[05:24] prompt. So, it is faster since it does
[05:24] prompt. So, it is faster since it does not generate the prompt again.
[05:26] not generate the prompt again.
[05:26] not generate the prompt again. So, now it took around 8 seconds. And
[05:29] So, now it took around 8 seconds. And
[05:29] So, now it took around 8 seconds. And when it had to generate the prompt with
[05:31] when it had to generate the prompt with
[05:31] when it had to generate the prompt with Gemma 4 and then generate the image, it
[05:34] Gemma 4 and then generate the image, it
[05:34] Gemma 4 and then generate the image, it took 18 seconds.
[05:36] took 18 seconds.
[05:36] took 18 seconds. But, there is more that you can do with
[05:38] But, there is more that you can do with
[05:38] But, there is more that you can do with Gemma 4. Let me show you. Open workflow
[05:41] Gemma 4. Let me show you. Open workflow
[05:41] Gemma 4. Let me show you. Open workflow 2A. So, now, instead of improving a
[05:44] 2A. So, now, instead of improving a
[05:44] 2A. So, now, instead of improving a prompt, the Gemma 4 model looks at an
[05:47] prompt, the Gemma 4 model looks at an
[05:47] prompt, the Gemma 4 model looks at an image and creates a prompt based on that
[05:49] image and creates a prompt based on that
[05:50] image and creates a prompt based on that image.
[05:51] image.
[05:51] image. The workflow is similar to the previous
[05:53] The workflow is similar to the previous
[05:53] The workflow is similar to the previous one with some small differences.
[05:55] one with some small differences.
[05:55] one with some small differences. If I delete the load image node, it is
[05:58] If I delete the load image node, it is
[05:58] If I delete the load image node, it is almost like before.
[06:00] almost like before.
[06:00] almost like before. I just have one formula here with no
[06:02] I just have one formula here with no
[06:02] I just have one formula here with no extra prompt. If I delete that one also,
[06:05] extra prompt. If I delete that one also,
[06:05] extra prompt. If I delete that one also, you can see that you can put the formula
[06:07] you can see that you can put the formula
[06:07] you can see that you can put the formula here in text generate. But I like to
[06:09] here in text generate. But I like to
[06:09] here in text generate. But I like to have it bigger so I can see it quicker
[06:11] have it bigger so I can see it quicker
[06:11] have it bigger so I can see it quicker where I type and to have more control so
[06:14] where I type and to have more control so
[06:14] where I type and to have more control so I can copy and paste prompts with these
[06:16] I can copy and paste prompts with these
[06:16] I can copy and paste prompts with these new buttons that I added to the text
[06:18] new buttons that I added to the text
[06:18] new buttons that I added to the text PixRoma node. So when I connect this to
[06:21] PixRoma node. So when I connect this to
[06:21] PixRoma node. So when I connect this to text generate, it will use the formula I
[06:23] text generate, it will use the formula I
[06:23] text generate, it will use the formula I have in this node.
[06:25] have in this node.
[06:25] have in this node. Then I can add a load image node and you
[06:27] Then I can add a load image node and you
[06:27] Then I can add a load image node and you can pick any image. Then we connect it
[06:30] can pick any image. Then we connect it
[06:30] can pick any image. Then we connect it to this image input and that way it
[06:32] to this image input and that way it
[06:32] to this image input and that way it knows to look at an image.
[06:34] knows to look at an image.
[06:34] knows to look at an image. So that is the difference from the
[06:36] So that is the difference from the
[06:36] So that is the difference from the previous workflow. It looks at the image
[06:38] previous workflow. It looks at the image
[06:38] previous workflow. It looks at the image and uses a different formula. And now we
[06:41] and uses a different formula. And now we
[06:41] and uses a different formula. And now we got a prompt from that image.
[06:43] got a prompt from that image.
[06:43] got a prompt from that image. Let me show you how it looks integrated
[06:45] Let me show you how it looks integrated
[06:45] Let me show you how it looks integrated into a workflow so we can generate the
[06:47] into a workflow so we can generate the
[06:47] into a workflow so we can generate the image after we get the prompt.
[06:49] image after we get the prompt.
[06:49] image after we get the prompt. So same workflow for Gemma 4 here and
[06:53] So same workflow for Gemma 4 here and
[06:53] So same workflow for Gemma 4 here and that is connected to the Z image
[06:54] that is connected to the Z image
[06:54] that is connected to the Z image workflow.
[06:56] workflow.
[06:56] workflow. Now when I generate, I get a prompt
[06:58] Now when I generate, I get a prompt
[06:58] Now when I generate, I get a prompt based on the image.
[07:00] based on the image.
[07:00] based on the image. And the result is this image.
[07:02] And the result is this image.
[07:02] And the result is this image. How similar it is to the original
[07:03] How similar it is to the original
[07:03] How similar it is to the original depends on the prompt but also on the
[07:05] depends on the prompt but also on the
[07:05] depends on the prompt but also on the model since AI models are trained on
[07:08] model since AI models are trained on
[07:08] model since AI models are trained on different images and know different
[07:09] different images and know different
[07:09] different images and know different styles. And you can change the ratio if
[07:12] styles. And you can change the ratio if
[07:12] styles. And you can change the ratio if you want and generate again.
[07:14] you want and generate again.
[07:14] you want and generate again. Because I did not change the seed, I get
[07:16] Because I did not change the seed, I get
[07:16] Because I did not change the seed, I get the same prompt used but with different
[07:18] the same prompt used but with different
[07:18] the same prompt used but with different ratios.
[07:20] ratios.
[07:20] ratios. Another thing that we can do with this
[07:21] Another thing that we can do with this
[07:21] Another thing that we can do with this model is transcribe audio.
[07:25] model is transcribe audio.
[07:25] model is transcribe audio. So you can use this load audio node to
[07:27] So you can use this load audio node to
[07:27] So you can use this load audio node to load a woman speaking or anything else.
[07:31] load a woman speaking or anything else.
[07:31] load a woman speaking or anything else. And that is connected to the audio input
[07:33] And that is connected to the audio input
[07:33] And that is connected to the audio input of text generate.
[07:35] of text generate.
[07:35] of text generate. When I run it, I get the text that the
[07:37] When I run it, I get the text that the
[07:37] When I run it, I get the text that the voice read in the audio.
[07:39] voice read in the audio.
[07:39] voice read in the audio. If I go to upload and get another audio
[07:41] If I go to upload and get another audio
[07:41] If I go to upload and get another audio file like this one and run the workflow
[07:43] file like this one and run the workflow
[07:44] file like this one and run the workflow again, I get a new text transcription
[07:46] again, I get a new text transcription
[07:46] again, I get a new text transcription with what the man was speaking in that
[07:48] with what the man was speaking in that
[07:48] with what the man was speaking in that audio.
[07:49] audio.
[07:49] audio. So, it can be quite useful.
[07:51] So, it can be quite useful.
[07:51] So, it can be quite useful. And beside audio, it can also describe
[07:53] And beside audio, it can also describe
[07:53] And beside audio, it can also describe video files.
[07:55] video files.
[07:55] video files. Just keep in mind it can take longer for
[07:57] Just keep in mind it can take longer for
[07:57] Just keep in mind it can take longer for video since it reads the frames of the
[07:59] video since it reads the frames of the
[07:59] video since it reads the frames of the video.
[08:00] video.
[08:00] video. So, for this one, I adapted the formula
[08:02] So, for this one, I adapted the formula
[08:02] So, for this one, I adapted the formula to create a video prompt instead. We
[08:05] to create a video prompt instead. We
[08:05] to create a video prompt instead. We have this load video node, but it does
[08:07] have this load video node, but it does
[08:07] have this load video node, but it does not let us connect it directly to text
[08:09] not let us connect it directly to text
[08:09] not let us connect it directly to text generate. So, we need an extra node
[08:12] generate. So, we need an extra node
[08:12] generate. So, we need an extra node called get video components to get all
[08:14] called get video components to get all
[08:14] called get video components to get all video frames as an image batch. So, no
[08:17] video frames as an image batch. So, no
[08:17] video frames as an image batch. So, no audio.
[08:18] audio.
[08:18] audio. And that node is connected to the video
[08:20] And that node is connected to the video
[08:20] And that node is connected to the video input. So, if we look at the video, we
[08:23] input. So, if we look at the video, we
[08:23] input. So, if we look at the video, we have this ballerina cartoon dancing and
[08:26] have this ballerina cartoon dancing and
[08:26] have this ballerina cartoon dancing and the prompt describes that how the
[08:28] the prompt describes that how the
[08:28] the prompt describes that how the character is dressed and how it moves.
[08:31] character is dressed and how it moves.
[08:31] character is dressed and how it moves. And if I get another video and run the
[08:33] And if I get another video and run the
[08:33] And if I get another video and run the workflow again, we get another prompt
[08:35] workflow again, we get another prompt
[08:35] workflow again, we get another prompt adapted to that. So, it is nice that it
[08:37] adapted to that. So, it is nice that it
[08:37] adapted to that. So, it is nice that it can read the frames of the video.
[08:40] can read the frames of the video.
[08:40] can read the frames of the video. Sometimes you need a video description
[08:42] Sometimes you need a video description
[08:42] Sometimes you need a video description instead of a prompt to describe
[08:44] instead of a prompt to describe
[08:44] instead of a prompt to describe different frames or scenes in that
[08:45] different frames or scenes in that
[08:46] different frames or scenes in that video.
[08:47] video.
[08:47] video. In that case, you can see that with a
[08:49] In that case, you can see that with a
[08:49] In that case, you can see that with a different formula, I got the actual
[08:51] different formula, I got the actual
[08:51] different formula, I got the actual frame description and how it was moving
[08:54] frame description and how it was moving
[08:54] frame description and how it was moving in those frames.
[08:55] in those frames.
[08:55] in those frames. It did not describe each frame. I see it
[08:58] It did not describe each frame. I see it
[08:58] It did not describe each frame. I see it got four frames. So, maybe the formula
[09:01] got four frames. So, maybe the formula
[09:01] got four frames. So, maybe the formula can be improved or it took only the
[09:03] can be improved or it took only the
[09:03] can be improved or it took only the essential parts. I am not sure. And that
[09:06] essential parts. I am not sure. And that
[09:06] essential parts. I am not sure. And that is pretty much the Gemma model and what
[09:08] is pretty much the Gemma model and what
[09:08] is pretty much the Gemma model and what it can do. Now, it is time for some new
[09:10] it can do. Now, it is time for some new
[09:10] it can do. Now, it is time for some new nodes that I think you will like.
[09:12] nodes that I think you will like.
[09:12] nodes that I think you will like. The first one is a switch node that I
[09:14] The first one is a switch node that I
[09:14] The first one is a switch node that I searched for a long time and I had to
[09:16] searched for a long time and I had to
[09:16] searched for a long time and I had to build it myself. Something easy to use
[09:18] build it myself. Something easy to use
[09:18] build it myself. Something easy to use and that looks like an actual switch
[09:20] and that looks like an actual switch
[09:20] and that looks like an actual switch panel.
[09:21] panel.
[09:21] panel. A switch lets you route one or several
[09:23] A switch lets you route one or several
[09:23] A switch lets you route one or several inputs to a single output and it can be
[09:26] inputs to a single output and it can be
[09:26] inputs to a single output and it can be any type and it will output the same
[09:28] any type and it will output the same
[09:28] any type and it will output the same format as the input for the switch that
[09:30] format as the input for the switch that
[09:30] format as the input for the switch that is on and only one switch can be on at
[09:32] is on and only one switch can be on at
[09:32] is on and only one switch can be on at once.
[09:33] once.
[09:33] once. To add a switch, you just search for
[09:35] To add a switch, you just search for
[09:35] To add a switch, you just search for switch Pix-A-Roma and the first time you
[09:38] switch Pix-A-Roma and the first time you
[09:38] switch Pix-A-Roma and the first time you add it, it has one input and you can add
[09:40] add it, it has one input and you can add
[09:40] add it, it has one input and you can add more up to 32 inputs in total.
[09:44] more up to 32 inputs in total.
[09:44] more up to 32 inputs in total. So, when I run it, in this case, I get
[09:46] So, when I run it, in this case, I get
[09:46] So, when I run it, in this case, I get the first text because the first switch
[09:48] the first text because the first switch
[09:48] the first text because the first switch was on. If I enable the second one and
[09:51] was on. If I enable the second one and
[09:51] was on. If I enable the second one and run it, I get the second text.
[09:53] run it, I get the second text.
[09:53] run it, I get the second text. So, if I make a duplicate of this node
[09:55] So, if I make a duplicate of this node
[09:55] So, if I make a duplicate of this node and add a third example, you can see it
[09:57] and add a third example, you can see it
[09:57] and add a third example, you can see it lets me connect it there and it prepares
[09:59] lets me connect it there and it prepares
[09:59] lets me connect it there and it prepares another empty one for the next input.
[10:02] another empty one for the next input.
[10:02] another empty one for the next input. And also, it reads the type of input it
[10:04] And also, it reads the type of input it
[10:04] And also, it reads the type of input it got, in this case, a string, and puts
[10:07] got, in this case, a string, and puts
[10:07] got, in this case, a string, and puts that string label.
[10:08] that string label.
[10:08] that string label. Many other nodes let you add
[10:10] Many other nodes let you add
[10:10] Many other nodes let you add connections, but you did not know what
[10:11] connections, but you did not know what
[10:12] connections, but you did not know what that connection was and had to follow
[10:13] that connection was and had to follow
[10:13] that connection was and had to follow the cables. But now, I can rename those
[10:16] the cables. But now, I can rename those
[10:16] the cables. But now, I can rename those labels so I know what cables came from
[10:18] labels so I know what cables came from
[10:18] labels so I know what cables came from what, so it is easier to work with.
[10:20] what, so it is easier to work with.
[10:20] what, so it is easier to work with. So, remember, only one switch can be on
[10:23] So, remember, only one switch can be on
[10:23] So, remember, only one switch can be on at one time.
[10:24] at one time.
[10:24] at one time. Here is another example for images. If
[10:27] Here is another example for images. If
[10:27] Here is another example for images. If the first image is on, I get the first
[10:29] the first image is on, I get the first
[10:29] the first image is on, I get the first image. And if I enable the second one, I
[10:32] image. And if I enable the second one, I
[10:32] image. And if I enable the second one, I get the other one. So, it works with any
[10:34] get the other one. So, it works with any
[10:34] get the other one. So, it works with any type. Maybe you need for a workflow to
[10:37] type. Maybe you need for a workflow to
[10:37] type. Maybe you need for a workflow to switch between two or more models, so
[10:40] switch between two or more models, so
[10:40] switch between two or more models, so you can enable only the one you want to
[10:42] you can enable only the one you want to
[10:42] you can enable only the one you want to use.
[10:43] use.
[10:43] use. Now, let me show you some useful nodes
[10:45] Now, let me show you some useful nodes
[10:45] Now, let me show you some useful nodes that work with prompts. This prompt
[10:47] that work with prompts. This prompt
[10:47] that work with prompts. This prompt stack acts like a text concatenate node.
[10:50] stack acts like a text concatenate node.
[10:50] stack acts like a text concatenate node. It joins pieces of text together to get
[10:52] It joins pieces of text together to get
[10:52] It joins pieces of text together to get one long text.
[10:54] one long text.
[10:54] one long text. But the advantage is that you can add
[10:56] But the advantage is that you can add
[10:56] But the advantage is that you can add multiple fields and enable and disable
[10:58] multiple fields and enable and disable
[10:58] multiple fields and enable and disable them how you want, so you have more
[11:00] them how you want, so you have more
[11:00] them how you want, so you have more control. So, if I have these three texts
[11:02] control. So, if I have these three texts
[11:03] control. So, if I have these three texts on, I get a prompt that has those texts
[11:05] on, I get a prompt that has those texts
[11:05] on, I get a prompt that has those texts in order.
[11:06] in order.
[11:06] in order. And you can drag from those dots and
[11:07] And you can drag from those dots and
[11:07] And you can drag from those dots and move them up, so you can change the
[11:09] move them up, so you can change the
[11:09] move them up, so you can change the order.
[11:11] order.
[11:11] order. So, I can add another row here to have
[11:13] So, I can add another row here to have
[11:14] So, I can add another row here to have extra things added to that prompt and
[11:16] extra things added to that prompt and
[11:16] extra things added to that prompt and now that is added at the end. And you
[11:18] now that is added at the end. And you
[11:18] now that is added at the end. And you can clear all the text so you can add
[11:20] can clear all the text so you can add
[11:20] can clear all the text so you can add new prompts.
[11:22] new prompts.
[11:22] new prompts. But it keeps the label and which prompts
[11:24] But it keeps the label and which prompts
[11:24] But it keeps the label and which prompts were on and off. So, I can add new
[11:26] were on and off. So, I can add new
[11:26] were on and off. So, I can add new prompts there and you can stay organized
[11:28] prompts there and you can stay organized
[11:28] prompts there and you can stay organized once you have the prompts that you use
[11:30] once you have the prompts that you use
[11:30] once you have the prompts that you use most often and you just enable and
[11:32] most often and you just enable and
[11:32] most often and you just enable and disable them for different combinations.
[11:35] disable them for different combinations.
[11:35] disable them for different combinations. And if you go to settings, and then to
[11:38] And if you go to settings, and then to
[11:38] And if you go to settings, and then to Pixel Aroma, that node uses a comma and
[11:41] Pixel Aroma, that node uses a comma and
[11:41] Pixel Aroma, that node uses a comma and a space when it joins the text. And you
[11:43] a space when it joins the text. And you
[11:43] a space when it joins the text. And you can change it to a different separator
[11:45] can change it to a different separator
[11:45] can change it to a different separator if you want. Even if I add an extra
[11:47] if you want. Even if I add an extra
[11:47] if you want. Even if I add an extra comma here and run it again, it knows
[11:49] comma here and run it again, it knows
[11:49] comma here and run it again, it knows not to add two commas there, and only
[11:52] not to add two commas there, and only
[11:52] not to add two commas there, and only puts one. So, I think it does a good job
[11:54] puts one. So, I think it does a good job
[11:54] puts one. So, I think it does a good job at joining text. Let me try it in an
[11:56] at joining text. Let me try it in an
[11:56] at joining text. Let me try it in an actual example in a Z image workflow.
[11:59] actual example in a Z image workflow.
[11:59] actual example in a Z image workflow. So, it is easy to connect to the clip
[12:01] So, it is easy to connect to the clip
[12:01] So, it is easy to connect to the clip text encode node, so it picks that
[12:03] text encode node, so it picks that
[12:03] text encode node, so it picks that prompt. We got this image generated with
[12:05] prompt. We got this image generated with
[12:06] prompt. We got this image generated with it. And if I change the bunny to a cat
[12:08] it. And if I change the bunny to a cat
[12:08] it. And if I change the bunny to a cat and generate again, I get a cat image
[12:10] and generate again, I get a cat image
[12:10] and generate again, I get a cat image instead.
[12:11] instead.
[12:11] instead. If I turn off the one I labeled
[12:13] If I turn off the one I labeled
[12:13] If I turn off the one I labeled environment, now I get only that short
[12:15] environment, now I get only that short
[12:15] environment, now I get only that short prompt without environment details. And
[12:18] prompt without environment details. And
[12:18] prompt without environment details. And you can change the labels to make sense
[12:20] you can change the labels to make sense
[12:20] you can change the labels to make sense to you, so you stay organized. But so
[12:22] to you, so you stay organized. But so
[12:23] to you, so you stay organized. But so far, we only ran one prompt, either
[12:25] far, we only ran one prompt, either
[12:25] far, we only ran one prompt, either alone or made from small pieces
[12:27] alone or made from small pieces
[12:27] alone or made from small pieces combined. But what if you want to run
[12:29] combined. But what if you want to run
[12:29] combined. But what if you want to run multiple prompts?
[12:31] multiple prompts?
[12:31] multiple prompts? For that case, I have this node called
[12:33] For that case, I have this node called
[12:34] For that case, I have this node called prompt pack. Since it packs a bunch of
[12:36] prompt pack. Since it packs a bunch of
[12:36] prompt pack. Since it packs a bunch of prompts together and runs all of them
[12:38] prompts together and runs all of them
[12:38] prompts together and runs all of them one by one.
[12:39] one by one.
[12:39] one by one. You can see we have two options here,
[12:41] You can see we have two options here,
[12:42] You can see we have two options here, paragraph and lines. And that depends on
[12:44] paragraph and lines. And that depends on
[12:45] paragraph and lines. And that depends on how you write the prompts.
[12:46] how you write the prompts.
[12:46] how you write the prompts. So, if you use line mode, it takes one
[12:49] So, if you use line mode, it takes one
[12:49] So, if you use line mode, it takes one prompt per line, and you can see it
[12:51] prompt per line, and you can see it
[12:51] prompt per line, and you can see it reads three prompts. And paragraph mode
[12:54] reads three prompts. And paragraph mode
[12:54] reads three prompts. And paragraph mode reads only one prompt because it reads a
[12:56] reads only one prompt because it reads a
[12:56] reads only one prompt because it reads a prompt only if it is separated by a
[12:58] prompt only if it is separated by a
[12:58] prompt only if it is separated by a blank line.
[12:59] blank line.
[13:00] blank line. So, for line mode, we have the first
[13:01] So, for line mode, we have the first
[13:02] So, for line mode, we have the first line, then the second line, then the
[13:04] line, then the second line, then the
[13:04] line, then the second line, then the third one. I use this for short prompts.
[13:07] third one. I use this for short prompts.
[13:07] third one. I use this for short prompts. I just write something, press enter,
[13:10] I just write something, press enter,
[13:10] I just write something, press enter, write the next prompt, then press enter
[13:12] write the next prompt, then press enter
[13:12] write the next prompt, then press enter again.
[13:13] again.
[13:13] again. So, when I run it, it will queue all
[13:16] So, when I run it, it will queue all
[13:16] So, when I run it, it will queue all three prompts. But since it was a short
[13:18] three prompts. But since it was a short
[13:18] three prompts. But since it was a short prompt, it was hard to see. If I go here
[13:21] prompt, it was hard to see. If I go here
[13:21] prompt, it was hard to see. If I go here to active, I can use these three dots
[13:24] to active, I can use these three dots
[13:24] to active, I can use these three dots and clear the history.
[13:25] and clear the history.
[13:25] and clear the history. Now, when I run it, you can see it
[13:27] Now, when I run it, you can see it
[13:27] Now, when I run it, you can see it created three jobs there. So, it runs
[13:29] created three jobs there. So, it runs
[13:29] created three jobs there. So, it runs the workflow once for each prompt. And
[13:32] the workflow once for each prompt. And
[13:32] the workflow once for each prompt. And for paragraph mode, since it only saw
[13:35] for paragraph mode, since it only saw
[13:35] for paragraph mode, since it only saw one prompt there, it ran it only once.
[13:38] one prompt there, it ran it only once.
[13:38] one prompt there, it ran it only once. But, if I add more prompts there, it
[13:40] But, if I add more prompts there, it
[13:40] But, if I add more prompts there, it will run for the number of prompts.
[13:42] will run for the number of prompts.
[13:42] will run for the number of prompts. So, I will clear it again and show you a
[13:44] So, I will clear it again and show you a
[13:44] So, I will clear it again and show you a practical example using the Z image
[13:47] practical example using the Z image
[13:47] practical example using the Z image workflow.
[13:48] workflow.
[13:48] workflow. Starting with line, we have three short
[13:50] Starting with line, we have three short
[13:50] Starting with line, we have three short prompts here, each on its own line.
[13:53] prompts here, each on its own line.
[13:53] prompts here, each on its own line. I run the workflow and it creates three
[13:55] I run the workflow and it creates three
[13:55] I run the workflow and it creates three jobs because it saw three prompts. It
[13:58] jobs because it saw three prompts. It
[13:58] jobs because it saw three prompts. It also shows here how many are left. So,
[14:01] also shows here how many are left. So,
[14:01] also shows here how many are left. So, after finishing the first one, it shows
[14:03] after finishing the first one, it shows
[14:03] after finishing the first one, it shows two left. You can cancel any time each
[14:06] two left. You can cancel any time each
[14:06] two left. You can cancel any time each job from here.
[14:10] Or you can cancel all if you want using
[14:13] Or you can cancel all if you want using
[14:13] Or you can cancel all if you want using this cancel all running jobs button.
[14:15] this cancel all running jobs button.
[14:16] this cancel all running jobs button. So, that is pretty much for line mode.
[14:18] So, that is pretty much for line mode.
[14:18] So, that is pretty much for line mode. One prompt per line and it runs all
[14:21] One prompt per line and it runs all
[14:21] One prompt per line and it runs all prompts once.
[14:22] prompts once.
[14:22] prompts once. And now, let me show you a paragraph
[14:24] And now, let me show you a paragraph
[14:24] And now, let me show you a paragraph example. Since many times when I use
[14:26] example. Since many times when I use
[14:26] example. Since many times when I use chat GPT, I get this type of prompt that
[14:29] chat GPT, I get this type of prompt that
[14:29] chat GPT, I get this type of prompt that has a blank line between the prompts.
[14:32] has a blank line between the prompts.
[14:32] has a blank line between the prompts. You can see this blank line between them
[14:34] You can see this blank line between them
[14:34] You can see this blank line between them and that is how it knows when the next
[14:36] and that is how it knows when the next
[14:36] and that is how it knows when the next prompt starts. So, if I type something
[14:39] prompt starts. So, if I type something
[14:39] prompt starts. So, if I type something here, it is still three prompts. If I
[14:42] here, it is still three prompts. If I
[14:42] here, it is still three prompts. If I press enter and type more, it is still
[14:44] press enter and type more, it is still
[14:44] press enter and type more, it is still the same number of prompts.
[14:46] the same number of prompts.
[14:46] the same number of prompts. If I press enter twice to get that
[14:48] If I press enter twice to get that
[14:48] If I press enter twice to get that space, now I have the fourth prompt as
[14:51] space, now I have the fourth prompt as
[14:51] space, now I have the fourth prompt as you can see here. ASD has his name all
[14:54] you can see here. ASD has his name all
[14:54] you can see here. ASD has his name all over the place. So, yeah, it can be your
[14:56] over the place. So, yeah, it can be your
[14:56] over the place. So, yeah, it can be your username ASD.
[14:58] username ASD.
[14:58] username ASD. >> [laughter]
[14:59] >> [laughter]
[14:59] >> [laughter] >> Let me delete that extra text so I have
[15:01] >> Let me delete that extra text so I have
[15:01] >> Let me delete that extra text so I have only three prompts. And I run the
[15:03] only three prompts. And I run the
[15:03] only three prompts. And I run the workflow now and I get the bunny first,
[15:06] workflow now and I get the bunny first,
[15:06] workflow now and I get the bunny first, then the second prompt for the panda,
[15:08] then the second prompt for the panda,
[15:08] then the second prompt for the panda, and the third prompt for the cat.
[15:11] and the third prompt for the cat.
[15:11] and the third prompt for the cat. Before I created this node, I always had
[15:13] Before I created this node, I always had
[15:13] Before I created this node, I always had to put the number of runs manually, but
[15:15] to put the number of runs manually, but
[15:15] to put the number of runs manually, but now it makes my life easier.
[15:18] now it makes my life easier.
[15:18] now it makes my life easier. For the next node, I wanted to have the
[15:20] For the next node, I wanted to have the
[15:20] For the next node, I wanted to have the option to add multiple prompts in one
[15:22] option to add multiple prompts in one
[15:22] option to add multiple prompts in one node, but to pick which prompt goes
[15:24] node, but to pick which prompt goes
[15:24] node, but to pick which prompt goes where. So, I can pick multiple prompts
[15:26] where. So, I can pick multiple prompts
[15:26] where. So, I can pick multiple prompts at once to go in different places in the
[15:28] at once to go in different places in the
[15:28] at once to go in different places in the workflow.
[15:29] workflow.
[15:29] workflow. The node is called prompt multi, and
[15:32] The node is called prompt multi, and
[15:32] The node is called prompt multi, and this button does different things, since
[15:34] this button does different things, since
[15:34] this button does different things, since both work with multiple prompts, but in
[15:36] both work with multiple prompts, but in
[15:36] both work with multiple prompts, but in different ways.
[15:37] different ways.
[15:37] different ways. So, pay attention.
[15:39] So, pay attention.
[15:39] So, pay attention. We have three different prompts here.
[15:41] We have three different prompts here.
[15:41] We have three different prompts here. Until now, we could only output one at a
[15:44] Until now, we could only output one at a
[15:44] Until now, we could only output one at a time or one after another.
[15:46] time or one after another.
[15:46] time or one after another. But with the list, we can output all the
[15:48] But with the list, we can output all the
[15:48] But with the list, we can output all the prompts as a list and use this node
[15:51] prompts as a list and use this node
[15:51] prompts as a list and use this node called prompt from list.
[15:53] called prompt from list.
[15:53] called prompt from list. But it is important to connect to the
[15:54] But it is important to connect to the
[15:54] But it is important to connect to the prompts output, since that outputs the
[15:57] prompts output, since that outputs the
[15:57] prompts output, since that outputs the prompts.
[15:58] prompts.
[15:58] prompts. You can see a little help on mouseover
[16:00] You can see a little help on mouseover
[16:00] You can see a little help on mouseover for the buttons. That tells you,
[16:02] for the buttons. That tells you,
[16:02] for the buttons. That tells you, depending on the buttons you have, where
[16:04] depending on the buttons you have, where
[16:04] depending on the buttons you have, where to connect. So, for list prompts,
[16:07] to connect. So, for list prompts,
[16:07] to connect. So, for list prompts, you connect to prompts.
[16:09] you connect to prompts.
[16:09] you connect to prompts. For Q text, you connect to text.
[16:12] For Q text, you connect to text.
[16:12] For Q text, you connect to text. So, for the list prompts option, we have
[16:14] So, for the list prompts option, we have
[16:15] So, for the list prompts option, we have an index here from that list, where we
[16:17] an index here from that list, where we
[16:17] an index here from that list, where we choose which prompt we want.
[16:19] choose which prompt we want.
[16:19] choose which prompt we want. So, you can select from the entire list
[16:21] So, you can select from the entire list
[16:21] So, you can select from the entire list the one you want.
[16:23] the one you want.
[16:23] the one you want. For example, the cute bunny is the first
[16:25] For example, the cute bunny is the first
[16:25] For example, the cute bunny is the first prompt, so it has index one. If I select
[16:28] prompt, so it has index one. If I select
[16:28] prompt, so it has index one. If I select index two and run the workflow, I get
[16:31] index two and run the workflow, I get
[16:31] index two and run the workflow, I get the second prompt from the list. You see
[16:33] the second prompt from the list. You see
[16:33] the second prompt from the list. You see the dog in the forest now is output.
[16:35] the dog in the forest now is output.
[16:35] the dog in the forest now is output. That way, you can get the right prompt
[16:37] That way, you can get the right prompt
[16:37] That way, you can get the right prompt where you want in the workflow. Let me
[16:39] where you want in the workflow. Let me
[16:40] where you want in the workflow. Let me show you a use case, even though many of
[16:42] show you a use case, even though many of
[16:42] show you a use case, even though many of you will probably use it in video
[16:43] you will probably use it in video
[16:43] you will probably use it in video workflows with multiple scenes.
[16:46] workflows with multiple scenes.
[16:46] workflows with multiple scenes. In this case, I want to show you an
[16:47] In this case, I want to show you an
[16:47] In this case, I want to show you an example of multi-editing using flux
[16:49] example of multi-editing using flux
[16:49] example of multi-editing using flux client. So, I use two prompts, one to
[16:52] client. So, I use two prompts, one to
[16:52] client. So, I use two prompts, one to replace the bunny with a panda, and one
[16:54] replace the bunny with a panda, and one
[16:54] replace the bunny with a panda, and one to replace the background with a bamboo
[16:56] to replace the background with a bamboo
[16:56] to replace the background with a bamboo forest.
[16:57] forest.
[16:57] forest. So, I can get the first prompt and the
[16:59] So, I can get the first prompt and the
[16:59] So, I can get the first prompt and the second prompt separately. The first
[17:01] second prompt separately. The first
[17:01] second prompt separately. The first prompt is connected to the first clip
[17:03] prompt is connected to the first clip
[17:03] prompt is connected to the first clip text encode prompt, and the second
[17:05] text encode prompt, and the second
[17:05] text encode prompt, and the second prompt is connected to the second clip
[17:07] prompt is connected to the second clip
[17:07] prompt is connected to the second clip text encode prompt.
[17:09] text encode prompt.
[17:09] text encode prompt. So, let's see it in action. The first
[17:12] So, let's see it in action. The first
[17:12] So, let's see it in action. The first prompt is used, and the bunny is
[17:14] prompt is used, and the bunny is
[17:14] prompt is used, and the bunny is replaced with a panda. Then, for the
[17:16] replaced with a panda. Then, for the
[17:16] replaced with a panda. Then, for the second one, we get the background
[17:18] second one, we get the background
[17:18] second one, we get the background replaced.
[17:20] replaced.
[17:20] replaced. So, we got the bunny replaced with a
[17:21] So, we got the bunny replaced with a
[17:21] So, we got the bunny replaced with a panda, and it keeps going like that. You
[17:24] panda, and it keeps going like that. You
[17:24] panda, and it keeps going like that. You could use one prompt to replace the
[17:26] could use one prompt to replace the
[17:26] could use one prompt to replace the background and the panda at once, but
[17:29] background and the panda at once, but
[17:29] background and the panda at once, but sometimes when you have multiple edits
[17:31] sometimes when you have multiple edits
[17:31] sometimes when you have multiple edits at once, it does not do it right every
[17:33] at once, it does not do it right every
[17:33] at once, it does not do it right every time. Doing it in steps can give better
[17:36] time. Doing it in steps can give better
[17:36] time. Doing it in steps can give better results.
[17:37] results.
[17:37] results. You can also use different pose prompts
[17:39] You can also use different pose prompts
[17:39] You can also use different pose prompts to build a data set, describe each scene
[17:42] to build a data set, describe each scene
[17:42] to build a data set, describe each scene in a video, or all kinds of stuff.
[17:45] in a video, or all kinds of stuff.
[17:45] in a video, or all kinds of stuff. One thing to consider is that if you add
[17:47] One thing to consider is that if you add
[17:47] One thing to consider is that if you add another prompt, let's say I want the
[17:49] another prompt, let's say I want the
[17:49] another prompt, let's say I want the option for a new scene, and I turn off
[17:51] option for a new scene, and I turn off
[17:52] option for a new scene, and I turn off the second prompt, it will take this one
[17:54] the second prompt, it will take this one
[17:54] the second prompt, it will take this one as the first prompt and this one as the
[17:56] as the first prompt and this one as the
[17:56] as the first prompt and this one as the second prompt, since it creates a list
[17:58] second prompt, since it creates a list
[17:58] second prompt, since it creates a list with the prompts that are active.
[18:01] with the prompts that are active.
[18:01] with the prompts that are active. Since there are only two, the index for
[18:03] Since there are only two, the index for
[18:03] Since there are only two, the index for this one will be two.
[18:05] this one will be two.
[18:05] this one will be two. You can put a label if you want to
[18:06] You can put a label if you want to
[18:06] You can put a label if you want to remember.
[18:07] remember.
[18:08] remember. So, now, with the same workflow, I can
[18:10] So, now, with the same workflow, I can
[18:10] So, now, with the same workflow, I can run it again.
[18:12] run it again.
[18:12] run it again. We get the bunny replaced with the
[18:13] We get the bunny replaced with the
[18:14] We get the bunny replaced with the panda, then the panda gets the new
[18:16] panda, then the panda gets the new
[18:16] panda, then the panda gets the new background we asked for.
[18:18] background we asked for.
[18:18] background we asked for. So, it is more of an easy way to have
[18:20] So, it is more of an easy way to have
[18:20] So, it is more of an easy way to have all prompts organized in one place and
[18:22] all prompts organized in one place and
[18:22] all prompts organized in one place and switch quickly, instead of just copying
[18:24] switch quickly, instead of just copying
[18:24] switch quickly, instead of just copying and pasting prompts when you test. And
[18:27] and pasting prompts when you test. And
[18:27] and pasting prompts when you test. And let me also show you the Q text option,
[18:29] let me also show you the Q text option,
[18:29] let me also show you the Q text option, since that one works differently.
[18:31] since that one works differently.
[18:31] since that one works differently. So, instead of lists, I am on Q text.
[18:35] So, instead of lists, I am on Q text.
[18:35] So, instead of lists, I am on Q text. You can see I did not use the prompts
[18:37] You can see I did not use the prompts
[18:37] You can see I did not use the prompts output, but the text output instead, and
[18:40] output, but the text output instead, and
[18:40] output, but the text output instead, and we get a single prompt. This is similar
[18:43] we get a single prompt. This is similar
[18:43] we get a single prompt. This is similar to the prompt pack, but instead of
[18:45] to the prompt pack, but instead of
[18:45] to the prompt pack, but instead of having all the prompts in one field that
[18:47] having all the prompts in one field that
[18:47] having all the prompts in one field that you have to edit, cut, and paste if you
[18:49] you have to edit, cut, and paste if you
[18:49] you have to edit, cut, and paste if you want different prompts, with this Q text
[18:52] want different prompts, with this Q text
[18:52] want different prompts, with this Q text option,
[18:53] option,
[18:53] option, each prompt sits in its own field.
[18:56] each prompt sits in its own field.
[18:56] each prompt sits in its own field. So, I have a bunny, a dog, and a cat.
[19:00] So, I have a bunny, a dog, and a cat.
[19:00] So, I have a bunny, a dog, and a cat. Now, when I run it, it will queue all
[19:02] Now, when I run it, it will queue all
[19:02] Now, when I run it, it will queue all three prompts.
[19:03] three prompts.
[19:03] three prompts. First, it will generate the bunny, then
[19:05] First, it will generate the bunny, then
[19:05] First, it will generate the bunny, then it will generate the dog, and the last
[19:07] it will generate the dog, and the last
[19:07] it will generate the dog, and the last one is the black cat.
[19:09] one is the black cat.
[19:09] one is the black cat. And if you want a a order, you can just
[19:11] And if you want a a order, you can just
[19:11] And if you want a a order, you can just move them in the order you want from
[19:12] move them in the order you want from
[19:12] move them in the order you want from those dots. You can turn prompts off and
[19:15] those dots. You can turn prompts off and
[19:15] those dots. You can turn prompts off and add new prompts. So, I can add a unicorn
[19:17] add new prompts. So, I can add a unicorn
[19:18] add new prompts. So, I can add a unicorn here.
[19:19] here.
[19:19] here. When I run it, I get the dog, then the
[19:21] When I run it, I get the dog, then the
[19:21] When I run it, I get the dog, then the cat, then the unicorn. So, I hope you
[19:24] cat, then the unicorn. So, I hope you
[19:24] cat, then the unicorn. So, I hope you find this useful.
[19:25] find this useful.
[19:25] find this useful. Let's read now to another node that I
[19:27] Let's read now to another node that I
[19:27] Let's read now to another node that I like to use when I have a lot of images
[19:28] like to use when I have a lot of images
[19:29] like to use when I have a lot of images in the output folder and I only want the
[19:31] in the output folder and I only want the
[19:31] in the output folder and I only want the prompt from it, not the entire workflow.
[19:34] prompt from it, not the entire workflow.
[19:34] prompt from it, not the entire workflow. So, I made this node that reads the
[19:35] So, I made this node that reads the
[19:35] So, I made this node that reads the prompt from an image. I tried to cover
[19:38] prompt from an image. I tried to cover
[19:38] prompt from an image. I tried to cover as many paths as possible since
[19:40] as many paths as possible since
[19:40] as many paths as possible since workflows can be complex. It is not
[19:42] workflows can be complex. It is not
[19:42] workflows can be complex. It is not always simple like in the text encoders.
[19:45] always simple like in the text encoders.
[19:45] always simple like in the text encoders. Sometimes it goes to switches or the
[19:48] Sometimes it goes to switches or the
[19:48] Sometimes it goes to switches or the prompt comes from different sources.
[19:50] prompt comes from different sources.
[19:50] prompt comes from different sources. So, it knows the most popular workflows
[19:52] So, it knows the most popular workflows
[19:52] So, it knows the most popular workflows where the prompt lives, but there might
[19:54] where the prompt lives, but there might
[19:54] where the prompt lives, but there might still be cases for certain custom nodes
[19:57] still be cases for certain custom nodes
[19:57] still be cases for certain custom nodes where it does not know how to find the
[19:58] where it does not know how to find the
[19:58] where it does not know how to find the prompt.
[19:59] prompt.
[19:59] prompt. So, now
[20:01] So, now
[20:01] So, now from the output folder,
[20:02] from the output folder,
[20:02] from the output folder, I can just drag any image I generated
[20:05] I can just drag any image I generated
[20:05] I can just drag any image I generated with ComfyUI over this node and it will
[20:07] with ComfyUI over this node and it will
[20:07] with ComfyUI over this node and it will show the prompt even if the node is not
[20:10] show the prompt even if the node is not
[20:10] show the prompt even if the node is not connected to anything and you do not
[20:12] connected to anything and you do not
[20:12] connected to anything and you do not want to output the prompt as text.
[20:14] want to output the prompt as text.
[20:14] want to output the prompt as text. And when you run the workflow, that
[20:16] And when you run the workflow, that
[20:16] And when you run the workflow, that prompt is output so you can connect it
[20:19] prompt is output so you can connect it
[20:19] prompt is output so you can connect it to your workflow to generate new images.
[20:22] to your workflow to generate new images.
[20:22] to your workflow to generate new images. You can also use this button to copy the
[20:24] You can also use this button to copy the
[20:24] You can also use this button to copy the text and just paste it into your
[20:25] text and just paste it into your
[20:26] text and just paste it into your workflow if you want something fast.
[20:28] workflow if you want something fast.
[20:28] workflow if you want something fast. Now, this drop-down and selection only
[20:31] Now, this drop-down and selection only
[20:31] Now, this drop-down and selection only show the input folder content for now,
[20:33] show the input folder content for now,
[20:33] show the input folder content for now, but I will see in the future if I can
[20:34] but I will see in the future if I can
[20:35] but I will see in the future if I can adapt it to show the output folder, too.
[20:37] adapt it to show the output folder, too.
[20:37] adapt it to show the output folder, too. But, you can always drag your image that
[20:39] But, you can always drag your image that
[20:39] But, you can always drag your image that is faster.
[20:41] is faster.
[20:41] is faster. Or, you can use upload image.
[20:43] Or, you can use upload image.
[20:43] Or, you can use upload image. Navigate to the output folder
[20:46] Navigate to the output folder
[20:46] Navigate to the output folder and pick the image from there.
[20:48] and pick the image from there.
[20:48] and pick the image from there. So, the next time you upload, it opens
[20:52] So, the next time you upload, it opens
[20:52] So, the next time you upload, it opens from that output folder where you left
[20:54] from that output folder where you left
[20:54] from that output folder where you left off.
[20:55] off.
[20:55] off. You can see this picked both prompts.
[20:57] You can see this picked both prompts.
[20:57] You can see this picked both prompts. Since we used that prompt to edit the
[20:59] Since we used that prompt to edit the
[20:59] Since we used that prompt to edit the bunny into a panda and then to change
[21:01] bunny into a panda and then to change
[21:01] bunny into a panda and then to change the background, so it had two prompts
[21:03] the background, so it had two prompts
[21:03] the background, so it had two prompts used in the workflow.
[21:05] used in the workflow.
[21:05] used in the workflow. And I made one more node that works with
[21:07] And I made one more node that works with
[21:07] And I made one more node that works with text for cases when you want to overlay
[21:10] text for cases when you want to overlay
[21:10] text for cases when you want to overlay text over an image. The node is called
[21:12] text over an image. The node is called
[21:12] text over an image. The node is called text overlay and it was quite difficult
[21:15] text overlay and it was quite difficult
[21:15] text overlay and it was quite difficult to get right.
[21:16] to get right.
[21:16] to get right. I wanted to do something more complex,
[21:18] I wanted to do something more complex,
[21:19] I wanted to do something more complex, but I got a lot of bugs. So for now,
[21:21] but I got a lot of bugs. So for now,
[21:21] but I got a lot of bugs. So for now, this version does some basic text
[21:23] this version does some basic text
[21:23] this version does some basic text overlay.
[21:25] overlay.
[21:25] overlay. If I run the workflow, you can see it
[21:27] If I run the workflow, you can see it
[21:27] If I run the workflow, you can see it added some text here.
[21:29] added some text here.
[21:29] added some text here. That text was set in this field.
[21:31] That text was set in this field.
[21:31] That text was set in this field. So I can edit it with something else and
[21:33] So I can edit it with something else and
[21:33] So I can edit it with something else and then run it. And you have settings in
[21:35] then run it. And you have settings in
[21:35] then run it. And you have settings in the node for coordinates and how it
[21:38] the node for coordinates and how it
[21:38] the node for coordinates and how it looks.
[21:39] looks.
[21:39] looks. I can use these align buttons to align
[21:41] I can use these align buttons to align
[21:41] I can use these align buttons to align it to the bottom and then align it to
[21:43] it to the bottom and then align it to
[21:43] it to the bottom and then align it to the right side. So now, when I run it,
[21:46] the right side. So now, when I run it,
[21:46] the right side. So now, when I run it, it is in that bottom right corner.
[21:48] it is in that bottom right corner.
[21:48] it is in that bottom right corner. But if you have a different image ratio,
[21:51] But if you have a different image ratio,
[21:51] But if you have a different image ratio, you have to adjust the coordinates to
[21:52] you have to adjust the coordinates to
[21:52] you have to adjust the coordinates to fit that ratio.
[21:54] fit that ratio.
[21:54] fit that ratio. You can also open it in the editor and
[21:56] You can also open it in the editor and
[21:56] You can also open it in the editor and just place it where you want, then save
[21:58] just place it where you want, then save
[21:58] just place it where you want, then save it. And now, when I run it, I get the
[22:01] it. And now, when I run it, I get the
[22:01] it. And now, when I run it, I get the text in that position.
[22:02] text in that position.
[22:03] text in that position. I had to include a few Google fonts so
[22:05] I had to include a few Google fonts so
[22:05] I had to include a few Google fonts so you have some variety and so you can see
[22:06] you have some variety and so you can see
[22:06] you have some variety and so you can see the fonts no matter if you have them
[22:08] the fonts no matter if you have them
[22:08] the fonts no matter if you have them installed or not since they come with
[22:10] installed or not since they come with
[22:10] installed or not since they come with the node.
[22:11] the node.
[22:11] the node. These two align buttons are useful when
[22:13] These two align buttons are useful when
[22:13] These two align buttons are useful when you have multiple lines of text. Like if
[22:15] you have multiple lines of text. Like if
[22:15] you have multiple lines of text. Like if I add another two lines and run it, you
[22:17] I add another two lines and run it, you
[22:17] I add another two lines and run it, you can see by default it is centered.
[22:20] can see by default it is centered.
[22:20] can see by default it is centered. If I move it to the left and run it, now
[22:22] If I move it to the left and run it, now
[22:22] If I move it to the left and run it, now the lines are aligned to the left. If I
[22:24] the lines are aligned to the left. If I
[22:24] the lines are aligned to the left. If I align all to the right and run it, I get
[22:26] align all to the right and run it, I get
[22:27] align all to the right and run it, I get this result. And if you have the text in
[22:29] this result. And if you have the text in
[22:29] this result. And if you have the text in a text node or something else, you can
[22:31] a text node or something else, you can
[22:31] a text node or something else, you can connect it here to the text input and it
[22:34] connect it here to the text input and it
[22:34] connect it here to the text input and it will replace that text field. Let's see
[22:36] will replace that text field. Let's see
[22:36] will replace that text field. Let's see how it looks in a real workflow example,
[22:39] how it looks in a real workflow example,
[22:39] how it looks in a real workflow example, like in a Z image text to image
[22:40] like in a Z image text to image
[22:40] like in a Z image text to image workflow.
[22:43] workflow.
[22:43] workflow. So where you have an image output, you
[22:45] So where you have an image output, you
[22:45] So where you have an image output, you can connect it. It can be from VAE
[22:47] can connect it. It can be from VAE
[22:47] can connect it. It can be from VAE decode or you can connect it here after
[22:49] decode or you can connect it here after
[22:49] decode or you can connect it here after the preview image node.
[22:51] the preview image node.
[22:51] the preview image node. So now you can see I cannot open the
[22:53] So now you can see I cannot open the
[22:53] So now you can see I cannot open the editor since the node cannot see any
[22:56] editor since the node cannot see any
[22:56] editor since the node cannot see any connected image because I did not run
[22:57] connected image because I did not run
[22:57] connected image because I did not run the workflow yet. But I still can change
[23:00] the workflow yet. But I still can change
[23:00] the workflow yet. But I still can change settings here if I want. But, let's run
[23:02] settings here if I want. But, let's run
[23:03] settings here if I want. But, let's run the workflow first. I got this result,
[23:06] the workflow first. I got this result,
[23:06] the workflow first. I got this result, and now I can open the editor,
[23:08] and now I can open the editor,
[23:08] and now I can open the editor, change the background if I want, place
[23:10] change the background if I want, place
[23:10] change the background if I want, place it in a different position, save it, and
[23:13] it in a different position, save it, and
[23:13] it in a different position, save it, and now when I run the workflow, I get it in
[23:15] now when I run the workflow, I get it in
[23:15] now when I run the workflow, I get it in that position.
[23:17] that position.
[23:17] that position. And I can use the align button again,
[23:19] And I can use the align button again,
[23:19] And I can use the align button again, and for the next image, it is aligned
[23:21] and for the next image, it is aligned
[23:21] and for the next image, it is aligned where I wanted it to be.
[23:23] where I wanted it to be.
[23:23] where I wanted it to be. So, I hope it is useful for you.
[23:25] So, I hope it is useful for you.
[23:25] So, I hope it is useful for you. You can add your name, details about
[23:27] You can add your name, details about
[23:27] You can add your name, details about settings or prompts, or all kinds kinds
[23:30] settings or prompts, or all kinds kinds
[23:30] settings or prompts, or all kinds kinds of information.
[23:31] of information.
[23:31] of information. That is it for text and prompts. Let's
[23:33] That is it for text and prompts. Let's
[23:33] That is it for text and prompts. Let's move to removing the background from an
[23:35] move to removing the background from an
[23:35] move to removing the background from an image. For this, you need ComfyUI
[23:37] image. For this, you need ComfyUI
[23:38] image. For this, you need ComfyUI updated, because if you did not update
[23:40] updated, because if you did not update
[23:40] updated, because if you did not update it recently, it will not recognize the
[23:42] it recently, it will not recognize the
[23:42] it recently, it will not recognize the models.
[23:43] models.
[23:43] models. If I run the workflow, you can see I get
[23:45] If I run the workflow, you can see I get
[23:45] If I run the workflow, you can see I get an image without the background and the
[23:48] an image without the background and the
[23:48] an image without the background and the option to get the mask or inverted mask.
[23:51] option to get the mask or inverted mask.
[23:51] option to get the mask or inverted mask. The node is called remove background
[23:53] The node is called remove background
[23:53] The node is called remove background Pixema.
[23:54] Pixema.
[23:54] Pixema. It is inspired by the new ComfyUI node
[23:57] It is inspired by the new ComfyUI node
[23:57] It is inspired by the new ComfyUI node called remove background, but that one
[23:59] called remove background, but that one
[23:59] called remove background, but that one needed more nodes to get the models. For
[24:02] needed more nodes to get the models. For
[24:02] needed more nodes to get the models. For mine, I made it easier to get them from
[24:04] mine, I made it easier to get them from
[24:04] mine, I made it easier to get them from here.
[24:05] here.
[24:05] here. And for output, it only had the mask, so
[24:08] And for output, it only had the mask, so
[24:08] And for output, it only had the mask, so I had to join the mask with the image
[24:10] I had to join the mask with the image
[24:10] I had to join the mask with the image after using more nodes, and things were
[24:12] after using more nodes, and things were
[24:12] after using more nodes, and things were getting too complex. So, with my node,
[24:15] getting too complex. So, with my node,
[24:15] getting too complex. So, with my node, you can get the image without the
[24:17] you can get the image without the
[24:17] you can get the image without the background and the mask or inverted
[24:19] background and the mask or inverted
[24:19] background and the mask or inverted mask, depending on the case.
[24:21] mask, depending on the case.
[24:21] mask, depending on the case. Now, for models, it only works with
[24:23] Now, for models, it only works with
[24:23] Now, for models, it only works with three models so far.
[24:25] three models so far.
[24:25] three models so far. This is the model that comes from the
[24:26] This is the model that comes from the
[24:26] This is the model that comes from the ComfyUI team. It is pretty much good for
[24:29] ComfyUI team. It is pretty much good for
[24:29] ComfyUI team. It is pretty much good for everything, and it worked for me even on
[24:31] everything, and it worked for me even on
[24:31] everything, and it worked for me even on a 6 GB VRAM card.
[24:33] a 6 GB VRAM card.
[24:34] a 6 GB VRAM card. So, you just download the model and
[24:35] So, you just download the model and
[24:35] So, you just download the model and place it in the background removal
[24:37] place it in the background removal
[24:37] place it in the background removal folder.
[24:38] folder.
[24:38] folder. This one takes more time to remove the
[24:40] This one takes more time to remove the
[24:40] This one takes more time to remove the background, but it works internally at a
[24:42] background, but it works internally at a
[24:42] background, but it works internally at a bigger size. So, for bigger images, you
[24:45] bigger size. So, for bigger images, you
[24:45] bigger size. So, for bigger images, you get more detailed edges and better
[24:47] get more detailed edges and better
[24:47] get more detailed edges and better background removal.
[24:49] background removal.
[24:49] background removal. So, if you go to the models folder, then
[24:51] So, if you go to the models folder, then
[24:51] So, if you go to the models folder, then to background removal, this is the
[24:53] to background removal, this is the
[24:53] to background removal, this is the ComfyUI model, and I found these two
[24:55] ComfyUI model, and I found these two
[24:55] ComfyUI model, and I found these two alternatives, one high resolution and
[24:57] alternatives, one high resolution and
[24:57] alternatives, one high resolution and one with matting.
[24:59] one with matting.
[24:59] one with matting. Now, it is important to rename the HR
[25:01] Now, it is important to rename the HR
[25:01] Now, it is important to rename the HR and matting models so my node recognizes
[25:03] and matting models so my node recognizes
[25:03] and matting models so my node recognizes them correctly and it knows what
[25:05] them correctly and it knows what
[25:05] them correctly and it knows what resolution to use based on if it can
[25:07] resolution to use based on if it can
[25:07] resolution to use based on if it can find those letters in the model name.
[25:09] find those letters in the model name.
[25:09] find those letters in the model name. So, when you download the model, you can
[25:11] So, when you download the model, you can
[25:11] So, when you download the model, you can see it comes with a generic name called
[25:14] see it comes with a generic name called
[25:14] see it comes with a generic name called model. So, you need to rename it how I
[25:16] model. So, you need to rename it how I
[25:16] model. So, you need to rename it how I showed you. You have the instructions
[25:18] showed you. You have the instructions
[25:18] showed you. You have the instructions here.
[25:19] here.
[25:19] here. So, the HR and matting models might need
[25:21] So, the HR and matting models might need
[25:21] So, the HR and matting models might need more VRAM, but they should work fine on
[25:24] more VRAM, but they should work fine on
[25:24] more VRAM, but they should work fine on most systems.
[25:26] most systems.
[25:26] most systems. So, let me give it a test. Let me add
[25:28] So, let me give it a test. Let me add
[25:28] So, let me give it a test. Let me add the Pixel Roma girl image.
[25:30] the Pixel Roma girl image.
[25:30] the Pixel Roma girl image. Then I run it with the default model and
[25:33] Then I run it with the default model and
[25:33] Then I run it with the default model and it does a good job cutting the
[25:34] it does a good job cutting the
[25:34] it does a good job cutting the background.
[25:35] background.
[25:35] background. Now, let me show you the higher quality
[25:37] Now, let me show you the higher quality
[25:37] Now, let me show you the higher quality model. I will run it and if you look at
[25:40] model. I will run it and if you look at
[25:40] model. I will run it and if you look at the edges, it changed a little. So, it
[25:42] the edges, it changed a little. So, it
[25:42] the edges, it changed a little. So, it is more accurate. So, you can test with
[25:45] is more accurate. So, you can test with
[25:45] is more accurate. So, you can test with different images to see what results you
[25:47] different images to see what results you
[25:47] different images to see what results you get and some models are better than
[25:49] get and some models are better than
[25:49] get and some models are better than others depending on the image. So, try
[25:51] others depending on the image. So, try
[25:51] others depending on the image. So, try all of them.
[25:52] all of them.
[25:52] all of them. For example, the HR model left some
[25:54] For example, the HR model left some
[25:54] For example, the HR model left some things here. If I use the default one,
[25:57] things here. If I use the default one,
[25:57] things here. If I use the default one, it left a bigger spot here. And if I use
[25:59] it left a bigger spot here. And if I use
[26:00] it left a bigger spot here. And if I use the matting one, it left me the ground
[26:02] the matting one, it left me the ground
[26:02] the matting one, it left me the ground and only removed the background. So,
[26:04] and only removed the background. So,
[26:04] and only removed the background. So, that is why I think it is good to have
[26:06] that is why I think it is good to have
[26:06] that is why I think it is good to have all three since they are not so big and
[26:08] all three since they are not so big and
[26:08] all three since they are not so big and you can test them.
[26:09] you can test them.
[26:10] you can test them. That is all for background removal. I
[26:12] That is all for background removal. I
[26:12] That is all for background removal. I included the same models in image
[26:13] included the same models in image
[26:13] included the same models in image composer also by default. So, download
[26:16] composer also by default. So, download
[26:16] composer also by default. So, download them first and you can use them there,
[26:17] them first and you can use them there,
[26:17] them first and you can use them there, too.
[26:18] too.
[26:18] too. And the next example lets you change the
[26:20] And the next example lets you change the
[26:20] And the next example lets you change the color of the nodes.
[26:22] color of the nodes.
[26:22] color of the nodes. So, once you change the color of a node,
[26:24] So, once you change the color of a node,
[26:24] So, once you change the color of a node, it stays in the workflow and other
[26:26] it stays in the workflow and other
[26:26] it stays in the workflow and other people will get the same color for the
[26:28] people will get the same color for the
[26:28] people will get the same color for the nodes even if they do not have Pixel
[26:29] nodes even if they do not have Pixel
[26:29] nodes even if they do not have Pixel Roma nodes because the color is saved in
[26:32] Roma nodes because the color is saved in
[26:32] Roma nodes because the color is saved in the workflow for each node.
[26:34] the workflow for each node.
[26:34] the workflow for each node. So, I made quite a few color examples
[26:36] So, I made quite a few color examples
[26:36] So, I made quite a few color examples and you can see a name for each color
[26:38] and you can see a name for each color
[26:38] and you can see a name for each color like Pixel blue and so on.
[26:40] like Pixel blue and so on.
[26:40] like Pixel blue and so on. I made them in pairs like one with a
[26:43] I made them in pairs like one with a
[26:43] I made them in pairs like one with a full color body and another where I use
[26:46] full color body and another where I use
[26:46] full color body and another where I use that same body color for the title with
[26:48] that same body color for the title with
[26:48] that same body color for the title with a darker gray body.
[26:50] a darker gray body.
[26:50] a darker gray body. So, let me show you how you can use this
[26:52] So, let me show you how you can use this
[26:52] So, let me show you how you can use this function that comes with Pixel Roma
[26:54] function that comes with Pixel Roma
[26:54] function that comes with Pixel Roma nodes. It is not a separate node. You
[26:56] nodes. It is not a separate node. You
[26:56] nodes. It is not a separate node. You can use it on any node you want. All you
[26:59] can use it on any node you want. All you
[26:59] can use it on any node you want. All you have to do is right click on a node, and
[27:02] have to do is right click on a node, and
[27:02] have to do is right click on a node, and then you have Pixel Roma colors and
[27:04] then you have Pixel Roma colors and
[27:04] then you have Pixel Roma colors and reset colors here. You have three dark
[27:07] reset colors here. You have three dark
[27:07] reset colors here. You have three dark themes on top. When you select one, the
[27:09] themes on top. When you select one, the
[27:10] themes on top. When you select one, the first one is what I usually use for my
[27:12] first one is what I usually use for my
[27:12] first one is what I usually use for my nodes by default. Then you have those
[27:14] nodes by default. Then you have those
[27:14] nodes by default. Then you have those that are actual single colors, like a
[27:16] that are actual single colors, like a
[27:16] that are actual single colors, like a darker red for the title and lighter red
[27:19] darker red for the title and lighter red
[27:19] darker red for the title and lighter red for the body. And from here, you can
[27:21] for the body. And from here, you can
[27:21] for the body. And from here, you can reset the color back to the default
[27:23] reset the color back to the default
[27:23] reset the color back to the default comfy UI gray color.
[27:25] comfy UI gray color.
[27:25] comfy UI gray color. So, for example, I can use Pixel lime
[27:28] So, for example, I can use Pixel lime
[27:28] So, for example, I can use Pixel lime that has that green title, or the lime
[27:30] that has that green title, or the lime
[27:30] that has that green title, or the lime version that has the green body and
[27:32] version that has the green body and
[27:32] version that has the green body and darker title.
[27:34] darker title.
[27:34] darker title. So, I added all those themes with colors
[27:36] So, I added all those themes with colors
[27:36] So, I added all those themes with colors I like, but of course, you can add your
[27:38] I like, but of course, you can add your
[27:38] I like, but of course, you can add your own colors. Go here where it says pick
[27:40] own colors. Go here where it says pick
[27:40] own colors. Go here where it says pick custom. Now, you have a small node
[27:43] custom. Now, you have a small node
[27:43] custom. Now, you have a small node preview here. Keep in mind that the
[27:45] preview here. Keep in mind that the
[27:45] preview here. Keep in mind that the title text uses a gray color, and that
[27:48] title text uses a gray color, and that
[27:48] title text uses a gray color, and that cannot be changed. So, not all color
[27:50] cannot be changed. So, not all color
[27:50] cannot be changed. So, not all color combinations are possible since some
[27:52] combinations are possible since some
[27:52] combinations are possible since some titles are not visible. I wish they left
[27:55] titles are not visible. I wish they left
[27:55] titles are not visible. I wish they left it white. That would have worked with
[27:56] it white. That would have worked with
[27:57] it white. That would have worked with many colors. So, I can use a title bar
[27:59] many colors. So, I can use a title bar
[27:59] many colors. So, I can use a title bar color from the left and a body color
[28:01] color from the left and a body color
[28:01] color from the left and a body color from the right, and look at the node to
[28:03] from the right, and look at the node to
[28:04] from the right, and look at the node to make sure things are still visible, like
[28:06] make sure things are still visible, like
[28:06] make sure things are still visible, like the title and the inputs and outputs.
[28:09] the title and the inputs and outputs.
[28:09] the title and the inputs and outputs. And when you apply it, you get those
[28:11] And when you apply it, you get those
[28:11] And when you apply it, you get those colors on the node. So, if you add
[28:13] colors on the node. So, if you add
[28:13] colors on the node. So, if you add another node or select another node from
[28:15] another node or select another node from
[28:15] another node or select another node from the workflow, from Pixel Roma colors,
[28:17] the workflow, from Pixel Roma colors,
[28:17] the workflow, from Pixel Roma colors, you can now see that color in favorites.
[28:20] you can now see that color in favorites.
[28:20] you can now see that color in favorites. When you click on it, it picks the same
[28:22] When you click on it, it picks the same
[28:22] When you click on it, it picks the same color, like the last one you used in
[28:24] color, like the last one you used in
[28:24] color, like the last one you used in custom colors. So, I can select multiple
[28:27] custom colors. So, I can select multiple
[28:27] custom colors. So, I can select multiple nodes, right click on one, pick the
[28:29] nodes, right click on one, pick the
[28:29] nodes, right click on one, pick the favorite, and now all are colored. And
[28:32] favorite, and now all are colored. And
[28:32] favorite, and now all are colored. And if you want to reset, you can also reset
[28:34] if you want to reset, you can also reset
[28:34] if you want to reset, you can also reset all the nodes, but not to the original
[28:36] all the nodes, but not to the original
[28:36] all the nodes, but not to the original color, instead to a gray color. So, this
[28:39] color, instead to a gray color. So, this
[28:39] color, instead to a gray color. So, this one was more of a fun project to have
[28:41] one was more of a fun project to have
[28:41] one was more of a fun project to have the node colors how you want them. And
[28:43] the node colors how you want them. And
[28:43] the node colors how you want them. And speaking of fun, you probably saw that I
[28:46] speaking of fun, you probably saw that I
[28:46] speaking of fun, you probably saw that I had some sparks today when running
[28:47] had some sparks today when running
[28:47] had some sparks today when running workflows. If I go to Pixelrama settings
[28:51] workflows. If I go to Pixelrama settings
[28:51] workflows. If I go to Pixelrama settings and look for run button, by default, it
[28:53] and look for run button, by default, it
[28:53] and look for run button, by default, it is the comfy UI blue button.
[28:56] is the comfy UI blue button.
[28:56] is the comfy UI blue button. So, I can change it to Pixelrama orange,
[28:59] So, I can change it to Pixelrama orange,
[28:59] So, I can change it to Pixelrama orange, or I can change it to the flash style
[29:01] or I can change it to the flash style
[29:01] or I can change it to the flash style with sparks. So, now when I press it, it
[29:04] with sparks. So, now when I press it, it
[29:04] with sparks. So, now when I press it, it gets those flashes. Another effect you
[29:06] gets those flashes. Another effect you
[29:06] gets those flashes. Another effect you can try is ignition, where it gets that
[29:09] can try is ignition, where it gets that
[29:09] can try is ignition, where it gets that ignition effect like a rocket.
[29:11] ignition effect like a rocket.
[29:11] ignition effect like a rocket. It is pretty fun to use, like launching
[29:13] It is pretty fun to use, like launching
[29:13] It is pretty fun to use, like launching a rocket into the unknown each time you
[29:15] a rocket into the unknown each time you
[29:15] a rocket into the unknown each time you run the workflow. There are a few more
[29:17] run the workflow. There are a few more
[29:17] run the workflow. There are a few more you can try, so give them a try and let
[29:20] you can try, so give them a try and let
[29:20] you can try, so give them a try and let me know your favorite in the comments.
[29:22] me know your favorite in the comments.
[29:22] me know your favorite in the comments. And another setting you can enable is
[29:24] And another setting you can enable is
[29:24] And another setting you can enable is connections. So, when that setting is
[29:26] connections. So, when that setting is
[29:26] connections. So, when that setting is on, when you make a connection, you get
[29:28] on, when you make a connection, you get
[29:28] on, when you make a connection, you get a little spark effect. Also, when you
[29:31] a little spark effect. Also, when you
[29:31] a little spark effect. Also, when you are getting close to an input with a
[29:32] are getting close to an input with a
[29:32] are getting close to an input with a cable, you get that nice animation with
[29:35] cable, you get that nice animation with
[29:35] cable, you get that nice animation with particles moving back and forward there.
[29:40] That is all for today. I hope you like
[29:43] That is all for today. I hope you like
[29:43] That is all for today. I hope you like the new nodes. [music and singing]
[29:46] the new nodes. [music and singing]
[29:46] the new nodes. [music and singing] Thank you, legends, and everyone who
[29:49] Thank you, legends, and everyone who
[29:49] Thank you, legends, and everyone who subscribed to the membership. [music]
[29:51] subscribed to the membership. [music]
[29:51] subscribed to the membership. [music] If you found something useful, leave a
[29:53] If you found something useful, leave a
[29:53] If you found something useful, leave a like and a comment to help with the
[29:55] like and a comment to help with the
[29:55] like and a comment to help with the YouTube algorithm. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-2s1y4var` — delete when done._
