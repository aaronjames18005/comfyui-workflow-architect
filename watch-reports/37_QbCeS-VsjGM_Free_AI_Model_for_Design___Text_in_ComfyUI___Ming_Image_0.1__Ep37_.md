[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-ohr2xvsg
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=QbCeS-VsjGM
- **Title:** Free AI Model for Design & Text in ComfyUI | Ming Image 0.1 (Ep37)
- **Uploader:** pixaroma
- **Duration:** 24:17 (1457.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1291 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Welcome to a new episode. Today, I'll
[00:02] Welcome to a new episode. Today, I'll
[00:02] Welcome to a new episode. Today, I'll show you some workflows for a new model
[00:04] show you some workflows for a new model
[00:04] show you some workflows for a new model called Ming. Instead of focusing mainly
[00:07] called Ming. Instead of focusing mainly
[00:07] called Ming. Instead of focusing mainly on realistic images, Ming is built for
[00:09] on realistic images, Ming is built for
[00:09] on realistic images, Ming is built for visual design. You can use it to create
[00:12] visual design. You can use it to create
[00:12] visual design. You can use it to create posters, infographics, UI designs,
[00:15] posters, infographics, UI designs,
[00:15] posters, infographics, UI designs, dashboards, and other graphics with a
[00:17] dashboards, and other graphics with a
[00:18] dashboards, and other graphics with a lot of text. It can also generate images
[00:20] lot of text. It can also generate images
[00:20] lot of text. It can also generate images with real transparent backgrounds.
[00:24] with real transparent backgrounds.
[00:24] with real transparent backgrounds. Before we start, to use the workflows
[00:26] Before we start, to use the workflows
[00:26] Before we start, to use the workflows from today's episode, you need the
[00:28] from today's episode, you need the
[00:28] from today's episode, you need the latest Pixel Roma nodes and an updated
[00:30] latest Pixel Roma nodes and an updated
[00:30] latest Pixel Roma nodes and an updated Comfy UI. I made a help page for this.
[00:33] Comfy UI. I made a help page for this.
[00:33] Comfy UI. I made a help page for this. Go to pixelroma.com and click help.
[00:36] Go to pixelroma.com and click help.
[00:36] Go to pixelroma.com and click help. First, pick your setup, easy install or
[00:39] First, pick your setup, easy install or
[00:39] First, pick your setup, easy install or manual. Then, click update and the page
[00:42] manual. Then, click update and the page
[00:42] manual. Then, click update and the page shows the steps for your setup. If you
[00:44] shows the steps for your setup. If you
[00:44] shows the steps for your setup. If you use easy install, open the launcher.
[00:47] use easy install, open the launcher.
[00:47] use easy install, open the launcher. First, press easy install. That updates
[00:50] First, press easy install. That updates
[00:50] First, press easy install. That updates easy install and gets the newest Pixel
[00:52] easy install and gets the newest Pixel
[00:52] easy install and gets the newest Pixel Roma nodes. Then, press Comfy UI stable
[00:55] Roma nodes. Then, press Comfy UI stable
[00:55] Roma nodes. Then, press Comfy UI stable to update Comfy UI. If you don't use
[00:57] to update Comfy UI. If you don't use
[00:57] to update Comfy UI. If you don't use easy install, pick manual. Open the
[01:00] easy install, pick manual. Open the
[01:00] easy install, pick manual. Open the Comfy UI Pixel Roma folder inside custom
[01:03] Comfy UI Pixel Roma folder inside custom
[01:03] Comfy UI Pixel Roma folder inside custom nodes, click the address bar, type cmd,
[01:06] nodes, click the address bar, type cmd,
[01:06] nodes, click the address bar, type cmd, and press enter. In the window that
[01:08] and press enter. In the window that
[01:08] and press enter. In the window that opens, type git pull and press enter.
[01:11] opens, type git pull and press enter.
[01:11] opens, type git pull and press enter. For Comfy UI itself, the help page shows
[01:14] For Comfy UI itself, the help page shows
[01:14] For Comfy UI itself, the help page shows the steps for your install. When it's
[01:16] the steps for your install. When it's
[01:16] the steps for your install. When it's done, restart Comfy UI and press control
[01:19] done, restart Comfy UI and press control
[01:19] done, restart Comfy UI and press control shift R in your browser. If something
[01:22] shift R in your browser. If something
[01:22] shift R in your browser. If something still doesn't work, the help page has
[01:24] still doesn't work, the help page has
[01:24] still doesn't work, the help page has the fixes.
[01:26] the fixes.
[01:26] the fixes. I opened Comfy UI and I will add a
[01:28] I opened Comfy UI and I will add a
[01:28] I opened Comfy UI and I will add a version check node to see what versions
[01:30] version check node to see what versions
[01:30] version check node to see what versions I have at the moment of this recording.
[01:33] I have at the moment of this recording.
[01:33] I have at the moment of this recording. You need at least this Comfy UI version
[01:35] You need at least this Comfy UI version
[01:35] You need at least this Comfy UI version or newer and this version of Pixel Roma
[01:37] or newer and this version of Pixel Roma
[01:37] or newer and this version of Pixel Roma nodes or newer for the workflows to
[01:40] nodes or newer for the workflows to
[01:40] nodes or newer for the workflows to work. Then, you can download the Pixel
[01:42] work. Then, you can download the Pixel
[01:42] work. Then, you can download the Pixel Roma workflows. On the help page, you
[01:44] Roma workflows. On the help page, you
[01:44] Roma workflows. On the help page, you also have instructions on how to do that
[01:46] also have instructions on how to do that
[01:46] also have instructions on how to do that and where to put them so they appear
[01:48] and where to put them so they appear
[01:48] and where to put them so they appear here on the left under workflows. I will
[01:50] here on the left under workflows. I will
[01:50] here on the left under workflows. I will start with the text to image workflows
[01:52] start with the text to image workflows
[01:52] start with the text to image workflows first and later we will do some editing,
[01:54] first and later we will do some editing,
[01:54] first and later we will do some editing, too. I will go with the first workflow.
[01:57] too. I will go with the first workflow.
[01:57] too. I will go with the first workflow. I try to keep the workflows as simple
[01:58] I try to keep the workflows as simple
[01:59] I try to keep the workflows as simple and intuitive as I can, and since I
[02:01] and intuitive as I can, and since I
[02:01] and intuitive as I can, and since I added more and more nodes in the latest
[02:03] added more and more nodes in the latest
[02:03] added more and more nodes in the latest episodes, they started to look more and
[02:05] episodes, they started to look more and
[02:05] episodes, they started to look more and more busy. So, I created a new node to
[02:07] more busy. So, I created a new node to
[02:07] more busy. So, I created a new node to keep things simple. Make sure Pixel
[02:09] keep things simple. Make sure Pixel
[02:09] keep things simple. Make sure Pixel Aroma nodes are updated so you can see
[02:11] Aroma nodes are updated so you can see
[02:11] Aroma nodes are updated so you can see this node. Each of these colored nodes
[02:13] this node. Each of these colored nodes
[02:13] this node. Each of these colored nodes is a note from models to what each node
[02:16] is a note from models to what each node
[02:16] is a note from models to what each node does, how much time it took to generate,
[02:19] does, how much time it took to generate,
[02:19] does, how much time it took to generate, and all kinds of useful information. The
[02:21] and all kinds of useful information. The
[02:21] and all kinds of useful information. The moment you open one, it looks similar to
[02:23] moment you open one, it looks similar to
[02:23] moment you open one, it looks similar to the Pixel Aroma note you are already
[02:25] the Pixel Aroma note you are already
[02:25] the Pixel Aroma note you are already used to, but now you can see all these
[02:27] used to, but now you can see all these
[02:27] used to, but now you can see all these information notes in one place more
[02:29] information notes in one place more
[02:29] information notes in one place more easily, and you can close it from here.
[02:31] easily, and you can close it from here.
[02:31] easily, and you can close it from here. So, you just click on the note you want
[02:33] So, you just click on the note you want
[02:33] So, you just click on the note you want to open, and when you finish reading
[02:35] to open, and when you finish reading
[02:35] to open, and when you finish reading what you need, you can close it. Also,
[02:38] what you need, you can close it. Also,
[02:38] what you need, you can close it. Also, when you move the mouse over a note, it
[02:40] when you move the mouse over a note, it
[02:40] when you move the mouse over a note, it shows a small preview of what might be
[02:41] shows a small preview of what might be
[02:41] shows a small preview of what might be inside. In this case, it has the model
[02:44] inside. In this case, it has the model
[02:44] inside. In this case, it has the model instructions and how to download them.
[02:47] instructions and how to download them.
[02:47] instructions and how to download them. Today's model is a free model called
[02:49] Today's model is a free model called
[02:49] Today's model is a free model called Ming image version 0.1, and it is under
[02:52] Ming image version 0.1, and it is under
[02:52] Ming image version 0.1, and it is under 6 GB.
[02:54] 6 GB.
[02:54] 6 GB. You download it and place it in the Ming
[02:56] You download it and place it in the Ming
[02:56] You download it and place it in the Ming folder inside the diffusion models
[02:57] folder inside the diffusion models
[02:57] folder inside the diffusion models folder.
[02:59] folder.
[02:59] folder. The problem is that it needs a large
[03:00] The problem is that it needs a large
[03:00] The problem is that it needs a large text encoder, and that is probably why
[03:02] text encoder, and that is probably why
[03:02] text encoder, and that is probably why it is so good with text, so you may need
[03:05] it is so good with text, so you may need
[03:05] it is so good with text, so you may need more VRAM, maybe around 12 GB of VRAM
[03:08] more VRAM, maybe around 12 GB of VRAM
[03:08] more VRAM, maybe around 12 GB of VRAM for image editing. And the last model
[03:10] for image editing. And the last model
[03:10] for image editing. And the last model you need is the VAE. The license is MIT,
[03:14] you need is the VAE. The license is MIT,
[03:14] you need is the VAE. The license is MIT, so commercial use is allowed. For custom
[03:16] so commercial use is allowed. For custom
[03:16] so commercial use is allowed. For custom nodes, it only uses my Pixel Aroma pack,
[03:19] nodes, it only uses my Pixel Aroma pack,
[03:19] nodes, it only uses my Pixel Aroma pack, so you do not need a bunch of custom
[03:21] so you do not need a bunch of custom
[03:21] so you do not need a bunch of custom nodes. After downloading everything,
[03:23] nodes. After downloading everything,
[03:23] nodes. After downloading everything, press R to refresh the node definitions,
[03:26] press R to refresh the node definitions,
[03:26] press R to refresh the node definitions, and all the models should be loaded in
[03:28] and all the models should be loaded in
[03:28] and all the models should be loaded in the nodes. If you click on node info, I
[03:31] the nodes. If you click on node info, I
[03:31] the nodes. If you click on node info, I added information about what each node
[03:33] added information about what each node
[03:33] added information about what each node does, so you have an idea of how the
[03:35] does, so you have an idea of how the
[03:35] does, so you have an idea of how the workflow works. You can resize this
[03:37] workflow works. You can resize this
[03:37] workflow works. You can resize this window, and it stays on the screen until
[03:39] window, and it stays on the screen until
[03:39] window, and it stays on the screen until you close it. So, it works like a help
[03:41] you close it. So, it works like a help
[03:41] you close it. So, it works like a help window, and you can look around at the
[03:43] window, and you can look around at the
[03:43] window, and you can look around at the nodes and read that note to understand
[03:45] nodes and read that note to understand
[03:45] nodes and read that note to understand what everything does. Before, with the
[03:48] what everything does. Before, with the
[03:48] what everything does. Before, with the notes spread apart, it It harder to read
[03:50] notes spread apart, it It harder to read
[03:50] notes spread apart, it It harder to read what each one does. I will show you more
[03:53] what each one does. I will show you more
[03:53] what each one does. I will show you more tips later on how to use the info nodes.
[03:55] tips later on how to use the info nodes.
[03:55] tips later on how to use the info nodes. So, only three steps are needed. The
[03:58] So, only three steps are needed. The
[03:58] So, only three steps are needed. The size, the prompt, and the seed, which
[04:00] size, the prompt, and the seed, which
[04:00] size, the prompt, and the seed, which can be fixed or random. For the sizes, I
[04:03] can be fixed or random. For the sizes, I
[04:03] can be fixed or random. For the sizes, I included some popular ones that I tested
[04:05] included some popular ones that I tested
[04:05] included some popular ones that I tested and that are recommended. Just do not
[04:07] and that are recommended. Just do not
[04:07] and that are recommended. Just do not forget to choose portrait or landscape.
[04:10] forget to choose portrait or landscape.
[04:10] forget to choose portrait or landscape. And from the node settings, you can add
[04:12] And from the node settings, you can add
[04:12] And from the node settings, you can add even more sizes if needed or remove the
[04:14] even more sizes if needed or remove the
[04:14] even more sizes if needed or remove the ones you do not use. One nice thing is
[04:17] ones you do not use. One nice thing is
[04:17] ones you do not use. One nice thing is that it can generate real full HD and 2K
[04:20] that it can generate real full HD and 2K
[04:20] that it can generate real full HD and 2K images. With other models, we always had
[04:23] images. With other models, we always had
[04:23] images. With other models, we always had to crop to get an exact full HD image. I
[04:26] to crop to get an exact full HD image. I
[04:26] to crop to get an exact full HD image. I use kitchen attention, so you can start
[04:28] use kitchen attention, so you can start
[04:28] use kitchen attention, so you can start comfy UI normally without any attention
[04:30] comfy UI normally without any attention
[04:30] comfy UI normally without any attention enabled. You can choose a fixed seed if
[04:33] enabled. You can choose a fixed seed if
[04:33] enabled. You can choose a fixed seed if you want to get more similar results
[04:34] you want to get more similar results
[04:34] you want to get more similar results when you adjust the prompt. So, let's
[04:36] when you adjust the prompt. So, let's
[04:37] when you adjust the prompt. So, let's test this prompt and see what we get.
[04:38] test this prompt and see what we get.
[04:38] test this prompt and see what we get. And we got a design with text that reads
[04:40] And we got a design with text that reads
[04:40] And we got a design with text that reads correctly with no mistakes. But that
[04:43] correctly with no mistakes. But that
[04:43] correctly with no mistakes. But that does not mean every seed will be
[04:44] does not mean every seed will be
[04:44] does not mean every seed will be perfect. It just means this model is
[04:47] perfect. It just means this model is
[04:47] perfect. It just means this model is very good with long text compared to
[04:49] very good with long text compared to
[04:49] very good with long text compared to other free models we have. The first
[04:51] other free models we have. The first
[04:51] other free models we have. The first generation took 13 seconds, and the
[04:53] generation took 13 seconds, and the
[04:53] generation took 13 seconds, and the second generation took only 3 seconds.
[04:56] second generation took only 3 seconds.
[04:56] second generation took only 3 seconds. So, it is quite good and quite fast if
[04:58] So, it is quite good and quite fast if
[04:58] So, it is quite good and quite fast if you have enough VRAM.
[05:00] you have enough VRAM.
[05:00] you have enough VRAM. I want to make some changes to the
[05:02] I want to make some changes to the
[05:02] I want to make some changes to the prompt now. So, instead of the fun way,
[05:05] prompt now. So, instead of the fun way,
[05:05] prompt now. So, instead of the fun way, I will use from Pixaroma and run it
[05:07] I will use from Pixaroma and run it
[05:07] I will use from Pixaroma and run it again.
[05:08] again.
[05:08] again. And you can see now the text is updated.
[05:11] And you can see now the text is updated.
[05:11] And you can see now the text is updated. Let's play a little with the
[05:12] Let's play a little with the
[05:12] Let's play a little with the orientation. So, I will choose
[05:13] orientation. So, I will choose
[05:13] orientation. So, I will choose landscape, then I will choose full HD
[05:16] landscape, then I will choose full HD
[05:16] landscape, then I will choose full HD and run it again. It will take a little
[05:18] and run it again. It will take a little
[05:18] and run it again. It will take a little longer, but it still managed to finish
[05:20] longer, but it still managed to finish
[05:20] longer, but it still managed to finish in 6 seconds. And now it looks better
[05:22] in 6 seconds. And now it looks better
[05:23] in 6 seconds. And now it looks better since it had more space for that long
[05:24] since it had more space for that long
[05:24] since it had more space for that long text to appear.
[05:26] text to appear.
[05:26] text to appear. But on this seed, it made a mistake. So,
[05:28] But on this seed, it made a mistake. So,
[05:28] But on this seed, it made a mistake. So, for some seeds, that can happen. So, I
[05:30] for some seeds, that can happen. So, I
[05:30] for some seeds, that can happen. So, I am running a new seed to see if it gets
[05:32] am running a new seed to see if it gets
[05:32] am running a new seed to see if it gets fixed.
[05:33] fixed.
[05:33] fixed. Now the text came out correct. So, you
[05:36] Now the text came out correct. So, you
[05:36] Now the text came out correct. So, you saw it is not perfect every time, but
[05:38] saw it is not perfect every time, but
[05:38] saw it is not perfect every time, but compared with other models that can
[05:40] compared with other models that can
[05:40] compared with other models that can barely do text unless it is one or two
[05:42] barely do text unless it is one or two
[05:42] barely do text unless it is one or two words, this model handles text much
[05:44] words, this model handles text much
[05:44] words, this model handles text much better. And it can even do 2K images.
[05:47] better. And it can even do 2K images.
[05:47] better. And it can even do 2K images. For this one, it took 12 seconds, and we
[05:50] For this one, it took 12 seconds, and we
[05:50] For this one, it took 12 seconds, and we got a large image that we can use in our
[05:52] got a large image that we can use in our
[05:52] got a large image that we can use in our projects.
[05:53] projects.
[05:53] projects. I want to talk a little more about
[05:54] I want to talk a little more about
[05:54] I want to talk a little more about prompting. You can read more in this
[05:56] prompting. You can read more in this
[05:56] prompting. You can read more in this note, but I prefer to use AI like Google
[05:59] note, but I prefer to use AI like Google
[05:59] note, but I prefer to use AI like Google Gemini for prompts. I am not sure how
[06:02] Gemini for prompts. I am not sure how
[06:02] Gemini for prompts. I am not sure how long this will still be available since
[06:04] long this will still be available since
[06:04] long this will still be available since Google said something about changing
[06:05] Google said something about changing
[06:06] Google said something about changing gems into plugins, but we will see what
[06:08] gems into plugins, but we will see what
[06:08] gems into plugins, but we will see what happens. So, I will use this button to
[06:10] happens. So, I will use this button to
[06:10] happens. So, I will use this button to open the gem, and you can log in with a
[06:12] open the gem, and you can log in with a
[06:12] open the gem, and you can log in with a free Gmail account. For the model, if
[06:15] free Gmail account. For the model, if
[06:15] free Gmail account. For the model, if you can select it, try flash since it is
[06:17] you can select it, try flash since it is
[06:17] you can select it, try flash since it is smarter. But, flashlight should work,
[06:19] smarter. But, flashlight should work,
[06:19] smarter. But, flashlight should work, too. And I will prompt for a logo.
[06:22] too. And I will prompt for a logo.
[06:22] too. And I will prompt for a logo. Now, this gem does not generate the
[06:24] Now, this gem does not generate the
[06:24] Now, this gem does not generate the usual prompts you are used to. It
[06:26] usual prompts you are used to. It
[06:26] usual prompts you are used to. It generates prompts in JSON format.
[06:29] generates prompts in JSON format.
[06:29] generates prompts in JSON format. You can see it creates something like a
[06:31] You can see it creates something like a
[06:31] You can see it creates something like a code prompt that is organized in a
[06:33] code prompt that is organized in a
[06:33] code prompt that is organized in a certain way, and it is more precise than
[06:35] certain way, and it is more precise than
[06:35] certain way, and it is more precise than simple prompting, especially later when
[06:37] simple prompting, especially later when
[06:37] simple prompting, especially later when you use more text and need to organize
[06:39] you use more text and need to organize
[06:39] you use more text and need to organize it properly. I can copy the prompt from
[06:41] it properly. I can copy the prompt from
[06:41] it properly. I can copy the prompt from here, then I go to ComfyUI and close
[06:44] here, then I go to ComfyUI and close
[06:44] here, then I go to ComfyUI and close this window. I will use a square image,
[06:47] this window. I will use a square image,
[06:47] this window. I will use a square image, then I paste the prompt here, and later
[06:49] then I paste the prompt here, and later
[06:49] then I paste the prompt here, and later you can edit that prompt however you
[06:51] you can edit that prompt however you
[06:51] you can edit that prompt however you want. Notice how it made the prompt
[06:53] want. Notice how it made the prompt
[06:53] want. Notice how it made the prompt default to a square size because I did
[06:55] default to a square size because I did
[06:55] default to a square size because I did not mention the ratio I wanted. So, it
[06:57] not mention the ratio I wanted. So, it
[06:57] not mention the ratio I wanted. So, it is better to either mention it or use
[06:59] is better to either mention it or use
[06:59] is better to either mention it or use the same size in ComfyUI. I am running
[07:02] the same size in ComfyUI. I am running
[07:02] the same size in ComfyUI. I am running the workflow. And I got this version, so
[07:05] the workflow. And I got this version, so
[07:05] the workflow. And I got this version, so it is just a simple one, but we can
[07:07] it is just a simple one, but we can
[07:07] it is just a simple one, but we can improve it. I will choose a different
[07:08] improve it. I will choose a different
[07:08] improve it. I will choose a different ratio this time, so remember this size,
[07:11] ratio this time, so remember this size,
[07:11] ratio this time, so remember this size, then go back to Gemini and ask for
[07:13] then go back to Gemini and ask for
[07:13] then go back to Gemini and ask for changes. Notice how I mentioned the size
[07:16] changes. Notice how I mentioned the size
[07:16] changes. Notice how I mentioned the size I want this time, and I want a cartoon
[07:18] I want this time, and I want a cartoon
[07:18] I want this time, and I want a cartoon bunny next to that text. Now, I got the
[07:20] bunny next to that text. Now, I got the
[07:20] bunny next to that text. Now, I got the prompt with the new size and changes,
[07:23] prompt with the new size and changes,
[07:23] prompt with the new size and changes, and I will run the workflow again. And
[07:24] and I will run the workflow again. And
[07:25] and I will run the workflow again. And this is the result in the right ratio. I
[07:27] this is the result in the right ratio. I
[07:27] this is the result in the right ratio. I can make more changes now right in the
[07:29] can make more changes now right in the
[07:29] can make more changes now right in the prompt if it is similar to what I want,
[07:31] prompt if it is similar to what I want,
[07:31] prompt if it is similar to what I want, like changing the text from Pixar to
[07:33] like changing the text from Pixar to
[07:33] like changing the text from Pixar to bunny. And now the result has bunny text
[07:35] bunny. And now the result has bunny text
[07:35] bunny. And now the result has bunny text there. To get more control, I will use a
[07:38] there. To get more control, I will use a
[07:38] there. To get more control, I will use a fixed seed instead so I I keep things
[07:40] fixed seed instead so I I keep things
[07:40] fixed seed instead so I I keep things more similar. So, I am changing some
[07:42] more similar. So, I am changing some
[07:42] more similar. So, I am changing some things in the text.
[07:45] things in the text.
[07:45] things in the text. It also made some changes to the bunny,
[07:47] It also made some changes to the bunny,
[07:47] It also made some changes to the bunny, but it still kept a quite similar
[07:49] but it still kept a quite similar
[07:49] but it still kept a quite similar position. If I choose a different
[07:51] position. If I choose a different
[07:51] position. If I choose a different variation, you can see another version.
[07:53] variation, you can see another version.
[07:53] variation, you can see another version. So, it is good for getting subtle
[07:55] So, it is good for getting subtle
[07:55] So, it is good for getting subtle changes. Moving now to the second
[07:57] changes. Moving now to the second
[07:57] changes. Moving now to the second workflow, which lets you generate the
[07:59] workflow, which lets you generate the
[07:59] workflow, which lets you generate the prompts locally if you do not want to
[08:01] prompts locally if you do not want to
[08:01] prompts locally if you do not want to use Google Gems. It will just be slower
[08:03] use Google Gems. It will just be slower
[08:03] use Google Gems. It will just be slower than Gemini, and you also need more VRAM
[08:06] than Gemini, and you also need more VRAM
[08:06] than Gemini, and you also need more VRAM or RAM to hold the extra model that is
[08:08] or RAM to hold the extra model that is
[08:08] or RAM to hold the extra model that is needed. You can see here, there's a new
[08:11] needed. You can see here, there's a new
[08:11] needed. You can see here, there's a new load clip node that loads the model
[08:13] load clip node that loads the model
[08:13] load clip node that loads the model needed to write the prompt, since not
[08:15] needed to write the prompt, since not
[08:15] needed to write the prompt, since not all models can do text. So, if we go to
[08:17] all models can do text. So, if we go to
[08:17] all models can do text. So, if we go to the models node, we can see this one
[08:19] the models node, we can see this one
[08:19] the models node, we can see this one that I found in the ComfyUI
[08:21] that I found in the ComfyUI
[08:21] that I found in the ComfyUI recommendations. Smaller ones will
[08:23] recommendations. Smaller ones will
[08:23] recommendations. Smaller ones will probably work, too, but this one is
[08:25] probably work, too, but this one is
[08:25] probably work, too, but this one is quite large and also smart. Or you can
[08:27] quite large and also smart. Or you can
[08:27] quite large and also smart. Or you can try a smaller one. You just download the
[08:29] try a smaller one. You just download the
[08:29] try a smaller one. You just download the one you want into the folder I mentioned
[08:31] one you want into the folder I mentioned
[08:31] one you want into the folder I mentioned there, and press R to refresh the node
[08:33] there, and press R to refresh the node
[08:33] there, and press R to refresh the node definitions after the download. So, what
[08:36] definitions after the download. So, what
[08:36] definitions after the download. So, what this does is allow you to add a short
[08:38] this does is allow you to add a short
[08:38] this does is allow you to add a short prompt where you describe what you want,
[08:40] prompt where you describe what you want,
[08:40] prompt where you describe what you want, and when you run it, it will generate a
[08:42] and when you run it, it will generate a
[08:42] and when you run it, it will generate a longer JSON format prompt that organizes
[08:44] longer JSON format prompt that organizes
[08:44] longer JSON format prompt that organizes everything you asked for.
[08:47] everything you asked for.
[08:47] everything you asked for. And the result looks like this, with a
[08:48] And the result looks like this, with a
[08:48] And the result looks like this, with a bunch of text, and it all seems
[08:50] bunch of text, and it all seems
[08:50] bunch of text, and it all seems accurate. I will try another seed, and
[08:53] accurate. I will try another seed, and
[08:53] accurate. I will try another seed, and this one seems accurate, too. But this
[08:55] this one seems accurate, too. But this
[08:55] this one seems accurate, too. But this time it was faster, since the seed for
[08:56] time it was faster, since the seed for
[08:57] time it was faster, since the seed for the prompt generator was fixed, so it
[08:59] the prompt generator was fixed, so it
[08:59] the prompt generator was fixed, so it did not need to regenerate that prompt.
[09:01] did not need to regenerate that prompt.
[09:01] did not need to regenerate that prompt. If you want a different prompt, just
[09:03] If you want a different prompt, just
[09:03] If you want a different prompt, just press the reroll button, and it will
[09:05] press the reroll button, and it will
[09:05] press the reroll button, and it will generate a new prompt again, then a new
[09:07] generate a new prompt again, then a new
[09:07] generate a new prompt again, then a new image. And you can see it is a little
[09:09] image. And you can see it is a little
[09:09] image. And you can see it is a little different now, but it still kept my
[09:11] different now, but it still kept my
[09:11] different now, but it still kept my idea. And speaking of workflows, you can
[09:13] idea. And speaking of workflows, you can
[09:13] idea. And speaking of workflows, you can also use Pixel Roma workflows to access
[09:16] also use Pixel Roma workflows to access
[09:16] also use Pixel Roma workflows to access your workflows, so you have more control
[09:18] your workflows, so you have more control
[09:18] your workflows, so you have more control over how you add the files and how you
[09:20] over how you add the files and how you
[09:20] over how you add the files and how you rename them.
[09:21] rename them.
[09:21] rename them. Plus, for each workflow that you already
[09:23] Plus, for each workflow that you already
[09:23] Plus, for each workflow that you already ran at least once, you get a preview
[09:25] ran at least once, you get a preview
[09:26] ran at least once, you get a preview cover of what you ran last time. So,
[09:27] cover of what you ran last time. So,
[09:27] cover of what you ran last time. So, that can be useful.
[09:29] that can be useful.
[09:29] that can be useful. You can also check the latest version
[09:30] You can also check the latest version
[09:30] You can also check the latest version number of Pixel Roma nodes here. I will
[09:33] number of Pixel Roma nodes here. I will
[09:33] number of Pixel Roma nodes here. I will use the regular ComfyUI workflows for
[09:35] use the regular ComfyUI workflows for
[09:35] use the regular ComfyUI workflows for now, since you are all used to them, but
[09:37] now, since you are all used to them, but
[09:37] now, since you are all used to them, but you can choose either one. Moving now to
[09:39] you can choose either one. Moving now to
[09:39] you can choose either one. Moving now to workflow three, which lets you create
[09:41] workflow three, which lets you create
[09:41] workflow three, which lets you create transparent PNG images.
[09:43] transparent PNG images.
[09:44] transparent PNG images. So, I did some tests, and I am not sure
[09:46] So, I did some tests, and I am not sure
[09:46] So, I did some tests, and I am not sure why it does not always remove the
[09:48] why it does not always remove the
[09:48] why it does not always remove the background consistently at a small
[09:50] background consistently at a small
[09:50] background consistently at a small scale, and I got like nine out of 10
[09:52] scale, and I got like nine out of 10
[09:52] scale, and I got like nine out of 10 transparent PNG images when using bigger
[09:55] transparent PNG images when using bigger
[09:55] transparent PNG images when using bigger sizes like this one. So, I will run this
[09:57] sizes like this one. So, I will run this
[09:57] sizes like this one. So, I will run this to see what you can get. And you can see
[09:59] to see what you can get. And you can see
[09:59] to see what you can get. And you can see it is a simple prompt that is joined
[10:01] it is a simple prompt that is joined
[10:01] it is a simple prompt that is joined with another prompt, so it always starts
[10:03] with another prompt, so it always starts
[10:03] with another prompt, so it always starts with those RGBA and transparent
[10:05] with those RGBA and transparent
[10:05] with those RGBA and transparent background words, since without those
[10:07] background words, since without those
[10:08] background words, since without those you will not get a transparent PNG at
[10:09] you will not get a transparent PNG at
[10:09] you will not get a transparent PNG at all. And this is the result. All good
[10:12] all. And this is the result. All good
[10:12] all. And this is the result. All good with a transparent background. So, it
[10:14] with a transparent background. So, it
[10:14] with a transparent background. So, it works much more consistently at bigger
[10:15] works much more consistently at bigger
[10:15] works much more consistently at bigger sizes compared with smaller sizes.
[10:18] sizes compared with smaller sizes.
[10:18] sizes compared with smaller sizes. But, it can still fail sometimes. I will
[10:20] But, it can still fail sometimes. I will
[10:20] But, it can still fail sometimes. I will try it with a short prompt this time for
[10:22] try it with a short prompt this time for
[10:22] try it with a short prompt this time for a red apple. And for some reason, I got
[10:25] a red apple. And for some reason, I got
[10:25] a red apple. And for some reason, I got two versions for this seed. So, I will
[10:27] two versions for this seed. So, I will
[10:27] two versions for this seed. So, I will run it again to get a different seed,
[10:30] run it again to get a different seed,
[10:30] run it again to get a different seed, and this time I got one, but you can see
[10:31] and this time I got one, but you can see
[10:32] and this time I got one, but you can see it has a little background, so not every
[10:34] it has a little background, so not every
[10:34] it has a little background, so not every part was transparent. Of course, this is
[10:36] part was transparent. Of course, this is
[10:37] part was transparent. Of course, this is where prompting with Gemini and using
[10:38] where prompting with Gemini and using
[10:38] where prompting with Gemini and using JSON prompts does help to get more
[10:40] JSON prompts does help to get more
[10:41] JSON prompts does help to get more accurate results. So, it is not a
[10:42] accurate results. So, it is not a
[10:42] accurate results. So, it is not a perfect result every time, but it can
[10:44] perfect result every time, but it can
[10:44] perfect result every time, but it can still be useful sometimes. Or, you can
[10:47] still be useful sometimes. Or, you can
[10:47] still be useful sometimes. Or, you can just generate normally and remove the
[10:49] just generate normally and remove the
[10:49] just generate normally and remove the background afterward with other nodes.
[10:51] background afterward with other nodes.
[10:51] background afterward with other nodes. Moving now to the fourth workflow that
[10:53] Moving now to the fourth workflow that
[10:53] Moving now to the fourth workflow that lets you create YouTube thumbnails. As
[10:55] lets you create YouTube thumbnails. As
[10:55] lets you create YouTube thumbnails. As you noticed by now, all the workflows
[10:57] you noticed by now, all the workflows
[10:57] you noticed by now, all the workflows are similar. I made different versions
[10:59] are similar. I made different versions
[11:00] are similar. I made different versions to see how the prompt and different
[11:01] to see how the prompt and different
[11:01] to see how the prompt and different sizes can produce different results, but
[11:03] sizes can produce different results, but
[11:04] sizes can produce different results, but basically the first workflow can do all
[11:05] basically the first workflow can do all
[11:05] basically the first workflow can do all of that. I just prefer to have multiple
[11:08] of that. I just prefer to have multiple
[11:08] of that. I just prefer to have multiple ones already set up, so I can choose the
[11:10] ones already set up, so I can choose the
[11:10] ones already set up, so I can choose the right one with a click. I used full HD
[11:12] right one with a click. I used full HD
[11:12] right one with a click. I used full HD for this one in landscape orientation,
[11:14] for this one in landscape orientation,
[11:14] for this one in landscape orientation, and I used a JSON prompt. I actually
[11:17] and I used a JSON prompt. I actually
[11:17] and I used a JSON prompt. I actually gave a previous episode thumbnail to
[11:19] gave a previous episode thumbnail to
[11:19] gave a previous episode thumbnail to Gemini and asked it to give me something
[11:21] Gemini and asked it to give me something
[11:21] Gemini and asked it to give me something similar. So, if I run this, you can see
[11:23] similar. So, if I run this, you can see
[11:23] similar. So, if I run this, you can see I got something that looks like a
[11:25] I got something that looks like a
[11:25] I got something that looks like a YouTube thumbnail. I make mine in
[11:27] YouTube thumbnail. I make mine in
[11:27] YouTube thumbnail. I make mine in Photoshop, so I know everything stays
[11:29] Photoshop, so I know everything stays
[11:29] Photoshop, so I know everything stays exactly the same each time, like the
[11:31] exactly the same each time, like the
[11:31] exactly the same each time, like the numbers and all that, since they are for
[11:33] numbers and all that, since they are for
[11:33] numbers and all that, since they are for episodes. But, you can also create all
[11:35] episodes. But, you can also create all
[11:35] episodes. But, you can also create all kinds of thumbnails, covers, and banners
[11:38] kinds of thumbnails, covers, and banners
[11:38] kinds of thumbnails, covers, and banners with it. Let's move to one that I used
[11:40] with it. Let's move to one that I used
[11:40] with it. Let's move to one that I used for logo design. For this one, I used a
[11:42] for logo design. For this one, I used a
[11:42] for logo design. For this one, I used a simple prompt instead of JSON. I prefer
[11:45] simple prompt instead of JSON. I prefer
[11:45] simple prompt instead of JSON. I prefer JSON for things with a lot of text, and
[11:47] JSON for things with a lot of text, and
[11:47] JSON for things with a lot of text, and the result is something like this. So,
[11:49] the result is something like this. So,
[11:49] the result is something like this. So, it works okay, but I think if you want
[11:51] it works okay, but I think if you want
[11:51] it works okay, but I think if you want logo design, ChatGPT can be smarter and
[11:54] logo design, ChatGPT can be smarter and
[11:54] logo design, ChatGPT can be smarter and get more accurate designs at the moment.
[11:56] get more accurate designs at the moment.
[11:56] get more accurate designs at the moment. As you can see here, it gives cleaner
[11:58] As you can see here, it gives cleaner
[11:58] As you can see here, it gives cleaner results and fewer mistakes. With Ming, I
[12:01] results and fewer mistakes. With Ming, I
[12:01] results and fewer mistakes. With Ming, I have to try different seeds to get
[12:03] have to try different seeds to get
[12:03] have to try different seeds to get something usable. For the next workflow,
[12:06] something usable. For the next workflow,
[12:06] something usable. For the next workflow, I will show you how it can be used to
[12:07] I will show you how it can be used to
[12:07] I will show you how it can be used to create app and website screens.
[12:10] create app and website screens.
[12:10] create app and website screens. I am using full HD size again, so it can
[12:12] I am using full HD size again, so it can
[12:13] I am using full HD size again, so it can add the details I need, and I used a
[12:15] add the details I need, and I used a
[12:15] add the details I need, and I used a long prompt this time, but JSON prompts
[12:18] long prompt this time, but JSON prompts
[12:18] long prompt this time, but JSON prompts can work better in some cases. So, I got
[12:20] can work better in some cases. So, I got
[12:20] can work better in some cases. So, I got something like this. It has a lot of
[12:22] something like this. It has a lot of
[12:22] something like this. It has a lot of information and text, and it managed to
[12:24] information and text, and it managed to
[12:24] information and text, and it managed to do all that. We know Nano Banana and
[12:27] do all that. We know Nano Banana and
[12:27] do all that. We know Nano Banana and ChatGPT can do that much better, but
[12:29] ChatGPT can do that much better, but
[12:29] ChatGPT can do that much better, but this Ming model is kind of the first one
[12:31] this Ming model is kind of the first one
[12:31] this Ming model is kind of the first one we have at the moment of recording that
[12:33] we have at the moment of recording that
[12:33] we have at the moment of recording that can do this and still has a good
[12:34] can do this and still has a good
[12:34] can do this and still has a good license. We will see if the Flux 3
[12:37] license. We will see if the Flux 3
[12:37] license. We will see if the Flux 3 model, which there are rumors will be
[12:39] model, which there are rumors will be
[12:39] model, which there are rumors will be released in a few weeks, will also be
[12:41] released in a few weeks, will also be
[12:41] released in a few weeks, will also be good with text. There are some cases
[12:43] good with text. There are some cases
[12:43] good with text. There are some cases where, if it uses realistic styles or
[12:46] where, if it uses realistic styles or
[12:46] where, if it uses realistic styles or gradients, it might introduce a texture
[12:48] gradients, it might introduce a texture
[12:48] gradients, it might introduce a texture or pattern, like in this case. But, for
[12:51] or pattern, like in this case. But, for
[12:51] or pattern, like in this case. But, for those who do design work, it is probably
[12:53] those who do design work, it is probably
[12:53] those who do design work, it is probably better to use it for quickly generating
[12:55] better to use it for quickly generating
[12:55] better to use it for quickly generating ideas, then give those ideas to another
[12:58] ideas, then give those ideas to another
[12:58] ideas, then give those ideas to another AI, and build the actual interface. I
[13:00] AI, and build the actual interface. I
[13:00] AI, and build the actual interface. I did that for Android apps, watch faces,
[13:03] did that for Android apps, watch faces,
[13:03] did that for Android apps, watch faces, and websites. It works, but keep in mind
[13:06] and websites. It works, but keep in mind
[13:06] and websites. It works, but keep in mind the Ming model is under 6 GB,
[13:08] the Ming model is under 6 GB,
[13:08] the Ming model is under 6 GB, so we can never really compare it with
[13:10] so we can never really compare it with
[13:10] so we can never really compare it with Nano Banana or ChatGPT when it comes to
[13:13] Nano Banana or ChatGPT when it comes to
[13:13] Nano Banana or ChatGPT when it comes to how smart it is.
[13:14] how smart it is.
[13:14] how smart it is. Another use case is for game screens and
[13:16] Another use case is for game screens and
[13:16] Another use case is for game screens and icons. The difference between Ming and
[13:19] icons. The difference between Ming and
[13:19] icons. The difference between Ming and ChatGPT or Nano Banana is that you can
[13:22] ChatGPT or Nano Banana is that you can
[13:22] ChatGPT or Nano Banana is that you can do things locally that online platforms
[13:24] do things locally that online platforms
[13:24] do things locally that online platforms might refuse because of trademark,
[13:26] might refuse because of trademark,
[13:26] might refuse because of trademark, copyright, or other limitations they put
[13:28] copyright, or other limitations they put
[13:28] copyright, or other limitations they put in place. Plus, you can let it run for a
[13:31] in place. Plus, you can let it run for a
[13:31] in place. Plus, you can let it run for a few hours and get a bunch of ideas. For
[13:33] few hours and get a bunch of ideas. For
[13:34] few hours and get a bunch of ideas. For this prompt, I wanted something like a
[13:35] this prompt, I wanted something like a
[13:35] this prompt, I wanted something like a game screen where you choose your hero,
[13:37] game screen where you choose your hero,
[13:38] game screen where you choose your hero, so I got characters, text, and interface
[13:41] so I got characters, text, and interface
[13:41] so I got characters, text, and interface all in one, so it can be useful for many
[13:43] all in one, so it can be useful for many
[13:43] all in one, so it can be useful for many projects. Besides games and apps, you
[13:46] projects. Besides games and apps, you
[13:46] projects. Besides games and apps, you can also use it for infographics,
[13:48] can also use it for infographics,
[13:48] can also use it for infographics, posters, memes, and all kinds of images
[13:51] posters, memes, and all kinds of images
[13:51] posters, memes, and all kinds of images that have text. For this one, I used a
[13:53] that have text. For this one, I used a
[13:53] that have text. For this one, I used a long prompt again, so I could get some
[13:55] long prompt again, so I could get some
[13:55] long prompt again, so I could get some variation. Because with JSON, the
[13:57] variation. Because with JSON, the
[13:57] variation. Because with JSON, the structure is usually always the same
[13:59] structure is usually always the same
[13:59] structure is usually always the same with the same positions and so on. With
[14:01] with the same positions and so on. With
[14:01] with the same positions and so on. With normal long prompts, I do get a little
[14:04] normal long prompts, I do get a little
[14:04] normal long prompts, I do get a little variation in how things are placed, but
[14:06] variation in how things are placed, but
[14:06] variation in how things are placed, but it depends on how long the prompt is.
[14:08] it depends on how long the prompt is.
[14:08] it depends on how long the prompt is. The longer it is, the more accurate it
[14:10] The longer it is, the more accurate it
[14:10] The longer it is, the more accurate it usually gets. For this prompt, it
[14:12] usually gets. For this prompt, it
[14:12] usually gets. For this prompt, it actually made a mistake, but it was not
[14:14] actually made a mistake, but it was not
[14:14] actually made a mistake, but it was not because of the prompt, since that one
[14:16] because of the prompt, since that one
[14:16] because of the prompt, since that one was accurate. It was the seed.
[14:19] was accurate. It was the seed.
[14:19] was accurate. It was the seed. Some seeds can mess up some words, and
[14:21] Some seeds can mess up some words, and
[14:21] Some seeds can mess up some words, and that can happen with big models, too.
[14:23] that can happen with big models, too.
[14:23] that can happen with big models, too. But on the second try, it got everything
[14:25] But on the second try, it got everything
[14:25] But on the second try, it got everything right. So, with a few extra seconds and
[14:28] right. So, with a few extra seconds and
[14:28] right. So, with a few extra seconds and another seed, you can get something you
[14:30] another seed, you can get something you
[14:30] another seed, you can get something you can use.
[14:31] can use.
[14:31] can use. And for the next workflow that does
[14:33] And for the next workflow that does
[14:33] And for the next workflow that does text-to-image, I will use it to create a
[14:35] text-to-image, I will use it to create a
[14:35] text-to-image, I will use it to create a poster. And because this needs a better
[14:37] poster. And because this needs a better
[14:37] poster. And because this needs a better structure, I am using a JSON format
[14:40] structure, I am using a JSON format
[14:40] structure, I am using a JSON format prompt. And this is the result. It added
[14:42] prompt. And this is the result. It added
[14:42] prompt. And this is the result. It added the bunny, and all the text is correct.
[14:45] the bunny, and all the text is correct.
[14:45] the bunny, and all the text is correct. It depends on the prompt how modern or
[14:47] It depends on the prompt how modern or
[14:47] It depends on the prompt how modern or how good-looking the result is. It can
[14:49] how good-looking the result is. It can
[14:49] how good-looking the result is. It can do anything from vintage styles to
[14:51] do anything from vintage styles to
[14:51] do anything from vintage styles to modern images. And speaking of more
[14:53] modern images. And speaking of more
[14:53] modern images. And speaking of more modern illustrations, I will use it to
[14:55] modern illustrations, I will use it to
[14:55] modern illustrations, I will use it to create a social media post. But before
[14:57] create a social media post. But before
[14:57] create a social media post. But before that, I want to show you an experiment.
[15:00] that, I want to show you an experiment.
[15:00] that, I want to show you an experiment. I talked with Claude about how it can do
[15:01] I talked with Claude about how it can do
[15:01] I talked with Claude about how it can do animation and video for me to help
[15:03] animation and video for me to help
[15:03] animation and video for me to help explain certain concepts in some
[15:05] explain certain concepts in some
[15:05] explain certain concepts in some situations. So, Claude created a small
[15:08] situations. So, Claude created a small
[15:08] situations. So, Claude created a small video explanation for the info nodes in
[15:10] video explanation for the info nodes in
[15:10] video explanation for the info nodes in this workflow and how to use them. Let
[15:12] this workflow and how to use them. Let
[15:12] this workflow and how to use them. Let me show you what it did, and then I will
[15:14] me show you what it did, and then I will
[15:14] me show you what it did, and then I will tell you how I made it.
[15:16] tell you how I made it.
[15:16] tell you how I made it. This is Info Pixerama. It turns the
[15:19] This is Info Pixerama. It turns the
[15:19] This is Info Pixerama. It turns the notes in your workflow into small
[15:20] notes in your workflow into small
[15:21] notes in your workflow into small buttons, so the canvas stays clean.
[15:24] buttons, so the canvas stays clean.
[15:24] buttons, so the canvas stays clean. Click a button and its note opens in a
[15:26] Click a button and its note opens in a
[15:26] Click a button and its note opens in a reading window.
[15:28] reading window.
[15:28] reading window. The list on the left shows every info
[15:30] The list on the left shows every info
[15:30] The list on the left shows every info button in this workflow, so you can read
[15:32] button in this workflow, so you can read
[15:32] button in this workflow, so you can read them all without closing the window. A
[15:34] them all without closing the window. A
[15:34] them all without closing the window. A minus and A plus change the text size.
[15:38] minus and A plus change the text size.
[15:38] minus and A plus change the text size. Press escape or the X to close it.
[15:41] Press escape or the X to close it.
[15:41] Press escape or the X to close it. To add one, right click an empty spot on
[15:43] To add one, right click an empty spot on
[15:43] To add one, right click an empty spot on the canvas and choose add info
[15:46] the canvas and choose add info
[15:46] the canvas and choose add info Pix-A-Roma. A small window offers
[15:48] Pix-A-Roma. A small window offers
[15:48] Pix-A-Roma. A small window offers starters. Choose one, like tips,
[15:52] starters. Choose one, like tips,
[15:52] starters. Choose one, like tips, and it sets the title, the icon, the
[15:54] and it sets the title, the icon, the
[15:54] and it sets the title, the icon, the color, and the headings for that kind of
[15:56] color, and the headings for that kind of
[15:56] color, and the headings for that kind of note.
[15:57] note.
[15:58] note. To edit it, click the button, then press
[16:00] To edit it, click the button, then press
[16:00] To edit it, click the button, then press edit. You can also right click it and
[16:02] edit. You can also right click it and
[16:02] edit. You can also right click it and choose edit.
[16:04] choose edit.
[16:04] choose edit. At the top, change the title,
[16:06] At the top, change the title,
[16:06] At the top, change the title, pick an icon, and a color.
[16:08] pick an icon, and a color.
[16:08] pick an icon, and a color. Below is the note itself. Write your
[16:10] Below is the note itself. Write your
[16:11] Below is the note itself. Write your text just like in note Pix-A-Roma. Press
[16:13] text just like in note Pix-A-Roma. Press
[16:13] text just like in note Pix-A-Roma. Press save and the button updates.
[16:16] save and the button updates.
[16:16] save and the button updates. To make the button bigger, drag its
[16:18] To make the button bigger, drag its
[16:18] To make the button bigger, drag its corner.
[16:19] corner.
[16:19] corner. The text and the icon grow with it.
[16:22] The text and the icon grow with it.
[16:22] The text and the icon grow with it. To remove it, right click the button and
[16:24] To remove it, right click the button and
[16:24] To remove it, right click the button and choose delete.
[16:26] choose delete.
[16:26] choose delete. Or press delete in the reading window,
[16:28] Or press delete in the reading window,
[16:28] Or press delete in the reading window, which asks first.
[16:29] which asks first.
[16:29] which asks first. If you change your mind, control Z
[16:31] If you change your mind, control Z
[16:31] If you change your mind, control Z brings it back.
[16:33] brings it back.
[16:33] brings it back. That's it. Add a button, write your
[16:35] That's it. Add a button, write your
[16:35] That's it. Add a button, write your note, and anyone who opens your workflow
[16:37] note, and anyone who opens your workflow
[16:38] note, and anyone who opens your workflow can read it with one click.
[16:42] Did you like the presentation Claude
[16:44] Did you like the presentation Claude
[16:44] Did you like the presentation Claude made? Let me show you, in short, how it
[16:47] made? Let me show you, in short, how it
[16:47] made? Let me show you, in short, how it was made.
[16:49] was made.
[16:49] was made. I asked Claude code for a short video
[16:51] I asked Claude code for a short video
[16:51] I asked Claude code for a short video about the info node with my voice.
[16:54] about the info node with my voice.
[16:54] about the info node with my voice. First, Claude wrote the script from the
[16:56] First, Claude wrote the script from the
[16:56] First, Claude wrote the script from the node's own help text.
[16:58] node's own help text.
[16:58] node's own help text. Then it sent the script straight to
[16:59] Then it sent the script straight to
[16:59] Then it sent the script straight to Cartesia, the voice tool I use, so it
[17:02] Cartesia, the voice tool I use, so it
[17:02] Cartesia, the voice tool I use, so it speaks with my own cloned voice.
[17:04] speaks with my own cloned voice.
[17:04] speaks with my own cloned voice. Next, it opened my real ComfyUI, loaded
[17:07] Next, it opened my real ComfyUI, loaded
[17:08] Next, it opened my real ComfyUI, loaded my workflow as a temporary copy, and did
[17:10] my workflow as a temporary copy, and did
[17:10] my workflow as a temporary copy, and did every step itself.
[17:12] every step itself.
[17:12] every step itself. At each step, it saved a sharp
[17:14] At each step, it saved a sharp
[17:14] At each step, it saved a sharp screenshot, three times the normal size,
[17:17] screenshot, three times the normal size,
[17:17] screenshot, three times the normal size, so it can zoom in without blur.
[17:19] so it can zoom in without blur.
[17:20] so it can zoom in without blur. It measured where each sentence starts
[17:21] It measured where each sentence starts
[17:21] It measured where each sentence starts in the voice,
[17:23] in the voice,
[17:23] in the voice, so every click lands on the right word.
[17:25] so every click lands on the right word.
[17:25] so every click lands on the right word. Then it built the video with Remotion, a
[17:27] Then it built the video with Remotion, a
[17:27] Then it built the video with Remotion, a tool that turns code into video.
[17:30] tool that turns code into video.
[17:30] tool that turns code into video. The camera moves, the cursor, the orange
[17:33] The camera moves, the cursor, the orange
[17:33] The camera moves, the cursor, the orange rings, and the chapter labels.
[17:36] rings, and the chapter labels.
[17:36] rings, and the chapter labels. I watched the first version and asked
[17:38] I watched the first version and asked
[17:38] I watched the first version and asked for more breathing room. So Claude added
[17:40] for more breathing room. So Claude added
[17:40] for more breathing room. So Claude added pauses to the voice and retimed every
[17:43] pauses to the voice and retimed every
[17:43] pauses to the voice and retimed every scene to match.
[17:45] scene to match.
[17:45] scene to match. I didn't animate anything myself.
[17:47] I didn't animate anything myself.
[17:47] I didn't animate anything myself. I described what I wanted, gave my
[17:49] I described what I wanted, gave my
[17:49] I described what I wanted, gave my feedback, and dropped the finished video
[17:51] feedback, and dropped the finished video
[17:51] feedback, and dropped the finished video into CapCut.
[17:53] into CapCut.
[17:53] into CapCut. To try it yourself, ask Claude code for
[17:56] To try it yourself, ask Claude code for
[17:56] To try it yourself, ask Claude code for a Remotion video and describe what you
[17:58] a Remotion video and describe what you
[17:58] a Remotion video and describe what you want to explain.
[18:00] want to explain.
[18:00] want to explain. That was one short example. I also asked
[18:02] That was one short example. I also asked
[18:02] That was one short example. I also asked it to do some research online about
[18:04] it to do some research online about
[18:04] it to do some research online about Remotion and modern animation, learn
[18:07] Remotion and modern animation, learn
[18:07] Remotion and modern animation, learn more about how those work, and create a
[18:09] more about how those work, and create a
[18:09] more about how those work, and create a Claude file with the things it learned.
[18:11] Claude file with the things it learned.
[18:11] Claude file with the things it learned. Let's continue now with workflow 10. So
[18:13] Let's continue now with workflow 10. So
[18:14] Let's continue now with workflow 10. So I have here the prompt for a social
[18:15] I have here the prompt for a social
[18:15] I have here the prompt for a social post. I run the workflow and look at
[18:18] post. I run the workflow and look at
[18:18] post. I run the workflow and look at this result. It looks really nice and
[18:20] this result. It looks really nice and
[18:20] this result. It looks really nice and modern with a clean graphic and good
[18:22] modern with a clean graphic and good
[18:22] modern with a clean graphic and good text, great for an Instagram post or a
[18:25] text, great for an Instagram post or a
[18:25] text, great for an Instagram post or a blog.
[18:26] blog.
[18:26] blog. Sometimes you might want to generate
[18:27] Sometimes you might want to generate
[18:28] Sometimes you might want to generate multiple versions at once, and for that
[18:30] multiple versions at once, and for that
[18:30] multiple versions at once, and for that this workflow can be a good solution.
[18:32] this workflow can be a good solution.
[18:32] this workflow can be a good solution. What I have here is a different node
[18:34] What I have here is a different node
[18:34] What I have here is a different node that I do not think I had the chance to
[18:36] that I do not think I had the chance to
[18:36] that I do not think I had the chance to show you yet. I showed you other nodes
[18:38] show you yet. I showed you other nodes
[18:38] show you yet. I showed you other nodes that can hold multiple prompts and
[18:40] that can hold multiple prompts and
[18:40] that can hold multiple prompts and generate them one by one, but this one
[18:42] generate them one by one, but this one
[18:42] generate them one by one, but this one generates all of them at once. You can
[18:44] generates all of them at once. You can
[18:44] generates all of them at once. You can select the node and go to help, and you
[18:46] select the node and go to help, and you
[18:46] select the node and go to help, and you can see it is called prompt each Pix
[18:49] can see it is called prompt each Pix
[18:49] can see it is called prompt each Pix Aroma. You can also read more there
[18:51] Aroma. You can also read more there
[18:51] Aroma. You can also read more there about how to use it. So I added four
[18:53] about how to use it. So I added four
[18:53] about how to use it. So I added four different prompts in this node, and when
[18:55] different prompts in this node, and when
[18:55] different prompts in this node, and when I run this workflow, you can see it does
[18:57] I run this workflow, you can see it does
[18:57] I run this workflow, you can see it does not generate anything yet and goes
[18:59] not generate anything yet and goes
[18:59] not generate anything yet and goes through the K Sampler four times. When
[19:01] through the K Sampler four times. When
[19:01] through the K Sampler four times. When it is ready, it gives me all four
[19:03] it is ready, it gives me all four
[19:03] it is ready, it gives me all four versions at once. So it took 28 seconds,
[19:07] versions at once. So it took 28 seconds,
[19:07] versions at once. So it took 28 seconds, and I got four versions at once. I can
[19:09] and I got four versions at once. I can
[19:09] and I got four versions at once. I can open one larger, click in the corner to
[19:11] open one larger, click in the corner to
[19:11] open one larger, click in the corner to go to the next one, and so on. Then I
[19:14] go to the next one, and so on. Then I
[19:14] go to the next one, and so on. Then I can use the X icon at the top to close
[19:16] can use the X icon at the top to close
[19:16] can use the X icon at the top to close the preview. Now, the results for logos
[19:19] the preview. Now, the results for logos
[19:19] the preview. Now, the results for logos depend a lot on the prompt. Some are
[19:21] depend a lot on the prompt. Some are
[19:21] depend a lot on the prompt. Some are good, and some are not that good. Like
[19:23] good, and some are not that good. Like
[19:23] good, and some are not that good. Like you saw before, the model is not smart
[19:26] you saw before, the model is not smart
[19:26] you saw before, the model is not smart enough to create a good logo every
[19:28] enough to create a good logo every
[19:28] enough to create a good logo every single time. You can try a different
[19:30] single time. You can try a different
[19:30] single time. You can try a different seed to get more versions or adjust the
[19:32] seed to get more versions or adjust the
[19:32] seed to get more versions or adjust the prompts. For the next workflow, I wanted
[19:35] prompts. For the next workflow, I wanted
[19:35] prompts. For the next workflow, I wanted multiple versions of a 3D text design
[19:37] multiple versions of a 3D text design
[19:37] multiple versions of a 3D text design for the word Pixar.
[19:39] for the word Pixar.
[19:39] for the word Pixar. It is a similar workflow, just with
[19:41] It is a similar workflow, just with
[19:41] It is a similar workflow, just with different prompts.
[19:42] different prompts.
[19:42] different prompts. I run the workflow and got four
[19:44] I run the workflow and got four
[19:44] I run the workflow and got four different versions. Some look really
[19:46] different versions. Some look really
[19:46] different versions. Some look really great, while some look more like an
[19:48] great, while some look more like an
[19:48] great, while some look more like an older style. But with the right prompt,
[19:50] older style. But with the right prompt,
[19:50] older style. But with the right prompt, it can create some really cool designs.
[19:53] it can create some really cool designs.
[19:53] it can create some really cool designs. As long as you are not trying to make
[19:54] As long as you are not trying to make
[19:54] As long as you are not trying to make images too realistic, because that is
[19:57] images too realistic, because that is
[19:57] images too realistic, because that is where it starts to fail more. So, we
[19:59] where it starts to fail more. So, we
[19:59] where it starts to fail more. So, we covered different things you can do with
[20:00] covered different things you can do with
[20:00] covered different things you can do with text to image, and you should now have a
[20:02] text to image, and you should now have a
[20:02] text to image, and you should now have a good idea of what it can do with simple
[20:04] good idea of what it can do with simple
[20:04] good idea of what it can do with simple text. Now, let's see what it can do with
[20:06] text. Now, let's see what it can do with
[20:06] text. Now, let's see what it can do with an image, and how we can edit an image.
[20:09] an image, and how we can edit an image.
[20:09] an image, and how we can edit an image. You can use this workflow for single
[20:10] You can use this workflow for single
[20:10] You can use this workflow for single image editing, and one use case that
[20:13] image editing, and one use case that
[20:13] image editing, and one use case that looked interesting to me was this one,
[20:15] looked interesting to me was this one,
[20:15] looked interesting to me was this one, where I have some text in a certain art
[20:16] where I have some text in a certain art
[20:16] where I have some text in a certain art style, and I want to change that text.
[20:19] style, and I want to change that text.
[20:19] style, and I want to change that text. So, instead of the word love, I want to
[20:21] So, instead of the word love, I want to
[20:21] So, instead of the word love, I want to have the word Pixar, and I run the
[20:22] have the word Pixar, and I run the
[20:23] have the word Pixar, and I run the workflow. And look at that, I got text
[20:25] workflow. And look at that, I got text
[20:25] workflow. And look at that, I got text in a very similar style, but with my
[20:27] in a very similar style, but with my
[20:27] in a very similar style, but with my word, just like I asked. How cool is
[20:29] word, just like I asked. How cool is
[20:29] word, just like I asked. How cool is that? Let me try a longer word now, like
[20:32] that? Let me try a longer word now, like
[20:32] that? Let me try a longer word now, like comfy, and also change the color to
[20:34] comfy, and also change the color to
[20:34] comfy, and also change the color to pink. And this one worked, too. So, for
[20:37] pink. And this one worked, too. So, for
[20:37] pink. And this one worked, too. So, for design work, this can be quite useful.
[20:40] design work, this can be quite useful.
[20:40] design work, this can be quite useful. Let me try a different image now, like
[20:42] Let me try a different image now, like
[20:42] Let me try a different image now, like this illustration of the bunny. I want
[20:44] this illustration of the bunny. I want
[20:44] this illustration of the bunny. I want to replace the color of the hat and make
[20:46] to replace the color of the hat and make
[20:46] to replace the color of the hat and make it red.
[20:48] it red.
[20:48] it red. It did replace the hat, but it also
[20:50] It did replace the hat, but it also
[20:50] It did replace the hat, but it also changed some other things in the image,
[20:52] changed some other things in the image,
[20:52] changed some other things in the image, so it was not that accurate. Maybe a
[20:54] so it was not that accurate. Maybe a
[20:54] so it was not that accurate. Maybe a more detailed prompt can help. Let me
[20:57] more detailed prompt can help. Let me
[20:57] more detailed prompt can help. Let me put the bunny on top of a mountain now
[20:59] put the bunny on top of a mountain now
[20:59] put the bunny on top of a mountain now and see if that works. And this is the
[21:01] and see if that works. And this is the
[21:01] and see if that works. And this is the result. It looks quite good. It can do
[21:03] result. It looks quite good. It can do
[21:03] result. It looks quite good. It can do realistic images sometimes, but it can
[21:06] realistic images sometimes, but it can
[21:06] realistic images sometimes, but it can fail more often with those. So, I
[21:08] fail more often with those. So, I
[21:08] fail more often with those. So, I suggest using it more for illustrations
[21:10] suggest using it more for illustrations
[21:10] suggest using it more for illustrations and design. The next use case can also
[21:12] and design. The next use case can also
[21:12] and design. The next use case can also be useful. I have here this sketch of a
[21:14] be useful. I have here this sketch of a
[21:14] be useful. I have here this sketch of a house, something like an architect might
[21:16] house, something like an architect might
[21:16] house, something like an architect might create, and then we can turn that sketch
[21:18] create, and then we can turn that sketch
[21:18] create, and then we can turn that sketch into a 3D render or a photo-like image.
[21:22] into a 3D render or a photo-like image.
[21:22] into a 3D render or a photo-like image. If we check the before and after, it
[21:24] If we check the before and after, it
[21:24] If we check the before and after, it actually kept those lines quite
[21:26] actually kept those lines quite
[21:26] actually kept those lines quite accurately and really well, better than
[21:28] accurately and really well, better than
[21:28] accurately and really well, better than I expected. So, if you have good
[21:30] I expected. So, if you have good
[21:30] I expected. So, if you have good prompts, you can get good results. Then
[21:32] prompts, you can get good results. Then
[21:32] prompts, you can get good results. Then I had another idea for creating 3D
[21:34] I had another idea for creating 3D
[21:34] I had another idea for creating 3D designs from flat illustrations. So,
[21:36] designs from flat illustrations. So,
[21:36] designs from flat illustrations. So, this workflow does something like that.
[21:39] this workflow does something like that.
[21:39] this workflow does something like that. You can see that the fox and the ground
[21:41] You can see that the fox and the ground
[21:41] You can see that the fox and the ground are all flat, and I want them to look
[21:43] are all flat, and I want them to look
[21:43] are all flat, and I want them to look more 3D while keeping the original
[21:45] more 3D while keeping the original
[21:45] more 3D while keeping the original design. If I check the before and after,
[21:48] design. If I check the before and after,
[21:48] design. If I check the before and after, it actually did a pretty good job. Like
[21:50] it actually did a pretty good job. Like
[21:50] it actually did a pretty good job. Like I told you before, I add a lot of nodes
[21:53] I told you before, I add a lot of nodes
[21:53] I told you before, I add a lot of nodes in the workflows, and each one is
[21:55] in the workflows, and each one is
[21:55] in the workflows, and each one is adapted for that specific workflow, so
[21:57] adapted for that specific workflow, so
[21:57] adapted for that specific workflow, so you can learn from them. It is useful to
[21:59] you can learn from them. It is useful to
[21:59] you can learn from them. It is useful to check how the sizes influence the
[22:01] check how the sizes influence the
[22:01] check how the sizes influence the generation time, so you know what to
[22:03] generation time, so you know what to
[22:03] generation time, so you know what to expect, how kitchen attention can speed
[22:05] expect, how kitchen attention can speed
[22:05] expect, how kitchen attention can speed up generation, how lower VRAM cards can
[22:08] up generation, how lower VRAM cards can
[22:08] up generation, how lower VRAM cards can struggle more with image editing than
[22:10] struggle more with image editing than
[22:10] struggle more with image editing than with text to image, and so on. And now,
[22:13] with text to image, and so on. And now,
[22:13] with text to image, and so on. And now, with the new info notes, they do not
[22:15] with the new info notes, they do not
[22:15] with the new info notes, they do not take up so much space, and you can read
[22:17] take up so much space, and you can read
[22:17] take up so much space, and you can read them anytime or delete them anytime. You
[22:20] them anytime or delete them anytime. You
[22:20] them anytime or delete them anytime. You can also use multiple images at once for
[22:22] can also use multiple images at once for
[22:22] can also use multiple images at once for editing. In this case, I have a mug, but
[22:25] editing. In this case, I have a mug, but
[22:25] editing. In this case, I have a mug, but since we know realistic images do not
[22:27] since we know realistic images do not
[22:27] since we know realistic images do not work as well as illustrations, I still
[22:29] work as well as illustrations, I still
[22:29] work as well as illustrations, I still wanted to show you what works and what
[22:31] wanted to show you what works and what
[22:31] wanted to show you what works and what does not. Then here is the logo. I added
[22:34] does not. Then here is the logo. I added
[22:34] does not. Then here is the logo. I added a prompt that describes what I wanted to
[22:36] a prompt that describes what I wanted to
[22:36] a prompt that describes what I wanted to create.
[22:38] create.
[22:38] create. And the result is this one, like an
[22:39] And the result is this one, like an
[22:39] And the result is this one, like an advertising image with that mug and
[22:41] advertising image with that mug and
[22:41] advertising image with that mug and extra text. But since the mug is
[22:44] extra text. But since the mug is
[22:44] extra text. But since the mug is realistic, it got a strange texture, and
[22:47] realistic, it got a strange texture, and
[22:47] realistic, it got a strange texture, and that rarely improves with a new seed.
[22:49] that rarely improves with a new seed.
[22:49] that rarely improves with a new seed. If I zoom in, you can see it has that
[22:52] If I zoom in, you can see it has that
[22:52] If I zoom in, you can see it has that textured pattern that I do not like, and
[22:54] textured pattern that I do not like, and
[22:54] textured pattern that I do not like, and that is the reason I do not use it for
[22:56] that is the reason I do not use it for
[22:56] that is the reason I do not use it for realistic images. Even though I got some
[22:58] realistic images. Even though I got some
[22:58] realistic images. Even though I got some nice text to image results in certain
[23:00] nice text to image results in certain
[23:00] nice text to image results in certain cases, we still have Create 2 for that.
[23:03] cases, we still have Create 2 for that.
[23:03] cases, we still have Create 2 for that. And the last workflow can be useful for
[23:05] And the last workflow can be useful for
[23:05] And the last workflow can be useful for creating something like a social media
[23:07] creating something like a social media
[23:07] creating something like a social media pack with different sizes and ratios.
[23:10] pack with different sizes and ratios.
[23:10] pack with different sizes and ratios. I have here a product photo. It is not
[23:12] I have here a product photo. It is not
[23:12] I have here a product photo. It is not real. I do not have money for my own
[23:14] real. I do not have money for my own
[23:14] real. I do not have money for my own branded sneakers, but it is nice to play
[23:16] branded sneakers, but it is nice to play
[23:16] branded sneakers, but it is nice to play around. This is the prompt I used, and
[23:19] around. This is the prompt I used, and
[23:19] around. This is the prompt I used, and here I added nodes so it creates three
[23:21] here I added nodes so it creates three
[23:22] here I added nodes so it creates three different sizes, from square to portrait
[23:24] different sizes, from square to portrait
[23:24] different sizes, from square to portrait and landscape. So in this case, it will
[23:27] and landscape. So in this case, it will
[23:27] and landscape. So in this case, it will generate three images, and each image
[23:29] generate three images, and each image
[23:29] generate three images, and each image has its own ratio. That way, you can
[23:32] has its own ratio. That way, you can
[23:32] has its own ratio. That way, you can create more complex workflows that
[23:34] create more complex workflows that
[23:34] create more complex workflows that already generate the sizes you need. So
[23:36] already generate the sizes you need. So
[23:36] already generate the sizes you need. So in this episode, I tried to cover as
[23:38] in this episode, I tried to cover as
[23:38] in this episode, I tried to cover as many use cases as I could for text to
[23:40] many use cases as I could for text to
[23:40] many use cases as I could for text to image and image editing, and I hope you
[23:43] image and image editing, and I hope you
[23:43] image and image editing, and I hope you enjoyed the tutorial.
[23:45] enjoyed the tutorial.
[23:45] enjoyed the tutorial. That's all for today. A big thank you to
[23:47] That's all for today. A big thank you to
[23:47] That's all for today. A big thank you to all the legends, everyone who joined the
[23:49] all the legends, everyone who joined the
[23:49] all the legends, everyone who joined the channel membership, and everyone who
[23:51] channel membership, and everyone who
[23:51] channel membership, and everyone who donated to support the channel. I hope
[23:53] donated to support the channel. I hope
[23:53] donated to support the channel. I hope you enjoyed the video. If you did, leave
[23:55] you enjoyed the video. If you did, leave
[23:56] you enjoyed the video. If you did, leave a like and a comment to help with the
[23:57] a like and a comment to help with the
[23:57] a like and a comment to help with the YouTube algorithm. Thanks for watching,
[24:00] YouTube algorithm. Thanks for watching,
[24:00] YouTube algorithm. Thanks for watching, and have a great day.
[24:12] >> [music]
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-ohr2xvsg` — delete when done._
