[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-obglay8h
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=uszvBj1Uiwc
- **Title:** Make Images React to Music in ComfyUI + ACE-Step AI Music (Ep15)
- **Uploader:** pixaroma
- **Duration:** 22:05 (1325.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 929 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Welcome to another video tutorial.
[00:04] Welcome to another video tutorial.
[00:04] Welcome to another video tutorial. Today I show you some comfy UI nodes I
[00:06] Today I show you some comfy UI nodes I
[00:06] Today I show you some comfy UI nodes I made. These nodes make your image react
[00:09] made. These nodes make your image react
[00:09] made. These nodes make your image react to music.
[00:11] to music.
[00:11] to music. Do you feel the beat? The beat [music]
[00:13] Do you feel the beat? The beat [music]
[00:13] Do you feel the beat? The beat [music] the beat the the beat the beat the beat
[00:17] the beat the the beat the beat the beat
[00:17] the beat the the beat the beat the beat Let's get [music] started.
[00:22] First, I will show you the nodes I made.
[00:24] First, I will show you the nodes I made.
[00:24] First, I will show you the nodes I made. And at the end of the video, I will show
[00:26] And at the end of the video, I will show
[00:26] And at the end of the video, I will show you a new model from A-Step that can
[00:28] you a new model from A-Step that can
[00:28] you a new model from A-Step that can create music from text.
[00:30] create music from text.
[00:30] create music from text. But first, we need to update Easy
[00:33] But first, we need to update Easy
[00:33] But first, we need to update Easy Installer and the nodes. So,
[00:34] Installer and the nodes. So,
[00:35] Installer and the nodes. So, double-click update Easy Install and it
[00:37] double-click update Easy Install and it
[00:37] double-click update Easy Install and it will update Easy Install for you and
[00:39] will update Easy Install for you and
[00:39] will update Easy Install for you and also my Pixroma nodes to the latest
[00:41] also my Pixroma nodes to the latest
[00:41] also my Pixroma nodes to the latest version.
[00:42] version.
[00:42] version. Ivo did more improvements. So, now there
[00:45] Ivo did more improvements. So, now there
[00:45] Ivo did more improvements. So, now there is one icon and you can launch Easy
[00:47] is one icon and you can launch Easy
[00:47] is one icon and you can launch Easy Installer how you want.
[00:49] Installer how you want.
[00:49] Installer how you want. Plus, if you want more shortcuts on the
[00:50] Plus, if you want more shortcuts on the
[00:50] Plus, if you want more shortcuts on the desktop, you can create them now from
[00:52] desktop, you can create them now from
[00:52] desktop, you can create them now from the little icon next to each button. So,
[00:55] the little icon next to each button. So,
[00:55] the little icon next to each button. So, if I want a Sage Attention icon, I can
[00:58] if I want a Sage Attention icon, I can
[00:58] if I want a Sage Attention icon, I can click here and get that new icon for
[01:00] click here and get that new icon for
[01:00] click here and get that new icon for easy access.
[01:01] easy access.
[01:01] easy access. But I will probably just keep the
[01:03] But I will probably just keep the
[01:03] But I will probably just keep the launcher and just launch the version I
[01:04] launcher and just launch the version I
[01:04] launcher and just launch the version I want.
[01:05] want.
[01:05] want. So, let me open the desktop version.
[01:08] So, let me open the desktop version.
[01:08] So, let me open the desktop version. I noticed there is an update for
[01:09] I noticed there is an update for
[01:09] I noticed there is an update for ComfyUI. Sometimes you need to update it
[01:12] ComfyUI. Sometimes you need to update it
[01:12] ComfyUI. Sometimes you need to update it to get the latest version of nodes. Like
[01:14] to get the latest version of nodes. Like
[01:14] to get the latest version of nodes. Like some nodes we will use on the A-Step
[01:16] some nodes we will use on the A-Step
[01:16] some nodes we will use on the A-Step workflow for music. So, I will update
[01:19] workflow for music. So, I will update
[01:19] workflow for music. So, I will update that also to the latest version. And now
[01:21] that also to the latest version. And now
[01:21] that also to the latest version. And now we have the latest version. I see Ivo
[01:23] we have the latest version. I see Ivo
[01:23] we have the latest version. I see Ivo also added more options here. So, now
[01:26] also added more options here. So, now
[01:26] also added more options here. So, now you can have access to the input folder,
[01:28] you can have access to the input folder,
[01:28] you can have access to the input folder, workflows, and models folder from here
[01:31] workflows, and models folder from here
[01:31] workflows, and models folder from here easily.
[01:32] easily.
[01:32] easily. The first node I want to show you is
[01:33] The first node I want to show you is
[01:33] The first node I want to show you is called Preview Image and you can attach
[01:36] called Preview Image and you can attach
[01:36] called Preview Image and you can attach it to any workflow that generates an
[01:38] it to any workflow that generates an
[01:38] it to any workflow that generates an image. Some of you asked for this. So,
[01:41] image. Some of you asked for this. So,
[01:41] image. Some of you asked for this. So, now you have it. Let's say I use a Z
[01:44] now you have it. Let's say I use a Z
[01:44] now you have it. Let's say I use a Z image workflow.
[01:46] image workflow.
[01:46] image workflow. So, here we have a Save Image node and
[01:48] So, here we have a Save Image node and
[01:48] So, here we have a Save Image node and you have to decide if you add a Preview
[01:50] you have to decide if you add a Preview
[01:50] you have to decide if you add a Preview image or a Save Image node. But
[01:52] image or a Save Image node. But
[01:52] image or a Save Image node. But sometimes you want to preview and decide
[01:54] sometimes you want to preview and decide
[01:54] sometimes you want to preview and decide to save it if you like it. So, now you
[01:56] to save it if you like it. So, now you
[01:56] to save it if you like it. So, now you can.
[01:57] can.
[01:57] can. Double-click on the canvas, search for
[01:59] Double-click on the canvas, search for
[01:59] Double-click on the canvas, search for Preview Image, and choose the one with
[02:01] Preview Image, and choose the one with
[02:01] Preview Image, and choose the one with Pixroma in the name. Drag it next to the
[02:04] Pixroma in the name. Drag it next to the
[02:04] Pixroma in the name. Drag it next to the workflow and connect the image input and
[02:06] workflow and connect the image input and
[02:06] workflow and connect the image input and output. You can change the prefix for
[02:09] output. You can change the prefix for
[02:09] output. You can change the prefix for the file name from here. So, now when I
[02:11] the file name from here. So, now when I
[02:11] the file name from here. So, now when I run the workflow, it didn't save
[02:13] run the workflow, it didn't save
[02:13] run the workflow, it didn't save anything. But you can preview it. You
[02:15] anything. But you can preview it. You
[02:16] anything. But you can preview it. You can adjust the size how you want. And if
[02:18] can adjust the size how you want. And if
[02:18] can adjust the size how you want. And if you don't like the result, you generate
[02:20] you don't like the result, you generate
[02:20] you don't like the result, you generate again to get another generation. If you
[02:22] again to get another generation. If you
[02:22] again to get another generation. If you like this one, you can use Save to
[02:24] like this one, you can use Save to
[02:24] like this one, you can use Save to Output and that will save it like the
[02:26] Output and that will save it like the
[02:26] Output and that will save it like the Save Image node does.
[02:28] Save Image node does.
[02:28] Save Image node does. You can see now it has been saved. And
[02:30] You can see now it has been saved. And
[02:30] You can see now it has been saved. And if I go to the output folder, you can
[02:32] if I go to the output folder, you can
[02:32] if I go to the output folder, you can see it saved with that preview prefix
[02:35] see it saved with that preview prefix
[02:35] see it saved with that preview prefix that you can change to whatever prefix
[02:37] that you can change to whatever prefix
[02:37] that you can change to whatever prefix you want from the node.
[02:38] you want from the node.
[02:38] you want from the node. And if you want to save it in a
[02:40] And if you want to save it in a
[02:40] And if you want to save it in a different folder, you can do that, too,
[02:42] different folder, you can do that, too,
[02:42] different folder, you can do that, too, using the Save to Disk option. Maybe I
[02:45] using the Save to Disk option. Maybe I
[02:45] using the Save to Disk option. Maybe I save it on my desktop in a folder with
[02:47] save it on my desktop in a folder with
[02:47] save it on my desktop in a folder with assets.
[02:49] assets.
[02:49] assets. And there is more. Are you ready for
[02:51] And there is more. Are you ready for
[02:51] And there is more. Are you ready for this? We can continue the workflow after
[02:54] this? We can continue the workflow after
[02:54] this? We can continue the workflow after Preview Image.
[02:55] Preview Image.
[02:55] Preview Image. Maybe I add a Crop node or whatever
[02:57] Maybe I add a Crop node or whatever
[02:57] Maybe I add a Crop node or whatever nodes you want that work with images.
[03:00] nodes you want that work with images.
[03:00] nodes you want that work with images. And after that node, I can add another
[03:01] And after that node, I can add another
[03:01] And after that node, I can add another Preview node. Let me connect it and run
[03:04] Preview node. Let me connect it and run
[03:04] Preview node. Let me connect it and run it. So, now the workflow generates the
[03:06] it. So, now the workflow generates the
[03:06] it. So, now the workflow generates the first image, it crops it, and we have
[03:09] first image, it crops it, and we have
[03:09] first image, it crops it, and we have the second image.
[03:11] the second image.
[03:11] the second image. And we can decide in both cases what to
[03:13] And we can decide in both cases what to
[03:13] And we can decide in both cases what to save. And if you don't like it, you
[03:15] save. And if you don't like it, you
[03:15] save. And if you don't like it, you don't save any of those. So, your output
[03:17] don't save any of those. So, your output
[03:17] don't save any of those. So, your output folder is not full of bad generations.
[03:20] folder is not full of bad generations.
[03:20] folder is not full of bad generations. Let's move now to the next node that I
[03:22] Let's move now to the next node that I
[03:22] Let's move now to the next node that I used to make images react to music. You
[03:25] used to make images react to music. You
[03:25] used to make images react to music. You can search for Audio React to find it or
[03:27] can search for Audio React to find it or
[03:27] can search for Audio React to find it or you can search for Pixroma and find it
[03:30] you can search for Pixroma and find it
[03:30] you can search for Pixroma and find it in the list and add it to the canvas.
[03:32] in the list and add it to the canvas.
[03:32] in the list and add it to the canvas. Another option is to right-click, click
[03:35] Another option is to right-click, click
[03:35] Another option is to right-click, click on Add node, and then in the Pixroma
[03:37] on Add node, and then in the Pixroma
[03:37] on Add node, and then in the Pixroma menu, you have all the nodes I have so
[03:39] menu, you have all the nodes I have so
[03:39] menu, you have all the nodes I have so far, with more to come next month.
[03:41] far, with more to come next month.
[03:41] far, with more to come next month. So, use the option that works best for
[03:43] So, use the option that works best for
[03:43] So, use the option that works best for you.
[03:44] you.
[03:44] you. So, we have the node, but we also need a
[03:46] So, we have the node, but we also need a
[03:46] So, we have the node, but we also need a way to save it after. So, I created
[03:49] way to save it after. So, I created
[03:49] way to save it after. So, I created another node that lets you save MP4
[03:51] another node that lets you save MP4
[03:51] another node that lets you save MP4 videos from image frames.
[03:53] videos from image frames.
[03:53] videos from image frames. It is similar to what we used before on
[03:56] It is similar to what we used before on
[03:56] It is similar to what we used before on one video in episode six, just more
[03:58] one video in episode six, just more
[03:58] one video in episode six, just more minimalist. It only offers MP4 format.
[04:02] minimalist. It only offers MP4 format.
[04:02] minimalist. It only offers MP4 format. So, now I can connect video frames that
[04:05] So, now I can connect video frames that
[04:05] So, now I can connect video frames that are actual images like each frame of a
[04:07] are actual images like each frame of a
[04:07] are actual images like each frame of a video.
[04:08] video.
[04:08] video. Then we also need audio since this node
[04:11] Then we also need audio since this node
[04:11] Then we also need audio since this node works with an image and an audio to make
[04:13] works with an image and an audio to make
[04:13] works with an image and an audio to make the image react. And then in the node,
[04:15] the image react. And then in the node,
[04:15] the image react. And then in the node, we can control frames per second. So, I
[04:18] we can control frames per second. So, I
[04:18] we can control frames per second. So, I want to set that as well to be
[04:19] want to set that as well to be
[04:19] want to set that as well to be consistent. That is the whole workflow.
[04:22] consistent. That is the whole workflow.
[04:22] consistent. That is the whole workflow. Pretty simple. So, where are the
[04:24] Pretty simple. So, where are the
[04:24] Pretty simple. So, where are the settings? We click this button for that.
[04:27] settings? We click this button for that.
[04:27] settings? We click this button for that. And this is a simple interface I made
[04:29] And this is a simple interface I made
[04:29] And this is a simple interface I made for it. So, on top you have two buttons,
[04:31] for it. So, on top you have two buttons,
[04:31] for it. So, on top you have two buttons, one for image and one for audio.
[04:34] one for image and one for audio.
[04:34] one for image and one for audio. This works with only one image and one
[04:36] This works with only one image and one
[04:36] This works with only one image and one audio. You cannot do multiple images at
[04:39] audio. You cannot do multiple images at
[04:39] audio. You cannot do multiple images at once. So, let me upload one image. I
[04:41] once. So, let me upload one image. I
[04:41] once. So, let me upload one image. I will choose this heart image. Then I do
[04:44] will choose this heart image. Then I do
[04:44] will choose this heart image. Then I do the same for audio and it supports a few
[04:46] the same for audio and it supports a few
[04:46] the same for audio and it supports a few formats. Now, the info next to the
[04:48] formats. Now, the info next to the
[04:48] formats. Now, the info next to the button changes to show that we have an
[04:50] button changes to show that we have an
[04:50] button changes to show that we have an image and audio.
[04:52] image and audio.
[04:52] image and audio. And now we can click on the play button
[04:54] And now we can click on the play button
[04:54] And now we can click on the play button to preview the effect.
[04:56] to preview the effect.
[04:56] to preview the effect. >> [music]
[04:59] >> After play, you have a pause button,
[05:02] >> After play, you have a pause button,
[05:02] >> After play, you have a pause button, stop, and also [music] by default, the
[05:04] stop, and also [music] by default, the
[05:04] stop, and also [music] by default, the audio is on loop, so you can keep
[05:06] audio is on loop, so you can keep
[05:06] audio is on loop, so you can keep editing the settings while you preview.
[05:08] editing the settings while you preview.
[05:08] editing the settings while you preview. [music]
[05:09] [music]
[05:09] [music] So, let me stop the music. Then on the
[05:11] So, let me stop the music. Then on the
[05:11] So, let me stop the music. Then on the right, we have the settings, motion,
[05:13] right, we have the settings, motion,
[05:13] right, we have the settings, motion, overlay, audio band, and the export
[05:16] overlay, audio band, and the export
[05:16] overlay, audio band, and the export size. Let me preview again so we can see
[05:19] size. Let me preview again so we can see
[05:19] size. Let me preview again so we can see what each setting does. [music]
[05:21] what each setting does. [music]
[05:21] what each setting does. [music] Try different motion modes and play with
[05:23] Try different motion modes and play with
[05:23] Try different motion modes and play with intensity that decides how strong it
[05:25] intensity that decides how strong it
[05:25] intensity that decides how strong it affects the motion of the image. This
[05:28] affects the motion of the image. This
[05:28] affects the motion of the image. This does not use any AI model. It is made
[05:30] does not use any AI model. It is made
[05:30] does not use any AI model. It is made [music] from code, so it cannot do
[05:32] [music] from code, so it cannot do
[05:32] [music] from code, so it cannot do complex 3D animation. It is just for
[05:35] complex 3D animation. It is just for
[05:35] complex 3D animation. It is just for simple 2D transforms. [music]
[05:37] simple 2D transforms. [music]
[05:38] simple 2D transforms. [music] But a good use case is shorts and reels.
[05:40] But a good use case is shorts and reels.
[05:40] But a good use case is shorts and reels. Instead of having a static image, now
[05:42] Instead of having a static image, now
[05:42] Instead of having a static image, now you have an image that reacts to music,
[05:45] you have an image that reacts to music,
[05:45] you have an image that reacts to music, so it is less boring.
[05:46] so it is less boring.
[05:46] so it is less boring. >> [music]
[05:51] [music]
[05:55] [singing]
[05:57] [singing]
[05:57] [singing] [music]
[05:59] [music]
[05:59] [music] >> When Loop Safe is enabled, the beat
[06:01] >> When Loop Safe is enabled, the beat
[06:01] >> When Loop Safe is enabled, the beat animation is adjusted to loop smoothly,
[06:02] animation is adjusted to loop smoothly,
[06:02] animation is adjusted to loop smoothly, [music]
[06:03] [music]
[06:03] [music] so the video can repeat without any
[06:05] so the video can repeat without any
[06:05] so the video can repeat without any sudden or noticeable jumps.
[06:08] sudden or noticeable jumps.
[06:08] sudden or noticeable jumps. >> [music]
[06:14] [music]
[06:18] [music]
[06:23] [music]
[06:28] [music]
[06:34] [music]
[06:37] [singing]
[06:42] [music]
[06:45] >> For aspect ratio, it always gets the
[06:47] >> For aspect ratio, it always gets the
[06:47] >> For aspect ratio, it always gets the ratio and the size of the image with
[06:49] ratio and the size of the image with
[06:49] ratio and the size of the image with pixels adjusted so it can be saved in
[06:51] pixels adjusted so it can be saved in
[06:51] pixels adjusted so it can be saved in video [music] format. But you can select
[06:53] video [music] format. But you can select
[06:54] video [music] format. But you can select any size and format from here.
[06:56] any size and format from here.
[06:56] any size and format from here. So, let's say I choose a small size. I
[06:58] So, let's say I choose a small size. I
[06:58] So, let's say I choose a small size. I was able to do 4K without problems on a
[07:01] was able to do 4K without problems on a
[07:01] was able to do 4K without problems on a 6 GB VRAM card. When I save it now, it
[07:04] 6 GB VRAM card. When I save it now, it
[07:04] 6 GB VRAM card. When I save it now, it has those settings in the node and I can
[07:06] has those settings in the node and I can
[07:06] has those settings in the node and I can run it to get an MP4 video. Now, it
[07:09] run it to get an MP4 video. Now, it
[07:09] run it to get an MP4 video. Now, it depends on how big the image is and how
[07:12] depends on how big the image is and how
[07:12] depends on how big the image is and how long the audio is.
[07:14] long the audio is.
[07:14] long the audio is. You can use long audio, but I am not
[07:16] You can use long audio, but I am not
[07:16] You can use long audio, but I am not sure how much VRAM it needs if the audio
[07:19] sure how much VRAM it needs if the audio
[07:19] sure how much VRAM it needs if the audio is long.
[07:20] is long.
[07:20] is long. I only tested under a minute, which is
[07:22] I only tested under a minute, which is
[07:22] I only tested under a minute, which is what you usually need for shorts. But it
[07:24] what you usually need for shorts. But it
[07:25] what you usually need for shorts. But it should work for longer.
[07:26] should work for longer.
[07:26] should work for longer. So, now we have the video saved in the
[07:28] So, now we have the video saved in the
[07:28] So, now we have the video saved in the output folder.
[07:30] output folder.
[07:30] output folder. If you don't want it to be saved, you
[07:31] If you don't want it to be saved, you
[07:31] If you don't want it to be saved, you can select preview from here and decide
[07:34] can select preview from here and decide
[07:34] can select preview from here and decide when to save. And you have a download
[07:37] when to save. And you have a download
[07:37] when to save. And you have a download button where the three dots are.
[07:39] button where the three dots are.
[07:39] button where the three dots are. So, we can play it from here or see it
[07:41] So, we can play it from here or see it
[07:41] So, we can play it from here or see it in full [music] screen.
[07:42] in full [music] screen.
[07:42] in full [music] screen. Resize the window how you want. And if
[07:45] Resize the window how you want. And if
[07:45] Resize the window how you want. And if you don't like the effect, you can open
[07:47] you don't like the effect, you can open
[07:47] you don't like the effect, you can open Audio React again [music] and change it.
[07:49] Audio React again [music] and change it.
[07:49] Audio React again [music] and change it. To make it even better, we can connect
[07:51] To make it even better, we can connect
[07:51] To make it even better, we can connect an image and audio to it and it will
[07:53] an image and audio to it and it will
[07:54] an image and audio to it and it will keep the settings. Let me show you.
[07:56] keep the settings. Let me show you.
[07:56] keep the settings. Let me show you. Add a Load Image node and then we
[07:58] Add a Load Image node and then we
[07:58] Add a Load Image node and then we connect the image input and output. So,
[08:01] connect the image input and output. So,
[08:01] connect the image input and output. So, now if I run the workflow with the new
[08:03] now if I run the workflow with the new
[08:03] now if I run the workflow with the new image, it disconnects the image that it
[08:05] image, it disconnects the image that it
[08:05] image, it disconnects the image that it had inside, [music]
[08:07] had inside, [music]
[08:07] had inside, [music] the heart image, and it will use the new
[08:09] the heart image, and it will use the new
[08:09] the heart image, and it will use the new image instead. So, it works.
[08:12] image instead. So, it works.
[08:12] image instead. So, it works. The only problem is that it also kept
[08:14] The only problem is that it also kept
[08:14] The only problem is that it also kept the same size we set on output. To make
[08:17] the same size we set on output. To make
[08:17] the same size we set on output. To make that fit the image we input, I open
[08:19] that fit the image we input, I open
[08:19] that fit the image we input, I open Audio React again and from aspect ratio,
[08:22] Audio React again and from aspect ratio,
[08:22] Audio React again and from aspect ratio, I put the default that was set to
[08:23] I put the default that was set to
[08:23] I put the default that was set to original.
[08:24] original.
[08:24] original. So, most of the time I put original and
[08:27] So, most of the time I put original and
[08:27] So, most of the time I put original and it will make the video in the same ratio
[08:29] it will make the video in the same ratio
[08:29] it will make the video in the same ratio and size as my image.
[08:30] and size as my image.
[08:30] and size as my image. >> [snorts]
[08:30] >> [snorts]
[08:30] >> [snorts] >> So, now if I save it and then I run the
[08:32] >> So, now if I save it and then I run the
[08:33] >> So, now if I save it and then I run the workflow again, I get the same size and
[08:35] workflow again, I get the same size and
[08:35] workflow again, I get the same size and ratio.
[08:36] ratio.
[08:36] ratio. This [music] makes it easier to
[08:37] This [music] makes it easier to
[08:37] This [music] makes it easier to automate. So, now if I change the image
[08:40] automate. So, now if I change the image
[08:40] automate. So, now if I change the image to this bunny explorer and run the
[08:42] to this bunny explorer and run the
[08:42] to this bunny explorer and run the workflow again, I get a new video with
[08:45] workflow again, I get a new video with
[08:45] workflow again, I get a new video with that bunny instead.
[08:46] that bunny instead.
[08:46] that bunny instead. >> [music]
[08:48] >> Let me also add a Load Audio node and
[08:51] >> Let me also add a Load Audio node and
[08:51] >> Let me also add a Load Audio node and then I can connect this node to audio.
[08:54] then I can connect this node to audio.
[08:54] then I can connect this node to audio. Then you can upload an audio file. Let
[08:56] Then you can upload an audio file. Let
[08:56] Then you can upload an audio file. Let me see if I have one saved in the input
[08:58] me see if I have one saved in the input
[08:58] me see if I have one saved in the input folder. So, I have this one from a
[09:00] folder. So, I have this one from a
[09:00] folder. So, I have this one from a previous workflow and now I can run it.
[09:03] previous workflow and now I can run it.
[09:03] previous workflow and now I can run it. The new video should have the new song.
[09:06] The new video should have the new song.
[09:06] The new video should have the new song. If you want to have default settings,
[09:07] If you want to have default settings,
[09:07] If you want to have default settings, you can always right-click on the Audio
[09:10] you can always right-click on the Audio
[09:10] you can always right-click on the Audio React node and choose Fix Node Recreate.
[09:13] React node and choose Fix Node Recreate.
[09:13] React node and choose Fix Node Recreate. Now, if I run it again, the video should
[09:16] Now, if I run it again, the video should
[09:16] Now, if I run it again, the video should have the default settings.
[09:17] have the default settings.
[09:18] have the default settings. So, you can put your logo or all kinds
[09:19] So, you can put your logo or all kinds
[09:19] So, you can put your logo or all kinds of illustrations on the input image and
[09:22] of illustrations on the input image and
[09:22] of illustrations on the input image and see what you can create. You can
[09:23] see what you can create. You can
[09:23] see what you can create. You can generate with the same song for
[09:25] generate with the same song for
[09:25] generate with the same song for different images and then in a video
[09:27] different images and then in a video
[09:27] different images and then in a video editor, you edit it so it changes when
[09:29] editor, you edit it so it changes when
[09:29] editor, you edit it so it changes when you want the next video to start.
[09:31] you want the next video to start.
[09:31] you want the next video to start. So, let me try it for a different
[09:33] So, let me try it for a different
[09:33] So, let me try it for a different project. I upload an image like this one
[09:35] project. I upload an image like this one
[09:35] project. I upload an image like this one of the bunny and then I upload an audio
[09:38] of the bunny and then I upload an audio
[09:38] of the bunny and then I upload an audio file like this Pixapower short audio. I
[09:41] file like this Pixapower short audio. I
[09:41] file like this Pixapower short audio. I like to increase chroma shift and let's
[09:43] like to increase chroma shift and let's
[09:43] like to increase chroma shift and let's test it.
[09:46] >> [music]
[09:55] [music]
[09:58] >> Okay, looks good. You also have a help
[10:00] >> Okay, looks good. You also have a help
[10:00] >> Okay, looks good. You also have a help button here where you can find some
[10:02] button here where you can find some
[10:02] button here where you can find some shortcuts.
[10:03] shortcuts.
[10:03] shortcuts. Now, let me choose a 4K resolution for
[10:05] Now, let me choose a 4K resolution for
[10:05] Now, let me choose a 4K resolution for this one and let me save it. Now, I can
[10:08] this one and let me save it. Now, I can
[10:08] this one and let me save it. Now, I can run the workflow.
[10:09] run the workflow.
[10:09] run the workflow. If you noticed, I made it so when it
[10:11] If you noticed, I made it so when it
[10:11] If you noticed, I made it so when it inputs images or audio from inside the
[10:14] inputs images or audio from inside the
[10:14] inputs images or audio from inside the node, it will disconnect the inputs it
[10:17] node, it will disconnect the inputs it
[10:17] node, it will disconnect the inputs it has. So, just something to keep in mind.
[10:19] has. So, just something to keep in mind.
[10:19] has. So, just something to keep in mind. If I reconnect the bunny explorer now,
[10:22] If I reconnect the bunny explorer now,
[10:22] If I reconnect the bunny explorer now, it will replace the one from inside the
[10:24] it will replace the one from inside the
[10:24] it will replace the one from inside the node. So, it will always keep only one
[10:27] node. So, it will always keep only one
[10:27] node. So, it will always keep only one image or audio either from the input or
[10:30] image or audio either from the input or
[10:30] image or audio either from the input or from inside the node.
[10:31] from inside the node.
[10:31] from inside the node. And if you go in the console, you can
[10:33] And if you go in the console, you can
[10:33] And if you go in the console, you can see some info about the number of
[10:35] see some info about the number of
[10:35] see some info about the number of frames, size, frames per second, and how
[10:39] frames, size, frames per second, and how
[10:39] frames, size, frames per second, and how much time it takes. That depends on the
[10:41] much time it takes. That depends on the
[10:41] much time it takes. That depends on the image size and audio length.
[10:44] image size and audio length.
[10:44] image size and audio length. And if we go inside, you can change the
[10:46] And if we go inside, you can change the
[10:46] And if we go inside, you can change the frames per second from here.
[10:51] So, let me show you in full screen what
[10:52] So, let me show you in full screen what
[10:52] So, let me show you in full screen what I got.
[10:56] >> [music]
[11:06] [music]
[11:09] >> If you want to make the project a bit
[11:10] >> If you want to make the project a bit
[11:10] >> If you want to make the project a bit more complex, you can use CapCut or a
[11:13] more complex, you can use CapCut or a
[11:13] more complex, you can use CapCut or a video editor for that. Let me show you
[11:15] video editor for that. Let me show you
[11:15] video editor for that. Let me show you what I did in 20 minutes.
[11:17] what I did in 20 minutes.
[11:17] what I did in 20 minutes. So, I used a load image and a load audio
[11:20] So, I used a load image and a load audio
[11:20] So, I used a load image and a load audio here. So, I can keep the same audio
[11:22] here. So, I can keep the same audio
[11:22] here. So, I can keep the same audio constant and just replace the image. I
[11:25] constant and just replace the image. I
[11:25] constant and just replace the image. I can also adjust settings for some if I
[11:27] can also adjust settings for some if I
[11:27] can also adjust settings for some if I need. Then, I created a few images with
[11:30] need. Then, I created a few images with
[11:30] need. Then, I created a few images with AI and with the workflow you saw, I
[11:32] AI and with the workflow you saw, I
[11:32] AI and with the workflow you saw, I generated 12 different videos using the
[11:34] generated 12 different videos using the
[11:34] generated 12 different videos using the same audio.
[11:35] same audio.
[11:36] same audio. Then in CapCut, I added them on a
[11:37] Then in CapCut, I added them on a
[11:37] Then in CapCut, I added them on a different layer.
[11:39] different layer.
[11:39] different layer. I muted the audio for each of those
[11:41] I muted the audio for each of those
[11:41] I muted the audio for each of those videos and I cut the portions I wanted,
[11:44] videos and I cut the portions I wanted,
[11:44] videos and I cut the portions I wanted, leaving only the parts I wanted to be
[11:45] leaving only the parts I wanted to be
[11:45] leaving only the parts I wanted to be visible.
[11:46] visible.
[11:46] visible. That way, it is still in sync with the
[11:48] That way, it is still in sync with the
[11:48] That way, it is still in sync with the music, but it shows only the parts I
[11:50] music, but it shows only the parts I
[11:50] music, but it shows only the parts I want.
[11:51] want.
[11:51] want. You can add more effects in a video
[11:53] You can add more effects in a video
[11:53] You can add more effects in a video editor to make it more complex or
[11:55] editor to make it more complex or
[11:55] editor to make it more complex or combine it with other AI videos.
[11:58] combine it with other AI videos.
[11:58] combine it with other AI videos. But in this case,
[11:59] But in this case,
[11:59] But in this case, I just cut the videos.
[12:01] I just cut the videos.
[12:01] I just cut the videos. Let me show you what I got.
[12:05] >> [music]
[12:11] [music]
[12:14] [singing]
[12:20] [music and singing]
[12:37] [music]
[12:53] [music]
[13:02] [music]
[13:05] >> So, as you can see, even if it is not a
[13:07] >> So, as you can see, even if it is not a
[13:07] >> So, as you can see, even if it is not a complex node, with a bit of creativity,
[13:10] complex node, with a bit of creativity,
[13:10] complex node, with a bit of creativity, you can make some shorts that are not
[13:11] you can make some shorts that are not
[13:11] you can make some shorts that are not static and have some movement. Now, let
[13:14] static and have some movement. Now, let
[13:14] static and have some movement. Now, let me show you the last workflow
[13:16] me show you the last workflow
[13:16] me show you the last workflow that can create some music. In my
[13:18] that can create some music. In my
[13:18] that can create some music. In my opinion, it is still far from Suno AI.
[13:21] opinion, it is still far from Suno AI.
[13:21] opinion, it is still far from Suno AI. That is why the music you heard so far
[13:23] That is why the music you heard so far
[13:23] That is why the music you heard so far in the examples is made with Suno AI.
[13:26] in the examples is made with Suno AI.
[13:26] in the examples is made with Suno AI. But let's see what this new model can do
[13:28] But let's see what this new model can do
[13:28] But let's see what this new model can do since it is free.
[13:30] since it is free.
[13:30] since it is free. You will need to download four models.
[13:32] You will need to download four models.
[13:32] You will need to download four models. First is the main model. So, click on
[13:34] First is the main model. So, click on
[13:34] First is the main model. So, click on download model, go to the ComfyUI
[13:37] download model, go to the ComfyUI
[13:37] download model, go to the ComfyUI folder, look for the models folder, and
[13:40] folder, look for the models folder, and
[13:40] folder, look for the models folder, and then the diffusion models folder.
[13:42] then the diffusion models folder.
[13:42] then the diffusion models folder. Here, to stay organized, create a folder
[13:45] Here, to stay organized, create a folder
[13:45] Here, to stay organized, create a folder called A-Step and save the model there.
[13:49] called A-Step and save the model there.
[13:49] called A-Step and save the model there. So, you have these three nodes on the
[13:51] So, you have these three nodes on the
[13:51] So, you have these three nodes on the right and you will need to select the
[13:53] right and you will need to select the
[13:53] right and you will need to select the models once you download them. Press the
[13:55] models once you download them. Press the
[13:55] models once you download them. Press the R key to refresh if the node does not
[13:58] R key to refresh if the node does not
[13:58] R key to refresh if the node does not see them.
[13:59] see them.
[13:59] see them. For the dual clip node, we need two
[14:01] For the dual clip node, we need two
[14:01] For the dual clip node, we need two models. So, make sure you download both
[14:03] models. So, make sure you download both
[14:03] models. So, make sure you download both models in the text encoders folder. You
[14:05] models in the text encoders folder. You
[14:05] models in the text encoders folder. You also need the VAE model that goes in the
[14:08] also need the VAE model that goes in the
[14:08] also need the VAE model that goes in the VAE folder.
[14:09] VAE folder.
[14:09] VAE folder. So, once the models finish downloading,
[14:12] So, once the models finish downloading,
[14:12] So, once the models finish downloading, you refresh ComfyUI and select the
[14:14] you refresh ComfyUI and select the
[14:14] you refresh ComfyUI and select the models and it should be good to go.
[14:17] models and it should be good to go.
[14:17] models and it should be good to go. I organized the settings you use most
[14:19] I organized the settings you use most
[14:19] I organized the settings you use most often so you can find them easily.
[14:21] often so you can find them easily.
[14:21] often so you can find them easily. The audio duration is in seconds. They
[14:24] The audio duration is in seconds. They
[14:24] The audio duration is in seconds. They say on the model page that it can do
[14:25] say on the model page that it can do
[14:25] say on the model page that it can do between 10 seconds and 10 minutes. So,
[14:28] between 10 seconds and 10 minutes. So,
[14:28] between 10 seconds and 10 minutes. So, you change that here.
[14:30] you change that here.
[14:30] you change that here. Then for seed, I put fixed. So, if you
[14:33] Then for seed, I put fixed. So, if you
[14:33] Then for seed, I put fixed. So, if you like something, you can make small
[14:34] like something, you can make small
[14:34] like something, you can make small adjustments to prompts or lyrics and you
[14:37] adjustments to prompts or lyrics and you
[14:37] adjustments to prompts or lyrics and you can just change the number or use the
[14:39] can just change the number or use the
[14:39] can just change the number or use the arrows.
[14:40] arrows.
[14:40] arrows. Then you have beats per minute or tempo,
[14:43] Then you have beats per minute or tempo,
[14:43] Then you have beats per minute or tempo, which controls how fast the rhythm is.
[14:46] which controls how fast the rhythm is.
[14:46] which controls how fast the rhythm is. But you can also use it without those
[14:47] But you can also use it without those
[14:47] But you can also use it without those nodes if you want since you have the
[14:49] nodes if you want since you have the
[14:49] nodes if you want since you have the settings in this big node.
[14:51] settings in this big node.
[14:51] settings in this big node. You can see the seed, BPM, and duration
[14:54] You can see the seed, BPM, and duration
[14:54] You can see the seed, BPM, and duration here. Also, time signature, the language
[14:57] here. Also, time signature, the language
[14:57] here. Also, time signature, the language of your lyrics, and key scale.
[14:59] of your lyrics, and key scale.
[14:59] of your lyrics, and key scale. If you don't know about music, you can
[15:01] If you don't know about music, you can
[15:01] If you don't know about music, you can ask ChatGPT and it will tell you what to
[15:03] ask ChatGPT and it will tell you what to
[15:03] ask ChatGPT and it will tell you what to use for the type of music you want. So,
[15:06] use for the type of music you want. So,
[15:06] use for the type of music you want. So, let me undo those nodes. If you plan to
[15:09] let me undo those nodes. If you plan to
[15:09] let me undo those nodes. If you plan to use lyrics in different languages, you
[15:11] use lyrics in different languages, you
[15:11] use lyrics in different languages, you have a few options here. You should know
[15:13] have a few options here. You should know
[15:13] have a few options here. You should know that even in English, it does not read
[15:15] that even in English, it does not read
[15:15] that even in English, it does not read the lyrics correctly all the time. It
[15:17] the lyrics correctly all the time. It
[15:17] the lyrics correctly all the time. It can miss some words.
[15:19] can miss some words.
[15:19] can miss some words. And for key scale, that is for those who
[15:21] And for key scale, that is for those who
[15:21] And for key scale, that is for those who have more experience with music.
[15:23] have more experience with music.
[15:23] have more experience with music. So, let's run the workflow to see what
[15:25] So, let's run the workflow to see what
[15:25] So, let's run the workflow to see what it can create. Since I did not add any
[15:28] it can create. Since I did not add any
[15:28] it can create. Since I did not add any lyrics, we will get an instrumental
[15:30] lyrics, we will get an instrumental
[15:30] lyrics, we will get an instrumental song.
[15:31] song.
[15:31] song. And we can preview the result in the
[15:32] And we can preview the result in the
[15:32] And we can preview the result in the save audio node and the files are saved
[15:35] save audio node and the files are saved
[15:35] save audio node and the files are saved in the audio folder inside the output
[15:37] in the audio folder inside the output
[15:37] in the audio folder inside the output folder.
[16:03] So, for this seed, it sounds okay, but
[16:06] So, for this seed, it sounds okay, but
[16:06] So, for this seed, it sounds okay, but not all seeds or styles will sound
[16:07] not all seeds or styles will sound
[16:07] not all seeds or styles will sound right. So, you need a few tries to get
[16:09] right. So, you need a few tries to get
[16:09] right. So, you need a few tries to get something nice.
[16:11] something nice.
[16:11] something nice. You can use ChatGPT or Gemini.
[16:14] You can use ChatGPT or Gemini.
[16:14] You can use ChatGPT or Gemini. There are many custom GPTs for Suno that
[16:17] There are many custom GPTs for Suno that
[16:17] There are many custom GPTs for Suno that you can find, but even in a simple chat,
[16:19] you can find, but even in a simple chat,
[16:19] you can find, but even in a simple chat, you can ask for a prompt and lyrics for
[16:21] you can ask for a prompt and lyrics for
[16:21] you can ask for a prompt and lyrics for a text-to-music AI and maybe ask to
[16:24] a text-to-music AI and maybe ask to
[16:24] a text-to-music AI and maybe ask to include key scale and BPM so you know
[16:27] include key scale and BPM so you know
[16:27] include key scale and BPM so you know what to put in the settings.
[16:29] what to put in the settings.
[16:29] what to put in the settings. So, you can see it gave me in the prompt
[16:30] So, you can see it gave me in the prompt
[16:30] So, you can see it gave me in the prompt the scale D minor in this case and BPM
[16:34] the scale D minor in this case and BPM
[16:34] the scale D minor in this case and BPM or tempo is 140.
[16:36] or tempo is 140.
[16:36] or tempo is 140. So, let me copy this prompt and I will
[16:39] So, let me copy this prompt and I will
[16:39] So, let me copy this prompt and I will paste the prompt in ComfyUI here on top
[16:41] paste the prompt in ComfyUI here on top
[16:41] paste the prompt in ComfyUI here on top of the node.
[16:43] of the node.
[16:43] of the node. I will change this to D minor so it fits
[16:45] I will change this to D minor so it fits
[16:45] I will change this to D minor so it fits and BPM I will change to 140.
[16:49] and BPM I will change to 140.
[16:49] and BPM I will change to 140. And for the verse, it is kind of too
[16:51] And for the verse, it is kind of too
[16:51] And for the verse, it is kind of too long and it did not include any tags.
[16:53] long and it did not include any tags.
[16:53] long and it did not include any tags. So, let me ask it again to make it
[16:55] So, let me ask it again to make it
[16:55] So, let me ask it again to make it shorter and to include tags like verse
[16:57] shorter and to include tags like verse
[16:57] shorter and to include tags like verse one.
[16:58] one.
[16:58] one. Since the model recognizes that like
[17:00] Since the model recognizes that like
[17:00] Since the model recognizes that like Suno AI does.
[17:02] Suno AI does.
[17:02] Suno AI does. So, we got something. Let me copy that.
[17:04] So, we got something. Let me copy that.
[17:04] So, we got something. Let me copy that. Now, I go to the lyrics field and paste
[17:06] Now, I go to the lyrics field and paste
[17:07] Now, I go to the lyrics field and paste it there and let's run the workflow.
[17:09] it there and let's run the workflow.
[17:09] it there and let's run the workflow. And if you wonder how long it takes, we
[17:11] And if you wonder how long it takes, we
[17:11] And if you wonder how long it takes, we can look in the console.
[17:13] can look in the console.
[17:13] can look in the console. For a 2-minute song on a 24 GB VRAM
[17:16] For a 2-minute song on a 24 GB VRAM
[17:16] For a 2-minute song on a 24 GB VRAM card, it takes around 20 to 30 seconds.
[17:19] card, it takes around 20 to 30 seconds.
[17:19] card, it takes around 20 to 30 seconds. Let's hear what we got.
[17:24] >> [music]
[17:29] [music]
[17:47] [music]
[17:48] [music]
[17:48] [music] [singing]
[17:55] [music]
[18:04] [music]
[18:10] [music]
[18:21] [music]
[18:26] [music]
[18:31] [music]
[18:37] [music]
[18:42] [singing]
[18:44] [singing]
[18:44] [singing] [music]
[18:48] [singing]
[18:52] [music]
[18:53] [music]
[18:53] [music] [singing]
[19:01] [music]
[19:08] [music]
[19:11] >> So, you see the problem is with the
[19:13] >> So, you see the problem is with the
[19:13] >> So, you see the problem is with the lyrics. It does not read all the words
[19:16] lyrics. It does not read all the words
[19:16] lyrics. It does not read all the words and I am not sure if it was the style of
[19:18] and I am not sure if it was the style of
[19:18] and I am not sure if it was the style of music, but it reads the words like it is
[19:20] music, but it reads the words like it is
[19:20] music, but it reads the words like it is mumbling. You can barely understand it.
[19:23] mumbling. You can barely understand it.
[19:23] mumbling. You can barely understand it. Let me try now to do a country love song
[19:25] Let me try now to do a country love song
[19:25] Let me try now to do a country love song to see how this one sounds. So, I got
[19:27] to see how this one sounds. So, I got
[19:27] to see how this one sounds. So, I got the prompt for it. I will change to G
[19:29] the prompt for it. I will change to G
[19:29] the prompt for it. I will change to G major and 90 BPM in this case.
[19:32] major and 90 BPM in this case.
[19:32] major and 90 BPM in this case. Then I have a few short verses that
[19:34] Then I have a few short verses that
[19:34] Then I have a few short verses that might help it read everything better
[19:35] might help it read everything better
[19:35] might help it read everything better this way. Let me paste it here and run
[19:38] this way. Let me paste it here and run
[19:38] this way. Let me paste it here and run the workflow.
[19:50] >> Sunset
[19:52] >> Sunset
[19:52] >> Sunset [music] falling on your smile.
[19:56] Dust road, we stayed awhile.
[20:00] Dust road, we stayed awhile.
[20:00] Dust road, we stayed awhile. >> [music]
[20:01] >> [music]
[20:01] >> [music] >> Your hand fitting into mine.
[20:07] Feel like home [music] for the first
[20:09] Feel like home [music] for the first
[20:09] Feel like home [music] for the first time.
[20:11] time.
[20:11] time. You're my slow song in the night.
[20:16] My calming
[20:17] My calming
[20:17] My calming >> [music]
[20:18] >> [music]
[20:18] >> [music] >> every fight.
[20:21] If the world [music]
[20:22] If the world [music]
[20:22] If the world [music] fades out
[20:24] fades out
[20:24] fades out of you,
[20:27] I still [music] got me [singing]
[20:29] I still [music] got me [singing]
[20:29] I still [music] got me [singing] and you.
[20:35] And just to see the difference, let me
[20:37] And just to see the difference, let me
[20:37] And just to see the difference, let me compare it really quick. Same prompt and
[20:39] compare it really quick. Same prompt and
[20:39] compare it really quick. Same prompt and lyrics in Suno AI.
[20:50] Mhm,
[20:52] Mhm,
[20:52] Mhm, sunset falling [music] on your smile.
[20:57] Dust road, we stayed [music] awhile.
[21:03] Your [singing] hand fitting into mine.
[21:05] Your [singing] hand fitting into mine.
[21:05] Your [singing] hand fitting into mine. [music]
[21:07] [music]
[21:07] [music] Feel like home for the first time.
[21:12] Feel like home for the first time.
[21:12] Feel like home for the first time. You're my slow song in the night.
[21:17] >> [music]
[21:17] >> [music]
[21:17] >> [music] >> My calming
[21:20] >> My calming
[21:20] >> My calming every fight.
[21:23] If the world [music]
[21:24] If the world [music]
[21:24] If the world [music] fades [singing] out of you,
[21:28] fades [singing] out of you,
[21:28] fades [singing] out of you, I still [music]
[21:29] I still [music]
[21:29] I still [music] got me and you.
[21:35] Thank you for watching.
[21:37] Thank you for watching.
[21:37] Thank you for watching. Leave a like and a comment if you found
[21:40] Leave a like and a comment if you found
[21:40] Leave a like and a comment if you found [music] this video helpful.
[21:43] [music] this video helpful.
[21:43] [music] this video helpful. Thank you, legends. Legends. Thank you,
[21:45] Thank you, legends. Legends. Thank you,
[21:45] Thank you, legends. Legends. Thank you, all subscribers. [music]
[21:47] all subscribers. [music]
[21:47] all subscribers. [music] Thank you, the person behind the screen
[21:49] Thank you, the person behind the screen
[21:49] Thank you, the person behind the screen that pressed the like button right now.
[21:51] that pressed the like button right now.
[21:51] that pressed the like button right now. Press it. Press that button.
[21:53] Press it. Press that button.
[21:53] Press it. Press that button. >> And that is all for today. Have a great
[21:55] >> And that is all for today. Have a great
[21:55] >> And that is all for today. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-obglay8h` — delete when done._
