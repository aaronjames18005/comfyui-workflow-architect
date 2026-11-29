[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-f04_1r99
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=tchpgNCneQo
- **Title:** Pruna P-H3 Image in ComfyUI | MiniMax H3 for 4K Images & Edits (Ep42)
- **Uploader:** pixaroma
- **Duration:** 27:44 (1664.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 459 segments (via captions (en-US, manual, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en-US, manual, unknown)._

```
[00:00] Generate 4K images, edit your photos with one sentence,
[00:04] and put your characters in any scene.
[00:06] In today's episode, I have eighteen workflows for P-H3
[00:10] Image, a new image model built on MiniMax H3.
[00:14] We will test them all, and see what it does well, and where it struggles.
[00:19] Before you start, check your versions.
[00:22] Double-click the canvas, and add Version Check.
[00:27] It shows the versions you have.
[00:29] These workflows need ComfyUI 0.44 or newer,
[00:34] and Pixaroma 1.4.250 or newer.
[00:38] ComfyUI 0.44 is the first version with the P-H3
[00:43] Image nodes, so on an older version, they show red.
[00:47] An older version needs an update.
[00:49] The Pixaroma help page has the update steps, for every kind of install.
[00:55] Let's look at what every workflow in this episode has in common.
[01:00] When you download the workflows, you get a zip.
[01:03] Unzip it.
[01:04] Put the Episode 42 workflows folder in ComfyUI, then user, default, workflows.
[01:11] That's where ComfyUI looks for your workflows.
[01:14] Inside it, open Media Inputs, and copy all the images
[01:18] into ComfyUI's input folder, not into a subfolder.
[01:22] Then each workflow opens with its demo images,
[01:25] so you can test it first, and then try your own.
[01:28] In ComfyUI, the workflows are in Workflows,
[01:31] on the left, in the Episode 42 folder.
[01:35] Let's open workflow one.
[01:37] P-H3 Image comes from Pruna.
[01:39] It's MiniMax H3, the video model from Episode
[01:42] 41, turned into an image model by one LoRA.
[01:46] Every workflow has these buttons.
[01:49] Open Download Models first.
[01:51] The H3 model goes in diffusion models, in an h3 folder.
[01:56] Create the folder if you don't have it.
[01:58] It's the same file as in Episode 41, so you may already have it.
[02:02] The P-H3 Image LoRA goes in loras, also in an h3 folder.
[02:07] It's the part that makes images.
[02:09] The text encoder goes in text encoders,
[02:12] and the VAE in the VAE folder.
[02:15] These two are made for P-H3 Image,
[02:17] so they are different files from the ones in Episode 41.
[02:21] Then restart ComfyUI, or press R to refresh the lists.
[02:26] Because it's built on H3, the MiniMax H3 license applies.
[02:31] I explained it in Episode 41.
[02:33] Read the license, and check what it says for your country.
[02:37] The link is in the description.
[02:39] How to Use has the steps and the tips.
[02:42] Nodes Info says what each node does,
[02:45] and Run Times, how long it takes.
[02:48] All the times are from my card, with twenty-four gigabytes.
[02:52] The first Run takes longer, because ComfyUI loads the models from your disk.
[02:57] Two of our testers ran all the workflows on cards with sixteen gigabytes.
[03:02] With sixty-four gigabytes of system memory, their times were close to mine.
[03:07] With thirty-two, the models loaded again on every
[03:10] Run, and each Run took about four times as long.
[03:14] The colors tell you what each node is for.
[03:16] Orange nodes load the models.
[03:19] Blue nodes are the ones you change, numbered in order.
[03:22] Green nodes do the work, and the red one saves.
[03:25] All eighteen work this way, so from here
[03:28] on, we go straight to what each one does.
[03:32] With this workflow, you write a prompt,
[03:35] and you get an eight megapixel image in about twenty seconds.
[03:39] Step one is the prompt.
[03:41] The demo prompt describes the whole image.
[03:45] Start with the kind of image, like a soft three D render, or a product photo.
[03:50] Then describe the subject and what it does,
[03:53] the place and the light, and the camera settings at the end.
[03:57] Words that should appear in the image go
[03:59] in double quotes, like these two labels.
[04:02] And skip words like masterpiece or best quality.
[04:06] Describe what you want to see instead.
[04:08] Step two is the size.
[04:10] From one megapixel at the top to eight at the
[04:13] bottom, each size comes in three shapes.
[04:16] The labels mark the usual ones, like Full HD, 2K and 4K.
[04:22] Step three is the seed.
[04:25] F keeps the same image every Run, and R makes a new one.
[04:29] There are only eight steps, with no C F G and no
[04:32] negative prompt, so nothing else needs changing.
[04:35] Press Run.
[04:37] Here is Pixa, the Pixaroma bunny,
[04:39] in the kitchen, with both labels spelled right.
[04:42] The model doesn't know my character, so I described its face in the prompt.
[04:47] Without that, it got eyebrows and big front teeth.
[04:51] And small sizes are not second best.
[04:53] One megapixel takes about three seconds,
[04:56] and skin often looks more natural there.
[04:59] So try your ideas small, and make the final one big.
[05:04] With this workflow, you type a short idea,
[05:07] and a second model writes the long prompt for you.
[05:10] It's called a prompt upsampler.
[05:12] It adds the place, the light, the camera, and the small details.
[05:17] Its file is new here, so it's in this workflow's Download Models note.
[05:22] Step one has two lines.
[05:24] After the words Aspect ratio, the shape of the image.
[05:28] After the word Request, your idea.
[05:31] Keep both labels, and set the same shape on Sizes.
[05:34] Words that should appear go in double quotes, like the band name here.
[05:39] In our tests, it kept them exactly.
[05:42] Press Run.
[05:43] The prompt it wrote is in Show Text,
[05:45] so you can read it, and copy it into workflow one.
[05:49] And here is the poster.
[05:51] The same idea gives the same prompt every time,
[05:54] so a new seed only changes the image, and that's quick.
[05:58] It also makes things up.
[06:00] With no words in quotes, it invents a band name, a place and a date.
[06:06] And the rabbit played the guitar with human hands,
[06:09] until the idea said furry white rabbit paws, not human hands.
[06:15] With this workflow, you put exact words on
[06:18] an image, like the words on a bakery menu.
[06:21] The nodes are the same as in workflow one.
[06:24] What changes is the prompt.
[06:27] Put every word in double quotes, once,
[06:30] and say how it looks, and where it goes.
[06:33] For a list, go from top to bottom, row by row, with the price at the right.
[06:38] The demo menu has more than fifty words and prices.
[06:42] Press Run.
[06:44] Zoom in, and read every word.
[06:47] Big capitals hold up best.
[06:49] Small handwriting is where it slips.
[06:52] Vanilla came out with one L on three of four seeds.
[06:56] When a word keeps slipping, swap it for an easier one.
[06:59] After that, all four seeds had every word right.
[07:03] And this many words need a big size.
[07:06] At eight megapixels, every word was right.
[07:09] At one megapixel, the small handwriting came apart.
[07:15] From here on, you give the model an image, and it changes it.
[07:19] With this workflow, the subject moves to a new place.
[07:23] Step one: load your image in Load Image Mini.
[07:27] Step two is the prompt.
[07:30] Say where the subject goes, and describe the place
[07:32] behind it, from the nearest things to the farthest.
[07:36] Say where the light comes from,
[07:37] and ask for a soft shadow where it touches the ground.
[07:41] Then end with what to keep, and name each
[07:44] thing: the face, the hat, the backpack.
[07:48] Step three is the size, with these buttons: one, two, four or eight megapixels.
[07:55] The demo uses four.
[07:57] Press Run.
[07:58] Under half a minute.
[08:00] Drag across Image Compare to see the before and the after.
[08:04] The face and the clothes stayed the same
[08:06] in every test, apart from small details.
[08:09] But the pose did not always.
[08:11] On one seed, the bunny turned to face the camera,
[08:15] even though the prompt said to keep it.
[08:17] And a new size gives a new image.
[08:20] So find your size first, and then try seeds.
[08:25] I showed this workflow for a new place, but it can do other edits too.
[08:30] Let's change the outfit and the room at once.
[08:33] Step two is the only thing I changed: the prompt.
[08:37] The bunny wears a black suit, a white shirt and an orange tie,
[08:41] and sits in a leather armchair, in a dim library.
[08:45] And this time the keep line names only the face, so the clothes can change.
[08:50] Press Run.
[08:52] The face stayed the same, and the outfit and the room changed in one edit.
[08:57] So you can use this workflow for many edits: new clothes, a new place, or both.
[09:05] This workflow changes the time of day.
[09:08] A snowy cottage goes from a grey day to a clear night.
[09:12] In the prompt, say the new time first:
[09:15] a clear winter night, two hours after sunset.
[09:18] Then the sky, and each light that comes on, and what it falls on.
[09:23] End with what to keep, and always add the camera angle and the framing.
[09:29] Press Run.
[09:30] The cottage stayed exactly in place on all four seeds
[09:34] and at every size, so the before and after line up.
[09:37] But not every light comes on.
[09:40] The prompt asks for both lamps by the door,
[09:42] and the small one lit on only one seed.
[09:45] In an earlier test, asking for blue hour moved the camera on all four seeds.
[09:50] A clear night kept it still.
[09:54] This workflow changes the words in an image.
[09:58] In this workflow, Love becomes Pixa, in the same balloon letters.
[10:03] In the prompt, put the old word and the new word in double quotes.
[10:08] Then say how the new letters look, their size and their place.
[10:12] Words you add go in quotes too.
[10:15] In this workflow, a small line goes under it: Hop into AI art.
[10:20] Press Run.
[10:22] Pixa was spelled right in all eight tests, and the small line in all four.
[10:27] The size is not exact, though.
[10:29] Pixa came out a little shorter than Love.
[10:32] Read small words at full size before you keep a result.
[10:37] A short prompt works too, for a simple change like this.
[10:42] This time the prompt is one line: change Love to
[10:45] Life, in the same balloon letters, but pink.
[10:48] Press Run.
[10:50] Life came out spelled right, in pink, on all four seeds.
[10:55] But keep the words, the same balloon letters.
[10:58] With only pink balloon letters, it made real balloons,
[11:02] with knots, and on one seed, strings.
[11:05] So say what to keep, even in a short prompt.
[11:10] This workflow redraws a whole image in a new style.
[11:14] In this workflow, a photo becomes a three D cartoon.
[11:18] In the prompt, say the new style for the whole image first.
[11:22] Then describe each part in that style.
[11:25] Start with the background, then the person, the clothes and the hands.
[11:30] And end with only this: same pose, same layout, same framing.
[11:35] Don't list things to keep here.
[11:37] My first try said to keep the mug, the window and the lamp.
[11:42] So they stayed photos, and only the head turned three D.
[11:46] Press Run.
[11:47] The size changes how strong the style is.
[11:50] At one and two megapixels, the whole image is more cartoon.
[11:55] At eight, it stays closer to the photo.
[11:58] The person changes too.
[12:00] She came out younger and rounder, so try a few seeds and compare them carefully.
[12:07] This workflow takes an old family photo with scratches,
[12:10] removes the damage, and adds color, in one Run.
[12:14] In the prompt, name the damage you can see:
[12:17] the scratches, the spots, the crease, and the torn corner.
[12:22] Then give everything in the photo a color, from the person to the sky.
[12:27] And end with what must stay: his face, his pose, and the framing.
[12:32] Press Run.
[12:34] Only name what is really in the photo.
[12:37] My first try asked for a dark green tie, but he wears none.
[12:41] No seed drew one, but on one seed, his shirt turned mint green.
[12:46] The colors are a guess, because the photo has no color to go on.
[12:50] And a face can come out a little different, because the sharp detail is new.
[12:55] So look closely for leftovers, like small white dots on the roof.
[13:02] This workflow takes one image of a character,
[13:05] and shows it from four sides on one sheet.
[13:08] On Sizes, pick a wide size, so all four views fit side by side.
[13:14] The demo is 2560 x 1440.
[13:17] On a square size, the figures stayed small in the middle.
[13:21] In the prompt, Picture one in brackets points at your image.
[13:26] Name the views from left to right,
[13:28] say that each figure fills most of the height,
[13:31] and name every part of your character, from the head down.
[13:35] Press Run.
[13:40] Front, three-quarter, side and back.
[13:43] Compare the views.
[13:45] The model invents what your image doesn't show.
[13:48] Our bunny's back is hidden, so the back of
[13:50] the backpack changes from seed to seed.
[13:55] Before we use two or more images,
[13:58] let's put together what we learned about prompts.
[14:01] First, describe what you want to see.
[14:03] The model doesn't know names, so a character needs its face in words.
[14:08] For Pixa, the line that worked was: two round
[14:11] eyes that are the only dark marks on its face.
[14:15] With that line, the eyebrows almost went away.
[14:18] Second, words in the image go in double quotes.
[14:22] Third, in an edit, end with what to keep, and name each thing.
[14:27] But a keep line freezes everything it names.
[14:31] In a restyle, name only the pose, the layout and the framing.
[14:36] Fourth, never name something the image doesn't have.
[14:40] The model either draws it, or its color leaks into something
[14:43] else, like the tie that turned the shirt green.
[14:47] And small words change a lot.
[14:49] A few big raindrops gave huge drops on the window.
[14:53] Many tiny fine raindrops fixed it.
[14:58] With two images, you can mix them.
[15:00] In this workflow, a man in a blue suit gets the clothes from a second image.
[15:06] Load the person first.
[15:08] The result takes the size and the shape of the first image.
[15:12] Then load the clothes.
[15:14] In the prompt, Picture one is the man, and Picture two is the clothes.
[15:20] Name each piece of clothing, and put the words on a print in double quotes.
[15:25] Then say what the new clothes replace,
[15:27] give each hand a job,
[15:29] and end with what must stay.
[15:32] Press Run.
[15:33] All three lines on the shirt came out right, on four seeds out of four.
[15:38] But the size changes small words.
[15:40] On the same seed, the date reads two thousand
[15:43] six at one megapixel, and 2108 at eight.
[15:47] So read the small words again after you change the size.
[15:53] This workflow puts a character into a place.
[15:56] Here, a three D bunny stands in front of a snowy cottage.
[16:01] Load the place first, and the character second.
[16:04] In the prompt, say where it stands, and how big it is against the whole image:
[16:09] about one third as tall.
[16:12] Give each paw a job:
[16:14] one waves, and one holds the backpack strap.
[16:17] And say how it touches the ground.
[16:19] A wide soft shadow drew long dark streaks on the snow, on all four seeds.
[16:26] Snow heaped around the boots, and a small shadow right under each one, fixed it.
[16:31] Press Run.
[16:33] The bunny keeps its three D style, and the cottage stays as it was.
[16:38] At eight megapixels, the bunny came out much bigger, so check the size you pick.
[16:45] This workflow prints a logo on a product, and leaves everything else alone.
[16:50] Load the product first, and the logo second.
[16:53] In the prompt, say where the logo goes and how big it is,
[16:58] and describe its shape in words.
[17:00] Then say what it is made of, and what that looks like.
[17:04] With only the words screen print,
[17:07] the logo looked flat, like a sticker on the fabric.
[17:10] A worn print soaked into the cotton,
[17:12] with the weave showing through the ink, looks printed.
[17:16] The color word recolors the logo, so this black logo comes out orange.
[17:21] Press Run.
[17:22] The logo follows the shirt, and the woman stays the same.
[17:28] This workflow puts people and characters from
[17:31] separate images together, in one new image.
[17:35] Load one person or character in each Load Image Mini.
[17:39] Here, three people and the bunny.
[17:42] Pick a wide size, so everyone fits.
[17:45] In the prompt, line them up from left to right, and point at each image:
[17:50] Picture one, Picture two, and so on.
[17:53] Give every hand a job,
[17:55] name what an image doesn't show, like the man's clothes,
[17:59] and end with one camera and one light for everybody.
[18:03] Press Run.
[18:04] Four images take longer, here about half a minute.
[18:08] Each one keeps their own face, hair and clothes.
[18:12] Compare each face with the image you loaded,
[18:15] and try a few seeds if one looks different.
[18:20] This workflow is inpainting.
[18:22] You draw a box on your image, and only the box changes.
[18:26] On Sketch, the demo box is already around the bicycle.
[18:30] For your own image, delete it, pick the box tool,
[18:33] and drag a new box around the part you want to replace.
[18:36] P-H3 Image has no mask input, so Inpaint Crop
[18:40] cuts out the box, the model edits only that piece,
[18:44] and Inpaint Stitch pastes it back with a soft edge.
[18:47] In the prompt, write an instruction, like remove the bicycle.
[18:52] Then say what should be there afterwards, so it knows what goes behind it.
[18:56] And end with keep everything else exactly unchanged.
[19:01] Sketch also writes a prompt, but don't use it here.
[19:04] With P-H3, it painted a red line on every seed.
[19:09] Press Run.
[19:10] Under ten seconds.
[19:12] The bicycle is gone, and outside the box, nothing changed.
[19:17] If you see a small color change around the box,
[19:19] raise the softness on Inpaint Stitch, and try color match or another seed afterwards.
[19:27] Let's try one more box, on the sign this time.
[19:31] In Sketch, remove the demo box with this button.
[19:34] Then pick the box tool, and drag a box around the words at the top.
[19:39] My first prompt said only: remove the text.
[19:43] On all four seeds, it filled the box with
[19:45] something new, like a window with people.
[19:48] The model needs to know what goes there instead.
[19:52] So say what is left: a clean, plain dark green wooden panel, with no letters.
[19:58] Press Run.
[20:00] Now the sign is clean on all four seeds, and outside the box, nothing changed.
[20:07] This workflow makes an image wider, or taller than the original.
[20:12] The model paints more of the scene around it.
[20:15] On Outpaint, pick the new shape, or add space to the sides you want.
[20:19] Here, a square photo becomes 16:9, the wide one.
[20:24] The wording decides here.
[20:26] With keep the picture unchanged, the grey bars stayed grey on every seed.
[20:31] The model kept them as part of the picture.
[20:34] So the prompt says to remove the two grey bars, and paint over them completely.
[20:39] Then what goes in each new part.
[20:41] And it ends by holding the middle in place:
[20:44] the house and the door stay exactly where they are.
[20:48] Press Run.
[20:49] The coast goes on at both sides.
[20:52] This held on nine of twelve runs.
[20:55] When the middle slides, you see the door twice, so try another seed.
[21:01] This workflow takes a small image and makes it bigger and sharper.
[21:06] It's a creative upscale:
[21:08] it doesn't stretch your pixels, it generates a new image that follows yours.
[21:13] There's no upscale model to download.
[21:16] P-H3 Image does the job itself.
[21:19] Load your small image.
[21:20] The demo is only four ten by five twelve.
[21:23] Your image goes in as it is.
[21:26] These nodes only work out the new size.
[21:29] An image that was enlarged first is blurry, and the model copies the blur.
[21:34] Leave the prompt as it is.
[21:35] It names nothing in the image, so it works on any picture.
[21:39] My first prompt asked for fine skin and the same face.
[21:43] On a shop with no people, it painted a face on the shop.
[21:47] Press Run.
[21:49] The fur and the cookie came out sharp on all four seeds.
[21:53] The eyes came out a little bigger.
[21:55] It's very close to your original, but it's still a new image.
[21:59] What works, and what doesn't.
[22:01] three D images and fur work best.
[22:04] On photos of people, the face can lose a little skin detail.
[22:08] The input size decides how much is new.
[22:11] From 1024 pixels, it kept the person.
[22:15] From 256, it generated a different looking person.
[22:19] Scratches on an old photo stay,
[22:21] and small handwriting breaks.
[22:24] For old photos, use workflow eight.
[22:29] This workflow takes the look of a second image,
[22:31] its colors, its shapes, its way of drawing, and puts it on your photo.
[22:37] P-H3 Image can't do this alone.
[22:39] In my tests, it failed every time.
[22:42] So this workflow adds a style transfer LoRA, made for H3.
[22:47] It's the new file here, in Download Models.
[22:50] Load your photo first, and the style image second.
[22:53] Leave the prompt as it is.
[22:55] There is nothing to describe.
[22:58] Press Run.
[22:59] The cafe photo is now a screen print, with the colors of the lighthouse print.
[23:04] What works, and what doesn't.
[23:07] Flat graphic styles work best.
[23:09] This print worked on all fourteen runs.
[23:12] Thick oil and watercolor barely changed a portrait.
[23:15] It stayed a photo with new colors.
[23:17] Sometimes it gives back your style image unchanged.
[23:21] Then try another seed.
[23:22] And stay at four megapixels or below.
[23:25] At eight, it gave back the print on two of three
[23:28] seeds, so there is no eight button here.
[23:33] Let's try a second style image, a 3D cartoon this time.
[23:37] Load it in step two, in place of the print.
[23:40] Press Run.
[23:42] The photo got a painted look, but it did not become a 3D cartoon.
[23:46] I tried four seeds, and a stronger style LoRA, and it was the same every time.
[23:52] The face, the hair and the room keep their photo shapes.
[23:57] For a real 3D cartoon, use workflow seven,
[24:01] Restyle a Picture, and describe the style in the prompt.
[24:06] Before the bonus, let's be honest about where P-H3 Image struggles.
[24:11] Animals get human hands.
[24:13] The rabbit rocker played with hands on three of four seeds.
[24:17] In the prompt, ask for animal paws, not human hands.
[24:22] And sometimes you get a random logo.
[24:24] The guitars got a maker's name, even when the prompt said no logo.
[24:29] Framing the top of the guitar out of the picture fixed it.
[24:32] Small words slip, mostly in handwriting.
[24:35] Read them at full size, and swap a word that keeps slipping.
[24:40] And an edit redraws the whole image, so the pose or small details can change.
[24:45] Try a few seeds, and keep the best one.
[24:50] And a bonus.
[24:51] The red panda from workflow sixteen starts to move, with sound and music.
[24:57] This one runs on MiniMax H3, the video model,
[25:00] so it needs the H3 video files from Episode 41.
[25:04] If you did that episode, you already have them.
[25:07] Step one is how many seconds.
[25:10] Step two, load your image.
[25:12] Leave the video size at 1024 to start.
[25:15] In Find and Replace, fill the four boxes.
[25:19] Action is what happens, in order.
[25:22] Camera is one move, or none.
[25:25] Sound is what you hear in the place.
[25:28] And Music is the instruments, the mood and the tempo.
[25:32] Press Run.
[25:33] About forty seconds.
[25:40] In my tests, the panda did what the box says on all four seeds:
[25:45] it bit the cookie, and then looked at the camera.
[25:49] And a second bonus.
[25:51] No graphics card?
[25:53] You can also run P-H3 Image in the cloud, with nothing to install.
[25:58] On my website, open Cloud Workflows.
[26:01] The link is in the description.
[26:03] These run on RunningHub, so you need a free account,
[26:06] and each Run uses RunningHub credits.
[26:08] Open P-H3 Image, Text to Image.
[26:12] On RunningHub, click Launch on cloud.
[26:15] It opens the same workflow, ready to run.
[26:19] Write your prompt, pick the size, and choose a fixed or random seed.
[26:24] I keep the bunny prompt, and set the seed to random, so we get a new image.
[26:30] Then press the first Run, the Standard one.
[26:33] On RunningHub, this took about a minute.
[26:36] And there is the new bunny.
[26:38] It's also in the Task List, where you can download it.
[26:41] Six of today's workflows are on that page, ready to run in the browser.
[26:48] And that was all eighteen workflows to generate,
[26:50] edit, and combine images with P-H3 Image.
[26:54] You can download all the workflows for free, the link is in the description.
[26:58] If this episode helped you, a like or a hype
[27:01] in the first week helps the channel a lot.
[27:03] And if you'd like to support the channel,
[27:05] you can become a member with the Join button.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-f04_1r99` — delete when done._
