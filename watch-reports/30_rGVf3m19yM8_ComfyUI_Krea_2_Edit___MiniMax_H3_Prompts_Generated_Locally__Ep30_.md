[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-zy_ctqug
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=rGVf3m19yM8
- **Title:** ComfyUI Krea 2 Edit + MiniMax H3 Prompts Generated Locally (Ep30)
- **Uploader:** pixaroma
- **Duration:** 15:50 (950.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 854 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Welcome to another ComfyUI episode.
[00:02] Welcome to another ComfyUI episode.
[00:02] Welcome to another ComfyUI episode. Today, I will show you how to edit
[00:04] Today, I will show you how to edit
[00:04] Today, I will show you how to edit images using Crea 2. And at the end, if
[00:07] images using Crea 2. And at the end, if
[00:07] images using Crea 2. And at the end, if there is enough time, I will show you
[00:08] there is enough time, I will show you
[00:08] there is enough time, I will show you how to create MiniMax H3 prompts
[00:10] how to create MiniMax H3 prompts
[00:10] how to create MiniMax H3 prompts locally.
[00:17] >> [music]
[00:17] >> [music]
[00:17] >> [music] >> I added this version check node so you
[00:19] >> I added this version check node so you
[00:19] >> I added this version check node so you can see what ComfyUI version I have and
[00:22] can see what ComfyUI version I have and
[00:22] can see what ComfyUI version I have and what Pixel Roma nodes version I have at
[00:24] what Pixel Roma nodes version I have at
[00:24] what Pixel Roma nodes version I have at the moment of recording. So, make sure
[00:25] the moment of recording. So, make sure
[00:25] the moment of recording. So, make sure yours are updated. Download the
[00:27] yours are updated. Download the
[00:27] yours are updated. Download the workflows for free from the video
[00:29] workflows for free from the video
[00:29] workflows for free from the video description and let's start with the
[00:31] description and let's start with the
[00:31] description and let's start with the Crea 2 edit workflow. As you know, the
[00:34] Crea 2 edit workflow. As you know, the
[00:34] Crea 2 edit workflow. As you know, the Crea 2 edit model was not released. So,
[00:37] Crea 2 edit model was not released. So,
[00:37] Crea 2 edit model was not released. So, what we have is not a true editing
[00:39] what we have is not a true editing
[00:39] what we have is not a true editing model, but a Laura and some nodes that
[00:41] model, but a Laura and some nodes that
[00:41] model, but a Laura and some nodes that allow us to edit images. Even if it is
[00:44] allow us to edit images. Even if it is
[00:44] allow us to edit images. Even if it is not perfect, it still works.
[00:46] not perfect, it still works.
[00:46] not perfect, it still works. If you see some red nodes, make sure you
[00:48] If you see some red nodes, make sure you
[00:48] If you see some red nodes, make sure you have all the custom nodes installed. So,
[00:51] have all the custom nodes installed. So,
[00:51] have all the custom nodes installed. So, besides Pixel Roma nodes, we need the
[00:53] besides Pixel Roma nodes, we need the
[00:53] besides Pixel Roma nodes, we need the Crea 2 enhancer, but you should already
[00:55] Crea 2 enhancer, but you should already
[00:55] Crea 2 enhancer, but you should already have it from previous episodes. And also
[00:57] have it from previous episodes. And also
[00:57] have it from previous episodes. And also the Crea 2 identity node, which you
[00:59] the Crea 2 identity node, which you
[01:00] the Crea 2 identity node, which you should also have if you updated easy
[01:01] should also have if you updated easy
[01:01] should also have if you updated easy installer. If not, go to manager, search
[01:05] installer. If not, go to manager, search
[01:05] installer. If not, go to manager, search for Crea 2 identity, and I am using this
[01:07] for Crea 2 identity, and I am using this
[01:07] for Crea 2 identity, and I am using this version of the node created by this
[01:09] version of the node created by this
[01:09] version of the node created by this user. So, install that, restart ComfyUI,
[01:13] user. So, install that, restart ComfyUI,
[01:13] user. So, install that, restart ComfyUI, and everything should work.
[01:15] and everything should work.
[01:15] and everything should work. If you watched the previous episode, you
[01:17] If you watched the previous episode, you
[01:17] If you watched the previous episode, you already know how to get the models. We
[01:19] already know how to get the models. We
[01:19] already know how to get the models. We used the Crea models before. Just
[01:22] used the Crea models before. Just
[01:22] used the Crea models before. Just download either the INT8 model or the
[01:24] download either the INT8 model or the
[01:24] download either the INT8 model or the FP8 model and see which one is faster
[01:26] FP8 model and see which one is faster
[01:26] FP8 model and see which one is faster for you. Then, place it in this folder.
[01:29] for you. Then, place it in this folder.
[01:29] for you. Then, place it in this folder. For clip, I used this one. And we also
[01:32] For clip, I used this one. And we also
[01:32] For clip, I used this one. And we also need this edit Laura for the workflow to
[01:34] need this edit Laura for the workflow to
[01:34] need this edit Laura for the workflow to work. The last one is the VAE model.
[01:37] work. The last one is the VAE model.
[01:37] work. The last one is the VAE model. Without that Laura, you cannot do the
[01:40] Without that Laura, you cannot do the
[01:40] Without that Laura, you cannot do the editing. Then, press R to refresh the
[01:43] editing. Then, press R to refresh the
[01:43] editing. Then, press R to refresh the node definitions and make sure the
[01:45] node definitions and make sure the
[01:45] node definitions and make sure the downloaded models are selected in the
[01:47] downloaded models are selected in the
[01:47] downloaded models are selected in the nodes. That should give you everything
[01:50] nodes. That should give you everything
[01:50] nodes. That should give you everything you need to run this workflow. For the
[01:52] you need to run this workflow. For the
[01:52] you need to run this workflow. For the Laura, you can see I loaded it here and
[01:55] Laura, you can see I loaded it here and
[01:55] Laura, you can see I loaded it here and I use a strength of one. There is this
[01:57] I use a strength of one. There is this
[01:57] I use a strength of one. There is this edit node that allows us to insert
[01:59] edit node that allows us to insert
[01:59] edit node that allows us to insert information about the image into the
[02:01] information about the image into the
[02:01] information about the image into the workflow. I collapsed these nodes once
[02:03] workflow. I collapsed these nodes once
[02:03] workflow. I collapsed these nodes once they were connected because they work
[02:04] they were connected because they work
[02:05] they were connected because they work fine with the default settings. And here
[02:07] fine with the default settings. And here
[02:07] fine with the default settings. And here is another one that patches some things.
[02:09] is another one that patches some things.
[02:09] is another one that patches some things. I do not know exactly how they work
[02:10] I do not know exactly how they work
[02:10] I do not know exactly how they work since these are not my nodes.
[02:12] since these are not my nodes.
[02:12] since these are not my nodes. So, let me see how it works. First, we
[02:15] So, let me see how it works. First, we
[02:15] So, let me see how it works. First, we start with an image. We can upload an
[02:17] start with an image. We can upload an
[02:17] start with an image. We can upload an image or select one from the input
[02:19] image or select one from the input
[02:19] image or select one from the input folder. I will use this woman.
[02:21] folder. I will use this woman.
[02:21] folder. I will use this woman. Then, I used an image info node here to
[02:24] Then, I used an image info node here to
[02:24] Then, I used an image info node here to get more information about the width and
[02:26] get more information about the width and
[02:26] get more information about the width and height so I can connect those values to
[02:28] height so I can connect those values to
[02:28] height so I can connect those values to the empty latent node to decide the
[02:30] the empty latent node to decide the
[02:30] the empty latent node to decide the final image size.
[02:32] final image size.
[02:32] final image size. That information is also somehow used in
[02:34] That information is also somehow used in
[02:34] That information is also somehow used in the positive and negative prompts. If we
[02:37] the positive and negative prompts. If we
[02:37] the positive and negative prompts. If we look at the settings of this load image
[02:38] look at the settings of this load image
[02:38] look at the settings of this load image node, you can see I set it to a maximum
[02:41] node, you can see I set it to a maximum
[02:41] node, you can see I set it to a maximum of 1 megapixel. You can increase it to
[02:43] of 1 megapixel. You can increase it to
[02:43] of 1 megapixel. You can increase it to 1.5 or even two, depending on how large
[02:46] 1.5 or even two, depending on how large
[02:46] 1.5 or even two, depending on how large you want your final image to be.
[02:48] you want your final image to be.
[02:48] you want your final image to be. But with 1 megapixel, most models
[02:50] But with 1 megapixel, most models
[02:50] But with 1 megapixel, most models usually work well.
[02:52] usually work well.
[02:52] usually work well. I also set snap multiple to 16, so it
[02:55] I also set snap multiple to 16, so it
[02:55] I also set snap multiple to 16, so it works better with those sizes.
[02:57] works better with those sizes.
[02:57] works better with those sizes. So, like I said, the size is decided by
[03:00] So, like I said, the size is decided by
[03:00] So, like I said, the size is decided by the image we load since we usually want
[03:02] the image we load since we usually want
[03:02] the image we load since we usually want a similar ratio for editing.
[03:04] a similar ratio for editing.
[03:04] a similar ratio for editing. In the prompt, we add instructions like
[03:07] In the prompt, we add instructions like
[03:07] In the prompt, we add instructions like what to remove, change, or replace. For
[03:10] what to remove, change, or replace. For
[03:10] what to remove, change, or replace. For example, I want to replace her red dress
[03:12] example, I want to replace her red dress
[03:12] example, I want to replace her red dress with a white T-shirt and blue jean
[03:14] with a white T-shirt and blue jean
[03:14] with a white T-shirt and blue jean shorts.
[03:15] shorts.
[03:15] shorts. Then, I run the workflow and it takes
[03:17] Then, I run the workflow and it takes
[03:17] Then, I run the workflow and it takes around 17 seconds on my PC to generate
[03:20] around 17 seconds on my PC to generate
[03:20] around 17 seconds on my PC to generate an image. We can see that the woman
[03:22] an image. We can see that the woman
[03:22] an image. We can see that the woman looks similar and we successfully edited
[03:24] looks similar and we successfully edited
[03:24] looks similar and we successfully edited the outfit. Let me choose a fixed seed
[03:26] the outfit. Let me choose a fixed seed
[03:26] the outfit. Let me choose a fixed seed so we can see how the settings affect
[03:28] so we can see how the settings affect
[03:28] so we can see how the settings affect the result. We have a reference boost
[03:31] the result. We have a reference boost
[03:31] the result. We have a reference boost slider here, which is set to four by
[03:33] slider here, which is set to four by
[03:33] slider here, which is set to four by default, but you can change the value.
[03:35] default, but you can change the value.
[03:35] default, but you can change the value. If we use zero, the identity of the
[03:37] If we use zero, the identity of the
[03:37] If we use zero, the identity of the woman is not preserved.
[03:39] woman is not preserved.
[03:39] woman is not preserved. We get a similar but different woman,
[03:41] We get a similar but different woman,
[03:41] We get a similar but different woman, and the model has more freedom to add
[03:43] and the model has more freedom to add
[03:43] and the model has more freedom to add things however it wants. Between zero
[03:45] things however it wants. Between zero
[03:45] things however it wants. Between zero and one, it starts to preserve more and
[03:48] and one, it starts to preserve more and
[03:48] and one, it starts to preserve more and more of the person's identity.
[03:50] more of the person's identity.
[03:50] more of the person's identity. Usually, values between one and four
[03:52] Usually, values between one and four
[03:52] Usually, values between one and four work best. You can see that it also has
[03:55] work best. You can see that it also has
[03:55] work best. You can see that it also has the shorts, just like I asked.
[03:58] the shorts, just like I asked.
[03:58] the shorts, just like I asked. Here's an example of a bunny riding a
[04:00] Here's an example of a bunny riding a
[04:00] Here's an example of a bunny riding a bike, but I increased the reference
[04:02] bike, but I increased the reference
[04:02] bike, but I increased the reference boost to 10. You can see that it tried
[04:04] boost to 10. You can see that it tried
[04:04] boost to 10. You can see that it tried so hard to preserve the identity that it
[04:07] so hard to preserve the identity that it
[04:07] so hard to preserve the identity that it did not want to change the feet and
[04:08] did not want to change the feet and
[04:08] did not want to change the feet and other parts.
[04:10] other parts.
[04:10] other parts. So, unless you are changing a background
[04:12] So, unless you are changing a background
[04:12] So, unless you are changing a background and want your product to stay exactly
[04:14] and want your product to stay exactly
[04:14] and want your product to stay exactly the same, I would avoid using values
[04:16] the same, I would avoid using values
[04:16] the same, I would avoid using values that are too high. As soon as I start
[04:19] that are too high. As soon as I start
[04:19] that are too high. As soon as I start reducing that strength, I begin to get
[04:21] reducing that strength, I begin to get
[04:21] reducing that strength, I begin to get some feet back there, but it still keeps
[04:23] some feet back there, but it still keeps
[04:23] some feet back there, but it still keeps the hands and the rest of the pose
[04:24] the hands and the rest of the pose
[04:25] the hands and the rest of the pose almost the same.
[04:26] almost the same.
[04:26] almost the same. If I reduce it to four, you can see that
[04:28] If I reduce it to four, you can see that
[04:28] If I reduce it to four, you can see that the hands are positioned better, the
[04:30] the hands are positioned better, the
[04:30] the hands are positioned better, the feet look better, too, and the bunny is
[04:32] feet look better, too, and the bunny is
[04:33] feet look better, too, and the bunny is still almost exactly in the same
[04:34] still almost exactly in the same
[04:34] still almost exactly in the same position.
[04:36] position.
[04:36] position. If I reduce the reference boost to a
[04:37] If I reduce the reference boost to a
[04:37] If I reduce the reference boost to a value of two, you can see that it has
[04:39] value of two, you can see that it has
[04:39] value of two, you can see that it has more freedom, so it fits better into the
[04:42] more freedom, so it fits better into the
[04:42] more freedom, so it fits better into the scene. And if I reduce it even more, it
[04:44] scene. And if I reduce it even more, it
[04:44] scene. And if I reduce it even more, it gets even more freedom.
[04:46] gets even more freedom.
[04:46] gets even more freedom. So, play with the settings, prompts, and
[04:49] So, play with the settings, prompts, and
[04:49] So, play with the settings, prompts, and seeds, since some seeds can give better
[04:51] seeds, since some seeds can give better
[04:51] seeds, since some seeds can give better results than others. At a strength of
[04:54] results than others. At a strength of
[04:54] results than others. At a strength of zero, we get a different bunny with an
[04:56] zero, we get a different bunny with an
[04:56] zero, we get a different bunny with an outfit similar to ours, but it loses the
[04:59] outfit similar to ours, but it loses the
[04:59] outfit similar to ours, but it loses the identity. That might be useful if you
[05:01] identity. That might be useful if you
[05:01] identity. That might be useful if you want to create variations of certain
[05:03] want to create variations of certain
[05:03] want to create variations of certain images.
[05:04] images.
[05:04] images. It is also very good at replacing the
[05:06] It is also very good at replacing the
[05:06] It is also very good at replacing the background. As you can see here, I got a
[05:08] background. As you can see here, I got a
[05:08] background. As you can see here, I got a nice spring background, and the
[05:10] nice spring background, and the
[05:10] nice spring background, and the character fits quite well.
[05:12] character fits quite well.
[05:12] character fits quite well. And if you have more VRAM, you can try
[05:15] And if you have more VRAM, you can try
[05:15] And if you have more VRAM, you can try changing the settings and going up to
[05:17] changing the settings and going up to
[05:17] changing the settings and going up to around 2 megapixels. Then run it again,
[05:20] around 2 megapixels. Then run it again,
[05:20] around 2 megapixels. Then run it again, and now you get a larger image with more
[05:22] and now you get a larger image with more
[05:22] and now you get a larger image with more detail, but the generation will also be
[05:24] detail, but the generation will also be
[05:24] detail, but the generation will also be slower.
[05:26] slower.
[05:26] slower. If we look at 2 megapixels, it took 46
[05:28] If we look at 2 megapixels, it took 46
[05:28] If we look at 2 megapixels, it took 46 seconds to generate, while at 1
[05:30] seconds to generate, while at 1
[05:30] seconds to generate, while at 1 megapixel, it took around 16 to 17
[05:33] megapixel, it took around 16 to 17
[05:33] megapixel, it took around 16 to 17 seconds. So, clearly, the smaller the
[05:35] seconds. So, clearly, the smaller the
[05:35] seconds. So, clearly, the smaller the size, the faster it is.
[05:38] size, the faster it is.
[05:38] size, the faster it is. But if you want custom sizes that do not
[05:40] But if you want custom sizes that do not
[05:40] But if you want custom sizes that do not depend on your image, you can use this
[05:42] depend on your image, you can use this
[05:42] depend on your image, you can use this custom workflow. It is similar to the
[05:44] custom workflow. It is similar to the
[05:44] custom workflow. It is similar to the first one, but instead of getting the
[05:46] first one, but instead of getting the
[05:46] first one, but instead of getting the width and height from the image, it uses
[05:48] width and height from the image, it uses
[05:48] width and height from the image, it uses this resolution node to change them.
[05:51] this resolution node to change them.
[05:51] this resolution node to change them. You can see that my image is square, but
[05:53] You can see that my image is square, but
[05:53] You can see that my image is square, but I can select a portrait ratio and decide
[05:55] I can select a portrait ratio and decide
[05:55] I can select a portrait ratio and decide on the size.
[05:57] on the size.
[05:57] on the size. For the prompt, I want to replace the
[05:59] For the prompt, I want to replace the
[05:59] For the prompt, I want to replace the background with a winter background.
[06:01] background with a winter background.
[06:01] background with a winter background. And look, now we got a portrait image
[06:03] And look, now we got a portrait image
[06:03] And look, now we got a portrait image with the same bunny on the background we
[06:05] with the same bunny on the background we
[06:05] with the same bunny on the background we asked for.
[06:06] asked for.
[06:06] asked for. And if you want a landscape ratio, you
[06:08] And if you want a landscape ratio, you
[06:08] And if you want a landscape ratio, you can do that, too. You can see that now,
[06:11] can do that, too. You can see that now,
[06:11] can do that, too. You can see that now, from a square image, we have a landscape
[06:13] from a square image, we have a landscape
[06:13] from a square image, we have a landscape ratio. And we kept our bunny. It fits
[06:16] ratio. And we kept our bunny. It fits
[06:16] ratio. And we kept our bunny. It fits perfectly into the scene.
[06:18] perfectly into the scene.
[06:18] perfectly into the scene. So, the creators of this node and Laura
[06:20] So, the creators of this node and Laura
[06:20] So, the creators of this node and Laura did a great job, considering this is not
[06:22] did a great job, considering this is not
[06:22] did a great job, considering this is not an actual edit model. For the next
[06:24] an actual edit model. For the next
[06:24] an actual edit model. For the next workflow, you can place your character
[06:26] workflow, you can place your character
[06:26] workflow, you can place your character into a specific background. So, in the
[06:28] into a specific background. So, in the
[06:28] into a specific background. So, in the first load image node, you load your
[06:30] first load image node, you load your
[06:30] first load image node, you load your character, like I have here. And in the
[06:33] character, like I have here. And in the
[06:33] character, like I have here. And in the second load image node, you load the
[06:34] second load image node, you load the
[06:35] second load image node, you load the background.
[06:36] background.
[06:36] background. For the custom ratio, you can use
[06:38] For the custom ratio, you can use
[06:38] For the custom ratio, you can use something similar to your background if
[06:39] something similar to your background if
[06:39] something similar to your background if you want it to match more closely. And
[06:41] you want it to match more closely. And
[06:41] you want it to match more closely. And then add a prompt describing how the
[06:43] then add a prompt describing how the
[06:43] then add a prompt describing how the character should fit into that image.
[06:46] character should fit into that image.
[06:46] character should fit into that image. And now my bunny is placed in that
[06:47] And now my bunny is placed in that
[06:47] And now my bunny is placed in that image. I also prompted for some water
[06:50] image. I also prompted for some water
[06:50] image. I also prompted for some water ripples there, so it does not look like
[06:52] ripples there, so it does not look like
[06:52] ripples there, so it does not look like it is floating on the water. Let me
[06:54] it is floating on the water. Let me
[06:54] it is floating on the water. Let me change it now to a more exotic
[06:55] change it now to a more exotic
[06:55] change it now to a more exotic background. I will use a landscape ratio
[06:58] background. I will use a landscape ratio
[06:58] background. I will use a landscape ratio in this case. And in the prompt, I will
[07:00] in this case. And in the prompt, I will
[07:00] in this case. And in the prompt, I will see if I can also replace the outfit and
[07:03] see if I can also replace the outfit and
[07:03] see if I can also replace the outfit and place it in that background at the same
[07:05] place it in that background at the same
[07:05] place it in that background at the same time. I could probably use ChatGPT for
[07:08] time. I could probably use ChatGPT for
[07:08] time. I could probably use ChatGPT for better prompting here, but let me try
[07:10] better prompting here, but let me try
[07:10] better prompting here, but let me try it. And we got our character on that
[07:13] it. And we got our character on that
[07:13] it. And we got our character on that background. It replaced some parts of
[07:15] background. It replaced some parts of
[07:15] background. It replaced some parts of the outfit and kept others. I wonder
[07:16] the outfit and kept others. I wonder
[07:16] the outfit and kept others. I wonder what happens if I reduce the reference
[07:18] what happens if I reduce the reference
[07:18] what happens if I reduce the reference boost a little.
[07:20] boost a little.
[07:20] boost a little. It is still a similar bunny, so that did
[07:21] It is still a similar bunny, so that did
[07:22] It is still a similar bunny, so that did not affect the outfit much. We have the
[07:24] not affect the outfit much. We have the
[07:24] not affect the outfit much. We have the same bunny and background. I think it
[07:26] same bunny and background. I think it
[07:26] same bunny and background. I think it just needs a more precise prompt if I
[07:27] just needs a more precise prompt if I
[07:27] just needs a more precise prompt if I want to make several edits at once.
[07:30] want to make several edits at once.
[07:30] want to make several edits at once. Let me see if I can change the shorts to
[07:32] Let me see if I can change the shorts to
[07:32] Let me see if I can change the shorts to orange and remove the backpack and the
[07:34] orange and remove the backpack and the
[07:34] orange and remove the backpack and the hat. So, it did all of that, but it kept
[07:37] hat. So, it did all of that, but it kept
[07:37] hat. So, it did all of that, but it kept some parts of the backpack.
[07:39] some parts of the backpack.
[07:39] some parts of the backpack. I would suggest reducing the reference
[07:41] I would suggest reducing the reference
[07:41] I would suggest reducing the reference boost a little more and telling it to
[07:43] boost a little more and telling it to
[07:43] boost a little more and telling it to remove those backpack parts as well.
[07:45] remove those backpack parts as well.
[07:45] remove those backpack parts as well. Now, let me move to the next workflow,
[07:48] Now, let me move to the next workflow,
[07:48] Now, let me move to the next workflow, which lets us add a custom outfit to any
[07:50] which lets us add a custom outfit to any
[07:50] which lets us add a custom outfit to any character. This workflow needs a
[07:52] character. This workflow needs a
[07:52] character. This workflow needs a different Laura that is based on the
[07:53] different Laura that is based on the
[07:53] different Laura that is based on the edit one, but made for outfits. So, make
[07:55] edit one, but made for outfits. So, make
[07:56] edit one, but made for outfits. So, make sure you download that one.
[07:57] sure you download that one.
[07:57] sure you download that one. Then you need a photo of an outfit. It
[07:59] Then you need a photo of an outfit. It
[07:59] Then you need a photo of an outfit. It works better if the image contains just
[08:01] works better if the image contains just
[08:01] works better if the image contains just the outfit. I added the recommended
[08:03] the outfit. I added the recommended
[08:03] the outfit. I added the recommended trigger words here, which are transfer
[08:05] trigger words here, which are transfer
[08:05] trigger words here, which are transfer the outfit plus some extra words that
[08:08] the outfit plus some extra words that
[08:08] the outfit plus some extra words that seem to help. Then here, I describe the
[08:10] seem to help. Then here, I describe the
[08:10] seem to help. Then here, I describe the character I want without mentioning the
[08:12] character I want without mentioning the
[08:12] character I want without mentioning the outfit. You describe how the character
[08:14] outfit. You describe how the character
[08:14] outfit. You describe how the character looks, the environment, and the style.
[08:17] looks, the environment, and the style.
[08:17] looks, the environment, and the style. So, now when I run it, I get the woman I
[08:19] So, now when I run it, I get the woman I
[08:19] So, now when I run it, I get the woman I asked for, dressed in the outfit from
[08:20] asked for, dressed in the outfit from
[08:21] asked for, dressed in the outfit from the attached image. This means you can
[08:22] the attached image. This means you can
[08:22] the attached image. This means you can create presentations for your outfits.
[08:25] create presentations for your outfits.
[08:25] create presentations for your outfits. But, it does not have to be a photo. You
[08:27] But, it does not have to be a photo. You
[08:27] But, it does not have to be a photo. You can also try other styles. Let me try
[08:30] can also try other styles. Let me try
[08:30] can also try other styles. Let me try something random, like a 3D cartoon
[08:32] something random, like a 3D cartoon
[08:32] something random, like a 3D cartoon bunny woman on a beach.
[08:34] bunny woman on a beach.
[08:34] bunny woman on a beach. And look, now the dress is on the bunny.
[08:36] And look, now the dress is on the bunny.
[08:36] And look, now the dress is on the bunny. How cool is that?
[08:38] How cool is that?
[08:38] How cool is that? I am sure this could be useful for many
[08:40] I am sure this could be useful for many
[08:40] I am sure this could be useful for many projects.
[08:41] projects.
[08:41] projects. But, I know you might want the dress on
[08:43] But, I know you might want the dress on
[08:43] But, I know you might want the dress on a specific character. Maybe your wife
[08:45] a specific character. Maybe your wife
[08:45] a specific character. Maybe your wife wants to see how the dress looks on her
[08:46] wants to see how the dress looks on her
[08:46] wants to see how the dress looks on her before she buys it, right? For that, we
[08:49] before she buys it, right? For that, we
[08:49] before she buys it, right? For that, we have this second workflow.
[08:51] have this second workflow.
[08:51] have this second workflow. So, you use one character in the first
[08:53] So, you use one character in the first
[08:53] So, you use one character in the first load image node, and then the outfit in
[08:55] load image node, and then the outfit in
[08:55] load image node, and then the outfit in the second one.
[08:57] the second one.
[08:57] the second one. It is kind of annoying how red it gets
[08:58] It is kind of annoying how red it gets
[08:59] It is kind of annoying how red it gets when an image is missing. So, just load
[09:01] when an image is missing. So, just load
[09:01] when an image is missing. So, just load your own images. I also attached the
[09:03] your own images. I also attached the
[09:03] your own images. I also attached the images I used inside the workflow
[09:05] images I used inside the workflow
[09:05] images I used inside the workflow archive.
[09:06] archive.
[09:06] archive. You can see that the error still did not
[09:08] You can see that the error still did not
[09:08] You can see that the error still did not disappear even after I loaded the image.
[09:11] disappear even after I loaded the image.
[09:11] disappear even after I loaded the image. Press F5 to refresh the window, and it
[09:14] Press F5 to refresh the window, and it
[09:14] Press F5 to refresh the window, and it should disappear.
[09:15] should disappear.
[09:15] should disappear. Then you can save the workflow with
[09:17] Then you can save the workflow with
[09:17] Then you can save the workflow with those images loaded, so it does not turn
[09:19] those images loaded, so it does not turn
[09:19] those images loaded, so it does not turn red again the next time you open it. For
[09:21] red again the next time you open it. For
[09:21] red again the next time you open it. For this one, we have the same type of
[09:23] this one, we have the same type of
[09:23] this one, we have the same type of prompt and some trigger words that help.
[09:25] prompt and some trigger words that help.
[09:25] prompt and some trigger words that help. I told it that the clothes of the person
[09:27] I told it that the clothes of the person
[09:27] I told it that the clothes of the person in image one should be replaced with the
[09:29] in image one should be replaced with the
[09:29] in image one should be replaced with the outfit from image two.
[09:31] outfit from image two.
[09:31] outfit from image two. So, let me run it and see how it works.
[09:33] So, let me run it and see how it works.
[09:33] So, let me run it and see how it works. Now, we have the woman wearing that
[09:35] Now, we have the woman wearing that
[09:35] Now, we have the woman wearing that outfit. You can even read Pixar on the
[09:37] outfit. You can even read Pixar on the
[09:37] outfit. You can even read Pixar on the t-shirt, but some small details might
[09:40] t-shirt, but some small details might
[09:40] t-shirt, but some small details might get lost. You can generate larger images
[09:43] get lost. You can generate larger images
[09:43] get lost. You can generate larger images or change the load image setting so it
[09:45] or change the load image setting so it
[09:45] or change the load image setting so it uses a slightly larger size in the
[09:47] uses a slightly larger size in the
[09:47] uses a slightly larger size in the workflow. But let me try adding this
[09:49] workflow. But let me try adding this
[09:49] workflow. But let me try adding this blue dress to the woman now. I will
[09:51] blue dress to the woman now. I will
[09:51] blue dress to the woman now. I will leave the same prompt because it is
[09:53] leave the same prompt because it is
[09:53] leave the same prompt because it is quite universal.
[09:54] quite universal.
[09:54] quite universal. And look, our woman is now wearing the
[09:56] And look, our woman is now wearing the
[09:56] And look, our woman is now wearing the blue dress. If something does not look
[09:58] blue dress. If something does not look
[09:58] blue dress. If something does not look right, try a different seed.
[10:01] right, try a different seed.
[10:01] right, try a different seed. Let me try something more difficult.
[10:03] Let me try something more difficult.
[10:03] Let me try something more difficult. Now, the outfit is already on a person
[10:06] Now, the outfit is already on a person
[10:06] Now, the outfit is already on a person and that can affect how things work
[10:08] and that can affect how things work
[10:08] and that can affect how things work because the Laura was trained with a
[10:10] because the Laura was trained with a
[10:10] because the Laura was trained with a person and an outfit.
[10:12] person and an outfit.
[10:12] person and an outfit. Now we have two people, so things can
[10:14] Now we have two people, so things can
[10:14] Now we have two people, so things can get mixed up. I tried a few seeds, but
[10:17] get mixed up. I tried a few seeds, but
[10:17] get mixed up. I tried a few seeds, but it did not change much. It still gave me
[10:19] it did not change much. It still gave me
[10:19] it did not change much. It still gave me the geisha character instead.
[10:21] the geisha character instead.
[10:21] the geisha character instead. So the solution I found was this.
[10:23] So the solution I found was this.
[10:23] So the solution I found was this. I opened the image and I could crop it
[10:25] I opened the image and I could crop it
[10:25] I opened the image and I could crop it properly, but I wanted something quick.
[10:28] properly, but I wanted something quick.
[10:28] properly, but I wanted something quick. So I just took a screenshot of the
[10:30] So I just took a screenshot of the
[10:30] So I just took a screenshot of the outfit section without the head.
[10:32] outfit section without the head.
[10:32] outfit section without the head. So, off with her head.
[10:36] So, off with her head.
[10:36] So, off with her head. Then I pasted that outfit and look, now
[10:39] Then I pasted that outfit and look, now
[10:39] Then I pasted that outfit and look, now we got our woman back with a similar
[10:40] we got our woman back with a similar
[10:40] we got our woman back with a similar outfit. In fact, it added some extra
[10:43] outfit. In fact, it added some extra
[10:43] outfit. In fact, it added some extra flowers. Let me try another seed.
[10:46] flowers. Let me try another seed.
[10:46] flowers. Let me try another seed. And now it looks how I wanted. We got
[10:48] And now it looks how I wanted. We got
[10:48] And now it looks how I wanted. We got that outfit on our woman. So make sure
[10:50] that outfit on our woman. So make sure
[10:50] that outfit on our woman. So make sure you have one character and one outfit
[10:53] you have one character and one outfit
[10:53] you have one character and one outfit because using two characters is much
[10:55] because using two characters is much
[10:55] because using two characters is much more difficult. Moving now to Minimax
[10:57] more difficult. Moving now to Minimax
[10:57] more difficult. Moving now to Minimax prompts for video generation using a
[10:59] prompts for video generation using a
[10:59] prompts for video generation using a local model.
[11:00] local model.
[11:00] local model. I tested this for a few days with a lot
[11:02] I tested this for a few days with a lot
[11:02] I tested this for a few days with a lot of different combinations to improve the
[11:04] of different combinations to improve the
[11:04] of different combinations to improve the formula.
[11:05] formula.
[11:05] formula. At first, I tried a 4B Quen model, but
[11:08] At first, I tried a 4B Quen model, but
[11:08] At first, I tried a 4B Quen model, but after it still failed with some prompts,
[11:10] after it still failed with some prompts,
[11:10] after it still failed with some prompts, I tried an 8B model and got better
[11:12] I tried an 8B model and got better
[11:12] I tried an 8B model and got better results. It is not perfect every time,
[11:15] results. It is not perfect every time,
[11:15] results. It is not perfect every time, but I got good results with it. Also,
[11:18] but I got good results with it. Also,
[11:18] but I got good results with it. Also, the Minimax H3 model might interpret the
[11:20] the Minimax H3 model might interpret the
[11:20] the Minimax H3 model might interpret the same prompt differently depending on the
[11:22] same prompt differently depending on the
[11:22] same prompt differently depending on the seed.
[11:23] seed.
[11:23] seed. I tried a lot of different node
[11:25] I tried a lot of different node
[11:25] I tried a lot of different node combinations and then I decided to make
[11:27] combinations and then I decided to make
[11:27] combinations and then I decided to make a single node that has the formulas and
[11:29] a single node that has the formulas and
[11:29] a single node that has the formulas and everything it needs inside to generate
[11:31] everything it needs inside to generate
[11:31] everything it needs inside to generate the prompt, so it is easy to use.
[11:34] the prompt, so it is easy to use.
[11:34] the prompt, so it is easy to use. I first named it Min Max prompt, but I
[11:36] I first named it Min Max prompt, but I
[11:36] I first named it Min Max prompt, but I made it so I can add more formulas
[11:38] made it so I can add more formulas
[11:38] made it so I can add more formulas later. So now it is called video prompt
[11:40] later. So now it is called video prompt
[11:40] later. So now it is called video prompt Pix Aroma.
[11:41] Pix Aroma.
[11:41] Pix Aroma. You just add a short prompt and press
[11:43] You just add a short prompt and press
[11:43] You just add a short prompt and press generate and it will generate a text to
[11:46] generate and it will generate a text to
[11:46] generate and it will generate a text to video prompt. The formula I added by
[11:49] video prompt. The formula I added by
[11:49] video prompt. The formula I added by default was tested with this model.
[11:51] default was tested with this model.
[11:51] default was tested with this model. So download that model and place it in
[11:53] So download that model and place it in
[11:53] So download that model and place it in the text encoders folder.
[11:55] the text encoders folder.
[11:55] the text encoders folder. For me, the FP8 version was faster on
[11:58] For me, the FP8 version was faster on
[11:58] For me, the FP8 version was faster on the 40 series, faster than the INT8
[12:00] the 40 series, faster than the INT8
[12:00] the 40 series, faster than the INT8 version in this case. But you can try
[12:02] version in this case. But you can try
[12:02] version in this case. But you can try the INT8 version if you have a 30 series
[12:05] the INT8 version if you have a 30 series
[12:05] the INT8 version if you have a 30 series card. For me, INT8 took almost twice as
[12:08] card. For me, INT8 took almost twice as
[12:08] card. For me, INT8 took almost twice as long. Cloud says it needs around 12 GB
[12:11] long. Cloud says it needs around 12 GB
[12:11] long. Cloud says it needs around 12 GB of VRAM to work, but the only way to
[12:14] of VRAM to work, but the only way to
[12:14] of VRAM to work, but the only way to know for sure is to test it. So where is
[12:16] know for sure is to test it. So where is
[12:16] know for sure is to test it. So where is the model setup? Go to settings and from
[12:19] the model setup? Go to settings and from
[12:19] the model setup? Go to settings and from here you can select the model. I made it
[12:21] here you can select the model. I made it
[12:21] here you can select the model. I made it so the models with VL in the name are
[12:23] so the models with VL in the name are
[12:23] so the models with VL in the name are more visible since those have vision and
[12:26] more visible since those have vision and
[12:26] more visible since those have vision and can read an image.
[12:27] can read an image.
[12:27] can read an image. It can generate three types of prompts.
[12:29] It can generate three types of prompts.
[12:29] It can generate three types of prompts. Text to video, first frame to video when
[12:32] Text to video, first frame to video when
[12:32] Text to video, first frame to video when one image is connected, and first frame
[12:34] one image is connected, and first frame
[12:34] one image is connected, and first frame last frame to video when two images are
[12:36] last frame to video when two images are
[12:36] last frame to video when two images are connected.
[12:37] connected.
[12:37] connected. You can also click edit to see the
[12:39] You can also click edit to see the
[12:39] You can also click edit to see the formula I use and change it if you think
[12:41] formula I use and change it if you think
[12:41] formula I use and change it if you think you can improve it. It also has the
[12:43] you can improve it. It also has the
[12:43] you can improve it. It also has the duration in seconds here, so it helps if
[12:46] duration in seconds here, so it helps if
[12:46] duration in seconds here, so it helps if you set a similar duration before
[12:47] you set a similar duration before
[12:47] you set a similar duration before generating the prompt depending on how
[12:49] generating the prompt depending on how
[12:49] generating the prompt depending on how long you want your video to be.
[12:51] long you want your video to be.
[12:51] long you want your video to be. It does not really add the number of
[12:52] It does not really add the number of
[12:52] It does not really add the number of seconds directly into the prompt, but if
[12:55] seconds directly into the prompt, but if
[12:55] seconds directly into the prompt, but if you choose a longer duration, it can
[12:57] you choose a longer duration, it can
[12:57] you choose a longer duration, it can create a longer prompt and add more
[12:59] create a longer prompt and add more
[12:59] create a longer prompt and add more actions.
[13:00] actions.
[13:00] actions. That is useful because if you generate
[13:02] That is useful because if you generate
[13:02] That is useful because if you generate only a 5-second video and try to include
[13:04] only a 5-second video and try to include
[13:04] only a 5-second video and try to include too many actions, the video model might
[13:06] too many actions, the video model might
[13:06] too many actions, the video model might not be able to do them properly.
[13:09] not be able to do them properly.
[13:09] not be able to do them properly. For each duration, it also has a certain
[13:11] For each duration, it also has a certain
[13:11] For each duration, it also has a certain formula that is integrated with the main
[13:13] formula that is integrated with the main
[13:13] formula that is integrated with the main formula. The duration, frames, and other
[13:16] formula. The duration, frames, and other
[13:16] formula. The duration, frames, and other settings are configured for Min Max, but
[13:18] settings are configured for Min Max, but
[13:18] settings are configured for Min Max, but you can try using it with other models,
[13:19] you can try using it with other models,
[13:19] you can try using it with other models, too.
[13:20] too.
[13:20] too. Like I said, I created this mainly with
[13:22] Like I said, I created this mainly with
[13:22] Like I said, I created this mainly with Min Max in mind.
[13:24] Min Max in mind.
[13:24] Min Max in mind. You can also exclude the durations from
[13:26] You can also exclude the durations from
[13:26] You can also exclude the durations from the formulas if you want to create your
[13:28] the formulas if you want to create your
[13:28] the formulas if you want to create your own formula for something different. And
[13:30] own formula for something different. And
[13:30] own formula for something different. And do not forget to check the node help to
[13:32] do not forget to check the node help to
[13:32] do not forget to check the node help to learn more about how it works.
[13:34] learn more about how it works.
[13:34] learn more about how it works. If you do not understand something, you
[13:36] If you do not understand something, you
[13:36] If you do not understand something, you can copy the help text into Chat GPT and
[13:39] can copy the help text into Chat GPT and
[13:39] can copy the help text into Chat GPT and ask it to explain it. So, we have our
[13:42] ask it to explain it. So, we have our
[13:42] ask it to explain it. So, we have our prompt generated in a format Minimax can
[13:44] prompt generated in a format Minimax can
[13:44] prompt generated in a format Minimax can understand. The first time is slower,
[13:47] understand. The first time is slower,
[13:47] understand. The first time is slower, but after that, on my PC, it took around
[13:50] but after that, on my PC, it took around
[13:50] but after that, on my PC, it took around 11 seconds for each generation. You can
[13:53] 11 seconds for each generation. You can
[13:53] 11 seconds for each generation. You can see here that it says text to video. So,
[13:55] see here that it says text to video. So,
[13:55] see here that it says text to video. So, let me move it to the side and load an
[13:57] let me move it to the side and load an
[13:57] let me move it to the side and load an image. Let me use this ballerina. Then,
[14:00] image. Let me use this ballerina. Then,
[14:00] image. Let me use this ballerina. Then, I connect it to the first frame input.
[14:03] I connect it to the first frame input.
[14:03] I connect it to the first frame input. You can see that now it says first frame
[14:05] You can see that now it says first frame
[14:05] You can see that now it says first frame here instead of text to video.
[14:07] here instead of text to video.
[14:07] here instead of text to video. If I duplicate this image, change it to
[14:09] If I duplicate this image, change it to
[14:09] If I duplicate this image, change it to something else, and connect it to the
[14:11] something else, and connect it to the
[14:11] something else, and connect it to the last frame input, you can see that now
[14:14] last frame input, you can see that now
[14:14] last frame input, you can see that now it generates first frame last frame
[14:16] it generates first frame last frame
[14:16] it generates first frame last frame prompts. So, it is easy to adapt it to
[14:18] prompts. So, it is easy to adapt it to
[14:18] prompts. So, it is easy to adapt it to what you need. Let me disconnect the
[14:21] what you need. Let me disconnect the
[14:21] what you need. Let me disconnect the last frame and test it for first frame
[14:23] last frame and test it for first frame
[14:23] last frame and test it for first frame to video. I want the ballerina to dance
[14:26] to video. I want the ballerina to dance
[14:26] to video. I want the ballerina to dance and then disappear, and I click
[14:27] and then disappear, and I click
[14:27] and then disappear, and I click generate.
[14:28] generate.
[14:28] generate. By the way, if you plan to use this
[14:31] By the way, if you plan to use this
[14:31] By the way, if you plan to use this inside another workflow, I recommend
[14:33] inside another workflow, I recommend
[14:33] inside another workflow, I recommend enabling this free VRAM option, so it
[14:35] enabling this free VRAM option, so it
[14:36] enabling this free VRAM option, so it clears the VRAM before continuing to the
[14:38] clears the VRAM before continuing to the
[14:38] clears the VRAM before continuing to the workflow. Keeping this model in memory
[14:40] workflow. Keeping this model in memory
[14:40] workflow. Keeping this model in memory together with the Minimax model is too
[14:42] together with the Minimax model is too
[14:42] together with the Minimax model is too much for many video cards.
[14:44] much for many video cards.
[14:44] much for many video cards. You can also change the seed from fixed
[14:46] You can also change the seed from fixed
[14:46] You can also change the seed from fixed to random. If I put it inside a bigger
[14:48] to random. If I put it inside a bigger
[14:48] to random. If I put it inside a bigger workflow, I usually use a fixed seed.
[14:51] workflow, I usually use a fixed seed.
[14:51] workflow, I usually use a fixed seed. So, add a short prompt, choose the
[14:53] So, add a short prompt, choose the
[14:53] So, add a short prompt, choose the duration, and generate. And you should
[14:56] duration, and generate. And you should
[14:56] duration, and generate. And you should get better prompts compared to what you
[14:57] get better prompts compared to what you
[14:57] get better prompts compared to what you would normally write by hand.
[15:00] would normally write by hand.
[15:00] would normally write by hand. Then, you can copy them or even edit
[15:02] Then, you can copy them or even edit
[15:02] Then, you can copy them or even edit them manually before you run them in the
[15:04] them manually before you run them in the
[15:04] them manually before you run them in the Minimax workflow from episode 29.
[15:06] Minimax workflow from episode 29.
[15:06] Minimax workflow from episode 29. If I choose 15 seconds, I should get
[15:09] If I choose 15 seconds, I should get
[15:09] If I choose 15 seconds, I should get more actions there and possibly a longer
[15:11] more actions there and possibly a longer
[15:11] more actions there and possibly a longer prompt. So, play with it and see if you
[15:14] prompt. So, play with it and see if you
[15:14] prompt. So, play with it and see if you find it helpful. It is not as smart as
[15:16] find it helpful. It is not as smart as
[15:16] find it helpful. It is not as smart as Chat GPT, but it is a free model.
[15:20] Chat GPT, but it is a free model.
[15:20] Chat GPT, but it is a free model. That is all for today. Thank you legends
[15:23] That is all for today. Thank you legends
[15:23] That is all for today. Thank you legends and everyone who subscribed to the
[15:25] and everyone who subscribed to the
[15:25] and everyone who subscribed to the membership. I hope you enjoyed today's
[15:27] membership. I hope you enjoyed today's
[15:27] membership. I hope you enjoyed today's video. Leave a like and a comment to
[15:29] video. Leave a like and a comment to
[15:29] video. Leave a like and a comment to help with the YouTube algorithm. Have
[15:31] help with the YouTube algorithm. Have
[15:31] help with the YouTube algorithm. Have fun editing images with Krita.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-zy_ctqug` — delete when done._
