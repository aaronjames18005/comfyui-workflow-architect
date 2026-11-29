[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-ehll_q72
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=dXH7Qx9pzyc
- **Title:** ComfyUI Pixaroma Nodes: New Load Image, Notify & Utility Nodes (Ep17)
- **Uploader:** pixaroma
- **Duration:** 21:54 (1314.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1138 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] In today's episode, I'll show you some
[00:01] In today's episode, I'll show you some
[00:01] In today's episode, I'll show you some new nodes I created, plus a bunch of
[00:03] new nodes I created, plus a bunch of
[00:03] new nodes I created, plus a bunch of cool updates you asked for in existing
[00:05] cool updates you asked for in existing
[00:05] cool updates you asked for in existing nodes. From a brand new load image node
[00:08] nodes. From a brand new load image node
[00:08] nodes. From a brand new load image node and workflow finish notifications to
[00:10] and workflow finish notifications to
[00:10] and workflow finish notifications to handy utility nodes that make ComfyUI
[00:12] handy utility nodes that make ComfyUI
[00:12] handy utility nodes that make ComfyUI smoother and easier to use. If you
[00:15] smoother and easier to use. If you
[00:15] smoother and easier to use. If you updated easy install recently, you
[00:17] updated easy install recently, you
[00:17] updated easy install recently, you should have this launcher. And from
[00:19] should have this launcher. And from
[00:19] should have this launcher. And from here, you can click this button to
[00:21] here, you can click this button to
[00:21] here, you can click this button to update easy install. If you don't see
[00:23] update easy install. If you don't see
[00:23] update easy install. If you don't see it, you can use the dot bat file from
[00:26] it, you can use the dot bat file from
[00:26] it, you can use the dot bat file from the ComfyUI folder to update it. Then,
[00:29] the ComfyUI folder to update it. Then,
[00:29] the ComfyUI folder to update it. Then, we can start ComfyUI from this button.
[00:32] we can start ComfyUI from this button.
[00:32] we can start ComfyUI from this button. You will sometimes see that there is a
[00:34] You will sometimes see that there is a
[00:34] You will sometimes see that there is a new ComfyUI update, and you can use this
[00:36] new ComfyUI update, and you can use this
[00:36] new ComfyUI update, and you can use this button to update it. Wait for it to
[00:38] button to update it. Wait for it to
[00:39] button to update it. Wait for it to finish, and after that, you should have
[00:40] finish, and after that, you should have
[00:40] finish, and after that, you should have the latest version. By the way, in the
[00:43] the latest version. By the way, in the
[00:43] the latest version. By the way, in the latest version, you now have the most
[00:45] latest version, you now have the most
[00:45] latest version, you now have the most useful folders here in the launcher. So,
[00:48] useful folders here in the launcher. So,
[00:48] useful folders here in the launcher. So, I can quickly open the models folder if
[00:50] I can quickly open the models folder if
[00:50] I can quickly open the models folder if I want, and you can just drag the models
[00:52] I want, and you can just drag the models
[00:52] I want, and you can just drag the models into the right folder. You can also
[00:55] into the right folder. You can also
[00:55] into the right folder. You can also check the other folders for workflows,
[00:57] check the other folders for workflows,
[00:57] check the other folders for workflows, input, and output. And in the console,
[01:00] input, and output. And in the console,
[01:00] input, and output. And in the console, you can see how many Pixeloma nodes we
[01:02] you can see how many Pixeloma nodes we
[01:02] you can see how many Pixeloma nodes we have. So, we have a few more nodes today
[01:04] have. So, we have a few more nodes today
[01:04] have. So, we have a few more nodes today compared to last week. So, now that
[01:07] compared to last week. So, now that
[01:07] compared to last week. So, now that everything is updated, we can start
[01:09] everything is updated, we can start
[01:09] everything is updated, we can start working. And speaking of folders, now we
[01:12] working. And speaking of folders, now we
[01:12] working. And speaking of folders, now we also have the folders here in the
[01:13] also have the folders here in the
[01:13] also have the folders here in the desktop version of easy installer. So,
[01:16] desktop version of easy installer. So,
[01:16] desktop version of easy installer. So, it's really easy to find the output
[01:18] it's really easy to find the output
[01:18] it's really easy to find the output folder now. Here is the input folder,
[01:21] folder now. Here is the input folder,
[01:21] folder now. Here is the input folder, then we have the workflows folder, where
[01:23] then we have the workflows folder, where
[01:23] then we have the workflows folder, where you can organize your folders into
[01:24] you can organize your folders into
[01:25] you can organize your folders into subfolders, and place the workflows you
[01:27] subfolders, and place the workflows you
[01:27] subfolders, and place the workflows you downloaded from my GitHub page or
[01:29] downloaded from my GitHub page or
[01:29] downloaded from my GitHub page or Discord. All free, of course. And then,
[01:32] Discord. All free, of course. And then,
[01:32] Discord. All free, of course. And then, in the workflows menu, if some workflows
[01:35] in the workflows menu, if some workflows
[01:35] in the workflows menu, if some workflows don't appear, you can use the refresh
[01:38] don't appear, you can use the refresh
[01:38] don't appear, you can use the refresh button. So, let's open a workflow from
[01:40] button. So, let's open a workflow from
[01:40] button. So, let's open a workflow from episode 4 so I can show you real
[01:42] episode 4 so I can show you real
[01:42] episode 4 so I can show you real practical examples for the nodes using
[01:45] practical examples for the nodes using
[01:45] practical examples for the nodes using the Klein 1 image edit workflow. We used
[01:48] the Klein 1 image edit workflow. We used
[01:48] the Klein 1 image edit workflow. We used this workflow in a few episodes already,
[01:50] this workflow in a few episodes already,
[01:50] this workflow in a few episodes already, so you should have the models by now. If
[01:52] so you should have the models by now. If
[01:52] so you should have the models by now. If not, just use the Pixeloma node to
[01:54] not, just use the Pixeloma node to
[01:54] not, just use the Pixeloma node to download them. So, if I run this
[01:57] download them. So, if I run this
[01:57] download them. So, if I run this workflow, it shows how I can edit an
[01:59] workflow, it shows how I can edit an
[01:59] workflow, it shows how I can edit an image using the flux client model.
[02:01] image using the flux client model.
[02:01] image using the flux client model. And while it is rendering, let me show
[02:03] And while it is rendering, let me show
[02:03] And while it is rendering, let me show you these new buttons also for
[02:05] you these new buttons also for
[02:05] you these new buttons also for screenshots and video recording.
[02:08] screenshots and video recording.
[02:08] screenshots and video recording. And from this menu, you have a lot of
[02:10] And from this menu, you have a lot of
[02:10] And from this menu, you have a lot of other tools that you can explore like
[02:12] other tools that you can explore like
[02:12] other tools that you can explore like the bat files from the add-ons folder,
[02:15] the bat files from the add-ons folder,
[02:15] the bat files from the add-ons folder, different torch options and tools.
[02:18] different torch options and tools.
[02:18] different torch options and tools. And check the advanced tab for more
[02:20] And check the advanced tab for more
[02:20] And check the advanced tab for more options like different input and output
[02:22] options like different input and output
[02:22] options like different input and output folders.
[02:23] folders.
[02:23] folders. Give it a try and see what it can do.
[02:25] Give it a try and see what it can do.
[02:25] Give it a try and see what it can do. And the home page is the actual GitHub
[02:27] And the home page is the actual GitHub
[02:27] And the home page is the actual GitHub page for this easy installer. So, you
[02:29] page for this easy installer. So, you
[02:29] page for this easy installer. So, you can check what's new.
[02:31] can check what's new.
[02:31] can check what's new. So, for this workflow, I had
[02:32] So, for this workflow, I had
[02:32] So, for this workflow, I had instructions to replace the background
[02:34] instructions to replace the background
[02:34] instructions to replace the background in the image. And here in this image
[02:36] in the image. And here in this image
[02:36] in the image. And here in this image compare node, we can compare the before
[02:38] compare node, we can compare the before
[02:38] compare node, we can compare the before and after.
[02:40] and after.
[02:40] and after. But, let me show you how you can use
[02:41] But, let me show you how you can use
[02:41] But, let me show you how you can use Pixel Roma nodes to get even more
[02:43] Pixel Roma nodes to get even more
[02:43] Pixel Roma nodes to get even more control over what the workflow does.
[02:45] control over what the workflow does.
[02:45] control over what the workflow does. Let's start with save image that only
[02:48] Let's start with save image that only
[02:48] Let's start with save image that only saves an image and doesn't give you more
[02:49] saves an image and doesn't give you more
[02:49] saves an image and doesn't give you more options.
[02:51] options.
[02:51] options. I will delete that node and instead, I
[02:53] I will delete that node and instead, I
[02:53] I will delete that node and instead, I will search for preview image Pixel Roma
[02:55] will search for preview image Pixel Roma
[02:56] will search for preview image Pixel Roma version and I will add that to the
[02:57] version and I will add that to the
[02:58] version and I will add that to the canvas.
[02:59] canvas.
[02:59] canvas. Then from VAE decode, I will connect it.
[03:02] Then from VAE decode, I will connect it.
[03:02] Then from VAE decode, I will connect it. So, now when I run it, I will get a
[03:03] So, now when I run it, I will get a
[03:03] So, now when I run it, I will get a preview image and I can decide if I want
[03:05] preview image and I can decide if I want
[03:05] preview image and I can decide if I want to save it or not. But, you already knew
[03:07] to save it or not. But, you already knew
[03:07] to save it or not. But, you already knew that from the last episodes.
[03:09] that from the last episodes.
[03:09] that from the last episodes. So, to convert it to a save image node,
[03:12] So, to convert it to a save image node,
[03:12] So, to convert it to a save image node, we just select save from here. So, now
[03:14] we just select save from here. So, now
[03:14] we just select save from here. So, now it will always save.
[03:16] it will always save.
[03:16] it will always save. And what is new that some of you asked
[03:18] And what is new that some of you asked
[03:18] And what is new that some of you asked for besides save to disk and save to
[03:20] for besides save to disk and save to
[03:20] for besides save to disk and save to output folder are these copy and open
[03:23] output folder are these copy and open
[03:23] output folder are these copy and open buttons. So, I can click on a copy and
[03:25] buttons. So, I can click on a copy and
[03:25] buttons. So, I can click on a copy and it will copy that image to the
[03:27] it will copy that image to the
[03:27] it will copy that image to the clipboard.
[03:28] clipboard.
[03:28] clipboard. And then I can paste it with control
[03:30] And then I can paste it with control
[03:30] And then I can paste it with control plus V into another node that accepts it
[03:32] plus V into another node that accepts it
[03:33] plus V into another node that accepts it like load image, image composer, and
[03:35] like load image, image composer, and
[03:35] like load image, image composer, and other nodes.
[03:37] other nodes.
[03:37] other nodes. I will revert it to the previous
[03:38] I will revert it to the previous
[03:38] I will revert it to the previous version.
[03:39] version.
[03:39] version. And now, let's also replace this image
[03:42] And now, let's also replace this image
[03:42] And now, let's also replace this image compare node with a Pixel Roma node.
[03:44] compare node with a Pixel Roma node.
[03:44] compare node with a Pixel Roma node. Just check where that node was connected
[03:46] Just check where that node was connected
[03:46] Just check where that node was connected so you can redo the connections. So, I
[03:49] so you can redo the connections. So, I
[03:49] so you can redo the connections. So, I am deleting the node and searching for
[03:50] am deleting the node and searching for
[03:51] am deleting the node and searching for image compare, but this time the Pic
[03:53] image compare, but this time the Pic
[03:53] image compare, but this time the Pic Aroma version.
[03:54] Aroma version.
[03:54] Aroma version. And then I redo the connection from VAED
[03:57] And then I redo the connection from VAED
[03:57] And then I redo the connection from VAED code. It's up to you which one you want
[03:59] code. It's up to you which one you want
[03:59] code. It's up to you which one you want to be first, the one from VAED code or
[04:01] to be first, the one from VAED code or
[04:01] to be first, the one from VAED code or the original.
[04:03] the original.
[04:03] the original. And then you can compare either by
[04:04] And then you can compare either by
[04:04] And then you can compare either by showing the first or second image using
[04:07] showing the first or second image using
[04:07] showing the first or second image using the left to right mode, and so on. Play
[04:09] the left to right mode, and so on. Play
[04:09] the left to right mode, and so on. Play with the other options to see what they
[04:11] with the other options to see what they
[04:11] with the other options to see what they do.
[04:12] do.
[04:12] do. Let me show you now the brand new node I
[04:14] Let me show you now the brand new node I
[04:14] Let me show you now the brand new node I created for loading images.
[04:16] created for loading images.
[04:16] created for loading images. So, I will select this load image node
[04:18] So, I will select this load image node
[04:18] So, I will select this load image node and delete it. Then I search for load
[04:20] and delete it. Then I search for load
[04:20] and delete it. Then I search for load image and maybe add a P to find the Pic
[04:23] image and maybe add a P to find the Pic
[04:23] image and maybe add a P to find the Pic Aroma version faster.
[04:25] Aroma version faster.
[04:25] Aroma version faster. And now we redo the connection. So, now
[04:27] And now we redo the connection. So, now
[04:27] And now we redo the connection. So, now we have the same load image node, but
[04:29] we have the same load image node, but
[04:29] we have the same load image node, but with more options.
[04:30] with more options.
[04:30] with more options. You can use this button to load an
[04:31] You can use this button to load an
[04:32] You can use this button to load an image, or you can drag and drop an
[04:34] image, or you can drag and drop an
[04:34] image, or you can drag and drop an image, or paste from the clipboard with
[04:36] image, or paste from the clipboard with
[04:36] image, or paste from the clipboard with control plus V.
[04:38] control plus V.
[04:38] control plus V. It will usually take the first image
[04:40] It will usually take the first image
[04:40] It will usually take the first image from the input folder. So, if you have
[04:42] from the input folder. So, if you have
[04:42] from the input folder. So, if you have more images in the input folder, you can
[04:44] more images in the input folder, you can
[04:44] more images in the input folder, you can select them from this drop-down.
[04:47] select them from this drop-down.
[04:47] select them from this drop-down. So, now when we run it, it is the same
[04:49] So, now when we run it, it is the same
[04:49] So, now when we run it, it is the same workflow and similar results. So, until
[04:51] workflow and similar results. So, until
[04:52] workflow and similar results. So, until now it is the same load image node, just
[04:54] now it is the same load image node, just
[04:54] now it is the same load image node, just with more buttons.
[04:56] with more buttons.
[04:56] with more buttons. And if you had it in preview mode
[04:57] And if you had it in preview mode
[04:57] And if you had it in preview mode instead of save, you could use the
[04:59] instead of save, you could use the
[04:59] instead of save, you could use the buttons to save it in the output folder.
[05:02] buttons to save it in the output folder.
[05:02] buttons to save it in the output folder. So, I can quickly go and check that the
[05:04] So, I can quickly go and check that the
[05:04] So, I can quickly go and check that the image is there with the prefix IMG,
[05:07] image is there with the prefix IMG,
[05:07] image is there with the prefix IMG, because that was set up in the node.
[05:09] because that was set up in the node.
[05:09] because that was set up in the node. But, we have more options here. For
[05:11] But, we have more options here. For
[05:11] But, we have more options here. For example, I can get the file name.
[05:14] example, I can get the file name.
[05:14] example, I can get the file name. I didn't include the extension, only the
[05:17] I didn't include the extension, only the
[05:17] I didn't include the extension, only the file name. So, I can drag a link, then
[05:20] file name. So, I can drag a link, then
[05:20] file name. So, I can drag a link, then press the space bar while holding that
[05:22] press the space bar while holding that
[05:22] press the space bar while holding that link, so I can navigate and reach the
[05:24] link, so I can navigate and reach the
[05:24] link, so I can navigate and reach the node I want.
[05:26] node I want.
[05:26] node I want. And then I connect it to that file
[05:28] And then I connect it to that file
[05:28] And then I connect it to that file prefix field.
[05:29] prefix field.
[05:29] prefix field. You can connect a string there, and it
[05:31] You can connect a string there, and it
[05:31] You can connect a string there, and it accepts, I think, 99 characters as the
[05:34] accepts, I think, 99 characters as the
[05:34] accepts, I think, 99 characters as the maximum.
[05:35] maximum.
[05:35] maximum. So, if we look at the file name, it is
[05:37] So, if we look at the file name, it is
[05:37] So, if we look at the file name, it is called bunny explorer. So, now when I
[05:39] called bunny explorer. So, now when I
[05:39] called bunny explorer. So, now when I run the workflow, I should get a result
[05:41] run the workflow, I should get a result
[05:41] run the workflow, I should get a result that includes that name.
[05:43] that includes that name.
[05:43] that includes that name. So, if we check now in the output
[05:45] So, if we check now in the output
[05:45] So, if we check now in the output folder, you can see we have bunny
[05:47] folder, you can see we have bunny
[05:47] folder, you can see we have bunny explorer in the name. So, it can be
[05:50] explorer in the name. So, it can be
[05:50] explorer in the name. So, it can be useful sometimes to get generations that
[05:52] useful sometimes to get generations that
[05:52] useful sometimes to get generations that include the name of the actual file you
[05:55] include the name of the actual file you
[05:55] include the name of the actual file you used for reference,
[05:56] used for reference,
[05:56] used for reference, so you can stay more organized.
[05:59] so you can stay more organized.
[05:59] so you can stay more organized. Let me disconnect that now.
[06:01] Let me disconnect that now.
[06:01] Let me disconnect that now. And let me show you what else you can do
[06:03] And let me show you what else you can do
[06:03] And let me show you what else you can do with this node.
[06:04] with this node.
[06:04] with this node. With the node selected, press this info
[06:06] With the node selected, press this info
[06:06] With the node selected, press this info button. And now on the right side, you
[06:08] button. And now on the right side, you
[06:08] button. And now on the right side, you have a panel that you can close from
[06:10] have a panel that you can close from
[06:10] have a panel that you can close from this button.
[06:11] this button.
[06:11] this button. So, when I designed the node, I asked AI
[06:14] So, when I designed the node, I asked AI
[06:14] So, when I designed the node, I asked AI to add all kinds of useful information
[06:16] to add all kinds of useful information
[06:16] to add all kinds of useful information here. But, because of how ComfyUI works,
[06:19] here. But, because of how ComfyUI works,
[06:19] here. But, because of how ComfyUI works, it cannot format it how I want to show
[06:21] it cannot format it how I want to show
[06:21] it cannot format it how I want to show it clearly and organized, so it is one
[06:24] it clearly and organized, so it is one
[06:24] it clearly and organized, so it is one long line with all that info, but you
[06:26] long line with all that info, but you
[06:26] long line with all that info, but you should still understand what it is
[06:27] should still understand what it is
[06:27] should still understand what it is about. So, for that prefix, you can read
[06:30] about. So, for that prefix, you can read
[06:30] about. So, for that prefix, you can read here, or you can read about the node at
[06:33] here, or you can read about the node at
[06:33] here, or you can read about the node at the top.
[06:34] the top.
[06:34] the top. So, you can see how it supports the date
[06:36] So, you can see how it supports the date
[06:36] So, you can see how it supports the date format. So, if we use something like
[06:38] format. So, if we use something like
[06:38] format. So, if we use something like that for the prefix, we should get an
[06:40] that for the prefix, we should get an
[06:40] that for the prefix, we should get an output similar to this.
[06:42] output similar to this.
[06:42] output similar to this. You can use control plus C to copy that
[06:44] You can use control plus C to copy that
[06:44] You can use control plus C to copy that text, or you can just type it manually.
[06:47] text, or you can just type it manually.
[06:47] text, or you can just type it manually. So, I can put the date there, and let's
[06:49] So, I can put the date there, and let's
[06:49] So, I can put the date there, and let's say I put only the year using four
[06:51] say I put only the year using four
[06:51] say I put only the year using four letters for the year.
[06:53] letters for the year.
[06:53] letters for the year. If you put only two, you will get the
[06:55] If you put only two, you will get the
[06:55] If you put only two, you will get the current year like 26. But, because I
[06:58] current year like 26. But, because I
[06:58] current year like 26. But, because I used four, I should get 2026.
[07:02] used four, I should get 2026.
[07:02] used four, I should get 2026. And after that, I add that slash and the
[07:04] And after that, I add that slash and the
[07:04] And after that, I add that slash and the prefix for the file name.
[07:06] prefix for the file name.
[07:06] prefix for the file name. When I use a slash, it will create a
[07:09] When I use a slash, it will create a
[07:09] When I use a slash, it will create a folder instead and then put that IMG
[07:11] folder instead and then put that IMG
[07:11] folder instead and then put that IMG file there. But, if I don't use a slash
[07:14] file there. But, if I don't use a slash
[07:14] file there. But, if I don't use a slash and instead use a line or something
[07:16] and instead use a line or something
[07:16] and instead use a line or something else, then it will use the date and the
[07:18] else, then it will use the date and the
[07:18] else, then it will use the date and the prefix in the file name.
[07:20] prefix in the file name.
[07:20] prefix in the file name. So, if I go and run the workflow, it
[07:23] So, if I go and run the workflow, it
[07:23] So, if I go and run the workflow, it should save that new file in that year
[07:25] should save that new file in that year
[07:25] should save that new file in that year folder.
[07:26] folder.
[07:26] folder. So, you can see here the folder, and
[07:28] So, you can see here the folder, and
[07:28] So, you can see here the folder, and inside we have the image with that bunny
[07:30] inside we have the image with that bunny
[07:30] inside we have the image with that bunny prefix.
[07:31] prefix.
[07:31] prefix. And if you want to be even more
[07:33] And if you want to be even more
[07:33] And if you want to be even more organized, you can add two capital M
[07:36] organized, you can add two capital M
[07:36] organized, you can add two capital M letters for the month, and then two
[07:38] letters for the month, and then two
[07:38] letters for the month, and then two small D letters, and then if I run it
[07:41] small D letters, and then if I run it
[07:41] small D letters, and then if I run it again, now we get a folder for each new
[07:44] again, now we get a folder for each new
[07:44] again, now we get a folder for each new day.
[07:45] day.
[07:45] day. So the images are organized by day.
[07:47] So the images are organized by day.
[07:47] So the images are organized by day. So you can create all kinds of complex
[07:50] So you can create all kinds of complex
[07:50] So you can create all kinds of complex formats that way to organize the folders
[07:52] formats that way to organize the folders
[07:52] formats that way to organize the folders however you want. Read the instructions
[07:55] however you want. Read the instructions
[07:55] however you want. Read the instructions or give chat GPT a screenshot of this
[07:57] or give chat GPT a screenshot of this
[07:57] or give chat GPT a screenshot of this info and ask it to write the format you
[07:59] info and ask it to write the format you
[07:59] info and ask it to write the format you want.
[08:00] want.
[08:00] want. Let's continue with load image. So until
[08:03] Let's continue with load image. So until
[08:03] Let's continue with load image. So until now, we had to add another node to
[08:05] now, we had to add another node to
[08:05] now, we had to add another node to resize the image so it is not too big
[08:08] resize the image so it is not too big
[08:08] resize the image so it is not too big for AI, then another node to get the
[08:10] for AI, then another node to get the
[08:10] for AI, then another node to get the image size if we want to generate an
[08:12] image size if we want to generate an
[08:12] image size if we want to generate an image in a similar size and ratio.
[08:15] image in a similar size and ratio.
[08:15] image in a similar size and ratio. So I wanted to simplify that process and
[08:17] So I wanted to simplify that process and
[08:17] So I wanted to simplify that process and use a single node. I am deleting these
[08:19] use a single node. I am deleting these
[08:19] use a single node. I am deleting these two nodes. So now we can connect the
[08:21] two nodes. So now we can connect the
[08:21] two nodes. So now we can connect the width and height directly.
[08:23] width and height directly.
[08:23] width and height directly. Now the image we generate is the same
[08:25] Now the image we generate is the same
[08:25] Now the image we generate is the same size as the image we uploaded, but there
[08:28] size as the image we uploaded, but there
[08:28] size as the image we uploaded, but there can be a few pixels difference since
[08:30] can be a few pixels difference since
[08:30] can be a few pixels difference since empty latent works with multiples of 16.
[08:33] empty latent works with multiples of 16.
[08:33] empty latent works with multiples of 16. So now if I run it, I get the same size.
[08:36] So now if I run it, I get the same size.
[08:36] So now if I run it, I get the same size. Let's check the node to see the options.
[08:39] Let's check the node to see the options.
[08:39] Let's check the node to see the options. Here on input, we can see the ratio and
[08:41] Here on input, we can see the ratio and
[08:42] Here on input, we can see the ratio and the size. You have the square, the size,
[08:45] the size. You have the square, the size,
[08:45] the size. You have the square, the size, and the ratio here.
[08:47] and the ratio here.
[08:47] and the ratio here. So if I go and select a different size
[08:49] So if I go and select a different size
[08:49] So if I go and select a different size and ratio image, we can see those values
[08:51] and ratio image, we can see those values
[08:51] and ratio image, we can see those values are updated. Now it is easier to know
[08:53] are updated. Now it is easier to know
[08:53] are updated. Now it is easier to know what ratio and size you have because
[08:56] what ratio and size you have because
[08:56] what ratio and size you have because before you only had the size.
[08:58] before you only had the size.
[08:58] before you only had the size. So if I run it, since it is big,
[09:01] So if I run it, since it is big,
[09:01] So if I run it, since it is big, sometimes AI can struggle to keep things
[09:03] sometimes AI can struggle to keep things
[09:03] sometimes AI can struggle to keep things consistent or you can run out of VRAM or
[09:07] consistent or you can run out of VRAM or
[09:07] consistent or you can run out of VRAM or it can take a long time.
[09:09] it can take a long time.
[09:09] it can take a long time. In this case, it worked even if it was
[09:11] In this case, it worked even if it was
[09:11] In this case, it worked even if it was 2K.
[09:13] 2K.
[09:13] 2K. But I rarely work with such large sizes
[09:15] But I rarely work with such large sizes
[09:15] But I rarely work with such large sizes and this AI model wasn't trained on that
[09:17] and this AI model wasn't trained on that
[09:17] and this AI model wasn't trained on that size.
[09:18] size.
[09:18] size. So what can we do in that case?
[09:20] So what can we do in that case?
[09:20] So what can we do in that case? By default, it is set to off. So the
[09:23] By default, it is set to off. So the
[09:23] By default, it is set to off. So the image you input is the image you output.
[09:26] image you input is the image you output.
[09:26] image you input is the image you output. But if I select another option like max
[09:29] But if I select another option like max
[09:29] But if I select another option like max megapixel value, see how the output size
[09:32] megapixel value, see how the output size
[09:32] megapixel value, see how the output size changed? So always check that before you
[09:35] changed? So always check that before you
[09:35] changed? So always check that before you run the workflow to see what size you
[09:37] run the workflow to see what size you
[09:37] run the workflow to see what size you will get. By default, it is 1 megapixel.
[09:41] will get. By default, it is 1 megapixel.
[09:41] will get. By default, it is 1 megapixel. And you can see the output has values
[09:42] And you can see the output has values
[09:42] And you can see the output has values that are not divisible by 16 or 64 the
[09:45] that are not divisible by 16 or 64 the
[09:45] that are not divisible by 16 or 64 the way AI likes. So, I like to use this
[09:48] way AI likes. So, I like to use this
[09:48] way AI likes. So, I like to use this snap function and constrain it to
[09:50] snap function and constrain it to
[09:50] snap function and constrain it to multiples of 64.
[09:52] multiples of 64.
[09:52] multiples of 64. Now, you can see the size is a multiple
[09:54] Now, you can see the size is a multiple
[09:54] Now, you can see the size is a multiple of 64, and AI will give you better
[09:57] of 64, and AI will give you better
[09:57] of 64, and AI will give you better results.
[09:58] results.
[09:58] results. So, I can run the workflow now, and this
[10:01] So, I can run the workflow now, and this
[10:01] So, I can run the workflow now, and this is the result we got. It works fast and
[10:04] is the result we got. It works fast and
[10:04] is the result we got. It works fast and well.
[10:05] well.
[10:05] well. But, you can also adjust those values.
[10:07] But, you can also adjust those values.
[10:07] But, you can also adjust those values. If I put 1.5 for megapixels, you can see
[10:10] If I put 1.5 for megapixels, you can see
[10:10] If I put 1.5 for megapixels, you can see the new size here.
[10:12] the new size here.
[10:12] the new size here. I can run it, but sometimes, like I
[10:14] I can run it, but sometimes, like I
[10:14] I can run it, but sometimes, like I said, if it is too big, it might not
[10:17] said, if it is too big, it might not
[10:17] said, if it is too big, it might not generate results so accurately.
[10:19] generate results so accurately.
[10:19] generate results so accurately. So, I usually leave it at 1 megapixel or
[10:22] So, I usually leave it at 1 megapixel or
[10:22] So, I usually leave it at 1 megapixel or 1.2, but it depends on the model.
[10:26] 1.2, but it depends on the model.
[10:26] 1.2, but it depends on the model. Another useful one for different
[10:28] Another useful one for different
[10:28] Another useful one for different workflows like video or image generation
[10:30] workflows like video or image generation
[10:30] workflows like video or image generation workflows can be this longest side
[10:32] workflows can be this longest side
[10:32] workflows can be this longest side option. You can constrain it, so no
[10:35] option. You can constrain it, so no
[10:35] option. You can constrain it, so no matter the ratio and size, it resizes
[10:38] matter the ratio and size, it resizes
[10:38] matter the ratio and size, it resizes the image so the longest side is not
[10:40] the image so the longest side is not
[10:40] the image so the longest side is not bigger than the value you set here.
[10:42] bigger than the value you set here.
[10:42] bigger than the value you set here. So, we get an output at that size.
[10:46] So, we get an output at that size.
[10:46] So, we get an output at that size. Then, we have scale by, which keeps the
[10:48] Then, we have scale by, which keeps the
[10:48] Then, we have scale by, which keeps the ratio and just makes it smaller or
[10:50] ratio and just makes it smaller or
[10:50] ratio and just makes it smaller or bigger.
[10:51] bigger.
[10:51] bigger. So, now with a scale of one, it is the
[10:53] So, now with a scale of one, it is the
[10:53] So, now with a scale of one, it is the same value, but the output looks
[10:56] same value, but the output looks
[10:56] same value, but the output looks different because we constrained it to
[10:57] different because we constrained it to
[10:57] different because we constrained it to 64. So, I can change it to 32 or 16, and
[11:02] 64. So, I can change it to 32 or 16, and
[11:02] 64. So, I can change it to 32 or 16, and then we get the size we want. You can
[11:04] then we get the size we want. You can
[11:04] then we get the size we want. You can also turn it off, but like I said,
[11:06] also turn it off, but like I said,
[11:06] also turn it off, but like I said, sometimes it is safer to have at least
[11:08] sometimes it is safer to have at least
[11:08] sometimes it is safer to have at least an eight or 16 constraint there.
[11:11] an eight or 16 constraint there.
[11:11] an eight or 16 constraint there. So, if I use a two times upscale, I get
[11:14] So, if I use a two times upscale, I get
[11:14] So, if I use a two times upscale, I get a huge image, and I can adjust the
[11:16] a huge image, and I can adjust the
[11:16] a huge image, and I can adjust the constraint. But, you might sometimes
[11:19] constraint. But, you might sometimes
[11:19] constraint. But, you might sometimes have really small images and want to
[11:21] have really small images and want to
[11:21] have really small images and want to make them bigger. And if the image is
[11:23] make them bigger. And if the image is
[11:23] make them bigger. And if the image is already too big, you don't want to make
[11:25] already too big, you don't want to make
[11:25] already too big, you don't want to make it even bigger.
[11:27] it even bigger.
[11:27] it even bigger. In that case, you can turn off allow
[11:29] In that case, you can turn off allow
[11:29] In that case, you can turn off allow upscaling, and you can see now it should
[11:31] upscaling, and you can see now it should
[11:31] upscaling, and you can see now it should not make it bigger than it was. But,
[11:34] not make it bigger than it was. But,
[11:34] not make it bigger than it was. But, because we had that 64 constraint, it
[11:37] because we had that 64 constraint, it
[11:37] because we had that 64 constraint, it adjusted to fit that. So, if I turn it
[11:39] adjusted to fit that. So, if I turn it
[11:39] adjusted to fit that. So, if I turn it off, you can see it leaves the image
[11:41] off, you can see it leaves the image
[11:41] off, you can see it leaves the image untouched. It didn't make it bigger.
[11:44] untouched. It didn't make it bigger.
[11:44] untouched. It didn't make it bigger. And if I enable upscaling now, I get
[11:46] And if I enable upscaling now, I get
[11:47] And if I enable upscaling now, I get that two times upscale.
[11:49] that two times upscale.
[11:49] that two times upscale. So, there are a lot of options in this
[11:50] So, there are a lot of options in this
[11:50] So, there are a lot of options in this node.
[11:52] node.
[11:52] node. If you use fit inside, it will keep the
[11:54] If you use fit inside, it will keep the
[11:54] If you use fit inside, it will keep the image ratio and make the image fit
[11:56] image ratio and make the image fit
[11:56] image ratio and make the image fit inside the values you put. So, it can be
[11:59] inside the values you put. So, it can be
[11:59] inside the values you put. So, it can be quite useful, and you can keep adjusting
[12:01] quite useful, and you can keep adjusting
[12:01] quite useful, and you can keep adjusting it and see the live update in the output
[12:04] it and see the live update in the output
[12:04] it and see the live update in the output without running the workflow.
[12:05] without running the workflow.
[12:06] without running the workflow. Crop options does what it says. It crops
[12:08] Crop options does what it says. It crops
[12:08] Crop options does what it says. It crops to the values you put. So, if I run it
[12:11] to the values you put. So, if I run it
[12:11] to the values you put. So, if I run it now, it will crop that image to the
[12:13] now, it will crop that image to the
[12:13] now, it will crop that image to the square ratio you see here. So, now the
[12:15] square ratio you see here. So, now the
[12:16] square ratio you see here. So, now the result is this one.
[12:17] result is this one.
[12:17] result is this one. But, if you want even more control over
[12:19] But, if you want even more control over
[12:19] But, if you want even more control over the crop, you can use an image crop node
[12:21] the crop, you can use an image crop node
[12:22] the crop, you can use an image crop node from the same Pixeloma pack.
[12:24] from the same Pixeloma pack.
[12:24] from the same Pixeloma pack. But, be careful with 64, since it might
[12:26] But, be careful with 64, since it might
[12:26] But, be careful with 64, since it might give you values you didn't expect. For
[12:29] give you values you didn't expect. For
[12:29] give you values you didn't expect. For example, 720 is not divisible by 64. So,
[12:33] example, 720 is not divisible by 64. So,
[12:33] example, 720 is not divisible by 64. So, maybe use 16 for that snap function.
[12:36] maybe use 16 for that snap function.
[12:36] maybe use 16 for that snap function. If I run it with eight, the values are
[12:38] If I run it with eight, the values are
[12:38] If I run it with eight, the values are okay.
[12:39] okay.
[12:39] okay. I might work a little bit on the node
[12:41] I might work a little bit on the node
[12:41] I might work a little bit on the node after I finish this to see if I can
[12:43] after I finish this to see if I can
[12:43] after I finish this to see if I can round some numbers better.
[12:45] round some numbers better.
[12:45] round some numbers better. And for match aspect ratio, it does what
[12:48] And for match aspect ratio, it does what
[12:48] And for match aspect ratio, it does what it says.
[12:49] it says.
[12:49] it says. You can change the ratio of the image.
[12:52] You can change the ratio of the image.
[12:52] You can change the ratio of the image. So, I can make it portrait if I want,
[12:54] So, I can make it portrait if I want,
[12:54] So, I can make it portrait if I want, and you can see the new values here to
[12:56] and you can see the new values here to
[12:56] and you can see the new values here to know what to expect. And the result is
[12:58] know what to expect. And the result is
[12:58] know what to expect. And the result is this one.
[13:00] this one.
[13:00] this one. So, it looks pretty good since the image
[13:01] So, it looks pretty good since the image
[13:01] So, it looks pretty good since the image was centered, but that might not always
[13:04] was centered, but that might not always
[13:04] was centered, but that might not always be the case.
[13:05] be the case.
[13:05] be the case. And if you enable the pad version, it
[13:07] And if you enable the pad version, it
[13:07] And if you enable the pad version, it will not crop your image. It will keep
[13:09] will not crop your image. It will keep
[13:09] will not crop your image. It will keep it identical and expand it with color
[13:12] it identical and expand it with color
[13:12] it identical and expand it with color instead.
[13:13] instead.
[13:13] instead. So, you can change the color from the
[13:15] So, you can change the color from the
[13:15] So, you can change the color from the swatches or use this for more colors and
[13:17] swatches or use this for more colors and
[13:17] swatches or use this for more colors and select the exact color you want. So, now
[13:20] select the exact color you want. So, now
[13:20] select the exact color you want. So, now when I run this one, I noticed it takes
[13:22] when I run this one, I noticed it takes
[13:22] when I run this one, I noticed it takes a lot of time, so I went and checked the
[13:25] a lot of time, so I went and checked the
[13:25] a lot of time, so I went and checked the output and saw the size is huge. So,
[13:28] output and saw the size is huge. So,
[13:28] output and saw the size is huge. So, always check the output before you run.
[13:30] always check the output before you run.
[13:30] always check the output before you run. I will go and cancel this generation.
[13:33] I will go and cancel this generation.
[13:33] I will go and cancel this generation. The problem is that I had a landscape
[13:35] The problem is that I had a landscape
[13:35] The problem is that I had a landscape image, and it added a lot of pixels to
[13:37] image, and it added a lot of pixels to
[13:37] image, and it added a lot of pixels to make it portrait. So, I will add a
[13:39] make it portrait. So, I will add a
[13:39] make it portrait. So, I will add a square image that is smaller instead.
[13:42] square image that is smaller instead.
[13:42] square image that is smaller instead. Now, you can see the output is portrait,
[13:44] Now, you can see the output is portrait,
[13:44] Now, you can see the output is portrait, but has a more manageable size. So, now
[13:47] but has a more manageable size. So, now
[13:47] but has a more manageable size. So, now I can run the workflow.
[13:49] I can run the workflow.
[13:49] I can run the workflow. And if we look at what we got, you can
[13:51] And if we look at what we got, you can
[13:51] And if we look at what we got, you can see that it added red at the top and
[13:53] see that it added red at the top and
[13:53] see that it added red at the top and bottom and kept the image intact. So,
[13:56] bottom and kept the image intact. So,
[13:56] bottom and kept the image intact. So, this can be useful sometimes for
[13:57] this can be useful sometimes for
[13:57] this can be useful sometimes for inpainting. And the result is this one.
[14:00] inpainting. And the result is this one.
[14:00] inpainting. And the result is this one. It looks a little bit cartoonish because
[14:02] It looks a little bit cartoonish because
[14:02] It looks a little bit cartoonish because I had cartoon in the prompt. Anyway, it
[14:04] I had cartoon in the prompt. Anyway, it
[14:04] I had cartoon in the prompt. Anyway, it is something to keep in mind.
[14:06] is something to keep in mind.
[14:06] is something to keep in mind. And if you want to get the node default,
[14:08] And if you want to get the node default,
[14:08] And if you want to get the node default, you can just right-click and recreate
[14:10] you can just right-click and recreate
[14:10] you can just right-click and recreate the node. So, now it has the default
[14:12] the node. So, now it has the default
[14:12] the node. So, now it has the default values.
[14:13] values.
[14:13] values. So, I can choose megapixel, then I can
[14:15] So, I can choose megapixel, then I can
[14:15] So, I can choose megapixel, then I can snap if I want, and run the workflow,
[14:18] snap if I want, and run the workflow,
[14:18] snap if I want, and run the workflow, and it is all good.
[14:20] and it is all good.
[14:20] and it is all good. Let me change back to Bunny Explorer.
[14:22] Let me change back to Bunny Explorer.
[14:22] Let me change back to Bunny Explorer. Sometimes you want to generate a
[14:23] Sometimes you want to generate a
[14:23] Sometimes you want to generate a different ratio, but without touching
[14:26] different ratio, but without touching
[14:26] different ratio, but without touching the image that goes to the reference, so
[14:28] the image that goes to the reference, so
[14:28] the image that goes to the reference, so AI can see the exact image, and the
[14:31] AI can see the exact image, and the
[14:31] AI can see the exact image, and the generation can be a different ratio.
[14:33] generation can be a different ratio.
[14:33] generation can be a different ratio. In that case, I like to add a resolution
[14:36] In that case, I like to add a resolution
[14:36] In that case, I like to add a resolution node.
[14:37] node.
[14:37] node. So, you can see I have width and height
[14:39] So, you can see I have width and height
[14:39] So, you can see I have width and height here, so I can connect it to the empty
[14:41] here, so I can connect it to the empty
[14:41] here, so I can connect it to the empty latent. Now, it will take these sizes
[14:44] latent. Now, it will take these sizes
[14:44] latent. Now, it will take these sizes instead of the sizes of the reference
[14:45] instead of the sizes of the reference
[14:45] instead of the sizes of the reference image.
[14:46] image.
[14:46] image. So, I can play with resolution and
[14:48] So, I can play with resolution and
[14:48] So, I can play with resolution and select some default one or use a custom
[14:51] select some default one or use a custom
[14:51] select some default one or use a custom ratio or resolution.
[14:53] ratio or resolution.
[14:53] ratio or resolution. So, let's say I select this portrait
[14:55] So, let's say I select this portrait
[14:55] So, let's say I select this portrait option. I run the workflow. And now you
[14:58] option. I run the workflow. And now you
[14:58] option. I run the workflow. And now you can see the original is square, but the
[15:00] can see the original is square, but the
[15:00] can see the original is square, but the result is portrait ratio.
[15:03] result is portrait ratio.
[15:03] result is portrait ratio. So, many times you might want to change
[15:05] So, many times you might want to change
[15:05] So, many times you might want to change once to use the original image ratio,
[15:07] once to use the original image ratio,
[15:07] once to use the original image ratio, and sometimes a custom ratio. So, I made
[15:10] and sometimes a custom ratio. So, I made
[15:10] and sometimes a custom ratio. So, I made a new node that makes that switch
[15:11] a new node that makes that switch
[15:11] a new node that makes that switch process easier.
[15:13] process easier.
[15:13] process easier. Double-click on the canvas, search for
[15:15] Double-click on the canvas, search for
[15:15] Double-click on the canvas, search for switch,
[15:16] switch,
[15:17] switch, and you have this one for width and
[15:18] and you have this one for width and
[15:18] and you have this one for width and height.
[15:19] height.
[15:19] height. So, now we can connect the first set of
[15:21] So, now we can connect the first set of
[15:21] So, now we can connect the first set of width and height from load image and
[15:24] width and height from load image and
[15:24] width and height from load image and then I can connect the second set of
[15:25] then I can connect the second set of
[15:26] then I can connect the second set of width and height from resolution.
[15:28] width and height from resolution.
[15:28] width and height from resolution. And now that we have those, the results
[15:30] And now that we have those, the results
[15:30] And now that we have those, the results go to empty latent.
[15:32] go to empty latent.
[15:32] go to empty latent. So now button A is on by default and
[15:35] So now button A is on by default and
[15:35] So now button A is on by default and that takes the load image width and
[15:37] that takes the load image width and
[15:37] that takes the load image width and height. So when I run it, you can see I
[15:40] height. So when I run it, you can see I
[15:40] height. So when I run it, you can see I get a square ratio image since my
[15:42] get a square ratio image since my
[15:42] get a square ratio image since my original image is square.
[15:44] original image is square.
[15:44] original image is square. And now if I change to B, it will get
[15:47] And now if I change to B, it will get
[15:47] And now if I change to B, it will get this width and height from the
[15:49] this width and height from the
[15:49] this width and height from the resolution node which is portrait in
[15:51] resolution node which is portrait in
[15:51] resolution node which is portrait in this case. So the result after running
[15:53] this case. So the result after running
[15:53] this case. So the result after running is portrait. It can sometimes be harder
[15:56] is portrait. It can sometimes be harder
[15:56] is portrait. It can sometimes be harder to compare when they are different
[15:57] to compare when they are different
[15:57] to compare when they are different ratios, but it does the job. Now let me
[16:00] ratios, but it does the job. Now let me
[16:00] ratios, but it does the job. Now let me make some room here and show you another
[16:02] make some room here and show you another
[16:02] make some room here and show you another node called WH which stands for width
[16:06] node called WH which stands for width
[16:06] node called WH which stands for width and height.
[16:07] and height.
[16:07] and height. So here I can put the values I want.
[16:09] So here I can put the values I want.
[16:09] So here I can put the values I want. Maybe I do a landscape ratio.
[16:12] Maybe I do a landscape ratio.
[16:12] Maybe I do a landscape ratio. But now I don't have a place to connect
[16:14] But now I don't have a place to connect
[16:14] But now I don't have a place to connect those since we already have two. So let
[16:17] those since we already have two. So let
[16:17] those since we already have two. So let me add another switch and I will connect
[16:19] me add another switch and I will connect
[16:19] me add another switch and I will connect this here and also connect resolution
[16:22] this here and also connect resolution
[16:22] this here and also connect resolution here.
[16:23] here.
[16:24] here. And then I connect it to the other
[16:25] And then I connect it to the other
[16:25] And then I connect it to the other switch node. So now they are like
[16:27] switch node. So now they are like
[16:27] switch node. So now they are like branches similar to a folder structure.
[16:30] branches similar to a folder structure.
[16:30] branches similar to a folder structure. So A will pick the load image size. So
[16:32] So A will pick the load image size. So
[16:32] So A will pick the load image size. So if I run it, I get a square image.
[16:35] if I run it, I get a square image.
[16:35] if I run it, I get a square image. If I select B and follow the flow, you
[16:38] If I select B and follow the flow, you
[16:38] If I select B and follow the flow, you can see the next switch with A and B
[16:40] can see the next switch with A and B
[16:40] can see the next switch with A and B again.
[16:41] again.
[16:41] again. So if I look at A there, it will take
[16:43] So if I look at A there, it will take
[16:43] So if I look at A there, it will take that custom landscape size. So when I
[16:46] that custom landscape size. So when I
[16:46] that custom landscape size. So when I run it, I get a landscape size.
[16:48] run it, I get a landscape size.
[16:48] run it, I get a landscape size. And if I select B there, it will take
[16:50] And if I select B there, it will take
[16:50] And if I select B there, it will take the resolution node size. So now we get
[16:53] the resolution node size. So now we get
[16:53] the resolution node size. So now we get that portrait size.
[16:55] that portrait size.
[16:55] that portrait size. So that is how you do it with three or
[16:57] So that is how you do it with three or
[16:57] So that is how you do it with three or more different sizes. You can keep
[16:59] more different sizes. You can keep
[16:59] more different sizes. You can keep adding nodes and make it more complex,
[17:01] adding nodes and make it more complex,
[17:01] adding nodes and make it more complex, but I rarely need more than two since
[17:03] but I rarely need more than two since
[17:03] but I rarely need more than two since the resolution node already has sizes
[17:06] the resolution node already has sizes
[17:06] the resolution node already has sizes that are easy to pick. If you go to the
[17:08] that are easy to pick. If you go to the
[17:08] that are easy to pick. If you go to the left side in the nodes menu, you can
[17:10] left side in the nodes menu, you can
[17:10] left side in the nodes menu, you can search for Pix-A-Roma and see all the
[17:12] search for Pix-A-Roma and see all the
[17:12] search for Pix-A-Roma and see all the Pix-A-Roma nodes in the list. So let's
[17:15] Pix-A-Roma nodes in the list. So let's
[17:15] Pix-A-Roma nodes in the list. So let's see which one I didn't show you yet.
[17:17] see which one I didn't show you yet.
[17:17] see which one I didn't show you yet. Let's pick this number pixel aroma node.
[17:20] Let's pick this number pixel aroma node.
[17:20] Let's pick this number pixel aroma node. So, this one has two outputs, int and
[17:22] So, this one has two outputs, int and
[17:22] So, this one has two outputs, int and float, depending on the case where it is
[17:24] float, depending on the case where it is
[17:24] float, depending on the case where it is needed. Width and height are usually
[17:27] needed. Width and height are usually
[17:27] needed. Width and height are usually integers, so whole numbers. So, I can
[17:29] integers, so whole numbers. So, I can
[17:29] integers, so whole numbers. So, I can connect that value here and change it to
[17:31] connect that value here and change it to
[17:31] connect that value here and change it to whatever value I need. So, I can make a
[17:34] whatever value I need. So, I can make a
[17:34] whatever value I need. So, I can make a duplicate and add another value here and
[17:36] duplicate and add another value here and
[17:36] duplicate and add another value here and connect it to height. This is just an
[17:38] connect it to height. This is just an
[17:38] connect it to height. This is just an example, but there are many cases for
[17:40] example, but there are many cases for
[17:40] example, but there are many cases for video workflows when you need to do some
[17:42] video workflows when you need to do some
[17:42] video workflows when you need to do some math or input a certain duration or
[17:44] math or input a certain duration or
[17:44] math or input a certain duration or length. Let me duplicate it and also add
[17:47] length. Let me duplicate it and also add
[17:47] length. Let me duplicate it and also add another node called save MP4. Let's say
[17:50] another node called save MP4. Let's say
[17:51] another node called save MP4. Let's say I want to add 16 frames per second for a
[17:53] I want to add 16 frames per second for a
[17:53] I want to add 16 frames per second for a 1 2.2 workflow. You can see I cannot
[17:56] 1 2.2 workflow. You can see I cannot
[17:56] 1 2.2 workflow. You can see I cannot connect the int output since FPS is not
[17:59] connect the int output since FPS is not
[17:59] connect the int output since FPS is not an integer, but I can connect the float
[18:01] an integer, but I can connect the float
[18:01] an integer, but I can connect the float output. So, that is why it is useful to
[18:03] output. So, that is why it is useful to
[18:03] output. So, that is why it is useful to have both and connect them where you
[18:05] have both and connect them where you
[18:05] have both and connect them where you need them. Let me delete those nodes.
[18:07] need them. Let me delete those nodes.
[18:07] need them. Let me delete those nodes. And let me show you another node I made
[18:10] And let me show you another node I made
[18:10] And let me show you another node I made and a few more I will probably make next
[18:12] and a few more I will probably make next
[18:12] and a few more I will probably make next week that work with text. So, this is
[18:14] week that work with text. So, this is
[18:14] week that work with text. So, this is called text pixel aroma and I can use it
[18:17] called text pixel aroma and I can use it
[18:17] called text pixel aroma and I can use it to add text. So, you can add any text
[18:20] to add text. So, you can add any text
[18:20] to add text. So, you can add any text here and then drag a link and connect it
[18:22] here and then drag a link and connect it
[18:22] here and then drag a link and connect it to the text encoder, so it will use that
[18:24] to the text encoder, so it will use that
[18:24] to the text encoder, so it will use that prompt instead. See, it works just fine.
[18:27] prompt instead. See, it works just fine.
[18:27] prompt instead. See, it works just fine. And you can also connect that prompt to
[18:29] And you can also connect that prompt to
[18:29] And you can also connect that prompt to the file name prefix.
[18:33] the file name prefix.
[18:33] the file name prefix. Just keep in mind it is limited to 99
[18:35] Just keep in mind it is limited to 99
[18:35] Just keep in mind it is limited to 99 characters. And you can run it and get a
[18:38] characters. And you can run it and get a
[18:38] characters. And you can run it and get a file name with the prompt in it. It will
[18:39] file name with the prompt in it. It will
[18:39] file name with the prompt in it. It will just replace the spaces with underscores
[18:41] just replace the spaces with underscores
[18:41] just replace the spaces with underscores to keep it compatible. Let me show you
[18:43] to keep it compatible. Let me show you
[18:43] to keep it compatible. Let me show you some updates I added to other nodes like
[18:46] some updates I added to other nodes like
[18:46] some updates I added to other nodes like image composer and image crop. So, now
[18:48] image composer and image crop. So, now
[18:48] image composer and image crop. So, now when I drag an image, because of how the
[18:50] when I drag an image, because of how the
[18:50] when I drag an image, because of how the node has multiple layers, it will open
[18:53] node has multiple layers, it will open
[18:53] node has multiple layers, it will open the node and add the image on top. So,
[18:56] the node and add the image on top. So,
[18:56] the node and add the image on top. So, now you can just press save and the
[18:58] now you can just press save and the
[18:58] now you can just press save and the image is inside that node. If I add
[19:00] image is inside that node. If I add
[19:00] image is inside that node. If I add another image, it will add it again on
[19:03] another image, it will add it again on
[19:03] another image, it will add it again on top and you can move it or resize it
[19:05] top and you can move it or resize it
[19:05] top and you can move it or resize it however you want and then save it. And
[19:08] however you want and then save it. And
[19:08] however you want and then save it. And for crop image, because it doesn't have
[19:10] for crop image, because it doesn't have
[19:10] for crop image, because it doesn't have layers, it will just replace the image
[19:12] layers, it will just replace the image
[19:12] layers, it will just replace the image with a new one.
[19:13] with a new one.
[19:13] with a new one. So, I hope that is helpful.
[19:18] And the last note for today, this audio
[19:20] And the last note for today, this audio
[19:20] And the last note for today, this audio react node had some bugs. And I talked
[19:23] react node had some bugs. And I talked
[19:23] react node had some bugs. And I talked more with AI to understand what was
[19:25] more with AI to understand what was
[19:25] more with AI to understand what was going on.
[19:26] going on.
[19:26] going on. So, now if you open the audio react node
[19:28] So, now if you open the audio react node
[19:28] So, now if you open the audio react node and go to help, you can see how much
[19:30] and go to help, you can see how much
[19:31] and go to help, you can see how much system RAM you need depending on the
[19:32] system RAM you need depending on the
[19:32] system RAM you need depending on the image size and the audio length.
[19:35] image size and the audio length.
[19:35] image size and the audio length. So, if you plan to do full HD, you need
[19:37] So, if you plan to do full HD, you need
[19:37] So, if you plan to do full HD, you need around 16 GB of system RAM, not VRAM,
[19:41] around 16 GB of system RAM, not VRAM,
[19:41] around 16 GB of system RAM, not VRAM, system RAM to do full HD.
[19:44] system RAM to do full HD.
[19:44] system RAM to do full HD. If you don't have that, you can still
[19:46] If you don't have that, you can still
[19:46] If you don't have that, you can still try, but it probably will not work. So,
[19:49] try, but it probably will not work. So,
[19:49] try, but it probably will not work. So, either use a smaller image or a shorter
[19:51] either use a smaller image or a shorter
[19:51] either use a smaller image or a shorter audio file.
[19:53] audio file.
[19:53] audio file. If you want to do a 3-minute video, you
[19:55] If you want to do a 3-minute video, you
[19:55] If you want to do a 3-minute video, you need around 100 GB free. Those values
[19:58] need around 100 GB free. Those values
[19:58] need around 100 GB free. Those values refer not to the total RAM, but the free
[20:01] refer not to the total RAM, but the free
[20:01] refer not to the total RAM, but the free RAM you still have when you open this
[20:02] RAM you still have when you open this
[20:02] RAM you still have when you open this node.
[20:03] node.
[20:03] node. So, if you look here, you can see from
[20:06] So, if you look here, you can see from
[20:06] So, if you look here, you can see from 128 GB of system RAM, I only have around
[20:10] 128 GB of system RAM, I only have around
[20:10] 128 GB of system RAM, I only have around 105 GB free because I am recording and
[20:13] 105 GB free because I am recording and
[20:13] 105 GB free because I am recording and have a few programs open.
[20:15] have a few programs open.
[20:15] have a few programs open. And to run this example, which is 15
[20:17] And to run this example, which is 15
[20:17] And to run this example, which is 15 seconds with a small image, I need
[20:19] seconds with a small image, I need
[20:20] seconds with a small image, I need around 4 GB. So, let me close this, and
[20:24] around 4 GB. So, let me close this, and
[20:24] around 4 GB. So, let me close this, and let me choose now from the audio node a
[20:26] let me choose now from the audio node a
[20:26] let me choose now from the audio node a longer audio that has a 1-minute length.
[20:28] longer audio that has a 1-minute length.
[20:28] longer audio that has a 1-minute length. Now, when I open the node, you can see
[20:31] Now, when I open the node, you can see
[20:31] Now, when I open the node, you can see it says I need around 17 GB free RAM to
[20:34] it says I need around 17 GB free RAM to
[20:34] it says I need around 17 GB free RAM to be able to run this.
[20:35] be able to run this.
[20:35] be able to run this. And let me try now with bigger images. I
[20:38] And let me try now with bigger images. I
[20:38] And let me try now with bigger images. I have this full HD image. And it says it
[20:41] have this full HD image. And it says it
[20:41] have this full HD image. And it says it needs 34 GB of RAM.
[20:44] needs 34 GB of RAM.
[20:44] needs 34 GB of RAM. And if I go and try a 2K image, you will
[20:47] And if I go and try a 2K image, you will
[20:47] And if I go and try a 2K image, you will see I need 60 GB of system RAM.
[20:51] see I need 60 GB of system RAM.
[20:51] see I need 60 GB of system RAM. So, let me do a test really quickly with
[20:53] So, let me do a test really quickly with
[20:53] So, let me do a test really quickly with a full HD image at 1-minute length.
[20:56] a full HD image at 1-minute length.
[20:56] a full HD image at 1-minute length. So, I can run the workflow and check
[20:57] So, I can run the workflow and check
[20:57] So, I can run the workflow and check here how long it takes. In my case, it
[21:00] here how long it takes. In my case, it
[21:00] here how long it takes. In my case, it took 44 seconds.
[21:02] took 44 seconds.
[21:02] took 44 seconds. And the result I got is this one.
[21:05] And the result I got is this one.
[21:05] And the result I got is this one. >> [music]
[21:10] [music]
[21:21] >> That is all for today. [singing]
[21:25] >> That is all for today. [singing]
[21:25] >> That is all for today. [singing] Thank you legends [music] and everyone
[21:29] Thank you legends [music] and everyone
[21:29] Thank you legends [music] and everyone who subscribed to the membership.
[21:33] who subscribed to the membership.
[21:33] who subscribed to the membership. I hope you enjoyed [music] today's
[21:35] I hope you enjoyed [music] today's
[21:35] I hope you enjoyed [music] today's video. Leave a like and a comment
[21:39] video. Leave a like and a comment
[21:39] video. Leave a like and a comment to help with the YouTube [music]
[21:41] to help with the YouTube [music]
[21:41] to help with the YouTube [music] algorithm.
[21:43] algorithm.
[21:44] algorithm. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-ehll_q72` — delete when done._
