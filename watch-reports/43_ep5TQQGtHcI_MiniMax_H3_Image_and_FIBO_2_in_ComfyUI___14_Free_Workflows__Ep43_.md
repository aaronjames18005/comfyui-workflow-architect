[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-o3qr9foo
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=ep5TQQGtHcI
- **Title:** MiniMax H3 Image and FIBO 2 in ComfyUI | 14 Free Workflows (Ep43)
- **Uploader:** pixaroma
- **Duration:** 21:47 (1307.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 374 segments (via captions (en-US, manual, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en-US, manual, unknown)._

```
[00:00] Change a single thing in your image with FIBO 2.
[00:03] Generate a 4K image on your own computer.
[00:06] But when I asked MiniMax H3 Image to remove a window,
[00:09] it just closed the shutters, and it only worked when
[00:12] my prompt also said what goes in its place.
[00:15] We will test them all, and see what each
[00:17] model does well, and where it struggles.
[00:20] Old versions show red nodes with these workflows,
[00:23] so before you open them, please check two things.
[00:27] MiniMax H3 Image needs ComfyUI 0.45 or newer,
[00:32] because that is the first version with its nodes.
[00:34] For the Pixaroma nodes you just need the latest version,
[00:37] and the update steps are on the help page, with the link in the description.
[00:43] In the description you have a free download
[00:45] with all the workflows of this episode.
[00:47] Inside there are two folders, with the name of a model on each,
[00:51] and a third folder called Media Inputs with the images I use in this video.
[00:55] Copy those images into your ComfyUI input folder,
[00:59] so every workflow opens with its image in place.
[01:02] The notes are the same as in Episode 42.
[01:04] Download Models tells you which files you need and where
[01:07] they go, How to Use gives you the steps,
[01:10] and Run Times shows how long each Run took on my computer.
[01:14] The blue nodes with a number are the ones
[01:16] you change, and you can leave the rest.
[01:21] You may ask how this is different from the P-H3 LoRA from Episode 42.
[01:25] That one was made by Pruna on top of the H3 video model,
[01:29] and this one is the image model that MiniMax made itself.
[01:32] In my tests it was a little better than the LoRA,
[01:35] and what I like most is that it can generate 4K images.
[01:39] So you still see small pores in the skin when you zoom in.
[01:43] For me, it also has a better license than FIBO 2,
[01:46] which is free only for personal and non-commercial use.
[01:50] With H3 Image, some countries are not covered by default,
[01:54] like the ones in Europe, so there you ask MiniMax for a
[01:57] license first, and mine was approved within minutes.
[02:01] If you already have a license for MiniMax H3 video,
[02:04] you still need to ask again, because H3 Image is
[02:07] a separate model with its own license.
[02:10] You can open the license from the Download Models
[02:12] note, so read what it says for your country.
[02:15] But it needs better prompting, because in an edit you
[02:17] have to tell it what is there, and what is not.
[02:22] I wanted to see the two models side by side, so I gave them the same prompts.
[02:27] The P-H3 LoRA from Episode 42 is on the left,
[02:30] H3 Image is on the right, and each one keeps the size
[02:33] from its own workflow, so I zoom in on the same area for you.
[02:37] I start with a person.
[02:39] She is a baker in an orange apron,
[02:41] so look at her skin, at her hands, and at the words on the apron.
[02:45] Both wrote every word right, on the apron and on the board behind her.
[02:50] H3 Image made the bigger image, so when I zoom in
[02:53] on her face, you see small pores in the skin.
[02:56] Next is a three D illustration.
[02:58] It shows Pixa as an explorer in a jungle, and neither model knows
[03:02] my bunny, so it comes only from the words in the prompt.
[03:05] Both have the hat, the backpack and the map,
[03:09] and the P-H3 bunny also has whiskers, which the prompt did not ask for.
[03:13] After that comes an ad for a perfume bottle, so this time you read the text.
[03:17] Both spelled every word right, and the P-H3 LoRA wrote Pixa bigger on the glass.
[03:23] Then I gave both the same edit, where the woman in the
[03:26] red dress moves to a snowy street, and her face and her
[03:29] dress should stay the same, so that is where you look.
[03:32] Both kept her face, her pose and the red dress,
[03:35] and H3 Image added big snowflakes that fall in front of her.
[03:40] Now let me go quickly through the seven workflows for this model.
[03:44] I will not show every step here, because I explain the
[03:46] same kind of workflows step by step in the FIBO 2 part.
[03:50] You need three files, and the Download Models note has a button for each.
[03:55] I begin with text to image.
[03:57] You write a long description, and the words that you want in the
[04:00] image go in double quotes, like Pixa and Bakery on her apron.
[04:04] I use the largest size in the list,
[04:06] because MiniMax says this model works best at that size.
[04:10] The first Run is slower, because the models load.
[04:13] After that it took about twenty seconds for me.
[04:16] And this is the result.
[04:17] The words on the apron and on the chalkboard
[04:20] are spelled right, even the small ones.
[04:22] Always look at your image at full size before you use it.
[04:26] The next workflow writes the long prompt for you, from a short idea.
[04:30] It also needs MiniMax's prompt expander.
[04:33] My idea is a recipe card for butter croissants,
[04:37] and this is what I got in about a minute.
[04:39] The idea names no ingredients, so the expander made up that list.
[04:43] Thanks to the testers on Discord, I also know that the small text in these
[04:47] images can come out as letters that look real, but that you cannot read.
[04:51] So I added a rule to the expander,
[04:53] and after that the text came out readable in every test.
[04:56] The spelling can still be wrong, so when some words really matter,
[05:00] put them in your idea exactly as you want them, inside double quotes.
[05:06] I have this portrait of a woman in a cafe,
[05:09] with rain outside, and I want a snowy winter evening and a different sweater.
[05:14] So in the third workflow the model gets an image
[05:17] from you, and your prompt says what to change.
[05:20] In the prompt, Picture 1 in brackets points at your image.
[05:24] You start with the change, you describe what is new,
[05:27] and at the end you name what must stay, like her face and her pose.
[05:31] It is a long prompt, but a short one did not work for me.
[05:35] With a single line the rain stayed,
[05:37] or the snow ended up inside the cafe, on her hair.
[05:41] That is what I mean by better prompting.
[05:44] It took about half a minute, and her face stayed the same
[05:47] when I tried, but the street behind her changed a little,
[05:50] because the model generates the whole image again.
[05:53] The fourth workflow takes two images,
[05:55] so the woman in the red dress gets this leather jacket.
[05:58] In some results her face looked a few years
[06:00] older, so compare it with the original.
[06:03] And the fifth one combines different things, so I have a terrace in Greece,
[06:07] the woman with red hair, an orange cat, and a cap with Pixa on it.
[06:12] The place goes first, because the first image gives the ratio,
[06:16] and then each image gets a single clear job in the prompt.
[06:19] Everything came through when I tried, and the word on the cap was spelled
[06:23] right, but her face came out a little different from her photo.
[06:29] All the edits so far generate the whole image again,
[06:32] so the last two workflows change only an area,
[06:35] and they keep the rest of your image as it is.
[06:38] In the first of them you draw a box on Sketch Pixaroma,
[06:41] only that area goes through the model, and then it is pasted back.
[06:45] So I draw a box around the wicker armchair,
[06:48] and I ask for a dark green leather one.
[06:50] It just takes about ten seconds.
[06:53] And away from the box, nothing changed.
[06:56] The other workflow does the same with a brush, for when a box is too simple.
[07:00] I painted over the window and its shutters, and my prompt says to
[07:03] remove them, so the plain white wall continues in their place.
[07:07] That last part is what makes it work.
[07:10] When I wrote only remove the window, the model just closed
[07:13] the shutters, or it generated the window again.
[07:16] So to remove something, you tell this model what is there instead.
[07:22] The second model in this episode works in a very different way.
[07:26] It is called FIBO 2, and it is made by Bria AI.
[07:30] It was trained on long, structured descriptions written
[07:34] as JSON, so a list with every object,
[07:36] the light, the camera, and the words that appear in the image.
[07:40] It seems good at following the prompt, and it may be easier to edit with.
[07:44] The images are about one megapixel,
[07:46] because that is the size this model was trained for.
[07:50] But it has no free commercial license, so let me be clear about that part.
[07:54] The model is free for personal and non-commercial use.
[07:58] To use the images commercially, you need a license from Bria,
[08:02] and you have their pricing link in the description.
[08:06] Now you may wonder what JSON is, and if you have to write it yourself.
[08:11] You do not.
[08:11] A helper does it for you.
[08:13] JSON is just a way to write a list so that a program can read it,
[08:16] with a name on each line, like lighting or camera, and next to it what it holds.
[08:22] Writing that by hand takes a long time,
[08:24] so in these workflows a small helper model writes it from your short idea.
[08:29] For an edit, the helper also looks at your image.
[08:32] It follows the instructions that Bria published
[08:34] in their open toolkit, so thank you, Bria.
[08:37] You never have to change the JSON, but you can always read it.
[08:40] I will show you why that helps.
[08:42] The helper took between fifteen and twenty seconds for me,
[08:46] but when you change only the seed, it does not write again.
[08:51] So let me go to the first workflow for FIBO
[08:53] 2, and this time I will show every step.
[08:56] You need four files for it,
[08:58] and the Download Models note has a button for each.
[09:01] The model goes into a new folder that you call fibo2, inside diffusion models.
[09:06] Then there are the text encoders, the first for the
[09:08] model itself, and the other is the JSON helper.
[09:11] The VAE is the same file as in our FLUX 2 workflows, so you may have it.
[09:17] You write your idea right here, in AI Prompt Pixaroma.
[09:21] A single line is enough, so you say who it is,
[09:24] what they do, where they are, and what the light is like.
[09:28] My idea is a close-up portrait of a smiling woman who pours maple syrup on
[09:32] a stack of pancakes, with a white mug that says Pixa beside the plate.
[09:37] The word for the mug is in double quotes.
[09:39] For the size you have five buttons, and all of them are about one
[09:43] megapixel, so what you really choose here is the aspect ratio.
[09:47] I will use 3:4, the vertical shape.
[09:50] The seed is the last thing you set.
[09:53] F repeats the same image, and R gives you a new image with every Run.
[09:57] Then I click Run.
[09:59] The helper writes the JSON first,
[10:01] and you can read it in the box under your idea.
[10:03] The image itself was ready in about two seconds.
[10:06] And this is the result.
[10:08] The helper filled in everything I did not say, like the kitchen,
[10:11] her clothes and the plate, so read the JSON when a detail matters to you.
[10:16] A tester on Discord got a bottle with its cork still
[10:19] in, and the syrup poured right through it.
[10:21] When I added just the words open bottle, the helper wrote a cork
[10:25] stopper, partially open, and the cork stayed in all four images.
[10:30] Her longer words worked, from an uncapped open glass bottle
[10:33] with the lid removed, and the cork was gone in all four.
[10:37] This Turbo model changes very little with a new seed,
[10:40] so for a different image you change a few words in the idea.
[10:44] Busy scenes are harder for this model.
[10:46] In a wide flower shop I got a vase that floated in the
[10:49] air, and her legs came out too short for her body.
[10:52] So now I keep the subject close and the room calm.
[10:56] And you can leave the formula as it is.
[11:00] This is the same pancake idea,
[11:03] generated with the full model, which is called Dev.
[11:06] It is one more file in the same folder, and it uses fifty steps instead of four.
[11:12] An image took over twenty seconds for me,
[11:14] so it is a lot slower, but now you really get different
[11:17] images, with a new pose and a new kitchen each time.
[11:21] The small details also looked a bit finer when I tried.
[11:24] So you can use Turbo to try ideas, and when an idea works you generate it here.
[11:30] Sometimes the image is almost right,
[11:33] and you only want to change a single thing in it.
[11:35] The third workflow generates the image from your idea first, like before.
[11:40] Then a second AI Prompt node looks at that image and at your change,
[11:45] and it writes an edit JSON, so the model changes only that part.
[11:49] I left the seed on F, so the first image stays the same while you try changes.
[11:53] For the change I just wrote, change the pancakes to waffles.
[11:57] Now I will run it.
[11:59] And when you drag across Image Compare, only the pancakes are different.
[12:03] For me, this is easier than writing a long edit prompt.
[12:06] I make a single change at a time, so I can see what it did.
[12:09] And do not add words like keep everything else the same,
[12:13] because then the model can generate the whole frame again.
[12:16] A new change took over twenty-five seconds for me,
[12:19] because the first image is not generated again.
[12:24] The same edit mode also works on your own image.
[12:27] Here I have the woman with red hair in a mustard t-shirt.
[12:31] I ask for a white t-shirt with small orange Pixa letters on the chest.
[12:35] You choose the image in Load Image Mini, and you write the change in AI Prompt.
[12:40] Then you run it.
[12:41] The changed image was ready about four seconds after the helper finished,
[12:45] and her face, her hair and the wall behind her stayed the same.
[12:49] The word small is there for a reason, because on my first try
[12:52] the letters were so big that the edge of the image cut them.
[12:56] Now removing things needs the same care as before.
[13:00] On the terrace image, I wrote only remove the window and its shutters.
[13:04] In one result the window became a dark hole,
[13:07] and in another one the blue door next to it was gone too.
[13:10] With the full sentence, so the plain white wall continues in their place,
[13:15] the wall was clean in all four of my images, and the door stayed where it was.
[13:20] So you say what is there instead,
[13:22] and you read the JSON to see if something is missing.
[13:25] The result stays at about one megapixel,
[13:27] so for a bigger image you use the last two workflows.
[13:33] Now let me show you what this model does with the
[13:35] red dress and the leather jacket from before.
[13:38] I loaded the same two images on purpose, so you can compare the models,
[13:42] with the person in the first loader and the jacket in the second.
[13:45] Then you write a short sentence that names both images.
[13:48] The tag is different here, so you write image 1 and image 2.
[13:53] Then I click Run, and the helper looks at both images before it writes the JSON.
[13:57] And this is the result.
[13:59] She wore the jacket the right way when I
[14:01] tried, with both arms inside the sleeves.
[14:04] The result is about one megapixel,
[14:06] so it is much smaller than what you get from H3 Image.
[14:10] A tester on Discord found a case where it
[14:12] goes wrong, with a man seen from behind.
[14:15] So I tried it with an image of a man that I generated.
[14:18] FIBO 2 put the front of the jacket on his back,
[14:21] with the zipper and the pockets, in all four of my images.
[14:24] With the same plain words, H3 Image gave him the back of the jacket by itself.
[14:30] Her fix was to describe the back in the sentence you write,
[14:33] so the jacket is shown strictly from the back view,
[14:35] with a solid leather back panel and no zipper or front pockets visible.
[14:40] With her words in my sentence,
[14:42] FIBO 2 gave him the back of the jacket in all four.
[14:45] It is still not exact, because her words asked for a solid back,
[14:49] and on each of them you can see a seam that runs down the middle.
[14:53] In three of them his grey hood covers the collar.
[14:56] So when the person is seen from behind,
[14:58] do what she did and describe the back of the jacket in your sentence.
[15:04] Here is the terrace with a new armchair again, and this time FIBO 2 made it.
[15:09] Now let me show you how the box method works, because both models use it.
[15:13] The model has no mask input, so the workflow does the masking around it.
[15:17] You draw a box on Sketch Pixaroma, and the box becomes a mask.
[15:22] Inpaint Crop cuts out that area with some of the image
[15:24] around it, and then it makes that area bigger.
[15:27] The model changes only that piece,
[15:29] and Inpaint Stitch pastes it back with a soft edge.
[15:33] So I delete my demo box.
[15:34] I draw a new one around the wicker armchair.
[15:37] Then I write the change, and the helper writes the edit JSON.
[15:41] It sees only the area that was cut out, so you name only what is inside the box.
[15:46] With H3 Image, a prompt that named the armchair and the
[15:50] plant outside the box made the model paint a second armchair
[15:53] and a plant on the wall, inside the box.
[15:56] Away from the box your image did not change at all,
[15:59] and it kept its own size, so this is how you edit
[16:01] an image that is bigger than one megapixel.
[16:04] A side table went away with plain words,
[16:07] but for the window you say again what is there instead.
[16:12] A box is not always enough, so the last workflow
[16:15] lets you do the same with a brush.
[16:17] It opens with no mask, because a painted mask is saved
[16:20] on your computer, not inside the workflow file.
[16:23] So you always paint the mask first.
[16:25] On Inpaint Crop I click Open mask editor,
[16:28] I paint over the window, both shutters and the ledge above it, and I save.
[16:33] Now the workflow is ready, so you can run it.
[16:35] The window is gone, about three seconds after the helper finished.
[16:40] Paint a little more than the thing itself,
[16:42] because only the painted part goes back into your image.
[16:45] Without a mask, the whole image goes through the model and comes back changed,
[16:49] and with H3 Image that also removed the blue door and the wall light.
[16:54] For me, FIBO 2 was easier to work with, but because of the license I
[16:58] probably cannot use it much, so I will stick with other edit models.
[17:05] You may want to know how these two compare with the models
[17:07] from older episodes, so I made a small comparison.
[17:10] I used the same three scenes on five models,
[17:13] and I wrote each prompt in the style that works best for that model.
[17:17] Each model ran in the workflow from its own episode.
[17:20] Krea 2 is from Episode 24, MOSS is from Episode 40,
[17:24] and then there is the P-H3 LoRA from Episode 42.
[17:28] H3 Image and FIBO 2 are the last two.
[17:31] The newer models make much bigger images.
[17:34] I show them all at the same size, so you compare the look and not the pixels.
[17:38] When I zoom in, it is the same area on each one.
[17:42] Every model got the same shape, I generated four images
[17:45] with each one, and I show you the best of the four.
[17:48] The first prompt is a person.
[17:50] It is the baker in the orange apron, so here you look at
[17:53] the skin, at the hands, and at the words on her apron.
[17:57] Every model wrote Pixa and Bakery on the apron, and Fresh Bread on the board.
[18:02] FIBO 2 framed her wider, and she holds the hot tray
[18:06] with bare hands, where the others gave her cloths.
[18:09] The second prompt is a three D illustration,
[18:11] with Pixa as an explorer who has a backpack and a map, in a sunny jungle.
[18:16] None of these models knows my bunny,
[18:18] so look at how much of the description is in the image.
[18:21] In every image I got the hat, the backpack
[18:24] and the map, and the bunny stands on a log.
[18:27] FIBO 2 made the bunny smaller,
[18:30] in a wider shot, and it looks more like a real soft toy.
[18:34] The third prompt is an ad for a perfume bottle,
[18:36] so read the letters on it, the big ones and the small ones.
[18:40] I checked the letters, and every model got them right,
[18:43] the big title, Pixa on the glass, and the small line at the bottom.
[18:47] Krea 2 put the title on two lines, and FIBO 2 cut the bottle like a gem.
[18:53] You can find the exact prompts on the episode page, next to the workflows.
[18:58] For editing, I picked five models too.
[19:01] H3 Image and FIBO 2 are here again, next to the P-H3 LoRA from Episode
[19:06] 42, FLUX 3 Klein from Episode 39, and Qwen Image 2.1 from Episode 36.
[19:13] They all get the same image and the same task.
[19:16] First the woman in the red dress moves to a snowy street,
[19:20] and her face and her dress should stay the same, so that is where you look.
[19:24] Every model kept her pose, with a hand on her hip, and the red dress.
[19:29] H3 Image and FIBO 2 added big snowflakes that fall in front of her.
[19:34] Then the bunny explorer goes into a sunny jungle,
[19:37] and the bunny should stay as it is.
[19:38] The P-H3 LoRA turned the bunny to face the front and made it
[19:42] smaller, and the others kept it turned a little to the side.
[19:45] And last, the balloon letters that spell love
[19:48] have to spell Pixa, in the same balloon style.
[19:51] Every model spelled Pixa right,
[19:53] in orange balloon letters like the ones in the original.
[19:56] You have the episode of each model on the screen,
[19:59] so you know where to find its workflow.
[20:01] So pause the video, compare them, and see what works for the images you make.
[20:06] Both models have limits, and I want you to see them before the end.
[20:10] With H3 Image, I got a second armchair you can see through,
[20:13] and a face that looked a few years older after I combined two of my images.
[20:18] An edit also generates the whole image again,
[20:21] so your background can change a little.
[20:23] And when you ask to remove something, it can stay.
[20:26] FIBO 2 stays at about one megapixel,
[20:29] so small figures that are far away come out soft.
[20:32] Busy scenes gave me things floating in the air,
[20:35] and a jacket can end up the wrong way around.
[20:38] The helpers also make things up.
[20:40] So read what the helper wrote, generate a few images,
[20:43] and look at them at full size, because you can
[20:45] easily miss small mistakes in a preview.
[20:50] And that was all fourteen workflows to generate,
[20:53] edit, and combine images with MiniMax H3 Image and FIBO 2.
[20:58] You can download all the workflows for free, the link is in the description.
[21:02] If this episode helped you, a like or a hype
[21:04] in the first week helps the channel a lot.
[21:06] And if you'd like to support the channel,
[21:08] you can become a member with the Join button.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-o3qr9foo` — delete when done._
