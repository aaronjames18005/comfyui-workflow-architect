[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-zcxmm65g
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=ntxxhO9H3bY
- **Title:** Flux 3 Klein in ComfyUI | Generate, Edit & Combine Images (Ep39)
- **Uploader:** pixaroma
- **Duration:** 26:37 (1597.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 415 segments (via captions (en-US, manual, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en-US, manual, unknown)._

```
[00:00] Can one model generate an image, edit it, and combine several images into one?
[00:05] In today's episode, I have nineteen Flux 3 Klein workflows that do all three.
[00:11] Create photos and illustrations.
[00:13] Change the season of a house.
[00:15] Bring an old family photo back to life.
[00:18] And bring your characters together in one image.
[00:21] We will test them all, and see what Flux 3
[00:23] Klein does well, and where it struggles.
[00:27] Before you start, check your versions.
[00:30] Double-click the canvas, and add Version Check.
[00:34] It shows the versions you have.
[00:36] Flux 3 needs ComfyUI 0.41 or newer.
[00:40] And these workflows need Pixaroma 1.4.223 or newer.
[00:46] An older version needs an update.
[00:48] The Pixaroma help page has the update steps, for every kind of install.
[00:55] Let's look at what every workflow in this episode has in common.
[00:59] All nineteen are in Workflows, on the left, in the Episode 39 folder.
[01:04] They show up here once you add them,
[01:06] and the help page shows where to put the folder.
[01:09] Let's open the first one.
[01:11] Every workflow has these buttons.
[01:13] Open Download Models first.
[01:16] The Flux 3 files need a free approval, so the links won't work right away.
[01:20] Log in to Hugging Face, open the Flux 3 page with this
[01:24] button, and click Agree and access repository.
[01:28] You only do this once.
[01:29] Then download the three files.
[01:32] The model goes in diffusion models, in a flux 3 folder.
[01:36] The text encoder goes in text encoders.
[01:39] And the VAE goes in the VAE folder.
[01:42] Take the model without base in its name: that's the fast version.
[01:46] Then restart ComfyUI, or press R to refresh the lists.
[01:51] Further down, there's a free Gemini Gem that writes long prompts for Flux 3.
[01:56] And the licence: you can use the pictures for paid work
[01:59] while your yearly revenue is under five million dollars.
[02:03] How to Use has the steps and tips.
[02:06] Nodes Info says what each node does,
[02:09] and Run Times, how long it takes.
[02:12] The colors tell you what each node is for.
[02:15] Orange nodes load the models.
[02:17] Blue nodes are the only ones you change, numbered in order.
[02:21] Green nodes do the work, and the red one saves.
[02:24] Your pictures go to ComfyUI's output folder, each workflow in its own folder.
[02:30] All nineteen work this way, so from here
[02:32] on, we go straight to what each one does.
[02:37] Let's start with text to image: you describe
[02:39] a picture, and Flux 3 Klein draws it.
[02:43] It runs on the three files from Download Models.
[02:46] Step one is the prompt.
[02:48] Flux 3 follows long, detailed prompts very well,
[02:52] so the more you describe, the less it has to guess:
[02:55] the kind of photo, the person, what each hand does, the place, and the light.
[03:02] Words that should appear in the picture go
[03:04] in double quotes, like Pixa on her t-shirt.
[03:08] Step two is the size.
[03:10] In step three, F keeps the same picture, and R makes a new one every Run.
[03:16] Press Run.
[03:17] After the first Run, it takes about four seconds on my card.
[03:21] A phone selfie on a balcony, with freckles,
[03:24] flyaway hair, and the word on the shirt spelled right.
[03:28] For a wide picture, click Landscape in step two, and Run again.
[03:32] Same prompt, same seed, and now it's a wide photo.
[03:37] Back to Portrait, and let's try the same idea in one short line.
[03:42] Now Run it with the same seed.
[03:44] With so little to go on, Flux 3 guesses the rest: a different
[03:48] woman, a plain building, and the word on a white sticker.
[03:52] And look at her hand: the fingers came out wrong.
[03:55] I didn't expect that from such a new model,
[03:58] but it can still happen, mostly with short prompts.
[04:02] So describe everything you want to see, hands included.
[04:05] You'll find every picture in the output folder, under Flux 3 Klein.
[04:12] To be honest, I hoped Flux 3 would make more realistic skin,
[04:16] but faces often come out too smooth, almost like plastic.
[04:21] This workflow makes the same picture,
[04:23] and then Z-Image Turbo gives it a light extra pass at twice the size.
[04:28] Besides Flux 3, it needs four more files, all in Download Models.
[04:34] They are Z-Image Turbo, its text encoder, its VAE, and an upscale model.
[04:41] The prompt, the size, and the seed work the same as in workflow one.
[04:46] Step four sets how much the extra pass may change the picture.
[04:50] I got good results with 0.2, but you can play with it.
[04:54] Press Run.
[04:56] After the first Run, it takes about twenty seconds on my card.
[05:00] The bigger picture is saved in Flux 3 Klein Realism.
[05:05] Drag across Image Compare, and you'll see the pose and the word stay the same.
[05:10] Up close, the skin looks a little more real,
[05:13] and the eyes and the hair are sharper.
[05:16] It's not a guaranteed fix, but it can make a picture look more real.
[05:21] It works best on portraits and half-body shots, where the face is big.
[05:25] In a full-body picture the face is small,
[05:28] and Flux 3 struggles with it even more.
[05:31] A higher number does not mean more realism.
[05:35] To see it, open the gear, and add 0.5 to the buttons.
[05:40] Pick it, and Run again.
[05:42] Now it's a different face, with brown eyes
[05:45] and fewer freckles, and she looks older.
[05:48] A new face may not bother you, and then you can go higher.
[05:52] Otherwise, start with 0.2, and go a little
[05:55] higher only when you want more texture.
[05:59] Long prompts take time to write, so here you type a short
[06:03] idea, and a small AI writes the long prompt for you.
[06:07] That AI is the prompt upsampler from Black Forest Labs,
[06:11] trained to write prompts the way Flux 3 likes them.
[06:14] It's the one new file in this Download Models.
[06:17] Step one is your idea, in a line or two.
[06:21] Start with the kind of picture,
[06:22] like polished C G animation still, so it keeps that look.
[06:26] Mine is a cartoon bunny in an orange t-shirt, inside a cozy burrow home.
[06:32] Press Run.
[06:33] AI Prompt writes the full prompt in about four
[06:35] seconds, and Show Text shows what Flux 3 got.
[06:39] Step four switches between the AI's prompt and my prompt as typed.
[06:44] Let's switch to as typed, and Run again.
[06:48] As typed, the bunny sits in a plain doorway.
[06:52] With the AI's prompt, it's a whole cozy home.
[06:55] But a word like magical can fill the picture
[06:58] with glowing mushrooms and sparkles.
[07:01] So for a simple picture, use a few calm words.
[07:04] And for a long prompt you wrote yourself, use as typed.
[07:09] On an RTX thirty card, the Run can stop with a CUDA error.
[07:13] Then restart ComfyUI, open the gear on AI Prompt, and turn off Faster writing.
[07:21] Your pictures are saved in Flux 3 Klein Upsampler.
[07:27] Flux 3 is good at writing words in pictures,
[07:30] and this workflow uses that to make product labels.
[07:34] It runs on the same three files, with nothing new to download.
[07:38] The words have their own boxes in step one, Find and Replace.
[07:42] The big name goes in the first row, and the small line in the second.
[07:47] In the prompt, the holders mark where each line goes,
[07:50] in double quotes, with the style of its letters.
[07:54] Here, the jar says Pixaroma, with Wildflower Honey under it.
[07:59] Press Run.
[08:00] Both lines are on the label, spelled right, in the style we asked for.
[08:05] For a new label, you only change the words.
[08:08] Let's type lavender honey in the second line, and Run again.
[08:13] The jar stays the same, and the new words are spelled right too.
[08:17] Capital letters work best, and a handwritten font can change a letter.
[08:22] A wrong letter usually goes away with another seed.
[08:25] The labels are saved in Flux 3 Klein Text.
[08:31] Sometimes you want to decide where each thing goes,
[08:33] and for that there's a new Pixaroma node called Layout Boxes.
[08:38] It's a small canvas with the shape of your picture.
[08:41] Each box is one thing, with a number and a short description.
[08:45] Click a box to select it, and small squares show up on its corners.
[08:50] Drag a square to resize the box.
[08:53] Drag inside the box to move it.
[08:56] Drag on an empty spot to draw a new box.
[09:00] Undo takes each change back.
[09:03] This button opens it bigger.
[09:06] And a box can also be a text box, for words in the picture.
[09:10] Step one is the size, and the box canvas takes the same shape.
[09:15] Step two has three boxes, an apple on the left,
[09:18] a cappuccino in the middle, and two old books on the right.
[09:22] Colors go in the words, and the box color only helps you see them.
[09:26] In step three, the prompt describes the whole
[09:29] scene, and names each box by its number tag.
[09:32] Press Run.
[09:34] Show Text shows the prompt, with the boxes added at the end.
[09:38] Every object lands in its own box,
[09:41] with its own shadow, on four seeds out of four in my tests.
[09:45] ComfyUI has its own box node, but it only shows in Nodes 2.0.
[09:50] Layout Boxes works in both looks, and gives Flux 3 exactly the same thing.
[09:56] This one saves to Flux 3 Klein Layout.
[10:02] This workflow looks at a picture you like, and makes a new one like it.
[10:06] The AI writes a detailed prompt from your picture, and Flux 3 draws from it.
[10:11] It uses the same upsampler file as workflow three.
[10:16] Load the picture you like in step one.
[10:18] In step two, pick a size close to its shape.
[10:22] Step five has two choices.
[10:24] As it is asks for a copy of your picture.
[10:27] Press Run.
[10:29] The AI looks at the picture and writes the prompt, and Show Text shows it.
[10:34] It's close, but not an exact copy, so the pose and small details change.
[10:40] Now switch to plus my extra instructions, to add the change from step four.
[10:46] Here, a snowy winter scene, with a red knitted scarf.
[10:50] Run again.
[10:51] The same bunny, now in the snow, with a red scarf.
[10:57] To keep the same picture and change one thing,
[10:59] use the edit workflows in the next chapter.
[11:03] The results are in Flux 3 Klein Image to Prompt.
[11:08] Before we edit, let's be honest about where
[11:11] Flux 3 Klein struggles, and what fixes it.
[11:15] Can you spot what's wrong with these hands?
[11:17] With a short prompt, only two out of four came out clean.
[11:21] Describe the gesture, and give every hand one job: then all four came out right.
[11:28] Faces up close are soft at the normal size.
[11:31] Pick two K, or use workflow two, the realism pass.
[11:35] Small faces far away come out worse,
[11:38] so keep people close: portraits, half body, and selfies.
[11:42] Without light and camera words, you get the AI look:
[11:46] a warm glow, a blurry background, and perfect skin.
[11:50] So say where the light comes from, and what kind of photo it is.
[11:54] And a handwritten font can change a letter:
[11:57] use bold capitals, and check every word.
[12:01] Next, let's edit pictures you already have.
[12:04] Editing starts with one picture: you tell Flux 3 in words what to change.
[12:10] No new files here.
[12:12] Load your picture in step one: a woman in a red dress, in a plain studio.
[12:17] In step two, write the change as an instruction:
[12:21] place her on a quiet cobblestone street, on a sunny morning.
[12:26] Then end with what must stay, like Black Forest Labs does in its own prompts:
[12:31] her face, her hair, the red dress, her pose, and the jewelry.
[12:38] Press Run.
[12:39] About six seconds later, she's on the street.
[12:42] Drag across Image Compare.
[12:44] Her face, the dress, and the pose stay the same.
[12:48] One thing to know: a new place is easier than new light.
[12:53] The street is sunny, but the light on her stays soft, like in the studio.
[12:57] And the whole picture is drawn again, so small details can shift.
[13:01] To change only one area, use the next workflow.
[13:05] Edits are saved in Flux 3 Klein Edit.
[13:10] To change one area and keep every other pixel, draw a box around it.
[13:15] The same model files again.
[13:18] Load your picture in step one.
[13:20] Step two is Sketch: pick the box tool, drag a box around what
[13:24] you want to change, and write the change in its note.
[13:28] Here, the box is around the wicker armchair:
[13:31] replace it with a dark green leather armchair,
[13:33] with rounded arms and short wooden legs.
[13:36] Make the box the size you want the new thing to be.
[13:41] Press Run.
[13:42] Inpaint Crop cuts out the box area,
[13:44] Flux 3 changes only that piece, and Inpaint Stitch pastes it back.
[13:49] Drag across Image Compare.
[13:52] A new armchair in the same spot, and the rest of the room is exactly the same.
[13:57] If you see a small color change around the box,
[14:00] raise the softness on Inpaint Stitch, try color match, or a new seed.
[14:05] You can also box an empty spot, to add something new, like a painting on a wall.
[14:11] The result goes to Flux 3 Klein Box Edit.
[14:16] Do you need to change the words in a picture?
[14:19] A sign, a label, a poster, or a title.
[14:23] Flux 3 writes the new words in the same letter style.
[14:26] No extra downloads for this one.
[14:29] Load the picture in step one: the word love, in orange balloon letters.
[14:34] In step two, put the old word and the new word in double quotes:
[14:39] change the word love to Pixa, in the same glossy orange balloon
[14:44] letters, at the same size, and in the same place.
[14:48] To add a line, give its words, its letters,
[14:51] and where it goes: Fantasy Stories, in small brown capitals, centered below.
[14:58] Press Run, and drag across Image Compare.
[15:01] Pixa, in the same balloon style, with the new line under it.
[15:06] In my tests, the spelling was right every
[15:08] time, but the size can change a little.
[15:11] Try another seed if the size matters.
[15:14] Text edits are saved in Flux 3 Klein Text Edit.
[15:19] With this workflow, one photo becomes three different styles, in one Run.
[15:24] Flux 3 keeps the person, the pose,
[15:27] and the framing, and changes how the picture is made.
[15:31] It runs on the usual three files.
[15:33] Load the photo in step one: a woman with short red hair, in a yellow t-shirt.
[15:39] Step two is Prompt Each, one style per row: a 3D animated
[15:43] film, a thick oil painting, and an anime drawing.
[15:47] Turn off a row you don't need, or add your own.
[15:51] A good row says what the style is made of,
[15:54] like brush strokes or flat shading, and it ends with what stays the same.
[15:59] Ask to keep her likeness, not her face:
[16:02] keeping her face exactly gives you a photo with a filter.
[16:07] Press Run once: one picture per row, about five seconds each.
[16:11] A 3D film character, an oil painting with thick
[16:14] strokes, and an anime girl, all clearly her.
[16:18] All three are in Flux 3 Klein Restyle.
[16:23] With this one, you change the season or the
[16:26] time of day, and keep everything else.
[16:29] It needs only the Flux 3 files.
[16:31] The picture is a sunny Greek house, with a blue door.
[16:35] Step two is Prompt Each, with one row for each version:
[16:39] a snowy winter day, a moonlit night, and a sunset.
[16:43] The trick is to say what the new light does to everything:
[16:46] where the snow lands, which lights glow, and what happens to the furniture.
[16:52] When I only wrote keep the furniture unchanged,
[16:55] the armchair stayed in daylight, under the moon.
[16:58] Press Run once.
[17:00] About sixteen seconds for all three.
[17:02] Snow on the roof and the chair.
[17:05] A blue moonlit night, with warm light in the window.
[17:09] And a warm sunset, with long shadows.
[17:12] On a portrait, the light changes less: this
[17:15] model mostly makes a face warmer or cooler.
[17:19] The three versions are saved in Flux 3 Klein Relight.
[17:25] Old family photos get a second life here:
[17:27] no scratches, no stains, and full color.
[17:31] Nothing to add: the Flux 3 files are enough.
[17:35] Load your old photo in step one: an old family photo
[17:38] with scratches, on the steps of their house.
[17:41] In step two, first say what to fix: the scratches,
[17:45] the dust, the crease, and the stain.
[17:48] Then name a color for every piece of clothing, and for the place.
[17:53] With just natural colors, they came out pale every time.
[17:58] Press Run, and drag across Image Compare.
[18:01] The damage is gone, and every color is where we asked.
[18:05] One honest note:
[18:07] an old photo holds very little detail, so Flux 3 redraws the faces.
[18:12] They look right, but they're a likely version of the people, not the real ones.
[18:17] Compare them with the original before you share it.
[18:20] Restored photos go to Flux 3 Klein Restore.
[18:25] From one picture of a character, you get its character sheets:
[18:29] a turnaround from four sides, and six facial expressions, in one Run.
[18:35] Again, only the Flux 3 files.
[18:38] Load your character in step one: the whole body, for a turnaround.
[18:43] Step two is Prompt Each, with one row for each sheet.
[18:47] Change the clothes and the colors in both rows, to match your character.
[18:52] The tag ref image zero means your picture.
[18:55] In step three, pick a wide size, so all the views fit side by side.
[19:01] Press Run once.
[19:03] About thirteen seconds for both sheets.
[19:05] The front, three-quarter, side,
[19:08] and back views, and six expressions of the same bunny.
[19:12] The expression sheet came out right on every seed I tried.
[19:16] The turnaround sometimes gives two front views, so try a few seeds.
[19:21] The sheets are saved in Flux 3 Klein Character Sheet.
[19:26] Outpaint makes a picture wider or taller than it was.
[19:30] It paints more of the scene around your picture,
[19:32] and keeps your picture exactly as it is.
[19:36] This one adds a small outpaint LoRA, with its link in Download Models.
[19:40] Load your picture in step one: a square photo of a Greek house.
[19:45] In step two, Outpaint picks the new shape,
[19:48] here sixteen by nine, and adds grey bands around your picture.
[19:52] In step three, keep the first sentence as it is: it's the LoRA's instruction.
[19:58] Then, after the word Scene, describe what's in your picture.
[20:03] Press Run.
[20:04] About seven seconds.
[20:06] Flux 3 fills the grey with more of the coast and the terrace.
[20:10] Then Outpaint Stitch puts your original picture back
[20:12] in the middle, so only the new parts are painted.
[20:15] In my tests, the join was invisible, even at full size.
[20:20] The wide picture is in Flux 3 Klein Outpaint.
[20:25] Flux 3 can also combine several pictures into one.
[20:29] Let's put a character from one picture into the place from another.
[20:33] The same three model files.
[20:36] Picture one is the character, the bunny explorer.
[20:39] Picture two is the place, a white room by the sea.
[20:43] In the prompt, each picture has a tag:
[20:46] ref image zero is picture one, and ref image one is picture two.
[20:51] So the prompt says: place the bunny explorer from
[20:54] ref image zero in the room from ref image one.
[20:58] Then where it sits, what each paw does, and what stays the same.
[21:03] Give every hand or paw one job:
[21:05] just waving at the camera gave a blurry paw that melted into the wall.
[21:10] Will the room stay exactly the same?
[21:13] Press Run.
[21:14] About nine seconds for two pictures.
[21:17] The bunny sits in the armchair and waves.
[21:20] The room is similar, but not the same: the
[21:23] camera came closer, and some things moved.
[21:26] One tip: picture one sets the shape of the result,
[21:30] so put first the picture whose shape you want.
[21:33] It's saved in Flux 3 Klein Character in a Scene.
[21:38] Here, a person gets the clothes from another picture, prints included.
[21:43] It needs only the files you already have.
[21:46] Picture one is the person: a man in a navy blue suit.
[21:50] Picture two is the clothes, laid out flat: a black t-shirt
[21:54] with an orange Pixa rock band print, and faded jeans.
[21:58] The prompt names each piece of clothing,
[22:01] describes the print in words, and then says how he should stand.
[22:05] Then what stays: his face, his hair, and the grey background.
[22:11] Press Run, and drag across Image Compare.
[22:15] The same man, in the same pose, now in the t-shirt and jeans.
[22:20] The print comes from picture two: to change
[22:22] the print, change the clothes picture.
[22:25] And change only what the photo shows.
[22:28] When I asked for white sneakers on this thigh-up photo,
[22:31] Flux 3 changed the whole shot to show his feet.
[22:34] It's saved in Flux 3 Klein Outfit Change.
[22:39] Next, a logo on a product: a mug, a t-shirt, a bottle, or a bag.
[22:45] Flux 3 prints it on the surface, and follows its curve.
[22:49] The usual Flux 3 files are all it needs.
[22:52] Picture one is the product, a black mug.
[22:55] Picture two is the logo, best on a plain background.
[22:59] The prompt says where the logo goes, its color, and its size:
[23:04] on the side of the mug, in bright glossy orange, about half as tall as the mug.
[23:09] The logo is black, but you can pick any print color.
[23:14] Press Run.
[23:15] The crown and its curved base,
[23:18] printed in orange, following the curve of the mug.
[23:21] In my tests, the logo kept its exact shape every time.
[23:26] The size words steer it only loosely, so try a few seeds until one fits.
[23:31] The mug is saved in Flux 3 Klein Logo on a Product.
[23:37] With four pictures, you can make a group photo.
[23:40] Flux 3 keeps each face and outfit, and puts everyone together in a new place.
[23:46] Still no new files.
[23:48] Load the four pictures: two women, the man in the suit, and the bunny.
[23:53] Then set the scene like a photographer.
[23:55] Everyone stands in one row, on the same floor, from left to right.
[24:01] Nobody stands in front of anybody:
[24:03] when the bunny stood in front of a woman, it looked like she was holding it.
[24:07] Say the size of anyone who isn't an adult:
[24:10] the bunny stands on the low wall, its head level with the man's shoulder.
[24:14] And give every hand a job: their arms around each other's backs.
[24:20] Press Run.
[24:21] Four pictures take longer, about nineteen seconds.
[24:25] All four on a sunny terrace by the sea, each with their own face and clothes.
[24:30] Look closely, and you'll see it can still struggle with hands and eyes.
[24:35] To add a fifth person, wire another Load Image Mini into
[24:38] the next free slot: Flux 3 takes up to ten pictures.
[24:42] The group photo goes to Flux 3 Klein Group Photo.
[24:48] The last workflow makes an ad photo from three
[24:51] pictures: a place, a product, and a logo.
[24:55] It uses the same three files.
[24:57] Picture one is the place: the white room from before.
[25:01] Keep the place first:
[25:02] with the mug first, Flux 3 made up its own room every time.
[25:07] Picture two is the product, the black mug, and picture three is the logo.
[25:12] The prompt describes the shot: the camera moves in close to the side table,
[25:17] the mug with the orange logo, and steam rising from the coffee.
[25:21] Ask for the framing: without it,
[25:23] the whole room stays in view, and the mug comes out tiny.
[25:28] Press Run.
[25:29] A close product shot, in the same room,
[25:31] with the door and the sea softly blurred behind it.
[25:35] Check the logo at full size: sometimes it loses
[25:38] its curved base, so try another seed.
[25:41] The ad is saved in Flux 3 Klein Product Ad.
[25:47] And that was all nineteen workflows to generate,
[25:50] edit, and combine images with Flux 3 Klein.
[25:53] You can download all the workflows for free, the link is in the description.
[25:58] If this episode helped you, a like or a hype
[26:00] in the first week helps the channel a lot.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-zcxmm65g` — delete when done._
