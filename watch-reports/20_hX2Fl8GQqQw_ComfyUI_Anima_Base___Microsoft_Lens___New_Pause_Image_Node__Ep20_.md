[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-xu5lg_1x
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=hX2Fl8GQqQw
- **Title:** ComfyUI Anima Base & Microsoft Lens + New Pause Image Node (Ep20)
- **Uploader:** pixaroma
- **Duration:** 17:05 (1025.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 896 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Welcome to another episode. Today, I
[00:02] Welcome to another episode. Today, I
[00:02] Welcome to another episode. Today, I have a model for anime fans called Anima
[00:04] have a model for anime fans called Anima
[00:04] have a model for anime fans called Anima Base and also a new image model from
[00:07] Base and also a new image model from
[00:07] Base and also a new image model from Microsoft called Lens plus new nodes
[00:10] Microsoft called Lens plus new nodes
[00:10] Microsoft called Lens plus new nodes like pause image and other cool updates.
[00:14] like pause image and other cool updates.
[00:14] like pause image and other cool updates. Before we start, we need to update some
[00:16] Before we start, we need to update some
[00:16] Before we start, we need to update some things. Update Easy Installer to get the
[00:19] things. Update Easy Installer to get the
[00:19] things. Update Easy Installer to get the latest Pixel Roma nodes or update them
[00:22] latest Pixel Roma nodes or update them
[00:22] latest Pixel Roma nodes or update them from the manager.
[00:23] from the manager.
[00:23] from the manager. Then you need to update Comfy UI also
[00:26] Then you need to update Comfy UI also
[00:26] Then you need to update Comfy UI also because the new models only work with
[00:28] because the new models only work with
[00:28] because the new models only work with updated Comfy UI nodes.
[00:30] updated Comfy UI nodes.
[00:30] updated Comfy UI nodes. After you do that, you can start Comfy
[00:32] After you do that, you can start Comfy
[00:32] After you do that, you can start Comfy UI in desktop or browser mode. You might
[00:35] UI in desktop or browser mode. You might
[00:35] UI in desktop or browser mode. You might have noticed that when you started it,
[00:36] have noticed that when you started it,
[00:36] have noticed that when you started it, Pixel Roma nodes are now fully migrated
[00:39] Pixel Roma nodes are now fully migrated
[00:39] Pixel Roma nodes are now fully migrated to nodes two.
[00:40] to nodes two.
[00:40] to nodes two. That means they should work with both
[00:42] That means they should work with both
[00:42] That means they should work with both the classic version and the nodes two
[00:44] the classic version and the nodes two
[00:44] the classic version and the nodes two version. They might just look a little
[00:46] version. They might just look a little
[00:46] version. They might just look a little different in nodes two since some things
[00:48] different in nodes two since some things
[00:48] different in nodes two since some things could not be adapted to look the same.
[00:51] could not be adapted to look the same.
[00:51] could not be adapted to look the same. Also, remember, even if you updated,
[00:53] Also, remember, even if you updated,
[00:53] Also, remember, even if you updated, your browser can keep the cache from old
[00:55] your browser can keep the cache from old
[00:55] your browser can keep the cache from old nodes and that might break the node
[00:57] nodes and that might break the node
[00:57] nodes and that might break the node preview. So, you need to use control
[01:00] preview. So, you need to use control
[01:00] preview. So, you need to use control plus shift plus R a few times.
[01:03] plus shift plus R a few times.
[01:03] plus shift plus R a few times. I also put an announcement about this
[01:05] I also put an announcement about this
[01:05] I also put an announcement about this because many of my nodes use JavaScript
[01:07] because many of my nodes use JavaScript
[01:07] because many of my nodes use JavaScript and the browser keeps that cache. So, if
[01:10] and the browser keeps that cache. So, if
[01:10] and the browser keeps that cache. So, if a node is missing buttons or it looks
[01:12] a node is missing buttons or it looks
[01:12] a node is missing buttons or it looks strange, try those methods for clearing
[01:14] strange, try those methods for clearing
[01:14] strange, try those methods for clearing the cache first. Then you can get the
[01:17] the cache first. Then you can get the
[01:17] the cache first. Then you can get the free workflows for today from Discord or
[01:19] free workflows for today from Discord or
[01:19] free workflows for today from Discord or GitHub and I will start with a simple
[01:21] GitHub and I will start with a simple
[01:21] GitHub and I will start with a simple Anima workflow first. We need three
[01:24] Anima workflow first. We need three
[01:24] Anima workflow first. We need three models for this workflow. I put all the
[01:26] models for this workflow. I put all the
[01:26] models for this workflow. I put all the nodes in one color so you can find them
[01:28] nodes in one color so you can find them
[01:28] nodes in one color so you can find them easily and on the left, each node shows
[01:31] easily and on the left, each node shows
[01:31] easily and on the left, each node shows what model it needs. We need the Anima
[01:34] what model it needs. We need the Anima
[01:34] what model it needs. We need the Anima Base model which goes in diffusion
[01:36] Base model which goes in diffusion
[01:36] Base model which goes in diffusion models and I created an Anima folder
[01:39] models and I created an Anima folder
[01:39] models and I created an Anima folder there to keep things organized.
[01:41] there to keep things organized.
[01:41] there to keep things organized. Then for the clip, it uses this Qwen
[01:44] Then for the clip, it uses this Qwen
[01:44] Then for the clip, it uses this Qwen model and you place it in the text
[01:46] model and you place it in the text
[01:46] model and you place it in the text encoders folder.
[01:48] encoders folder.
[01:48] encoders folder. For the VAE, it uses this Qwen VAE model
[01:51] For the VAE, it uses this Qwen VAE model
[01:51] For the VAE, it uses this Qwen VAE model and that goes in the VAE folder. So, you
[01:54] and that goes in the VAE folder. So, you
[01:54] and that goes in the VAE folder. So, you just click the download button, then go
[01:56] just click the download button, then go
[01:56] just click the download button, then go to the Comfy UI folder and look for
[01:59] to the Comfy UI folder and look for
[01:59] to the Comfy UI folder and look for models, then diffusion models. Here, I
[02:03] models, then diffusion models. Here, I
[02:03] models, then diffusion models. Here, I created that Anima folder and placed the
[02:05] created that Anima folder and placed the
[02:05] created that Anima folder and placed the model inside.
[02:07] model inside.
[02:07] model inside. In the models folder, you will also find
[02:09] In the models folder, you will also find
[02:09] In the models folder, you will also find the other model folders, like text
[02:11] the other model folders, like text
[02:11] the other model folders, like text encoders and VAE.
[02:13] encoders and VAE.
[02:13] encoders and VAE. After that, press the R key to refresh
[02:16] After that, press the R key to refresh
[02:16] After that, press the R key to refresh the node definition, and then the model
[02:18] the node definition, and then the model
[02:18] the node definition, and then the model should appear in the list, so you can
[02:20] should appear in the list, so you can
[02:20] should appear in the list, so you can select it in the node.
[02:22] select it in the node.
[02:22] select it in the node. Same for the other two nodes. They
[02:24] Same for the other two nodes. They
[02:24] Same for the other two nodes. They should already be selected if you have
[02:25] should already be selected if you have
[02:25] should already be selected if you have the same models and folders. Then the
[02:28] the same models and folders. Then the
[02:28] the same models and folders. Then the workflow is simple, like many other
[02:30] workflow is simple, like many other
[02:30] workflow is simple, like many other workflows we used so far.
[02:32] workflows we used so far.
[02:32] workflows we used so far. You can remove the Pixai resolution node
[02:34] You can remove the Pixai resolution node
[02:34] You can remove the Pixai resolution node if you want and input the values
[02:36] if you want and input the values
[02:36] if you want and input the values manually, but I like to use it since it
[02:38] manually, but I like to use it since it
[02:38] manually, but I like to use it since it lets me change the ratio and size really
[02:40] lets me change the ratio and size really
[02:40] lets me change the ratio and size really fast.
[02:41] fast.
[02:41] fast. By default, it uses sizes that work well
[02:44] By default, it uses sizes that work well
[02:44] By default, it uses sizes that work well with this model, since this model is
[02:46] with this model, since this model is
[02:46] with this model, since this model is similar to the old SDXL models we used
[02:49] similar to the old SDXL models we used
[02:49] similar to the old SDXL models we used back in the day.
[02:50] back in the day.
[02:50] back in the day. It accepts both positive and negative
[02:52] It accepts both positive and negative
[02:52] It accepts both positive and negative prompts, and you will see it is more
[02:54] prompts, and you will see it is more
[02:54] prompts, and you will see it is more like a keyword-based prompt, written in
[02:57] like a keyword-based prompt, written in
[02:57] like a keyword-based prompt, written in a certain way so the model can
[02:58] a certain way so the model can
[02:58] a certain way so the model can understand it. So, let me run the
[03:01] understand it. So, let me run the
[03:01] understand it. So, let me run the workflow.
[03:02] workflow.
[03:02] workflow. You can see it depends on the prompts,
[03:04] You can see it depends on the prompts,
[03:04] You can see it depends on the prompts, but you can get really nice anime
[03:06] but you can get really nice anime
[03:06] but you can get really nice anime illustrations with this model. What do
[03:08] illustrations with this model. What do
[03:08] illustrations with this model. What do you think?
[03:10] you think?
[03:10] you think? Let me try a different ratio to see how
[03:12] Let me try a different ratio to see how
[03:12] Let me try a different ratio to see how this works. So, for a portrait, I got
[03:15] this works. So, for a portrait, I got
[03:15] this works. So, for a portrait, I got this image, which looks quite nice. It
[03:18] this image, which looks quite nice. It
[03:18] this image, which looks quite nice. It is also an uncensored model.
[03:20] is also an uncensored model.
[03:20] is also an uncensored model. If we go back to the Pixai Roma node, I
[03:22] If we go back to the Pixai Roma node, I
[03:22] If we go back to the Pixai Roma node, I added this read more button, so you can
[03:25] added this read more button, so you can
[03:25] added this read more button, so you can go to the actual model page and learn
[03:27] go to the actual model page and learn
[03:27] go to the actual model page and learn more about it. You can see Circle Stone
[03:29] more about it. You can see Circle Stone
[03:29] more about it. You can see Circle Stone Labs released this model.
[03:31] Labs released this model.
[03:31] Labs released this model. If we scroll down, I used some of these
[03:33] If we scroll down, I used some of these
[03:33] If we scroll down, I used some of these settings in this K sampler, but you can
[03:36] settings in this K sampler, but you can
[03:36] settings in this K sampler, but you can see different settings give different
[03:37] see different settings give different
[03:37] see different settings give different results, depending on what style you are
[03:40] results, depending on what style you are
[03:40] results, depending on what style you are after. So, you can try some of those
[03:42] after. So, you can try some of those
[03:42] after. So, you can try some of those settings here in the K sampler to see
[03:44] settings here in the K sampler to see
[03:44] settings here in the K sampler to see how they look and what style you like,
[03:46] how they look and what style you like,
[03:46] how they look and what style you like, since this is more about personal taste.
[03:48] since this is more about personal taste.
[03:48] since this is more about personal taste. For prompting, you get better results if
[03:51] For prompting, you get better results if
[03:51] For prompting, you get better results if you prompt this way. Use lowercase
[03:53] you prompt this way. Use lowercase
[03:53] you prompt this way. Use lowercase words. This is what they recommend
[03:55] words. This is what they recommend
[03:55] words. This is what they recommend adding to each positive prompt for
[03:57] adding to each positive prompt for
[03:57] adding to each positive prompt for better results, and you can use this in
[03:59] better results, and you can use this in
[03:59] better results, and you can use this in the negative prompt.
[04:01] the negative prompt.
[04:01] the negative prompt. You can also see how to organize the
[04:03] You can also see how to organize the
[04:03] You can also see how to organize the tags.
[04:04] tags.
[04:04] tags. For safety tags, you can use safe if you
[04:07] For safety tags, you can use safe if you
[04:07] For safety tags, you can use safe if you want safe generations without any
[04:09] want safe generations without any
[04:09] want safe generations without any sensitive illustrations. Since, like I
[04:12] sensitive illustrations. Since, like I
[04:12] sensitive illustrations. Since, like I said, it is an uncensored model.
[04:15] said, it is an uncensored model.
[04:15] said, it is an uncensored model. And if you use artists, you need to put
[04:17] And if you use artists, you need to put
[04:17] And if you use artists, you need to put the at in front.
[04:19] the at in front.
[04:19] the at in front. So, basically, you can just keep the
[04:21] So, basically, you can just keep the
[04:21] So, basically, you can just keep the first part and add keywords for what you
[04:23] first part and add keywords for what you
[04:23] first part and add keywords for what you want. But you know I am lazy when it
[04:25] want. But you know I am lazy when it
[04:25] want. But you know I am lazy when it comes to prompts, and I like easy ways
[04:27] comes to prompts, and I like easy ways
[04:27] comes to prompts, and I like easy ways to do things. So, instead of typing a
[04:29] to do things. So, instead of typing a
[04:29] to do things. So, instead of typing a lot of keywords, I can use a Gemma 4
[04:32] lot of keywords, I can use a Gemma 4
[04:32] lot of keywords, I can use a Gemma 4 workflow or Chat GPT or Gemini to create
[04:36] workflow or Chat GPT or Gemini to create
[04:36] workflow or Chat GPT or Gemini to create prompts for me.
[04:38] prompts for me.
[04:38] prompts for me. I talked about this model in episode 18
[04:40] I talked about this model in episode 18
[04:40] I talked about this model in episode 18 if you want to learn more. So, what I
[04:42] if you want to learn more. So, what I
[04:42] if you want to learn more. So, what I did was change the formula.
[04:44] did was change the formula.
[04:44] did was change the formula. I gave Chat GPT the model page and asked
[04:46] I gave Chat GPT the model page and asked
[04:46] I gave Chat GPT the model page and asked it to look at how they prompt and create
[04:48] it to look at how they prompt and create
[04:48] it to look at how they prompt and create a formula for me. So, you can adapt the
[04:50] a formula for me. So, you can adapt the
[04:50] a formula for me. So, you can adapt the formula how you want.
[04:52] formula how you want.
[04:52] formula how you want. Now, I can just put a short prompt in
[04:54] Now, I can just put a short prompt in
[04:54] Now, I can just put a short prompt in natural language, and when I generate
[04:56] natural language, and when I generate
[04:56] natural language, and when I generate it, it will use the Gemma model and the
[04:59] it, it will use the Gemma model and the
[04:59] it, it will use the Gemma model and the formula to generate the prompt for me.
[05:02] formula to generate the prompt for me.
[05:02] formula to generate the prompt for me. The result is in that format, and you
[05:03] The result is in that format, and you
[05:04] The result is in that format, and you can easily copy the prompt. So, let's
[05:06] can easily copy the prompt. So, let's
[05:06] can easily copy the prompt. So, let's say I change the short prompt to
[05:08] say I change the short prompt to
[05:08] say I change the short prompt to something else. Now, when I generate, I
[05:11] something else. Now, when I generate, I
[05:11] something else. Now, when I generate, I get a different prompt that I can copy.
[05:14] get a different prompt that I can copy.
[05:14] get a different prompt that I can copy. Then I can go to my Anima workflow and
[05:16] Then I can go to my Anima workflow and
[05:16] Then I can go to my Anima workflow and replace the prompt there. Now, when I
[05:18] replace the prompt there. Now, when I
[05:19] replace the prompt there. Now, when I run it, I get that new illustration. It
[05:21] run it, I get that new illustration. It
[05:21] run it, I get that new illustration. It looks quite nice and dynamic.
[05:24] looks quite nice and dynamic.
[05:24] looks quite nice and dynamic. But if you have more VRAM and you do not
[05:26] But if you have more VRAM and you do not
[05:26] But if you have more VRAM and you do not want to keep switching workflows, then
[05:28] want to keep switching workflows, then
[05:28] want to keep switching workflows, then you can try this workflow that has both
[05:30] you can try this workflow that has both
[05:30] you can try this workflow that has both workflows combined.
[05:32] workflows combined.
[05:32] workflows combined. Basically, I just copied and pasted that
[05:34] Basically, I just copied and pasted that
[05:34] Basically, I just copied and pasted that Gemma workflow here, and then I
[05:36] Gemma workflow here, and then I
[05:36] Gemma workflow here, and then I connected the result to go to the Anima
[05:38] connected the result to go to the Anima
[05:38] connected the result to go to the Anima workflow here.
[05:40] workflow here.
[05:40] workflow here. So, now I can add a short prompt here,
[05:42] So, now I can add a short prompt here,
[05:42] So, now I can add a short prompt here, and when I run it, it first generates
[05:44] and when I run it, it first generates
[05:44] and when I run it, it first generates the prompt with Gemma. Then that prompt
[05:46] the prompt with Gemma. Then that prompt
[05:46] the prompt with Gemma. Then that prompt is used in the animal workflow, and we
[05:49] is used in the animal workflow, and we
[05:49] is used in the animal workflow, and we get our generation.
[05:51] get our generation.
[05:51] get our generation. So, it is easy to get nice illustrations
[05:53] So, it is easy to get nice illustrations
[05:53] So, it is easy to get nice illustrations this way, and you can adapt the formula
[05:55] this way, and you can adapt the formula
[05:55] this way, and you can adapt the formula for your needs.
[05:56] for your needs.
[05:56] for your needs. And if you want, you can add the Pixel
[05:58] And if you want, you can add the Pixel
[05:58] And if you want, you can add the Pixel Roma resolution node, and just connect
[06:00] Roma resolution node, and just connect
[06:00] Roma resolution node, and just connect with to width and height to height.
[06:03] with to width and height to height.
[06:03] with to width and height to height. Then, you can choose a new ratio and run
[06:05] Then, you can choose a new ratio and run
[06:05] Then, you can choose a new ratio and run it, and you get a generation in that
[06:07] it, and you get a generation in that
[06:07] it, and you get a generation in that ratio.
[06:08] ratio.
[06:08] ratio. Keep in mind that for text generate
[06:10] Keep in mind that for text generate
[06:10] Keep in mind that for text generate node, you need to change the seed if you
[06:12] node, you need to change the seed if you
[06:12] node, you need to change the seed if you want a different prompt, or it will keep
[06:14] want a different prompt, or it will keep
[06:14] want a different prompt, or it will keep using the same prompt. So now, with seed
[06:17] using the same prompt. So now, with seed
[06:17] using the same prompt. So now, with seed two, we got a different prompt. And if I
[06:19] two, we got a different prompt. And if I
[06:19] two, we got a different prompt. And if I run it again, you can see it did not
[06:21] run it again, you can see it did not
[06:21] run it again, you can see it did not generate with Gemma. It will just
[06:23] generate with Gemma. It will just
[06:23] generate with Gemma. It will just generate again with the same prompt, so
[06:26] generate again with the same prompt, so
[06:26] generate again with the same prompt, so it is faster that way.
[06:27] it is faster that way.
[06:28] it is faster that way. Let me show you a new node I added
[06:29] Let me show you a new node I added
[06:29] Let me show you a new node I added called version check Pixel Roma. As the
[06:32] called version check Pixel Roma. As the
[06:32] called version check Pixel Roma. As the name says, this simple node is just
[06:35] name says, this simple node is just
[06:35] name says, this simple node is just informative.
[06:36] informative.
[06:36] informative. It shows you what version of Comfy UI
[06:38] It shows you what version of Comfy UI
[06:38] It shows you what version of Comfy UI you have, what front end you are using,
[06:41] you have, what front end you are using,
[06:41] you have, what front end you are using, whether you are using legacy nodes or
[06:43] whether you are using legacy nodes or
[06:43] whether you are using legacy nodes or nodes two, and also what a Pixel Roma
[06:45] nodes two, and also what a Pixel Roma
[06:45] nodes two, and also what a Pixel Roma version you have.
[06:47] version you have.
[06:47] version you have. It also includes a copy button and a
[06:49] It also includes a copy button and a
[06:49] It also includes a copy button and a refresh button.
[06:50] refresh button.
[06:50] refresh button. So, if you click copy, you can paste
[06:52] So, if you click copy, you can paste
[06:52] So, if you click copy, you can paste that information on Discord or GitHub
[06:54] that information on Discord or GitHub
[06:54] that information on Discord or GitHub when you have issues, making it easier
[06:56] when you have issues, making it easier
[06:56] when you have issues, making it easier for people to know what setup you have.
[06:59] for people to know what setup you have.
[06:59] for people to know what setup you have. And if you click this legacy button and
[07:01] And if you click this legacy button and
[07:01] And if you click this legacy button and then press reload, it will switch to
[07:03] then press reload, it will switch to
[07:03] then press reload, it will switch to nodes two.
[07:04] nodes two.
[07:05] nodes two. Like I said, I finished the migration,
[07:07] Like I said, I finished the migration,
[07:07] Like I said, I finished the migration, and now it should work even when that is
[07:09] and now it should work even when that is
[07:09] and now it should work even when that is enabled.
[07:10] enabled.
[07:10] enabled. You can see some things are different.
[07:12] You can see some things are different.
[07:12] You can see some things are different. The interface is different, and many
[07:14] The interface is different, and many
[07:14] The interface is different, and many other custom nodes still do not work
[07:16] other custom nodes still do not work
[07:16] other custom nodes still do not work with nodes two yet, even though mine do.
[07:19] with nodes two yet, even though mine do.
[07:19] with nodes two yet, even though mine do. So, if I run the workflow, you can see
[07:21] So, if I run the workflow, you can see
[07:21] So, if I run the workflow, you can see it still works in this version.
[07:24] it still works in this version.
[07:24] it still works in this version. And I can change it back to legacy, so
[07:25] And I can change it back to legacy, so
[07:26] And I can change it back to legacy, so now I am back on the original version.
[07:28] now I am back on the original version.
[07:28] now I am back on the original version. Just keep in mind that nodes two are a
[07:30] Just keep in mind that nodes two are a
[07:30] Just keep in mind that nodes two are a little bigger, so you end up with larger
[07:32] little bigger, so you end up with larger
[07:32] little bigger, so you end up with larger nodes.
[07:33] nodes.
[07:33] nodes. You can resize them again to fit your
[07:34] You can resize them again to fit your
[07:34] You can resize them again to fit your workflow, but it is something to keep in
[07:36] workflow, but it is something to keep in
[07:36] workflow, but it is something to keep in mind.
[07:37] mind.
[07:37] mind. Let me move to the next workflow, which
[07:40] Let me move to the next workflow, which
[07:40] Let me move to the next workflow, which also lets you upscale an image after you
[07:42] also lets you upscale an image after you
[07:42] also lets you upscale an image after you generate it. You might have noticed that
[07:44] generate it. You might have noticed that
[07:44] generate it. You might have noticed that I like to play with colors for different
[07:46] I like to play with colors for different
[07:46] I like to play with colors for different nodes, and I just made coloring nodes
[07:48] nodes, and I just made coloring nodes
[07:48] nodes, and I just made coloring nodes much easier now. So, right click on a
[07:51] much easier now. So, right click on a
[07:51] much easier now. So, right click on a node, select Pixel Roma node colors, and
[07:54] node, select Pixel Roma node colors, and
[07:54] node, select Pixel Roma node colors, and now this window opens on the side. You
[07:56] now this window opens on the side. You
[07:56] now this window opens on the side. You can hover over a color to preview it, or
[07:59] can hover over a color to preview it, or
[07:59] can hover over a color to preview it, or you can click on a color and see it live
[08:01] you can click on a color and see it live
[08:01] you can click on a color and see it live on the node. So, now it is much easier
[08:03] on the node. So, now it is much easier
[08:03] on the node. So, now it is much easier to choose your favorite color. Plus, I
[08:06] to choose your favorite color. Plus, I
[08:06] to choose your favorite color. Plus, I added a bunch of favorite slots where
[08:08] added a bunch of favorite slots where
[08:08] added a bunch of favorite slots where you can save your favorite colors. Just
[08:10] you can save your favorite colors. Just
[08:10] you can save your favorite colors. Just press save, and it will save that color
[08:13] press save, and it will save that color
[08:13] press save, and it will save that color for later use.
[08:14] for later use.
[08:14] for later use. So, let's say I select another color,
[08:16] So, let's say I select another color,
[08:16] So, let's say I select another color, and I want to use that one. Now, I can
[08:18] and I want to use that one. Now, I can
[08:18] and I want to use that one. Now, I can save it. And if you want a different
[08:20] save it. And if you want a different
[08:20] save it. And if you want a different color and use save again, it will
[08:22] color and use save again, it will
[08:22] color and use save again, it will replace that color. You also have a
[08:24] replace that color. You also have a
[08:24] replace that color. You also have a reset colors button here.
[08:26] reset colors button here.
[08:26] reset colors button here. So, now I can select that color from
[08:28] So, now I can select that color from
[08:28] So, now I can select that color from favorites. Another thing you can do is
[08:30] favorites. Another thing you can do is
[08:30] favorites. Another thing you can do is pick a custom color. I can move this
[08:33] pick a custom color. I can move this
[08:33] pick a custom color. I can move this color picker for the title bar color,
[08:35] color picker for the title bar color,
[08:35] color picker for the title bar color, and this one for the body color, or
[08:37] and this one for the body color, or
[08:37] and this one for the body color, or click on some ready-made swatches.
[08:40] click on some ready-made swatches.
[08:40] click on some ready-made swatches. When you find something you like, you
[08:42] When you find something you like, you
[08:42] When you find something you like, you can apply those colors. You can also
[08:44] can apply those colors. You can also
[08:44] can apply those colors. You can also copy any existing node color, then go to
[08:47] copy any existing node color, then go to
[08:47] copy any existing node color, then go to a new node and paste that color. You can
[08:50] a new node and paste that color. You can
[08:50] a new node and paste that color. You can do the same for groups. You can select
[08:52] do the same for groups. You can select
[08:52] do the same for groups. You can select multiple nodes and apply the same colors
[08:54] multiple nodes and apply the same colors
[08:54] multiple nodes and apply the same colors to all selected nodes.
[08:56] to all selected nodes.
[08:56] to all selected nodes. So, let me reset them to a gray color,
[08:59] So, let me reset them to a gray color,
[08:59] So, let me reset them to a gray color, and let me show you how this workflow
[09:00] and let me show you how this workflow
[09:00] and let me show you how this workflow works.
[09:02] works.
[09:02] works. The first part is the animal workflow,
[09:04] The first part is the animal workflow,
[09:04] The first part is the animal workflow, and then here is a new node I made
[09:06] and then here is a new node I made
[09:06] and then here is a new node I made called pause image Pixel Roma. The
[09:08] called pause image Pixel Roma. The
[09:08] called pause image Pixel Roma. The purpose of this node is to pause the
[09:10] purpose of this node is to pause the
[09:10] purpose of this node is to pause the image there before it continues to
[09:12] image there before it continues to
[09:12] image there before it continues to upscale or do other things in the
[09:14] upscale or do other things in the
[09:14] upscale or do other things in the workflow. So, now if I run the workflow,
[09:17] workflow. So, now if I run the workflow,
[09:17] workflow. So, now if I run the workflow, it will generate the image and stop
[09:19] it will generate the image and stop
[09:19] it will generate the image and stop here. If I do not like it, I can
[09:21] here. If I do not like it, I can
[09:21] here. If I do not like it, I can regenerate the image. The seed has
[09:23] regenerate the image. The seed has
[09:23] regenerate the image. The seed has changed, since this works only with
[09:25] changed, since this works only with
[09:25] changed, since this works only with random seeds. If the seed is fixed,
[09:28] random seeds. If the seed is fixed,
[09:28] random seeds. If the seed is fixed, regenerate will give you the same image.
[09:31] regenerate will give you the same image.
[09:31] regenerate will give you the same image. If you like this image, you can save it
[09:33] If you like this image, you can save it
[09:33] If you like this image, you can save it to the output. You can see the name of
[09:35] to the output. You can see the name of
[09:35] to the output. You can see the name of the saved image. You can also click open
[09:37] the saved image. You can also click open
[09:37] the saved image. You can also click open to see it bigger.
[09:39] to see it bigger.
[09:39] to see it bigger. You can also copy the image if you need
[09:41] You can also copy the image if you need
[09:41] You can also copy the image if you need it somewhere else in the workflow. And
[09:43] it somewhere else in the workflow. And
[09:43] it somewhere else in the workflow. And when you are ready to continue with the
[09:44] when you are ready to continue with the
[09:44] when you are ready to continue with the workflow, you click the continue button.
[09:47] workflow, you click the continue button.
[09:47] workflow, you click the continue button. And it will only continue from this
[09:49] And it will only continue from this
[09:49] And it will only continue from this image forward. It will not run the
[09:51] image forward. It will not run the
[09:51] image forward. It will not run the workflow again until you press the run
[09:53] workflow again until you press the run
[09:53] workflow again until you press the run button.
[09:54] button.
[09:54] button. That way, we can do only the upscale
[09:57] That way, we can do only the upscale
[09:57] That way, we can do only the upscale part. For the upscale node, you can
[09:59] part. For the upscale node, you can
[09:59] part. For the upscale node, you can change the resolution to something
[10:01] change the resolution to something
[10:01] change the resolution to something bigger depending on how much VRAM you
[10:03] bigger depending on how much VRAM you
[10:03] bigger depending on how much VRAM you have.
[10:04] have.
[10:04] have. For the model, you can choose from
[10:06] For the model, you can choose from
[10:06] For the model, you can choose from different models depending on how much
[10:07] different models depending on how much
[10:07] different models depending on how much VRAM you have. But, I talked more about
[10:10] VRAM you have. But, I talked more about
[10:10] VRAM you have. But, I talked more about this in episode 5, so make sure you
[10:12] this in episode 5, so make sure you
[10:12] this in episode 5, so make sure you check that video.
[10:13] check that video.
[10:14] check that video. Now, for some reason, it was really slow
[10:16] Now, for some reason, it was really slow
[10:16] Now, for some reason, it was really slow for me. Probably because I had too many
[10:18] for me. Probably because I had too many
[10:18] for me. Probably because I had too many models loaded in memory already, and I
[10:21] models loaded in memory already, and I
[10:21] models loaded in memory already, and I did not use any attention mode. So, let
[10:23] did not use any attention mode. So, let
[10:23] did not use any attention mode. So, let me cancel this and close ComfyUI.
[10:27] me cancel this and close ComfyUI.
[10:27] me cancel this and close ComfyUI. Here, when you start, instead of a
[10:29] Here, when you start, instead of a
[10:29] Here, when you start, instead of a normal start, you can start with Sage
[10:32] normal start, you can start with Sage
[10:32] normal start, you can start with Sage attention or Flash attention to speed
[10:34] attention or Flash attention to speed
[10:34] attention or Flash attention to speed things up. If you do not have it
[10:36] things up. If you do not have it
[10:36] things up. If you do not have it installed, you can click install.
[10:38] installed, you can click install.
[10:38] installed, you can click install. For example, let me install Flash
[10:41] For example, let me install Flash
[10:41] For example, let me install Flash attention. Everything is green, so it is
[10:44] attention. Everything is green, so it is
[10:44] attention. Everything is green, so it is supported for me. But, depending on your
[10:46] supported for me. But, depending on your
[10:46] supported for me. But, depending on your computer, some options might not be
[10:48] computer, some options might not be
[10:48] computer, some options might not be supported. So, I let it finish, and now
[10:51] supported. So, I let it finish, and now
[10:51] supported. So, I let it finish, and now I have that new button where I can start
[10:53] I have that new button where I can start
[10:53] I have that new button where I can start ComfyUI with Flash attention.
[10:56] ComfyUI with Flash attention.
[10:56] ComfyUI with Flash attention. You can see here it says using Flash
[10:58] You can see here it says using Flash
[10:58] You can see here it says using Flash attention.
[11:00] attention.
[11:00] attention. Then, in this workflow, for attention
[11:02] Then, in this workflow, for attention
[11:03] Then, in this workflow, for attention mode, I can select either Sage attention
[11:06] mode, I can select either Sage attention
[11:06] mode, I can select either Sage attention if I started with Sage attention or
[11:08] if I started with Sage attention or
[11:08] if I started with Sage attention or Flash attention in my case.
[11:10] Flash attention in my case.
[11:10] Flash attention in my case. Let me test this one and run it again.
[11:13] Let me test this one and run it again.
[11:13] Let me test this one and run it again. The workflow runs and stops here. If you
[11:15] The workflow runs and stops here. If you
[11:15] The workflow runs and stops here. If you do not want it to stop, you can use pass
[11:18] do not want it to stop, you can use pass
[11:18] do not want it to stop, you can use pass mode, and the next time you run it, it
[11:20] mode, and the next time you run it, it
[11:20] mode, and the next time you run it, it will generate the image, pass through
[11:22] will generate the image, pass through
[11:22] will generate the image, pass through it, and then do the upscale.
[11:24] it, and then do the upscale.
[11:24] it, and then do the upscale. This time, the upscale did not get stuck
[11:26] This time, the upscale did not get stuck
[11:26] This time, the upscale did not get stuck and was much faster with that attention
[11:28] and was much faster with that attention
[11:28] and was much faster with that attention mode enabled.
[11:29] mode enabled.
[11:29] mode enabled. For speed, you can see it took 22
[11:31] For speed, you can see it took 22
[11:31] For speed, you can see it took 22 seconds to generate the image and
[11:33] seconds to generate the image and
[11:33] seconds to generate the image and upscale it.
[11:34] upscale it.
[11:34] upscale it. Now, I can compare them by clicking the
[11:36] Now, I can compare them by clicking the
[11:36] Now, I can compare them by clicking the show button. If I select show image two,
[11:40] show button. If I select show image two,
[11:40] show button. If I select show image two, it displays the upscaled version. If I
[11:42] it displays the upscaled version. If I
[11:42] it displays the upscaled version. If I use the left-to-right slider, I can
[11:45] use the left-to-right slider, I can
[11:45] use the left-to-right slider, I can compare the before and after versions.
[11:47] compare the before and after versions.
[11:47] compare the before and after versions. Also, in the updated image compare node,
[11:51] Also, in the updated image compare node,
[11:51] Also, in the updated image compare node, you can now save images directly from
[11:53] you can now save images directly from
[11:53] you can now save images directly from the node. So, now image two is the
[11:55] the node. So, now image two is the
[11:56] the node. So, now image two is the upscaled image coming from the upscaler.
[11:59] upscaled image coming from the upscaler.
[11:59] upscaled image coming from the upscaler. I can click save to output for this
[12:01] I can click save to output for this
[12:01] I can click save to output for this image, and it will be saved to the
[12:03] image, and it will be saved to the
[12:03] image, and it will be saved to the output. Or, I can copy the image if I
[12:05] output. Or, I can copy the image if I
[12:05] output. Or, I can copy the image if I need to paste it somewhere else, or save
[12:08] need to paste it somewhere else, or save
[12:08] need to paste it somewhere else, or save it in a different location on my hard
[12:09] it in a different location on my hard
[12:09] it in a different location on my hard drive. Let me try a 4K resolution to see
[12:13] drive. Let me try a 4K resolution to see
[12:13] drive. Let me try a 4K resolution to see how much time it takes. First, it
[12:15] how much time it takes. First, it
[12:15] how much time it takes. First, it generates the image, and since it was on
[12:17] generates the image, and since it was on
[12:17] generates the image, and since it was on pass mode, it then goes on to upscale
[12:19] pass mode, it then goes on to upscale
[12:20] pass mode, it then goes on to upscale it. For that 4K image, it took 47
[12:23] it. For that 4K image, it took 47
[12:23] it. For that 4K image, it took 47 seconds.
[12:24] seconds.
[12:24] seconds. I did not try Sage attention to see if
[12:26] I did not try Sage attention to see if
[12:26] I did not try Sage attention to see if it is faster, but for the results, you
[12:29] it is faster, but for the results, you
[12:29] it is faster, but for the results, you can see the upscaled version is much
[12:31] can see the upscaled version is much
[12:31] can see the upscaled version is much clearer.
[12:34] So, I can click show two and save that
[12:37] So, I can click show two and save that
[12:37] So, I can click show two and save that image.
[12:38] image.
[12:38] image. And you can see I now have that larger
[12:40] And you can see I now have that larger
[12:40] And you can see I now have that larger image saved there.
[12:42] image saved there.
[12:42] image saved there. So, this upscale workflow can be adapted
[12:44] So, this upscale workflow can be adapted
[12:44] So, this upscale workflow can be adapted to many other workflows, as long as you
[12:46] to many other workflows, as long as you
[12:46] to many other workflows, as long as you have enough VRAM.
[12:48] have enough VRAM.
[12:48] have enough VRAM. Let me move now to a different model.
[12:50] Let me move now to a different model.
[12:50] Let me move now to a different model. The one from Microsoft called Lens. This
[12:53] The one from Microsoft called Lens. This
[12:53] The one from Microsoft called Lens. This workflow also needs three models, but
[12:55] workflow also needs three models, but
[12:55] workflow also needs three models, but they are bigger than the anima model, so
[12:57] they are bigger than the anima model, so
[12:57] they are bigger than the anima model, so it needs more VRAM to run. I do not know
[13:00] it needs more VRAM to run. I do not know
[13:00] it needs more VRAM to run. I do not know exactly how much, since I cannot test on
[13:02] exactly how much, since I cannot test on
[13:02] exactly how much, since I cannot test on smaller graphics cards.
[13:04] smaller graphics cards.
[13:04] smaller graphics cards. So, you download the Lens BF16 model and
[13:07] So, you download the Lens BF16 model and
[13:07] So, you download the Lens BF16 model and place it in the diffusion models folder
[13:09] place it in the diffusion models folder
[13:09] place it in the diffusion models folder inside the Lens folder. For clip, place
[13:12] inside the Lens folder. For clip, place
[13:12] inside the Lens folder. For clip, place it in the text encoders folder. It uses
[13:14] it in the text encoders folder. It uses
[13:14] it in the text encoders folder. It uses this GPT-OSS model.
[13:17] this GPT-OSS model.
[13:17] this GPT-OSS model. For the VAE, it uses a flux two VAE.
[13:21] For the VAE, it uses a flux two VAE.
[13:21] For the VAE, it uses a flux two VAE. To learn more about the model, click
[13:23] To learn more about the model, click
[13:23] To learn more about the model, click here. You can see it is made by
[13:25] here. You can see it is made by
[13:25] here. You can see it is made by Microsoft, and you can read more about
[13:27] Microsoft, and you can read more about
[13:27] Microsoft, and you can read more about what it can do and see example prompts
[13:29] what it can do and see example prompts
[13:29] what it can do and see example prompts that you can test. For resolution, it
[13:32] that you can test. For resolution, it
[13:32] that you can test. For resolution, it can do up to 1440 pixels.
[13:35] can do up to 1440 pixels.
[13:35] can do up to 1440 pixels. So, let me run this.
[13:38] So, let me run this.
[13:38] So, let me run this. You can see here it has some math to be
[13:40] You can see here it has some math to be
[13:40] You can see here it has some math to be compatible with the model and get better
[13:42] compatible with the model and get better
[13:42] compatible with the model and get better results.
[13:43] results.
[13:43] results. It was made by the ComfyUI team and I
[13:45] It was made by the ComfyUI team and I
[13:45] It was made by the ComfyUI team and I just adapted the workflow so it does not
[13:47] just adapted the workflow so it does not
[13:47] just adapted the workflow so it does not use sub graphs and looks less
[13:49] use sub graphs and looks less
[13:49] use sub graphs and looks less complicated and easier to understand.
[13:52] complicated and easier to understand.
[13:52] complicated and easier to understand. Basically, from my understanding, it
[13:54] Basically, from my understanding, it
[13:54] Basically, from my understanding, it uses sizes that are divisible by eight.
[13:57] uses sizes that are divisible by eight.
[13:57] uses sizes that are divisible by eight. Those values are also used here in the
[13:59] Those values are also used here in the
[13:59] Those values are also used here in the model sampling node, so it knows how to
[14:01] model sampling node, so it knows how to
[14:01] model sampling node, so it knows how to shift and get better results.
[14:03] shift and get better results.
[14:03] shift and get better results. Instead of a normal K sampler, it uses
[14:06] Instead of a normal K sampler, it uses
[14:06] Instead of a normal K sampler, it uses sampler custom. I do not really like it,
[14:09] sampler custom. I do not really like it,
[14:09] sampler custom. I do not really like it, but it has more options and gives you
[14:11] but it has more options and gives you
[14:11] but it has more options and gives you more control for customization.
[14:14] more control for customization.
[14:14] more control for customization. And the result is this one. You can see
[14:16] And the result is this one. You can see
[14:16] And the result is this one. You can see it generated at 1440 pixels. The quality
[14:20] it generated at 1440 pixels. The quality
[14:20] it generated at 1440 pixels. The quality is quite good. It tends to be cleaner
[14:23] is quite good. It tends to be cleaner
[14:23] is quite good. It tends to be cleaner and have fewer artifacts. So, it is a
[14:25] and have fewer artifacts. So, it is a
[14:25] and have fewer artifacts. So, it is a good model to have in your collection
[14:27] good model to have in your collection
[14:27] good model to have in your collection for variety.
[14:28] for variety.
[14:28] for variety. You can try bigger images, but for full
[14:31] You can try bigger images, but for full
[14:31] You can try bigger images, but for full HD and above, you might get some
[14:33] HD and above, you might get some
[14:33] HD and above, you might get some duplication because those sizes are
[14:35] duplication because those sizes are
[14:35] duplication because those sizes are larger than the training resolution.
[14:37] larger than the training resolution.
[14:37] larger than the training resolution. I saw these two recommended sizes on
[14:39] I saw these two recommended sizes on
[14:39] I saw these two recommended sizes on their page, so maybe try those to be
[14:41] their page, so maybe try those to be
[14:41] their page, so maybe try those to be safe since they mentioned support up to
[14:44] safe since they mentioned support up to
[14:44] safe since they mentioned support up to 1440 pixels.
[14:46] 1440 pixels.
[14:46] 1440 pixels. The duration was half a minute for that
[14:48] The duration was half a minute for that
[14:48] The duration was half a minute for that one, and some workflows might not work
[14:50] one, and some workflows might not work
[14:50] one, and some workflows might not work with flash attention. So, for landscape
[14:52] with flash attention. So, for landscape
[14:52] with flash attention. So, for landscape and portrait, you might want to reduce 2
[14:54] and portrait, you might want to reduce 2
[14:55] and portrait, you might want to reduce 2 megapixels to 1.5 or something similar.
[14:58] megapixels to 1.5 or something similar.
[14:58] megapixels to 1.5 or something similar. Let me delete this save image node, and
[15:00] Let me delete this save image node, and
[15:00] Let me delete this save image node, and instead, I will add a pause image node.
[15:04] instead, I will add a pause image node.
[15:04] instead, I will add a pause image node. I will run the workflow once, and that
[15:06] I will run the workflow once, and that
[15:06] I will run the workflow once, and that will stop the workflow here.
[15:08] will stop the workflow here.
[15:08] will stop the workflow here. Now, let me add an image crop node here,
[15:11] Now, let me add an image crop node here,
[15:11] Now, let me add an image crop node here, and I will change the size so it is a
[15:13] and I will change the size so it is a
[15:13] and I will change the size so it is a perfect full HD crop. Then, I will add
[15:16] perfect full HD crop. Then, I will add
[15:16] perfect full HD crop. Then, I will add another pause image node here, so you
[15:18] another pause image node here, so you
[15:18] another pause image node here, so you can continue if you want with multiple
[15:20] can continue if you want with multiple
[15:20] can continue if you want with multiple edits after that.
[15:21] edits after that.
[15:22] edits after that. So, now all I have to do is click
[15:23] So, now all I have to do is click
[15:24] So, now all I have to do is click continue and it will run only the crop
[15:26] continue and it will run only the crop
[15:26] continue and it will run only the crop part until it hits the second pause
[15:28] part until it hits the second pause
[15:28] part until it hits the second pause image node. Now, I get the real full HD
[15:31] image node. Now, I get the real full HD
[15:31] image node. Now, I get the real full HD size and I can save that image if I
[15:34] size and I can save that image if I
[15:34] size and I can save that image if I want.
[15:35] want.
[15:35] want. I can change the ratio,
[15:37] I can change the ratio,
[15:37] I can change the ratio, then click continue and it will do only
[15:40] then click continue and it will do only
[15:40] then click continue and it will do only that new ratio.
[15:42] that new ratio.
[15:42] that new ratio. I can try a square ratio, click continue
[15:46] I can try a square ratio, click continue
[15:46] I can try a square ratio, click continue and get only that.
[15:48] and get only that.
[15:48] and get only that. So, now it is much easier to edit things
[15:50] So, now it is much easier to edit things
[15:50] So, now it is much easier to edit things without running the entire workflow.
[15:52] without running the entire workflow.
[15:52] without running the entire workflow. I hope you find this node helpful.
[15:55] I hope you find this node helpful.
[15:55] I hope you find this node helpful. Another update, not sure if I showed you
[15:57] Another update, not sure if I showed you
[15:57] Another update, not sure if I showed you already, is the image resize node.
[16:00] already, is the image resize node.
[16:00] already, is the image resize node. There are a lot of new options here,
[16:02] There are a lot of new options here,
[16:02] There are a lot of new options here, similar to the load image node.
[16:07] I can crop from here if I want and when
[16:09] I can crop from here if I want and when
[16:09] I can crop from here if I want and when I click continue, it does only that
[16:11] I click continue, it does only that
[16:11] I click continue, it does only that part.
[16:14] I can choose scale and it will make it
[16:16] I can choose scale and it will make it
[16:16] I can choose scale and it will make it bigger, but like in Photoshop, it just
[16:19] bigger, but like in Photoshop, it just
[16:19] bigger, but like in Photoshop, it just scales it up. There is no AI involved.
[16:22] scales it up. There is no AI involved.
[16:22] scales it up. There is no AI involved. You can also use pad to get extra color
[16:25] You can also use pad to get extra color
[16:25] You can also use pad to get extra color on the sides for in painting.
[16:29] You can change the color used for that
[16:31] You can change the color used for that
[16:31] You can change the color used for that and you can add it to the top, bottom,
[16:33] and you can add it to the top, bottom,
[16:33] and you can add it to the top, bottom, or left side, too.
[16:35] or left side, too.
[16:35] or left side, too. And that pretty much covers everything I
[16:37] And that pretty much covers everything I
[16:37] And that pretty much covers everything I had to show for this episode.
[16:42] >> That is all for today. Thank you legends
[16:44] >> That is all for today. Thank you legends
[16:44] >> That is all for today. Thank you legends and everyone who subscribed to the
[16:46] and everyone who subscribed to the
[16:46] and everyone who subscribed to the membership. I hope you enjoyed [music]
[16:48] membership. I hope you enjoyed [music]
[16:48] membership. I hope you enjoyed [music] today's video with the anime and lens
[16:51] today's video with the anime and lens
[16:51] today's video with the anime and lens models. Leave a like and a comment to
[16:53] models. Leave a like and a comment to
[16:54] models. Leave a like and a comment to help with the YouTube algorithm. Have a
[16:56] help with the YouTube algorithm. Have a
[16:56] help with the YouTube algorithm. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-xu5lg_1x` — delete when done._
