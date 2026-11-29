[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-p2_b2y4x
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=mlpAQOCoy1E
- **Title:** How to Outpaint in ComfyUI + New Control Panel, Run Log & Text Join (Ep27)
- **Uploader:** pixaroma
- **Duration:** 21:40 (1300.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1112 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Welcome back to another Comfy UI
[00:02] Welcome back to another Comfy UI
[00:02] Welcome back to another Comfy UI episode. Today I'm sharing a workflow
[00:04] episode. Today I'm sharing a workflow
[00:04] episode. Today I'm sharing a workflow that many of you have been asking for.
[00:06] that many of you have been asking for.
[00:06] that many of you have been asking for. It lets you outpaint an image in one or
[00:09] It lets you outpaint an image in one or
[00:09] It lets you outpaint an image in one or multiple directions while keeping the
[00:11] multiple directions while keeping the
[00:11] multiple directions while keeping the original image completely intact. We'll
[00:13] original image completely intact. We'll
[00:13] original image completely intact. We'll also look at some exciting node updates,
[00:16] also look at some exciting node updates,
[00:16] also look at some exciting node updates, including the new control panel, plus a
[00:18] including the new control panel, plus a
[00:18] including the new control panel, plus a few other useful features you won't want
[00:20] few other useful features you won't want
[00:20] few other useful features you won't want to miss. Let's jump in. To get access to
[00:23] to miss. Let's jump in. To get access to
[00:23] to miss. Let's jump in. To get access to the latest nodes, you need to update
[00:25] the latest nodes, you need to update
[00:25] the latest nodes, you need to update either the easy installer or manually
[00:27] either the easy installer or manually
[00:27] either the easy installer or manually update using Git. I am adding a version
[00:30] update using Git. I am adding a version
[00:30] update using Git. I am adding a version check node here so we can see what
[00:32] check node here so we can see what
[00:32] check node here so we can see what version of Comfy UI I have at the time
[00:34] version of Comfy UI I have at the time
[00:34] version of Comfy UI I have at the time of recording and what version of the
[00:35] of recording and what version of the
[00:35] of recording and what version of the Pixaroma nodes I have. You should have
[00:38] Pixaroma nodes I have. You should have
[00:38] Pixaroma nodes I have. You should have at least these versions or newer. Get
[00:41] at least these versions or newer. Get
[00:41] at least these versions or newer. Get the workflow for free. Then you can
[00:43] the workflow for free. Then you can
[00:43] the workflow for free. Then you can download the models and test it. All the
[00:45] download the models and test it. All the
[00:45] download the models and test it. All the information you need is in this Pixaroma
[00:47] information you need is in this Pixaroma
[00:47] information you need is in this Pixaroma note. I am using Flux Klein 9B for this
[00:50] note. I am using Flux Klein 9B for this
[00:50] note. I am using Flux Klein 9B for this workflow. So you can download either the
[00:53] workflow. So you can download either the
[00:53] workflow. So you can download either the FP8 or the int8 model. I use the int8
[00:57] FP8 or the int8 model. I use the int8
[00:57] FP8 or the int8 model. I use the int8 version because it is faster on my PC.
[01:00] version because it is faster on my PC.
[01:00] version because it is faster on my PC. Make sure you select the version you
[01:01] Make sure you select the version you
[01:01] Make sure you select the version you want to use in this node. I put them
[01:03] want to use in this node. I put them
[01:03] want to use in this node. I put them inside the flux 2 folder. For the load
[01:06] inside the flux 2 folder. For the load
[01:06] inside the flux 2 folder. For the load clip node, download this model if you do
[01:08] clip node, download this model if you do
[01:08] clip node, download this model if you do not already have it and place it in the
[01:10] not already have it and place it in the
[01:10] not already have it and place it in the text encoders folder. Next is the Laura
[01:13] text encoders folder. Next is the Laura
[01:13] text encoders folder. Next is the Laura I trained for outpainting. Download it
[01:15] I trained for outpainting. Download it
[01:15] I trained for outpainting. Download it into the Laura's folder and place it
[01:17] into the Laura's folder and place it
[01:17] into the Laura's folder and place it inside the Klein 9B folder. The last
[01:20] inside the Klein 9B folder. The last
[01:20] inside the Klein 9B folder. The last model is the VAE, which goes into the
[01:22] model is the VAE, which goes into the
[01:22] model is the VAE, which goes into the VAE folder. Press the R key to refresh
[01:25] VAE folder. Press the R key to refresh
[01:25] VAE folder. Press the R key to refresh the node definition. So you can select
[01:27] the node definition. So you can select
[01:27] the node definition. So you can select the models in the nodes. No extra custom
[01:30] the models in the nodes. No extra custom
[01:30] the models in the nodes. No extra custom nodes are needed. Only the Pixaroma
[01:32] nodes are needed. Only the Pixaroma
[01:32] nodes are needed. Only the Pixaroma nodes and you should already have them
[01:34] nodes and you should already have them
[01:34] nodes and you should already have them because without them you would not even
[01:35] because without them you would not even
[01:35] because without them you would not even be able to read this note. Now let me
[01:38] be able to read this note. Now let me
[01:38] be able to read this note. Now let me show you the workflow. It is a Flux
[01:40] show you the workflow. It is a Flux
[01:40] show you the workflow. It is a Flux Klein 9B workflow with a few extra nodes
[01:42] Klein 9B workflow with a few extra nodes
[01:42] Klein 9B workflow with a few extra nodes that let us do some nice outpainting.
[01:44] that let us do some nice outpainting.
[01:44] that let us do some nice outpainting. Let me run the workflow so you can see
[01:46] Let me run the workflow so you can see
[01:46] Let me run the workflow so you can see what it does. I have this image compare
[01:48] what it does. I have this image compare
[01:48] what it does. I have this image compare node here so I can compare the before
[01:50] node here so I can compare the before
[01:50] node here so I can compare the before and after results. I started with a
[01:53] and after results. I started with a
[01:53] and after results. I started with a square image and now I have a landscape
[01:55] square image and now I have a landscape
[01:55] square image and now I have a landscape image. Look how nicely it outpainted the
[01:58] image. Look how nicely it outpainted the
[01:58] image. Look how nicely it outpainted the image while keeping the original image
[02:00] image while keeping the original image
[02:00] image while keeping the original image completely intact. My nodes paste the
[02:03] completely intact. My nodes paste the
[02:03] completely intact. My nodes paste the original image back over the generated
[02:05] original image back over the generated
[02:05] original image back over the generated image and slightly blur the edges so
[02:07] image and slightly blur the edges so
[02:07] image and slightly blur the edges so everything blends together nicely. It
[02:09] everything blends together nicely. It
[02:09] everything blends together nicely. It works great in most cases without
[02:11] works great in most cases without
[02:11] works great in most cases without changing any settings or even adjusting
[02:13] changing any settings or even adjusting
[02:13] changing any settings or even adjusting the prompt. All of this is possible
[02:15] the prompt. All of this is possible
[02:16] the prompt. All of this is possible because of the Laura I trained and this
[02:17] because of the Laura I trained and this
[02:17] because of the Laura I trained and this outpaint node which lets me add gray
[02:19] outpaint node which lets me add gray
[02:19] outpaint node which lets me add gray bars. The Laura was trained on image
[02:22] bars. The Laura was trained on image
[02:22] bars. The Laura was trained on image pairs where the input had gray bars and
[02:24] pairs where the input had gray bars and
[02:24] pairs where the input had gray bars and the target was the fully outpainted
[02:26] the target was the fully outpainted
[02:26] the target was the fully outpainted version. So it learned how to naturally
[02:28] version. So it learned how to naturally
[02:28] version. So it learned how to naturally extend the image into those gray areas.
[02:31] extend the image into those gray areas.
[02:31] extend the image into those gray areas. Let me quickly explain the settings of
[02:33] Let me quickly explain the settings of
[02:33] Let me quickly explain the settings of this node. You can add the gray bars
[02:35] this node. You can add the gray bars
[02:35] this node. You can add the gray bars either by ratio, so the node
[02:37] either by ratio, so the node
[02:37] either by ratio, so the node automatically calculates the sizes and
[02:40] automatically calculates the sizes and
[02:40] automatically calculates the sizes and adds gray bars wherever they are needed
[02:42] adds gray bars wherever they are needed
[02:42] adds gray bars wherever they are needed to match that ratio, or you can choose
[02:44] to match that ratio, or you can choose
[02:44] to match that ratio, or you can choose which sides you want to extend and
[02:46] which sides you want to extend and
[02:46] which sides you want to extend and exactly how much gray area you want to
[02:48] exactly how much gray area you want to
[02:48] exactly how much gray area you want to add. If I hover over any edge, you can
[02:51] add. If I hover over any edge, you can
[02:51] add. If I hover over any edge, you can see these arrows. I can drag them to add
[02:53] see these arrows. I can drag them to add
[02:53] see these arrows. I can drag them to add as much gray as I want. I can do the
[02:56] as much gray as I want. I can do the
[02:56] as much gray as I want. I can do the same for the bottom, maybe add some on
[02:58] same for the bottom, maybe add some on
[02:58] same for the bottom, maybe add some on the left, and I can also add some at the
[03:00] the left, and I can also add some at the
[03:00] the left, and I can also add some at the top if I want, but maybe I'll leave the
[03:02] top if I want, but maybe I'll leave the
[03:02] top if I want, but maybe I'll leave the top unchanged. Let's run it and see how
[03:04] top unchanged. Let's run it and see how
[03:04] top unchanged. Let's run it and see how it outpaints those areas. Now, the flux
[03:07] it outpaints those areas. Now, the flux
[03:07] it outpaints those areas. Now, the flux workflow generates a normal image, but
[03:10] workflow generates a normal image, but
[03:10] workflow generates a normal image, but as we know, AI generated images are
[03:12] as we know, AI generated images are
[03:12] as we know, AI generated images are usually a little different from the
[03:14] usually a little different from the
[03:14] usually a little different from the original. That's why I have this
[03:15] original. That's why I have this
[03:15] original. That's why I have this outpaint stitch node connected to the
[03:17] outpaint stitch node connected to the
[03:17] outpaint stitch node connected to the outpaint node. It takes the information
[03:20] outpaint node. It takes the information
[03:20] outpaint node. It takes the information about the gray areas we added, creates a
[03:22] about the gray areas we added, creates a
[03:22] about the gray areas we added, creates a mask, keeps the original image, and only
[03:25] mask, keeps the original image, and only
[03:25] mask, keeps the original image, and only uses the generated image where the gray
[03:27] uses the generated image where the gray
[03:27] uses the generated image where the gray areas were. You can see that the gray
[03:29] areas were. You can see that the gray
[03:29] areas were. You can see that the gray areas have now been outpainted. The
[03:31] areas have now been outpainted. The
[03:31] areas have now been outpainted. The image is identical except for those
[03:33] image is identical except for those
[03:33] image is identical except for those extended areas. It might look slightly
[03:36] extended areas. It might look slightly
[03:36] extended areas. It might look slightly different in size because the image has
[03:37] different in size because the image has
[03:38] different in size because the image has to use certain dimensions for Flux Klein
[03:40] to use certain dimensions for Flux Klein
[03:40] to use certain dimensions for Flux Klein to work properly. The outpaint stitch
[03:42] to work properly. The outpaint stitch
[03:42] to work properly. The outpaint stitch node pastes the original image back in
[03:44] node pastes the original image back in
[03:44] node pastes the original image back in and adds the generated content only
[03:47] and adds the generated content only
[03:47] and adds the generated content only where needed. Because of that, the
[03:49] where needed. Because of that, the
[03:49] where needed. Because of that, the generated image and the image with the
[03:51] generated image and the image with the
[03:51] generated image and the image with the gray bars are not always exactly the
[03:54] gray bars are not always exactly the
[03:54] gray bars are not always exactly the same size. In this case, the generated
[03:57] same size. In this case, the generated
[03:57] same size. In this case, the generated image is slightly larger because the
[03:59] image is slightly larger because the
[03:59] image is slightly larger because the image with the gray bars had to be
[04:00] image with the gray bars had to be
[04:00] image with the gray bars had to be resized to fit within the 1.5 megapixel
[04:04] resized to fit within the 1.5 megapixel
[04:04] resized to fit within the 1.5 megapixel limit. If you increase it to 2 or 3
[04:06] limit. If you increase it to 2 or 3
[04:06] limit. If you increase it to 2 or 3 megapixels, it will be slower and you
[04:08] megapixels, it will be slower and you
[04:08] megapixels, it will be slower and you may start getting alignment errors where
[04:10] may start getting alignment errors where
[04:10] may start getting alignment errors where the generated content no longer matches
[04:12] the generated content no longer matches
[04:12] the generated content no longer matches perfectly. In my testing, one or 1.5
[04:16] perfectly. In my testing, one or 1.5
[04:16] perfectly. In my testing, one or 1.5 megapixels gave the best results. I also
[04:19] megapixels gave the best results. I also
[04:19] megapixels gave the best results. I also added a settings button. From here, you
[04:22] added a settings button. From here, you
[04:22] added a settings button. From here, you can add or remove ratios from the node.
[04:25] can add or remove ratios from the node.
[04:25] can add or remove ratios from the node. Let me switch to ratio mode. You can
[04:27] Let me switch to ratio mode. You can
[04:27] Let me switch to ratio mode. You can have up to six ratios so the node stays
[04:30] have up to six ratios so the node stays
[04:30] have up to six ratios so the node stays clean and easy to use. I can remove any
[04:32] clean and easy to use. I can remove any
[04:32] clean and easy to use. I can remove any of these and add the ones I want. I
[04:35] of these and add the ones I want. I
[04:35] of these and add the ones I want. I included the most popular ratios by
[04:37] included the most popular ratios by
[04:37] included the most popular ratios by default, but if you need a different
[04:38] default, but if you need a different
[04:38] default, but if you need a different one, you can always use the buy side
[04:41] one, you can always use the buy side
[04:41] one, you can always use the buy side mode and enter any size you want. You
[04:43] mode and enter any size you want. You
[04:43] mode and enter any size you want. You also have the option to add different
[04:45] also have the option to add different
[04:45] also have the option to add different megapixel sizes in case new models
[04:47] megapixel sizes in case new models
[04:47] megapixel sizes in case new models appear in the future that work better at
[04:49] appear in the future that work better at
[04:49] appear in the future that work better at different resolutions. For example, I
[04:52] different resolutions. For example, I
[04:52] different resolutions. For example, I can remove the 2 megapixel option and
[04:54] can remove the 2 megapixel option and
[04:54] can remove the 2 megapixel option and add a 3 megapixel option instead, and it
[04:57] add a 3 megapixel option instead, and it
[04:57] add a 3 megapixel option instead, and it will appear in the list. For the snap to
[05:00] will appear in the list. For the snap to
[05:00] will appear in the list. For the snap to multiple setting, I use 16 because it
[05:02] multiple setting, I use 16 because it
[05:02] multiple setting, I use 16 because it works better with the flux clin model
[05:04] works better with the flux clin model
[05:04] works better with the flux clin model from what I have tested. Even when you
[05:06] from what I have tested. Even when you
[05:06] from what I have tested. Even when you drag the sides and add custom gray bars
[05:08] drag the sides and add custom gray bars
[05:08] drag the sides and add custom gray bars manually, the node will round the values
[05:10] manually, the node will round the values
[05:10] manually, the node will round the values to the nearest multiple of 16. So it
[05:13] to the nearest multiple of 16. So it
[05:13] to the nearest multiple of 16. So it works better with this model. So in most
[05:16] works better with this model. So in most
[05:16] works better with this model. So in most cases, you just choose the ratio you
[05:18] cases, you just choose the ratio you
[05:18] cases, you just choose the ratio you want, click run, and the model should
[05:20] want, click run, and the model should
[05:20] want, click run, and the model should fill those gray areas with matching
[05:22] fill those gray areas with matching
[05:22] fill those gray areas with matching content. Now, let me talk about the new
[05:25] content. Now, let me talk about the new
[05:25] content. Now, let me talk about the new Laura Loader Pixaroma node that I made.
[05:27] Laura Loader Pixaroma node that I made.
[05:27] Laura Loader Pixaroma node that I made. So, you can run the workflow without
[05:29] So, you can run the workflow without
[05:29] So, you can run the workflow without having to install a bunch of custom
[05:31] having to install a bunch of custom
[05:31] having to install a bunch of custom nodes. It is called Laura Loader
[05:33] nodes. It is called Laura Loader
[05:33] nodes. It is called Laura Loader Pixarroma. You click the add Laura
[05:35] Pixarroma. You click the add Laura
[05:35] Pixarroma. You click the add Laura button and can add multiple Loras. Here,
[05:38] button and can add multiple Loras. Here,
[05:38] button and can add multiple Loras. Here, you can browse for your lores. And if
[05:41] you can browse for your lores. And if
[05:41] you can browse for your lores. And if you have them organized into subfolders,
[05:43] you have them organized into subfolders,
[05:43] you have them organized into subfolders, like I usually show in my tutorials, you
[05:45] like I usually show in my tutorials, you
[05:45] like I usually show in my tutorials, you will see those subfolders as well,
[05:47] will see those subfolders as well,
[05:47] will see those subfolders as well, making it easier to choose Loris for a
[05:49] making it easier to choose Loris for a
[05:49] making it easier to choose Loris for a specific model. Once you select a Laura,
[05:52] specific model. Once you select a Laura,
[05:52] specific model. Once you select a Laura, it appears in the list. You can right
[05:54] it appears in the list. You can right
[05:54] it appears in the list. You can right click on a Laura and remove it from
[05:56] click on a Laura and remove it from
[05:56] click on a Laura and remove it from there. If you click on the Laura itself,
[05:59] there. If you click on the Laura itself,
[05:59] there. If you click on the Laura itself, it will open the subfolder where that
[06:01] it will open the subfolder where that
[06:01] it will open the subfolder where that Laura is located, assuming that other
[06:03] Laura is located, assuming that other
[06:03] Laura is located, assuming that other Loras for the same model are stored
[06:05] Loras for the same model are stored
[06:05] Loras for the same model are stored there as well. If the Laura is in a
[06:07] there as well. If the Laura is in a
[06:07] there as well. If the Laura is in a different folder, just click the back
[06:09] different folder, just click the back
[06:09] different folder, just click the back button and you will see all the
[06:11] button and you will see all the
[06:11] button and you will see all the subfolders inside the Laura's folder.
[06:13] subfolders inside the Laura's folder.
[06:13] subfolders inside the Laura's folder. Again, from there, you can choose the
[06:15] Again, from there, you can choose the
[06:15] Again, from there, you can choose the folder you want and then the Laura you
[06:17] folder you want and then the Laura you
[06:17] folder you want and then the Laura you want. So, it is quite easy to use. From
[06:20] want. So, it is quite easy to use. From
[06:20] want. So, it is quite easy to use. From here you can change the strength of the
[06:22] here you can change the strength of the
[06:22] here you can change the strength of the Laura. The default step is 0.5 but you
[06:26] Laura. The default step is 0.5 but you
[06:26] Laura. The default step is 0.5 but you can adjust that easily. Right click on
[06:28] can adjust that easily. Right click on
[06:28] can adjust that easily. Right click on the node then go to Laura loader
[06:31] the node then go to Laura loader
[06:31] the node then go to Laura loader settings. Here you can change the
[06:33] settings. Here you can change the
[06:33] settings. Here you can change the default Laura strength and here you can
[06:35] default Laura strength and here you can
[06:35] default Laura strength and here you can set the step size. For example, I can
[06:38] set the step size. For example, I can
[06:38] set the step size. For example, I can change it to 0.2. If I click done now
[06:42] change it to 0.2. If I click done now
[06:42] change it to 0.2. If I click done now when I use the arrows the value changes
[06:44] when I use the arrows the value changes
[06:44] when I use the arrows the value changes in 0.2 increments. Pretty cool, right?
[06:48] in 0.2 increments. Pretty cool, right?
[06:48] in 0.2 increments. Pretty cool, right? If you have multiple luras, you can also
[06:51] If you have multiple luras, you can also
[06:51] If you have multiple luras, you can also turn them all on or off from here. Each
[06:53] turn them all on or off from here. Each
[06:53] turn them all on or off from here. Each Laura also has an info button. Let me
[06:56] Laura also has an info button. Let me
[06:56] Laura also has an info button. Let me add another Laura. I'll select one I
[06:58] add another Laura. I'll select one I
[06:58] add another Laura. I'll select one I downloaded from Civot AI so I can show
[07:00] downloaded from Civot AI so I can show
[07:00] downloaded from Civot AI so I can show you how it works. Now, if I click info,
[07:03] you how it works. Now, if I click info,
[07:03] you how it works. Now, if I click info, you can see that some Luras, but not
[07:06] you can see that some Luras, but not
[07:06] you can see that some Luras, but not all, include trigger words inside the
[07:08] all, include trigger words inside the
[07:08] all, include trigger words inside the file. You can see it says from file,
[07:12] file. You can see it says from file,
[07:12] file. You can see it says from file, which means it found those keywords
[07:13] which means it found those keywords
[07:14] which means it found those keywords inside the actual Laura file. Those
[07:16] inside the actual Laura file. Those
[07:16] inside the actual Laura file. Those keywords were probably used in the
[07:18] keywords were probably used in the
[07:18] keywords were probably used in the captions during training. Let's say I
[07:20] captions during training. Let's say I
[07:20] captions during training. Let's say I want to select two of those keywords and
[07:22] want to select two of those keywords and
[07:22] want to select two of those keywords and click done. Those keywords are now
[07:24] click done. Those keywords are now
[07:24] click done. Those keywords are now available through the text output of
[07:25] available through the text output of
[07:26] available through the text output of this node. Let me add a show text
[07:28] this node. Let me add a show text
[07:28] this node. Let me add a show text pixaroma node so we can see the output.
[07:30] pixaroma node so we can see the output.
[07:30] pixaroma node so we can see the output. When I run the workflow, you can see
[07:32] When I run the workflow, you can see
[07:32] When I run the workflow, you can see that it outputs those trigger words. If
[07:35] that it outputs those trigger words. If
[07:35] that it outputs those trigger words. If I go back to info, I can select more
[07:37] I go back to info, I can select more
[07:37] I go back to info, I can select more keywords if I need them. Click run
[07:39] keywords if I need them. Click run
[07:39] keywords if I need them. Click run again. And now those additional keywords
[07:42] again. And now those additional keywords
[07:42] again. And now those additional keywords are included in the output. Let me go
[07:44] are included in the output. Let me go
[07:44] are included in the output. Let me go back and deselect everything. You can
[07:46] back and deselect everything. You can
[07:46] back and deselect everything. You can also use the none button to clear the
[07:48] also use the none button to clear the
[07:48] also use the none button to clear the selection. For loris that do not contain
[07:51] selection. For loris that do not contain
[07:51] selection. For loris that do not contain any trigger words, you can add your own
[07:53] any trigger words, you can add your own
[07:53] any trigger words, you can add your own custom trigger. Just click add, enter
[07:56] custom trigger. Just click add, enter
[07:56] custom trigger. Just click add, enter the trigger, and you are done. That
[07:58] the trigger, and you are done. That
[07:58] the trigger, and you are done. That trigger will now be included in the
[07:59] trigger will now be included in the
[08:00] trigger will now be included in the output. Now, let me show you what
[08:02] output. Now, let me show you what
[08:02] output. Now, let me show you what happens when you have a Laura downloaded
[08:04] happens when you have a Laura downloaded
[08:04] happens when you have a Laura downloaded from Cividai and you have not renamed
[08:06] from Cividai and you have not renamed
[08:06] from Cividai and you have not renamed the file. As long as the file name is
[08:08] the file. As long as the file name is
[08:08] the file. As long as the file name is still the same, this button can
[08:10] still the same, this button can
[08:10] still the same, this button can automatically find it on Civid AI. When
[08:13] automatically find it on Civid AI. When
[08:13] automatically find it on Civid AI. When I click it, it might say it could not
[08:15] I click it, it might say it could not
[08:15] I click it, it might say it could not reach Civid AI. If that happens, just
[08:17] reach Civid AI. If that happens, just
[08:18] reach Civid AI. If that happens, just click it again. Now you can see the
[08:19] click it again. Now you can see the
[08:20] click it again. Now you can see the green message saying it found the Laura.
[08:22] green message saying it found the Laura.
[08:22] green message saying it found the Laura. It also found the trigger word that the
[08:24] It also found the trigger word that the
[08:24] It also found the trigger word that the creator added on Civid AI, which in this
[08:26] creator added on Civid AI, which in this
[08:26] creator added on Civid AI, which in this case is this single trigger. I can
[08:29] case is this single trigger. I can
[08:29] case is this single trigger. I can select it, click done, and now that
[08:31] select it, click done, and now that
[08:31] select it, click done, and now that trigger is included in the output. If I
[08:34] trigger is included in the output. If I
[08:34] trigger is included in the output. If I go back to info, you can now see both
[08:35] go back to info, you can now see both
[08:36] go back to info, you can now see both the Civai tab and the from file tab with
[08:38] the Civai tab and the from file tab with
[08:38] the Civai tab and the from file tab with the keywords it found. The Civid AAI
[08:41] the keywords it found. The Civid AAI
[08:41] the keywords it found. The Civid AAI information is saved locally in a small
[08:43] information is saved locally in a small
[08:43] information is saved locally in a small file next to the Laura, so you do not
[08:45] file next to the Laura, so you do not
[08:45] file next to the Laura, so you do not have to query Civet AAI every time. From
[08:47] have to query Civet AAI every time. From
[08:48] have to query Civet AAI every time. From here, you can select all or none
[08:50] here, you can select all or none
[08:50] here, you can select all or none depending on what you need. If you do
[08:52] depending on what you need. If you do
[08:52] depending on what you need. If you do not want that local Civai information
[08:54] not want that local Civai information
[08:54] not want that local Civai information file saved next to the Laura, just click
[08:57] file saved next to the Laura, just click
[08:57] file saved next to the Laura, just click the erase button. It will delete that
[08:59] the erase button. It will delete that
[08:59] the erase button. It will delete that file. And now you can see that only the
[09:01] file. And now you can see that only the
[09:02] file. And now you can see that only the trigger words from the Laura file
[09:03] trigger words from the Laura file
[09:03] trigger words from the Laura file remain. That is how trigger words are
[09:05] remain. That is how trigger words are
[09:05] remain. That is how trigger words are added and removed. You can also move
[09:08] added and removed. You can also move
[09:08] added and removed. You can also move Laura's up or down by right-clicking.
[09:10] Laura's up or down by right-clicking.
[09:10] Laura's up or down by right-clicking. You can duplicate a Laura, and of
[09:12] You can duplicate a Laura, and of
[09:12] You can duplicate a Laura, and of course, you can remove any Laura. I
[09:15] course, you can remove any Laura. I
[09:15] course, you can remove any Laura. I tried to make it as easy to use as
[09:16] tried to make it as easy to use as
[09:16] tried to make it as easy to use as possible. You can also search for a
[09:18] possible. You can also search for a
[09:18] possible. You can also search for a Laura from here. That search looks
[09:21] Laura from here. That search looks
[09:21] Laura from here. That search looks through all the folders and subfolders
[09:23] through all the folders and subfolders
[09:23] through all the folders and subfolders inside your Laura's directory. Now, you
[09:25] inside your Laura's directory. Now, you
[09:25] inside your Laura's directory. Now, you might be wondering how to use those
[09:27] might be wondering how to use those
[09:27] might be wondering how to use those trigger words that this node outputs.
[09:29] trigger words that this node outputs.
[09:29] trigger words that this node outputs. You can connect them to a node like this
[09:31] You can connect them to a node like this
[09:31] You can connect them to a node like this one that I made. It has two fields, one
[09:33] one that I made. It has two fields, one
[09:33] one that I made. It has two fields, one for trigger words and one for the
[09:35] for trigger words and one for the
[09:35] for trigger words and one for the prompt. Let me set the strength back to
[09:37] prompt. Let me set the strength back to
[09:37] prompt. Let me set the strength back to one. From here, you can type your own
[09:40] one. From here, you can type your own
[09:40] one. From here, you can type your own trigger words or use the ones coming
[09:42] trigger words or use the ones coming
[09:42] trigger words or use the ones coming from the Laura loader. You simply drag
[09:44] from the Laura loader. You simply drag
[09:44] from the Laura loader. You simply drag the connection and it will automatically
[09:46] the connection and it will automatically
[09:46] the connection and it will automatically use whatever trigger words you selected.
[09:49] use whatever trigger words you selected.
[09:49] use whatever trigger words you selected. For this example, I will disconnect it
[09:51] For this example, I will disconnect it
[09:51] For this example, I will disconnect it because I want you to clearly see the
[09:53] because I want you to clearly see the
[09:53] because I want you to clearly see the trigger words being output. You can also
[09:56] trigger words being output. You can also
[09:56] trigger words being output. You can also add extra prompt text here. For example,
[09:59] add extra prompt text here. For example,
[09:59] add extra prompt text here. For example, if the outpaint generates an object you
[10:01] if the outpaint generates an object you
[10:01] if the outpaint generates an object you do not want or if you want to force a
[10:03] do not want or if you want to force a
[10:03] do not want or if you want to force a certain object to appear in the
[10:04] certain object to appear in the
[10:04] certain object to appear in the outpainted area, you can add that here.
[10:07] outpainted area, you can add that here.
[10:07] outpainted area, you can add that here. I renamed this node to trigger words and
[10:10] I renamed this node to trigger words and
[10:10] I renamed this node to trigger words and prompt. But let me show you its actual
[10:12] prompt. But let me show you its actual
[10:12] prompt. But let me show you its actual node name and how I set it up. If you
[10:14] node name and how I set it up. If you
[10:14] node name and how I set it up. If you double click on the canvas and search
[10:16] double click on the canvas and search
[10:16] double click on the canvas and search for text join, you will see three new
[10:18] for text join, you will see three new
[10:18] for text join, you will see three new nodes with two, three, and four fields
[10:21] nodes with two, three, and four fields
[10:21] nodes with two, three, and four fields that you can join together. I will
[10:23] that you can join together. I will
[10:23] that you can join together. I will select the one with two fields since I
[10:25] select the one with two fields since I
[10:25] select the one with two fields since I only need one for trigger words and one
[10:27] only need one for trigger words and one
[10:27] only need one for trigger words and one for the prompt. You can see it has text
[10:30] for the prompt. You can see it has text
[10:30] for the prompt. You can see it has text one and text two. You can type any text
[10:33] one and text two. You can type any text
[10:33] one and text two. You can type any text there, but you can also connect other
[10:35] there, but you can also connect other
[10:35] there, but you can also connect other nodes. So, the input does not have to
[10:37] nodes. So, the input does not have to
[10:37] nodes. So, the input does not have to come from the text fields. It can come
[10:39] come from the text fields. It can come
[10:39] come from the text fields. It can come from another node or even an LLM. What
[10:43] from another node or even an LLM. What
[10:43] from another node or even an LLM. What this node does is join those two fields
[10:45] this node does is join those two fields
[10:45] this node does is join those two fields into a single text output. If I add a
[10:47] into a single text output. If I add a
[10:47] into a single text output. If I add a show text node and run it, you can see I
[10:49] show text node and run it, you can see I
[10:49] show text node and run it, you can see I get the first and second text joined
[10:51] get the first and second text joined
[10:51] get the first and second text joined together with a comma as the separator.
[10:53] together with a comma as the separator.
[10:53] together with a comma as the separator. If you right click on the node and open
[10:55] If you right click on the node and open
[10:55] If you right click on the node and open the settings, you can change those
[10:57] the settings, you can change those
[10:57] the settings, you can change those labels and also choose the separator
[10:59] labels and also choose the separator
[10:59] labels and also choose the separator between the fields. Instead of text one,
[11:02] between the fields. Instead of text one,
[11:02] between the fields. Instead of text one, I can rename it to trigger words. And
[11:05] I can rename it to trigger words. And
[11:05] I can rename it to trigger words. And for the second one, prompt. When I click
[11:08] for the second one, prompt. When I click
[11:08] for the second one, prompt. When I click done, you can see those new labels on
[11:10] done, you can see those new labels on
[11:10] done, you can see those new labels on the node. Now it is much easier to
[11:13] the node. Now it is much easier to
[11:13] the node. Now it is much easier to understand what the node does. You can
[11:15] understand what the node does. You can
[11:15] understand what the node does. You can also change the node title so you can
[11:17] also change the node title so you can
[11:17] also change the node title so you can fully customize how it looks. I
[11:20] fully customize how it looks. I
[11:20] fully customize how it looks. I connected that node to the text encode
[11:22] connected that node to the text encode
[11:22] connected that node to the text encode node so the workflow can use both the
[11:24] node so the workflow can use both the
[11:24] node so the workflow can use both the trigger words and the prompt together.
[11:26] trigger words and the prompt together.
[11:26] trigger words and the prompt together. Now let me try a different image. Maybe
[11:28] Now let me try a different image. Maybe
[11:28] Now let me try a different image. Maybe I will use this bunny image. It is in
[11:31] I will use this bunny image. It is in
[11:31] I will use this bunny image. It is in portrait mode but I want to see more of
[11:33] portrait mode but I want to see more of
[11:33] portrait mode but I want to see more of the room. I can add some space to the
[11:35] the room. I can add some space to the
[11:35] the room. I can add some space to the left and change the ratio to 3:2 so I
[11:38] left and change the ratio to 3:2 so I
[11:38] left and change the ratio to 3:2 so I get a landscape image. When I run it I
[11:40] get a landscape image. When I run it I
[11:40] get a landscape image. When I run it I get the rest of the room generated. So,
[11:42] get the rest of the room generated. So,
[11:42] get the rest of the room generated. So, it did a nice job with the outpainting.
[11:45] it did a nice job with the outpainting.
[11:45] it did a nice job with the outpainting. Sometimes though, you want more control
[11:47] Sometimes though, you want more control
[11:47] Sometimes though, you want more control over what gets generated. For that, next
[11:50] over what gets generated. For that, next
[11:50] over what gets generated. For that, next to the trigger words, I can add a
[11:52] to the trigger words, I can add a
[11:52] to the trigger words, I can add a description. Just keep in mind that if
[11:54] description. Just keep in mind that if
[11:54] description. Just keep in mind that if you give it a very specific prompt and
[11:56] you give it a very specific prompt and
[11:56] you give it a very specific prompt and there is not much space available, it
[11:59] there is not much space available, it
[11:59] there is not much space available, it might affect the transition between the
[12:01] might affect the transition between the
[12:01] might affect the transition between the original image and the generated area
[12:03] original image and the generated area
[12:03] original image and the generated area because something could be placed right
[12:04] because something could be placed right
[12:04] because something could be placed right on the blurred edge. Let's say I tell it
[12:07] on the blurred edge. Let's say I tell it
[12:07] on the blurred edge. Let's say I tell it there is also a panda on the left. Then
[12:10] there is also a panda on the left. Then
[12:10] there is also a panda on the left. Then run it again. Since I use the same seed,
[12:13] run it again. Since I use the same seed,
[12:13] run it again. Since I use the same seed, the result is almost identical, but it
[12:15] the result is almost identical, but it
[12:15] the result is almost identical, but it replaced the teddy bear with some kind
[12:16] replaced the teddy bear with some kind
[12:16] replaced the teddy bear with some kind of panda. I want the panda to be bigger.
[12:19] of panda. I want the panda to be bigger.
[12:19] of panda. I want the panda to be bigger. So, I will update the prompt and mention
[12:21] So, I will update the prompt and mention
[12:21] So, I will update the prompt and mention that it is a large panda on the left.
[12:24] that it is a large panda on the left.
[12:24] that it is a large panda on the left. Now, look at the result. We have a big
[12:26] Now, look at the result. We have a big
[12:26] Now, look at the result. We have a big panda on the left. It had enough room to
[12:28] panda on the left. It had enough room to
[12:28] panda on the left. It had enough room to generate it. So, in this case, it worked
[12:31] generate it. So, in this case, it worked
[12:31] generate it. So, in this case, it worked really well. Just do not forget to
[12:33] really well. Just do not forget to
[12:33] really well. Just do not forget to remove that prompt afterward. Otherwise,
[12:35] remove that prompt afterward. Otherwise,
[12:35] remove that prompt afterward. Otherwise, you might end up with a panda appearing
[12:37] you might end up with a panda appearing
[12:37] you might end up with a panda appearing in every scene. You might have also
[12:39] in every scene. You might have also
[12:39] in every scene. You might have also noticed a new node called load image
[12:41] noticed a new node called load image
[12:41] noticed a new node called load image mini pixaroma. This is a more compact
[12:44] mini pixaroma. This is a more compact
[12:44] mini pixaroma. This is a more compact version of the load image node that I
[12:46] version of the load image node that I
[12:46] version of the load image node that I made previously. So you can use it to
[12:48] made previously. So you can use it to
[12:48] made previously. So you can use it to save some space in your workflow. All
[12:50] save some space in your workflow. All
[12:50] save some space in your workflow. All the settings are now inside this
[12:52] the settings are now inside this
[12:52] the settings are now inside this settings button where you can access the
[12:54] settings button where you can access the
[12:54] settings button where you can access the same options as before. It also has this
[12:56] same options as before. It also has this
[12:56] same options as before. It also has this image info output and I made a new node
[12:59] image info output and I made a new node
[12:59] image info output and I made a new node that can connect to it if you want
[13:00] that can connect to it if you want
[13:00] that can connect to it if you want access to more outputs. Check the help
[13:02] access to more outputs. Check the help
[13:02] access to more outputs. Check the help or ask on Discord if you have any
[13:04] or ask on Discord if you have any
[13:04] or ask on Discord if you have any questions. It also has this paste
[13:06] questions. It also has this paste
[13:06] questions. It also has this paste button. So, if you have an image copied
[13:08] button. So, if you have an image copied
[13:08] button. So, if you have an image copied to your clipboard, you can paste it
[13:10] to your clipboard, you can paste it
[13:10] to your clipboard, you can paste it directly into the node. Let me do a few
[13:13] directly into the node. Let me do a few
[13:13] directly into the node. Let me do a few more outpainting tests. Maybe with this
[13:15] more outpainting tests. Maybe with this
[13:15] more outpainting tests. Maybe with this dancer image, it already has a vignette,
[13:18] dancer image, it already has a vignette,
[13:18] dancer image, it already has a vignette, so let's see if it can create an even
[13:19] so let's see if it can create an even
[13:19] so let's see if it can create an even better transition. I will switch it to a
[13:22] better transition. I will switch it to a
[13:22] better transition. I will switch it to a landscape ratio, add some gray bars on
[13:24] landscape ratio, add some gray bars on
[13:24] landscape ratio, add some gray bars on the sides, and run the workflow.
[13:27] the sides, and run the workflow.
[13:27] the sides, and run the workflow. Sometimes you can see the transition
[13:29] Sometimes you can see the transition
[13:29] Sometimes you can see the transition edge between the original image and the
[13:30] edge between the original image and the
[13:30] edge between the original image and the newly generated one. In some cases, it
[13:33] newly generated one. In some cases, it
[13:33] newly generated one. In some cases, it can be more noticeable. In this
[13:35] can be more noticeable. In this
[13:35] can be more noticeable. In this workflow, I use a fixed seed. So if you
[13:38] workflow, I use a fixed seed. So if you
[13:38] workflow, I use a fixed seed. So if you do not like one result, just click new
[13:41] do not like one result, just click new
[13:41] do not like one result, just click new fixed seed, run it again, and see if you
[13:43] fixed seed, run it again, and see if you
[13:43] fixed seed, run it again, and see if you get a better outp. I am trying to find
[13:46] get a better outp. I am trying to find
[13:46] get a better outp. I am trying to find one where the transition edge is more
[13:48] one where the transition edge is more
[13:48] one where the transition edge is more obvious, but it is actually quite hard
[13:50] obvious, but it is actually quite hard
[13:50] obvious, but it is actually quite hard to find a bad result. Maybe this one is
[13:53] to find a bad result. Maybe this one is
[13:53] to find a bad result. Maybe this one is visible enough in the recording. You can
[13:55] visible enough in the recording. You can
[13:55] visible enough in the recording. You can also see that if I do not change any
[13:57] also see that if I do not change any
[13:57] also see that if I do not change any settings and run it again, nothing
[13:59] settings and run it again, nothing
[13:59] settings and run it again, nothing changes because the seat is fixed. That
[14:02] changes because the seat is fixed. That
[14:02] changes because the seat is fixed. That is helpful because now I can adjust this
[14:04] is helpful because now I can adjust this
[14:04] is helpful because now I can adjust this feather setting to blur the edges and
[14:05] feather setting to blur the edges and
[14:06] feather setting to blur the edges and get a smoother transition. A higher
[14:08] get a smoother transition. A higher
[14:08] get a smoother transition. A higher feather value gives you more blur around
[14:10] feather value gives you more blur around
[14:10] feather value gives you more blur around the edge so it blends better. You can
[14:12] the edge so it blends better. You can
[14:12] the edge so it blends better. You can also play with the color match setting
[14:14] also play with the color match setting
[14:14] also play with the color match setting if the colors do not match well. Usually
[14:17] if the colors do not match well. Usually
[14:17] if the colors do not match well. Usually 200 is too much while zero completely
[14:20] 200 is too much while zero completely
[14:20] 200 is too much while zero completely disables color matching. Try different
[14:22] disables color matching. Try different
[14:22] disables color matching. Try different values and see what looks best. If I
[14:25] values and see what looks best. If I
[14:25] values and see what looks best. If I right click on the node and choose fix
[14:27] right click on the node and choose fix
[14:27] right click on the node and choose fix node, it restores the default values
[14:29] node, it restores the default values
[14:29] node, it restores the default values which are 64 for feather and 100 for
[14:32] which are 64 for feather and 100 for
[14:32] which are 64 for feather and 100 for color match. There is another way to get
[14:34] color match. There is another way to get
[14:34] color match. There is another way to get a perfect blend. If you do not paste the
[14:37] a perfect blend. If you do not paste the
[14:37] a perfect blend. If you do not paste the original image back on top, then the AI
[14:40] original image back on top, then the AI
[14:40] original image back on top, then the AI recreates the entire image just like any
[14:43] recreates the entire image just like any
[14:43] recreates the entire image just like any normal image generation workflow. To
[14:45] normal image generation workflow. To
[14:45] normal image generation workflow. To make that possible, I added this node
[14:47] make that possible, I added this node
[14:47] make that possible, I added this node that lets me disable the original image
[14:49] that lets me disable the original image
[14:49] that lets me disable the original image stitching. What it does is bypass the
[14:52] stitching. What it does is bypass the
[14:52] stitching. What it does is bypass the outpaint stitch node. That way you do
[14:54] outpaint stitch node. That way you do
[14:54] outpaint stitch node. That way you do not get the larger stitched image.
[14:57] not get the larger stitched image.
[14:57] not get the larger stitched image. Instead you get the original 1.5
[15:00] Instead you get the original 1.5
[15:00] Instead you get the original 1.5 megapixel image that goes through the
[15:02] megapixel image that goes through the
[15:02] megapixel image that goes through the workflow. If I run it now you can see it
[15:05] workflow. If I run it now you can see it
[15:05] workflow. If I run it now you can see it does not apply any color matching or
[15:07] does not apply any color matching or
[15:07] does not apply any color matching or resizing. Let me generate a new seed so
[15:10] resizing. Let me generate a new seed so
[15:10] resizing. Let me generate a new seed so we can compare it. Now the input and
[15:12] we can compare it. Now the input and
[15:12] we can compare it. Now the input and output have the same size but you can
[15:15] output have the same size but you can
[15:15] output have the same size but you can see that the generated image is not
[15:17] see that the generated image is not
[15:17] see that the generated image is not exactly the same as the original. It is
[15:19] exactly the same as the original. It is
[15:19] exactly the same as the original. It is very similar but not identical. The
[15:22] very similar but not identical. The
[15:22] very similar but not identical. The advantage is that the transition blends
[15:24] advantage is that the transition blends
[15:24] advantage is that the transition blends much better. So this mode can be useful
[15:26] much better. So this mode can be useful
[15:26] much better. So this mode can be useful if you are having problems with visible
[15:28] if you are having problems with visible
[15:28] if you are having problems with visible seams. Now if I enable the original
[15:31] seams. Now if I enable the original
[15:31] seams. Now if I enable the original image again, the bypass node becomes
[15:33] image again, the bypass node becomes
[15:33] image again, the bypass node becomes active. And look at the result. There is
[15:36] active. And look at the result. There is
[15:36] active. And look at the result. There is no difference between the original and
[15:38] no difference between the original and
[15:38] no difference between the original and the stitched version because it pasted
[15:40] the stitched version because it pasted
[15:40] the stitched version because it pasted the original image back on top of the
[15:42] the original image back on top of the
[15:42] the original image back on top of the generated one. So now you have both
[15:44] generated one. So now you have both
[15:44] generated one. So now you have both options and can choose whichever method
[15:46] options and can choose whichever method
[15:46] options and can choose whichever method works best for your image. It took me
[15:49] works best for your image. It took me
[15:49] works best for your image. It took me quite a while to put everything
[15:50] quite a while to put everything
[15:50] quite a while to put everything together, train the Laura, create the
[15:53] together, train the Laura, create the
[15:53] together, train the Laura, create the nodes, test everything, and find the
[15:56] nodes, test everything, and find the
[15:56] nodes, test everything, and find the best settings. So, I hope you enjoy this
[15:58] best settings. So, I hope you enjoy this
[15:58] best settings. So, I hope you enjoy this video. If you found it useful, please
[16:01] video. If you found it useful, please
[16:01] video. If you found it useful, please leave a like to help support the
[16:02] leave a like to help support the
[16:02] leave a like to help support the channel. Now, let me do one more test
[16:04] channel. Now, let me do one more test
[16:04] channel. Now, let me do one more test with this cat. Instead of adding space
[16:07] with this cat. Instead of adding space
[16:07] with this cat. Instead of adding space on all sides, I just want to extend the
[16:09] on all sides, I just want to extend the
[16:09] on all sides, I just want to extend the bottom so we can see more of the cat's
[16:11] bottom so we can see more of the cat's
[16:11] bottom so we can see more of the cat's body. I run the workflow, and now I have
[16:14] body. I run the workflow, and now I have
[16:14] body. I run the workflow, and now I have the missing part generated here. Try a
[16:16] the missing part generated here. Try a
[16:16] the missing part generated here. Try a few different seeds and see what kind of
[16:18] few different seeds and see what kind of
[16:18] few different seeds and see what kind of results you can get. Some of you said
[16:20] results you can get. Some of you said
[16:20] results you can get. Some of you said you liked the run timer and the runtime
[16:23] you liked the run timer and the runtime
[16:23] you liked the run timer and the runtime history, but you wanted a node that
[16:25] history, but you wanted a node that
[16:25] history, but you wanted a node that shows the history all the time so you
[16:27] shows the history all the time so you
[16:27] shows the history all the time so you can see it better. That one shows all
[16:29] can see it better. That one shows all
[16:29] can see it better. That one shows all the workflows you have run. So I created
[16:31] the workflows you have run. So I created
[16:31] the workflows you have run. So I created a new one that shows only the current
[16:33] a new one that shows only the current
[16:33] a new one that shows only the current workflow. It is called run log Pixaroma.
[16:36] workflow. It is called run log Pixaroma.
[16:36] workflow. It is called run log Pixaroma. It has a decent size and each time I run
[16:39] It has a decent size and each time I run
[16:39] It has a decent size and each time I run the workflow, it shows how long that run
[16:41] the workflow, it shows how long that run
[16:41] the workflow, it shows how long that run took. In this case, it took 6 seconds.
[16:44] took. In this case, it took 6 seconds.
[16:44] took. In this case, it took 6 seconds. If I change the seed and run it again,
[16:46] If I change the seed and run it again,
[16:46] If I change the seed and run it again, it shows a similar time. You can keep
[16:49] it shows a similar time. You can keep
[16:49] it shows a similar time. You can keep running the workflow and see how long
[16:51] running the workflow and see how long
[16:51] running the workflow and see how long each run took and which one was the
[16:53] each run took and which one was the
[16:53] each run took and which one was the fastest. You can also export the results
[16:55] fastest. You can also export the results
[16:55] fastest. You can also export the results if you need to. And from here, you can
[16:57] if you need to. And from here, you can
[16:57] if you need to. And from here, you can clear the log. Let me try another image
[17:00] clear the log. Let me try another image
[17:00] clear the log. Let me try another image since we have not used a person with the
[17:01] since we have not used a person with the
[17:01] since we have not used a person with the outpaint workflow yet. I will use this
[17:04] outpaint workflow yet. I will use this
[17:04] outpaint workflow yet. I will use this man. And maybe I will add some gray bars
[17:06] man. And maybe I will add some gray bars
[17:06] man. And maybe I will add some gray bars on the sides and a little at the bottom.
[17:08] on the sides and a little at the bottom.
[17:08] on the sides and a little at the bottom. Then I will run it again. Now I have the
[17:11] Then I will run it again. Now I have the
[17:11] Then I will run it again. Now I have the outpainted result. In this case, the
[17:14] outpainted result. In this case, the
[17:14] outpainted result. In this case, the original image, the one marked with two,
[17:17] original image, the one marked with two,
[17:17] original image, the one marked with two, was smaller than the actual outpainted
[17:19] was smaller than the actual outpainted
[17:19] was smaller than the actual outpainted version. So, you could probably use the
[17:21] version. So, you could probably use the
[17:21] version. So, you could probably use the 1 megapixel setting instead of 1.5
[17:24] 1 megapixel setting instead of 1.5
[17:24] 1 megapixel setting instead of 1.5 megapixels in the outpaint node. There
[17:27] megapixels in the outpaint node. There
[17:27] megapixels in the outpaint node. There is another new node I want to talk about
[17:28] is another new node I want to talk about
[17:28] is another new node I want to talk about called control panel pixeloma. This node
[17:31] called control panel pixeloma. This node
[17:31] called control panel pixeloma. This node allows us to control different values
[17:33] allows us to control different values
[17:33] allows us to control different values from other nodes all in one place. Maybe
[17:36] from other nodes all in one place. Maybe
[17:36] from other nodes all in one place. Maybe you need a lot of sliders for one
[17:38] you need a lot of sliders for one
[17:38] you need a lot of sliders for one workflow or a lot of switches. We can do
[17:40] workflow or a lot of switches. We can do
[17:40] workflow or a lot of switches. We can do that with this node. The node comes with
[17:43] that with this node. The node comes with
[17:43] that with this node. The node comes with one slider by default. It was originally
[17:45] one slider by default. It was originally
[17:45] one slider by default. It was originally called sliders, but then I realized it
[17:47] called sliders, but then I realized it
[17:48] called sliders, but then I realized it had the potential to do much more. You
[17:50] had the potential to do much more. You
[17:50] had the potential to do much more. You can use this output to connect to many
[17:52] can use this output to connect to many
[17:52] can use this output to connect to many different input types. And if one is not
[17:54] different input types. And if one is not
[17:54] different input types. And if one is not supported, the node will let you know.
[17:57] supported, the node will let you know.
[17:57] supported, the node will let you know. For example, I can connect it to steps.
[18:00] For example, I can connect it to steps.
[18:00] For example, I can connect it to steps. Now I have a nice slider that I can move
[18:02] Now I have a nice slider that I can move
[18:02] Now I have a nice slider that I can move to control that value. If I run the
[18:04] to control that value. If I run the
[18:04] to control that value. If I run the workflow now, it will use six steps
[18:07] workflow now, it will use six steps
[18:07] workflow now, it will use six steps instead of four. From here, I can add a
[18:10] instead of four. From here, I can add a
[18:10] instead of four. From here, I can add a new control. I will connect this one to
[18:12] new control. I will connect this one to
[18:12] new control. I will connect this one to CFG if I need it. Then I will add
[18:15] CFG if I need it. Then I will add
[18:15] CFG if I need it. Then I will add another one and connect it to sampler
[18:16] another one and connect it to sampler
[18:16] another one and connect it to sampler name. Now I have that list available. I
[18:19] name. Now I have that list available. I
[18:20] name. Now I have that list available. I can either click the arrows to go
[18:21] can either click the arrows to go
[18:21] can either click the arrows to go through the samplers or open the
[18:23] through the samplers or open the
[18:23] through the samplers or open the drop-own list with all of them. But that
[18:25] drop-own list with all of them. But that
[18:25] drop-own list with all of them. But that is not where this node really shines.
[18:28] is not where this node really shines.
[18:28] is not where this node really shines. The real power is in the settings. Right
[18:30] The real power is in the settings. Right
[18:30] The real power is in the settings. Right click on the node and choose control
[18:32] click on the node and choose control
[18:32] click on the node and choose control settings. Now I have more options for
[18:35] settings. Now I have more options for
[18:35] settings. Now I have more options for each control. I can change the name.
[18:37] each control. I can change the name.
[18:37] each control. I can change the name. Maybe I want to call it total steps. I
[18:40] Maybe I want to call it total steps. I
[18:40] Maybe I want to call it total steps. I can also set the minimum and maximum
[18:42] can also set the minimum and maximum
[18:42] can also set the minimum and maximum values. Maybe I only want it to go from
[18:44] values. Maybe I only want it to go from
[18:44] values. Maybe I only want it to go from 4 to 8. I can also change the step size.
[18:48] 4 to 8. I can also change the step size.
[18:48] 4 to 8. I can also change the step size. It can increase by one each time, by
[18:51] It can increase by one each time, by
[18:51] It can increase by one each time, by two, or maybe it is a field that needs
[18:53] two, or maybe it is a field that needs
[18:53] two, or maybe it is a field that needs 0.1 increments. You have full control.
[18:57] 0.1 increments. You have full control.
[18:57] 0.1 increments. You have full control. You can see that cfg is a float value.
[18:59] You can see that cfg is a float value.
[18:59] You can see that cfg is a float value. So by default, the step is 0.1. But I
[19:02] So by default, the step is 0.1. But I
[19:02] So by default, the step is 0.1. But I can change that to one if I want. For
[19:05] can change that to one if I want. For
[19:05] can change that to one if I want. For sampler name, you can also decide which
[19:07] sampler name, you can also decide which
[19:07] sampler name, you can also decide which samplers are available. Maybe your
[19:09] samplers are available. Maybe your
[19:09] samplers are available. Maybe your workflow only works well with two or
[19:11] workflow only works well with two or
[19:11] workflow only works well with two or three samplers, so why show all of them?
[19:14] three samplers, so why show all of them?
[19:14] three samplers, so why show all of them? It is much easier if you only have the
[19:16] It is much easier if you only have the
[19:16] It is much easier if you only have the ones you actually use. Let's say I
[19:18] ones you actually use. Let's say I
[19:18] ones you actually use. Let's say I select only three samplers. You can see
[19:21] select only three samplers. You can see
[19:21] select only three samplers. You can see it now says three out of 44. I click
[19:23] it now says three out of 44. I click
[19:24] it now says three out of 44. I click done. And now look, I only have those
[19:26] done. And now look, I only have those
[19:26] done. And now look, I only have those three samplers in the list. Much easier
[19:28] three samplers in the list. Much easier
[19:28] three samplers in the list. Much easier to find and select. I hope you like it.
[19:32] to find and select. I hope you like it.
[19:32] to find and select. I hope you like it. There are also nodes that use true or
[19:34] There are also nodes that use true or
[19:34] There are also nodes that use true or false values for different settings. Let
[19:36] false values for different settings. Let
[19:36] false values for different settings. Let me add a boolean control so I can show
[19:38] me add a boolean control so I can show
[19:38] me add a boolean control so I can show you how that works. For example, you
[19:41] you how that works. For example, you
[19:41] you how that works. For example, you might have a node with an enable mask
[19:43] might have a node with an enable mask
[19:43] might have a node with an enable mask option that is either true or false. I
[19:45] option that is either true or false. I
[19:45] option that is either true or false. I can connect that value here so it
[19:47] can connect that value here so it
[19:47] can connect that value here so it becomes something like on or off. If I
[19:50] becomes something like on or off. If I
[19:50] becomes something like on or off. If I go back to the settings, I can change
[19:52] go back to the settings, I can change
[19:52] go back to the settings, I can change those labels to enable and disable or
[19:55] those labels to enable and disable or
[19:55] those labels to enable and disable or any other words that make sense for that
[19:57] any other words that make sense for that
[19:57] any other words that make sense for that workflow. I can also rename the control
[20:00] workflow. I can also rename the control
[20:00] workflow. I can also rename the control to anything I want. As the name
[20:02] to anything I want. As the name
[20:02] to anything I want. As the name suggests, this is a control panel where
[20:04] suggests, this is a control panel where
[20:04] suggests, this is a control panel where you can add your own sliders, switches,
[20:07] you can add your own sliders, switches,
[20:07] you can add your own sliders, switches, and controls. You can even change the
[20:09] and controls. You can even change the
[20:09] and controls. You can even change the colors of the sliders and buttons. By
[20:12] colors of the sliders and buttons. By
[20:12] colors of the sliders and buttons. By default, they use the orange Pixaroma
[20:14] default, they use the orange Pixaroma
[20:14] default, they use the orange Pixaroma color. You can remove any control by
[20:17] color. You can remove any control by
[20:17] color. You can remove any control by clicking the X and keep only the ones
[20:19] clicking the X and keep only the ones
[20:19] clicking the X and keep only the ones you need. Let me add another control
[20:22] you need. Let me add another control
[20:22] you need. Let me add another control panel and connect it to the seed input.
[20:24] panel and connect it to the seed input.
[20:24] panel and connect it to the seed input. Now, it behaves just like the seed
[20:26] Now, it behaves just like the seed
[20:26] Now, it behaves just like the seed Pixaroma node. It has random mode and
[20:29] Pixaroma node. It has random mode and
[20:29] Pixaroma node. It has random mode and you can switch to new fixed seed mode
[20:31] you can switch to new fixed seed mode
[20:31] you can switch to new fixed seed mode using the end button. While I was
[20:33] using the end button. While I was
[20:33] using the end button. While I was recording, I realized the run log was
[20:36] recording, I realized the run log was
[20:36] recording, I realized the run log was missing something, so I made a few
[20:37] missing something, so I made a few
[20:38] missing something, so I made a few changes afterward. It can still record
[20:40] changes afterward. It can still record
[20:40] changes afterward. It can still record up to 10 runs, but now you can also add
[20:42] up to 10 runs, but now you can also add
[20:42] up to 10 runs, but now you can also add a note so you know what each run
[20:44] a note so you know what each run
[20:44] a note so you know what each run represents. For example, maybe one run
[20:47] represents. For example, maybe one run
[20:47] represents. For example, maybe one run uses a different model or a different
[20:49] uses a different model or a different
[20:49] uses a different model or a different Laura and you want to compare which one
[20:51] Laura and you want to compare which one
[20:51] Laura and you want to compare which one is faster. Or maybe one workflow uses an
[20:54] is faster. Or maybe one workflow uses an
[20:54] is faster. Or maybe one workflow uses an LLM while another does not. Now you can
[20:56] LLM while another does not. Now you can
[20:56] LLM while another does not. Now you can document those changes, making it much
[20:59] document those changes, making it much
[20:59] document those changes, making it much easier to see which settings gave you
[21:00] easier to see which settings gave you
[21:00] easier to see which settings gave you the best performance. You can also
[21:03] the best performance. You can also
[21:03] the best performance. You can also export the log as a TXT file if you
[21:05] export the log as a TXT file if you
[21:05] export the log as a TXT file if you want.
[21:08] want.
[21:08] want. [music]
[21:09] [music]
[21:09] [music] >> You say out
[21:12] >> You say out
[21:12] >> You say out [music]
[21:15] you say paint out paint. If you like
[21:17] you say paint out paint. If you like
[21:17] you say paint out paint. If you like today's video, [music] drop a like and
[21:19] today's video, [music] drop a like and
[21:19] today's video, [music] drop a like and leave a comment [singing] to help this
[21:20] leave a comment [singing] to help this
[21:20] leave a comment [singing] to help this channel out. Thanks legends for all the
[21:23] channel out. Thanks legends for all the
[21:23] channel out. Thanks legends for all the support. Have a good week. Don't play
[21:25] support. Have a good week. Don't play
[21:25] support. Have a good week. Don't play weak. Stay [music] solid like the rock.
[21:26] weak. Stay [music] solid like the rock.
[21:26] weak. Stay [music] solid like the rock. That's it for today. Not much more to
[21:29] That's it for today. Not much more to
[21:29] That's it for today. Not much more to say. Bye for now.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-p2_b2y4x` — delete when done._
