[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-3dck9wx8
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=l4R96NemQS8
- **Title:** MOSS Image in ComfyUI | Text to Image, Words & Layout (Ep40)
- **Uploader:** pixaroma
- **Duration:** 19:00 (1140.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 304 segments (via captions (en-US, manual, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en-US, manual, unknown)._

```
[00:00] Can a free model get the words in your images right?
[00:03] In today's episode, I have nine MOSS Image workflows.
[00:07] Menus, book covers, ads with your own layout, and the same image with new names.
[00:14] We will test them all, and see what MOSS
[00:16] Image does well, and where it struggles.
[00:19] Before you start, check your versions.
[00:22] Double-click the canvas, and add Version Check.
[00:26] It shows the versions you have.
[00:28] MOSS Image needs ComfyUI 0.42 or newer.
[00:33] And these workflows need Pixaroma 1.4.219 or newer.
[00:38] An older version needs an update.
[00:41] The Pixaroma help page has the update steps, for every kind of install.
[00:47] Let's look at what every workflow in this episode has in common.
[00:52] All nine are in Workflows, on the left, in the Episode 40 folder.
[00:56] They show up here once you add them,
[00:58] and the help page shows where to put the folder.
[01:01] Let's open the first one.
[01:02] MOSS Image is a text to image model from OpenMOSS:
[01:06] it generates new images from your words.
[01:09] It is not an edit model, so it does not change an image you give it.
[01:13] It follows long, detailed prompts well, and it's very good at words in images.
[01:19] Every workflow has these buttons.
[01:21] Open Download Models first.
[01:23] There are three files.
[01:25] The model goes in diffusion models, in a moss folder.
[01:29] Create the folder if you don't have it.
[01:31] Take the model with SFT in its name: that's the finished model.
[01:35] The base files are made for training LoRAs.
[01:38] The text encoder goes in text encoders.
[01:41] And the VAE goes in the VAE folder.
[01:44] It's the small Flux 2 VAE, a different file from the normal one.
[01:49] Then restart ComfyUI, or press R to refresh the lists.
[01:54] The license is Apache 2.0, so you can use your images for paid work too.
[02:00] How to Use has the steps and tips.
[02:03] Nodes Info says what each node does,
[02:06] and Run Times, how long it takes.
[02:09] The first Run takes longer, because ComfyUI loads
[02:12] about thirteen gigabytes of models from your disk.
[02:15] After that, they stay loaded.
[02:18] The colors tell you what each node is for.
[02:21] Orange nodes load the models.
[02:23] Blue nodes are the only ones you change, numbered in order.
[02:27] Green nodes do the work, and the red one saves.
[02:30] Your images go to ComfyUI's output folder, each workflow in its own folder.
[02:35] All nine work this way, so from here on, we go straight to what each one does.
[02:42] Let's start with text to image: you describe an image, and MOSS generates it.
[02:47] It runs on the three files from Download Models.
[02:51] Step one is the prompt.
[02:53] Start with the kind of image, then the person and what
[02:56] each hand does, the place, the light, and the camera.
[03:00] Words that should appear in the image go in
[03:02] double quotes, like Pixa Cafe on the wall.
[03:06] Skip words like masterpiece or best quality:
[03:10] describe what you want to see instead.
[03:12] Step two is the size.
[03:14] In step three, F keeps the same image, and R makes a new one every Run.
[03:20] Press Run.
[03:21] After the first Run, it takes about nine seconds on my card.
[03:25] One hand pours the milk, the other holds the cup,
[03:29] and the sign on the wall is spelled right.
[03:31] MOSS can do more than photos.
[03:34] Let's paste a second prompt: a cute 3D cartoon
[03:37] of a red panda, caught eating cookies.
[03:40] Same size and same seed.
[03:42] Run again.
[03:45] A chubby red panda with its cheeks full,
[03:47] a cookie in both paws, and the cookie jar tipped over.
[03:52] This prompt is in How to Use, under More to try, so you can copy it.
[03:57] You'll find every image in the output folder, in MOSS Image.
[04:03] Long prompts take time to write, so here you type a short
[04:06] idea, and a prompt helper writes the long prompt for you.
[04:10] The helper is the same text encoder that reads your prompt for MOSS.
[04:15] Step one is your short idea: a poster for a summer jazz night on a rooftop.
[04:20] Steps two and three are the size and the image seed.
[04:24] Step four switches between the AI-written prompt and my prompt as typed.
[04:28] Let's click my prompt as typed first, and press Run.
[04:33] Can you read the poster?
[04:34] MOSS had to guess the small lines, so they came out made up.
[04:39] Now switch to the AI-written prompt, and Run again.
[04:43] In about two seconds, the helper writes the full
[04:45] prompt, and Show Text shows what MOSS got.
[04:48] It added the place, the light, the colors, and the words themselves.
[04:54] Now every line reads right, with a place,
[04:57] a time, and Free Entry under the title.
[05:00] But I never asked for that date: the helper made it up.
[05:04] Read Show Text, and put the words you want in your idea, in double quotes.
[05:09] There are two seeds here.
[05:11] AI Prompt has its own seed, for the written prompt.
[05:15] Re-roll writes a new prompt, and runs the workflow.
[05:18] The image seed in step three makes a new image from
[05:21] the same prompt, so the helper doesn't run again.
[05:25] Let's try another idea: a vintage postage stamp with a hummingbird.
[05:29] Run.
[05:31] The helper added the words airmail and ten cents, and both are spelled right.
[05:36] The written prompt sets the whole look, so a new image seed keeps that look.
[05:41] For a different look, change the idea.
[05:43] On an RTX thirty card, the Run can stop with a CUDA error.
[05:48] Then restart ComfyUI, open the gear on AI Prompt, and turn off Faster writing.
[05:54] Your images are saved in MOSS Image Helper.
[05:59] This one makes the same kind of image about eight times faster.
[06:03] A speed LoRA teaches MOSS to finish an image in four steps, instead of 25.
[06:08] It's the one new file in this Download Models,
[06:11] and it goes in loras, in a moss folder.
[06:15] The prompt and the size work the same as in workflow one.
[06:19] Here, a white sneaker above a concrete block.
[06:22] Switch the seed to R, and press Run a few times.
[06:26] About one second each on my card.
[06:29] Every Run gives you a new version, so it's great for trying ideas and seeds.
[06:34] On K Sampler, keep four steps and CFG one: the LoRA was made for exactly that.
[06:41] Big words stay right, but small lines of
[06:43] text can get an extra or a missing word.
[06:47] And skin comes out a little smoother.
[06:49] So when every word counts, use workflow one for the final image.
[06:54] The same prompt and seed there give you a similar image, not the same one.
[06:59] Fast images are saved in MOSS Image Fast.
[07:04] MOSS is very good at words in images: menus, signs, labels, posters, and covers.
[07:12] Step one is the prompt, and every word goes in double quotes.
[07:17] Here, a chalkboard menu: the title Today's
[07:20] Menu, and five lines, each with its price.
[07:24] Give each line its own quotes, on its own line
[07:26] in the prompt, and MOSS keeps the line breaks.
[07:29] Then describe the letters, like big bold chalk letters,
[07:33] and the thing they're on, like the chalkboard.
[07:36] Press Run.
[07:38] Every word and every price is right.
[07:41] In my tests, it got the whole menu right on four seeds out of four.
[07:46] Let's try a book cover, with a big title,
[07:49] a small line, the author's name, and a painting.
[07:53] The trick is the title.
[07:55] A title just placed on a painting can look pasted on, like it was added later.
[08:00] So the prompt says the title is hand-painted, and lit by the lighthouse.
[08:05] Same size and same seed.
[08:07] Run.
[08:08] The Lantern Tide, painted in gold, and brighter on the lighthouse side.
[08:13] The small line and the author's name are right too.
[08:17] The smaller the letters, the more room for a mistake,
[08:20] so for a lot of words, pick a bigger size.
[08:23] And things that usually carry words, like books in the background,
[08:27] get made-up letters unless you give the words.
[08:30] The images are saved in MOSS Image Words.
[08:35] Sometimes you want to decide where each thing goes.
[08:39] For that, there's a Pixaroma node called Layout Boxes.
[08:43] It's a small canvas with the shape of your image.
[08:46] Each box is one thing, an object or text.
[08:50] Click a box to select it.
[08:52] Drag a corner to resize it.
[08:55] Drag inside the box to move it.
[08:58] And Undo takes each change back.
[09:01] Step one is the size, and the box canvas takes the same shape.
[09:05] Step two has three boxes for a skincare ad: the headline at the
[09:09] top, the bottle in the middle, and a small line at the bottom.
[09:13] A Text box has its exact words, and a short description of the letters.
[09:17] An object box has one full description.
[09:21] Colors go in the words: the box color only helps you see them.
[09:25] In step three, the prompt describes the whole image: the
[09:29] kind of image, the background, the colors, and the light.
[09:34] You don't need to name the boxes there.
[09:36] The tag hint under the boxes is for Flux 3,
[09:39] and MOSS gets the boxes from MOSS Image Layout Prompt.
[09:43] Press Run.
[09:44] Glow Serum at the top, the bottle in the middle,
[09:47] and the small line at the bottom, all spelled right.
[09:50] Boxes are guides, not cut-outs: the bottle fills
[09:54] its box roughly, with its own shape and shadow.
[09:58] Now let's make one from zero: a perfume ad.
[10:01] Press Clear.
[10:02] Drag on the canvas to draw the first box, for the brand name.
[10:07] Make it a Text box, describe its letters, and type its words.
[10:11] The second box is the bottle.
[10:14] The third is a pink protea flower beside it.
[10:17] And the fourth is a small line at the bottom.
[10:20] Paste the new prompt, and Run.
[10:23] The bottle and the flower each sit in their
[10:25] box, and both lines are spelled right.
[10:28] For a person or a character, type its box number
[10:31] in character boxes, on MOSS Image Layout Prompt.
[10:35] ComfyUI has its own box node, but it only shows in Nodes 2.0.
[10:40] Layout Boxes works in both looks, and gives MOSS exactly the same boxes.
[10:45] The ads are saved in MOSS Image Layout.
[10:50] Do you need the same image with different words,
[10:53] like a name on a cup, or a price on a sign?
[10:56] With the same prompt and the same seed,
[10:59] MOSS gives you the same image, and only the words change.
[11:02] This workflow makes every version in one Run.
[11:06] Step one is Prompt Each.
[11:08] The changing words go in square brackets,
[11:11] split by a vertical line: Anna, Mark, Sofia, and Leo.
[11:17] Step two is the size.
[11:19] Keep the seed on F: the same seed is what keeps the image the same.
[11:24] Press Run once.
[11:25] It makes one image for each name, about nine seconds each.
[11:30] Image Grid shows all four together.
[11:32] The same cup in the same light, with a new name on each.
[11:36] It works for anything with words.
[11:39] Let's paste a birthday cake, with Happy Birthday and four names.
[11:43] Run.
[11:45] The same cake four times, and each name is piped in pink icing.
[11:50] It's not always exactly the same image, though.
[11:53] Sometimes a small thing changes: the steam moves, or an extra candle shows up.
[11:59] Two groups of brackets make every combination:
[12:02] two colors and two names give you four images.
[12:05] The versions are saved in MOSS Image New Words.
[12:11] Before the last chapter, let's be honest about where MOSS struggles.
[12:15] First, words you did not give.
[12:18] A sign or a poster in the background can come out with made-up letters.
[12:22] Give the words in double quotes, or let the helper in workflow two write them.
[12:28] Second, editing.
[12:30] Can MOSS change an image you give it?
[12:32] In my edit and restyle tests, it did not keep the
[12:35] image: here, the hair and the face changed.
[12:39] Some people are already making MOSS edit LoRAs.
[12:42] But when I recorded this, ComfyUI did not support them in
[12:46] a normal release yet, so there's no edit workflow here.
[12:50] For edits today, use Flux 3 Klein from Episode 39, or Flux 2 Klein.
[12:56] Third, a big size asked directly gives you a different image.
[13:01] With the same prompt and seed, 2048 gave me a different person.
[13:06] So find the image you like at the normal size,
[13:09] and then make it bigger with workflow eight.
[13:12] Next, let's work with your own images.
[13:16] This workflow looks at an image you like, and makes a new one like it.
[13:21] The text encoder looks at your image and writes
[13:23] a detailed prompt, and MOSS generates from it.
[13:27] Load your image in step one: a small bakery, with its name on the sign.
[13:32] Step two is the size of the new image.
[13:35] Pick fifteen thirty-six when your image has
[13:37] small words, so the AI sees them bigger.
[13:40] Press Run.
[13:41] The AI writes the prompt in about two seconds, and Show Text shows it.
[13:47] Drag across Image Compare.
[13:49] It's the same kind of shop, and Rosie's Bakery came
[13:52] back right, but it's a new image, not a copy.
[13:56] You can also add a change at the end of the idea in AI Prompt.
[14:00] Let's type: but at night, with warm light in the window.
[14:04] Run again.
[14:06] The same bakery, now at night.
[14:08] The new images are saved in MOSS Image Remake.
[14:14] Asking MOSS for a big size directly gives you a different image, as we saw.
[14:18] This workflow keeps your image, and makes it twice as big, with real detail.
[14:24] First, make an image you like in workflow one.
[14:27] Then paste the same prompt here, pick the same size, and type the same seed.
[14:32] Step four is the denoise for the second pass:
[14:36] how much MOSS may change the image.
[14:38] 0.35 is a good start.
[14:41] Will it stay the same image?
[14:43] Press Run.
[14:44] About fifty seconds on my card.
[14:47] Preview Image shows the first image, and Save Image saves the big one.
[14:52] Drag across Image Compare.
[14:55] The same barista, now 2048 x 2560.
[14:59] Up close, the hair, the beard, and the latte art have real detail.
[15:05] And the sign stays right.
[15:07] The big image is saved in MOSS Image Upscaled.
[15:12] This one makes your own image twice as big,
[15:15] like a photo, or an image you made with another model.
[15:18] It needs one new file, an upscale model, that goes in upscale models.
[15:24] Load your image in step one.
[15:26] In step two, pick the size before it doubles: 1024 becomes 2048.
[15:33] Step four is the denoise: 0.25 is a good start.
[15:38] Press Run.
[15:39] The text encoder writes a prompt from your image,
[15:41] the upscale model makes it bigger, and MOSS repaints it lightly.
[15:46] About thirty seconds on my card.
[15:49] Drag across Image Compare.
[15:52] The face, the hair, and the sweater get more detail.
[15:57] It looks very close to your original, but it's still a new
[16:00] image: MOSS repaints it, so small details can change.
[16:04] It makes an image bigger, but it doesn't repair
[16:07] it, so scratches on an old photo stay.
[16:10] For small faces in a group photo, use 0.15 or 0.2.
[16:16] Let's try an illustration too: the red panda from workflow one, at 0.25.
[16:22] Run.
[16:23] The fur gets a little more detail, and it stays clean.
[16:27] Every AI upscaler has a harder time with real
[16:30] photos: skin and hair can come out too smooth.
[16:34] With the upscale model alone, the skin looks plastic.
[16:38] The MOSS pass helps a little, but it still doesn't look like real skin.
[16:43] Illustrations work better: on the red panda, the fur gets sharper.
[16:47] So it helps most with illustrations and 3D images,
[16:51] and for photos, keep the denoise low.
[16:54] The big images are saved in MOSS Image Upscaled Pictures.
[17:00] And that was all nine workflows to generate
[17:02] images with MOSS Image, words included.
[17:05] You can download all the workflows for free, the link is in the description.
[17:09] If this episode helped you, a like or a hype
[17:12] in the first week helps the channel a lot.
[17:15] And if you'd like to support the channel,
[17:16] you can become a member with the Join button.
[17:19] One more thing: my website, Pixaroma dot com,
[17:23] has everything from my channel in one place.
[17:26] And it's all free.
[17:28] The menus at the top take you to every page.
[17:31] Under Learn, open the free ComfyUI course.
[17:35] It has every episode in learning order, in eight parts.
[17:39] Click a topic to see only those episodes, like Video, or 3D.
[17:44] Here you sort them by part, by episode number, or newest first.
[17:49] Every episode has its workflows and its own page.
[17:52] ComfyUI Nodes Explained is my new series: each
[17:56] core node, explained with practice workflows.
[17:59] Under Help, Help and setup has short videos to install, update, and fix things.
[18:05] Pick your ComfyUI once, and it shows only the steps for your install.
[18:10] Questions and answers has short answers to what
[18:12] people ask most, with a search box at the top.
[18:16] And Pixaroma nodes shows what each of my nodes does, and how to use it.
[18:21] The link is in the description.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-3dck9wx8` — delete when done._
