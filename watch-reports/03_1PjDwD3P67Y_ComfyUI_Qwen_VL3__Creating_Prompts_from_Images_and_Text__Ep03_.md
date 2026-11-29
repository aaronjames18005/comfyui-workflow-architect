[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-lj0i4pnq
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=1PjDwD3P67Y
- **Title:** ComfyUI Qwen VL3: Creating Prompts from Images and Text (Ep03)
- **Uploader:** pixaroma
- **Duration:** 20:34 (1234.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1116 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] In this episode, we're turning images
[00:01] In this episode, we're turning images
[00:01] In this episode, we're turning images and text into smart prompts inside
[00:04] and text into smart prompts inside
[00:04] and text into smart prompts inside ComfyUI. I'll show you simple, practical
[00:07] ComfyUI. I'll show you simple, practical
[00:07] ComfyUI. I'll show you simple, practical examples, and we'll see how this works
[00:09] examples, and we'll see how this works
[00:09] examples, and we'll see how this works using QwenVL3. Are you ready for some
[00:11] using QwenVL3. Are you ready for some
[00:11] using QwenVL3. Are you ready for some bunny wisdom? This infographic breaks
[00:14] bunny wisdom? This infographic breaks
[00:14] bunny wisdom? This infographic breaks down how QwenVL3 works in ComfyUI. You
[00:18] down how QwenVL3 works in ComfyUI. You
[00:18] down how QwenVL3 works in ComfyUI. You start by giving it an image or multiple
[00:20] start by giving it an image or multiple
[00:20] start by giving it an image or multiple images, plus optional text instructions.
[00:23] images, plus optional text instructions.
[00:23] images, plus optional text instructions. QwenVL3 then understands what's in the
[00:25] QwenVL3 then understands what's in the
[00:25] QwenVL3 then understands what's in the image and follows your text to analyze
[00:27] image and follows your text to analyze
[00:28] image and follows your text to analyze it. Finally, you get useful text output,
[00:31] it. Finally, you get useful text output,
[00:31] it. Finally, you get useful text output, such as descriptions, prompts, or
[00:33] such as descriptions, prompts, or
[00:33] such as descriptions, prompts, or helpful explanations.
[00:35] helpful explanations.
[00:35] helpful explanations. I just want to make sure you have the
[00:36] I just want to make sure you have the
[00:36] I just want to make sure you have the latest version of the ComfyUI Easy
[00:38] latest version of the ComfyUI Easy
[00:38] latest version of the ComfyUI Easy Installer first, so you have access to
[00:41] Installer first, so you have access to
[00:41] Installer first, so you have access to the latest nodes. So, let's update the
[00:44] the latest nodes. So, let's update the
[00:44] the latest nodes. So, let's update the Easy Installer first using this bat
[00:46] Easy Installer first using this bat
[00:46] Easy Installer first using this bat file, which is quite fast. When you see
[00:48] file, which is quite fast. When you see
[00:48] file, which is quite fast. When you see press any key to exit, you can press
[00:51] press any key to exit, you can press
[00:51] press any key to exit, you can press enter or any key to close it. After
[00:54] enter or any key to close it. After
[00:54] enter or any key to close it. After that, I want you to update ComfyUI,
[00:57] that, I want you to update ComfyUI,
[00:57] that, I want you to update ComfyUI, including the nodes, since we have a
[00:59] including the nodes, since we have a
[00:59] including the nodes, since we have a custom node that I want to use in this
[01:00] custom node that I want to use in this
[01:00] custom node that I want to use in this episode.
[01:02] episode.
[01:02] episode. It gets installed automatically with the
[01:04] It gets installed automatically with the
[01:04] It gets installed automatically with the Easy Installer, and it will allow us to
[01:06] Easy Installer, and it will allow us to
[01:06] Easy Installer, and it will allow us to run the QwenVL large language models.
[01:09] run the QwenVL large language models.
[01:09] run the QwenVL large language models. Let me go to manager and then to custom
[01:11] Let me go to manager and then to custom
[01:11] Let me go to manager and then to custom nodes manager. If we search for QwenVL,
[01:14] nodes manager. If we search for QwenVL,
[01:14] nodes manager. If we search for QwenVL, you will see that this custom node is
[01:16] you will see that this custom node is
[01:16] you will see that this custom node is already installed. If you are using a
[01:18] already installed. If you are using a
[01:18] already installed. If you are using a different version of ComfyUI, you may
[01:20] different version of ComfyUI, you may
[01:21] different version of ComfyUI, you may need to install this node. In that case,
[01:23] need to install this node. In that case,
[01:23] need to install this node. In that case, you should see an install button instead
[01:25] you should see an install button instead
[01:25] you should see an install button instead of uninstall, just like I have for other
[01:28] of uninstall, just like I have for other
[01:28] of uninstall, just like I have for other nodes. This is the author of the node,
[01:30] nodes. This is the author of the node,
[01:30] nodes. This is the author of the node, and if we click on the node title, we
[01:32] and if we click on the node title, we
[01:32] and if we click on the node title, we can go directly to the GitHub page for
[01:34] can go directly to the GitHub page for
[01:34] can go directly to the GitHub page for that node. It is always a good idea to
[01:37] that node. It is always a good idea to
[01:37] that node. It is always a good idea to check for updates to see what new models
[01:39] check for updates to see what new models
[01:39] check for updates to see what new models are supported and what has been updated.
[01:42] are supported and what has been updated.
[01:42] are supported and what has been updated. So, now you have everything you need,
[01:44] So, now you have everything you need,
[01:44] So, now you have everything you need, because the Easy Installer makes things
[01:46] because the Easy Installer makes things
[01:46] because the Easy Installer makes things very simple. Let's get to practice now.
[01:49] very simple. Let's get to practice now.
[01:49] very simple. Let's get to practice now. Double click on the canvas and search
[01:51] Double click on the canvas and search
[01:51] Double click on the canvas and search for QwenVL. You have here a bunch of
[01:54] for QwenVL. You have here a bunch of
[01:54] for QwenVL. You have here a bunch of nodes that you can try, but today I will
[01:56] nodes that you can try, but today I will
[01:56] nodes that you can try, but today I will use only the first two nodes. So, this
[01:59] use only the first two nodes. So, this
[01:59] use only the first two nodes. So, this is the quant VL node, and we also have
[02:01] is the quant VL node, and we also have
[02:01] is the quant VL node, and we also have another node with GGUF version in the
[02:03] another node with GGUF version in the
[02:03] another node with GGUF version in the name.
[02:04] name.
[02:04] name. The main difference is that one loads
[02:05] The main difference is that one loads
[02:05] The main difference is that one loads normal safe tensors models, and the
[02:07] normal safe tensors models, and the
[02:07] normal safe tensors models, and the other one GGUF models.
[02:10] other one GGUF models.
[02:10] other one GGUF models. You can see that we can load quite a few
[02:11] You can see that we can load quite a few
[02:11] You can see that we can load quite a few models, but the bigger the number in
[02:13] models, but the bigger the number in
[02:13] models, but the bigger the number in front of the B, the smarter it is. At
[02:16] front of the B, the smarter it is. At
[02:16] front of the B, the smarter it is. At the same time, it is bigger in size and
[02:18] the same time, it is bigger in size and
[02:18] the same time, it is bigger in size and needs more VRAM. 2B means 2 billion
[02:22] needs more VRAM. 2B means 2 billion
[02:22] needs more VRAM. 2B means 2 billion parameters.
[02:23] parameters.
[02:23] parameters. A parameter is basically a learned value
[02:25] A parameter is basically a learned value
[02:26] A parameter is basically a learned value inside the model.
[02:27] inside the model.
[02:27] inside the model. You can think of parameters as the
[02:29] You can think of parameters as the
[02:29] You can think of parameters as the model's memory and learned knowledge.
[02:31] model's memory and learned knowledge.
[02:31] model's memory and learned knowledge. More parameters mean the model has more
[02:33] More parameters mean the model has more
[02:33] More parameters mean the model has more capacity to understand patterns and
[02:35] capacity to understand patterns and
[02:35] capacity to understand patterns and details.
[02:37] details.
[02:37] details. Fewer parameters mean the model is
[02:38] Fewer parameters mean the model is
[02:38] Fewer parameters mean the model is faster and lighter, but less detailed.
[02:41] faster and lighter, but less detailed.
[02:41] faster and lighter, but less detailed. So, when you see numbers like 4B, that
[02:44] So, when you see numbers like 4B, that
[02:44] So, when you see numbers like 4B, that means 4 billion parameters. That is
[02:47] means 4 billion parameters. That is
[02:47] means 4 billion parameters. That is essentially the size of the model's
[02:49] essentially the size of the model's
[02:49] essentially the size of the model's brain.
[02:50] brain.
[02:50] brain. You'll see two types of models here.
[02:52] You'll see two types of models here.
[02:52] You'll see two types of models here. Instruct and thinking.
[02:55] Instruct and thinking.
[02:55] Instruct and thinking. I'll use instruct today because it's
[02:56] I'll use instruct today because it's
[02:56] I'll use instruct today because it's great for generating clear prompts and
[02:58] great for generating clear prompts and
[02:58] great for generating clear prompts and descriptions, while thinking is better
[03:01] descriptions, while thinking is better
[03:01] descriptions, while thinking is better for slower, deeper reasoning, and more
[03:03] for slower, deeper reasoning, and more
[03:03] for slower, deeper reasoning, and more complex analysis.
[03:06] complex analysis.
[03:06] complex analysis. And for the GGUF, we have the same
[03:08] And for the GGUF, we have the same
[03:08] And for the GGUF, we have the same naming. The models are just in GGUF
[03:10] naming. The models are just in GGUF
[03:11] naming. The models are just in GGUF format, which is a quantized version,
[03:13] format, which is a quantized version,
[03:13] format, which is a quantized version, better for low VRAM and smaller size.
[03:16] better for low VRAM and smaller size.
[03:16] better for low VRAM and smaller size. I prefer to use GGUF for this, and you
[03:18] I prefer to use GGUF for this, and you
[03:18] I prefer to use GGUF for this, and you will see why in a few minutes.
[03:21] will see why in a few minutes.
[03:21] will see why in a few minutes. Let me delete the GGUF node and start
[03:23] Let me delete the GGUF node and start
[03:23] Let me delete the GGUF node and start with the first one.
[03:24] with the first one.
[03:24] with the first one. We can see it has a response output.
[03:27] We can see it has a response output.
[03:27] We can see it has a response output. This will be a text output, or a string
[03:30] This will be a text output, or a string
[03:30] This will be a text output, or a string as developers call it. If we drag a link
[03:32] as developers call it. If we drag a link
[03:32] as developers call it. If we drag a link from it and release, we can search for a
[03:34] from it and release, we can search for a
[03:34] from it and release, we can search for a node that matches that output. You can
[03:37] node that matches that output. You can
[03:37] node that matches that output. You can see it is now sorted and only shows
[03:39] see it is now sorted and only shows
[03:39] see it is now sorted and only shows string nodes that have a string input.
[03:41] string nodes that have a string input.
[03:41] string nodes that have a string input. Search for preview and select this
[03:43] Search for preview and select this
[03:43] Search for preview and select this preview as a text node. We can move it
[03:46] preview as a text node. We can move it
[03:46] preview as a text node. We can move it closer and make it larger.
[03:48] closer and make it larger.
[03:48] closer and make it larger. Now, let's look again at the model name.
[03:50] Now, let's look again at the model name.
[03:50] Now, let's look again at the model name. I will select the smaller one, the 2B
[03:53] I will select the smaller one, the 2B
[03:53] I will select the smaller one, the 2B version.
[03:54] version.
[03:54] version. For this node, we do not have to
[03:55] For this node, we do not have to
[03:55] For this node, we do not have to download the model manually because the
[03:57] download the model manually because the
[03:57] download the model manually because the node will download it automatically for
[03:59] node will download it automatically for
[03:59] node will download it automatically for us.
[04:00] us.
[04:00] us. Here you can add a custom formula and a
[04:02] Here you can add a custom formula and a
[04:02] Here you can add a custom formula and a prompt, but since it can only generate
[04:04] prompt, but since it can only generate
[04:04] prompt, but since it can only generate text, you have to say to give you a
[04:07] text, you have to say to give you a
[04:07] text, you have to say to give you a prompt. If you do not mention prompt, it
[04:09] prompt. If you do not mention prompt, it
[04:09] prompt. If you do not mention prompt, it thinks you want to generate an image and
[04:11] thinks you want to generate an image and
[04:11] thinks you want to generate an image and it will say it cannot do images. Now
[04:14] it will say it cannot do images. Now
[04:14] it will say it cannot do images. Now when I run this simple workflow, you
[04:16] when I run this simple workflow, you
[04:16] when I run this simple workflow, you will see it stays for a long time. That
[04:18] will see it stays for a long time. That
[04:18] will see it stays for a long time. That is because it first needs to download
[04:20] is because it first needs to download
[04:20] is because it first needs to download the model, then load it, and then
[04:22] the model, then load it, and then
[04:22] the model, then load it, and then generate with that model.
[04:24] generate with that model.
[04:24] generate with that model. The download only happens the first time
[04:26] The download only happens the first time
[04:26] The download only happens the first time you use it. You can see here it says
[04:28] you use it. You can see here it says
[04:28] you use it. You can see here it says fetching 10 files. In those 10 files,
[04:31] fetching 10 files. In those 10 files,
[04:31] fetching 10 files. In those 10 files, there is the model and some extra
[04:33] there is the model and some extra
[04:33] there is the model and some extra instructions that needs to be
[04:34] instructions that needs to be
[04:34] instructions that needs to be recognized. Once the download is
[04:37] recognized. Once the download is
[04:37] recognized. Once the download is finished and the model is loaded, you
[04:39] finished and the model is loaded, you
[04:39] finished and the model is loaded, you get a prompt similar to what you get
[04:41] get a prompt similar to what you get
[04:41] get a prompt similar to what you get with ChatGPT or Gemini.
[04:43] with ChatGPT or Gemini.
[04:43] with ChatGPT or Gemini. If I run it again, you can see that now
[04:46] If I run it again, you can see that now
[04:46] If I run it again, you can see that now the model is already downloaded and
[04:47] the model is already downloaded and
[04:48] the model is already downloaded and loaded. And it takes around 6 seconds to
[04:50] loaded. And it takes around 6 seconds to
[04:50] loaded. And it takes around 6 seconds to generate a prompt. In the result, we got
[04:53] generate a prompt. In the result, we got
[04:53] generate a prompt. In the result, we got more than just the prompt. We also got
[04:55] more than just the prompt. We also got
[04:55] more than just the prompt. We also got some extra text. So, let's say only give
[04:58] some extra text. So, let's say only give
[04:58] some extra text. So, let's say only give me the prompt and now you can see the
[05:00] me the prompt and now you can see the
[05:00] me the prompt and now you can see the result is only the prompt.
[05:03] result is only the prompt.
[05:03] result is only the prompt. So, now we know that depending on the
[05:05] So, now we know that depending on the
[05:05] So, now we know that depending on the model, the bigger it is, the smarter it
[05:07] model, the bigger it is, the smarter it
[05:07] model, the bigger it is, the smarter it is, but also slower.
[05:10] is, but also slower.
[05:10] is, but also slower. Then we have quantization, which depends
[05:13] Then we have quantization, which depends
[05:13] Then we have quantization, which depends on the video card. By default, it is set
[05:16] on the video card. By default, it is set
[05:16] on the video card. By default, it is set to max.
[05:17] to max.
[05:18] to max. Attention mode I usually leave on auto.
[05:20] Attention mode I usually leave on auto.
[05:20] Attention mode I usually leave on auto. Here we also have different formula
[05:22] Here we also have different formula
[05:22] Here we also have different formula presets. If I remove what is here, it
[05:25] presets. If I remove what is here, it
[05:25] presets. If I remove what is here, it will use that detailed description
[05:26] will use that detailed description
[05:27] will use that detailed description preset. For example, let's search for a
[05:29] preset. For example, let's search for a
[05:29] preset. For example, let's search for a load image node and connect it to the
[05:31] load image node and connect it to the
[05:31] load image node and connect it to the image input here.
[05:33] image input here.
[05:33] image input here. Then you can use this right arrow to
[05:35] Then you can use this right arrow to
[05:35] Then you can use this right arrow to navigate through your images.
[05:37] navigate through your images.
[05:37] navigate through your images. If you have the easy installer, you
[05:39] If you have the easy installer, you
[05:39] If you have the easy installer, you should have this bunny image. If not,
[05:41] should have this bunny image. If not,
[05:41] should have this bunny image. If not, just take a screenshot of it. Then we
[05:43] just take a screenshot of it. Then we
[05:43] just take a screenshot of it. Then we can select different templates from
[05:45] can select different templates from
[05:45] can select different templates from here.
[05:46] here.
[05:46] here. For example,
[05:47] For example,
[05:47] For example, if I select tags, I will get a list of
[05:49] if I select tags, I will get a list of
[05:50] if I select tags, I will get a list of tags.
[05:51] tags.
[05:51] tags. For me, this node was kind of slow with
[05:53] For me, this node was kind of slow with
[05:53] For me, this node was kind of slow with this 2B model, which is the smallest.
[05:56] this 2B model, which is the smallest.
[05:56] this 2B model, which is the smallest. So, I decided to give the GGUF node a
[05:58] So, I decided to give the GGUF node a
[05:58] So, I decided to give the GGUF node a try.
[05:59] try.
[05:59] try. This lets us load GGUF models that can
[06:01] This lets us load GGUF models that can
[06:01] This lets us load GGUF models that can be smarter and smaller in size, so they
[06:03] be smarter and smaller in size, so they
[06:03] be smarter and smaller in size, so they fit better in memory. Let me redo the
[06:05] fit better in memory. Let me redo the
[06:05] fit better in memory. Let me redo the connections here.
[06:07] connections here.
[06:07] connections here. Now, if we look at the models for 4B,
[06:09] Now, if we look at the models for 4B,
[06:09] Now, if we look at the models for 4B, the F16 is the biggest, the Q8 is a
[06:12] the F16 is the biggest, the Q8 is a
[06:12] the F16 is the biggest, the Q8 is a medium-size, and the Q4 is the smaller
[06:15] medium-size, and the Q4 is the smaller
[06:15] medium-size, and the Q4 is the smaller size. Let's try the small size first. If
[06:19] size. Let's try the small size first. If
[06:19] size. Let's try the small size first. If we look in the console, we can see that
[06:21] we look in the console, we can see that
[06:21] we look in the console, we can see that it is downloading that model as well.
[06:23] it is downloading that model as well.
[06:23] it is downloading that model as well. We can also see where it is downloading
[06:25] We can also see where it is downloading
[06:25] We can also see where it is downloading it. It says it is in the ComfyUI models
[06:28] it. It says it is in the ComfyUI models
[06:28] it. It says it is in the ComfyUI models folder inside the LLM folder.
[06:31] folder inside the LLM folder.
[06:31] folder inside the LLM folder. Once that model is downloaded and
[06:33] Once that model is downloaded and
[06:33] Once that model is downloaded and loaded, we get our prompt. Let's check
[06:35] loaded, we get our prompt. Let's check
[06:35] loaded, we get our prompt. Let's check the downloaded models so we can
[06:37] the downloaded models so we can
[06:37] the downloaded models so we can understand this better.
[06:39] understand this better.
[06:39] understand this better. In the models folder, we have this LLM
[06:41] In the models folder, we have this LLM
[06:41] In the models folder, we have this LLM folder.
[06:42] folder.
[06:43] folder. Inside, we have a folder that
[06:44] Inside, we have a folder that
[06:44] Inside, we have a folder that corresponds to the first node we used,
[06:47] corresponds to the first node we used,
[06:47] corresponds to the first node we used, the one with 2B in the name.
[06:49] the one with 2B in the name.
[06:49] the one with 2B in the name. You can see that among the other files
[06:51] You can see that among the other files
[06:51] You can see that among the other files it needs to run, it has this safe
[06:53] it needs to run, it has this safe
[06:53] it needs to run, it has this safe tensors model that is over 4 GB in size.
[06:57] tensors model that is over 4 GB in size.
[06:57] tensors model that is over 4 GB in size. If we now look at the GGUF model
[06:58] If we now look at the GGUF model
[06:58] If we now look at the GGUF model instead, we can see the 4B version.
[07:02] instead, we can see the 4B version.
[07:02] instead, we can see the 4B version. It has more parameters, but it is just a
[07:04] It has more parameters, but it is just a
[07:04] It has more parameters, but it is just a little over 2 GB in size.
[07:07] little over 2 GB in size.
[07:07] little over 2 GB in size. So, it is smarter and smaller than the
[07:09] So, it is smarter and smaller than the
[07:09] So, it is smarter and smaller than the normal model, and it loads faster.
[07:12] normal model, and it loads faster.
[07:12] normal model, and it loads faster. Since my video card supports it, I like
[07:14] Since my video card supports it, I like
[07:14] Since my video card supports it, I like to use the medium-size Q8 version. When
[07:17] to use the medium-size Q8 version. When
[07:17] to use the medium-size Q8 version. When I run it, it will download that model as
[07:19] I run it, it will download that model as
[07:19] I run it, it will download that model as well in the same folder.
[07:23] You can see this one is over 4 GB in
[07:25] You can see this one is over 4 GB in
[07:25] You can see this one is over 4 GB in size.
[07:26] size.
[07:26] size. For my tests, this one gave me better
[07:28] For my tests, this one gave me better
[07:28] For my tests, this one gave me better results compared to the Q4 version, but
[07:31] results compared to the Q4 version, but
[07:31] results compared to the Q4 version, but it is a little slower.
[07:33] it is a little slower.
[07:33] it is a little slower. As you can see, it depends on your
[07:35] As you can see, it depends on your
[07:35] As you can see, it depends on your computer and your video card.
[07:38] computer and your video card.
[07:38] computer and your video card. Always try different models and see
[07:39] Always try different models and see
[07:39] Always try different models and see which one runs at an acceptable speed on
[07:41] which one runs at an acceptable speed on
[07:42] which one runs at an acceptable speed on your system, then stick with that one.
[07:44] your system, then stick with that one.
[07:44] your system, then stick with that one. For max tokens, you decide how long you
[07:47] For max tokens, you decide how long you
[07:47] For max tokens, you decide how long you expect the answer to be. If you want a
[07:49] expect the answer to be. If you want a
[07:49] expect the answer to be. If you want a long answer and your tokens are set too
[07:51] long answer and your tokens are set too
[07:51] long answer and your tokens are set too low, the answer might get cut off. You
[07:54] low, the answer might get cut off. You
[07:54] low, the answer might get cut off. You can see that the bigger the number of
[07:55] can see that the bigger the number of
[07:56] can see that the bigger the number of tokens, the longer the answer you get,
[07:58] tokens, the longer the answer you get,
[07:58] tokens, the longer the answer you get, but it is also a bit slower.
[08:01] but it is also a bit slower.
[08:01] but it is also a bit slower. You can see how the time increased when
[08:02] You can see how the time increased when
[08:02] You can see how the time increased when I increased the tokens. Even then, it is
[08:05] I increased the tokens. Even then, it is
[08:05] I increased the tokens. Even then, it is still about three times faster than the
[08:07] still about three times faster than the
[08:07] still about three times faster than the previous safe tensors model we tried.
[08:10] previous safe tensors model we tried.
[08:10] previous safe tensors model we tried. That is why in this case, GG UF was
[08:13] That is why in this case, GG UF was
[08:13] That is why in this case, GG UF was faster for me, and that is the one I
[08:15] faster for me, and that is the one I
[08:15] faster for me, and that is the one I use.
[08:16] use.
[08:16] use. So, for the tags preset, we get tags
[08:19] So, for the tags preset, we get tags
[08:19] So, for the tags preset, we get tags that can be used for all kinds of
[08:20] that can be used for all kinds of
[08:20] that can be used for all kinds of things. Maybe you need them for Laura
[08:22] things. Maybe you need them for Laura
[08:22] things. Maybe you need them for Laura training, or you have a product and you
[08:24] training, or you have a product and you
[08:24] training, or you have a product and you need keywords for Etsy or something
[08:26] need keywords for Etsy or something
[08:26] need keywords for Etsy or something similar.
[08:27] similar.
[08:27] similar. Then we have simple description for when
[08:29] Then we have simple description for when
[08:29] Then we have simple description for when you want something short. But with all
[08:31] you want something short. But with all
[08:31] you want something short. But with all these new AI models, it usually works
[08:34] these new AI models, it usually works
[08:34] these new AI models, it usually works better with long prompts.
[08:36] better with long prompts.
[08:36] better with long prompts. That is why most of the time I use
[08:37] That is why most of the time I use
[08:37] That is why most of the time I use detailed description, or I add my own
[08:40] detailed description, or I add my own
[08:40] detailed description, or I add my own custom formula to generate what I need.
[08:42] custom formula to generate what I need.
[08:42] custom formula to generate what I need. Ultra detailed description is also good
[08:44] Ultra detailed description is also good
[08:44] Ultra detailed description is also good when you want something very specific,
[08:46] when you want something very specific,
[08:46] when you want something very specific, but it depends on the model.
[08:48] but it depends on the model.
[08:48] but it depends on the model. Some AI models can get lost if there's
[08:50] Some AI models can get lost if there's
[08:50] Some AI models can get lost if there's too much information and only take into
[08:53] too much information and only take into
[08:53] too much information and only take into account the first part of the prompt.
[08:55] account the first part of the prompt.
[08:55] account the first part of the prompt. Cinematic description is for when you
[08:56] Cinematic description is for when you
[08:56] Cinematic description is for when you want a more cinematic look.
[08:59] want a more cinematic look.
[08:59] want a more cinematic look. Detailed analysis makes the model
[09:00] Detailed analysis makes the model
[09:00] Detailed analysis makes the model describe the image in a structured,
[09:03] describe the image in a structured,
[09:03] describe the image in a structured, in-depth way, breaking it down into
[09:05] in-depth way, breaking it down into
[09:05] in-depth way, breaking it down into subject, environment, lighting,
[09:08] subject, environment, lighting,
[09:08] subject, environment, lighting, composition,
[09:09] composition,
[09:09] composition, and visual details instead of just a
[09:11] and visual details instead of just a
[09:11] and visual details instead of just a short caption.
[09:12] short caption.
[09:12] short caption. Video summary is like a description of a
[09:14] Video summary is like a description of a
[09:14] Video summary is like a description of a video.
[09:15] video.
[09:15] video. We can add a load video node, like this
[09:18] We can add a load video node, like this
[09:18] We can add a load video node, like this one from Video Helper Suite. Let me
[09:20] one from Video Helper Suite. Let me
[09:20] one from Video Helper Suite. Let me remove the load image node and move this
[09:22] remove the load image node and move this
[09:23] remove the load image node and move this one closer.
[09:24] one closer.
[09:24] one closer. Now we can connect it to the video
[09:25] Now we can connect it to the video
[09:25] Now we can connect it to the video input.
[09:27] input.
[09:27] input. You can upload a video here, select a
[09:29] You can upload a video here, select a
[09:29] You can upload a video here, select a video, and when we run it, we get a text
[09:32] video, and when we run it, we get a text
[09:32] video, and when we run it, we get a text describing what is happening in that
[09:34] describing what is happening in that
[09:34] describing what is happening in that video.
[09:35] video.
[09:35] video. I am not sure if it can interpret the
[09:37] I am not sure if it can interpret the
[09:37] I am not sure if it can interpret the audio or only the visual part since we
[09:40] audio or only the visual part since we
[09:40] audio or only the visual part since we have that image output there.
[09:43] have that image output there.
[09:43] have that image output there. Let me remove that and add the load
[09:44] Let me remove that and add the load
[09:44] Let me remove that and add the load image node again and check what else we
[09:47] image node again and check what else we
[09:47] image node again and check what else we can try.
[09:48] can try.
[09:49] can try. Short story creates a story based on the
[09:51] Short story creates a story based on the
[09:51] Short story creates a story based on the image.
[09:52] image.
[09:52] image. This can be useful if you create social
[09:54] This can be useful if you create social
[09:54] This can be useful if you create social media posts and want a story to go with
[09:56] media posts and want a story to go with
[09:56] media posts and want a story to go with the image or if you do educational
[09:59] the image or if you do educational
[09:59] the image or if you do educational content for kids and want a small story
[10:01] content for kids and want a small story
[10:01] content for kids and want a small story to help them remember the subject
[10:03] to help them remember the subject
[10:03] to help them remember the subject better.
[10:04] better.
[10:04] better. So, play with these options and see what
[10:05] So, play with these options and see what
[10:05] So, play with these options and see what fits your needs. Like I said, I mostly
[10:08] fits your needs. Like I said, I mostly
[10:08] fits your needs. Like I said, I mostly use detailed description or a custom
[10:10] use detailed description or a custom
[10:10] use detailed description or a custom formula made with chat GPT.
[10:13] formula made with chat GPT.
[10:13] formula made with chat GPT. Here are some examples of custom
[10:15] Here are some examples of custom
[10:15] Here are some examples of custom formulas. For example, I can ask it to
[10:17] formulas. For example, I can ask it to
[10:17] formulas. For example, I can ask it to write a short poem inspired by the
[10:19] write a short poem inspired by the
[10:19] write a short poem inspired by the rabbit in the image so it captures its
[10:21] rabbit in the image so it captures its
[10:21] rabbit in the image so it captures its personality. The result is a poem
[10:24] personality. The result is a poem
[10:24] personality. The result is a poem exactly like we asked.
[10:26] exactly like we asked.
[10:26] exactly like we asked. Now, let's combine these nodes with an
[10:28] Now, let's combine these nodes with an
[10:28] Now, let's combine these nodes with an image generation workflow. We already
[10:30] image generation workflow. We already
[10:30] image generation workflow. We already have a few workflows from episode 1 like
[10:33] have a few workflows from episode 1 like
[10:33] have a few workflows from episode 1 like the Z image workflow or even some
[10:35] the Z image workflow or even some
[10:35] the Z image workflow or even some Nanchaku ones from episode 2.
[10:37] Nanchaku ones from episode 2.
[10:37] Nanchaku ones from episode 2. As you will see, this works with any
[10:39] As you will see, this works with any
[10:39] As you will see, this works with any image workflow.
[10:41] image workflow.
[10:41] image workflow. Let's say I open this 5A workflow for Z
[10:43] Let's say I open this 5A workflow for Z
[10:43] Let's say I open this 5A workflow for Z image turbo. Normally, we add our
[10:46] image turbo. Normally, we add our
[10:46] image turbo. Normally, we add our prompts in this text encoder node,
[10:48] prompts in this text encoder node,
[10:48] prompts in this text encoder node, right? We could just copy the prompt
[10:50] right? We could just copy the prompt
[10:50] right? We could just copy the prompt from the previous workflow and paste it
[10:52] from the previous workflow and paste it
[10:52] from the previous workflow and paste it here, but there must be a quicker way to
[10:54] here, but there must be a quicker way to
[10:54] here, but there must be a quicker way to do that. So, let's double click on the
[10:56] do that. So, let's double click on the
[10:56] do that. So, let's double click on the canvas and add the node, the GGUF one,
[10:59] canvas and add the node, the GGUF one,
[11:00] canvas and add the node, the GGUF one, since it is faster for me.
[11:02] since it is faster for me.
[11:02] since it is faster for me. Drag a link from it and add the preview
[11:04] Drag a link from it and add the preview
[11:04] Drag a link from it and add the preview as text node so we can see what prompt
[11:06] as text node so we can see what prompt
[11:06] as text node so we can see what prompt we get before we connect it to the Z
[11:08] we get before we connect it to the Z
[11:08] we get before we connect it to the Z image workflow. Then, I want to connect
[11:11] image workflow. Then, I want to connect
[11:11] image workflow. Then, I want to connect that text response to the text encoder.
[11:13] that text response to the text encoder.
[11:13] that text response to the text encoder. You can see it has a small dot in the
[11:15] You can see it has a small dot in the
[11:15] You can see it has a small dot in the top left corner of that text field. Now,
[11:18] top left corner of that text field. Now,
[11:18] top left corner of that text field. Now, that text field is disabled because it
[11:19] that text field is disabled because it
[11:19] that text field is disabled because it takes the information directly from our
[11:21] takes the information directly from our
[11:21] takes the information directly from our node.
[11:22] node.
[11:22] node. Let's quickly write a prompt for a bunny
[11:24] Let's quickly write a prompt for a bunny
[11:24] Let's quickly write a prompt for a bunny walking in the forest.
[11:26] walking in the forest.
[11:26] walking in the forest. I was not sure why it took so long since
[11:28] I was not sure why it took so long since
[11:28] I was not sure why it took so long since I used it before and then I noticed that
[11:31] I used it before and then I noticed that
[11:31] I used it before and then I noticed that by default it was using the F16 model,
[11:33] by default it was using the F16 model,
[11:33] by default it was using the F16 model, the big one. So, I will change it to the
[11:36] the big one. So, I will change it to the
[11:36] the big one. So, I will change it to the Q8 version that I already have
[11:37] Q8 version that I already have
[11:37] Q8 version that I already have downloaded since it is smaller.
[11:40] downloaded since it is smaller.
[11:40] downloaded since it is smaller. Now, I will run the workflow again. So,
[11:43] Now, I will run the workflow again. So,
[11:44] Now, I will run the workflow again. So, we got this prompt for the bunny, and
[11:46] we got this prompt for the bunny, and
[11:46] we got this prompt for the bunny, and that prompt goes into the text encoder.
[11:48] that prompt goes into the text encoder.
[11:48] that prompt goes into the text encoder. Then the generation starts, just like we
[11:50] Then the generation starts, just like we
[11:50] Then the generation starts, just like we saw in episode 1.
[11:52] saw in episode 1.
[11:52] saw in episode 1. And we get this bunny, which is a
[11:54] And we get this bunny, which is a
[11:54] And we get this bunny, which is a realistic one. But I want a cartoon
[11:56] realistic one. But I want a cartoon
[11:56] realistic one. But I want a cartoon style. So, let me adjust the prompt to
[11:59] style. So, let me adjust the prompt to
[11:59] style. So, let me adjust the prompt to say a cute cartoon bunny and try again.
[12:01] say a cute cartoon bunny and try again.
[12:01] say a cute cartoon bunny and try again. Now it looks much closer to what I had
[12:03] Now it looks much closer to what I had
[12:03] Now it looks much closer to what I had in mind. Let's say I want a white bunny
[12:06] in mind. Let's say I want a white bunny
[12:06] in mind. Let's say I want a white bunny and a longer prompt. Now you can see the
[12:09] and a longer prompt. Now you can see the
[12:09] and a longer prompt. Now you can see the prompt is longer, and we get the bunny
[12:11] prompt is longer, and we get the bunny
[12:11] prompt is longer, and we get the bunny result here. Let me remove that custom
[12:13] result here. Let me remove that custom
[12:13] result here. Let me remove that custom prompt and instead use the detailed
[12:15] prompt and instead use the detailed
[12:15] prompt and instead use the detailed description preset. I will also add the
[12:18] description preset. I will also add the
[12:18] description preset. I will also add the load image node so we can generate a
[12:20] load image node so we can generate a
[12:20] load image node so we can generate a prompt from an image. We connect that to
[12:22] prompt from an image. We connect that to
[12:22] prompt from an image. We connect that to the image input. Now, when I generate, I
[12:25] the image input. Now, when I generate, I
[12:25] the image input. Now, when I generate, I get a long description, and the result
[12:28] get a long description, and the result
[12:28] get a long description, and the result should be similar if the description is
[12:30] should be similar if the description is
[12:30] should be similar if the description is accurate to the uploaded image. Just to
[12:32] accurate to the uploaded image. Just to
[12:32] accurate to the uploaded image. Just to be clear, this is not an image to image
[12:35] be clear, this is not an image to image
[12:35] be clear, this is not an image to image workflow. It does not take the image and
[12:37] workflow. It does not take the image and
[12:37] workflow. It does not take the image and modify it. It reads the image, generates
[12:40] modify it. It reads the image, generates
[12:40] modify it. It reads the image, generates text from it, and based on that text, it
[12:43] text from it, and based on that text, it
[12:43] text from it, and based on that text, it creates something new. A different seed
[12:45] creates something new. A different seed
[12:45] creates something new. A different seed will give you different results. Let's
[12:47] will give you different results. Let's
[12:47] will give you different results. Let's try another custom prompt. I want to
[12:50] try another custom prompt. I want to
[12:50] try another custom prompt. I want to analyze the image and rewrite it as a
[12:52] analyze the image and rewrite it as a
[12:52] analyze the image and rewrite it as a long image prompt. I want to keep the
[12:54] long image prompt. I want to keep the
[12:54] long image prompt. I want to keep the pose and style, but replace the rabbit
[12:57] pose and style, but replace the rabbit
[12:57] pose and style, but replace the rabbit with a panda. Now, when I generate, I
[13:00] with a panda. Now, when I generate, I
[13:00] with a panda. Now, when I generate, I get this long prompt. But let's see if
[13:02] get this long prompt. But let's see if
[13:02] get this long prompt. But let's see if we actually get a panda. The result is
[13:05] we actually get a panda. The result is
[13:05] we actually get a panda. The result is better than I expected. What do you
[13:07] better than I expected. What do you
[13:07] better than I expected. What do you think? It is quite cool, right? For a
[13:10] think? It is quite cool, right? For a
[13:10] think? It is quite cool, right? For a text-to-image workflow, this works
[13:12] text-to-image workflow, this works
[13:12] text-to-image workflow, this works really well. For more control, we would
[13:14] really well. For more control, we would
[13:14] really well. For more control, we would need an edit model, which will probably
[13:16] need an edit model, which will probably
[13:16] need an edit model, which will probably be released soon for Z image as well.
[13:19] be released soon for Z image as well.
[13:19] be released soon for Z image as well. Now, let's replace the panda with a cat.
[13:22] Now, let's replace the panda with a cat.
[13:22] Now, let's replace the panda with a cat. And now we get a cute cat. Here I added
[13:24] And now we get a cute cat. Here I added
[13:24] And now we get a cute cat. Here I added a longer formula to change the art style
[13:26] a longer formula to change the art style
[13:26] a longer formula to change the art style of the image to a watercolor painting.
[13:29] of the image to a watercolor painting.
[13:29] of the image to a watercolor painting. Let's see if it works.
[13:31] Let's see if it works.
[13:31] Let's see if it works. The result is not bad.
[13:33] The result is not bad.
[13:33] The result is not bad. I wonder what else we can try.
[13:35] I wonder what else we can try.
[13:35] I wonder what else we can try. Let's see if we can create an item in
[13:36] Let's see if we can create an item in
[13:36] Let's see if we can create an item in the same art style, like borrowing the
[13:38] the same art style, like borrowing the
[13:39] the same art style, like borrowing the art style from the image and creating a
[13:40] art style from the image and creating a
[13:40] art style from the image and creating a car in that style.
[13:43] car in that style.
[13:43] car in that style. I am not sure if this result represents
[13:45] I am not sure if this result represents
[13:45] I am not sure if this result represents the style accurately. So, let me try a
[13:47] the style accurately. So, let me try a
[13:47] the style accurately. So, let me try a different seed to see if we can get
[13:49] different seed to see if we can get
[13:49] different seed to see if we can get something better. This one is much
[13:51] something better. This one is much
[13:51] something better. This one is much better.
[13:52] better.
[13:52] better. Different seeds can give you different
[13:54] Different seeds can give you different
[13:54] Different seeds can give you different results because the prompt changes
[13:55] results because the prompt changes
[13:55] results because the prompt changes slightly each time.
[13:57] slightly each time.
[13:57] slightly each time. Let's try again. This one does not work.
[13:59] Let's try again. This one does not work.
[13:59] Let's try again. This one does not work. It is too different. Let's see what else
[14:01] It is too different. Let's see what else
[14:01] It is too different. Let's see what else we can adjust in the prompt to get more
[14:03] we can adjust in the prompt to get more
[14:03] we can adjust in the prompt to get more consistent results. Let's force it to
[14:06] consistent results. Let's force it to
[14:06] consistent results. Let's force it to always be a cute cartoon car, so we
[14:08] always be a cute cartoon car, so we
[14:08] always be a cute cartoon car, so we guide the generation better.
[14:10] guide the generation better.
[14:10] guide the generation better. This one is really cute.
[14:12] This one is really cute.
[14:12] This one is really cute. I like it.
[14:13] I like it.
[14:13] I like it. Let's try again with a different seed.
[14:16] Let's try again with a different seed.
[14:16] Let's try again with a different seed. Okay, that one is funny. I am having fun
[14:19] Okay, that one is funny. I am having fun
[14:19] Okay, that one is funny. I am having fun with these prompts based on the bunny
[14:20] with these prompts based on the bunny
[14:21] with these prompts based on the bunny image.
[14:22] image.
[14:22] image. Let's see if we can make something more
[14:23] Let's see if we can make something more
[14:23] Let's see if we can make something more sci-fi, maybe a device.
[14:26] sci-fi, maybe a device.
[14:26] sci-fi, maybe a device. We get this result, which is kind of
[14:27] We get this result, which is kind of
[14:27] We get this result, which is kind of simple.
[14:28] simple.
[14:29] simple. Let's try a different seed. Yeah, this
[14:31] Let's try a different seed. Yeah, this
[14:31] Let's try a different seed. Yeah, this one is more cute. That works better.
[14:34] one is more cute. That works better.
[14:34] one is more cute. That works better. Let's load another image, maybe this
[14:36] Let's load another image, maybe this
[14:36] Let's load another image, maybe this photo of a dog.
[14:38] photo of a dog.
[14:38] photo of a dog. What I want to do now is add another
[14:40] What I want to do now is add another
[14:40] What I want to do now is add another image, so I will duplicate the load
[14:43] image, so I will duplicate the load
[14:43] image, so I will duplicate the load image node and use a cat image for this
[14:45] image node and use a cat image for this
[14:45] image node and use a cat image for this one.
[14:46] one.
[14:46] one. You can see that if I try to connect the
[14:48] You can see that if I try to connect the
[14:48] You can see that if I try to connect the cat image directly, it will disconnect
[14:50] cat image directly, it will disconnect
[14:50] cat image directly, it will disconnect the dog. So, how do we add two or more
[14:53] the dog. So, how do we add two or more
[14:53] the dog. So, how do we add two or more images there? There is a way.
[14:55] images there? There is a way.
[14:55] images there? There is a way. Let's search for a node called batch
[14:57] Let's search for a node called batch
[14:57] Let's search for a node called batch images. Now I can connect the dog image
[15:00] images. Now I can connect the dog image
[15:00] images. Now I can connect the dog image to image zero and the cat image to image
[15:03] to image zero and the cat image to image
[15:03] to image zero and the cat image to image one and so on. You can add multiple
[15:05] one and so on. You can add multiple
[15:05] one and so on. You can add multiple images like this.
[15:07] images like this.
[15:07] images like this. Then we connect the image output to our
[15:09] Then we connect the image output to our
[15:09] Then we connect the image output to our smart node.
[15:10] smart node.
[15:10] smart node. Let's try a different prompt and see if
[15:12] Let's try a different prompt and see if
[15:12] Let's try a different prompt and see if we can combine the images somehow.
[15:15] we can combine the images somehow.
[15:15] we can combine the images somehow. First, I ask it to analyze the images
[15:17] First, I ask it to analyze the images
[15:17] First, I ask it to analyze the images and identify and describe each animal.
[15:20] and identify and describe each animal.
[15:20] and identify and describe each animal. Then I ask it to rewrite that as a long
[15:22] Then I ask it to rewrite that as a long
[15:23] Then I ask it to rewrite that as a long prompt with both the cat and the dog
[15:25] prompt with both the cat and the dog
[15:25] prompt with both the cat and the dog together in the same scene. Let's see if
[15:27] together in the same scene. Let's see if
[15:27] together in the same scene. Let's see if it works.
[15:28] it works.
[15:28] it works. Obviously, the dog and the cat are not
[15:31] Obviously, the dog and the cat are not
[15:31] Obviously, the dog and the cat are not identical, but the dog is quite similar.
[15:34] identical, but the dog is quite similar.
[15:34] identical, but the dog is quite similar. Many times we have an idea in our head
[15:36] Many times we have an idea in our head
[15:36] Many times we have an idea in our head and we do not know how to explain it to
[15:38] and we do not know how to explain it to
[15:38] and we do not know how to explain it to get a good prompt. In cases like that,
[15:41] get a good prompt. In cases like that,
[15:41] get a good prompt. In cases like that, we can use images to generate more
[15:43] we can use images to generate more
[15:43] we can use images to generate more accurate prompts.
[15:44] accurate prompts.
[15:44] accurate prompts. Maybe I add another rule here, like the
[15:47] Maybe I add another rule here, like the
[15:47] Maybe I add another rule here, like the cat and dog should have a pink hat.
[15:49] cat and dog should have a pink hat.
[15:49] cat and dog should have a pink hat. Let's see if this works. And it looks
[15:52] Let's see if this works. And it looks
[15:52] Let's see if this works. And it looks like it does.
[15:53] like it does.
[15:53] like it does. So, we can get similar characters and
[15:55] So, we can get similar characters and
[15:55] So, we can get similar characters and mood from images, which is useful when
[15:57] mood from images, which is useful when
[15:57] mood from images, which is useful when you do not know how to name a style or a
[15:59] you do not know how to name a style or a
[15:59] you do not know how to name a style or a subject. Now, let's change the cat to
[16:02] subject. Now, let's change the cat to
[16:02] subject. Now, let's change the cat to something else, like a bunny. What I
[16:04] something else, like a bunny. What I
[16:04] something else, like a bunny. What I want to do with this long prompt is make
[16:06] want to do with this long prompt is make
[16:06] want to do with this long prompt is make the dog have the outfit of the bunny
[16:08] the dog have the outfit of the bunny
[16:08] the dog have the outfit of the bunny adapted for the dog with a hat, boots,
[16:11] adapted for the dog with a hat, boots,
[16:12] adapted for the dog with a hat, boots, and so on.
[16:13] and so on.
[16:13] and so on. We get this result for the first seed.
[16:15] We get this result for the first seed.
[16:15] We get this result for the first seed. Let's try a few more seeds and see what
[16:16] Let's try a few more seeds and see what
[16:16] Let's try a few more seeds and see what we get. It looks pretty nice and fun to
[16:19] we get. It looks pretty nice and fun to
[16:19] we get. It looks pretty nice and fun to play with, right?
[16:20] play with, right?
[16:20] play with, right? To recap really quickly, try different
[16:22] To recap really quickly, try different
[16:22] To recap really quickly, try different models and see what works best. If the
[16:25] models and see what works best. If the
[16:25] models and see what works best. If the model is too big and you combine it with
[16:27] model is too big and you combine it with
[16:27] model is too big and you combine it with a heavy image generation model,
[16:29] a heavy image generation model,
[16:29] a heavy image generation model, everything might not fit in VRAM and it
[16:31] everything might not fit in VRAM and it
[16:31] everything might not fit in VRAM and it will slow everything down. In that case,
[16:34] will slow everything down. In that case,
[16:34] will slow everything down. In that case, you can try a smaller image generation
[16:36] you can try a smaller image generation
[16:36] you can try a smaller image generation model combined with a smaller LLM model,
[16:39] model combined with a smaller LLM model,
[16:39] model combined with a smaller LLM model, so it fits better in memory. It happened
[16:41] so it fits better in memory. It happened
[16:41] so it fits better in memory. It happened a few times that everything went slow,
[16:43] a few times that everything went slow,
[16:43] a few times that everything went slow, even workflows that used to be fast. A
[16:46] even workflows that used to be fast. A
[16:46] even workflows that used to be fast. A ComfyUI restart fixed that for me.
[16:49] ComfyUI restart fixed that for me.
[16:49] ComfyUI restart fixed that for me. Try different presets or your own custom
[16:51] Try different presets or your own custom
[16:51] Try different presets or your own custom prompts. Adjust the max tokens if
[16:53] prompts. Adjust the max tokens if
[16:53] prompts. Adjust the max tokens if needed. You can also use a fixed seed if
[16:56] needed. You can also use a fixed seed if
[16:56] needed. You can also use a fixed seed if you want.
[16:57] you want.
[16:57] you want. That way it generates only once and then
[17:00] That way it generates only once and then
[17:00] That way it generates only once and then you can get multiple images from the
[17:01] you can get multiple images from the
[17:01] you can get multiple images from the same prompt.
[17:04] same prompt.
[17:04] same prompt. Let's try one more thing before we end
[17:05] Let's try one more thing before we end
[17:06] Let's try one more thing before we end this episode. Let's say I open a
[17:08] this episode. Let's say I open a
[17:08] this episode. Let's say I open a different workflow that I know is
[17:09] different workflow that I know is
[17:09] different workflow that I know is usually slower on my computer than Z
[17:11] usually slower on my computer than Z
[17:11] usually slower on my computer than Z image. Then I quickly add a load image
[17:14] image. Then I quickly add a load image
[17:14] image. Then I quickly add a load image node,
[17:15] node,
[17:15] node, the Kwen node,
[17:17] the Kwen node,
[17:17] the Kwen node, and let's say I use the Q8 version.
[17:19] and let's say I use the Q8 version.
[17:19] and let's say I use the Q8 version. After that, I connect it to the text
[17:21] After that, I connect it to the text
[17:21] After that, I connect it to the text encoder and also add a preview as text
[17:24] encoder and also add a preview as text
[17:24] encoder and also add a preview as text node, so we can see the prompt result.
[17:26] node, so we can see the prompt result.
[17:26] node, so we can see the prompt result. Now, because both models are big and I
[17:29] Now, because both models are big and I
[17:29] Now, because both models are big and I am recording and also have other
[17:31] am recording and also have other
[17:31] am recording and also have other programs open, sometimes it can run out
[17:33] programs open, sometimes it can run out
[17:33] programs open, sometimes it can run out of VRAM or generate really slow.
[17:36] of VRAM or generate really slow.
[17:36] of VRAM or generate really slow. That is why it is important to adapt the
[17:37] That is why it is important to adapt the
[17:37] That is why it is important to adapt the models depending on how much VRAM you
[17:39] models depending on how much VRAM you
[17:39] models depending on how much VRAM you have.
[17:40] have.
[17:40] have. This is one of the reasons I still often
[17:42] This is one of the reasons I still often
[17:42] This is one of the reasons I still often use ChatGPT in a different tab and just
[17:45] use ChatGPT in a different tab and just
[17:45] use ChatGPT in a different tab and just copy and paste prompts, so I do not use
[17:47] copy and paste prompts, so I do not use
[17:47] copy and paste prompts, so I do not use VRAM for my computer.
[17:49] VRAM for my computer.
[17:49] VRAM for my computer. You might get a message like this in the
[17:51] You might get a message like this in the
[17:51] You might get a message like this in the console, something like out of memory or
[17:53] console, something like out of memory or
[17:53] console, something like out of memory or allocation on device. In some cases, you
[17:56] allocation on device. In some cases, you
[17:56] allocation on device. In some cases, you can try using a node like clean VRAM
[17:58] can try using a node like clean VRAM
[17:58] can try using a node like clean VRAM after the prompt is generated and that
[18:00] after the prompt is generated and that
[18:00] after the prompt is generated and that might help. A better solution is to use
[18:03] might help. A better solution is to use
[18:03] might help. A better solution is to use a smaller model, since smaller models
[18:05] a smaller model, since smaller models
[18:05] a smaller model, since smaller models need less VRAM and leave more room for
[18:08] need less VRAM and leave more room for
[18:08] need less VRAM and leave more room for the main image model in memory. If you
[18:10] the main image model in memory. If you
[18:10] the main image model in memory. If you still do not have enough VRAM, you can
[18:13] still do not have enough VRAM, you can
[18:13] still do not have enough VRAM, you can use a paid node from ChatGPT.
[18:16] use a paid node from ChatGPT.
[18:16] use a paid node from ChatGPT. For example, I can add this node and
[18:18] For example, I can add this node and
[18:18] For example, I can add this node and redo the connections. It works the same
[18:21] redo the connections. It works the same
[18:21] redo the connections. It works the same way as the previous node, but instead of
[18:23] way as the previous node, but instead of
[18:23] way as the previous node, but instead of using our VRAM, it uses the VRAM from
[18:26] using our VRAM, it uses the VRAM from
[18:26] using our VRAM, it uses the VRAM from the server that provides access to that
[18:28] the server that provides access to that
[18:28] the server that provides access to that model.
[18:29] model.
[18:29] model. Right now, it uses credits per token.
[18:32] Right now, it uses credits per token.
[18:32] Right now, it uses credits per token. We can choose a smaller model like GPT-5
[18:34] We can choose a smaller model like GPT-5
[18:34] We can choose a smaller model like GPT-5 Nano. This costs under one credit. It
[18:38] Nano. This costs under one credit. It
[18:38] Nano. This costs under one credit. It shows zero, but it is actually zero
[18:40] shows zero, but it is actually zero
[18:40] shows zero, but it is actually zero something.
[18:41] something.
[18:41] something. Let's add a formula here to generate a
[18:43] Let's add a formula here to generate a
[18:43] Let's add a formula here to generate a prompt and run it.
[18:44] prompt and run it.
[18:44] prompt and run it. It says we need to sign in to use API
[18:46] It says we need to sign in to use API
[18:46] It says we need to sign in to use API nodes. I showed the steps in episode
[18:49] nodes. I showed the steps in episode
[18:49] nodes. I showed the steps in episode one.
[18:50] one.
[18:50] one. Just sign in quickly with email or
[18:51] Just sign in quickly with email or
[18:51] Just sign in quickly with email or Google and then you will have your user
[18:53] Google and then you will have your user
[18:53] Google and then you will have your user panel here.
[18:55] panel here.
[18:55] panel here. You can purchase credits from here. I
[18:56] You can purchase credits from here. I
[18:57] You can purchase credits from here. I currently have 2,007 credits, so let's
[18:59] currently have 2,007 credits, so let's
[18:59] currently have 2,007 credits, so let's see how many I have after generating.
[19:02] see how many I have after generating.
[19:02] see how many I have after generating. You can check the status here. You can
[19:04] You can check the status here. You can
[19:04] You can check the status here. You can see when it is waiting for the server
[19:05] see when it is waiting for the server
[19:05] see when it is waiting for the server and so on. Even though it is paid, you
[19:08] and so on. Even though it is paid, you
[19:08] and so on. Even though it is paid, you still have to wait for the connection
[19:10] still have to wait for the connection
[19:10] still have to wait for the connection and for the response to be generated and
[19:12] and for the response to be generated and
[19:12] and for the response to be generated and sent back.
[19:13] sent back.
[19:13] sent back. It took about 16 seconds the first time
[19:16] It took about 16 seconds the first time
[19:16] It took about 16 seconds the first time to get that prompt. Now, that prompt is
[19:18] to get that prompt. Now, that prompt is
[19:18] to get that prompt. Now, that prompt is used in the workflow and the result is
[19:21] used in the workflow and the result is
[19:21] used in the workflow and the result is similar to the reference image.
[19:23] similar to the reference image.
[19:23] similar to the reference image. If we check again, we still have the
[19:25] If we check again, we still have the
[19:25] If we check again, we still have the same number of credits.
[19:27] same number of credits.
[19:27] same number of credits. Let me try a different image like this
[19:29] Let me try a different image like this
[19:29] Let me try a different image like this man.
[19:30] man.
[19:30] man. The result looks like this. The Kwen
[19:32] The result looks like this. The Kwen
[19:32] The result looks like this. The Kwen model is not the best for realism. I use
[19:35] model is not the best for realism. I use
[19:35] model is not the best for realism. I use it more for illustrations.
[19:37] it more for illustrations.
[19:37] it more for illustrations. Let's test it quickly in the Z image
[19:38] Let's test it quickly in the Z image
[19:38] Let's test it quickly in the Z image workflow. I copy those three nodes. Now,
[19:41] workflow. I copy those three nodes. Now,
[19:41] workflow. I copy those three nodes. Now, I open the Z image workflow
[19:43] I open the Z image workflow
[19:43] I open the Z image workflow and paste them here. Then, I connect it
[19:46] and paste them here. Then, I connect it
[19:46] and paste them here. Then, I connect it to the text encoder, adjust the size,
[19:48] to the text encoder, adjust the size,
[19:48] to the text encoder, adjust the size, and run it again.
[19:50] and run it again.
[19:50] and run it again. Now, we get this man. It captured the
[19:52] Now, we get this man. It captured the
[19:52] Now, we get this man. It captured the clothes, age, beard, and so on.
[19:56] clothes, age, beard, and so on.
[19:56] clothes, age, beard, and so on. If we check the credits again, only now
[19:58] If we check the credits again, only now
[19:58] If we check the credits again, only now I lost one credit. So, it is quite cheap
[20:01] I lost one credit. So, it is quite cheap
[20:01] I lost one credit. So, it is quite cheap to use a paid option like GPT-5 Nano.
[20:05] to use a paid option like GPT-5 Nano.
[20:05] to use a paid option like GPT-5 Nano. >> [singing]
[20:06] >> [singing]
[20:06] >> [singing] >> You finished another episode in the
[20:07] >> You finished another episode in the
[20:07] >> You finished another episode in the series. Yes, you did.
[20:09] series. Yes, you did.
[20:09] series. Yes, you did. >> [music]
[20:10] >> [music]
[20:10] >> [music] >> Thanks for watching. I hope you press
[20:11] >> Thanks for watching. I hope you press
[20:11] >> Thanks for watching. I hope you press the like button and leave a comment
[20:13] the like button and leave a comment
[20:13] the like button and leave a comment [singing] to help the YouTube algorithm.
[20:15] [singing] to help the YouTube algorithm.
[20:15] [singing] to help the YouTube algorithm. >> [music]
[20:17] >> [music]
[20:17] >> [music] >> Thank you, legends, for your support.
[20:20] >> Thank you, legends, for your support.
[20:20] >> Thank you, legends, for your support. Have a great day.
[20:23] Have a great day.
[20:23] Have a great day. And I'll see you on Discord.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-lj0i4pnq` — delete when done._
