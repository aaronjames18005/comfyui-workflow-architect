[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-18qcztfc
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=YFDXCq4qor4
- **Title:** MiniMax H3 in ComfyUI | Character Swap, Talk, Sing & Timeline (Ep41)
- **Uploader:** pixaroma
- **Duration:** 37:18 (2238.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 539 segments (via captions (en-US, manual, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en-US, manual, unknown)._

```
[00:00] Swap the person in your video, make a picture talk
[00:03] or sing, and turn a song into a music video.
[00:07] In today's episode, I have 25 MiniMax H3 workflows.
[00:12] We will test them all, and see what H3 does well, and where it struggles.
[00:17] Before you start, check your versions.
[00:20] Double-click the canvas, and add Version Check.
[00:24] It shows the versions you have.
[00:26] These workflows need ComfyUI 0.42 or newer,
[00:31] and Pixaroma 1.4.239 or newer.
[00:35] An older version needs an update.
[00:38] The Pixaroma help page has the update steps, for every kind of install.
[00:44] Let's look at what every workflow in this episode has in common.
[00:49] When you download the workflows, you get a zip.
[00:52] Unzip it.
[00:53] Put the Episode 41 workflows folder in ComfyUI, then user, default, workflows.
[00:59] That's where ComfyUI looks for your workflows.
[01:02] Inside it, open Media Inputs, and copy all the files
[01:06] into ComfyUI's input folder, not into a subfolder.
[01:10] Then each workflow opens with its own demo files,
[01:13] so you can test it before you use yours.
[01:16] In ComfyUI, the workflows are in Workflows,
[01:19] on the left, in the Episode 41 folder.
[01:23] We start with workflow two, because 23 of the 25 workflows use H3.
[01:28] MiniMax H3 is a video model.
[01:31] It generates video with sound, from your images, videos and audio.
[01:37] Every workflow has these buttons.
[01:39] Open Download Models first.
[01:42] The H3 model goes in diffusion models, in an h3 folder.
[01:46] Create the folder if you don't have it.
[01:48] The text encoder goes in text encoders.
[01:52] It reads your prompt, and it also looks at your images and videos.
[01:56] The two VAE files, one for the video and
[01:59] one for the sound, go in the VAE folder.
[02:02] And the speed LoRA goes in loras, in an h3 folder.
[02:07] It makes H3 finish in four steps instead of twenty.
[02:10] Then restart ComfyUI, or press R to refresh the lists.
[02:16] H3 has its own license, the MiniMax H3 Community License.
[02:20] It's free to use, also for paid videos,
[02:23] and MiniMax claims no rights over the videos you make.
[02:27] Only very big companies, with more than twenty million
[02:30] dollars of revenue a year, need written permission.
[02:33] The license doesn't cover the European Union,
[02:35] the United Kingdom, South Korea and the United States.
[02:39] If you live there, you can ask MiniMax for
[02:42] a license, with their application form.
[02:44] I'm in Europe, and that's what I did.
[02:47] The link to the form is in the description.
[02:50] How to Use has the steps and tips.
[02:53] Nodes Info says what each node does,
[02:56] and Run Times says how long each one takes.
[03:00] All the times are from my card, with 24 gigabytes.
[03:03] Start small: 480 x 864, and five seconds.
[03:08] The first Run takes longer, because ComfyUI loads the models from your disk.
[03:13] After that, they stay loaded.
[03:16] The colors tell you what each node is for.
[03:19] Orange nodes load the models.
[03:21] Blue nodes are the ones you change, numbered in order.
[03:24] Green nodes do the work, and the red one saves.
[03:28] All 25 work this way, so from here on, we go straight to what each one does.
[03:35] Before we swap anyone into a video, we need a good image of the character.
[03:40] This first workflow uses Flux Klein, from Episode 39.
[03:44] Its files are in its own Download Models note.
[03:47] Step one: load one image of your character.
[03:51] The whole body works best.
[03:53] Step two is the prompt.
[03:55] For a real person, leave the words as they are.
[03:58] For a cartoon or a mascot, you can say to keep the same cartoon style.
[04:03] Leave the four view rows as they are, and press Run.
[04:07] In about fifteen seconds, you get a character sheet:
[04:10] a close-up of the face, and the whole body
[04:13] from the front, the side and the back.
[04:16] H3 swaps best from a sheet like this,
[04:18] because it sees the face up close, and the outfit from every side.
[04:23] The back is Klein's best guess, since it never saw the back.
[04:27] So check details like a logo on the back.
[04:30] We'll use sheets like this one in the next workflows.
[04:35] Let's swap the person in a video for your character.
[04:38] The room, the light, the camera, every move, and the original voice stay.
[04:44] Only the person changes.
[04:47] The new file here is the Character Swap LoRA.
[04:50] It's in Download Models, with the other LoRAs.
[04:53] Step one: how many seconds of your video to use.
[04:57] Five seconds is a good start.
[04:59] Step two is the size.
[05:01] 480 x 864 is vertical, for Shorts.
[05:05] Flip it for a wide video.
[05:07] A bigger size, like 704 x 1280, gives more detail, but it takes longer:
[05:13] about two minutes instead of one.
[05:16] And in our tests, a bigger swap sometimes started late.
[05:20] So swap small, and make it sharp with workflow three.
[05:23] In this tutorial, I use small sizes, so every workflow runs fast.
[05:29] Step three: load your video.
[05:32] One person in the shot works best.
[05:34] Step four: load your character, best as a character sheet from workflow one.
[05:39] Step five is Find and Replace.
[05:42] After the word CHARACTER, describe your character
[05:45] in a few words: the hair, the clothes, the colors.
[05:49] The person box can stay as it is.
[05:52] In step six, F keeps the same video every Run, and R makes a new one.
[05:58] Press Run.
[05:59] It takes about a minute on my card.
[06:02] The knight now talks in the same room, with the man's voice.
[06:10] The moves and the camera stay.
[06:15] This one is workflow two, plus a sharp Full HD finish, in the same Run.
[06:20] First it swaps at 480 x 864, where the swap holds best.
[06:25] Then a second H3 pass at 704 x 1280, with a sharpness
[06:30] LoRA, adds detail to the face, the hair and the eyes.
[06:35] And an upscale model doubles it to 1080 x 1920.
[06:39] These two are the new files here.
[06:42] Set steps one to six like in workflow two.
[06:45] Here, the woman talking becomes an astronaut.
[06:48] Leave the size of the sharp pass as it is, and press Run.
[06:52] The quick swap shows up first,
[06:54] and the Full HD video follows, in about four minutes.
[06:58] Both are saved.
[07:02] The second pass can change the face very slightly, but the swap stays.
[07:11] This workflow changes only the head.
[07:14] The body, the clothes, the hands and the moves stay.
[07:19] For a whole new person, use workflow two.
[07:22] Its new file is the Head Swap LoRA.
[07:25] Load your video, with the face clearly visible.
[07:28] Then load the new face: one clear image of the
[07:31] whole head, from the hair down to the chin.
[07:35] In our tests, an image that also showed a
[07:37] red collar put a red jacket on the person.
[07:40] In Find and Replace, describe what you see
[07:43] in the face image, short, with commas.
[07:46] Press Run.
[07:47] About a minute.
[07:51] Look closely: the chin and the beard stay
[07:56] closer to your video than to the new face.
[07:59] Only swap faces you have the right to use:
[08:02] your own, a made-up character, or someone who agreed.
[08:07] This one puts a cartoon or a mascot into your video.
[08:11] It does the same moves, in the same place, with the original music.
[08:16] Load your video, with the whole body in the shot.
[08:19] Then load your character sheet.
[08:22] The sheet matters here.
[08:23] With only a front image, H3 has to guess the back,
[08:27] and in our tests the bunny grew a long tail when the dancer turned.
[08:31] Keep its background plain, too.
[08:33] A busy background comes along into the video.
[08:36] In Find and Replace, describe the person in your video.
[08:40] Press Run.
[08:46] The bunny dances the same dance, in the same room.
[08:52] Here your character goes to a new place,
[08:55] and does exactly the moves of your video.
[08:58] Only the pose comes from the video.
[09:00] The person, the clothes, the place and the
[09:03] light come from your image and your prompt.
[09:07] The new files are the pose models and a Control Net.
[09:11] Load the video with the moves, then your character.
[09:14] Find and Replace has three boxes:
[09:17] your character, what they do, and the new place.
[09:21] Here, she does slow tai chi moves, in a quiet temple courtyard at sunrise.
[09:27] Press Run.
[09:28] The first Run also loads the pose readers, so it takes longer.
[09:37] The stick figure video is saved too.
[09:40] When a move comes out wrong, check there that the pose was read well.
[09:45] This one changes one thing in your video from a sentence.
[09:49] No image needed.
[09:51] The clothes, the hair, a cap or glasses, or something in the room.
[09:56] Everything else stays.
[09:58] The new file is the VFX Edit LoRA.
[10:02] Write one sentence:
[10:04] start with VFX edit, then the change, then while preserving, and what stays.
[10:10] Here: change the man's navy blue polo shirt
[10:13] into a red and black checked flannel shirt.
[10:16] Point at things the way you see them,
[10:18] and never list the thing you change under preserving.
[10:22] Prompt Ideas has eight sentences that worked in our tests.
[10:25] Press Run.
[10:27] He now wears the flannel shirt, and his face, his voice and the room stay.
[10:37] This is workflow seven with images:
[10:40] his clothes become the clothes in your own photos.
[10:44] A sentence can only describe a jacket.
[10:47] An image shows H3 the exact one.
[10:51] It uses a new Pixaroma node, Reference Images.
[10:54] Let's go through it slowly.
[10:56] Drop an image of each piece of clothing on the node, or click Add.
[11:01] One piece per image, on a plain background, like a shop photo.
[11:05] Under each image, you pick what it's for,
[11:08] here Outfit, and give it a short name, like the jacket.
[11:11] Now the sentence.
[11:13] In your prompt, at one means image one, and at two means image two.
[11:19] Click an image's number, and it's added for you.
[11:22] So we write: change his clothes into the jacket at one and the cap at two.
[11:27] The node turns them into the names H3 understands.
[11:31] Prompt sent shows the exact text H3 gets.
[11:35] Each image has a dot on the right side.
[11:38] The dots go into the H3 node, in the same order.
[11:42] For a third piece, add a third image, and wire its dot into the next free input.
[11:48] One tip from our tests: name the colors in your sentence.
[11:52] Without them, the cap kept its words, but its colors changed.
[11:57] Press Run.
[11:58] It takes under a minute.
[12:03] He now wears the jacket and the cap from the photos, and he keeps talking.
[12:09] This one redraws your whole video as a drawing.
[12:13] The moves, the framing and the sound stay.
[12:17] The new file is the Style Transfer LoRA.
[12:20] Pick a style in the dropdown:
[12:22] Anime, Comic Book, Manga, or a Cel-Shaded Cartoon.
[12:27] To add your own, right-click the dropdown for its settings,
[12:30] and paste one sentence that describes the look.
[12:33] In our tests, styles with lines worked best.
[12:37] Watercolor barely changed the video.
[12:39] Press Run.
[12:41] About a minute.
[12:46] The same woman, now as an anime drawing.
[12:52] This one makes a soft or small video sharper and bigger.
[12:56] Here, the small swap from workflow two comes out in Full HD, 1080 x 1920.
[13:03] It uses the sharpness LoRA and the upscale model from workflow three.
[13:08] Load your video.
[13:10] Leave the size at 704 x 1280, and press Run.
[13:17] Why two steps?
[13:20] An upscale model alone only sharpened the edges in our tests.
[13:24] The new detail in the skin, the hair and the eyes comes from the H3 pass.
[13:30] It works on any video, not only swaps.
[13:35] Now we have the same man in four looks.
[13:38] Let's join them into one video, with their sound.
[13:41] This workflow uses another new Pixaroma node, Video Tools.
[13:46] It needs no model, so it runs in seconds.
[13:49] Steps one to four load the clips, one Load Video each, in the order they play.
[13:54] Here: the original, the flannel shirt from workflow seven,
[13:58] the jacket and cap from workflow eight, and the knight from workflow two.
[14:03] Step five is Video Tools.
[14:05] Let's go through it slowly.
[14:07] The timeline at the top shows every clip, and it follows every change you make.
[14:12] Each clip has Cut start and Cut end.
[14:15] They cut frames off the start and the end.
[14:18] At 24 frames a second, 24 frames is one second.
[14:23] Here, each clip keeps the next two and a half seconds of
[14:26] his sentence, so he keeps talking while his look changes.
[14:30] Join decides how the clips meet.
[14:32] Crossfade lays the end of one clip over the
[14:34] start of the next, here for eight frames.
[14:38] Fade in and fade out start from black and end in black,
[14:42] and the sound fades with them.
[14:44] You can also loop the video, or lay one song under the whole thing.
[14:49] Press Run.
[14:50] Play shows a small preview on the node, and the saved video plays on Save Video.
[14:55] His voice runs straight on, while one look melts into the next.
[15:11] In this chapter, we start from one image.
[15:15] Here, your image becomes a video that does what you write:
[15:19] what the person does, how the camera moves, the sounds and the music.
[15:24] The image is the first frame, so the place, the light and the person stay.
[15:30] Load your image, and leave the size at 864 to start.
[15:34] Find and Replace has four boxes.
[15:37] The action, in order, in plain words.
[15:41] One camera move, or none.
[15:43] The sounds of the place.
[15:45] And the music, from your own sentence, or N/A for none.
[15:49] Press Run.
[15:50] About twenty seconds.
[15:57] She waves, looks along the path, laughs,
[16:01] and looks back, in that order, with the music it made.
[16:06] This one makes your image talk.
[16:09] You type the words, and H3 makes the voice itself.
[16:13] No recording needed.
[16:15] Load an image from the waist or chest up, with the face clearly visible.
[16:20] In the first box, type exactly what she says.
[16:23] About two or three words for each second of video.
[16:26] The next box describes the voice,
[16:29] like a young woman with a warm, friendly, clear voice.
[16:33] Keep the action small: a smile, a head move, a light hand gesture.
[16:39] Press Run.
[16:42] She says the line word for word.
[16:48] The voice is made by H3, so it's not your voice.
[16:52] For your own voice, there's the next workflow.
[16:57] Here the voice is your own recording.
[17:00] The mouth follows your words.
[17:02] This uses two new Pixaroma nodes.
[17:05] The first is Load Audio.
[17:07] Load your recording, and you see its waveform.
[17:10] Drag on the waveform to take just the part you want.
[17:13] The second is H3 Audio Sync.
[17:17] It locks your audio into the video while it's made,
[17:20] so the voice in the video is your recording, and the mouth follows it.
[17:24] Set the seconds to the length of your audio, up to fifteen.
[17:28] Use an image from the waist or chest up, with the face big.
[17:32] In our tests, a waist-up image made the mouth
[17:35] follow the words as closely as a real video.
[17:39] A clear voice with short pauses works best,
[17:42] because in the pauses the mouth closes.
[17:44] Press Run.
[17:45] About twenty seconds.
[17:49] Pixa talks with the recorded voice.
[17:55] There's a second demo in this file too: the singer, with a woman's voice.
[18:02] The same nodes, now with a song.
[18:05] The music and the voice in the video are your song.
[18:09] Load your song, and drag on the waveform to the place where the singing begins.
[18:14] Pick how many seconds to use, up to fifteen.
[18:17] A microphone on a stand, like here, stays in place while she moves.
[18:22] Press Run.
[18:23] About 45 seconds for ten seconds of song.
[18:33] She sings the song, and the mouth sings the words.
[18:38] This one uses two models in one Run.
[18:42] Flux Klein dresses her in a new outfit,
[18:44] then H3 makes a video where she turns around once, and ends in that outfit.
[18:50] Load a person standing, facing the camera, from the knees up or the whole body.
[18:56] In Find and Replace, name every piece of the outfit with its color and material.
[19:01] Words on clothes go in quotes, like PIXA on the t-shirt.
[19:06] One seed drives both the image and the video.
[19:09] Press Run.
[19:10] About thirty seconds.
[19:17] She turns around, and the clothes change while her back is turned.
[19:23] H3 makes up to fifteen seconds at a time.
[19:27] For a longer video, there's a new Pixaroma node: H3 Timeline.
[19:32] It tells one long video as scenes.
[19:35] Each scene has its own length, four seconds or more,
[19:39] its own words,
[19:41] and an image when it needs one.
[19:43] Scene one's image is the first frame, and the look of the whole video.
[19:47] The mode decides the sound.
[19:50] Sing uses your song, Talk uses your voice,
[19:53] and Act has no audio, so H3 makes the sound itself.
[19:58] You pick Blend or Cut between two scenes.
[20:01] Blend flows into the next scene, as one shot.
[20:05] Cut starts a new shot from that scene's own
[20:07] image, and the song keeps playing in time.
[20:10] A later image can be a New look, the same person somewhere else,
[20:14] or Add person, someone who joins.
[20:18] Keep holds a scene you like, when you run again.
[20:21] And Window helps big sizes fit in memory.
[20:24] Under each image, the node says what it cuts to fit the video.
[20:28] Click it to choose what stays.
[20:30] We'll use each of these in the next workflows.
[20:35] In this workflow, she sings a whole song,
[20:38] and every few lines she's in a new place.
[20:41] All in one Run, with no cuts.
[20:44] Step one: load your song, and drag on the waveform to where the singing begins.
[20:50] Step two is H3 Timeline: one scene for each part of the song.
[20:55] Give each scene one or two sung lines,
[20:58] and put the changes in the pauses between lines.
[21:01] Then a new place never starts in the middle of a word.
[21:04] Here, nine, ten, ten and twelve seconds make the 41 second song.
[21:10] The four images show the same woman in the same sweater, in four places.
[21:16] I made the kitchen one first, then the other
[21:18] three from it, so she stays the same person.
[21:21] Use clean, full-size images, never a frame grabbed from a video.
[21:26] Press Run.
[21:27] At 480 x 864, it takes about three minutes.
[22:13] Each change of place is a short see-through
[22:15] blend, like a dissolve in a music video.
[22:20] Here's how to use workflow seventeen with your own song and your own images.
[22:25] First, the song.
[22:27] In Load Audio, click Upload to add yours,
[22:30] or pick it from this list if it's already in ComfyUI's input folder.
[22:34] My song is over two minutes long, and I want only thirty seconds of it.
[22:39] My part starts with the second verse,
[22:41] at 59.5 seconds, so I type that in Start At.
[22:45] You can also drag the orange part on the waveform.
[22:48] You don't need to cut the end: H3 Timeline takes
[22:51] only as many seconds as your scenes last.
[22:54] Now the scenes.
[22:55] This workflow has four, and I need three,
[22:58] so on the last one, click the trash icon.
[23:02] Click scene one's image.
[23:03] Click Upload to add your own image,
[23:06] or type part of its name here, and pick it from the list.
[23:10] Scene one is the start image, so it sets the look:
[23:13] vertical, chest up, the face big, the lips closed.
[23:18] In the box, write in one short sentence what happens in this scene.
[23:22] Its length is nine seconds, from the start of the verse to the first pause.
[23:27] For scene two, I click the image, type part of the name, and pick the park.
[23:32] Then I write what he does there.
[23:35] And nine seconds, to the next pause.
[23:39] Scene three gets the room image: click it, find it, and pick it.
[23:43] Again, what he does there.
[23:47] And twelve and a half seconds, to the end of the line.
[23:50] Each change sits in a pause between two sung lines,
[23:53] so a new place never starts in the middle of a word.
[23:57] Now the total is 30.7.
[24:00] Between scenes, Blend makes a soft change, and Cut a clean one.
[24:05] Press Run.
[24:06] Under the time bar, it tells you how much of your song the video uses.
[24:41] My song and my images, in the same workflow.
[24:47] The same song and images, now as a music video with clean cuts.
[24:52] Scenes two to four are set to Cut, the switch on each scene's top line.
[24:57] Each cut scene starts fresh, on its own image,
[25:00] and the song plays straight through.
[25:02] H3 works in small steps, so a cut can land about a third
[25:06] of a second before or after the length you set.
[25:09] Leave a little room on both sides of each pause.
[25:13] Press Run.
[25:14] Here are the three cuts.
[25:33] One clean frame at each cut, and the song keeps going.
[25:38] Now each scene has a different singer,
[25:40] from its own image, with a cut between them.
[25:43] Any mix works: a photo look, a 3D woman, a robot, and a woman in a fox costume.
[25:50] Frame them all the same way: vertical,
[25:53] chest up, the face big, the lips closed in a calm smile.
[25:58] A calm closed mouth is the best start for singing.
[26:01] Give each singer their own place and colors, so every cut reads at once.
[26:06] Press Run.
[26:09] Each singer stays themselves for the whole scene, and the 3D singer stays 3D.
[26:56] This is workflow seventeen with one more scene.
[26:59] On the line about the fox, the fox from the song
[27:02] walks in, and stands on her desk while she sings.
[27:06] In H3 Timeline, that scene's image is set to Add person.
[27:10] It brings in anyone, from one clean image.
[27:14] A person who joins fades out like a ghost at the
[27:16] next scene change, so decide how they leave.
[27:20] To send them away, write it at the end of their scene.
[27:23] To keep them, give the next scene an image with both of them.
[27:26] Keep that scene at about thirteen seconds or less.
[27:30] Press Run.
[27:33] The fox walks in on its line.
[27:41] This one has no song.
[27:43] In each scene, she does what you write, and H3 makes a quiet sound itself.
[27:48] The mode is Act.
[27:50] Write one clear action for each scene, in the order it happens.
[27:55] Five seconds is enough for one action.
[27:57] Act is for moves, not speech.
[28:00] For talking, use workflow thirteen or fourteen.
[28:04] Press Run.
[28:05] Under two minutes.
[28:27] The sip, the typing, closing the laptop with a yawn,
[28:31] and the look at the painting, each one at the right moment.
[28:36] Here the change of place looks like she really goes there.
[28:40] Scene one: she's in the kitchen.
[28:42] Scene two has no image: she puts the mug down, and walks out of the frame.
[28:48] Scene three is the next place, with nobody in it, and she walks in.
[28:52] The empty place is what makes it work:
[28:55] the change happens while the frame is empty,
[28:58] so it reads as her walking from one room to the next.
[29:01] Start that line with She walks into the frame from the left.
[29:05] Press Run.
[29:15] She walks out of the kitchen, and into the room with the desk.
[29:21] Liked three scenes, but not the fourth?
[29:24] Redo only that one.
[29:26] Here, at seed 111, the gallery wall in the
[29:30] last scene came out dark, instead of white.
[29:33] Tick Keep on every scene you like, the switch on each scene's top line.
[29:38] Here, scenes one, two and three.
[29:41] Change the seed, and press Run.
[29:44] The kept scenes come back as they were, and only the last one is made again.
[29:49] At 704 x 1280, that took about three and a half minutes, instead of eight.
[29:54] Keep remembers the last Run until you restart ComfyUI.
[29:58] It also lets go when you change a scene's length, or move a scene.
[30:03] Now the wall is white.
[30:12] Workflow 24 makes the music video at 960 x 1728.
[30:18] That's four times the pixels of 480 x 864, on a 24 gigabyte card.
[30:24] The trick is the Window setting at the bottom of H3 Timeline.
[30:28] Five seconds makes the video in short overlapping pieces, so it fits in memory.
[30:33] It takes about sixteen minutes, so try your scene lengths
[30:37] and words small first, with workflow eighteen.
[30:40] A different size makes a different take, even with the same seed.
[30:44] Press Run.
[30:49] Here's the difference in detail, at the same spot.
[30:56] With this workflow, a small video from this episode comes out in 2K.
[31:06] Here, the knight from workflow two,
[31:08] at 480 x 864, next to the 2K version, 1440 x 2560.
[31:15] It uses NVIDIA's open version of MiniMax's paid Regenerate to 2K.
[31:20] It's a LoRA, made for MiniMax H3.
[31:23] And it uses a new Pixaroma node: H3 Latent Upscale.
[31:27] It makes the video bigger inside H3's own format, with a trained upscale model.
[31:33] You give it the new width and height.
[31:35] If the shape doesn't match your video, it stops and tells you a size that fits.
[31:40] It's based on LBH's H3 latent upscaler, so you don't need an extra node pack.
[31:46] Step one, the seconds.
[31:48] Step two, load your video.
[31:51] Step three is the new size: 2K, or Full HD, which is about twice as fast.
[31:57] For a landscape video, switch to Landscape.
[32:00] Step four is the denoise: how much H3 can redraw.
[32:05] 0.5, the default, adds a lot of new detail.
[32:09] But small things can change.
[32:11] In my tests, at 0.5, blue eyes sometimes turned brown.
[32:17] When the face must stay the same, use 0.3.
[32:21] Less new detail, but here his eyes stay blue.
[32:24] At 0.75, look: it's a different man.
[32:29] Step five, describe your video in one or two plain
[32:32] sentences: who, what they wear, and where.
[32:36] Press Run.
[32:37] On my card, 2K takes about five minutes for five seconds.
[32:44] The moves and the sound stay.
[32:48] H3 Audio Sync locks your video's own sound into the
[32:52] render, so the mouth still follows the words.
[32:55] It's very close to your video,
[32:57] but it's still a new video: every frame is redrawn.
[33:00] It works on other videos too, like this one I filmed with my phone.
[33:04] The style stays, and the small details are redrawn.
[33:08] Workflow ten keeps the face the closest.
[33:11] This one gives more detail, and 2K.
[33:15] The LoRA is big, 8.8 gigabytes.
[33:18] The links are in the Download Models note.
[33:22] The first bonus makes a video from your words, in 2K.
[33:26] H3 first makes the whole video small, 576 x 1024, in about thirty seconds.
[33:41] Then the 2K pass from workflow 25 redraws it, with the same new node.
[33:46] So you see the draft first.
[33:48] Not happy with it?
[33:50] Stop, change the seed, and Run again, before the long part.
[33:54] Step four is the boxes: who, where,
[33:58] the shot, what she does, her voice, and her words.
[34:02] H3 says your words in its own voice, no recording needed.
[34:06] In my tests, it said the line word for word, four out of four.
[34:11] Press Run.
[34:12] The draft appears after about thirty seconds,
[34:15] and the 2K video after about five and a half minutes.
[34:19] At Full HD, this way isn't faster than making the video in one go.
[34:23] It helps at 2K.
[34:26] The second bonus starts on one picture and ends on another.
[34:31] Here, a car turns into a robot.
[34:39] I made both pictures with Nano Banana Pro, in Google Flow:
[34:44] the car first, then the robot, as an edit of the car picture.
[34:48] Same place, same camera.
[34:51] Step two, load the first picture.
[34:53] Step three, load the last one.
[34:56] Step five, the boxes: what's in the picture,
[34:59] what it becomes, and how it changes, step by step.
[35:03] And the sound.
[35:05] Press Run.
[35:06] Full HD takes about two and a half minutes.
[35:09] The video starts exactly on the car, and ends exactly on the robot.
[35:14] In my tests, it worked on four seeds out of four.
[35:18] Why not the 2K pass here?
[35:20] It redraws the first and last frames,
[35:23] so they would no longer match your pictures.
[35:28] Before we finish, let's be honest about where H3 struggles.
[35:32] Full HD fits on my card too, with Window five seconds.
[35:36] But in our tests, its long twelve second scene showed a
[35:40] short double image in the middle, on both seeds I tried.
[35:43] That's why workflow 24 uses 960 x 1728.
[35:48] A person who joins is the least predictable part.
[35:52] In two of six tests, he came in twice in the same scene.
[35:56] When that happens, try another seed.
[35:59] One seed can change the whole look of a scene, like the dark wall we saw.
[36:04] Keep and a new seed fix that.
[36:06] And Talk keeps the image's pose.
[36:09] Hands in pockets stay in pockets,
[36:11] and it follows the voice more than the gesture words.
[36:15] So for big moves, use Sing or Act.
[36:20] And that was all 25 workflows to swap,
[36:23] edit, and bring your images to life with MiniMax H3.
[36:27] You can download all the workflows for free, the link is in the description.
[36:31] If this episode helped you, a like or a hype
[36:34] in the first week helps the channel a lot.
[36:36] And if you'd like to support the channel,
[36:38] you can become a member with the Join button.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-18qcztfc` — delete when done._
