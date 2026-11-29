[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-_dftc262
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=CloE39WpHg8
- **Title:** ComfyUI for Image Manipulation: Remove BG, Combine Images, Adjust Colors (Ep08)
- **Uploader:** pixaroma
- **Duration:** 35:05 (2105.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1870 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Are you ready for a new episode? Today
[00:02] Are you ready for a new episode? Today
[00:02] Are you ready for a new episode? Today we're going to use tools you'd normally
[00:04] we're going to use tools you'd normally
[00:04] we're going to use tools you'd normally find in software like Photoshop, but
[00:06] find in software like Photoshop, but
[00:06] find in software like Photoshop, but this time inside ComfyUI using nodes.
[00:09] this time inside ComfyUI using nodes.
[00:09] this time inside ComfyUI using nodes. Let's say you have a product like this
[00:11] Let's say you have a product like this
[00:11] Let's say you have a product like this bottle. You can use one node to remove
[00:13] bottle. You can use one node to remove
[00:13] bottle. You can use one node to remove the background, then use another node to
[00:16] the background, then use another node to
[00:16] the background, then use another node to add a different background behind it.
[00:18] add a different background behind it.
[00:18] add a different background behind it. Then you can use AI to edit that image,
[00:20] Then you can use AI to edit that image,
[00:20] Then you can use AI to edit that image, maybe add shadows and a cap, and then
[00:22] maybe add shadows and a cap, and then
[00:22] maybe add shadows and a cap, and then expand the workflow to add a label. At
[00:25] expand the workflow to add a label. At
[00:25] expand the workflow to add a label. At the end, you can add some nodes for
[00:27] the end, you can add some nodes for
[00:27] the end, you can add some nodes for filters or color correction, maybe add
[00:30] filters or color correction, maybe add
[00:30] filters or color correction, maybe add some noise, and much more. The good part
[00:33] some noise, and much more. The good part
[00:33] some noise, and much more. The good part is that you can change the product, and
[00:35] is that you can change the product, and
[00:35] is that you can change the product, and with a single run, you get all those
[00:37] with a single run, you get all those
[00:37] with a single run, you get all those steps automatically. It is similar to
[00:39] steps automatically. It is similar to
[00:39] steps automatically. It is similar to how you run scripts or actions in
[00:41] how you run scripts or actions in
[00:41] how you run scripts or actions in Photoshop, but better because you can
[00:44] Photoshop, but better because you can
[00:44] Photoshop, but better because you can automate the AI generation part, too.
[00:47] automate the AI generation part, too.
[00:47] automate the AI generation part, too. If you followed all the episodes so far,
[00:49] If you followed all the episodes so far,
[00:49] If you followed all the episodes so far, you should have everything you need, but
[00:51] you should have everything you need, but
[00:52] you should have everything you need, but you can update Easy Installer just in
[00:54] you can update Easy Installer just in
[00:54] you can update Easy Installer just in case to have the latest versions. And if
[00:57] case to have the latest versions. And if
[00:57] case to have the latest versions. And if you are using a different ComfyUI, I put
[00:59] you are using a different ComfyUI, I put
[00:59] you are using a different ComfyUI, I put in the workflows which nodes I use. The
[01:02] in the workflows which nodes I use. The
[01:02] in the workflows which nodes I use. The workflows are free to download from
[01:03] workflows are free to download from
[01:03] workflows are free to download from GitHub and Discord. Check the video
[01:05] GitHub and Discord. Check the video
[01:05] GitHub and Discord. Check the video description. Then go to the ComfyUI
[01:08] description. Then go to the ComfyUI
[01:08] description. Then go to the ComfyUI folder, look for user, then default, and
[01:11] folder, look for user, then default, and
[01:11] folder, look for user, then default, and finally workflows.
[01:13] finally workflows.
[01:13] finally workflows. Paste the archive here and extract it so
[01:16] Paste the archive here and extract it so
[01:16] Paste the archive here and extract it so you only have that workflows folder.
[01:18] you only have that workflows folder.
[01:18] you only have that workflows folder. You can delete the zip archive after
[01:20] You can delete the zip archive after
[01:20] You can delete the zip archive after that. Then, let's go back, start
[01:23] that. Then, let's go back, start
[01:23] that. Then, let's go back, start ComfyUI, and have some fun.
[01:26] ComfyUI, and have some fun.
[01:26] ComfyUI, and have some fun. Go to the workflows in the left sidebar.
[01:29] Go to the workflows in the left sidebar.
[01:29] Go to the workflows in the left sidebar. If you had a ComfyUI open, use this
[01:31] If you had a ComfyUI open, use this
[01:32] If you had a ComfyUI open, use this refresh button. And for this episode, I
[01:34] refresh button. And for this episode, I
[01:34] refresh button. And for this episode, I will show you 14 workflows with
[01:36] will show you 14 workflows with
[01:37] will show you 14 workflows with different cool nodes.
[01:38] different cool nodes.
[01:38] different cool nodes. Let's start with the first one for
[01:40] Let's start with the first one for
[01:40] Let's start with the first one for removing the background from an image.
[01:42] removing the background from an image.
[01:42] removing the background from an image. If you look here, I put all these
[01:44] If you look here, I put all these
[01:44] If you look here, I put all these workflows inside here, and that gives
[01:47] workflows inside here, and that gives
[01:47] workflows inside here, and that gives you different options for removing the
[01:48] you different options for removing the
[01:48] you different options for removing the background. I also added a switch here
[01:51] background. I also added a switch here
[01:51] background. I also added a switch here that lets me enable the workflow I want
[01:53] that lets me enable the workflow I want
[01:53] that lets me enable the workflow I want to use. I do not think I mentioned in
[01:55] to use. I do not think I mentioned in
[01:55] to use. I do not think I mentioned in this series how I do those. So, let me
[01:57] this series how I do those. So, let me
[01:57] this series how I do those. So, let me explain really quickly.
[01:59] explain really quickly.
[01:59] explain really quickly. Let's create a new blank workflow.
[02:01] Let's create a new blank workflow.
[02:01] Let's create a new blank workflow. Let's double-click on the canvas and
[02:03] Let's double-click on the canvas and
[02:03] Let's double-click on the canvas and search for load image.
[02:05] search for load image.
[02:05] search for load image. It can be any node. We just need a node
[02:07] It can be any node. We just need a node
[02:07] It can be any node. We just need a node on the canvas. Then we select that,
[02:09] on the canvas. Then we select that,
[02:09] on the canvas. Then we select that, right-click on the canvas, and add a
[02:11] right-click on the canvas, and add a
[02:11] right-click on the canvas, and add a group for the selected nodes.
[02:13] group for the selected nodes.
[02:13] group for the selected nodes. So, now we have a group that can contain
[02:15] So, now we have a group that can contain
[02:15] So, now we have a group that can contain many nodes, like entire workflows inside
[02:18] many nodes, like entire workflows inside
[02:18] many nodes, like entire workflows inside it. And you can give it any name, like
[02:20] it. And you can give it any name, like
[02:20] it. And you can give it any name, like group one.
[02:21] group one.
[02:21] group one. Then you can select that and copy it
[02:23] Then you can select that and copy it
[02:23] Then you can select that and copy it with control plus C and paste it with
[02:26] with control plus C and paste it with
[02:26] with control plus C and paste it with control plus V. And let's move it here.
[02:29] control plus V. And let's move it here.
[02:29] control plus V. And let's move it here. Then let's paste it again for the third
[02:31] Then let's paste it again for the third
[02:31] Then let's paste it again for the third group. So, let's rename them all so they
[02:33] group. So, let's rename them all so they
[02:33] group. So, let's rename them all so they are different. If you did the same
[02:35] are different. If you did the same
[02:35] are different. If you did the same settings as me in episode one, you
[02:37] settings as me in episode one, you
[02:37] settings as me in episode one, you should see, when you hover, an eye icon
[02:40] should see, when you hover, an eye icon
[02:40] should see, when you hover, an eye icon in the top right corner of the group
[02:42] in the top right corner of the group
[02:42] in the top right corner of the group that lets you hide or mute all the nodes
[02:44] that lets you hide or mute all the nodes
[02:44] that lets you hide or mute all the nodes inside the group. If you do not have it,
[02:47] inside the group. If you do not have it,
[02:47] inside the group. If you do not have it, you can activate it from the RG3 node
[02:49] you can activate it from the RG3 node
[02:49] you can activate it from the RG3 node settings. And you should have this
[02:51] settings. And you should have this
[02:51] settings. And you should have this option, show toggles in group headers.
[02:54] option, show toggles in group headers.
[02:54] option, show toggles in group headers. And then which to show, and I put them
[02:56] And then which to show, and I put them
[02:56] And then which to show, and I put them on hover.
[02:57] on hover.
[02:57] on hover. Save the settings. And you should have
[02:59] Save the settings. And you should have
[03:00] Save the settings. And you should have the same as me.
[03:01] the same as me.
[03:01] the same as me. But to make it easier, we can add a
[03:03] But to make it easier, we can add a
[03:03] But to make it easier, we can add a switch. Search for fast group muter
[03:06] switch. Search for fast group muter
[03:06] switch. Search for fast group muter node. And this node adapts to show all
[03:09] node. And this node adapts to show all
[03:09] node. And this node adapts to show all the groups you have on the canvas.
[03:11] the groups you have on the canvas.
[03:11] the groups you have on the canvas. I have three groups, so it sees all of
[03:13] I have three groups, so it sees all of
[03:13] I have three groups, so it sees all of them. If I go and change the name of the
[03:15] them. If I go and change the name of the
[03:15] them. If I go and change the name of the first group to test, now we can see test
[03:18] first group to test, now we can see test
[03:18] first group to test, now we can see test here.
[03:19] here.
[03:19] here. So, now we have a switch button for each
[03:21] So, now we have a switch button for each
[03:21] So, now we have a switch button for each workflow. So, we can enable and disable
[03:23] workflow. So, we can enable and disable
[03:23] workflow. So, we can enable and disable them how we want. If you right-click on
[03:26] them how we want. If you right-click on
[03:26] them how we want. If you right-click on it, you have some options like
[03:27] it, you have some options like
[03:27] it, you have some options like properties. Or the same thing in the
[03:30] properties. Or the same thing in the
[03:30] properties. Or the same thing in the properties panel.
[03:31] properties panel.
[03:31] properties panel. And from here, we can change some
[03:33] And from here, we can change some
[03:33] And from here, we can change some settings if we want only one group
[03:35] settings if we want only one group
[03:35] settings if we want only one group active at one time. So, I select always
[03:38] active at one time. So, I select always
[03:38] active at one time. So, I select always one.
[03:39] one.
[03:39] one. So, now if I disable all, and I enable
[03:41] So, now if I disable all, and I enable
[03:42] So, now if I disable all, and I enable the first one, when I try the second
[03:44] the first one, when I try the second
[03:44] the first one, when I try the second one, it deactivates the first one, and
[03:46] one, it deactivates the first one, and
[03:46] one, it deactivates the first one, and so on. So, only one is active.
[03:49] so on. So, only one is active.
[03:49] so on. So, only one is active. It is useful when you have a lot of
[03:51] It is useful when you have a lot of
[03:51] It is useful when you have a lot of workflows in one. So, you only need one
[03:53] workflows in one. So, you only need one
[03:53] workflows in one. So, you only need one at a time to run.
[03:55] at a time to run.
[03:55] at a time to run. Let's say the workflows are far away,
[03:57] Let's say the workflows are far away,
[03:57] Let's say the workflows are far away, outside your view, since big workflows
[04:00] outside your view, since big workflows
[04:00] outside your view, since big workflows are usually outside the view. See these
[04:02] are usually outside the view. See these
[04:02] are usually outside the view. See these arrows?
[04:03] arrows?
[04:03] arrows? If we click on one, we can go to the
[04:05] If we click on one, we can go to the
[04:05] If we click on one, we can go to the first group. So, the view focuses on
[04:08] first group. So, the view focuses on
[04:08] first group. So, the view focuses on that group. So, let's say I enable group
[04:11] that group. So, let's say I enable group
[04:11] that group. So, let's say I enable group three. I can click on the arrow and it
[04:14] three. I can click on the arrow and it
[04:14] three. I can click on the arrow and it goes to that group. Pretty cool, right?
[04:17] goes to that group. Pretty cool, right?
[04:17] goes to that group. Pretty cool, right? There are also a few more options you
[04:19] There are also a few more options you
[04:19] There are also a few more options you can use. Sometimes you need a switch to
[04:21] can use. Sometimes you need a switch to
[04:21] can use. Sometimes you need a switch to be for a single group, not all of them.
[04:24] be for a single group, not all of them.
[04:24] be for a single group, not all of them. In the properties, you can change the
[04:26] In the properties, you can change the
[04:26] In the properties, you can change the node color, for example, yellow.
[04:28] node color, for example, yellow.
[04:29] node color, for example, yellow. It is the same color picker as here, so
[04:31] It is the same color picker as here, so
[04:31] It is the same color picker as here, so it looks how you want. But one filter
[04:33] it looks how you want. But one filter
[04:33] it looks how you want. But one filter that is useful is this match color.
[04:36] that is useful is this match color.
[04:36] that is useful is this match color. So, I can type color yellow and now
[04:38] So, I can type color yellow and now
[04:38] So, I can type color yellow and now there are no yellow groups, so it does
[04:40] there are no yellow groups, so it does
[04:40] there are no yellow groups, so it does not show any groups in that switch.
[04:43] not show any groups in that switch.
[04:43] not show any groups in that switch. So, let's go to group two and change the
[04:45] So, let's go to group two and change the
[04:45] So, let's go to group two and change the color to yellow. And now that group
[04:47] color to yellow. And now that group
[04:47] color to yellow. And now that group appears here.
[04:49] appears here.
[04:49] appears here. Let's duplicate that node. Make sure you
[04:51] Let's duplicate that node. Make sure you
[04:51] Let's duplicate that node. Make sure you select the properties for this one,
[04:53] select the properties for this one,
[04:53] select the properties for this one, since the panel that was open was for
[04:55] since the panel that was open was for
[04:55] since the panel that was open was for the previous node. And now let's remove
[04:58] the previous node. And now let's remove
[04:58] the previous node. And now let's remove filter by color and select match title,
[05:01] filter by color and select match title,
[05:01] filter by color and select match title, and we can add the group three title,
[05:03] and we can add the group three title,
[05:03] and we can add the group three title, and it will show only that group in the
[05:05] and it will show only that group in the
[05:05] and it will show only that group in the switch.
[05:06] switch.
[05:06] switch. So, now we have one switch for group two
[05:08] So, now we have one switch for group two
[05:08] So, now we have one switch for group two and one for group three.
[05:10] and one for group three.
[05:10] and one for group three. Right now the button does not seem to
[05:12] Right now the button does not seem to
[05:12] Right now the button does not seem to work because there is a conflict in the
[05:13] work because there is a conflict in the
[05:13] work because there is a conflict in the settings. So, let's go to properties and
[05:16] settings. So, let's go to properties and
[05:16] settings. So, let's go to properties and change toggle restriction to default for
[05:18] change toggle restriction to default for
[05:18] change toggle restriction to default for both nodes,
[05:19] both nodes,
[05:19] both nodes, since we want to have multiple groups
[05:21] since we want to have multiple groups
[05:21] since we want to have multiple groups open if needed in this case.
[05:23] open if needed in this case.
[05:24] open if needed in this case. So, now I can switch only the group I
[05:25] So, now I can switch only the group I
[05:25] So, now I can switch only the group I want, and you can arrange the node how
[05:27] want, and you can arrange the node how
[05:27] want, and you can arrange the node how you want, wherever it is easier to
[05:29] you want, wherever it is easier to
[05:29] you want, wherever it is easier to access for you. So, I hope you learned
[05:31] access for you. So, I hope you learned
[05:31] access for you. So, I hope you learned something. Let's continue with the
[05:33] something. Let's continue with the
[05:33] something. Let's continue with the workflows.
[05:34] workflows.
[05:34] workflows. So, we have the same system here, and I
[05:37] So, we have the same system here, and I
[05:37] So, we have the same system here, and I set it to show only one group at a time.
[05:40] set it to show only one group at a time.
[05:40] set it to show only one group at a time. And we can jump to whatever group we
[05:41] And we can jump to whatever group we
[05:41] And we can jump to whatever group we want, and I copied the same switch and
[05:43] want, and I copied the same switch and
[05:43] want, and I copied the same switch and only changed the colors, so now it is
[05:46] only changed the colors, so now it is
[05:46] only changed the colors, so now it is easy to navigate from one workflow to
[05:48] easy to navigate from one workflow to
[05:48] easy to navigate from one workflow to another.
[05:49] another.
[05:49] another. So let's start with the first workflow.
[05:50] So let's start with the first workflow.
[05:51] So let's start with the first workflow. As you remember, I put a note in each
[05:53] As you remember, I put a note in each
[05:53] As you remember, I put a note in each workflow with what models and nodes it
[05:55] workflow with what models and nodes it
[05:55] workflow with what models and nodes it needs. In this workflow, we use three
[05:57] needs. In this workflow, we use three
[05:57] needs. In this workflow, we use three nodes.
[05:58] nodes.
[05:58] nodes. If you do not have easy installer
[06:00] If you do not have easy installer
[06:00] If you do not have easy installer updated or you have a different comfy UI
[06:03] updated or you have a different comfy UI
[06:03] updated or you have a different comfy UI version, you can go to manager custom
[06:06] version, you can go to manager custom
[06:06] version, you can go to manager custom nodes manager and just search for those
[06:08] nodes manager and just search for those
[06:08] nodes manager and just search for those node names here
[06:10] node names here
[06:10] node names here and you can install them if they are
[06:12] and you can install them if they are
[06:12] and you can install them if they are missing. Or you can use install all
[06:15] missing. Or you can use install all
[06:15] missing. Or you can use install all missing custom nodes and install them
[06:17] missing custom nodes and install them
[06:17] missing custom nodes and install them from there. Enough theory. Let's go to
[06:20] from there. Enough theory. Let's go to
[06:20] from there. Enough theory. Let's go to practice.
[06:22] practice.
[06:22] practice. We have a load image node here. You can
[06:24] We have a load image node here. You can
[06:24] We have a load image node here. You can use this button to upload any image.
[06:26] use this button to upload any image.
[06:26] use this button to upload any image. Then we have this remove background node
[06:29] Then we have this remove background node
[06:29] Then we have this remove background node and then we save the image with the
[06:30] and then we save the image with the
[06:30] and then we save the image with the background removed. So a PNG image with
[06:33] background removed. So a PNG image with
[06:33] background removed. So a PNG image with a transparent background.
[06:35] a transparent background.
[06:35] a transparent background. So if we run this workflow, it will use
[06:37] So if we run this workflow, it will use
[06:37] So if we run this workflow, it will use this model and save that file. The
[06:40] this model and save that file. The
[06:40] this model and save that file. The models are downloaded automatically the
[06:42] models are downloaded automatically the
[06:42] models are downloaded automatically the first time you use the workflow. Let's
[06:44] first time you use the workflow. Let's
[06:44] first time you use the workflow. Let's load a different image and run it again
[06:47] load a different image and run it again
[06:47] load a different image and run it again and we get a very fast background
[06:48] and we get a very fast background
[06:49] and we get a very fast background remover.
[06:50] remover.
[06:50] remover. Let me show you in the console. You can
[06:52] Let me show you in the console. You can
[06:52] Let me show you in the console. You can see it took under a second to remove the
[06:54] see it took under a second to remove the
[06:54] see it took under a second to remove the background.
[06:55] background.
[06:55] background. You have different settings here you can
[06:57] You have different settings here you can
[06:57] You have different settings here you can play around with. Maybe you need some
[06:59] play around with. Maybe you need some
[06:59] play around with. Maybe you need some blur around it or maybe you do not want
[07:01] blur around it or maybe you do not want
[07:01] blur around it or maybe you do not want a transparent background but a solid
[07:03] a transparent background but a solid
[07:03] a transparent background but a solid color instead.
[07:04] color instead.
[07:05] color instead. So I can choose a red color and generate
[07:06] So I can choose a red color and generate
[07:06] So I can choose a red color and generate again. I forgot to change one setting.
[07:09] again. I forgot to change one setting.
[07:09] again. I forgot to change one setting. Instead of alpha, use color. So now you
[07:12] Instead of alpha, use color. So now you
[07:12] Instead of alpha, use color. So now you can get that color.
[07:14] can get that color.
[07:14] can get that color. So you can play with colors if you want
[07:15] So you can play with colors if you want
[07:15] So you can play with colors if you want and do that but most of the time I just
[07:17] and do that but most of the time I just
[07:17] and do that but most of the time I just use transparent.
[07:19] use transparent.
[07:19] use transparent. If you want to get back to the default
[07:20] If you want to get back to the default
[07:20] If you want to get back to the default settings, you just right click on the
[07:22] settings, you just right click on the
[07:22] settings, you just right click on the node and select fix node to recreate
[07:25] node and select fix node to recreate
[07:25] node and select fix node to recreate that node. So now it is back to the
[07:27] that node. So now it is back to the
[07:27] that node. So now it is back to the default settings.
[07:29] default settings.
[07:29] default settings. Let's move to the next workflow.
[07:31] Let's move to the next workflow.
[07:31] Let's move to the next workflow. For this one, it is the same but I also
[07:34] For this one, it is the same but I also
[07:34] For this one, it is the same but I also save the mask image. So now it saves two
[07:36] save the mask image. So now it saves two
[07:36] save the mask image. So now it saves two images. The image without the background
[07:39] images. The image without the background
[07:39] images. The image without the background and also the mask.
[07:40] and also the mask.
[07:40] and also the mask. Maybe there are cases when you need to
[07:42] Maybe there are cases when you need to
[07:42] Maybe there are cases when you need to adjust the mask or a workflow needs a
[07:45] adjust the mask or a workflow needs a
[07:45] adjust the mask or a workflow needs a certain mask. So, that mask is just a
[07:47] certain mask. So, that mask is just a
[07:48] certain mask. So, that mask is just a black and white image.
[07:50] black and white image.
[07:50] black and white image. Keep in mind that a mask is an image and
[07:52] Keep in mind that a mask is an image and
[07:52] Keep in mind that a mask is an image and this kind of mask you usually see in the
[07:54] this kind of mask you usually see in the
[07:54] this kind of mask you usually see in the green nodes is a different type of
[07:56] green nodes is a different type of
[07:56] green nodes is a different type of format.
[07:57] format.
[07:57] format. Usually you need to convert a mask image
[07:59] Usually you need to convert a mask image
[07:59] Usually you need to convert a mask image into a mask format and in reverse to
[08:02] into a mask format and in reverse to
[08:02] into a mask format and in reverse to work with nodes.
[08:03] work with nodes.
[08:03] work with nodes. You can also invert the output. Now we
[08:06] You can also invert the output. Now we
[08:06] You can also invert the output. Now we have the background with a hole where
[08:07] have the background with a hole where
[08:07] have the background with a hole where the object was, so that might be useful
[08:09] the object was, so that might be useful
[08:09] the object was, so that might be useful sometimes.
[08:11] sometimes.
[08:11] sometimes. And another option is refined
[08:12] And another option is refined
[08:12] And another option is refined foreground. I am not sure if you can see
[08:15] foreground. I am not sure if you can see
[08:15] foreground. I am not sure if you can see it if I zoom in. It has a subtle like
[08:18] it if I zoom in. It has a subtle like
[08:18] it if I zoom in. It has a subtle like one pixel white contour around the edge.
[08:21] one pixel white contour around the edge.
[08:21] one pixel white contour around the edge. Look what happens if I run it now.
[08:23] Look what happens if I run it now.
[08:23] Look what happens if I run it now. You see it disappeared. So, it was
[08:25] You see it disappeared. So, it was
[08:25] You see it disappeared. So, it was refined. So, if I turn that setting off
[08:28] refined. So, if I turn that setting off
[08:28] refined. So, if I turn that setting off and try again, you can see there is a
[08:29] and try again, you can see there is a
[08:29] and try again, you can see there is a small difference.
[08:31] small difference.
[08:31] small difference. Okay, let's move to the next workflow
[08:33] Okay, let's move to the next workflow
[08:33] Okay, let's move to the next workflow that allows us to remove the background
[08:35] that allows us to remove the background
[08:35] that allows us to remove the background for all the images from a folder.
[08:37] for all the images from a folder.
[08:37] for all the images from a folder. You can use this node called load images
[08:40] You can use this node called load images
[08:40] You can use this node called load images from a path and you just paste the path
[08:43] from a path and you just paste the path
[08:43] from a path and you just paste the path here.
[08:44] here.
[08:44] here. Let me show you.
[08:45] Let me show you.
[08:45] Let me show you. So, in my case, I have a test folder on
[08:47] So, in my case, I have a test folder on
[08:48] So, in my case, I have a test folder on desktop. I enter that folder and you can
[08:50] desktop. I enter that folder and you can
[08:51] desktop. I enter that folder and you can see I have a few images.
[08:53] see I have a few images.
[08:53] see I have a few images. If I click on that address bar, you can
[08:55] If I click on that address bar, you can
[08:55] If I click on that address bar, you can see the path to that folder. So, you can
[08:58] see the path to that folder. So, you can
[08:58] see the path to that folder. So, you can just copy that link, then go to ComfyUI,
[09:01] just copy that link, then go to ComfyUI,
[09:01] just copy that link, then go to ComfyUI, click where it says path, paste the path
[09:03] click where it says path, paste the path
[09:03] click where it says path, paste the path there and click okay.
[09:06] there and click okay.
[09:06] there and click okay. Then you have the image load cap
[09:07] Then you have the image load cap
[09:07] Then you have the image load cap settings. So, if I put a value like two
[09:10] settings. So, if I put a value like two
[09:10] settings. So, if I put a value like two and run the workflow, it will remove the
[09:13] and run the workflow, it will remove the
[09:13] and run the workflow, it will remove the background for the first two images from
[09:15] background for the first two images from
[09:15] background for the first two images from that folder.
[09:16] that folder.
[09:16] that folder. And we can see the result here and
[09:18] And we can see the result here and
[09:18] And we can see the result here and navigate from the bottom right.
[09:20] navigate from the bottom right.
[09:20] navigate from the bottom right. Use the X icon to return to the main
[09:22] Use the X icon to return to the main
[09:22] Use the X icon to return to the main view.
[09:24] view.
[09:24] view. But if I put the value zero for image
[09:26] But if I put the value zero for image
[09:26] But if I put the value zero for image cap, that means unlimited. So, you load
[09:29] cap, that means unlimited. So, you load
[09:29] cap, that means unlimited. So, you load all the images from that folder.
[09:31] all the images from that folder.
[09:31] all the images from that folder. It is easy to remember, like zero
[09:33] It is easy to remember, like zero
[09:33] It is easy to remember, like zero dollars, free to use. So, you get all
[09:36] dollars, free to use. So, you get all
[09:36] dollars, free to use. So, you get all the images from that folder with the
[09:37] the images from that folder with the
[09:37] the images from that folder with the background removed.
[09:39] background removed.
[09:39] background removed. As you can see, it does a good job, even
[09:42] As you can see, it does a good job, even
[09:42] As you can see, it does a good job, even if there might be cases with complicated
[09:44] if there might be cases with complicated
[09:44] if there might be cases with complicated images where it is not perfect, but even
[09:46] images where it is not perfect, but even
[09:46] images where it is not perfect, but even Photoshop does that sometimes.
[09:49] Photoshop does that sometimes.
[09:49] Photoshop does that sometimes. You can change the prefix for the
[09:50] You can change the prefix for the
[09:50] You can change the prefix for the images. I just put PNG for that prefix.
[09:53] images. I just put PNG for that prefix.
[09:53] images. I just put PNG for that prefix. And in the output folder, all the images
[09:56] And in the output folder, all the images
[09:56] And in the output folder, all the images are saved, as you can see here. And it
[09:58] are saved, as you can see here. And it
[09:58] are saved, as you can see here. And it did a pretty good job, do not you think?
[10:01] did a pretty good job, do not you think?
[10:01] did a pretty good job, do not you think? Okay, back to ComfyUI
[10:03] Okay, back to ComfyUI
[10:04] Okay, back to ComfyUI and let's check the last workflow.
[10:06] and let's check the last workflow.
[10:06] and let's check the last workflow. This one also lets you crop to the
[10:07] This one also lets you crop to the
[10:07] This one also lets you crop to the object. So, until now, we only saved one
[10:11] object. So, until now, we only saved one
[10:11] object. So, until now, we only saved one image in the original size without the
[10:13] image in the original size without the
[10:13] image in the original size without the background. But this node lets us crop
[10:16] background. But this node lets us crop
[10:16] background. But this node lets us crop to the object. So, the image size is the
[10:19] to the object. So, the image size is the
[10:19] to the object. So, the image size is the size of the object, not that big huge
[10:22] size of the object, not that big huge
[10:22] size of the object, not that big huge image with no background.
[10:24] image with no background.
[10:24] image with no background. So, if I run it, you can see the first
[10:26] So, if I run it, you can see the first
[10:26] So, if I run it, you can see the first image is the original size, and the
[10:28] image is the original size, and the
[10:28] image is the original size, and the second image is cropped to the bunny, so
[10:30] second image is cropped to the bunny, so
[10:31] second image is cropped to the bunny, so it fit. Let's try a different image
[10:33] it fit. Let's try a different image
[10:33] it fit. Let's try a different image where the subject is smaller. So, you
[10:35] where the subject is smaller. So, you
[10:35] where the subject is smaller. So, you can see the original and the smaller
[10:37] can see the original and the smaller
[10:37] can see the original and the smaller size, that is the actual size of the
[10:39] size, that is the actual size of the
[10:39] size, that is the actual size of the cat.
[10:40] cat.
[10:40] cat. So, it is a very useful node to use.
[10:44] So, it is a very useful node to use.
[10:44] So, it is a very useful node to use. That is all for the first workflow.
[10:46] That is all for the first workflow.
[10:46] That is all for the first workflow. Let's move to the next one. This time,
[10:48] Let's move to the next one. This time,
[10:48] Let's move to the next one. This time, we will remove the background using the
[10:50] we will remove the background using the
[10:50] we will remove the background using the SAM 3 model, which is a model that
[10:53] SAM 3 model, which is a model that
[10:53] SAM 3 model, which is a model that Facebook or Meta created. This model
[10:56] Facebook or Meta created. This model
[10:56] Facebook or Meta created. This model will be saved the first time you run the
[10:58] will be saved the first time you run the
[10:58] will be saved the first time you run the workflow in the SAM 3 folder. So, the
[11:00] workflow in the SAM 3 folder. So, the
[11:00] workflow in the SAM 3 folder. So, the first time you have to wait for that
[11:02] first time you have to wait for that
[11:02] first time you have to wait for that model to download. So, we have a load
[11:05] model to download. So, we have a load
[11:05] model to download. So, we have a load image where we loaded an image that is
[11:07] image where we loaded an image that is
[11:07] image where we loaded an image that is more complicated for background removal,
[11:09] more complicated for background removal,
[11:09] more complicated for background removal, since we have different things, like a
[11:11] since we have different things, like a
[11:11] since we have different things, like a crown, a bottle, and a helmet. So, for
[11:14] crown, a bottle, and a helmet. So, for
[11:14] crown, a bottle, and a helmet. So, for that, we use the SAM 3 segmentation
[11:17] that, we use the SAM 3 segmentation
[11:17] that, we use the SAM 3 segmentation node, and here you can add the prompt
[11:19] node, and here you can add the prompt
[11:19] node, and here you can add the prompt for what you want to select from the
[11:21] for what you want to select from the
[11:21] for what you want to select from the image.
[11:22] image.
[11:22] image. So, if I run the workflow with the
[11:23] So, if I run the workflow with the
[11:23] So, if I run the workflow with the prompt bottle, it should save an image
[11:26] prompt bottle, it should save an image
[11:26] prompt bottle, it should save an image with that bottle. And I also added one
[11:28] with that bottle. And I also added one
[11:28] with that bottle. And I also added one for the crop, but you can keep only the
[11:30] for the crop, but you can keep only the
[11:30] for the crop, but you can keep only the save node you want.
[11:32] save node you want.
[11:32] save node you want. So, we got the big image with the bottle
[11:34] So, we got the big image with the bottle
[11:34] So, we got the big image with the bottle on the right side, and then we got to
[11:35] on the right side, and then we got to
[11:35] on the right side, and then we got to crop to the actual bottle with no extra
[11:38] crop to the actual bottle with no extra
[11:38] crop to the actual bottle with no extra space.
[11:39] space.
[11:39] space. Let's try to select something else.
[11:41] Let's try to select something else.
[11:41] Let's try to select something else. Let's try the crown.
[11:43] Let's try the crown.
[11:43] Let's try the crown. I run it, and we got the actual crown.
[11:46] I run it, and we got the actual crown.
[11:46] I run it, and we got the actual crown. It is not perfect in some areas. It got
[11:49] It is not perfect in some areas. It got
[11:49] It is not perfect in some areas. It got confused by the crown color and that
[11:51] confused by the crown color and that
[11:51] confused by the crown color and that similar color in the background,
[11:53] similar color in the background,
[11:53] similar color in the background, but it is still a pretty smart model.
[11:55] but it is still a pretty smart model.
[11:55] but it is still a pretty smart model. Let's try now for the helmet. Running
[11:57] Let's try now for the helmet. Running
[11:58] Let's try now for the helmet. Running the workflow, and we got this.
[12:00] the workflow, and we got this.
[12:00] the workflow, and we got this. What is this on the right side? It saw
[12:02] What is this on the right side? It saw
[12:02] What is this on the right side? It saw something I did not see? Yes.
[12:05] something I did not see? Yes.
[12:05] something I did not see? Yes. It seems that there is a small helmet in
[12:07] It seems that there is a small helmet in
[12:07] It seems that there is a small helmet in the background, so it selected that one
[12:09] the background, so it selected that one
[12:09] the background, so it selected that one as well. So, let's refine our selection.
[12:13] as well. So, let's refine our selection.
[12:13] as well. So, let's refine our selection. Let's say the helmet from the left side.
[12:15] Let's say the helmet from the left side.
[12:16] Let's say the helmet from the left side. And now we got only that helmet from the
[12:17] And now we got only that helmet from the
[12:17] And now we got only that helmet from the left.
[12:18] left.
[12:18] left. Let's see if it can select smaller
[12:20] Let's see if it can select smaller
[12:20] Let's see if it can select smaller elements, like the blue gems, and we got
[12:23] elements, like the blue gems, and we got
[12:23] elements, like the blue gems, and we got all the blue gems from the crown.
[12:25] all the blue gems from the crown.
[12:25] all the blue gems from the crown. So, even if the selection edge is not
[12:27] So, even if the selection edge is not
[12:27] So, even if the selection edge is not that clean, a little pixelated, that
[12:30] that clean, a little pixelated, that
[12:30] that clean, a little pixelated, that might be because of the small size. It
[12:32] might be because of the small size. It
[12:32] might be because of the small size. It is still a useful node to have for
[12:34] is still a useful node to have for
[12:34] is still a useful node to have for selections and when you want to automate
[12:35] selections and when you want to automate
[12:36] selections and when you want to automate things.
[12:37] things.
[12:37] things. Let's check the next workflow. Open
[12:39] Let's check the next workflow. Open
[12:39] Let's check the next workflow. Open workflow three, and this time we will
[12:41] workflow three, and this time we will
[12:41] workflow three, and this time we will try to remove the background from
[12:42] try to remove the background from
[12:42] try to remove the background from transparent items like glass or ice or
[12:45] transparent items like glass or ice or
[12:45] transparent items like glass or ice or things like that. I have here this green
[12:48] things like that. I have here this green
[12:48] things like that. I have here this green bottle, as you can see, it is
[12:50] bottle, as you can see, it is
[12:50] bottle, as you can see, it is see-through. So, we have the normal
[12:52] see-through. So, we have the normal
[12:52] see-through. So, we have the normal background remover node, and let me
[12:55] background remover node, and let me
[12:55] background remover node, and let me bypass this one to see how we normally
[12:57] bypass this one to see how we normally
[12:57] bypass this one to see how we normally get the background removed.
[13:00] get the background removed.
[13:00] get the background removed. So, if I run it, we get the background
[13:02] So, if I run it, we get the background
[13:02] So, if I run it, we get the background removed, but we can still see that brown
[13:04] removed, but we can still see that brown
[13:04] removed, but we can still see that brown background behind it. So, there is a fix
[13:07] background behind it. So, there is a fix
[13:07] background behind it. So, there is a fix for that. It is not perfect, but in many
[13:10] for that. It is not perfect, but in many
[13:10] for that. It is not perfect, but in many cases, it does a good job.
[13:12] cases, it does a good job.
[13:12] cases, it does a good job. So, I enable this node back, called SD
[13:15] So, I enable this node back, called SD
[13:15] So, I enable this node back, called SD mat.
[13:16] mat.
[13:16] mat. This node is using a model. So, the
[13:18] This node is using a model. So, the
[13:18] This node is using a model. So, the first time you run it, it will download
[13:20] first time you run it, it will download
[13:20] first time you run it, it will download this model as well.
[13:22] this model as well.
[13:22] this model as well. It seems there are two models you can
[13:24] It seems there are two models you can
[13:24] It seems there are two models you can try.
[13:25] try.
[13:25] try. So, let's run the workflow and look at
[13:26] So, let's run the workflow and look at
[13:26] So, let's run the workflow and look at the background to see what is happening.
[13:29] the background to see what is happening.
[13:29] the background to see what is happening. So, now we can see a little purple
[13:30] So, now we can see a little purple
[13:30] So, now we can see a little purple behind that bottle. That is why I
[13:32] behind that bottle. That is why I
[13:32] behind that bottle. That is why I colored the save node in purple, so you
[13:35] colored the save node in purple, so you
[13:35] colored the save node in purple, so you can see what is actually transparent
[13:38] can see what is actually transparent
[13:38] can see what is actually transparent like that portion of the bottle. You
[13:40] like that portion of the bottle. You
[13:40] like that portion of the bottle. You have some settings here you can play
[13:42] have some settings here you can play
[13:42] have some settings here you can play around with like sensitivity. And you
[13:45] around with like sensitivity. And you
[13:45] around with like sensitivity. And you can refine it a little. So, try those to
[13:47] can refine it a little. So, try those to
[13:47] can refine it a little. So, try those to see what they do since it depends on the
[13:50] see what they do since it depends on the
[13:50] see what they do since it depends on the image. If you do not want the object to
[13:52] image. If you do not want the object to
[13:52] image. If you do not want the object to be transparent, you can turn this off.
[13:55] be transparent, you can turn this off.
[13:55] be transparent, you can turn this off. So, now it is back to how it was before.
[13:57] So, now it is back to how it was before.
[13:57] So, now it is back to how it was before. So, let me close these workflows so we
[14:00] So, let me close these workflows so we
[14:00] So, let me close these workflows so we can move to the next one. Open workflow
[14:02] can move to the next one. Open workflow
[14:02] can move to the next one. Open workflow four, and let's have some fun combining
[14:04] four, and let's have some fun combining
[14:04] four, and let's have some fun combining images. To have more control, I used a
[14:07] images. To have more control, I used a
[14:07] images. To have more control, I used a different load image node here and I
[14:09] different load image node here and I
[14:09] different load image node here and I manually added the titles foreground and
[14:11] manually added the titles foreground and
[14:11] manually added the titles foreground and background, so it is easier to see which
[14:13] background, so it is easier to see which
[14:14] background, so it is easier to see which one loads which image. If you double
[14:16] one loads which image. If you double
[14:16] one loads which image. If you double click on the canvas and search for load
[14:19] click on the canvas and search for load
[14:19] click on the canvas and search for load image, you can select this node that has
[14:21] image, you can select this node that has
[14:21] image, you can select this node that has RMBG in the name.
[14:23] RMBG in the name.
[14:23] RMBG in the name. So, that is what I used in this workflow
[14:25] So, that is what I used in this workflow
[14:25] So, that is what I used in this workflow because it has more settings like
[14:27] because it has more settings like
[14:27] because it has more settings like megapixel, scale, and resize mode. Then
[14:31] megapixel, scale, and resize mode. Then
[14:31] megapixel, scale, and resize mode. Then for the foreground, which is the main
[14:33] for the foreground, which is the main
[14:33] for the foreground, which is the main subject or object, we want to remove the
[14:35] subject or object, we want to remove the
[14:35] subject or object, we want to remove the background so we can see the background
[14:37] background so we can see the background
[14:37] background so we can see the background behind it. And then we use this image
[14:40] behind it. And then we use this image
[14:40] behind it. And then we use this image combine node to combine the foreground
[14:42] combine node to combine the foreground
[14:42] combine node to combine the foreground with the transparent background over the
[14:44] with the transparent background over the
[14:44] with the transparent background over the background image. So, if I run this
[14:46] background image. So, if I run this
[14:46] background image. So, if I run this workflow, we get that bottle on top of
[14:49] workflow, we get that bottle on top of
[14:49] workflow, we get that bottle on top of the background. So, no AI is involved,
[14:52] the background. So, no AI is involved,
[14:52] the background. So, no AI is involved, just a simple layer like one bottle on
[14:55] just a simple layer like one bottle on
[14:55] just a simple layer like one bottle on top of another layer. And you can get
[14:57] top of another layer. And you can get
[14:57] top of another layer. And you can get this result and put it back on the
[14:59] this result and put it back on the
[14:59] this result and put it back on the background and add another object and so
[15:01] background and add another object and so
[15:01] background and add another object and so on. Similar to layers in Photoshop. So,
[15:04] on. Similar to layers in Photoshop. So,
[15:04] on. Similar to layers in Photoshop. So, now in that load image node, I can
[15:06] now in that load image node, I can
[15:06] now in that load image node, I can change the scale to 1.5. And when I run
[15:09] change the scale to 1.5. And when I run
[15:09] change the scale to 1.5. And when I run it, I get a bigger bottle. And for 0.5,
[15:13] it, I get a bigger bottle. And for 0.5,
[15:13] it, I get a bigger bottle. And for 0.5, I get a smaller bottle. And you also
[15:15] I get a smaller bottle. And you also
[15:15] I get a smaller bottle. And you also have position for X and Y. But, if you
[15:18] have position for X and Y. But, if you
[15:18] have position for X and Y. But, if you want to see it in real time, instead of
[15:21] want to see it in real time, instead of
[15:21] want to see it in real time, instead of run, you change it to run on change. So,
[15:25] run, you change it to run on change. So,
[15:25] run, you change it to run on change. So, now I can move the position and I can
[15:27] now I can move the position and I can
[15:27] now I can move the position and I can see almost instantly where it is.
[15:30] see almost instantly where it is.
[15:30] see almost instantly where it is. So, you can adjust the image how you
[15:31] So, you can adjust the image how you
[15:31] So, you can adjust the image how you want, change the scale, move it, adjust
[15:34] want, change the scale, move it, adjust
[15:34] want, change the scale, move it, adjust it, and so on until the bottle is in the
[15:37] it, and so on until the bottle is in the
[15:37] it, and so on until the bottle is in the position you like.
[15:38] position you like.
[15:38] position you like. Just do not forget to change the run
[15:40] Just do not forget to change the run
[15:40] Just do not forget to change the run mode back when you finish adjusting.
[15:43] mode back when you finish adjusting.
[15:43] mode back when you finish adjusting. As you will see later in this tutorial,
[15:45] As you will see later in this tutorial,
[15:45] As you will see later in this tutorial, with a real project workflow for image
[15:47] with a real project workflow for image
[15:47] with a real project workflow for image to image or editing models, having this
[15:50] to image or editing models, having this
[15:50] to image or editing models, having this bottle in the position you want is quite
[15:52] bottle in the position you want is quite
[15:52] bottle in the position you want is quite useful.
[15:53] useful.
[15:53] useful. And let's move now to the next workflow,
[15:55] And let's move now to the next workflow,
[15:55] And let's move now to the next workflow, which is the same, just for transparent
[15:57] which is the same, just for transparent
[15:57] which is the same, just for transparent objects.
[15:58] objects.
[15:59] objects. Let's run this workflow, and what it has
[16:01] Let's run this workflow, and what it has
[16:01] Let's run this workflow, and what it has extra is that SD map node for
[16:03] extra is that SD map node for
[16:03] extra is that SD map node for transparent objects.
[16:05] transparent objects.
[16:05] transparent objects. And now we can see the background behind
[16:07] And now we can see the background behind
[16:07] And now we can see the background behind the bottle. Pretty cool, right? And
[16:09] the bottle. Pretty cool, right? And
[16:09] the bottle. Pretty cool, right? And later I will use AI to add shadows and
[16:12] later I will use AI to add shadows and
[16:12] later I will use AI to add shadows and labels and so on.
[16:13] labels and so on.
[16:13] labels and so on. And you can adjust the position and so
[16:15] And you can adjust the position and so
[16:15] And you can adjust the position and so on, just like in the previous workflow,
[16:18] on, just like in the previous workflow,
[16:18] on, just like in the previous workflow, move things around until you like the
[16:19] move things around until you like the
[16:19] move things around until you like the result.
[16:21] result.
[16:21] result. So, let's try with a different subject,
[16:23] So, let's try with a different subject,
[16:23] So, let's try with a different subject, like this vase of flowers. But, since it
[16:25] like this vase of flowers. But, since it
[16:25] like this vase of flowers. But, since it is not transparent, I bypass this node.
[16:29] is not transparent, I bypass this node.
[16:29] is not transparent, I bypass this node. So, now we got the vase there, but it is
[16:31] So, now we got the vase there, but it is
[16:31] So, now we got the vase there, but it is too big. So, we can make it smaller, and
[16:34] too big. So, we can make it smaller, and
[16:34] too big. So, we can make it smaller, and now it looks much better. So, now we
[16:36] now it looks much better. So, now we
[16:36] now it looks much better. So, now we have an image that we can manipulate
[16:37] have an image that we can manipulate
[16:38] have an image that we can manipulate further with AI.
[16:39] further with AI.
[16:39] further with AI. Check also episode 4 to see more about
[16:42] Check also episode 4 to see more about
[16:42] Check also episode 4 to see more about image editing models like Flux Klein.
[16:44] image editing models like Flux Klein.
[16:44] image editing models like Flux Klein. You can also use a certain size for
[16:46] You can also use a certain size for
[16:46] You can also use a certain size for resize, like I put the value I want for
[16:49] resize, like I put the value I want for
[16:49] resize, like I put the value I want for the longest side, and when I run it, the
[16:51] the longest side, and when I run it, the
[16:51] the longest side, and when I run it, the vase with flowers will have that size.
[16:54] vase with flowers will have that size.
[16:54] vase with flowers will have that size. Let's move to workflow 6, which is about
[16:56] Let's move to workflow 6, which is about
[16:56] Let's move to workflow 6, which is about image blending. It is still like the
[16:58] image blending. It is still like the
[16:58] image blending. It is still like the combine before, but from a different
[17:01] combine before, but from a different
[17:01] combine before, but from a different node pack, and it has more settings to
[17:03] node pack, and it has more settings to
[17:03] node pack, and it has more settings to play around with. So, here they are in
[17:05] play around with. So, here they are in
[17:05] play around with. So, here they are in reverse. Background first, and then
[17:07] reverse. Background first, and then
[17:07] reverse. Background first, and then foreground after.
[17:09] foreground after.
[17:09] foreground after. The foreground background is removed.
[17:11] The foreground background is removed.
[17:11] The foreground background is removed. Then, on this node, we merge the
[17:13] Then, on this node, we merge the
[17:13] Then, on this node, we merge the background with the foreground, and when
[17:15] background with the foreground, and when
[17:15] background with the foreground, and when we run it, we get the same result as in
[17:17] we run it, we get the same result as in
[17:17] we run it, we get the same result as in the previous workflow.
[17:19] the previous workflow.
[17:19] the previous workflow. And we have extra options for rotate.
[17:22] And we have extra options for rotate.
[17:22] And we have extra options for rotate. So, this can be quite useful for
[17:23] So, this can be quite useful for
[17:23] So, this can be quite useful for different projects. We can scale the
[17:26] different projects. We can scale the
[17:26] different projects. We can scale the objects how we want, but we can also
[17:28] objects how we want, but we can also
[17:28] objects how we want, but we can also adjust the aspect ratio, like squeezing
[17:31] adjust the aspect ratio, like squeezing
[17:31] adjust the aspect ratio, like squeezing and stretching the bottle to create some
[17:33] and stretching the bottle to create some
[17:33] and stretching the bottle to create some variety. And we also have mirror, which
[17:36] variety. And we also have mirror, which
[17:36] variety. And we also have mirror, which can help, and opacity if we want to make
[17:39] can help, and opacity if we want to make
[17:39] can help, and opacity if we want to make it more transparent. And also very
[17:41] it more transparent. And also very
[17:41] it more transparent. And also very useful, we have all those blending modes
[17:44] useful, we have all those blending modes
[17:44] useful, we have all those blending modes from Photoshop. In fact, I think there
[17:47] from Photoshop. In fact, I think there
[17:47] from Photoshop. In fact, I think there are more than in Photoshop. So,
[17:49] are more than in Photoshop. So,
[17:49] are more than in Photoshop. So, depending on the images, you can create
[17:51] depending on the images, you can create
[17:51] depending on the images, you can create pretty complex photo manipulations with
[17:54] pretty complex photo manipulations with
[17:54] pretty complex photo manipulations with these nodes and prepare the image before
[17:56] these nodes and prepare the image before
[17:56] these nodes and prepare the image before it goes to AI or at the end to modify
[17:59] it goes to AI or at the end to modify
[17:59] it goes to AI or at the end to modify your AI generation and add textures and
[18:02] your AI generation and add textures and
[18:02] your AI generation and add textures and overlays on top and so on. And let's
[18:05] overlays on top and so on. And let's
[18:05] overlays on top and so on. And let's move to the next workflow with image
[18:07] move to the next workflow with image
[18:07] move to the next workflow with image compare. Since it can be useful to
[18:09] compare. Since it can be useful to
[18:09] compare. Since it can be useful to compare before and after and see the
[18:12] compare before and after and see the
[18:12] compare before and after and see the changes. So, I have two images here, but
[18:15] changes. So, I have two images here, but
[18:15] changes. So, I have two images here, but those images can be like the original
[18:17] those images can be like the original
[18:17] those images can be like the original and the AI image generated after or any
[18:20] and the AI image generated after or any
[18:20] and the AI image generated after or any other images that come from a VAE decode
[18:22] other images that come from a VAE decode
[18:22] other images that come from a VAE decode node or other nodes. And then we have
[18:25] node or other nodes. And then we have
[18:25] node or other nodes. And then we have this image compare node from RG3. You
[18:27] this image compare node from RG3. You
[18:28] this image compare node from RG3. You just search for image compare and it is
[18:30] just search for image compare and it is
[18:30] just search for image compare and it is easy to find. And when you run the
[18:32] easy to find. And when you run the
[18:32] easy to find. And when you run the workflow, you can compare the before and
[18:34] workflow, you can compare the before and
[18:34] workflow, you can compare the before and after using the slider. Another node
[18:36] after using the slider. Another node
[18:37] after using the slider. Another node that you can use is from the iTools
[18:38] that you can use is from the iTools
[18:38] that you can use is from the iTools pack. If I run it, I have the same
[18:41] pack. If I run it, I have the same
[18:41] pack. If I run it, I have the same before and after, but we can also use
[18:44] before and after, but we can also use
[18:44] before and after, but we can also use this circle as a preview to isolate only
[18:47] this circle as a preview to isolate only
[18:47] this circle as a preview to isolate only one area to see how it looked before. Or
[18:50] one area to see how it looked before. Or
[18:50] one area to see how it looked before. Or you can press A or B and it will show
[18:52] you can press A or B and it will show
[18:52] you can press A or B and it will show only that image. You search for this
[18:55] only that image. You search for this
[18:55] only that image. You search for this node like iTools image compare. So, both
[18:58] node like iTools image compare. So, both
[18:58] node like iTools image compare. So, both are easy to use. And many times you need
[19:01] are easy to use. And many times you need
[19:01] are easy to use. And many times you need to see both images at the same time,
[19:03] to see both images at the same time,
[19:03] to see both images at the same time, maybe for presentations. So, now with
[19:06] maybe for presentations. So, now with
[19:06] maybe for presentations. So, now with this image compare node, you can see it
[19:08] this image compare node, you can see it
[19:08] this image compare node, you can see it has some text for each image. And if I
[19:11] has some text for each image. And if I
[19:11] has some text for each image. And if I run it, I the image with text under it.
[19:14] run it, I the image with text under it.
[19:14] run it, I the image with text under it. And you can change the text how you want
[19:16] And you can change the text how you want
[19:16] And you can change the text how you want or the color and the background. And
[19:18] or the color and the background. And
[19:18] or the color and the background. And when you run it again, it gets updated.
[19:21] when you run it again, it gets updated.
[19:21] when you run it again, it gets updated. So, if I load different images, you can
[19:23] So, if I load different images, you can
[19:23] So, if I load different images, you can see how it looks and how it adjusts if
[19:25] see how it looks and how it adjusts if
[19:25] see how it looks and how it adjusts if the image sizes are different. You have
[19:28] the image sizes are different. You have
[19:28] the image sizes are different. You have some size base options here that take
[19:30] some size base options here that take
[19:30] some size base options here that take into account the image sizes. So, play
[19:33] into account the image sizes. So, play
[19:33] into account the image sizes. So, play around with those to see what it can do.
[19:35] around with those to see what it can do.
[19:35] around with those to see what it can do. Let me close the workflow again and move
[19:37] Let me close the workflow again and move
[19:37] Let me close the workflow again and move to the next workflow. This time, the
[19:39] to the next workflow. This time, the
[19:39] to the next workflow. This time, the image stitch.
[19:41] image stitch.
[19:41] image stitch. Many times, you do not need complex
[19:43] Many times, you do not need complex
[19:43] Many times, you do not need complex manipulation. You just need two images
[19:45] manipulation. You just need two images
[19:45] manipulation. You just need two images next to each other combined in a single
[19:47] next to each other combined in a single
[19:47] next to each other combined in a single image.
[19:48] image.
[19:48] image. So, you get something like this. You can
[19:50] So, you get something like this. You can
[19:50] So, you get something like this. You can change the direction of the image, like
[19:52] change the direction of the image, like
[19:53] change the direction of the image, like how they are arranged. And the node
[19:55] how they are arranged. And the node
[19:55] how they are arranged. And the node comes with default comfy UI. So, it does
[19:57] comes with default comfy UI. So, it does
[19:58] comes with default comfy UI. So, it does not need an extra node pack.
[20:00] not need an extra node pack.
[20:00] not need an extra node pack. You can change the spacing between
[20:01] You can change the spacing between
[20:01] You can change the spacing between images and you can change the spacing
[20:04] images and you can change the spacing
[20:04] images and you can change the spacing color. And there is another node with
[20:06] color. And there is another node with
[20:06] color. And there is another node with more options.
[20:07] more options.
[20:08] more options. So, for this one, it does the same
[20:10] So, for this one, it does the same
[20:10] So, for this one, it does the same thing, but it also lets you use four
[20:12] thing, but it also lets you use four
[20:13] thing, but it also lets you use four images instead of two. So, I can add
[20:16] images instead of two. So, I can add
[20:16] images instead of two. So, I can add another image here and now we can see
[20:18] another image here and now we can see
[20:18] another image here and now we can see all three images.
[20:20] all three images.
[20:20] all three images. I can change the images, and when I run
[20:23] I can change the images, and when I run
[20:23] I can change the images, and when I run it, it is updated and so on.
[20:25] it, it is updated and so on.
[20:25] it, it is updated and so on. It also has a megapixel value. So, you
[20:28] It also has a megapixel value. So, you
[20:28] It also has a megapixel value. So, you can control how big the final image
[20:30] can control how big the final image
[20:30] can control how big the final image should be.
[20:31] should be.
[20:31] should be. So, now it is a more manageable size and
[20:34] So, now it is a more manageable size and
[20:34] So, now it is a more manageable size and AI can work better with that image.
[20:36] AI can work better with that image.
[20:36] AI can work better with that image. You can also set max width and height
[20:38] You can also set max width and height
[20:38] You can also set max width and height for the image, so you have more control.
[20:41] for the image, so you have more control.
[20:41] for the image, so you have more control. Let's move now to the next workflow.
[20:44] Let's move now to the next workflow.
[20:44] Let's move now to the next workflow. Something many platforms or tools have,
[20:47] Something many platforms or tools have,
[20:47] Something many platforms or tools have, like filters and image color adjustments
[20:49] like filters and image color adjustments
[20:49] like filters and image color adjustments and so on.
[20:50] and so on.
[20:51] and so on. So, I tested different nodes in this
[20:52] So, I tested different nodes in this
[20:52] So, I tested different nodes in this workflow, and I will go really quickly
[20:54] workflow, and I will go really quickly
[20:54] workflow, and I will go really quickly through all of them that I found useful.
[20:57] through all of them that I found useful.
[20:57] through all of them that I found useful. And there are many other nodes that give
[20:58] And there are many other nodes that give
[20:58] And there are many other nodes that give similar results.
[21:00] similar results.
[21:00] similar results. To make them easier to access, I added a
[21:02] To make them easier to access, I added a
[21:02] To make them easier to access, I added a switch on the left for all the
[21:04] switch on the left for all the
[21:04] switch on the left for all the workflows. So, I kept it simple so you
[21:06] workflows. So, I kept it simple so you
[21:06] workflows. So, I kept it simple so you can see it. You have a load image node,
[21:09] can see it. You have a load image node,
[21:09] can see it. You have a load image node, and then you have the node that applies
[21:11] and then you have the node that applies
[21:11] and then you have the node that applies the effect. The image can come from a
[21:13] the effect. The image can come from a
[21:13] the effect. The image can come from a workflow like after VAE decode and so
[21:16] workflow like after VAE decode and so
[21:16] workflow like after VAE decode and so on. And each of these workflows has a
[21:18] on. And each of these workflows has a
[21:18] on. And each of these workflows has a similar node with different settings.
[21:21] similar node with different settings.
[21:21] similar node with different settings. Then I added an image comparer node so
[21:23] Then I added an image comparer node so
[21:23] Then I added an image comparer node so you can compare the images, and then a
[21:25] you can compare the images, and then a
[21:25] you can compare the images, and then a preview node since it needs a lot of
[21:28] preview node since it needs a lot of
[21:28] preview node since it needs a lot of adjustments and you probably do not want
[21:30] adjustments and you probably do not want
[21:30] adjustments and you probably do not want to save after each change.
[21:32] to save after each change.
[21:32] to save after each change. You can right-click on the image when
[21:34] You can right-click on the image when
[21:34] You can right-click on the image when you like it and save it. So, this one
[21:36] you like it and save it. So, this one
[21:36] you like it and save it. So, this one adds a soft light effect to the image.
[21:39] adds a soft light effect to the image.
[21:39] adds a soft light effect to the image. To switch to the next one, click on the
[21:41] To switch to the next one, click on the
[21:41] To switch to the next one, click on the effect you want, then click on the arrow
[21:43] effect you want, then click on the arrow
[21:43] effect you want, then click on the arrow to jump to that workflow. So, this one
[21:46] to jump to that workflow. So, this one
[21:46] to jump to that workflow. So, this one adds a Gaussian blur effect. Maybe you
[21:48] adds a Gaussian blur effect. Maybe you
[21:48] adds a Gaussian blur effect. Maybe you want to blur a background or something.
[21:50] want to blur a background or something.
[21:50] want to blur a background or something. I will cut the parts where I switch the
[21:52] I will cut the parts where I switch the
[21:52] I will cut the parts where I switch the workflow and only show you the results
[21:54] workflow and only show you the results
[21:54] workflow and only show you the results since there are quite a few.
[21:56] since there are quite a few.
[21:56] since there are quite a few. This one adds an HDR effect. This one is
[21:59] This one adds an HDR effect. This one is
[21:59] This one adds an HDR effect. This one is called skin beauty and it kind of blurs
[22:02] called skin beauty and it kind of blurs
[22:02] called skin beauty and it kind of blurs the skin.
[22:03] the skin.
[22:03] the skin. This is called film and it has settings
[22:05] This is called film and it has settings
[22:05] This is called film and it has settings to adjust the noise, vignette, some
[22:08] to adjust the noise, vignette, some
[22:08] to adjust the noise, vignette, some blurred background, and other settings.
[22:11] blurred background, and other settings.
[22:11] blurred background, and other settings. Color map lets you adjust the color.
[22:14] Color map lets you adjust the color.
[22:14] Color map lets you adjust the color. Depending on the settings, you can get
[22:16] Depending on the settings, you can get
[22:16] Depending on the settings, you can get different color variations. You can add
[22:18] different color variations. You can add
[22:18] different color variations. You can add grain like you see in some movies or a
[22:21] grain like you see in some movies or a
[22:21] grain like you see in some movies or a retro look. Sometimes when images have
[22:23] retro look. Sometimes when images have
[22:23] retro look. Sometimes when images have that plastic look, adding a little bit
[22:25] that plastic look, adding a little bit
[22:25] that plastic look, adding a little bit of noise breaks that smoothness and
[22:27] of noise breaks that smoothness and
[22:28] of noise breaks that smoothness and makes it look more real.
[22:29] makes it look more real.
[22:29] makes it look more real. Motion blur. Maybe you need to blur a
[22:31] Motion blur. Maybe you need to blur a
[22:31] Motion blur. Maybe you need to blur a background for a car to show it in
[22:33] background for a car to show it in
[22:33] background for a car to show it in motion. Channel shake adds this color
[22:35] motion. Channel shake adds this color
[22:35] motion. Channel shake adds this color shift effect like chromatic aberration.
[22:38] shift effect like chromatic aberration.
[22:38] shift effect like chromatic aberration. Halftone is that old print effect. Maybe
[22:41] Halftone is that old print effect. Maybe
[22:41] Halftone is that old print effect. Maybe you can do some comics and apply it as
[22:42] you can do some comics and apply it as
[22:43] you can do some comics and apply it as an overlay on top of another image.
[22:45] an overlay on top of another image.
[22:45] an overlay on top of another image. Invert image just inverts the colors.
[22:47] Invert image just inverts the colors.
[22:47] Invert image just inverts the colors. You can adjust the brightness and
[22:49] You can adjust the brightness and
[22:49] You can adjust the brightness and contrast how you want just like in many
[22:52] contrast how you want just like in many
[22:52] contrast how you want just like in many photo editing software programs.
[22:54] photo editing software programs.
[22:54] photo editing software programs. Auto adjust can do a subtle adjustment,
[22:56] Auto adjust can do a subtle adjustment,
[22:57] Auto adjust can do a subtle adjustment, but it also has more options you can use
[22:59] but it also has more options you can use
[22:59] but it also has more options you can use to adjust the colors how you want and
[23:00] to adjust the colors how you want and
[23:00] to adjust the colors how you want and create different effects. Levels is like
[23:03] create different effects. Levels is like
[23:03] create different effects. Levels is like in Photoshop and it can be quite useful
[23:05] in Photoshop and it can be quite useful
[23:05] in Photoshop and it can be quite useful sometimes. With exposure, you just
[23:08] sometimes. With exposure, you just
[23:08] sometimes. With exposure, you just select how much exposure you want. Color
[23:11] select how much exposure you want. Color
[23:11] select how much exposure you want. Color of shadows and highlights is quite
[23:13] of shadows and highlights is quite
[23:13] of shadows and highlights is quite useful to color only the shadows or only
[23:15] useful to color only the shadows or only
[23:15] useful to color only the shadows or only the highlights to create different
[23:17] the highlights to create different
[23:17] the highlights to create different styles or effects like Instagram looking
[23:20] styles or effects like Instagram looking
[23:20] styles or effects like Instagram looking filters or something.
[23:22] filters or something.
[23:22] filters or something. Color balance is also useful to correct
[23:24] Color balance is also useful to correct
[23:24] Color balance is also useful to correct or modify the colors. It depends on the
[23:27] or modify the colors. It depends on the
[23:27] or modify the colors. It depends on the image. You do not have universal
[23:28] image. You do not have universal
[23:29] image. You do not have universal settings. Just try, change things and
[23:32] settings. Just try, change things and
[23:32] settings. Just try, change things and see what you can do.
[23:33] see what you can do.
[23:33] see what you can do. Color temperature lets you change the
[23:35] Color temperature lets you change the
[23:35] Color temperature lets you change the mood like warm or cold. But let me show
[23:38] mood like warm or cold. But let me show
[23:38] mood like warm or cold. But let me show you how you can combine those nodes to
[23:40] you how you can combine those nodes to
[23:40] you how you can combine those nodes to get a template that lets you do more
[23:42] get a template that lets you do more
[23:42] get a template that lets you do more creative stuff or filters. In this
[23:44] creative stuff or filters. In this
[23:44] creative stuff or filters. In this example, I have an image blend node. For
[23:47] example, I have an image blend node. For
[23:47] example, I have an image blend node. For the background, we use the actual image
[23:50] the background, we use the actual image
[23:50] the background, we use the actual image of the girl and for the foreground, we
[23:52] of the girl and for the foreground, we
[23:52] of the girl and for the foreground, we use a paper texture as an overlay so we
[23:55] use a paper texture as an overlay so we
[23:55] use a paper texture as an overlay so we can give it a vintage look.
[23:57] can give it a vintage look.
[23:57] can give it a vintage look. So that node combines both. But because
[23:59] So that node combines both. But because
[24:00] So that node combines both. But because I used a multiply blending mode, it only
[24:02] I used a multiply blending mode, it only
[24:02] I used a multiply blending mode, it only shows the dark parts of that paper
[24:04] shows the dark parts of that paper
[24:04] shows the dark parts of that paper texture. After that, I added a film
[24:06] texture. After that, I added a film
[24:06] texture. After that, I added a film effect with some grain. Then a node to
[24:09] effect with some grain. Then a node to
[24:09] effect with some grain. Then a node to adjust the brightness and contrast and
[24:11] adjust the brightness and contrast and
[24:11] adjust the brightness and contrast and one to adjust the color balance.
[24:13] one to adjust the color balance.
[24:13] one to adjust the color balance. So we connected all those effect nodes
[24:15] So we connected all those effect nodes
[24:15] So we connected all those effect nodes one after the other to create something
[24:17] one after the other to create something
[24:17] one after the other to create something like in this example.
[24:19] like in this example.
[24:19] like in this example. So now I have this filter effect that
[24:23] So now I have this filter effect that
[24:23] So now I have this filter effect that looks pretty interesting, isn't it? Like
[24:25] looks pretty interesting, isn't it? Like
[24:25] looks pretty interesting, isn't it? Like a retro look effect. And the cool part
[24:27] a retro look effect. And the cool part
[24:27] a retro look effect. And the cool part is that you can upload a different image
[24:29] is that you can upload a different image
[24:30] is that you can upload a different image and get the same effect applied.
[24:32] and get the same effect applied.
[24:32] and get the same effect applied. So let's say I use this face of flowers.
[24:36] So let's say I use this face of flowers.
[24:36] So let's say I use this face of flowers. Now, because it is not the same size or
[24:39] Now, because it is not the same size or
[24:39] Now, because it is not the same size or even the same ratio, some things will
[24:41] even the same ratio, some things will
[24:41] even the same ratio, some things will not work.
[24:43] not work.
[24:43] not work. I guess you can add some extra nodes to
[24:44] I guess you can add some extra nodes to
[24:44] I guess you can add some extra nodes to make the size match or adjust it here
[24:46] make the size match or adjust it here
[24:47] make the size match or adjust it here from resize to always be a certain size,
[24:49] from resize to always be a certain size,
[24:49] from resize to always be a certain size, but let me show you what happens when
[24:51] but let me show you what happens when
[24:51] but let me show you what happens when the sizes are different. I still get the
[24:53] the sizes are different. I still get the
[24:53] the sizes are different. I still get the same effect, but the paper texture now
[24:56] same effect, but the paper texture now
[24:56] same effect, but the paper texture now is too small for it. So, it does not
[24:58] is too small for it. So, it does not
[24:58] is too small for it. So, it does not cover the entire area.
[25:00] cover the entire area.
[25:00] cover the entire area. So, what I can do to fix it is scale the
[25:02] So, what I can do to fix it is scale the
[25:02] So, what I can do to fix it is scale the paper texture. So, you can see I can
[25:04] paper texture. So, you can see I can
[25:04] paper texture. So, you can see I can make it larger. So, let me adjust it a
[25:06] make it larger. So, let me adjust it a
[25:06] make it larger. So, let me adjust it a little bit more so it fits.
[25:08] little bit more so it fits.
[25:08] little bit more so it fits. So, now it looks great. A transformation
[25:10] So, now it looks great. A transformation
[25:10] So, now it looks great. A transformation from a clean one to a dirtier, older
[25:13] from a clean one to a dirtier, older
[25:13] from a clean one to a dirtier, older look.
[25:14] look.
[25:14] look. So, only your imagination is the limit
[25:16] So, only your imagination is the limit
[25:16] So, only your imagination is the limit of what workflows you can make.
[25:18] of what workflows you can make.
[25:18] of what workflows you can make. Play with nodes, change settings, break
[25:21] Play with nodes, change settings, break
[25:21] Play with nodes, change settings, break things, and start over because that is
[25:23] things, and start over because that is
[25:23] things, and start over because that is the way you learn ComfyUI, and you can
[25:26] the way you learn ComfyUI, and you can
[25:26] the way you learn ComfyUI, and you can have some fun in the process.
[25:28] have some fun in the process.
[25:28] have some fun in the process. Let's go to workflows again, and this
[25:30] Let's go to workflows again, and this
[25:30] Let's go to workflows again, and this time let's check image transformations.
[25:33] time let's check image transformations.
[25:33] time let's check image transformations. A very useful one is image crop, like
[25:35] A very useful one is image crop, like
[25:35] A very useful one is image crop, like when you want only a part of the image.
[25:38] when you want only a part of the image.
[25:38] when you want only a part of the image. This node comes with ComfyUI, so you can
[25:40] This node comes with ComfyUI, so you can
[25:40] This node comes with ComfyUI, so you can see from the settings you can change the
[25:42] see from the settings you can change the
[25:42] see from the settings you can change the width and height or the coordinates.
[25:45] width and height or the coordinates.
[25:45] width and height or the coordinates. Right now, it took only the top left
[25:46] Right now, it took only the top left
[25:46] Right now, it took only the top left corner of the image. So, if I change the
[25:48] corner of the image. So, if I change the
[25:49] corner of the image. So, if I change the X value, I can move that to get a new
[25:51] X value, I can move that to get a new
[25:51] X value, I can move that to get a new crop. Let's reduce that value, and now
[25:53] crop. Let's reduce that value, and now
[25:54] crop. Let's reduce that value, and now we get the bunny head in the crop. We
[25:56] we get the bunny head in the crop. We
[25:56] we get the bunny head in the crop. We can adjust the Y value, so now we have a
[25:58] can adjust the Y value, so now we have a
[25:58] can adjust the Y value, so now we have a close-up of the bunny. And of course,
[26:00] close-up of the bunny. And of course,
[26:00] close-up of the bunny. And of course, adjust the width and height to make it
[26:02] adjust the width and height to make it
[26:02] adjust the width and height to make it fit your needs.
[26:04] fit your needs.
[26:04] fit your needs. The next one is for rotation, so you can
[26:06] The next one is for rotation, so you can
[26:06] The next one is for rotation, so you can rotate the image around to make it fit
[26:08] rotate the image around to make it fit
[26:08] rotate the image around to make it fit your vision. The third node you can use
[26:10] your vision. The third node you can use
[26:10] your vision. The third node you can use is for flip. That means you can mirror
[26:12] is for flip. That means you can mirror
[26:13] is for flip. That means you can mirror the image to point in the direction you
[26:14] the image to point in the direction you
[26:14] the image to point in the direction you want. And there is this node that has
[26:17] want. And there is this node that has
[26:17] want. And there is this node that has more in one.
[26:18] more in one.
[26:18] more in one. I'm not sure why the ComfyUI team does
[26:20] I'm not sure why the ComfyUI team does
[26:20] I'm not sure why the ComfyUI team does not make more nodes like this to have
[26:23] not make more nodes like this to have
[26:23] not make more nodes like this to have all these things in one.
[26:25] all these things in one.
[26:25] all these things in one. So, this one, besides the coordinates,
[26:27] So, this one, besides the coordinates,
[26:27] So, this one, besides the coordinates, also gives you access to other tools.
[26:30] also gives you access to other tools.
[26:30] also gives you access to other tools. Like I rotated and scaled this image in
[26:32] Like I rotated and scaled this image in
[26:32] Like I rotated and scaled this image in one go.
[26:33] one go.
[26:33] one go. Let me recreate this with the default
[26:35] Let me recreate this with the default
[26:35] Let me recreate this with the default values. So, mirror is similar to the
[26:37] values. So, mirror is similar to the
[26:37] values. So, mirror is similar to the flip node.
[26:38] flip node.
[26:38] flip node. The scale makes images smaller or
[26:40] The scale makes images smaller or
[26:40] The scale makes images smaller or larger, depending on the values you use.
[26:43] larger, depending on the values you use.
[26:43] larger, depending on the values you use. Aspect ratio lets you stretch the image.
[26:46] Aspect ratio lets you stretch the image.
[26:46] Aspect ratio lets you stretch the image. Maybe not on characters, but it might be
[26:48] Maybe not on characters, but it might be
[26:48] Maybe not on characters, but it might be useful on some objects.
[26:50] useful on some objects.
[26:51] useful on some objects. So, it gives you more control in a
[26:52] So, it gives you more control in a
[26:52] So, it gives you more control in a single node. Combined with filters and
[26:55] single node. Combined with filters and
[26:55] single node. Combined with filters and other things in a workflow, it is quite
[26:57] other things in a workflow, it is quite
[26:57] other things in a workflow, it is quite useful. Let's move to the next workflow.
[27:00] useful. Let's move to the next workflow.
[27:00] useful. Let's move to the next workflow. This time it is about image scale. Since
[27:03] This time it is about image scale. Since
[27:03] This time it is about image scale. Since many AI models work with a certain size,
[27:06] many AI models work with a certain size,
[27:06] many AI models work with a certain size, so you might want at some point in the
[27:07] so you might want at some point in the
[27:07] so you might want at some point in the workflow to adjust the size of the image
[27:10] workflow to adjust the size of the image
[27:10] workflow to adjust the size of the image to fit the AI workflow.
[27:12] to fit the AI workflow.
[27:12] to fit the AI workflow. So, I added a load image node here.
[27:15] So, I added a load image node here.
[27:15] So, I added a load image node here. Then I connected multiple nodes to show
[27:17] Then I connected multiple nodes to show
[27:17] Then I connected multiple nodes to show you what each node does.
[27:19] you what each node does.
[27:19] you what each node does. If you add a get image size node, you
[27:21] If you add a get image size node, you
[27:21] If you add a get image size node, you can get info about the width and height.
[27:24] can get info about the width and height.
[27:24] can get info about the width and height. That is very useful.
[27:25] That is very useful.
[27:25] That is very useful. For example, you want to generate a new
[27:28] For example, you want to generate a new
[27:28] For example, you want to generate a new image, but it should be the same size as
[27:30] image, but it should be the same size as
[27:31] image, but it should be the same size as the original. So, for example, I can add
[27:34] the original. So, for example, I can add
[27:34] the original. So, for example, I can add an empty latent node and connect the
[27:36] an empty latent node and connect the
[27:36] an empty latent node and connect the width and height to it, and then add the
[27:38] width and height to it, and then add the
[27:38] width and height to it, and then add the rest of the workflow for the respective
[27:40] rest of the workflow for the respective
[27:40] rest of the workflow for the respective AI model, and you can get the same size
[27:43] AI model, and you can get the same size
[27:43] AI model, and you can get the same size as the original image.
[27:44] as the original image.
[27:44] as the original image. Another useful one is when you want your
[27:47] Another useful one is when you want your
[27:47] Another useful one is when you want your image to be a maximum certain size. In
[27:49] image to be a maximum certain size. In
[27:49] image to be a maximum certain size. In this case, the largest size I want it to
[27:52] this case, the largest size I want it to
[27:52] this case, the largest size I want it to be is this. So, you can see it keeps
[27:54] be is this. So, you can see it keeps
[27:54] be is this. So, you can see it keeps that size and keeps the ratio of the
[27:56] that size and keeps the ratio of the
[27:56] that size and keeps the ratio of the original image.
[27:58] original image.
[27:58] original image. Now, this one is for when you want an
[27:59] Now, this one is for when you want an
[27:59] Now, this one is for when you want an exact size. So, for example, I can
[28:02] exact size. So, for example, I can
[28:02] exact size. So, for example, I can change the value for the width, and now
[28:05] change the value for the width, and now
[28:05] change the value for the width, and now when I run it, I get exactly that size.
[28:09] when I run it, I get exactly that size.
[28:09] when I run it, I get exactly that size. And I used a crop to the center because
[28:11] And I used a crop to the center because
[28:11] And I used a crop to the center because if I disable the crop, I get the same
[28:13] if I disable the crop, I get the same
[28:13] if I disable the crop, I get the same size, but the image is stretched to fit
[28:15] size, but the image is stretched to fit
[28:15] size, but the image is stretched to fit that size, and maybe you do not want
[28:18] that size, and maybe you do not want
[28:18] that size, and maybe you do not want that. So, I usually crop it. Then you
[28:21] that. So, I usually crop it. Then you
[28:21] that. So, I usually crop it. Then you can upscale the image by a certain
[28:22] can upscale the image by a certain
[28:22] can upscale the image by a certain value. So, let's say I want an image 1
[28:25] value. So, let's say I want an image 1
[28:25] value. So, let's say I want an image 1 and 1/2 times larger than it is now, or
[28:27] and 1/2 times larger than it is now, or
[28:27] and 1/2 times larger than it is now, or 1.2. And when I run it, I get that exact
[28:31] 1.2. And when I run it, I get that exact
[28:31] 1.2. And when I run it, I get that exact scale.
[28:32] scale.
[28:32] scale. So, if I want it scaled two times, I get
[28:35] So, if I want it scaled two times, I get
[28:35] So, if I want it scaled two times, I get what I asked for, a bigger image.
[28:37] what I asked for, a bigger image.
[28:37] what I asked for, a bigger image. Then we have another node that lets us
[28:39] Then we have another node that lets us
[28:39] Then we have another node that lets us keep the image ratio, and it uses
[28:42] keep the image ratio, and it uses
[28:42] keep the image ratio, and it uses megapixels to adjust the size. Like you
[28:44] megapixels to adjust the size. Like you
[28:44] megapixels to adjust the size. Like you multiply the width with the height to
[28:46] multiply the width with the height to
[28:47] multiply the width with the height to get 1 or 2 megapixels. Most of the
[28:49] get 1 or 2 megapixels. Most of the
[28:49] get 1 or 2 megapixels. Most of the models we have now are trained at around
[28:51] models we have now are trained at around
[28:51] models we have now are trained at around 1 megapixel anyway.
[28:53] 1 megapixel anyway.
[28:53] 1 megapixel anyway. Then for the last node, you have more
[28:55] Then for the last node, you have more
[28:55] Then for the last node, you have more options for control.
[28:57] options for control.
[28:57] options for control. You can set the exact width and height
[28:59] You can set the exact width and height
[28:59] You can set the exact width and height you want.
[29:00] you want.
[29:00] you want. You also have more options for how to
[29:02] You also have more options for how to
[29:02] You also have more options for how to keep proportions. Like I usually use
[29:05] keep proportions. Like I usually use
[29:05] keep proportions. Like I usually use crop, but sometimes maybe for out-paint
[29:08] crop, but sometimes maybe for out-paint
[29:08] crop, but sometimes maybe for out-paint or something, you do not want to crop.
[29:11] or something, you do not want to crop.
[29:11] or something, you do not want to crop. You want the entire image and add some
[29:13] You want the entire image and add some
[29:13] You want the entire image and add some extra pixels to fill that. So, play with
[29:15] extra pixels to fill that. So, play with
[29:15] extra pixels to fill that. So, play with those settings and see what each one can
[29:17] those settings and see what each one can
[29:17] those settings and see what each one can do.
[29:18] do.
[29:18] do. You can also choose on what device to
[29:20] You can also choose on what device to
[29:20] You can also choose on what device to run, like CPU or GPU.
[29:23] run, like CPU or GPU.
[29:23] run, like CPU or GPU. On the GPU, the Lanzos method I used is
[29:26] On the GPU, the Lanzos method I used is
[29:26] On the GPU, the Lanzos method I used is not supported, but if I use something
[29:28] not supported, but if I use something
[29:28] not supported, but if I use something else like nearest exact, it should work
[29:31] else like nearest exact, it should work
[29:31] else like nearest exact, it should work just fine.
[29:32] just fine.
[29:32] just fine. But, you can leave it on CPU by default
[29:35] But, you can leave it on CPU by default
[29:35] But, you can leave it on CPU by default to save some VRAM, but I assume it does
[29:37] to save some VRAM, but I assume it does
[29:37] to save some VRAM, but I assume it does not consume too much anyway.
[29:39] not consume too much anyway.
[29:39] not consume too much anyway. And that is for the scale node. Let's
[29:42] And that is for the scale node. Let's
[29:42] And that is for the scale node. Let's move to the next workflow, the llama
[29:44] move to the next workflow, the llama
[29:44] move to the next workflow, the llama remover. And it does not remove llamas
[29:47] remover. And it does not remove llamas
[29:47] remover. And it does not remove llamas from images.
[29:49] from images.
[29:49] from images. It just uses a llama model.
[29:51] It just uses a llama model.
[29:51] It just uses a llama model. Llama stands for large mask in-painting.
[29:54] Llama stands for large mask in-painting.
[29:54] Llama stands for large mask in-painting. So, we load the image, we have the llama
[29:56] So, we load the image, we have the llama
[29:56] So, we load the image, we have the llama remover node, and we need to make a mask
[29:59] remover node, and we need to make a mask
[29:59] remover node, and we need to make a mask for the things we want to remove. So,
[30:01] for the things we want to remove. So,
[30:01] for the things we want to remove. So, right-click on the image and select open
[30:03] right-click on the image and select open
[30:03] right-click on the image and select open in mask editor.
[30:05] in mask editor.
[30:05] in mask editor. You can zoom in with the mouse wheel,
[30:06] You can zoom in with the mouse wheel,
[30:06] You can zoom in with the mouse wheel, and then you can check the brush size
[30:08] and then you can check the brush size
[30:08] and then you can check the brush size and adjust it how you want so it fits.
[30:10] and adjust it how you want so it fits.
[30:10] and adjust it how you want so it fits. And then you paint over the object you
[30:12] And then you paint over the object you
[30:12] And then you paint over the object you want to remove. So, I mask this area,
[30:15] want to remove. So, I mask this area,
[30:15] want to remove. So, I mask this area, and then I click on the save button.
[30:17] and then I click on the save button.
[30:17] and then I click on the save button. Now we have that mask there. So, when I
[30:19] Now we have that mask there. So, when I
[30:19] Now we have that mask there. So, when I run the workflow, we get that thing
[30:21] run the workflow, we get that thing
[30:21] run the workflow, we get that thing removed. Now it is very fast. So, it is
[30:25] removed. Now it is very fast. So, it is
[30:25] removed. Now it is very fast. So, it is not as good as an edit model, but you
[30:27] not as good as an edit model, but you
[30:27] not as good as an edit model, but you get control over the things you remove.
[30:29] get control over the things you remove.
[30:29] get control over the things you remove. So, it might look smudged sometimes, but
[30:31] So, it might look smudged sometimes, but
[30:31] So, it might look smudged sometimes, but it is helpful in many situations.
[30:34] it is helpful in many situations.
[30:34] it is helpful in many situations. And you have these settings to try until
[30:36] And you have these settings to try until
[30:36] And you have these settings to try until you get the results you are after. And
[30:38] you get the results you are after. And
[30:38] you get the results you are after. And if you want to edit it, you can go back
[30:40] if you want to edit it, you can go back
[30:40] if you want to edit it, you can go back to the mask editor. You can clean the
[30:41] to the mask editor. You can clean the
[30:42] to the mask editor. You can clean the selection if you want, or you can mask
[30:43] selection if you want, or you can mask
[30:44] selection if you want, or you can mask more things. Let's say I do not want
[30:46] more things. Let's say I do not want
[30:46] more things. Let's say I do not want this button and maybe this thing here.
[30:49] this button and maybe this thing here.
[30:49] this button and maybe this thing here. Save the mask, so now we can see that
[30:51] Save the mask, so now we can see that
[30:51] Save the mask, so now we can see that mask there, run the workflow, and now we
[30:54] mask there, run the workflow, and now we
[30:54] mask there, run the workflow, and now we have our image without those elements.
[30:57] have our image without those elements.
[30:57] have our image without those elements. It is not perfect, but maybe with some
[30:59] It is not perfect, but maybe with some
[30:59] It is not perfect, but maybe with some different settings or a different mask,
[31:01] different settings or a different mask,
[31:01] different settings or a different mask, you can improve it. You can also use it
[31:04] you can improve it. You can also use it
[31:04] you can improve it. You can also use it to remove watermarks and other things.
[31:06] to remove watermarks and other things.
[31:06] to remove watermarks and other things. And for the speed, if we look in the
[31:08] And for the speed, if we look in the
[31:08] And for the speed, if we look in the console, it takes about 2 seconds, so it
[31:11] console, it takes about 2 seconds, so it
[31:11] console, it takes about 2 seconds, so it is quite fast. Let's move now to the
[31:13] is quite fast. Let's move now to the
[31:13] is quite fast. Let's move now to the last workflow, where I combined
[31:15] last workflow, where I combined
[31:15] last workflow, where I combined different nodes that we learned today
[31:17] different nodes that we learned today
[31:17] different nodes that we learned today with a flux client workflow from episode
[31:19] with a flux client workflow from episode
[31:19] with a flux client workflow from episode 4.
[31:20] 4.
[31:20] 4. I loaded the background image here, then
[31:22] I loaded the background image here, then
[31:23] I loaded the background image here, then I added this image of an empty bottle,
[31:25] I added this image of an empty bottle,
[31:25] I added this image of an empty bottle, then I removed the background from the
[31:27] then I removed the background from the
[31:27] then I removed the background from the bottle, and I used this image blend node
[31:30] bottle, and I used this image blend node
[31:30] bottle, and I used this image blend node to merge them together.
[31:32] to merge them together.
[31:32] to merge them together. So when I run it, I get that bottle on
[31:34] So when I run it, I get that bottle on
[31:34] So when I run it, I get that bottle on the exact same background. So simple
[31:36] the exact same background. So simple
[31:36] the exact same background. So simple stuff, one layer on top of the other,
[31:39] stuff, one layer on top of the other,
[31:39] stuff, one layer on top of the other, just like in Photoshop.
[31:40] just like in Photoshop.
[31:40] just like in Photoshop. Then I added a flux client workflow in
[31:43] Then I added a flux client workflow in
[31:43] Then I added a flux client workflow in this group. And when I am happy with the
[31:45] this group. And when I am happy with the
[31:45] this group. And when I am happy with the bottle position and scale and so on, I
[31:48] bottle position and scale and so on, I
[31:48] bottle position and scale and so on, I can enable this group. So now it will
[31:50] can enable this group. So now it will
[31:50] can enable this group. So now it will use that flux edit model to edit the
[31:52] use that flux edit model to edit the
[31:52] use that flux edit model to edit the image.
[31:53] image.
[31:53] image. I added here in the prompt to add a
[31:55] I added here in the prompt to add a
[31:55] I added here in the prompt to add a shadow and a black cap for the bottle,
[31:58] shadow and a black cap for the bottle,
[31:58] shadow and a black cap for the bottle, so that resulting image is entering
[31:59] so that resulting image is entering
[31:59] so that resulting image is entering here.
[32:00] here.
[32:00] here. In the original workflow, we had a load
[32:02] In the original workflow, we had a load
[32:02] In the original workflow, we had a load image node. So I just connected the
[32:05] image node. So I just connected the
[32:05] image node. So I just connected the result of the previous workflow instead.
[32:08] result of the previous workflow instead.
[32:08] result of the previous workflow instead. So now the image goes through all that
[32:09] So now the image goes through all that
[32:09] So now the image goes through all that workflow and generates a new image with
[32:11] workflow and generates a new image with
[32:11] workflow and generates a new image with AI with the changes we asked for. So you
[32:14] AI with the changes we asked for. So you
[32:14] AI with the changes we asked for. So you can see now we have the bottle and the
[32:16] can see now we have the bottle and the
[32:16] can see now we have the bottle and the cap.
[32:19] It is very important to use a fixed
[32:20] It is very important to use a fixed
[32:20] It is very important to use a fixed seed, and you can change the seed
[32:22] seed, and you can change the seed
[32:22] seed, and you can change the seed manually to get a different result. Like
[32:25] manually to get a different result. Like
[32:25] manually to get a different result. Like if I use the next seed, we get a
[32:27] if I use the next seed, we get a
[32:27] if I use the next seed, we get a different result with a different shadow
[32:28] different result with a different shadow
[32:28] different result with a different shadow and light.
[32:30] and light.
[32:30] and light. Then I added another workflow to take it
[32:31] Then I added another workflow to take it
[32:31] Then I added another workflow to take it even further. It takes that result, and
[32:34] even further. It takes that result, and
[32:34] even further. It takes that result, and now I want it here to add a vintage
[32:35] now I want it here to add a vintage
[32:35] now I want it here to add a vintage label that says pizza, and to add a
[32:37] label that says pizza, and to add a
[32:37] label that says pizza, and to add a warning light. Let's run this workflow
[32:40] warning light. Let's run this workflow
[32:40] warning light. Let's run this workflow and because the previous seed was fixed,
[32:42] and because the previous seed was fixed,
[32:42] and because the previous seed was fixed, it only continues from here. It does not
[32:44] it only continues from here. It does not
[32:44] it only continues from here. It does not regenerate all the steps. And now you
[32:47] regenerate all the steps. And now you
[32:47] regenerate all the steps. And now you can see how it was before and how it is
[32:49] can see how it was before and how it is
[32:49] can see how it was before and how it is now.
[32:50] now.
[32:50] now. We have our background and our bottle,
[32:52] We have our background and our bottle,
[32:52] We have our background and our bottle, but adjusted to look how we need it.
[32:55] but adjusted to look how we need it.
[32:55] but adjusted to look how we need it. And you can keep adding workflows as
[32:56] And you can keep adding workflows as
[32:56] And you can keep adding workflows as long as you have enough VRAM. I used the
[32:59] long as you have enough VRAM. I used the
[32:59] long as you have enough VRAM. I used the same model on all of them, so it did not
[33:01] same model on all of them, so it did not
[33:01] same model on all of them, so it did not consume so much VRAM.
[33:03] consume so much VRAM.
[33:03] consume so much VRAM. So if we enable this one, it is the
[33:05] So if we enable this one, it is the
[33:05] So if we enable this one, it is the final color corrections for the final
[33:07] final color corrections for the final
[33:07] final color corrections for the final image. So it only continues from here
[33:10] image. So it only continues from here
[33:10] image. So it only continues from here and I added some noise and some color
[33:12] and I added some noise and some color
[33:12] and I added some noise and some color changes to get this result.
[33:14] changes to get this result.
[33:14] changes to get this result. Now here is the cool part. I can go to
[33:16] Now here is the cool part. I can go to
[33:16] Now here is the cool part. I can go to this image blending node and maybe I
[33:19] this image blending node and maybe I
[33:19] this image blending node and maybe I want to move the bottle. Let's say I put
[33:21] want to move the bottle. Let's say I put
[33:21] want to move the bottle. Let's say I put 25 for the X value.
[33:23] 25 for the X value.
[33:23] 25 for the X value. Now the bottle is more to the left and
[33:25] Now the bottle is more to the left and
[33:25] Now the bottle is more to the left and since the workflow groups were enabled,
[33:27] since the workflow groups were enabled,
[33:27] since the workflow groups were enabled, it goes through all the steps until the
[33:29] it goes through all the steps until the
[33:29] it goes through all the steps until the end. And we get a new result with the
[33:31] end. And we get a new result with the
[33:31] end. And we get a new result with the bottle on the left. Isn't that cool?
[33:34] bottle on the left. Isn't that cool?
[33:34] bottle on the left. Isn't that cool? Let me turn off all these groups really
[33:36] Let me turn off all these groups really
[33:36] Let me turn off all these groups really quickly.
[33:38] quickly.
[33:38] quickly. And now let's say I open a different
[33:40] And now let's say I open a different
[33:40] And now let's say I open a different item, like this vase of flowers. I
[33:43] item, like this vase of flowers. I
[33:43] item, like this vase of flowers. I adjust the settings to where I want it
[33:44] adjust the settings to where I want it
[33:44] adjust the settings to where I want it to be.
[33:46] to be.
[33:46] to be. It is too big, so let's make it smaller.
[33:49] It is too big, so let's make it smaller.
[33:49] It is too big, so let's make it smaller. Maybe it is too small. Let's adjust it.
[33:52] Maybe it is too small. Let's adjust it.
[33:52] Maybe it is too small. Let's adjust it. Okay, that will work. Maybe I need a
[33:54] Okay, that will work. Maybe I need a
[33:54] Okay, that will work. Maybe I need a banner and I need that empty space on
[33:57] banner and I need that empty space on
[33:57] banner and I need that empty space on the left. Then I enable this workflow
[34:00] the left. Then I enable this workflow
[34:00] the left. Then I enable this workflow and I adjust the prompt to say, "Add
[34:02] and I adjust the prompt to say, "Add
[34:02] and I adjust the prompt to say, "Add shadows to the ground for the vase of
[34:04] shadows to the ground for the vase of
[34:04] shadows to the ground for the vase of flowers." And then I run the workflow.
[34:07] flowers." And then I run the workflow.
[34:07] flowers." And then I run the workflow. And I get this image.
[34:09] And I get this image.
[34:09] And I get this image. It blends nicely, but maybe the shadow
[34:11] It blends nicely, but maybe the shadow
[34:11] It blends nicely, but maybe the shadow is too hard. Let's say, "Add soft
[34:14] is too hard. Let's say, "Add soft
[34:14] is too hard. Let's say, "Add soft shadows in the prompt." And now when I
[34:16] shadows in the prompt." And now when I
[34:16] shadows in the prompt." And now when I run it again, the shadow changes from
[34:19] run it again, the shadow changes from
[34:19] run it again, the shadow changes from hard to soft. Then I can go and enable
[34:21] hard to soft. Then I can go and enable
[34:21] hard to soft. Then I can go and enable the next workflow and let's adjust the
[34:24] the next workflow and let's adjust the
[34:24] the next workflow and let's adjust the prompt to make the flowers blue and run
[34:26] prompt to make the flowers blue and run
[34:26] prompt to make the flowers blue and run the workflow. And the result is the vase
[34:29] the workflow. And the result is the vase
[34:29] the workflow. And the result is the vase with blue flowers.
[34:30] with blue flowers.
[34:30] with blue flowers. Then I can enable the last step and I
[34:33] Then I can enable the last step and I
[34:33] Then I can enable the last step and I can add all kinds of nodes like cropping
[34:35] can add all kinds of nodes like cropping
[34:35] can add all kinds of nodes like cropping or upscaling or adding filters and so
[34:37] or upscaling or adding filters and so
[34:37] or upscaling or adding filters and so on. So, now this is the result.
[34:40] on. So, now this is the result.
[34:40] on. So, now this is the result. Hope I gave you some ideas for
[34:41] Hope I gave you some ideas for
[34:41] Hope I gave you some ideas for workflows.
[34:43] workflows.
[34:43] workflows. That is all for today. Thanks for
[34:45] That is all for today. Thanks for
[34:45] That is all for today. Thanks for watching.
[34:46] watching.
[34:46] watching. If you found something useful, leave a
[34:48] If you found something useful, leave a
[34:48] If you found something useful, leave a like and a comment to help with the
[34:50] like and a comment to help with the
[34:50] like and a comment to help with the YouTube algorithm.
[34:51] YouTube algorithm.
[34:51] YouTube algorithm. Thank you, legends and everyone who
[34:53] Thank you, legends and everyone who
[34:53] Thank you, legends and everyone who subscribed to the membership. Have a
[34:55] subscribed to the membership. Have a
[34:55] subscribed to the membership. Have a great day.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-_dftc262` — delete when done._
