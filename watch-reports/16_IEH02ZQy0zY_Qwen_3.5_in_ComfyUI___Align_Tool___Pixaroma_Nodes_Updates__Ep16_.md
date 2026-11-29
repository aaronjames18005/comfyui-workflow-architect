[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-4zsmwtf3
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=IEH02ZQy0zY
- **Title:** Qwen 3.5 in ComfyUI + Align Tool & Pixaroma Nodes Updates (Ep16)
- **Uploader:** pixaroma
- **Duration:** 18:27 (1107.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1004 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] In today's episode, I show you how to
[00:02] In today's episode, I show you how to
[00:02] In today's episode, I show you how to get prompts from images or text using
[00:04] get prompts from images or text using
[00:04] get prompts from images or text using the Qwen 3.5 model plus a lot of updates
[00:08] the Qwen 3.5 model plus a lot of updates
[00:08] the Qwen 3.5 model plus a lot of updates for Pixel Roma nodes and a new align
[00:10] for Pixel Roma nodes and a new align
[00:10] for Pixel Roma nodes and a new align tool. So, make sure you watch until the
[00:12] tool. So, make sure you watch until the
[00:12] tool. So, make sure you watch until the end.
[00:13] end.
[00:13] end. If you use easy installer, make sure you
[00:15] If you use easy installer, make sure you
[00:15] If you use easy installer, make sure you update it using this bat file. That way
[00:18] update it using this bat file. That way
[00:18] update it using this bat file. That way you will get the latest Pixel Roma
[00:19] you will get the latest Pixel Roma
[00:19] you will get the latest Pixel Roma nodes.
[00:20] nodes.
[00:20] nodes. If you are using a different Comfy UI
[00:22] If you are using a different Comfy UI
[00:22] If you are using a different Comfy UI version, make sure you update the nodes
[00:25] version, make sure you update the nodes
[00:25] version, make sure you update the nodes from manager to get the updates.
[00:27] from manager to get the updates.
[00:27] from manager to get the updates. Speaking of updates, I've also added a
[00:29] Speaking of updates, I've also added a
[00:29] Speaking of updates, I've also added a few more options to the easy installer.
[00:32] few more options to the easy installer.
[00:32] few more options to the easy installer. From this update forward, you can update
[00:34] From this update forward, you can update
[00:34] From this update forward, you can update everything from this menu, both easy
[00:36] everything from this menu, both easy
[00:36] everything from this menu, both easy installer and also Comfy UI or Comfy UI
[00:40] installer and also Comfy UI or Comfy UI
[00:40] installer and also Comfy UI or Comfy UI plus nodes. Then you can start Comfy UI
[00:43] plus nodes. Then you can start Comfy UI
[00:43] plus nodes. Then you can start Comfy UI either in the browser or the desktop
[00:45] either in the browser or the desktop
[00:45] either in the browser or the desktop version. Thanks to I've over for the
[00:47] version. Thanks to I've over for the
[00:47] version. Thanks to I've over for the updates. Now, in Comfy UI, if you don't
[00:51] updates. Now, in Comfy UI, if you don't
[00:51] updates. Now, in Comfy UI, if you don't have easy installer, you can go to
[00:53] have easy installer, you can go to
[00:53] have easy installer, you can go to manager, then custom nodes manager, and
[00:56] manager, then custom nodes manager, and
[00:56] manager, then custom nodes manager, and search for Pixel Roma. You can update it
[00:58] search for Pixel Roma. You can update it
[00:58] search for Pixel Roma. You can update it from here or switch to older versions if
[01:01] from here or switch to older versions if
[01:01] from here or switch to older versions if needed. You will also see new versions
[01:04] needed. You will also see new versions
[01:04] needed. You will also see new versions as I continue to add more nodes. If
[01:06] as I continue to add more nodes. If
[01:06] as I continue to add more nodes. If installing from manager does not work
[01:08] installing from manager does not work
[01:08] installing from manager does not work because the node is too new, you can
[01:10] because the node is too new, you can
[01:10] because the node is too new, you can always use the git command to clone it
[01:13] always use the git command to clone it
[01:13] always use the git command to clone it manually from GitHub. Also on GitHub and
[01:15] manually from GitHub. Also on GitHub and
[01:15] manually from GitHub. Also on GitHub and Discord, you have the workflows I use
[01:17] Discord, you have the workflows I use
[01:17] Discord, you have the workflows I use today. So, let's start with this flux
[01:20] today. So, let's start with this flux
[01:20] today. So, let's start with this flux client workflow.
[01:21] client workflow.
[01:21] client workflow. The note contains everything you need to
[01:23] The note contains everything you need to
[01:24] The note contains everything you need to run the workflows, and I will show you
[01:25] run the workflows, and I will show you
[01:25] run the workflows, and I will show you more updates I did for this note node
[01:27] more updates I did for this note node
[01:27] more updates I did for this note node later. So, make sure you download the
[01:30] later. So, make sure you download the
[01:30] later. So, make sure you download the models using the buttons. And each model
[01:32] models using the buttons. And each model
[01:32] models using the buttons. And each model has the folder location where you need
[01:34] has the folder location where you need
[01:35] has the folder location where you need to place it. Then you need to select the
[01:37] to place it. Then you need to select the
[01:37] to place it. Then you need to select the models in the nodes. It is easy to see
[01:39] models in the nodes. It is easy to see
[01:39] models in the nodes. It is easy to see which model goes to which node if you
[01:41] which model goes to which node if you
[01:41] which model goes to which node if you check the title. After downloading, you
[01:44] check the title. After downloading, you
[01:44] check the title. After downloading, you need to press R to refresh the node
[01:46] need to press R to refresh the node
[01:46] need to press R to refresh the node definition so the nodes can see them.
[01:48] definition so the nodes can see them.
[01:48] definition so the nodes can see them. If we run this workflow, it is a simple
[01:50] If we run this workflow, it is a simple
[01:50] If we run this workflow, it is a simple text to image workflow like in episode
[01:52] text to image workflow like in episode
[01:52] text to image workflow like in episode four, just with some new nodes added to
[01:55] four, just with some new nodes added to
[01:55] four, just with some new nodes added to make it easier to use.
[01:57] make it easier to use.
[01:57] make it easier to use. I did some updates to the preview node.
[01:59] I did some updates to the preview node.
[01:59] I did some updates to the preview node. So, now you can choose how the node
[02:01] So, now you can choose how the node
[02:01] So, now you can choose how the node acts, either like a preview image node
[02:03] acts, either like a preview image node
[02:03] acts, either like a preview image node or like a save image node. So, if you
[02:06] or like a save image node. So, if you
[02:06] or like a save image node. So, if you want, you can leave it on preview and
[02:08] want, you can leave it on preview and
[02:08] want, you can leave it on preview and only save the images you want.
[02:11] only save the images you want.
[02:11] only save the images you want. If I click on this button, it will save
[02:13] If I click on this button, it will save
[02:13] If I click on this button, it will save it in the output folder.
[02:15] it in the output folder.
[02:15] it in the output folder. You also have the option to save it to
[02:17] You also have the option to save it to
[02:17] You also have the option to save it to any other folder, like you usually save
[02:19] any other folder, like you usually save
[02:19] any other folder, like you usually save images from the web.
[02:21] images from the web.
[02:21] images from the web. So, that is the update for the preview
[02:23] So, that is the update for the preview
[02:23] So, that is the update for the preview node.
[02:24] node.
[02:24] node. Moving to the resolution picks aroma
[02:26] Moving to the resolution picks aroma
[02:26] Moving to the resolution picks aroma node, I added a few more resolutions.
[02:29] node, I added a few more resolutions.
[02:29] node, I added a few more resolutions. So, it should be enough to cover most
[02:30] So, it should be enough to cover most
[02:30] So, it should be enough to cover most use cases, like Instagram ratios and so
[02:33] use cases, like Instagram ratios and so
[02:33] use cases, like Instagram ratios and so on.
[02:34] on.
[02:34] on. While still using multiples of eight to
[02:36] While still using multiples of eight to
[02:36] While still using multiples of eight to stay compatible with AI models.
[02:38] stay compatible with AI models.
[02:39] stay compatible with AI models. For those who want a ratio that is not
[02:40] For those who want a ratio that is not
[02:40] For those who want a ratio that is not in the list, now you can add it yourself
[02:42] in the list, now you can add it yourself
[02:43] in the list, now you can add it yourself using custom ratio.
[02:44] using custom ratio.
[02:44] using custom ratio. So, I can add maybe a one-to-two ratio
[02:47] So, I can add maybe a one-to-two ratio
[02:47] So, I can add maybe a one-to-two ratio and run the workflow to get that ratio,
[02:49] and run the workflow to get that ratio,
[02:49] and run the workflow to get that ratio, or I can use the switch button to swap
[02:51] or I can use the switch button to swap
[02:51] or I can use the switch button to swap the sizes, and now I get a two-to-one
[02:54] the sizes, and now I get a two-to-one
[02:54] the sizes, and now I get a two-to-one ratio.
[02:55] ratio.
[02:55] ratio. Of course, you also have custom
[02:57] Of course, you also have custom
[02:57] Of course, you also have custom resolution. So, you can enter any pixel
[02:59] resolution. So, you can enter any pixel
[02:59] resolution. So, you can enter any pixel size there, but I added some limits, no
[03:02] size there, but I added some limits, no
[03:02] size there, but I added some limits, no bigger than 4K. So, I hope this node
[03:04] bigger than 4K. So, I hope this node
[03:04] bigger than 4K. So, I hope this node helps. Let me make some room here to
[03:06] helps. Let me make some room here to
[03:06] helps. Let me make some room here to show you an update I did to the image
[03:08] show you an update I did to the image
[03:08] show you an update I did to the image crop node.
[03:09] crop node.
[03:09] crop node. Now, we can input an image and crop it,
[03:12] Now, we can input an image and crop it,
[03:12] Now, we can input an image and crop it, or if nothing is connected, you can
[03:14] or if nothing is connected, you can
[03:14] or if nothing is connected, you can select the node and use control plus V
[03:16] select the node and use control plus V
[03:17] select the node and use control plus V to paste an image there, then crop it
[03:19] to paste an image there, then crop it
[03:19] to paste an image there, then crop it after.
[03:20] after.
[03:20] after. You can also have two preview image
[03:22] You can also have two preview image
[03:22] You can also have two preview image nodes, one for the normal image, and one
[03:24] nodes, one for the normal image, and one
[03:25] nodes, one for the normal image, and one for a cropped version of the image if
[03:26] for a cropped version of the image if
[03:26] for a cropped version of the image if you want.
[03:27] you want.
[03:27] you want. For example, since the generated image
[03:29] For example, since the generated image
[03:29] For example, since the generated image has eight extra pixels, I can use a crop
[03:32] has eight extra pixels, I can use a crop
[03:32] has eight extra pixels, I can use a crop to get the exact size after it is
[03:34] to get the exact size after it is
[03:34] to get the exact size after it is generated.
[03:35] generated.
[03:35] generated. While recording, I noticed that my
[03:37] While recording, I noticed that my
[03:37] While recording, I noticed that my preview image node did not show the new
[03:39] preview image node did not show the new
[03:39] preview image node did not show the new size there. So, I fixed it, and by the
[03:42] size there. So, I fixed it, and by the
[03:42] size there. So, I fixed it, and by the time you watch this video, it should
[03:44] time you watch this video, it should
[03:44] time you watch this video, it should show the new size and the image
[03:46] show the new size and the image
[03:46] show the new size and the image correctly.
[03:47] correctly.
[03:47] correctly. The cool part of the crop node is that I
[03:49] The cool part of the crop node is that I
[03:49] The cool part of the crop node is that I can open the node and crop visually,
[03:51] can open the node and crop visually,
[03:51] can open the node and crop visually, like dragging the corners and moving the
[03:53] like dragging the corners and moving the
[03:53] like dragging the corners and moving the crop where I want. I can even align that
[03:56] crop where I want. I can even align that
[03:56] crop where I want. I can even align that crop, so it gives you much more control.
[03:58] crop, so it gives you much more control.
[03:58] crop, so it gives you much more control. No more guessing what it will crop. When
[04:01] No more guessing what it will crop. When
[04:01] No more guessing what it will crop. When you save it, those settings are updated
[04:03] you save it, those settings are updated
[04:03] you save it, those settings are updated in the node.
[04:04] in the node.
[04:04] in the node. I can also adjust it directly from the
[04:06] I can also adjust it directly from the
[04:06] I can also adjust it directly from the node if I do not want to open the crop
[04:08] node if I do not want to open the crop
[04:08] node if I do not want to open the crop window, but it has fewer options and is
[04:10] window, but it has fewer options and is
[04:10] window, but it has fewer options and is less intuitive.
[04:12] less intuitive.
[04:12] less intuitive. Now, when I run the workflow, I will
[04:14] Now, when I run the workflow, I will
[04:14] Now, when I run the workflow, I will also get a cropped version like you see
[04:16] also get a cropped version like you see
[04:16] also get a cropped version like you see here.
[04:17] here.
[04:17] here. It also depends on the canvas size.
[04:20] It also depends on the canvas size.
[04:20] It also depends on the canvas size. I usually use the settings I put as
[04:21] I usually use the settings I put as
[04:21] I usually use the settings I put as default with center crop. So, when I run
[04:24] default with center crop. So, when I run
[04:24] default with center crop. So, when I run it, I can get an exact image size
[04:26] it, I can get an exact image size
[04:26] it, I can get an exact image size cropped from the center.
[04:28] cropped from the center.
[04:28] cropped from the center. That way, I can adjust the ratio and get
[04:30] That way, I can adjust the ratio and get
[04:30] That way, I can adjust the ratio and get another center crop automatically.
[04:32] another center crop automatically.
[04:32] another center crop automatically. So, it can be useful in many cases when
[04:35] So, it can be useful in many cases when
[04:35] So, it can be useful in many cases when you need an exact size and the AI
[04:37] you need an exact size and the AI
[04:37] you need an exact size and the AI generates slightly different sizes,
[04:39] generates slightly different sizes,
[04:39] generates slightly different sizes, usually with a few pixels difference.
[04:42] usually with a few pixels difference.
[04:42] usually with a few pixels difference. Let me show you how you can use Qwen 3.5
[04:45] Let me show you how you can use Qwen 3.5
[04:45] Let me show you how you can use Qwen 3.5 to generate prompts. If you have enough
[04:47] to generate prompts. If you have enough
[04:47] to generate prompts. If you have enough VRAM, you can later connect it to a
[04:49] VRAM, you can later connect it to a
[04:49] VRAM, you can later connect it to a different image model workflow and
[04:51] different image model workflow and
[04:51] different image model workflow and generate both the prompt and the image
[04:53] generate both the prompt and the image
[04:53] generate both the prompt and the image with it. Even though ComfyUI loads it
[04:56] with it. Even though ComfyUI loads it
[04:56] with it. Even though ComfyUI loads it through a clip-style node, Qwen 3.5 is
[04:59] through a clip-style node, Qwen 3.5 is
[04:59] through a clip-style node, Qwen 3.5 is actually a vision language LLM capable
[05:01] actually a vision language LLM capable
[05:01] actually a vision language LLM capable of generating full text responses from
[05:03] of generating full text responses from
[05:03] of generating full text responses from images or prompts.
[05:05] images or prompts.
[05:05] images or prompts. So, you download this model and place it
[05:07] So, you download this model and place it
[05:07] So, you download this model and place it in the text encoders folder. After
[05:09] in the text encoders folder. After
[05:09] in the text encoders folder. After downloading, press R, then select it in
[05:12] downloading, press R, then select it in
[05:12] downloading, press R, then select it in the node.
[05:13] the node.
[05:13] the node. To make it easier, I used a concatenate
[05:15] To make it easier, I used a concatenate
[05:15] To make it easier, I used a concatenate node that has two fields, so you can
[05:18] node that has two fields, so you can
[05:18] node that has two fields, so you can keep the formula in one field and put
[05:20] keep the formula in one field and put
[05:20] keep the formula in one field and put extra text as needed in the second
[05:22] extra text as needed in the second
[05:22] extra text as needed in the second field. Then, this node generates the
[05:24] field. Then, this node generates the
[05:24] field. Then, this node generates the text.
[05:25] text.
[05:25] text. The show text preview node was also
[05:27] The show text preview node was also
[05:27] The show text preview node was also updated to allow copying the content, to
[05:30] updated to allow copying the content, to
[05:30] updated to allow copying the content, to have text output support, and to fix
[05:32] have text output support, and to fix
[05:32] have text output support, and to fix some resize problems.
[05:34] some resize problems.
[05:34] some resize problems. Basically, this workflow uses text to
[05:37] Basically, this workflow uses text to
[05:37] Basically, this workflow uses text to generate another text or prompt, like a
[05:39] generate another text or prompt, like a
[05:39] generate another text or prompt, like a more detailed version, as you can see
[05:42] more detailed version, as you can see
[05:42] more detailed version, as you can see here.
[05:43] here.
[05:43] here. Now, if you try to run it a second time,
[05:45] Now, if you try to run it a second time,
[05:45] Now, if you try to run it a second time, nothing happens because you did not
[05:47] nothing happens because you did not
[05:47] nothing happens because you did not change the formula or text.
[05:49] change the formula or text.
[05:49] change the formula or text. So, if you want to keep everything the
[05:51] So, if you want to keep everything the
[05:51] So, if you want to keep everything the same and generate a new prompt, you need
[05:53] same and generate a new prompt, you need
[05:53] same and generate a new prompt, you need to change the seed manually from here.
[05:56] to change the seed manually from here.
[05:56] to change the seed manually from here. I assume it works like this, so that
[05:58] I assume it works like this, so that
[05:58] I assume it works like this, so that when it is inside a workflow, it
[06:00] when it is inside a workflow, it
[06:00] when it is inside a workflow, it generates the prompt once, and the next
[06:02] generates the prompt once, and the next
[06:02] generates the prompt once, and the next time you run the workflow,
[06:04] time you run the workflow,
[06:04] time you run the workflow, it keeps using the same prompt again and
[06:07] it keeps using the same prompt again and
[06:07] it keeps using the same prompt again and again to generate different images until
[06:09] again to generate different images until
[06:09] again to generate different images until you decide you want a different prompt.
[06:12] you decide you want a different prompt.
[06:12] you decide you want a different prompt. So, if I change the text here and run it
[06:14] So, if I change the text here and run it
[06:14] So, if I change the text here and run it again, you will see that it works again
[06:16] again, you will see that it works again
[06:16] again, you will see that it works again because it detected a change, even if
[06:18] because it detected a change, even if
[06:18] because it detected a change, even if the seed stayed the same.
[06:20] the seed stayed the same.
[06:20] the seed stayed the same. Now, let's see how we can use this in
[06:22] Now, let's see how we can use this in
[06:22] Now, let's see how we can use this in any workflow, assuming you have enough
[06:24] any workflow, assuming you have enough
[06:24] any workflow, assuming you have enough VRAM to run two models in the same
[06:26] VRAM to run two models in the same
[06:26] VRAM to run two models in the same workflow.
[06:28] workflow.
[06:28] workflow. So, I open this Flux Klein workflow, the
[06:30] So, I open this Flux Klein workflow, the
[06:30] So, I open this Flux Klein workflow, the one we used earlier.
[06:32] one we used earlier.
[06:32] one we used earlier. Then, I go to the Kwen workflow, select
[06:34] Then, I go to the Kwen workflow, select
[06:34] Then, I go to the Kwen workflow, select the nodes, and copy them.
[06:37] the nodes, and copy them.
[06:37] the nodes, and copy them. After that, I paste them here.
[06:40] After that, I paste them here.
[06:40] After that, I paste them here. I already prepared a workflow for you,
[06:41] I already prepared a workflow for you,
[06:42] I already prepared a workflow for you, but I just wanted to show you how you
[06:43] but I just wanted to show you how you
[06:43] but I just wanted to show you how you can connect different workflows
[06:45] can connect different workflows
[06:45] can connect different workflows together.
[06:46] together.
[06:46] together. So, we need to get this prompt into the
[06:48] So, we need to get this prompt into the
[06:48] So, we need to get this prompt into the text encoder of the Flux Klein workflow,
[06:51] text encoder of the Flux Klein workflow,
[06:51] text encoder of the Flux Klein workflow, so we can continue from here using the
[06:52] so we can continue from here using the
[06:52] so we can continue from here using the generated text.
[06:54] generated text.
[06:54] generated text. When you move near the top left corner
[06:56] When you move near the top left corner
[06:56] When you move near the top left corner of the text field, you get a dot where
[06:58] of the text field, you get a dot where
[06:58] of the text field, you get a dot where you can connect it. If you do not want
[07:00] you can connect it. If you do not want
[07:00] you can connect it. If you do not want the preview, you can also get the text
[07:02] the preview, you can also get the text
[07:02] the preview, you can also get the text directly from this text generate node.
[07:05] directly from this text generate node.
[07:05] directly from this text generate node. I personally like connecting it through
[07:07] I personally like connecting it through
[07:07] I personally like connecting it through the preview because it is easier to
[07:09] the preview because it is easier to
[07:09] the preview because it is easier to follow the workflow flow.
[07:11] follow the workflow flow.
[07:11] follow the workflow flow. So, it starts from the Kwen model, it
[07:13] So, it starts from the Kwen model, it
[07:13] So, it starts from the Kwen model, it generates the prompt, and that prompt is
[07:15] generates the prompt, and that prompt is
[07:15] generates the prompt, and that prompt is now used inside the Flux workflow.
[07:18] now used inside the Flux workflow.
[07:18] now used inside the Flux workflow. Our workflow is now bigger and takes
[07:20] Our workflow is now bigger and takes
[07:20] Our workflow is now bigger and takes more time, but it is also smarter.
[07:23] more time, but it is also smarter.
[07:23] more time, but it is also smarter. Let me test it with a cartoon bunny. As
[07:26] Let me test it with a cartoon bunny. As
[07:26] Let me test it with a cartoon bunny. As you can see, we start with a simple
[07:27] you can see, we start with a simple
[07:28] you can see, we start with a simple prompt here, then it generates a long
[07:30] prompt here, then it generates a long
[07:30] prompt here, then it generates a long detailed prompt here, and after that,
[07:32] detailed prompt here, and after that,
[07:32] detailed prompt here, and after that, the prompt goes into the text encoder.
[07:35] the prompt goes into the text encoder.
[07:35] the prompt goes into the text encoder. Then, the AI does its magic in K
[07:37] Then, the AI does its magic in K
[07:37] Then, the AI does its magic in K Sampler,
[07:38] Sampler,
[07:38] Sampler, and we got our image generated. Pretty
[07:40] and we got our image generated. Pretty
[07:40] and we got our image generated. Pretty cool, right? If you run the workflow
[07:43] cool, right? If you run the workflow
[07:43] cool, right? If you run the workflow again, you can see that it does not use
[07:45] again, you can see that it does not use
[07:45] again, you can see that it does not use the Quen model again. So now it is much
[07:47] the Quen model again. So now it is much
[07:47] the Quen model again. So now it is much faster the second time. For example, I
[07:50] faster the second time. For example, I
[07:50] faster the second time. For example, I can change ratios and in a few seconds I
[07:53] can change ratios and in a few seconds I
[07:53] can change ratios and in a few seconds I get a new image.
[07:55] get a new image.
[07:55] get a new image. I have 24 GB of VRAM and it is quite
[07:58] I have 24 GB of VRAM and it is quite
[07:58] I have 24 GB of VRAM and it is quite fast for me.
[07:59] fast for me.
[07:59] fast for me. The quality is also pretty good when it
[08:01] The quality is also pretty good when it
[08:01] The quality is also pretty good when it does not mess up hands and other
[08:03] does not mess up hands and other
[08:03] does not mess up hands and other details. You can always generate
[08:05] details. You can always generate
[08:05] details. You can always generate multiple images until you get one that
[08:07] multiple images until you get one that
[08:07] multiple images until you get one that looks right.
[08:09] looks right.
[08:09] looks right. But wait, there is more.
[08:11] But wait, there is more.
[08:11] But wait, there is more. We can use the Quen model to generate a
[08:13] We can use the Quen model to generate a
[08:13] We can use the Quen model to generate a prompt from an image.
[08:15] prompt from an image.
[08:15] prompt from an image. I know it can be confusing for many
[08:16] I know it can be confusing for many
[08:16] I know it can be confusing for many beginners because there are so many Quen
[08:18] beginners because there are so many Quen
[08:18] beginners because there are so many Quen models. Some are Quen image, some are
[08:21] models. Some are Quen image, some are
[08:21] models. Some are Quen image, some are Quen edit, some Quen models only
[08:23] Quen edit, some Quen models only
[08:23] Quen edit, some Quen models only generate text and read images and so on.
[08:26] generate text and read images and so on.
[08:27] generate text and read images and so on. If we remove this load image node, it
[08:29] If we remove this load image node, it
[08:29] If we remove this load image node, it would become the previous text to prompt
[08:31] would become the previous text to prompt
[08:31] would become the previous text to prompt workflow we had before.
[08:32] workflow we had before.
[08:32] workflow we had before. So the difference is this load image
[08:34] So the difference is this load image
[08:34] So the difference is this load image node connected to the text generate node
[08:37] node connected to the text generate node
[08:37] node connected to the text generate node plus the formula is different because
[08:39] plus the formula is different because
[08:39] plus the formula is different because now it describes the image instead of
[08:41] now it describes the image instead of
[08:41] now it describes the image instead of generating a prompt from text. So it
[08:44] generating a prompt from text. So it
[08:44] generating a prompt from text. So it looks at the image and generates a
[08:46] looks at the image and generates a
[08:46] looks at the image and generates a prompt from that image.
[08:48] prompt from that image.
[08:48] prompt from that image. But it is better to see it with an
[08:49] But it is better to see it with an
[08:49] But it is better to see it with an actual example.
[08:51] actual example.
[08:51] actual example. If I open this workflow, I already
[08:53] If I open this workflow, I already
[08:53] If I open this workflow, I already attached the Quen workflow to the flux
[08:55] attached the Quen workflow to the flux
[08:55] attached the Quen workflow to the flux client workflow and you can attach it
[08:57] client workflow and you can attach it
[08:57] client workflow and you can attach it the same way to any other workflow that
[08:59] the same way to any other workflow that
[08:59] the same way to any other workflow that has a text encoder.
[09:01] has a text encoder.
[09:01] has a text encoder. This one is connected here like before.
[09:03] This one is connected here like before.
[09:03] This one is connected here like before. You can connect it however you want as
[09:05] You can connect it however you want as
[09:05] You can connect it however you want as long as it outputs text. Then you can
[09:08] long as it outputs text. Then you can
[09:08] long as it outputs text. Then you can decide what resolution you want and hit
[09:10] decide what resolution you want and hit
[09:10] decide what resolution you want and hit generate. Now the Quen model looked at
[09:12] generate. Now the Quen model looked at
[09:12] generate. Now the Quen model looked at the image and generated a prompt
[09:14] the image and generated a prompt
[09:14] the image and generated a prompt description of what it saw and now we
[09:16] description of what it saw and now we
[09:16] description of what it saw and now we got this bunny image.
[09:18] got this bunny image.
[09:18] got this bunny image. It also depends on the model and how it
[09:20] It also depends on the model and how it
[09:20] It also depends on the model and how it was trained.
[09:21] was trained.
[09:21] was trained. For example, the bunny image was
[09:23] For example, the bunny image was
[09:23] For example, the bunny image was originally generated using a Quen image
[09:26] originally generated using a Quen image
[09:26] originally generated using a Quen image model a few months back. So if I
[09:28] model a few months back. So if I
[09:28] model a few months back. So if I attached it to the same model that
[09:30] attached it to the same model that
[09:30] attached it to the same model that generated the original image, it would
[09:32] generated the original image, it would
[09:32] generated the original image, it would probably look even more similar.
[09:34] probably look even more similar.
[09:34] probably look even more similar. Here we have the formula, but the cool
[09:37] Here we have the formula, but the cool
[09:37] Here we have the formula, but the cool part is that you can add more
[09:38] part is that you can add more
[09:38] part is that you can add more instructions. For example, I want to
[09:41] instructions. For example, I want to
[09:41] instructions. For example, I want to adjust the prompt. So, when it describes
[09:43] adjust the prompt. So, when it describes
[09:43] adjust the prompt. So, when it describes the image, it uses a panda instead of a
[09:46] the image, it uses a panda instead of a
[09:46] the image, it uses a panda instead of a bunny. Now, the prompt describes a
[09:48] bunny. Now, the prompt describes a
[09:48] bunny. Now, the prompt describes a panda. And the final generated image is
[09:51] panda. And the final generated image is
[09:51] panda. And the final generated image is a panda character dressed in similar
[09:53] a panda character dressed in similar
[09:53] a panda character dressed in similar clothes.
[09:54] clothes.
[09:54] clothes. I think it came out quite well
[09:55] I think it came out quite well
[09:55] I think it came out quite well considering I did not use image to image
[09:57] considering I did not use image to image
[09:57] considering I did not use image to image or image reference.
[09:59] or image reference.
[09:59] or image reference. I only used a prompt generated by Kwen.
[10:02] I only used a prompt generated by Kwen.
[10:03] I only used a prompt generated by Kwen. So, I can go and change the image now.
[10:05] So, I can go and change the image now.
[10:05] So, I can go and change the image now. Let me maybe put a similar ratio first
[10:08] Let me maybe put a similar ratio first
[10:08] Let me maybe put a similar ratio first and then generate.
[10:10] and then generate.
[10:10] and then generate. Now, I got a panda in a similar color
[10:12] Now, I got a panda in a similar color
[10:12] Now, I got a panda in a similar color and pose to the original bunny. So,
[10:14] and pose to the original bunny. So,
[10:14] and pose to the original bunny. So, adjust the formula to get better results
[10:17] adjust the formula to get better results
[10:17] adjust the formula to get better results and try a few seeds. Let me try with
[10:19] and try a few seeds. Let me try with
[10:19] and try a few seeds. Let me try with this vase, for example. I will remove
[10:22] this vase, for example. I will remove
[10:22] this vase, for example. I will remove the extra prompt and now I got a vase of
[10:24] the extra prompt and now I got a vase of
[10:24] the extra prompt and now I got a vase of flowers. But, maybe I get a more similar
[10:27] flowers. But, maybe I get a more similar
[10:27] flowers. But, maybe I get a more similar result if I use the same ratio.
[10:30] result if I use the same ratio.
[10:30] result if I use the same ratio. The purpose is not to get the exact
[10:31] The purpose is not to get the exact
[10:32] The purpose is not to get the exact image, but to get better prompts that we
[10:34] image, but to get better prompts that we
[10:34] image, but to get better prompts that we can use and adjust.
[10:35] can use and adjust.
[10:35] can use and adjust. So, let me adjust this one maybe to get
[10:38] So, let me adjust this one maybe to get
[10:38] So, let me adjust this one maybe to get a watercolor painting instead.
[10:40] a watercolor painting instead.
[10:40] a watercolor painting instead. To get better results, you probably need
[10:42] To get better results, you probably need
[10:42] To get better results, you probably need to change the original formula, too.
[10:45] to change the original formula, too.
[10:45] to change the original formula, too. But, many times it works okay as it is.
[10:51] Here are a few more examples using
[10:53] Here are a few more examples using
[10:53] Here are a few more examples using images from Google and the prompts Kwen
[10:55] images from Google and the prompts Kwen
[10:55] images from Google and the prompts Kwen generated for me. And just to show how
[10:57] generated for me. And just to show how
[10:57] generated for me. And just to show how important the image model is, here is
[10:59] important the image model is, here is
[11:00] important the image model is, here is the same prompt used with Nano Banana 2
[11:02] the same prompt used with Nano Banana 2
[11:02] the same prompt used with Nano Banana 2 since that one can create more realistic
[11:04] since that one can create more realistic
[11:05] since that one can create more realistic results than Flux Klein.
[11:11] Let's move to the next node update and I
[11:13] Let's move to the next node update and I
[11:13] Let's move to the next node update and I will show you in a new workflow.
[11:15] will show you in a new workflow.
[11:15] will show you in a new workflow. This one took a few days to fix bugs and
[11:17] This one took a few days to fix bugs and
[11:17] This one took a few days to fix bugs and add more things to it. Even though it
[11:19] add more things to it. Even though it
[11:19] add more things to it. Even though it looks simple, every new feature I added
[11:22] looks simple, every new feature I added
[11:22] looks simple, every new feature I added introduced more bugs.
[11:24] introduced more bugs.
[11:24] introduced more bugs. Then I got stuck in a loop with bug
[11:25] Then I got stuck in a loop with bug
[11:26] Then I got stuck in a loop with bug after bug until I got it to work or
[11:28] after bug until I got it to work or
[11:28] after bug until I got it to work or change the approach and asked it in a
[11:30] change the approach and asked it in a
[11:30] change the approach and asked it in a different way.
[11:31] different way.
[11:31] different way. First of all, the icons had a lot of
[11:33] First of all, the icons had a lot of
[11:33] First of all, the icons had a lot of bugs because they were sharing color
[11:35] bugs because they were sharing color
[11:35] bugs because they were sharing color with other elements. Now we can have
[11:37] with other elements. Now we can have
[11:37] with other elements. Now we can have icons change their color and size and
[11:40] icons change their color and size and
[11:41] icons change their color and size and insert those icons into the note.
[11:43] insert those icons into the note.
[11:43] insert those icons into the note. You can delete one if you do not like it
[11:45] You can delete one if you do not like it
[11:45] You can delete one if you do not like it and add another one with a different
[11:46] and add another one with a different
[11:46] and add another one with a different size or color.
[11:48] size or color.
[11:48] size or color. So, it should be quite easy to use now
[11:51] So, it should be quite easy to use now
[11:51] So, it should be quite easy to use now and useful for making the notes more
[11:53] and useful for making the notes more
[11:53] and useful for making the notes more interesting. I used Nano Banana 2 and
[11:56] interesting. I used Nano Banana 2 and
[11:56] interesting. I used Nano Banana 2 and Adobe Illustrator to create those SVG
[11:58] Adobe Illustrator to create those SVG
[11:58] Adobe Illustrator to create those SVG vector icons. So, I hope they are
[12:00] vector icons. So, I hope they are
[12:00] vector icons. So, I hope they are useful.
[12:02] useful.
[12:02] useful. For the note background, it is easy to
[12:04] For the note background, it is easy to
[12:04] For the note background, it is easy to change it to any swatch color. To avoid
[12:06] change it to any swatch color. To avoid
[12:06] change it to any swatch color. To avoid more bugs, I made it apply when
[12:08] more bugs, I made it apply when
[12:08] more bugs, I made it apply when selected. If you need more colors, you
[12:11] selected. If you need more colors, you
[12:11] selected. If you need more colors, you can get them from here.
[12:12] can get them from here.
[12:12] can get them from here. It works kind of like Photoshop where
[12:14] It works kind of like Photoshop where
[12:14] It works kind of like Photoshop where you select the color you want or add the
[12:16] you select the color you want or add the
[12:16] you select the color you want or add the color code so you can make your notes
[12:18] color code so you can make your notes
[12:18] color code so you can make your notes look how you like.
[12:20] look how you like.
[12:20] look how you like. I also changed how buttons work. Now you
[12:22] I also changed how buttons work. Now you
[12:22] I also changed how buttons work. Now you can select the button type from here,
[12:24] can select the button type from here,
[12:24] can select the button type from here, change the text on the button, add a
[12:26] change the text on the button, add a
[12:26] change the text on the button, add a link, and enable or disable the size
[12:29] link, and enable or disable the size
[12:29] link, and enable or disable the size hint for when you have models. Then you
[12:32] hint for when you have models. Then you
[12:32] hint for when you have models. Then you can insert nice buttons that people can
[12:34] can insert nice buttons that people can
[12:34] can insert nice buttons that people can click to download the models.
[12:36] click to download the models.
[12:36] click to download the models. Another useful thing is that you can
[12:38] Another useful thing is that you can
[12:38] Another useful thing is that you can edit the button after. There is a little
[12:40] edit the button after. There is a little
[12:40] edit the button after. There is a little pencil icon and then you can change it
[12:43] pencil icon and then you can change it
[12:43] pencil icon and then you can change it to a different color, change the icon,
[12:46] to a different color, change the icon,
[12:46] to a different color, change the icon, and update the button.
[12:47] and update the button.
[12:47] and update the button. So, all my workflows will now have that
[12:49] So, all my workflows will now have that
[12:50] So, all my workflows will now have that note to make it easier for you to get
[12:51] note to make it easier for you to get
[12:51] note to make it easier for you to get everything you need for a workflow.
[12:54] everything you need for a workflow.
[12:54] everything you need for a workflow. Then you can add the folder location
[12:56] Then you can add the folder location
[12:56] Then you can add the folder location suggestion for the models. If I use this
[12:58] suggestion for the models. If I use this
[12:58] suggestion for the models. If I use this button, you can see it will insert a
[13:00] button, you can see it will insert a
[13:00] button, you can see it will insert a folder followed by the ComfyUI model
[13:03] folder followed by the ComfyUI model
[13:03] folder followed by the ComfyUI model location.
[13:04] location.
[13:04] location. You can add it in any color you want,
[13:06] You can add it in any color you want,
[13:06] You can add it in any color you want, then change the path that suggests the
[13:08] then change the path that suggests the
[13:08] then change the path that suggests the folder location for the models.
[13:11] folder location for the models.
[13:11] folder location for the models. I found it quite useful and fast to add
[13:13] I found it quite useful and fast to add
[13:13] I found it quite useful and fast to add inside the note. Then I did the same for
[13:15] inside the note. Then I did the same for
[13:15] inside the note. Then I did the same for the grid. Now it has its own colors and
[13:18] the grid. Now it has its own colors and
[13:18] the grid. Now it has its own colors and I can change the color of the header,
[13:19] I can change the color of the header,
[13:19] I can change the color of the header, too, if it is enabled. Then you can type
[13:22] too, if it is enabled. Then you can type
[13:22] too, if it is enabled. Then you can type inside that grid easily, similar to how
[13:25] inside that grid easily, similar to how
[13:25] inside that grid easily, similar to how you type in Excel.
[13:26] you type in Excel.
[13:26] you type in Excel. After you save, you need to adjust the
[13:29] After you save, you need to adjust the
[13:29] After you save, you need to adjust the note so it fits whatever you are trying
[13:30] note so it fits whatever you are trying
[13:30] note so it fits whatever you are trying to place inside the note. I like to
[13:33] to place inside the note. I like to
[13:33] to place inside the note. I like to resize it so it does not show a
[13:34] resize it so it does not show a
[13:34] resize it so it does not show a scrollbar on the side.
[13:36] scrollbar on the side.
[13:36] scrollbar on the side. You can change the title, so it really
[13:39] You can change the title, so it really
[13:39] You can change the title, so it really becomes a personalized note.
[13:41] becomes a personalized note.
[13:41] becomes a personalized note. You can also change the color from here,
[13:43] You can also change the color from here,
[13:43] You can also change the color from here, but I recommend using the settings for
[13:45] but I recommend using the settings for
[13:45] but I recommend using the settings for that to get a custom color that looks
[13:47] that to get a custom color that looks
[13:47] that to get a custom color that looks nice. And so you can see what the
[13:49] nice. And so you can see what the
[13:49] nice. And so you can see what the background looks like when you add your
[13:50] background looks like when you add your
[13:50] background looks like when you add your text. For more help with the note node,
[13:53] text. For more help with the note node,
[13:53] text. For more help with the note node, you can check the help button that
[13:55] you can check the help button that
[13:55] you can check the help button that explains what each icon does. So make
[13:57] explains what each icon does. So make
[13:57] explains what each icon does. So make sure you check that.
[13:59] sure you check that.
[13:59] sure you check that. You can also see how the code is used if
[14:00] You can also see how the code is used if
[14:01] You can also see how the code is used if you prefer adding it that way, but it
[14:03] you prefer adding it that way, but it
[14:03] you prefer adding it that way, but it should be much easier visually.
[14:05] should be much easier visually.
[14:05] should be much easier visually. If you decide to use code, you can see
[14:07] If you decide to use code, you can see
[14:07] If you decide to use code, you can see how it looks here. And you can even
[14:09] how it looks here. And you can even
[14:09] how it looks here. And you can even create a custom GPT that generates that
[14:11] create a custom GPT that generates that
[14:11] create a custom GPT that generates that format for you.
[14:13] format for you.
[14:13] format for you. I added a text formula inside the custom
[14:15] I added a text formula inside the custom
[14:15] I added a text formula inside the custom nodes folder in the assets folder that
[14:18] nodes folder in the assets folder that
[14:18] nodes folder in the assets folder that you can use with chat GPT or Gemini to
[14:21] you can use with chat GPT or Gemini to
[14:21] you can use with chat GPT or Gemini to generate that format. Then you can
[14:24] generate that format. Then you can
[14:24] generate that format. Then you can preview it and save the note. And that
[14:26] preview it and save the note. And that
[14:26] preview it and save the note. And that is all for the note node.
[14:28] is all for the note node.
[14:28] is all for the note node. Now, let me show you a new node that is
[14:30] Now, let me show you a new node that is
[14:30] Now, let me show you a new node that is more front end based. It is not
[14:32] more front end based. It is not
[14:32] more front end based. It is not something you add to the workflow, it is
[14:34] something you add to the workflow, it is
[14:34] something you add to the workflow, it is something you activate from the
[14:35] something you activate from the
[14:35] something you activate from the interface.
[14:37] interface.
[14:37] interface. You should see this icon on the top bar
[14:39] You should see this icon on the top bar
[14:39] You should see this icon on the top bar near the manager.
[14:40] near the manager.
[14:40] near the manager. That is the align PixAroma tool.
[14:43] That is the align PixAroma tool.
[14:43] That is the align PixAroma tool. If you click on it, it becomes activated
[14:45] If you click on it, it becomes activated
[14:45] If you click on it, it becomes activated and turns orange.
[14:47] and turns orange.
[14:47] and turns orange. Now, when I move a node, I get little
[14:49] Now, when I move a node, I get little
[14:49] Now, when I move a node, I get little guidelines similar to Photoshop and
[14:51] guidelines similar to Photoshop and
[14:51] guidelines similar to Photoshop and other software, so I can see when the
[14:53] other software, so I can see when the
[14:54] other software, so I can see when the edge of a node is aligned with another
[14:55] edge of a node is aligned with another
[14:56] edge of a node is aligned with another node. You can also zoom in for more
[14:58] node. You can also zoom in for more
[14:58] node. You can also zoom in for more precise control. And you will get a
[15:00] precise control. And you will get a
[15:00] precise control. And you will get a little snap and that orange line when it
[15:02] little snap and that orange line when it
[15:02] little snap and that orange line when it is aligned.
[15:04] is aligned.
[15:04] is aligned. The same thing works for the center of
[15:05] The same thing works for the center of
[15:05] The same thing works for the center of the node and also when resizing a node.
[15:08] the node and also when resizing a node.
[15:08] the node and also when resizing a node. For example, if I select the corner of
[15:10] For example, if I select the corner of
[15:10] For example, if I select the corner of this K sampler node and drag it, you can
[15:13] this K sampler node and drag it, you can
[15:13] this K sampler node and drag it, you can see the guides when it aligns with other
[15:15] see the guides when it aligns with other
[15:15] see the guides when it aligns with other nodes. Again, if there are too many
[15:18] nodes. Again, if there are too many
[15:18] nodes. Again, if there are too many nodes, it might be harder to align, so
[15:20] nodes, it might be harder to align, so
[15:21] nodes, it might be harder to align, so zooming in helps a lot. But, I think it
[15:23] zooming in helps a lot. But, I think it
[15:23] zooming in helps a lot. But, I think it is quite a useful tool.
[15:25] is quite a useful tool.
[15:25] is quite a useful tool. I usually keep it active only when I
[15:27] I usually keep it active only when I
[15:27] I usually keep it active only when I want to align nodes. The rest of the
[15:30] want to align nodes. The rest of the
[15:30] want to align nodes. The rest of the time I keep it disabled, so it does not
[15:31] time I keep it disabled, so it does not
[15:32] time I keep it disabled, so it does not keep flashing non-stop. I also added
[15:34] keep flashing non-stop. I also added
[15:34] keep flashing non-stop. I also added some more settings in the settings menu.
[15:37] some more settings in the settings menu.
[15:37] some more settings in the settings menu. Look for Pixel Aroma there, and you will
[15:39] Look for Pixel Aroma there, and you will
[15:39] Look for Pixel Aroma there, and you will see that you can turn the align tool on
[15:41] see that you can turn the align tool on
[15:41] see that you can turn the align tool on and off from the settings as well.
[15:43] and off from the settings as well.
[15:43] and off from the settings as well. You also have some settings for snap
[15:45] You also have some settings for snap
[15:45] You also have some settings for snap distance, which depends on the screen,
[15:47] distance, which depends on the screen,
[15:47] distance, which depends on the screen, but usually it works fine with the
[15:49] but usually it works fine with the
[15:49] but usually it works fine with the default settings, and I just zoom in for
[15:51] default settings, and I just zoom in for
[15:51] default settings, and I just zoom in for more control.
[15:53] more control.
[15:53] more control. If the align tool is active and you want
[15:55] If the align tool is active and you want
[15:55] If the align tool is active and you want to bypass it temporarily, you can hold
[15:57] to bypass it temporarily, you can hold
[15:57] to bypass it temporarily, you can hold shift and it will ignore the align tool
[16:00] shift and it will ignore the align tool
[16:00] shift and it will ignore the align tool until you release the shift key.
[16:02] until you release the shift key.
[16:02] until you release the shift key. So, play around with it and see if it
[16:04] So, play around with it and see if it
[16:04] So, play around with it and see if it helps, and turn it off when you are not
[16:06] helps, and turn it off when you are not
[16:06] helps, and turn it off when you are not using it.
[16:07] using it.
[16:07] using it. I also added a small update to the image
[16:10] I also added a small update to the image
[16:10] I also added a small update to the image composer.
[16:11] composer.
[16:11] composer. Let me add a node really quick, then
[16:13] Let me add a node really quick, then
[16:13] Let me add a node really quick, then upload an image.
[16:16] In the transform tool, you now also have
[16:18] In the transform tool, you now also have
[16:18] In the transform tool, you now also have a blur slider. Some people asked for
[16:21] a blur slider. Some people asked for
[16:21] a blur slider. Some people asked for this blur option, so I hope it is
[16:23] this blur option, so I hope it is
[16:23] this blur option, so I hope it is helpful.
[16:24] helpful.
[16:24] helpful. Make sure you check the GitHub page for
[16:25] Make sure you check the GitHub page for
[16:25] Make sure you check the GitHub page for Pixel Aroma nodes. Maybe give it a star
[16:28] Pixel Aroma nodes. Maybe give it a star
[16:28] Pixel Aroma nodes. Maybe give it a star if you like the project. Scroll down
[16:30] if you like the project. Scroll down
[16:30] if you like the project. Scroll down until you find the change log, and
[16:32] until you find the change log, and
[16:32] until you find the change log, and usually there you can see what bugs I
[16:34] usually there you can see what bugs I
[16:34] usually there you can see what bugs I fixed and what new nodes I added.
[16:37] fixed and what new nodes I added.
[16:37] fixed and what new nodes I added. It is really a lot of work. I do all of
[16:40] It is really a lot of work. I do all of
[16:40] It is really a lot of work. I do all of this with Claude desktop, and sometimes
[16:42] this with Claude desktop, and sometimes
[16:42] this with Claude desktop, and sometimes it can be difficult if you do not know
[16:44] it can be difficult if you do not know
[16:44] it can be difficult if you do not know coding because you need to explain to
[16:45] coding because you need to explain to
[16:45] coding because you need to explain to the AI exactly what you want. It can
[16:48] the AI exactly what you want. It can
[16:48] the AI exactly what you want. It can also use different terms for some things
[16:50] also use different terms for some things
[16:50] also use different terms for some things and misunderstand what you mean.
[16:53] and misunderstand what you mean.
[16:53] and misunderstand what you mean. Sometimes I spend half a day trying to
[16:55] Sometimes I spend half a day trying to
[16:55] Sometimes I spend half a day trying to fix a bug that is so deep that it is
[16:57] fix a bug that is so deep that it is
[16:57] fix a bug that is so deep that it is hard even for the AI to find it. So,
[17:00] hard even for the AI to find it. So,
[17:00] hard even for the AI to find it. So, after every new thing I add, I have to
[17:02] after every new thing I add, I have to
[17:02] after every new thing I add, I have to test it, then explain what needs to
[17:05] test it, then explain what needs to
[17:05] test it, then explain what needs to change, and test it again.
[17:07] change, and test it again.
[17:07] change, and test it again. Sometimes it even thinks for 10 minutes
[17:09] Sometimes it even thinks for 10 minutes
[17:09] Sometimes it even thinks for 10 minutes trying to figure out how to fix a bug,
[17:11] trying to figure out how to fix a bug,
[17:11] trying to figure out how to fix a bug, so it is quite time-consuming.
[17:13] so it is quite time-consuming.
[17:13] so it is quite time-consuming. But, I hope these nodes help you.
[17:16] But, I hope these nodes help you.
[17:16] But, I hope these nodes help you. I forgot to show you something in the
[17:17] I forgot to show you something in the
[17:17] I forgot to show you something in the preview image node.
[17:19] preview image node.
[17:19] preview image node. If you generate multiple images at once
[17:21] If you generate multiple images at once
[17:21] If you generate multiple images at once in batches, keep in mind that it will
[17:23] in batches, keep in mind that it will
[17:23] in batches, keep in mind that it will need more VRAM for that. So, if I want
[17:26] need more VRAM for that. So, if I want
[17:26] need more VRAM for that. So, if I want to generate three images, and let me run
[17:28] to generate three images, and let me run
[17:29] to generate three images, and let me run the workflow, I can see all three images
[17:31] the workflow, I can see all three images
[17:31] the workflow, I can see all three images inside the node. You can set it before
[17:34] inside the node. You can set it before
[17:34] inside the node. You can set it before you run to preview from here. Then click
[17:36] you run to preview from here. Then click
[17:36] you run to preview from here. Then click on an image to see it larger, and you
[17:39] on an image to see it larger, and you
[17:39] on an image to see it larger, and you can close it from here as well.
[17:41] can close it from here as well.
[17:41] can close it from here as well. So, if you like image three, you can
[17:43] So, if you like image three, you can
[17:43] So, if you like image three, you can save only that image using the buttons
[17:45] save only that image using the buttons
[17:45] save only that image using the buttons if you want.
[17:46] if you want.
[17:46] if you want. Also, while you have an image selected,
[17:49] Also, while you have an image selected,
[17:49] Also, while you have an image selected, if you click on it again, or use the
[17:52] if you click on it again, or use the
[17:52] if you click on it again, or use the left and right arrow keys, you can
[17:54] left and right arrow keys, you can
[17:54] left and right arrow keys, you can navigate to the next image.
[17:56] navigate to the next image.
[17:56] navigate to the next image. That is all. Now, I need some sleep.
[18:00] That is all. Now, I need some sleep.
[18:00] That is all. Now, I need some sleep. That is all for today. [music]
[18:02] That is all for today. [music]
[18:02] That is all for today. [music] Thank you, legends, and everyone who
[18:04] Thank you, legends, and everyone who
[18:05] Thank you, legends, and everyone who subscribed to the [singing] membership.
[18:07] subscribed to the [singing] membership.
[18:07] subscribed to the [singing] membership. I hope you enjoyed today's video.
[18:09] I hope you enjoyed today's video.
[18:09] I hope you enjoyed today's video. [music]
[18:11] [music]
[18:11] [music] Leave a like and a comment to help with
[18:14] Leave a like and a comment to help with
[18:14] Leave a like and a comment to help with the YouTube algorithm. [music]
[18:17] the YouTube algorithm. [music]
[18:17] the YouTube algorithm. [music] Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-4zsmwtf3` — delete when done._
