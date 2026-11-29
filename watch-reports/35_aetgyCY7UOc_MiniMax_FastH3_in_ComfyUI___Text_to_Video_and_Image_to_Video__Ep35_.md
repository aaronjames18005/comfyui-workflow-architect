[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-hf0iu676
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=aetgyCY7UOc
- **Title:** MiniMax FastH3 in ComfyUI | Text to Video and Image to Video (Ep35)
- **Uploader:** pixaroma
- **Duration:** 16:21 (981.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 775 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Want faster Minimax H3 video generation
[00:02] Want faster Minimax H3 video generation
[00:02] Want faster Minimax H3 video generation without giving up too much quality? In
[00:04] without giving up too much quality? In
[00:04] without giving up too much quality? In this episode, I will show you fast H3, a
[00:08] this episode, I will show you fast H3, a
[00:08] this episode, I will show you fast H3, a faster version you can run locally.
[00:14] >> [sighs]
[00:27] [music]
[00:32] [music]
[00:47] [music]
[00:54] [music]
[01:06] [music]
[01:25] >> Are you ready for action?
[01:29] >> Are you ready for action?
[01:29] >> Are you ready for action? >> [music]
[01:33] >> I used text to video for the examples
[01:35] >> I used text to video for the examples
[01:35] >> I used text to video for the examples you just saw. Now, let me show you how
[01:36] you just saw. Now, let me show you how
[01:36] you just saw. Now, let me show you how to use it. If you have easy installer
[01:39] to use it. If you have easy installer
[01:39] to use it. If you have easy installer like I do, and like I showed in episode
[01:41] like I do, and like I showed in episode
[01:41] like I do, and like I showed in episode 1, it is easy. You just open the
[01:43] 1, it is easy. You just open the
[01:43] 1, it is easy. You just open the launcher, update easy install, and that
[01:45] launcher, update easy install, and that
[01:45] launcher, update easy install, and that way you also get the latest Pix罗马 nodes.
[01:48] way you also get the latest Pix罗马 nodes.
[01:48] way you also get the latest Pix罗马 nodes. Then update ComfyUI to the stable
[01:50] Then update ComfyUI to the stable
[01:50] Then update ComfyUI to the stable version, and you are ready for the
[01:52] version, and you are ready for the
[01:52] version, and you are ready for the workflows. If you do not have easy
[01:54] workflows. If you do not have easy
[01:54] workflows. If you do not have easy installer, you need to update Pix罗马
[01:56] installer, you need to update Pix罗马
[01:56] installer, you need to update Pix罗马 nodes manually with Git pull from the
[01:58] nodes manually with Git pull from the
[01:58] nodes manually with Git pull from the custom nodes folder. Check the help
[02:01] custom nodes folder. Check the help
[02:01] custom nodes folder. Check the help section on the PixelRoma website. Then
[02:03] section on the PixelRoma website. Then
[02:03] section on the PixelRoma website. Then you should start ComfyUI normally with
[02:06] you should start ComfyUI normally with
[02:06] you should start ComfyUI normally with no attention enabled. Do not start with
[02:08] no attention enabled. Do not start with
[02:08] no attention enabled. Do not start with kitchen attention because I use the
[02:09] kitchen attention because I use the
[02:09] kitchen attention because I use the nodes inside the workflow for that. So
[02:12] nodes inside the workflow for that. So
[02:12] nodes inside the workflow for that. So you start ComfyUI normally either in the
[02:14] you start ComfyUI normally either in the
[02:14] you start ComfyUI normally either in the browser or in desktop mode. When ComfyUI
[02:17] browser or in desktop mode. When ComfyUI
[02:17] browser or in desktop mode. When ComfyUI is open, you can add a version check
[02:19] is open, you can add a version check
[02:19] is open, you can add a version check node to make sure you have the same
[02:21] node to make sure you have the same
[02:21] node to make sure you have the same ComfyUI version and PixelRoma nodes
[02:23] ComfyUI version and PixelRoma nodes
[02:23] ComfyUI version and PixelRoma nodes version that I have. Then download the
[02:25] version that I have. Then download the
[02:25] version that I have. Then download the workflows for free. For today, I have
[02:28] workflows for free. For today, I have
[02:28] workflows for free. For today, I have three workflows that I tested over a few
[02:30] three workflows that I tested over a few
[02:30] three workflows that I tested over a few days. The longest part was building the
[02:32] days. The longest part was building the
[02:32] days. The longest part was building the formulas for the prompts, which took a
[02:34] formulas for the prompts, which took a
[02:34] formulas for the prompts, which took a lot of testing. So let me start with the
[02:36] lot of testing. So let me start with the
[02:36] lot of testing. So let me start with the text to video workflow since it is the
[02:38] text to video workflow since it is the
[02:38] text to video workflow since it is the simplest one. You can see these top
[02:40] simplest one. You can see these top
[02:40] simplest one. You can see these top three nodes are used to speed things up
[02:43] three nodes are used to speed things up
[02:43] three nodes are used to speed things up using kitchen attention and sparse
[02:45] using kitchen attention and sparse
[02:45] using kitchen attention and sparse attention. That is why I started ComfyUI
[02:47] attention. That is why I started ComfyUI
[02:48] attention. That is why I started ComfyUI normally without any attention enabled.
[02:50] normally without any attention enabled.
[02:50] normally without any attention enabled. Then on the left, you have all the
[02:52] Then on the left, you have all the
[02:52] Then on the left, you have all the models you need. This is the main AI
[02:54] models you need. This is the main AI
[02:54] models you need. This is the main AI model you need called fast H3, which
[02:57] model you need called fast H3, which
[02:57] model you need called fast H3, which uses eight steps in the K sampler. Here
[03:00] uses eight steps in the K sampler. Here
[03:00] uses eight steps in the K sampler. Here you have more versions and information
[03:02] you have more versions and information
[03:02] you have more versions and information about the license. As you remember, in
[03:04] about the license. As you remember, in
[03:04] about the license. As you remember, in some regions the model is not available
[03:06] some regions the model is not available
[03:06] some regions the model is not available unless you ask them for a license. Check
[03:08] unless you ask them for a license. Check
[03:08] unless you ask them for a license. Check episode 29 for more information about
[03:10] episode 29 for more information about
[03:10] episode 29 for more information about that. You just click the download button
[03:13] that. You just click the download button
[03:13] that. You just click the download button and download the model into the
[03:14] and download the model into the
[03:14] and download the model into the diffusion folder inside the H3 folder.
[03:17] diffusion folder inside the H3 folder.
[03:17] diffusion folder inside the H3 folder. Then, if you used MiniMax before, you
[03:20] Then, if you used MiniMax before, you
[03:20] Then, if you used MiniMax before, you should already have the rest of the
[03:21] should already have the rest of the
[03:21] should already have the rest of the models. And here's a free Google Gemini
[03:24] models. And here's a free Google Gemini
[03:24] models. And here's a free Google Gemini gem I created. In the workflows archive,
[03:27] gem I created. In the workflows archive,
[03:27] gem I created. In the workflows archive, I also included the formulas I used for
[03:29] I also included the formulas I used for
[03:29] I also included the formulas I used for it. So you can use them with Gemini or
[03:30] it. So you can use them with Gemini or
[03:31] it. So you can use them with Gemini or Claude. For custom nodes, we only use
[03:33] Claude. For custom nodes, we only use
[03:33] Claude. For custom nodes, we only use PixelRoma nodes and ComfyUI nodes. And
[03:36] PixelRoma nodes and ComfyUI nodes. And
[03:36] PixelRoma nodes and ComfyUI nodes. And here you have more information about
[03:38] here you have more information about
[03:38] here you have more information about what each node does, so I do not have to
[03:40] what each node does, so I do not have to
[03:40] what each node does, so I do not have to explain every node again in each
[03:42] explain every node again in each
[03:42] explain every node again in each episode. You can read that, then
[03:44] episode. You can read that, then
[03:44] episode. You can read that, then collapse it or delete it afterward if
[03:46] collapse it or delete it afterward if
[03:46] collapse it or delete it afterward if you want. After the models are
[03:47] you want. After the models are
[03:47] you want. After the models are downloaded, press R to refresh the node
[03:50] downloaded, press R to refresh the node
[03:50] downloaded, press R to refresh the node definitions. Then everything should
[03:52] definitions. Then everything should
[03:52] definitions. Then everything should become available in the orange nodes, or
[03:55] become available in the orange nodes, or
[03:55] become available in the orange nodes, or you can select the models manually if
[03:56] you can select the models manually if
[03:57] you can select the models manually if you use different folders or different
[03:58] you use different folders or different
[03:58] you use different folders or different versions.
[03:59] versions.
[04:00] versions. The workflow is simple. You only need
[04:01] The workflow is simple. You only need
[04:01] The workflow is simple. You only need three steps. First, you decide on the
[04:04] three steps. First, you decide on the
[04:04] three steps. First, you decide on the orientation, whether you want portrait
[04:06] orientation, whether you want portrait
[04:06] orientation, whether you want portrait or landscape. Here I have the
[04:08] or landscape. Here I have the
[04:08] or landscape. Here I have the recommended sizes. I usually use the
[04:10] recommended sizes. I usually use the
[04:10] recommended sizes. I usually use the ones with stars because they are faster,
[04:13] ones with stars because they are faster,
[04:13] ones with stars because they are faster, but if you have a lot of VRAM, you can
[04:15] but if you have a lot of VRAM, you can
[04:15] but if you have a lot of VRAM, you can go up to full HD. Then you select the
[04:17] go up to full HD. Then you select the
[04:18] go up to full HD. Then you select the duration. You can generate from 4
[04:20] duration. You can generate from 4
[04:20] duration. You can generate from 4 seconds up to 15 seconds. After that, it
[04:23] seconds up to 15 seconds. After that, it
[04:23] seconds up to 15 seconds. After that, it starts to mess up the audio. If you
[04:25] starts to mess up the audio. If you
[04:25] starts to mess up the audio. If you click on settings, you can add more
[04:27] click on settings, you can add more
[04:27] click on settings, you can add more duration values there. I added the ones
[04:29] duration values there. I added the ones
[04:30] duration values there. I added the ones I use the most. Step three is the
[04:32] I use the most. Step three is the
[04:32] I use the most. Step three is the prompt. I usually use AI to generate the
[04:35] prompt. I usually use AI to generate the
[04:35] prompt. I usually use AI to generate the prompt because it is quite long. Then
[04:37] prompt because it is quite long. Then
[04:37] prompt because it is quite long. Then you can use either a fixed seed or
[04:39] you can use either a fixed seed or
[04:39] you can use either a fixed seed or random. In this example, I used a fixed
[04:42] random. In this example, I used a fixed
[04:42] random. In this example, I used a fixed seed, but feel free to change it to
[04:44] seed, but feel free to change it to
[04:44] seed, but feel free to change it to random so each generation looks
[04:46] random so each generation looks
[04:46] random so each generation looks different even with the same prompt. And
[04:48] different even with the same prompt. And
[04:48] different even with the same prompt. And here we will have the final result. So,
[04:50] here we will have the final result. So,
[04:50] here we will have the final result. So, let me give it a try and test everything
[04:52] let me give it a try and test everything
[04:52] let me give it a try and test everything from start to finish. First, I will
[04:54] from start to finish. First, I will
[04:54] from start to finish. First, I will generate a prompt with Google Gemini,
[04:57] generate a prompt with Google Gemini,
[04:57] generate a prompt with Google Gemini, and you have the link here.
[04:59] and you have the link here.
[04:59] and you have the link here. This gem works great. It is just that
[05:01] This gem works great. It is just that
[05:01] This gem works great. It is just that Gemini can be stubborn sometimes and try
[05:03] Gemini can be stubborn sometimes and try
[05:03] Gemini can be stubborn sometimes and try to generate a video if you do not
[05:05] to generate a video if you do not
[05:05] to generate a video if you do not clearly mention that you want only a
[05:07] clearly mention that you want only a
[05:07] clearly mention that you want only a prompt. If that happens, just stop it
[05:10] prompt. If that happens, just stop it
[05:10] prompt. If that happens, just stop it and ask again for a prompt. You can also
[05:12] and ask again for a prompt. You can also
[05:12] and ask again for a prompt. You can also use Claude with the formulas from the
[05:14] use Claude with the formulas from the
[05:14] use Claude with the formulas from the workflows archive, but in general, it
[05:17] workflows archive, but in general, it
[05:17] workflows archive, but in general, it should work fine. So, let me show you an
[05:19] should work fine. So, let me show you an
[05:19] should work fine. So, let me show you an example for a black cat, like a
[05:21] example for a black cat, like a
[05:21] example for a black cat, like a Halloween cat prompt. You can see it
[05:23] Halloween cat prompt. You can see it
[05:23] Halloween cat prompt. You can see it generates only the prompt, and you can
[05:25] generates only the prompt, and you can
[05:25] generates only the prompt, and you can copy it from here.
[05:26] copy it from here.
[05:26] copy it from here. Then you go to ComfyUI and replace the
[05:28] Then you go to ComfyUI and replace the
[05:28] Then you go to ComfyUI and replace the prompt with a single click, and you can
[05:31] prompt with a single click, and you can
[05:31] prompt with a single click, and you can see how we got the full description. We
[05:33] see how we got the full description. We
[05:33] see how we got the full description. We can also see the sound effects and the
[05:34] can also see the sound effects and the
[05:34] can also see the sound effects and the music, which sometimes you do not get
[05:37] music, which sometimes you do not get
[05:37] music, which sometimes you do not get unless you specifically ask for them
[05:39] unless you specifically ask for them
[05:39] unless you specifically ask for them when requesting a prompt. So, we check
[05:41] when requesting a prompt. So, we check
[05:41] when requesting a prompt. So, we check again to make sure the orientation and
[05:43] again to make sure the orientation and
[05:43] again to make sure the orientation and size are correct, and I will test the
[05:45] size are correct, and I will test the
[05:45] size are correct, and I will test the small size first and use 5 seconds. Then
[05:48] small size first and use 5 seconds. Then
[05:48] small size first and use 5 seconds. Then I click run. While it generates, you can
[05:51] I click run. While it generates, you can
[05:51] I click run. While it generates, you can see all the tests I did and how much
[05:52] see all the tests I did and how much
[05:52] see all the tests I did and how much time each one takes on my 24 GB VRAM
[05:55] time each one takes on my 24 GB VRAM
[05:55] time each one takes on my 24 GB VRAM card. The fastest is 5 seconds at a
[05:58] card. The fastest is 5 seconds at a
[05:58] card. The fastest is 5 seconds at a small resolution. The bigger you go, the
[06:01] small resolution. The bigger you go, the
[06:01] small resolution. The bigger you go, the more time it takes. Usually, more
[06:03] more time it takes. Usually, more
[06:03] more time it takes. Usually, more seconds means more time, but what
[06:05] seconds means more time, but what
[06:05] seconds means more time, but what affects the speed the most is the
[06:07] affects the speed the most is the
[06:07] affects the speed the most is the resolution. You can see that as the size
[06:10] resolution. You can see that as the size
[06:10] resolution. You can see that as the size increases, the generation time goes up a
[06:12] increases, the generation time goes up a
[06:12] increases, the generation time goes up a lot. Also, the first run is like a
[06:15] lot. Also, the first run is like a
[06:15] lot. Also, the first run is like a warm-up, so it is slower, but after that
[06:17] warm-up, so it is slower, but after that
[06:17] warm-up, so it is slower, but after that it should be faster. You can read more
[06:19] it should be faster. You can read more
[06:19] it should be faster. You can read more information there and test things
[06:21] information there and test things
[06:21] information there and test things yourself. So, let me see what I got in
[06:23] yourself. So, let me see what I got in
[06:23] yourself. So, let me see what I got in 44 seconds.
[06:37] Now, you can notice that for this
[06:38] Now, you can notice that for this
[06:39] Now, you can notice that for this specific prompt and seed, I got a
[06:41] specific prompt and seed, I got a
[06:41] specific prompt and seed, I got a low-quality result.
[06:42] low-quality result.
[06:42] low-quality result. That can happen sometimes. I think it is
[06:45] That can happen sometimes. I think it is
[06:45] That can happen sometimes. I think it is related to how the model was trained on
[06:47] related to how the model was trained on
[06:47] related to how the model was trained on certain styles, but it happens rarely.
[06:49] certain styles, but it happens rarely.
[06:49] certain styles, but it happens rarely. Just something to keep in mind. If it
[06:51] Just something to keep in mind. If it
[06:51] Just something to keep in mind. If it happens, try a different seed or prompt,
[06:54] happens, try a different seed or prompt,
[06:54] happens, try a different seed or prompt, or increase the resolution. That can
[06:56] or increase the resolution. That can
[06:56] or increase the resolution. That can help, too. So, let me try this size,
[06:58] help, too. So, let me try this size,
[06:58] help, too. So, let me try this size, since it is big enough, but does not
[07:00] since it is big enough, but does not
[07:00] since it is big enough, but does not take too many minutes to generate. This
[07:02] take too many minutes to generate. This
[07:02] take too many minutes to generate. This time it took under 2 minutes. It should
[07:05] time it took under 2 minutes. It should
[07:05] time it took under 2 minutes. It should have taken less, but I am also
[07:06] have taken less, but I am also
[07:06] have taken less, but I am also recording, and that uses some of my
[07:08] recording, and that uses some of my
[07:08] recording, and that uses some of my memory.
[07:15] >> [music]
[07:17] >> [music]
[07:17] >> [music] >> You can see that this time the quality
[07:18] >> You can see that this time the quality
[07:18] >> You can see that this time the quality is better. But like I said, it depends
[07:21] is better. But like I said, it depends
[07:21] is better. But like I said, it depends on the style and the prompt. So, let me
[07:23] on the style and the prompt. So, let me
[07:23] on the style and the prompt. So, let me try something else that does not involve
[07:25] try something else that does not involve
[07:25] try something else that does not involve fantasy and similar things, so we can
[07:28] fantasy and similar things, so we can
[07:28] fantasy and similar things, so we can get a more realistic result.
[07:30] get a more realistic result.
[07:30] get a more realistic result. I like to mention that it is a video
[07:31] I like to mention that it is a video
[07:31] I like to mention that it is a video prompt, just to make sure it does not
[07:33] prompt, just to make sure it does not
[07:33] prompt, just to make sure it does not try to generate a video instead of only
[07:35] try to generate a video instead of only
[07:35] try to generate a video instead of only the prompt. Then I mention the subject
[07:38] the prompt. Then I mention the subject
[07:38] the prompt. Then I mention the subject and the environment. The more things you
[07:40] and the environment. The more things you
[07:40] and the environment. The more things you mention, the less chance the AI has to
[07:43] mention, the less chance the AI has to
[07:43] mention, the less chance the AI has to invent things for you. I like to put
[07:45] invent things for you. I like to put
[07:45] invent things for you. I like to put text in quotes, both for things I want
[07:47] text in quotes, both for things I want
[07:47] text in quotes, both for things I want to appear and for the text I want it to
[07:49] to appear and for the text I want it to
[07:49] to appear and for the text I want it to say, so it is clearer for the AI. I also
[07:52] say, so it is clearer for the AI. I also
[07:53] say, so it is clearer for the AI. I also mention the number of seconds, so it
[07:54] mention the number of seconds, so it
[07:54] mention the number of seconds, so it knows roughly how long the scene should
[07:56] knows roughly how long the scene should
[07:56] knows roughly how long the scene should be and how many actions it can fit. And
[07:58] be and how many actions it can fit. And
[07:58] be and how many actions it can fit. And I got the long prompt, which I will
[08:00] I got the long prompt, which I will
[08:00] I got the long prompt, which I will paste or replace in ComfyUI. We can also
[08:04] paste or replace in ComfyUI. We can also
[08:04] paste or replace in ComfyUI. We can also see how the prompt is structured. We
[08:06] see how the prompt is structured. We
[08:06] see how the prompt is structured. We have the language here, since it can
[08:08] have the language here, since it can
[08:08] have the language here, since it can support multiple languages, and it is
[08:10] support multiple languages, and it is
[08:10] support multiple languages, and it is set to English. We also have S1 here,
[08:13] set to English. We also have S1 here,
[08:13] set to English. We also have S1 here, which refers to speaker one, since we
[08:15] which refers to speaker one, since we
[08:15] which refers to speaker one, since we can have more speakers. I will show you
[08:17] can have more speakers. I will show you
[08:17] can have more speakers. I will show you in a minute how that works. So, it is
[08:19] in a minute how that works. So, it is
[08:19] in a minute how that works. So, it is quite easy to make prompts with AI if
[08:21] quite easy to make prompts with AI if
[08:22] quite easy to make prompts with AI if the model is good enough, like Claude,
[08:24] the model is good enough, like Claude,
[08:24] the model is good enough, like Claude, Gemini, or ChatGPT. I will test a small
[08:27] Gemini, or ChatGPT. I will test a small
[08:27] Gemini, or ChatGPT. I will test a small size, since it is faster, just to see if
[08:30] size, since it is faster, just to see if
[08:30] size, since it is faster, just to see if we can still get nice results even at a
[08:32] we can still get nice results even at a
[08:32] we can still get nice results even at a smaller size. And it took 53 seconds,
[08:35] smaller size. And it took 53 seconds,
[08:35] smaller size. And it took 53 seconds, and from the preview, it looks okay.
[08:38] and from the preview, it looks okay.
[08:38] and from the preview, it looks okay. >> This is a Minimax text-to-video [music]
[08:40] >> This is a Minimax text-to-video [music]
[08:41] >> This is a Minimax text-to-video [music] test. Do you like it?
[08:43] test. Do you like it?
[08:43] test. Do you like it? This is a Minimax text-to-video [music]
[08:46] This is a Minimax text-to-video [music]
[08:46] This is a Minimax text-to-video [music] test. Do you like it?
[08:49] test. Do you like it?
[08:49] test. Do you like it? >> So, I would say the result is quite
[08:50] >> So, I would say the result is quite
[08:50] >> So, I would say the result is quite okay, considering that we have some
[08:52] okay, considering that we have some
[08:52] okay, considering that we have some models that take longer just to generate
[08:54] models that take longer just to generate
[08:54] models that take longer just to generate an image, and here we got a 5-second
[08:57] an image, and here we got a 5-second
[08:57] an image, and here we got a 5-second video in that time. Even though it was a
[08:59] video in that time. Even though it was a
[08:59] video in that time. Even though it was a small resolution, the quality was still
[09:01] small resolution, the quality was still
[09:01] small resolution, the quality was still quite okay. Now, I will try a different
[09:03] quite okay. Now, I will try a different
[09:03] quite okay. Now, I will try a different prompt. This time, I want a dialogue
[09:06] prompt. This time, I want a dialogue
[09:06] prompt. This time, I want a dialogue between a man and a woman, like a
[09:07] between a man and a woman, like a
[09:08] between a man and a woman, like a podcast, where the man asks something
[09:10] podcast, where the man asks something
[09:10] podcast, where the man asks something and the woman responds. And I'm
[09:12] and the woman responds. And I'm
[09:12] and the woman responds. And I'm replacing the prompt, and let me show
[09:14] replacing the prompt, and let me show
[09:14] replacing the prompt, and let me show you what is different. We can see here
[09:16] you what is different. We can see here
[09:16] you what is different. We can see here the spoken text by the man, and we have
[09:19] the spoken text by the man, and we have
[09:19] the spoken text by the man, and we have S1 to show that he is speaker one and
[09:21] S1 to show that he is speaker one and
[09:21] S1 to show that he is speaker one and that he speaks in English. Then, we have
[09:23] that he speaks in English. Then, we have
[09:23] that he speaks in English. Then, we have speaker two, who is the woman, and she
[09:26] speaker two, who is the woman, and she
[09:26] speaker two, who is the woman, and she also speaks in English. Then, we have
[09:28] also speaks in English. Then, we have
[09:28] also speaks in English. Then, we have the sound effects and no music, because
[09:30] the sound effects and no music, because
[09:30] the sound effects and no music, because when we have speech, we usually want it
[09:32] when we have speech, we usually want it
[09:32] when we have speech, we usually want it to be clear, and it usually does not add
[09:35] to be clear, and it usually does not add
[09:35] to be clear, and it usually does not add music. But, you can request something
[09:37] music. But, you can request something
[09:37] music. But, you can request something like subtle background music if you
[09:38] like subtle background music if you
[09:38] like subtle background music if you want. I will go with landscape, so it
[09:40] want. I will go with landscape, so it
[09:40] want. I will go with landscape, so it has enough space for both the man and
[09:42] has enough space for both the man and
[09:42] has enough space for both the man and the woman, and 5 seconds should be
[09:44] the woman, and 5 seconds should be
[09:44] the woman, and 5 seconds should be enough to say all the sentences and
[09:46] enough to say all the sentences and
[09:46] enough to say all the sentences and avoid getting cut off in the middle of a
[09:48] avoid getting cut off in the middle of a
[09:48] avoid getting cut off in the middle of a sentence. And for some reason, it took
[09:50] sentence. And for some reason, it took
[09:50] sentence. And for some reason, it took longer than it should have in landscape
[09:52] longer than it should have in landscape
[09:52] longer than it should have in landscape mode. I am not sure if some recent
[09:54] mode. I am not sure if some recent
[09:54] mode. I am not sure if some recent updates changed something in ComfyUI, or
[09:57] updates changed something in ComfyUI, or
[09:57] updates changed something in ComfyUI, or if it was something related to memory,
[09:59] if it was something related to memory,
[10:00] if it was something related to memory, but it happened to me a few times where
[10:01] but it happened to me a few times where
[10:01] but it happened to me a few times where it took longer than expected.
[10:04] it took longer than expected.
[10:04] it took longer than expected. Who are you?
[10:07] Who are you?
[10:07] Who are you? >> I am Pixagirl.
[10:09] >> I am Pixagirl.
[10:09] >> I am Pixagirl. >> Who are you?
[10:12] >> Who are you?
[10:12] >> Who are you? >> I am Pixagirl.
[10:15] >> I am Pixagirl.
[10:15] >> I am Pixagirl. >> Still, the result is not bad for this
[10:17] >> Still, the result is not bad for this
[10:18] >> Still, the result is not bad for this small resolution. Let me see if we can
[10:20] small resolution. Let me see if we can
[10:20] small resolution. Let me see if we can improve it and get better quality.
[10:23] improve it and get better quality.
[10:23] improve it and get better quality. Who are you?
[10:25] Who are you?
[10:25] Who are you? >> I am Pixagirl.
[10:28] >> I am Pixagirl.
[10:28] >> I am Pixagirl. >> Who are you?
[10:30] >> Who are you?
[10:30] >> Who are you? >> I am Pixagirl.
[10:34] >> I am Pixagirl.
[10:34] >> I am Pixagirl. >> Now, let me move to first frame to
[10:36] >> Now, let me move to first frame to
[10:36] >> Now, let me move to first frame to video, so we can control the actual
[10:38] video, so we can control the actual
[10:38] video, so we can control the actual subjects that appear. The models for
[10:40] subjects that appear. The models for
[10:40] subjects that appear. The models for this workflow are the same. What is
[10:42] this workflow are the same. What is
[10:42] this workflow are the same. What is different here is that now we load an
[10:44] different here is that now we load an
[10:44] different here is that now we load an image, like I have here with this bunny.
[10:47] image, like I have here with this bunny.
[10:47] image, like I have here with this bunny. You can use the upload button. I will
[10:48] You can use the upload button. I will
[10:49] You can use the upload button. I will run it and show you the rest of the
[10:50] run it and show you the rest of the
[10:50] run it and show you the rest of the workflow.
[10:51] workflow.
[10:51] workflow. Here it is using a node to set the
[10:53] Here it is using a node to set the
[10:53] Here it is using a node to set the longest side for the video. So, no
[10:55] longest side for the video. So, no
[10:55] longest side for the video. So, no matter what ratio you have, it will make
[10:57] matter what ratio you have, it will make
[10:57] matter what ratio you have, it will make it compatible by using a multiple of 32.
[11:00] it compatible by using a multiple of 32.
[11:00] it compatible by using a multiple of 32. I added a few sizes here that you can
[11:02] I added a few sizes here that you can
[11:02] I added a few sizes here that you can try for the longest side, and you can
[11:04] try for the longest side, and you can
[11:04] try for the longest side, and you can see the final size and the video size
[11:06] see the final size and the video size
[11:06] see the final size and the video size from here. If you need more sizes, go to
[11:09] from here. If you need more sizes, go to
[11:09] from here. If you need more sizes, go to settings and just replace the numbers
[11:11] settings and just replace the numbers
[11:11] settings and just replace the numbers with your own sizes.
[11:12] with your own sizes.
[11:12] with your own sizes. Then, if you want to crop to a certain
[11:14] Then, if you want to crop to a certain
[11:14] Then, if you want to crop to a certain ratio, you can do that, but I prefer to
[11:17] ratio, you can do that, but I prefer to
[11:17] ratio, you can do that, but I prefer to load the image in the right ratio and
[11:19] load the image in the right ratio and
[11:19] load the image in the right ratio and use keep ratio. The prompt is a little
[11:21] use keep ratio. The prompt is a little
[11:21] use keep ratio. The prompt is a little different, but you have the formula in
[11:23] different, but you have the formula in
[11:23] different, but you have the formula in Google Gem for that, too. It keeps the
[11:25] Google Gem for that, too. It keeps the
[11:25] Google Gem for that, too. It keeps the image and animates it. You can see that
[11:27] image and animates it. You can see that
[11:28] image and animates it. You can see that in the Min Max H3 node, in the first
[11:30] in the Min Max H3 node, in the first
[11:30] in the Min Max H3 node, in the first workflow, we did not have a frame
[11:32] workflow, we did not have a frame
[11:32] workflow, we did not have a frame connected. In this one, we have the
[11:34] connected. In this one, we have the
[11:34] connected. In this one, we have the first frame connected here, so it knows
[11:37] first frame connected here, so it knows
[11:37] first frame connected here, so it knows what image to use. Later, we will also
[11:40] what image to use. Later, we will also
[11:40] what image to use. Later, we will also have the last frame connected. I also
[11:42] have the last frame connected. I also
[11:42] have the last frame connected. I also included a free VRAM node here, but you
[11:44] included a free VRAM node here, but you
[11:44] included a free VRAM node here, but you can right-click it and choose bypass if
[11:47] can right-click it and choose bypass if
[11:47] can right-click it and choose bypass if you do not want to use it. It took 47
[11:49] you do not want to use it. It took 47
[11:49] you do not want to use it. It took 47 seconds, and I got this.
[11:52] seconds, and I got this.
[11:52] seconds, and I got this. >> Hey, I am Pixar Bunny. Welcome to
[11:55] >> Hey, I am Pixar Bunny. Welcome to
[11:55] >> Hey, I am Pixar Bunny. Welcome to Pixaroma.
[11:57] Pixaroma.
[11:57] Pixaroma. Hey, I am Pixar Bunny. Welcome to
[12:00] Hey, I am Pixar Bunny. Welcome to
[12:00] Hey, I am Pixar Bunny. Welcome to Pixaroma.
[12:03] Pixaroma.
[12:03] Pixaroma. >> The result is quite nice, and here you
[12:05] >> The result is quite nice, and here you
[12:05] >> The result is quite nice, and here you can see how long it takes. It can take a
[12:06] can see how long it takes. It can take a
[12:07] can see how long it takes. It can take a few seconds longer than the
[12:08] few seconds longer than the
[12:08] few seconds longer than the text-to-video workflow. And now, let me
[12:10] text-to-video workflow. And now, let me
[12:10] text-to-video workflow. And now, let me move to the last one, the first frame
[12:13] move to the last one, the first frame
[12:13] move to the last one, the first frame and last frame workflow. You can see
[12:15] and last frame workflow. You can see
[12:15] and last frame workflow. You can see both images are now connected here, so
[12:17] both images are now connected here, so
[12:18] both images are now connected here, so we have the first image that starts the
[12:19] we have the first image that starts the
[12:19] we have the first image that starts the video, and the last frame is the image
[12:22] video, and the last frame is the image
[12:22] video, and the last frame is the image that the video will end with. We also
[12:24] that the video will end with. We also
[12:24] that the video will end with. We also have the prompt, which now mentions both
[12:26] have the prompt, which now mentions both
[12:26] have the prompt, which now mentions both pictures, and the rest is similar to the
[12:28] pictures, and the rest is similar to the
[12:28] pictures, and the rest is similar to the other workflows. For the last image, I
[12:31] other workflows. For the last image, I
[12:31] other workflows. For the last image, I added this node to make sure it crops
[12:33] added this node to make sure it crops
[12:33] added this node to make sure it crops the image and matches the first frame,
[12:35] the image and matches the first frame,
[12:35] the image and matches the first frame, just in case your image is different.
[12:37] just in case your image is different.
[12:37] just in case your image is different. And now, I will run the workflow. By the
[12:40] And now, I will run the workflow. By the
[12:40] And now, I will run the workflow. By the way, I did not show you this in the
[12:41] way, I did not show you this in the
[12:41] way, I did not show you this in the first frame-to-video workflow, but in
[12:44] first frame-to-video workflow, but in
[12:44] first frame-to-video workflow, but in the note, we have this link for the gem
[12:46] the note, we have this link for the gem
[12:46] the note, we have this link for the gem for that workflow, since it is different
[12:48] for that workflow, since it is different
[12:48] for that workflow, since it is different from the text-to-video one. You can
[12:50] from the text-to-video one. You can
[12:50] from the text-to-video one. You can paste or upload the image there and ask
[12:52] paste or upload the image there and ask
[12:52] paste or upload the image there and ask for a prompt. And for the first frame
[12:54] for a prompt. And for the first frame
[12:54] for a prompt. And for the first frame and last frame workflow, again, it uses
[12:57] and last frame workflow, again, it uses
[12:57] and last frame workflow, again, it uses a different formula that knows how to
[12:58] a different formula that knows how to
[12:58] a different formula that knows how to end on that last frame, so it is a
[13:01] end on that last frame, so it is a
[13:01] end on that last frame, so it is a different Google gem. And in 50 seconds,
[13:04] different Google gem. And in 50 seconds,
[13:04] different Google gem. And in 50 seconds, I got this result.
[13:06] I got this result.
[13:06] I got this result. >> I am the Pixar Bunny. Do you like my
[13:09] >> I am the Pixar Bunny. Do you like my
[13:09] >> I am the Pixar Bunny. Do you like my outfit?
[13:12] outfit?
[13:12] outfit? I am the Pixar Bunny. Do you like my
[13:14] I am the Pixar Bunny. Do you like my
[13:14] I am the Pixar Bunny. Do you like my outfit?
[13:16] outfit?
[13:17] outfit? >> I replaced the last frame with something
[13:18] >> I replaced the last frame with something
[13:19] >> I replaced the last frame with something different to see if I could make a
[13:20] different to see if I could make a
[13:20] different to see if I could make a transition from that first image to that
[13:22] transition from that first image to that
[13:22] transition from that first image to that cartoon bunny image.
[13:24] cartoon bunny image.
[13:24] cartoon bunny image. You can upload both images to Google
[13:26] You can upload both images to Google
[13:26] You can upload both images to Google Gemini or make a screenshot that shows
[13:28] Gemini or make a screenshot that shows
[13:28] Gemini or make a screenshot that shows both images.
[13:30] both images.
[13:30] both images. Then I go to Google Gemini, paste the
[13:32] Then I go to Google Gemini, paste the
[13:32] Then I go to Google Gemini, paste the image, and ask for a prompt while also
[13:34] image, and ask for a prompt while also
[13:34] image, and ask for a prompt while also describing what I want to happen.
[13:37] describing what I want to happen.
[13:37] describing what I want to happen. And I got the prompt, which I will now
[13:39] And I got the prompt, which I will now
[13:39] And I got the prompt, which I will now test in ComfyUI. The description looks
[13:41] test in ComfyUI. The description looks
[13:41] test in ComfyUI. The description looks okay in the prompt, but the real test is
[13:44] okay in the prompt, but the real test is
[13:44] okay in the prompt, but the real test is whether that transition works well. And
[13:46] whether that transition works well. And
[13:46] whether that transition works well. And this is the result.
[13:48] this is the result.
[13:48] this is the result. >> [music]
[13:53] [music]
[13:58] >> So, this workflow can be quite useful in
[14:00] >> So, this workflow can be quite useful in
[14:00] >> So, this workflow can be quite useful in many situations. If you go to the Pixai
[14:02] many situations. If you go to the Pixai
[14:02] many situations. If you go to the Pixai Rama website, besides the ComfyUI
[14:04] Rama website, besides the ComfyUI
[14:04] Rama website, besides the ComfyUI workflows, you also have cloud workflows
[14:07] workflows, you also have cloud workflows
[14:07] workflows, you also have cloud workflows and Google gems that get updated from
[14:09] and Google gems that get updated from
[14:09] and Google gems that get updated from time to time with new workflows and new
[14:11] time to time with new workflows and new
[14:11] time to time with new workflows and new gems. So, for today, you can test the
[14:14] gems. So, for today, you can test the
[14:14] gems. So, for today, you can test the three workflows I made in the cloud on
[14:16] three workflows I made in the cloud on
[14:16] three workflows I made in the cloud on the Running Hub website. You can sort
[14:18] the Running Hub website. You can sort
[14:18] the Running Hub website. You can sort them by text-to-video or image-to-video,
[14:21] them by text-to-video or image-to-video,
[14:21] them by text-to-video or image-to-video, then just click on this button. The
[14:22] then just click on this button. The
[14:22] then just click on this button. The workflow will open, but you need to be
[14:24] workflow will open, but you need to be
[14:24] workflow will open, but you need to be logged in. You get a few free each day,
[14:27] logged in. You get a few free each day,
[14:27] logged in. You get a few free each day, and the subscription is quite cheap
[14:29] and the subscription is quite cheap
[14:29] and the subscription is quite cheap compared to many other platforms. Click
[14:31] compared to many other platforms. Click
[14:31] compared to many other platforms. Click launch on cloud and wait for it to load.
[14:34] launch on cloud and wait for it to load.
[14:34] launch on cloud and wait for it to load. Then you can zoom in, and you do not
[14:36] Then you can zoom in, and you do not
[14:36] Then you can zoom in, and you do not have to worry about models being loaded
[14:38] have to worry about models being loaded
[14:38] have to worry about models being loaded correctly or about dependencies. You can
[14:40] correctly or about dependencies. You can
[14:40] correctly or about dependencies. You can just focus on creating. Do not forget to
[14:43] just focus on creating. Do not forget to
[14:43] just focus on creating. Do not forget to choose the orientation and size. Just
[14:45] choose the orientation and size. Just
[14:45] choose the orientation and size. Just keep in mind that the default run option
[14:47] keep in mind that the default run option
[14:47] keep in mind that the default run option uses a 24 GB VRAM card and is the
[14:50] uses a 24 GB VRAM card and is the
[14:50] uses a 24 GB VRAM card and is the cheapest. I'm not sure if it can handle
[14:52] cheapest. I'm not sure if it can handle
[14:52] cheapest. I'm not sure if it can handle full HD for 15 seconds because I only
[14:55] full HD for 15 seconds because I only
[14:55] full HD for 15 seconds because I only tested full HD with 5-second videos. But
[14:58] tested full HD with 5-second videos. But
[14:58] tested full HD with 5-second videos. But you also have those other run options
[15:00] you also have those other run options
[15:00] you also have those other run options that cost more credits and use more
[15:02] that cost more credits and use more
[15:02] that cost more credits and use more VRAM. Choose the duration you want, add
[15:05] VRAM. Choose the duration you want, add
[15:05] VRAM. Choose the duration you want, add the long prompt using Google Gemini, and
[15:07] the long prompt using Google Gemini, and
[15:07] the long prompt using Google Gemini, and then click run.
[15:08] then click run.
[15:09] then click run. When you do that, the task list will
[15:10] When you do that, the task list will
[15:10] When you do that, the task list will open. You can see that I generated a few
[15:13] open. You can see that I generated a few
[15:13] open. You can see that I generated a few videos with it, and depending on your
[15:14] videos with it, and depending on your
[15:14] videos with it, and depending on your subscription, you can run between three
[15:17] subscription, you can run between three
[15:17] subscription, you can run between three and five workflows in parallel. Compared
[15:19] and five workflows in parallel. Compared
[15:20] and five workflows in parallel. Compared with the local version, where I can only
[15:21] with the local version, where I can only
[15:21] with the local version, where I can only run one workflow at a time. This makes
[15:24] run one workflow at a time. This makes
[15:24] run one workflow at a time. This makes it easier for me to test more things at
[15:26] it easier for me to test more things at
[15:26] it easier for me to test more things at once. It uses the same model as the
[15:28] once. It uses the same model as the
[15:29] once. It uses the same model as the local workflow, so the results should be
[15:31] local workflow, so the results should be
[15:31] local workflow, so the results should be similar. It can also be useful for
[15:33] similar. It can also be useful for
[15:33] similar. It can also be useful for people with lower VRAM. I am not paid to
[15:35] people with lower VRAM. I am not paid to
[15:35] people with lower VRAM. I am not paid to promote them, but if you run my
[15:37] promote them, but if you run my
[15:37] promote them, but if you run my workflows, I do get some extra credits.
[15:40] workflows, I do get some extra credits.
[15:40] workflows, I do get some extra credits. Just to be fair and transparent about
[15:42] Just to be fair and transparent about
[15:42] Just to be fair and transparent about that. And on the gems page, you will
[15:44] that. And on the gems page, you will
[15:44] that. And on the gems page, you will find more gems in the future for
[15:46] find more gems in the future for
[15:46] find more gems in the future for different models.
[15:49] That's all for today. A big thank you to
[15:51] That's all for today. A big thank you to
[15:51] That's all for today. A big thank you to all the legends, everyone who joined the
[15:53] all the legends, everyone who joined the
[15:53] all the legends, everyone who joined the channel membership, and everyone who
[15:55] channel membership, and everyone who
[15:55] channel membership, and everyone who donated to support the channel. I hope
[15:57] donated to support the channel. I hope
[15:57] donated to support the channel. I hope you enjoyed the video. If you did, leave
[16:00] you enjoyed the video. If you did, leave
[16:00] you enjoyed the video. If you did, leave a like and a comment to help with the
[16:01] a like and a comment to help with the
[16:01] a like and a comment to help with the YouTube algorithm. Thanks for watching
[16:04] YouTube algorithm. Thanks for watching
[16:04] YouTube algorithm. Thanks for watching and have a great day.
[16:06] and have a great day.
[16:06] and have a great day. >> [music]
[16:11] [music]
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-hf0iu676` — delete when done._
