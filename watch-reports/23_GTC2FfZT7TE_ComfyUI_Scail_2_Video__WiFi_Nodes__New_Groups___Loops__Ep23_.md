[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-obnczdgc
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=GTC2FfZT7TE
- **Title:** ComfyUI Scail 2 Video: WiFi Nodes, New Groups & Loops (Ep23)
- **Uploader:** pixaroma
- **Duration:** 27:53 (1673.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1512 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Welcome back to another ComfyUI episode.
[00:02] Welcome back to another ComfyUI episode.
[00:02] Welcome back to another ComfyUI episode. Today, we're checking out Scale Two, a
[00:04] Today, we're checking out Scale Two, a
[00:04] Today, we're checking out Scale Two, a new video model that can take [music]
[00:06] new video model that can take [music]
[00:06] new video model that can take [music] the motion from one video and apply it
[00:08] the motion from one video and apply it
[00:08] the motion from one video and apply it to a character image. We'll also look at
[00:10] to a character image. We'll also look at
[00:10] to a character image. We'll also look at some useful new nodes for looping,
[00:12] some useful new nodes for looping,
[00:12] some useful new nodes for looping, cleaner groups, and better colors. But
[00:15] cleaner groups, and better colors. But
[00:15] cleaner groups, and better colors. But first, we need to update some things, or
[00:18] first, we need to update some things, or
[00:18] first, we need to update some things, or it will not work. If you have Easy
[00:20] it will not work. If you have Easy
[00:20] it will not work. If you have Easy Installer, you just use this bat file to
[00:22] Installer, you just use this bat file to
[00:22] Installer, you just use this bat file to update it, and you will get the latest
[00:24] update it, and you will get the latest
[00:24] update it, and you will get the latest version of Easy Installer, plus the
[00:27] version of Easy Installer, plus the
[00:27] version of Easy Installer, plus the latest version of Pixel Roma nodes.
[00:29] latest version of Pixel Roma nodes.
[00:29] latest version of Pixel Roma nodes. When you get the message press any key
[00:31] When you get the message press any key
[00:31] When you get the message press any key to exit, you know it is done, and you
[00:34] to exit, you know it is done, and you
[00:34] to exit, you know it is done, and you can press enter or any key to close it.
[00:37] can press enter or any key to close it.
[00:37] can press enter or any key to close it. Then, we need to update ComfyUI so it
[00:39] Then, we need to update ComfyUI so it
[00:39] Then, we need to update ComfyUI so it recognizes the new models. So, use this
[00:42] recognizes the new models. So, use this
[00:42] recognizes the new models. So, use this update ComfyUI bat file, and it should
[00:44] update ComfyUI bat file, and it should
[00:44] update ComfyUI bat file, and it should update ComfyUI for you. When it is done,
[00:47] update ComfyUI for you. When it is done,
[00:47] update ComfyUI for you. When it is done, you can close the window. And now,
[00:50] you can close the window. And now,
[00:50] you can close the window. And now, another optional step that might not
[00:51] another optional step that might not
[00:51] another optional step that might not work on all computers is to get Sage
[00:53] work on all computers is to get Sage
[00:54] work on all computers is to get Sage Attention, since we also have an update
[00:56] Attention, since we also have an update
[00:56] Attention, since we also have an update for that. This will speed up our video
[00:58] for that. This will speed up our video
[00:58] for that. This will speed up our video generation. So, in the add-ons folder,
[01:01] generation. So, in the add-ons folder,
[01:01] generation. So, in the add-ons folder, look for Sage Attention, and then run
[01:03] look for Sage Attention, and then run
[01:03] look for Sage Attention, and then run the bat file.
[01:05] the bat file.
[01:05] the bat file. If everything is green, and it says all
[01:07] If everything is green, and it says all
[01:07] If everything is green, and it says all versions are supported, then it should
[01:09] versions are supported, then it should
[01:09] versions are supported, then it should work okay.
[01:10] work okay.
[01:10] work okay. If you get things in red, it might not
[01:13] If you get things in red, it might not
[01:13] If you get things in red, it might not work on your computer. These bat files
[01:15] work on your computer. These bat files
[01:15] work on your computer. These bat files are for Windows and Nvidia video cards.
[01:18] are for Windows and Nvidia video cards.
[01:18] are for Windows and Nvidia video cards. Once Sage Attention is installed, you
[01:20] Once Sage Attention is installed, you
[01:20] Once Sage Attention is installed, you can close the window. Then, in the
[01:23] can close the window. Then, in the
[01:23] can close the window. Then, in the ComfyUI Easy Install folder, we have
[01:25] ComfyUI Easy Install folder, we have
[01:25] ComfyUI Easy Install folder, we have some new bat files that let you start
[01:27] some new bat files that let you start
[01:27] some new bat files that let you start ComfyUI with Sage Attention.
[01:30] ComfyUI with Sage Attention.
[01:30] ComfyUI with Sage Attention. So, you can use those, or on your
[01:31] So, you can use those, or on your
[01:31] So, you can use those, or on your desktop, in the Easy Installer launcher,
[01:34] desktop, in the Easy Installer launcher,
[01:34] desktop, in the Easy Installer launcher, you have Sage Attention for both desktop
[01:37] you have Sage Attention for both desktop
[01:37] you have Sage Attention for both desktop and browser. So, you can use any of
[01:39] and browser. So, you can use any of
[01:39] and browser. So, you can use any of those.
[01:40] those.
[01:40] those. Once ComfyUI is open, the easiest way to
[01:43] Once ComfyUI is open, the easiest way to
[01:43] Once ComfyUI is open, the easiest way to check is to double-click on the canvas,
[01:45] check is to double-click on the canvas,
[01:45] check is to double-click on the canvas, search for the version check Pixel Roma
[01:47] search for the version check Pixel Roma
[01:47] search for the version check Pixel Roma node, and it will show you what version
[01:50] node, and it will show you what version
[01:50] node, and it will show you what version of ComfyUI you have. It should be a
[01:52] of ComfyUI you have. It should be a
[01:52] of ComfyUI you have. It should be a newer version than this, because older
[01:54] newer version than this, because older
[01:54] newer version than this, because older versions might not work. What front end
[01:57] versions might not work. What front end
[01:57] versions might not work. What front end you have is also important. If you use
[01:59] you have is also important. If you use
[01:59] you have is also important. If you use that comfy UI bat file to update it, it
[02:01] that comfy UI bat file to update it, it
[02:01] that comfy UI bat file to update it, it should also update the front end. Many
[02:03] should also update the front end. Many
[02:03] should also update the front end. Many nodes used in today's video are relying
[02:05] nodes used in today's video are relying
[02:05] nodes used in today's video are relying on the front end.
[02:07] on the front end.
[02:07] on the front end. I tested on this version. Then, for
[02:09] I tested on this version. Then, for
[02:09] I tested on this version. Then, for Pixel Roma nodes, it should be version
[02:11] Pixel Roma nodes, it should be version
[02:11] Pixel Roma nodes, it should be version 1.4 or newer. And speaking of front end,
[02:15] 1.4 or newer. And speaking of front end,
[02:15] 1.4 or newer. And speaking of front end, if your version is older than this
[02:17] if your version is older than this
[02:17] if your version is older than this version, it will probably not work for
[02:19] version, it will probably not work for
[02:19] version, it will probably not work for you.
[02:20] you.
[02:20] you. And speaking of updates, the main hub
[02:22] And speaking of updates, the main hub
[02:22] And speaking of updates, the main hub now to access everything is the
[02:24] now to access everything is the
[02:24] now to access everything is the pixelroma.com website. You have links to
[02:27] pixelroma.com website. You have links to
[02:27] pixelroma.com website. You have links to both of my YouTube channels. It seems
[02:29] both of my YouTube channels. It seems
[02:29] both of my YouTube channels. It seems some people did not know I have a second
[02:31] some people did not know I have a second
[02:31] some people did not know I have a second channel for AI.
[02:33] channel for AI.
[02:33] channel for AI. This is the playlist with all episodes
[02:35] This is the playlist with all episodes
[02:35] This is the playlist with all episodes from this series. Here are all the
[02:37] from this series. Here are all the
[02:37] from this series. Here are all the workflows from this series.
[02:39] workflows from this series.
[02:39] workflows from this series. And I added a help button for essential
[02:41] And I added a help button for essential
[02:41] And I added a help button for essential things that people keep asking, plus a
[02:43] things that people keep asking, plus a
[02:43] things that people keep asking, plus a few more buttons for the shop and
[02:45] few more buttons for the shop and
[02:45] few more buttons for the shop and donations.
[02:46] donations.
[02:46] donations. And speaking of help, you can also find
[02:48] And speaking of help, you can also find
[02:48] And speaking of help, you can also find it if you go to the pixelroma workflows
[02:50] it if you go to the pixelroma workflows
[02:50] it if you go to the pixelroma workflows page. And if you look on top, you have
[02:52] page. And if you look on top, you have
[02:52] page. And if you look on top, you have this help button.
[02:54] this help button.
[02:54] this help button. So, for the workflows, many people do
[02:56] So, for the workflows, many people do
[02:56] So, for the workflows, many people do not know that they can download the
[02:58] not know that they can download the
[02:58] not know that they can download the workflows and place them in a certain
[02:59] workflows and place them in a certain
[02:59] workflows and place them in a certain workflow folder, so they have them
[03:01] workflow folder, so they have them
[03:01] workflow folder, so they have them organized in comfy UI.
[03:03] organized in comfy UI.
[03:03] organized in comfy UI. It also supports subfolders, so you can
[03:05] It also supports subfolders, so you can
[03:06] It also supports subfolders, so you can have everything nicely organized. For
[03:08] have everything nicely organized. For
[03:08] have everything nicely organized. For the Pixel Roma nodes, if you have easy
[03:10] the Pixel Roma nodes, if you have easy
[03:10] the Pixel Roma nodes, if you have easy installer, it is easy to keep them
[03:13] installer, it is easy to keep them
[03:13] installer, it is easy to keep them updated.
[03:14] updated.
[03:14] updated. When you update easy installer, you also
[03:16] When you update easy installer, you also
[03:16] When you update easy installer, you also get the nodes.
[03:18] get the nodes.
[03:18] get the nodes. If you do not have easy installer, you
[03:20] If you do not have easy installer, you
[03:20] If you do not have easy installer, you can try manager. But, if your manager or
[03:22] can try manager. But, if your manager or
[03:22] can try manager. But, if your manager or manager cache is not updated, it might
[03:24] manager cache is not updated, it might
[03:24] manager cache is not updated, it might not work. But, you can always use get
[03:27] not work. But, you can always use get
[03:27] not work. But, you can always use get clone to clone the nodes into your
[03:28] clone to clone the nodes into your
[03:28] clone to clone the nodes into your custom nodes folder.
[03:30] custom nodes folder.
[03:30] custom nodes folder. So, from all the methods, one should
[03:32] So, from all the methods, one should
[03:32] So, from all the methods, one should always work. One thing that people keep
[03:35] always work. One thing that people keep
[03:35] always work. One thing that people keep forgetting is the browser cache. My
[03:37] forgetting is the browser cache. My
[03:37] forgetting is the browser cache. My nodes use JavaScript, and even if you
[03:40] nodes use JavaScript, and even if you
[03:40] nodes use JavaScript, and even if you update the node, people forget to clear
[03:42] update the node, people forget to clear
[03:42] update the node, people forget to clear the cache using control shift plus R a
[03:44] the cache using control shift plus R a
[03:45] the cache using control shift plus R a few times. Then, for bugs, we have a
[03:48] few times. Then, for bugs, we have a
[03:48] few times. Then, for bugs, we have a Pixel Roma nodes channel on Discord for
[03:50] Pixel Roma nodes channel on Discord for
[03:50] Pixel Roma nodes channel on Discord for any problems with the nodes, plus many
[03:52] any problems with the nodes, plus many
[03:52] any problems with the nodes, plus many other channels for comfy UI and other
[03:54] other channels for comfy UI and other
[03:54] other channels for comfy UI and other stuff.
[03:56] stuff.
[03:56] stuff. So, if you downloaded today's episode
[03:58] So, if you downloaded today's episode
[03:58] So, if you downloaded today's episode and place the folder with the workflows
[03:59] and place the folder with the workflows
[04:00] and place the folder with the workflows in the folder I showed in help, it
[04:01] in the folder I showed in help, it
[04:01] in the folder I showed in help, it should appear here nicely organized.
[04:04] should appear here nicely organized.
[04:04] should appear here nicely organized. And for today, we have the scale two
[04:06] And for today, we have the scale two
[04:06] And for today, we have the scale two workflows and a few new nodes to test.
[04:09] workflows and a few new nodes to test.
[04:09] workflows and a few new nodes to test. So, if we start with the scale two
[04:11] So, if we start with the scale two
[04:11] So, if we start with the scale two workflow, you can see it is huge and it
[04:14] workflow, you can see it is huge and it
[04:14] workflow, you can see it is huge and it might not make too much sense because it
[04:16] might not make too much sense because it
[04:16] might not make too much sense because it is a really complex workflow.
[04:18] is a really complex workflow.
[04:18] is a really complex workflow. But, I tried to organize first the parts
[04:20] But, I tried to organize first the parts
[04:20] But, I tried to organize first the parts you need to set and the rest is just the
[04:23] you need to set and the rest is just the
[04:23] you need to set and the rest is just the things it needs to generate the video.
[04:25] things it needs to generate the video.
[04:25] things it needs to generate the video. So, do not expect to understand
[04:26] So, do not expect to understand
[04:26] So, do not expect to understand everything that is happening.
[04:28] everything that is happening.
[04:28] everything that is happening. I have an idea of what is going on, but
[04:30] I have an idea of what is going on, but
[04:30] I have an idea of what is going on, but I myself do not understand all the nodes
[04:32] I myself do not understand all the nodes
[04:32] I myself do not understand all the nodes completely. And I tried to reduce the
[04:35] completely. And I tried to reduce the
[04:35] completely. And I tried to reduce the number of custom nodes needed to two,
[04:37] number of custom nodes needed to two,
[04:37] number of custom nodes needed to two, Pixerama nodes and KJ nodes, to avoid
[04:40] Pixerama nodes and KJ nodes, to avoid
[04:40] Pixerama nodes and KJ nodes, to avoid too many conflicts and problems with
[04:42] too many conflicts and problems with
[04:42] too many conflicts and problems with nodes. And speaking of the new nodes and
[04:45] nodes. And speaking of the new nodes and
[04:45] nodes. And speaking of the new nodes and how useful they can be, I made a compact
[04:47] how useful they can be, I made a compact
[04:47] how useful they can be, I made a compact version of the scale workflow.
[04:50] version of the scale workflow.
[04:50] version of the scale workflow. And you can see it has only the
[04:51] And you can see it has only the
[04:51] And you can see it has only the essential settings and previews.
[04:54] essential settings and previews.
[04:54] essential settings and previews. So, once you have the models, it is easy
[04:56] So, once you have the models, it is easy
[04:56] So, once you have the models, it is easy to generate and see the results.
[04:59] to generate and see the results.
[04:59] to generate and see the results. But, let me start simple first, so the
[05:01] But, let me start simple first, so the
[05:01] But, let me start simple first, so the big workflow makes more sense when we
[05:03] big workflow makes more sense when we
[05:03] big workflow makes more sense when we get there. So, let me make a new
[05:04] get there. So, let me make a new
[05:05] get there. So, let me make a new workflow and I will add a load image
[05:08] workflow and I will add a load image
[05:08] workflow and I will add a load image node.
[05:09] node.
[05:09] node. Then, I will show you some Wi-Fi nodes
[05:10] Then, I will show you some Wi-Fi nodes
[05:11] Then, I will show you some Wi-Fi nodes that you probably saw in other custom
[05:12] that you probably saw in other custom
[05:12] that you probably saw in other custom node packs. They are called set and get
[05:15] node packs. They are called set and get
[05:15] node packs. They are called set and get Pixerama nodes.
[05:17] Pixerama nodes.
[05:17] Pixerama nodes. So, I usually search for set pixa and I
[05:20] So, I usually search for set pixa and I
[05:20] So, I usually search for set pixa and I have this node here. What this node does
[05:22] have this node here. What this node does
[05:22] have this node here. What this node does is let you connect anything to it and it
[05:25] is let you connect anything to it and it
[05:25] is let you connect anything to it and it transmits that info like Wi-Fi without
[05:27] transmits that info like Wi-Fi without
[05:27] transmits that info like Wi-Fi without the links.
[05:28] the links.
[05:29] the links. Then, you need to give it a name, so you
[05:30] Then, you need to give it a name, so you
[05:30] Then, you need to give it a name, so you can recover that signal in another part
[05:32] can recover that signal in another part
[05:32] can recover that signal in another part of the workflow.
[05:33] of the workflow.
[05:33] of the workflow. So, let's say this is a reference image.
[05:36] So, let's say this is a reference image.
[05:36] So, let's say this is a reference image. Then, anywhere in the workflow, you can
[05:39] Then, anywhere in the workflow, you can
[05:39] Then, anywhere in the workflow, you can add a get Pixerama node and this node
[05:41] add a get Pixerama node and this node
[05:41] add a get Pixerama node and this node lets us intercept that signal. So, if I
[05:44] lets us intercept that signal. So, if I
[05:44] lets us intercept that signal. So, if I click on name, you can see a drop down
[05:46] click on name, you can see a drop down
[05:46] click on name, you can see a drop down that shows all the signals in the
[05:47] that shows all the signals in the
[05:48] that shows all the signals in the workflow, and I can see that reference
[05:50] workflow, and I can see that reference
[05:50] workflow, and I can see that reference image there.
[05:51] image there.
[05:51] image there. Let's say I add another set node for the
[05:53] Let's say I add another set node for the
[05:53] Let's say I add another set node for the mask,
[05:55] mask,
[05:55] mask, and I give it a different name, like my
[05:58] and I give it a different name, like my
[05:58] and I give it a different name, like my mask, and I can change its color to see
[06:00] mask, and I can change its color to see
[06:00] mask, and I can change its color to see better that it is a different one.
[06:03] better that it is a different one.
[06:03] better that it is a different one. Now, if I go to the get node, I can see
[06:05] Now, if I go to the get node, I can see
[06:06] Now, if I go to the get node, I can see both of those signals there and the
[06:08] both of those signals there and the
[06:08] both of those signals there and the color option, so I can decide which one
[06:11] color option, so I can decide which one
[06:11] color option, so I can decide which one to connect to.
[06:12] to connect to.
[06:12] to connect to. So, let's say I connect to my mask.
[06:15] So, let's say I connect to my mask.
[06:15] So, let's say I connect to my mask. You can see the color picks up the same
[06:17] You can see the color picks up the same
[06:17] You can see the color picks up the same color as the set node, and if I select
[06:19] color as the set node, and if I select
[06:19] color as the set node, and if I select reference image, it gets the same color
[06:22] reference image, it gets the same color
[06:22] reference image, it gets the same color as the set node for my reference image.
[06:24] as the set node for my reference image.
[06:24] as the set node for my reference image. So, if you decide to change the color of
[06:26] So, if you decide to change the color of
[06:26] So, if you decide to change the color of the set node to brown, maybe, the get
[06:29] the set node to brown, maybe, the get
[06:29] the set node to brown, maybe, the get node will also automatically change
[06:31] node will also automatically change
[06:31] node will also automatically change color. Pretty cool, right? And then from
[06:34] color. Pretty cool, right? And then from
[06:34] color. Pretty cool, right? And then from that get image node, we can connect to
[06:36] that get image node, we can connect to
[06:36] that get image node, we can connect to the workflow where we need it. So, let's
[06:38] the workflow where we need it. So, let's
[06:38] the workflow where we need it. So, let's say I add a preview image node here, and
[06:40] say I add a preview image node here, and
[06:41] say I add a preview image node here, and now when I run the workflow, it can run
[06:42] now when I run the workflow, it can run
[06:43] now when I run the workflow, it can run through that Wi-Fi connection.
[06:44] through that Wi-Fi connection.
[06:45] through that Wi-Fi connection. So, that is really useful on big
[06:46] So, that is really useful on big
[06:46] So, that is really useful on big workflows, and we can make groups that
[06:48] workflows, and we can make groups that
[06:48] workflows, and we can make groups that are separate with fewer links that mess
[06:50] are separate with fewer links that mess
[06:50] are separate with fewer links that mess up the interface. And once you set up
[06:53] up the interface. And once you set up
[06:53] up the interface. And once you set up what you need, you can collapse them,
[06:55] what you need, you can collapse them,
[06:55] what you need, you can collapse them, and they do not take much space. So,
[06:57] and they do not take much space. So,
[06:57] and they do not take much space. So, they are like little antennas that send
[06:59] they are like little antennas that send
[06:59] they are like little antennas that send and get information.
[07:01] and get information.
[07:01] and get information. Once you set up a node, the easiest
[07:03] Once you set up a node, the easiest
[07:03] Once you set up a node, the easiest method to get the pair is probably to
[07:05] method to get the pair is probably to
[07:05] method to get the pair is probably to right-click and select add paired get
[07:07] right-click and select add paired get
[07:08] right-click and select add paired get pixel aroma,
[07:09] pixel aroma,
[07:09] pixel aroma, and you get the node with the colors and
[07:10] and you get the node with the colors and
[07:11] and you get the node with the colors and the name already set up. So, let me
[07:13] the name already set up. So, let me
[07:13] the name already set up. So, let me delete these two nodes, and now you can
[07:15] delete these two nodes, and now you can
[07:15] delete these two nodes, and now you can see I can just select and add the pair.
[07:18] see I can just select and add the pair.
[07:18] see I can just select and add the pair. And I can copy and paste that pair where
[07:20] And I can copy and paste that pair where
[07:20] And I can copy and paste that pair where I need it in the workflow.
[07:22] I need it in the workflow.
[07:23] I need it in the workflow. So, it can be models, prompts, images,
[07:25] So, it can be models, prompts, images,
[07:25] So, it can be models, prompts, images, or any info you need multiple times, or
[07:28] or any info you need multiple times, or
[07:28] or any info you need multiple times, or that you do not want to have as a long
[07:30] that you do not want to have as a long
[07:30] that you do not want to have as a long link. Maybe it is at the other end of
[07:32] link. Maybe it is at the other end of
[07:32] link. Maybe it is at the other end of the workflow or something, and you do
[07:34] the workflow or something, and you do
[07:34] the workflow or something, and you do not want a bunch of long links.
[07:37] not want a bunch of long links.
[07:37] not want a bunch of long links. Another option from the set node is to
[07:38] Another option from the set node is to
[07:38] Another option from the set node is to select all the get links for that set
[07:40] select all the get links for that set
[07:40] select all the get links for that set node. Like in this case, it selected all
[07:43] node. Like in this case, it selected all
[07:43] node. Like in this case, it selected all three get nodes.
[07:45] three get nodes.
[07:45] three get nodes. And if I am on a get node, I can
[07:47] And if I am on a get node, I can
[07:47] And if I am on a get node, I can right-click and then use jump to set
[07:49] right-click and then use jump to set
[07:49] right-click and then use jump to set node to find that pair.
[07:50] node to find that pair.
[07:51] node to find that pair. So, using the same principle, I
[07:52] So, using the same principle, I
[07:52] So, using the same principle, I implemented in the scale workflow what I
[07:54] implemented in the scale workflow what I
[07:54] implemented in the scale workflow what I learned. And now you can see I set a set
[07:57] learned. And now you can see I set a set
[07:57] learned. And now you can see I set a set node for each model. So, the info goes
[07:59] node for each model. So, the info goes
[07:59] node for each model. So, the info goes wirelessly, and no links go outside the
[08:02] wirelessly, and no links go outside the
[08:02] wirelessly, and no links go outside the group visually.
[08:03] group visually.
[08:03] group visually. And I can always make a pair for this
[08:05] And I can always make a pair for this
[08:05] And I can always make a pair for this set node, or I can select the other get
[08:07] set node, or I can select the other get
[08:08] set node, or I can select the other get nodes. So, let's say I select this get
[08:10] nodes. So, let's say I select this get
[08:10] nodes. So, let's say I select this get node, and then I want to jump to the set
[08:12] node, and then I want to jump to the set
[08:12] node, and then I want to jump to the set node.
[08:13] node.
[08:13] node. You can see I got here, and I can see
[08:16] You can see I got here, and I can see
[08:16] You can see I got here, and I can see what is connected to it. And that is
[08:18] what is connected to it. And that is
[08:18] what is connected to it. And that is pretty much how it works. Once you use
[08:20] pretty much how it works. Once you use
[08:20] pretty much how it works. Once you use it a few times, you get used to it. And
[08:22] it a few times, you get used to it. And
[08:22] it a few times, you get used to it. And you can also connect it directly to a
[08:24] you can also connect it directly to a
[08:24] you can also connect it directly to a node if it is close, so you do not need
[08:26] node if it is close, so you do not need
[08:26] node if it is close, so you do not need to use a get node here.
[08:28] to use a get node here.
[08:28] to use a get node here. Only use the get node if you need that
[08:30] Only use the get node if you need that
[08:30] Only use the get node if you need that signal in another place.
[08:32] signal in another place.
[08:32] signal in another place. And we have a few more new nodes I used
[08:34] And we have a few more new nodes I used
[08:34] And we have a few more new nodes I used in the scale workflow. So, let me show a
[08:37] in the scale workflow. So, let me show a
[08:37] in the scale workflow. So, let me show a new group node I made, since I wanted
[08:39] new group node I made, since I wanted
[08:39] new group node I made, since I wanted more control over colors and what it
[08:41] more control over colors and what it
[08:41] more control over colors and what it does. So, let me compare a ComfyUI group
[08:44] does. So, let me compare a ComfyUI group
[08:44] does. So, let me compare a ComfyUI group with a PixAI Aroma group. I tried to
[08:46] with a PixAI Aroma group. I tried to
[08:46] with a PixAI Aroma group. I tried to make it similar in look, but with a few
[08:48] make it similar in look, but with a few
[08:48] make it similar in look, but with a few extra features.
[08:50] extra features.
[08:50] extra features. ComfyUI groups had only one color for
[08:52] ComfyUI groups had only one color for
[08:52] ComfyUI groups had only one color for the title and body, and I wanted to keep
[08:54] the title and body, and I wanted to keep
[08:54] the title and body, and I wanted to keep them separated. So, if we select a
[08:57] them separated. So, if we select a
[08:57] them separated. So, if we select a ComfyUI group, we can right-click on it,
[09:00] ComfyUI group, we can right-click on it,
[09:00] ComfyUI group, we can right-click on it, and now you can change the group color
[09:01] and now you can change the group color
[09:01] and now you can change the group color from here, or use the backslash shortcut
[09:04] from here, or use the backslash shortcut
[09:04] from here, or use the backslash shortcut key to open that quickly.
[09:06] key to open that quickly.
[09:06] key to open that quickly. My color node knows what type of group
[09:08] My color node knows what type of group
[09:08] My color node knows what type of group is opening, or if it is a node, and it
[09:11] is opening, or if it is a node, and it
[09:11] is opening, or if it is a node, and it adapts. So, we have this new interface
[09:13] adapts. So, we have this new interface
[09:13] adapts. So, we have this new interface now for coloring that I made, and we can
[09:16] now for coloring that I made, and we can
[09:16] now for coloring that I made, and we can see live how the group is changing
[09:18] see live how the group is changing
[09:18] see live how the group is changing color.
[09:19] color.
[09:19] color. But we are very limited on the group,
[09:21] But we are very limited on the group,
[09:21] But we are very limited on the group, and if the colors are too dark, the
[09:23] and if the colors are too dark, the
[09:23] and if the colors are too dark, the title is not visible anymore. So, only a
[09:26] title is not visible anymore. So, only a
[09:26] title is not visible anymore. So, only a few color options are actually working
[09:28] few color options are actually working
[09:28] few color options are actually working okay. Now, let me select a PixAI Aroma
[09:30] okay. Now, let me select a PixAI Aroma
[09:30] okay. Now, let me select a PixAI Aroma group, and if I right-click, you can see
[09:33] group, and if I right-click, you can see
[09:33] group, and if I right-click, you can see it says PixAI Aroma group color. Use the
[09:35] it says PixAI Aroma group color. Use the
[09:35] it says PixAI Aroma group color. Use the shortcut for faster
[09:38] shortcut for faster
[09:38] shortcut for faster It is the same backslash key.
[09:40] It is the same backslash key.
[09:40] It is the same backslash key. And now we have the color for the title
[09:42] And now we have the color for the title
[09:42] And now we have the color for the title and the text on it dynamically changes.
[09:45] and the text on it dynamically changes.
[09:45] and the text on it dynamically changes. So, it is visible no matter what color
[09:47] So, it is visible no matter what color
[09:47] So, it is visible no matter what color we use.
[09:48] we use.
[09:48] we use. And we can link the title color to the
[09:50] And we can link the title color to the
[09:50] And we can link the title color to the body color if we want them to be
[09:52] body color if we want them to be
[09:52] body color if we want them to be similar. So, you can see how the color
[09:54] similar. So, you can see how the color
[09:54] similar. So, you can see how the color changes and the title is still visible.
[09:57] changes and the title is still visible.
[09:57] changes and the title is still visible. Then you can switch to the body and if
[09:59] Then you can switch to the body and if
[09:59] Then you can switch to the body and if you change the color, the link is
[10:00] you change the color, the link is
[10:00] you change the color, the link is deactivated and you can use other colors
[10:03] deactivated and you can use other colors
[10:03] deactivated and you can use other colors for the body. So, you have full control
[10:05] for the body. So, you have full control
[10:05] for the body. So, you have full control over how the group looks.
[10:07] over how the group looks.
[10:07] over how the group looks. Then you have opacity for the title if
[10:09] Then you have opacity for the title if
[10:09] Then you have opacity for the title if you think the color is too strong,
[10:11] you think the color is too strong,
[10:11] you think the color is too strong, opacity for the body so you can see the
[10:12] opacity for the body so you can see the
[10:13] opacity for the body so you can see the nodes better, and the font size for the
[10:15] nodes better, and the font size for the
[10:15] nodes better, and the font size for the title of the group. And we have a few
[10:17] title of the group. And we have a few
[10:17] title of the group. And we have a few examples or ready-made swatches that
[10:20] examples or ready-made swatches that
[10:20] examples or ready-made swatches that have both colors saved.
[10:22] have both colors saved.
[10:22] have both colors saved. If you like a setting for a group, you
[10:24] If you like a setting for a group, you
[10:24] If you like a setting for a group, you can save it to favorites using this plus
[10:26] can save it to favorites using this plus
[10:26] can save it to favorites using this plus button and you can remove it with right
[10:28] button and you can remove it with right
[10:28] button and you can remove it with right click on that saved color.
[10:30] click on that saved color.
[10:30] click on that saved color. So, that covers the color part, but we
[10:32] So, that covers the color part, but we
[10:32] So, that covers the color part, but we also have a few more buttons here on the
[10:34] also have a few more buttons here on the
[10:34] also have a few more buttons here on the group. And you can change when they show
[10:36] group. And you can change when they show
[10:36] group. And you can change when they show from settings, then look for Pixel Aroma
[10:38] from settings, then look for Pixel Aroma
[10:38] from settings, then look for Pixel Aroma settings.
[10:39] settings.
[10:39] settings. One thing I wanted was to be able to
[10:41] One thing I wanted was to be able to
[10:41] One thing I wanted was to be able to fold or collapse a group. So, it makes
[10:43] fold or collapse a group. So, it makes
[10:43] fold or collapse a group. So, it makes it smaller and I do not see the nodes
[10:45] it smaller and I do not see the nodes
[10:45] it smaller and I do not see the nodes anymore. So, I get a cleaner workflow.
[10:48] anymore. So, I get a cleaner workflow.
[10:48] anymore. So, I get a cleaner workflow. Then I can expand it again to see it
[10:50] Then I can expand it again to see it
[10:50] Then I can expand it again to see it when I need it.
[10:51] when I need it.
[10:51] when I need it. For example, I can drag a link outside
[10:53] For example, I can drag a link outside
[10:53] For example, I can drag a link outside that group and maybe add a preview image
[10:56] that group and maybe add a preview image
[10:56] that group and maybe add a preview image node. I can run it and it is just an
[10:58] node. I can run it and it is just an
[10:58] node. I can run it and it is just an empty image right now.
[11:00] empty image right now.
[11:00] empty image right now. So, when I collapse it, I can see the
[11:02] So, when I collapse it, I can see the
[11:02] So, when I collapse it, I can see the link coming from that group to the
[11:04] link coming from that group to the
[11:04] link coming from that group to the preview image node.
[11:06] preview image node.
[11:06] preview image node. But what I usually want is to make it
[11:07] But what I usually want is to make it
[11:07] But what I usually want is to make it even cleaner.
[11:09] even cleaner.
[11:09] even cleaner. So, I right click on the collapsed group
[11:11] So, I right click on the collapsed group
[11:11] So, I right click on the collapsed group and I choose this option to hide nodes
[11:13] and I choose this option to hide nodes
[11:13] and I choose this option to hide nodes while folded.
[11:15] while folded.
[11:15] while folded. Now you can see the link is not visible
[11:17] Now you can see the link is not visible
[11:17] Now you can see the link is not visible when it is folded, but I can see it
[11:18] when it is folded, but I can see it
[11:18] when it is folded, but I can see it again when it is unfolded. So many
[11:21] again when it is unfolded. So many
[11:21] again when it is unfolded. So many times, I just make a group and put all
[11:23] times, I just make a group and put all
[11:23] times, I just make a group and put all the nodes I do not need inside it, then
[11:25] the nodes I do not need inside it, then
[11:25] the nodes I do not need inside it, then hide the links and the workflow gets
[11:28] hide the links and the workflow gets
[11:28] hide the links and the workflow gets instantly clean. It is like putting all
[11:30] instantly clean. It is like putting all
[11:30] instantly clean. It is like putting all the things in the closet and closing the
[11:32] the things in the closet and closing the
[11:32] the things in the closet and closing the door.
[11:33] door.
[11:33] door. We also have a button for muting all the
[11:35] We also have a button for muting all the
[11:35] We also have a button for muting all the nodes in the group and a button to run
[11:37] nodes in the group and a button to run
[11:37] nodes in the group and a button to run only the nodes in that group, but it
[11:39] only the nodes in that group, but it
[11:39] only the nodes in that group, but it needs an output node to work.
[11:41] needs an output node to work.
[11:41] needs an output node to work. So, I can put that preview image node
[11:43] So, I can put that preview image node
[11:43] So, I can put that preview image node inside the group, press run, and then it
[11:45] inside the group, press run, and then it
[11:45] inside the group, press run, and then it works. This is useful when you have
[11:47] works. This is useful when you have
[11:47] works. This is useful when you have multiple workflows in one and you only
[11:50] multiple workflows in one and you only
[11:50] multiple workflows in one and you only want to run one group. So, I can change
[11:53] want to run one group. So, I can change
[11:53] want to run one group. So, I can change the size maybe here and run it and only
[11:56] the size maybe here and run it and only
[11:56] the size maybe here and run it and only those nodes are running. It does not
[11:58] those nodes are running. It does not
[11:58] those nodes are running. It does not touch the other nodes.
[12:00] touch the other nodes.
[12:00] touch the other nodes. So, folding groups is one of my favorite
[12:02] So, folding groups is one of my favorite
[12:02] So, folding groups is one of my favorite features and this number in the corner
[12:04] features and this number in the corner
[12:04] features and this number in the corner shows how many nodes you have inside the
[12:06] shows how many nodes you have inside the
[12:06] shows how many nodes you have inside the group. In this case, three.
[12:08] group. In this case, three.
[12:08] group. In this case, three. And you can use the alt key and drag a
[12:10] And you can use the alt key and drag a
[12:10] And you can use the alt key and drag a copy of the group easily. If you want to
[12:13] copy of the group easily. If you want to
[12:13] copy of the group easily. If you want to select both groups and nodes, it will
[12:15] select both groups and nodes, it will
[12:15] select both groups and nodes, it will only work for the group if the selection
[12:17] only work for the group if the selection
[12:17] only work for the group if the selection covers the entire group, not only part
[12:19] covers the entire group, not only part
[12:19] covers the entire group, not only part of it. So, you can easily change the
[12:21] of it. So, you can easily change the
[12:21] of it. So, you can easily change the color of a group. You can also select
[12:24] color of a group. You can also select
[12:24] color of a group. You can also select the group and the nodes you want to
[12:25] the group and the nodes you want to
[12:25] the group and the nodes you want to color, use right click, and select
[12:28] color, use right click, and select
[12:28] color, use right click, and select color, or use the backslash shortcut.
[12:31] color, or use the backslash shortcut.
[12:31] color, or use the backslash shortcut. Now, when I change the color, it will
[12:32] Now, when I change the color, it will
[12:32] Now, when I change the color, it will change the group and node color. So, it
[12:35] change the group and node color. So, it
[12:35] change the group and node color. So, it is quite useful to make nodes and groups
[12:37] is quite useful to make nodes and groups
[12:37] is quite useful to make nodes and groups use the same color. So, it was a busy
[12:40] use the same color. So, it was a busy
[12:40] use the same color. So, it was a busy week with a lot of hours working with
[12:42] week with a lot of hours working with
[12:42] week with a lot of hours working with Claude to do all these nodes. And in the
[12:45] Claude to do all these nodes. And in the
[12:45] Claude to do all these nodes. And in the right-click menu, you also have help, so
[12:48] right-click menu, you also have help, so
[12:48] right-click menu, you also have help, so you can learn more about the Pix2Pix
[12:49] you can learn more about the Pix2Pix
[12:49] you can learn more about the Pix2Pix group. This should make using my nodes
[12:52] group. This should make using my nodes
[12:52] group. This should make using my nodes easy.
[12:53] easy.
[12:53] easy. So, let me show you why the compact
[12:55] So, let me show you why the compact
[12:55] So, let me show you why the compact version of the scale workflow looks so
[12:57] version of the scale workflow looks so
[12:57] version of the scale workflow looks so clean.
[12:58] clean.
[12:58] clean. That is because I made a Pix2Pix group
[13:01] That is because I made a Pix2Pix group
[13:01] That is because I made a Pix2Pix group and named it extra nodes. Then I put all
[13:04] and named it extra nodes. Then I put all
[13:04] and named it extra nodes. Then I put all the nodes there and hid the links for
[13:06] the nodes there and hid the links for
[13:06] the nodes there and hid the links for that group when it is collapsed.
[13:08] that group when it is collapsed.
[13:08] that group when it is collapsed. So, now if I go and unfold that group,
[13:11] So, now if I go and unfold that group,
[13:11] So, now if I go and unfold that group, we can see all the messy nodes and links
[13:13] we can see all the messy nodes and links
[13:13] we can see all the messy nodes and links there.
[13:14] there.
[13:14] there. You can see it is quite big with all the
[13:17] You can see it is quite big with all the
[13:17] You can see it is quite big with all the links pointing back to the models and
[13:19] links pointing back to the models and
[13:19] links pointing back to the models and settings we have.
[13:20] settings we have.
[13:20] settings we have. But when I fold it, now it is back to
[13:22] But when I fold it, now it is back to
[13:22] But when I fold it, now it is back to looking nice and clean and it hides the
[13:25] looking nice and clean and it hides the
[13:25] looking nice and clean and it hides the links.
[13:26] links.
[13:26] links. So, it is not a subgraph. It is just an
[13:29] So, it is not a subgraph. It is just an
[13:29] So, it is not a subgraph. It is just an easy way to hide things under the
[13:30] easy way to hide things under the
[13:30] easy way to hide things under the carpet, sort of. And we are almost there
[13:33] carpet, sort of. And we are almost there
[13:33] carpet, sort of. And we are almost there with scale, but it has a few more nodes
[13:35] with scale, but it has a few more nodes
[13:35] with scale, but it has a few more nodes that we use inside it, and you might
[13:37] that we use inside it, and you might
[13:37] that we use inside it, and you might want to know what they do before we test
[13:39] want to know what they do before we test
[13:39] want to know what they do before we test it. Let's see how we can combine
[13:41] it. Let's see how we can combine
[13:41] it. Let's see how we can combine information into a batch, so we can use
[13:43] information into a batch, so we can use
[13:43] information into a batch, so we can use it in loops and other things.
[13:46] it in loops and other things.
[13:46] it in loops and other things. So, I will start with something simple,
[13:48] So, I will start with something simple,
[13:48] So, I will start with something simple, like an empty image.
[13:49] like an empty image.
[13:49] like an empty image. I have these two empty images that have
[13:51] I have these two empty images that have
[13:52] I have these two empty images that have the colors orange and blue, and I want
[13:54] the colors orange and blue, and I want
[13:54] the colors orange and blue, and I want to combine them into a batch.
[13:56] to combine them into a batch.
[13:56] to combine them into a batch. For that, I use this Combine Pix Aroma
[13:58] For that, I use this Combine Pix Aroma
[13:58] For that, I use this Combine Pix Aroma node. When I run the workflow, the
[14:01] node. When I run the workflow, the
[14:01] node. When I run the workflow, the result is both of those images running
[14:03] result is both of those images running
[14:03] result is both of those images running together as a batch, instead of each one
[14:05] together as a batch, instead of each one
[14:05] together as a batch, instead of each one separately, one by one.
[14:07] separately, one by one.
[14:08] separately, one by one. So, I can delete those and show you with
[14:10] So, I can delete those and show you with
[14:10] So, I can delete those and show you with a Load Image node.
[14:12] a Load Image node.
[14:12] a Load Image node. I will add two different images, and
[14:14] I will add two different images, and
[14:14] I will add two different images, and when I run it, you can see it combined
[14:16] when I run it, you can see it combined
[14:16] when I run it, you can see it combined both images.
[14:18] both images.
[14:18] both images. But one important thing to know is that
[14:20] But one important thing to know is that
[14:20] But one important thing to know is that the first image decides the format for
[14:22] the first image decides the format for
[14:22] the first image decides the format for the second image that is combined.
[14:24] the second image that is combined.
[14:24] the second image that is combined. In this case, the ballerina was portrait
[14:27] In this case, the ballerina was portrait
[14:27] In this case, the ballerina was portrait ratio, but now it is square because the
[14:29] ratio, but now it is square because the
[14:29] ratio, but now it is square because the first one was square. So, it kind of
[14:31] first one was square. So, it kind of
[14:31] first one was square. So, it kind of decides how it goes.
[14:33] decides how it goes.
[14:33] decides how it goes. If I reverse it and put the ballerina
[14:35] If I reverse it and put the ballerina
[14:35] If I reverse it and put the ballerina first in the Combine node, now when I
[14:38] first in the Combine node, now when I
[14:38] first in the Combine node, now when I run it, I get the house image in
[14:40] run it, I get the house image in
[14:40] run it, I get the house image in portrait format as well.
[14:42] portrait format as well.
[14:42] portrait format as well. So, this is just something to be aware
[14:43] So, this is just something to be aware
[14:43] So, this is just something to be aware of.
[14:44] of.
[14:44] of. It makes things the same size and
[14:46] It makes things the same size and
[14:46] It makes things the same size and format, so they can work as a batch,
[14:48] format, so they can work as a batch,
[14:48] format, so they can work as a batch, where everything needs the same format
[14:50] where everything needs the same format
[14:50] where everything needs the same format all at once.
[14:51] all at once.
[14:52] all at once. Now that we know we can combine images,
[14:54] Now that we know we can combine images,
[14:54] Now that we know we can combine images, let's see how we can repeat that in a
[14:55] let's see how we can repeat that in a
[14:56] let's see how we can repeat that in a loop. If you are a programmer, you
[14:58] loop. If you are a programmer, you
[14:58] loop. If you are a programmer, you probably know more about these things
[15:00] probably know more about these things
[15:00] probably know more about these things than I do.
[15:01] than I do.
[15:01] than I do. I have basic knowledge, enough to make
[15:03] I have basic knowledge, enough to make
[15:04] I have basic knowledge, enough to make these nodes,
[15:05] these nodes,
[15:05] these nodes, but I tried to add help sections to get
[15:07] but I tried to add help sections to get
[15:07] but I tried to add help sections to get you started with them at least.
[15:09] you started with them at least.
[15:09] you started with them at least. These are more for advanced workflows.
[15:11] These are more for advanced workflows.
[15:11] These are more for advanced workflows. Here is an example for building a list
[15:13] Here is an example for building a list
[15:13] Here is an example for building a list of numbers. We have this Loop Start
[15:15] of numbers. We have this Loop Start
[15:15] of numbers. We have this Loop Start button, then we have Loop End, and then
[15:18] button, then we have Loop End, and then
[15:18] button, then we have Loop End, and then the Combine Image node between them,
[15:20] the Combine Image node between them,
[15:20] the Combine Image node between them, which keeps collecting information.
[15:22] which keeps collecting information.
[15:22] which keeps collecting information. So, here for the loop start, we decide
[15:25] So, here for the loop start, we decide
[15:25] So, here for the loop start, we decide how many times it will run. In this
[15:27] how many times it will run. In this
[15:27] how many times it will run. In this case, five times.
[15:29] case, five times.
[15:29] case, five times. Then we have combined here an index that
[15:31] Then we have combined here an index that
[15:31] Then we have combined here an index that counts like in coding.
[15:33] counts like in coding.
[15:33] counts like in coding. It starts with zero, not with one.
[15:36] It starts with zero, not with one.
[15:36] It starts with zero, not with one. So, when I run it, it will run five
[15:38] So, when I run it, it will run five
[15:38] So, when I run it, it will run five times and collect index zero, then one,
[15:42] times and collect index zero, then one,
[15:42] times and collect index zero, then one, and so on, until it has five values. So,
[15:45] and so on, until it has five values. So,
[15:45] and so on, until it has five values. So, if I go to three, it will run what is
[15:47] if I go to three, it will run what is
[15:47] if I go to three, it will run what is between start and end three times, and
[15:49] between start and end three times, and
[15:50] between start and end three times, and we get three values in that list.
[15:52] we get three values in that list.
[15:52] we get three values in that list. You can ask Chat GPT or an LLM to
[15:54] You can ask Chat GPT or an LLM to
[15:54] You can ask Chat GPT or an LLM to explain these things better.
[15:56] explain these things better.
[15:56] explain these things better. Like I said, I do not really know how to
[15:58] Like I said, I do not really know how to
[15:58] Like I said, I do not really know how to code. I just have an idea of how it
[16:01] code. I just have an idea of how it
[16:01] code. I just have an idea of how it works.
[16:02] works.
[16:02] works. Here is another example where the loop
[16:04] Here is another example where the loop
[16:04] Here is another example where the loop runs four times, and it generates four
[16:07] runs four times, and it generates four
[16:07] runs four times, and it generates four orange images.
[16:09] orange images.
[16:09] orange images. So, you can see here the loop start has
[16:11] So, you can see here the loop start has
[16:11] So, you can see here the loop start has value one, which in this case was not
[16:14] value one, which in this case was not
[16:14] value one, which in this case was not connected to anything. So, it is empty.
[16:18] connected to anything. So, it is empty.
[16:18] connected to anything. So, it is empty. But then that combine node collected the
[16:20] But then that combine node collected the
[16:20] But then that combine node collected the empty image once, and that empty value
[16:22] empty image once, and that empty value
[16:22] empty image once, and that empty value with the image went to the end.
[16:24] with the image went to the end.
[16:24] with the image went to the end. Then it checked that it needs to loop
[16:26] Then it checked that it needs to loop
[16:26] Then it checked that it needs to loop four times, but it only looped once. So,
[16:29] four times, but it only looped once. So,
[16:29] four times, but it only looped once. So, it goes back to the start and runs again
[16:31] it goes back to the start and runs again
[16:31] it goes back to the start and runs again through combine, collecting the image
[16:33] through combine, collecting the image
[16:33] through combine, collecting the image again.
[16:34] again.
[16:34] again. Then it goes to the end again, and so
[16:37] Then it goes to the end again, and so
[16:37] Then it goes to the end again, and so on, until it runs four times.
[16:40] on, until it runs four times.
[16:40] on, until it runs four times. So, at the end, value one now has four
[16:42] So, at the end, value one now has four
[16:42] So, at the end, value one now has four images. The loop is complete, and it
[16:45] images. The loop is complete, and it
[16:45] images. The loop is complete, and it outputs those from value one. That is
[16:47] outputs those from value one. That is
[16:47] outputs those from value one. That is how we got a batch of four.
[16:49] how we got a batch of four.
[16:49] how we got a batch of four. And if I replace that empty image with a
[16:51] And if I replace that empty image with a
[16:51] And if I replace that empty image with a real image, I can output that image four
[16:54] real image, I can output that image four
[16:54] real image, I can output that image four times as well.
[16:55] times as well.
[16:55] times as well. And do not forget to check the help for
[16:57] And do not forget to check the help for
[16:57] And do not forget to check the help for each node to see what it does and get a
[16:59] each node to see what it does and get a
[16:59] each node to see what it does and get a better understanding. Like I said, these
[17:02] better understanding. Like I said, these
[17:02] better understanding. Like I said, these are for more advanced workflows, not
[17:04] are for more advanced workflows, not
[17:04] are for more advanced workflows, not simple ones.
[17:06] simple ones.
[17:06] simple ones. So, even if you do not know how to use
[17:07] So, even if you do not know how to use
[17:07] So, even if you do not know how to use them yet, when you see them in
[17:09] them yet, when you see them in
[17:09] them yet, when you see them in workflows, you will at least have an
[17:11] workflows, you will at least have an
[17:11] workflows, you will at least have an idea of what they do.
[17:13] idea of what they do.
[17:13] idea of what they do. So, the start and end loop nodes can
[17:15] So, the start and end loop nodes can
[17:15] So, the start and end loop nodes can collect up to five values. Until now, we
[17:18] collect up to five values. Until now, we
[17:18] collect up to five values. Until now, we only collected one value and output one
[17:20] only collected one value and output one
[17:20] only collected one value and output one value.
[17:21] value.
[17:21] value. Just keep in mind that some online
[17:23] Just keep in mind that some online
[17:23] Just keep in mind that some online platforms do not let you run loops
[17:25] platforms do not let you run loops
[17:25] platforms do not let you run loops online in the cloud. Let's see an
[17:27] online in the cloud. Let's see an
[17:27] online in the cloud. Let's see an example where the loop carries two
[17:29] example where the loop carries two
[17:29] example where the loop carries two values. So, I run this, and you can see
[17:31] values. So, I run this, and you can see
[17:31] values. So, I run this, and you can see the top combine node took an empty value
[17:34] the top combine node took an empty value
[17:34] the top combine node took an empty value one and combined it with an image.
[17:37] one and combined it with an image.
[17:37] one and combined it with an image. That is how we got four images for the
[17:39] That is how we got four images for the
[17:39] That is how we got four images for the value one output. But, we also got value
[17:42] value one output. But, we also got value
[17:42] value one output. But, we also got value two, which was empty, and it collected
[17:44] two, which was empty, and it collected
[17:44] two, which was empty, and it collected the index each time it ran. So, we got
[17:47] the index each time it ran. So, we got
[17:47] the index each time it ran. So, we got the output for value two, which was the
[17:49] the output for value two, which was the
[17:49] the output for value two, which was the index number each time it ran, four
[17:51] index number each time it ran, four
[17:51] index number each time it ran, four times in total.
[17:53] times in total.
[17:53] times in total. So, the values can come from your
[17:54] So, the values can come from your
[17:54] So, the values can come from your workflows, and the output can be
[17:56] workflows, and the output can be
[17:56] workflows, and the output can be connected in other places in your
[17:58] connected in other places in your
[17:58] connected in other places in your workflows where you need it.
[18:00] workflows where you need it.
[18:00] workflows where you need it. You can do multiple passes for an
[18:01] You can do multiple passes for an
[18:01] You can do multiple passes for an upscale, or like we used on the
[18:03] upscale, or like we used on the
[18:03] upscale, or like we used on the generated video, to repeat that image to
[18:06] generated video, to repeat that image to
[18:06] generated video, to repeat that image to video generator so it matches the
[18:08] video generator so it matches the
[18:08] video generator so it matches the duration of the initial video we used as
[18:10] duration of the initial video we used as
[18:10] duration of the initial video we used as reference. So, I can connect two images,
[18:13] reference. So, I can connect two images,
[18:13] reference. So, I can connect two images, one for value one and one for value two,
[18:15] one for value one and one for value two,
[18:15] one for value one and one for value two, and both can run for the total number of
[18:17] and both can run for the total number of
[18:17] and both can run for the total number of times I want. Then, we get those two
[18:19] times I want. Then, we get those two
[18:19] times I want. Then, we get those two batches with images.
[18:22] batches with images.
[18:22] batches with images. If I move now to the big scale video
[18:24] If I move now to the big scale video
[18:24] If I move now to the big scale video workflow, you can see it has a first
[18:26] workflow, you can see it has a first
[18:26] workflow, you can see it has a first pass where it generates the first part
[18:28] pass where it generates the first part
[18:28] pass where it generates the first part of the video, because we know one models
[18:30] of the video, because we know one models
[18:30] of the video, because we know one models cannot do more than 5 seconds. Then, for
[18:33] cannot do more than 5 seconds. Then, for
[18:33] cannot do more than 5 seconds. Then, for the second part, it passes multiple
[18:35] the second part, it passes multiple
[18:35] the second part, it passes multiple times to get the long video. For that,
[18:38] times to get the long video. For that,
[18:38] times to get the long video. For that, we have this part here where the loop
[18:40] we have this part here where the loop
[18:40] we have this part here where the loop starts after we did the first part, and
[18:43] starts after we did the first part, and
[18:43] starts after we did the first part, and it keeps running this generation part
[18:45] it keeps running this generation part
[18:45] it keeps running this generation part until it gets the total length it needs
[18:47] until it gets the total length it needs
[18:47] until it gets the total length it needs to match the video duration.
[18:49] to match the video duration.
[18:49] to match the video duration. Only then does it export the final
[18:51] Only then does it export the final
[18:51] Only then does it export the final video.
[18:52] video.
[18:52] video. But, let's finally test this long scale
[18:54] But, let's finally test this long scale
[18:54] But, let's finally test this long scale video workflow.
[18:56] video workflow.
[18:56] video workflow. So, if we go to the beginning, we have
[18:58] So, if we go to the beginning, we have
[18:58] So, if we go to the beginning, we have all the settings we need.
[19:00] all the settings we need.
[19:00] all the settings we need. Let's start with the models first.
[19:02] Let's start with the models first.
[19:02] Let's start with the models first. You can see we have five different
[19:04] You can see we have five different
[19:04] You can see we have five different models needed here, and on the right, we
[19:06] models needed here, and on the right, we
[19:06] models needed here, and on the right, we have the five different nodes that load
[19:08] have the five different nodes that load
[19:08] have the five different nodes that load those models, nicely organized.
[19:11] those models, nicely organized.
[19:11] those models, nicely organized. For the first node, the load diffusion
[19:13] For the first node, the load diffusion
[19:13] For the first node, the load diffusion model node, we have a node here that
[19:16] model node, we have a node here that
[19:16] model node, we have a node here that says what model it needs.
[19:18] says what model it needs.
[19:18] says what model it needs. You can see my nodes have a white title
[19:20] You can see my nodes have a white title
[19:20] You can see my nodes have a white title instead of the gray one that ComfyUI
[19:22] instead of the gray one that ComfyUI
[19:22] instead of the gray one that ComfyUI uses.
[19:23] uses.
[19:23] uses. That is because I added a setting in the
[19:25] That is because I added a setting in the
[19:25] That is because I added a setting in the Pixel Roma nodes. So, if you go to
[19:27] Pixel Roma nodes. So, if you go to
[19:27] Pixel Roma nodes. So, if you go to settings, then Pixel Roma, and then look
[19:30] settings, then Pixel Roma, and then look
[19:30] settings, then Pixel Roma, and then look for node titles, you can see adaptive
[19:32] for node titles, you can see adaptive
[19:32] for node titles, you can see adaptive node titles is on.
[19:34] node titles is on.
[19:34] node titles is on. As soon as I turn that off to use the
[19:36] As soon as I turn that off to use the
[19:36] As soon as I turn that off to use the default ComfyUI node color for titles,
[19:39] default ComfyUI node color for titles,
[19:39] default ComfyUI node color for titles, you can see it is gray and not visible
[19:41] you can see it is gray and not visible
[19:41] you can see it is gray and not visible on the node anymore. That is why I
[19:42] on the node anymore. That is why I
[19:43] on the node anymore. That is why I created this setting, so I can see the
[19:44] created this setting, so I can see the
[19:44] created this setting, so I can see the node titles.
[19:46] node titles.
[19:46] node titles. So, let's continue with the models,
[19:47] So, let's continue with the models,
[19:48] So, let's continue with the models, which are quite big and need a lot of
[19:49] which are quite big and need a lot of
[19:49] which are quite big and need a lot of VRAM. You can see that the scale two
[19:51] VRAM. You can see that the scale two
[19:52] VRAM. You can see that the scale two model is a 1 2.1 version model, and it
[19:55] model is a 1 2.1 version model, and it
[19:55] model is a 1 2.1 version model, and it has more than 16 GB. That means you
[19:57] has more than 16 GB. That means you
[19:57] has more than 16 GB. That means you probably need around 16 GB of VRAM to
[20:00] probably need around 16 GB of VRAM to
[20:00] probably need around 16 GB of VRAM to run it. I have 24 GB of VRAM, and it
[20:04] run it. I have 24 GB of VRAM, and it
[20:04] run it. I have 24 GB of VRAM, and it runs without problems.
[20:05] runs without problems.
[20:05] runs without problems. And if we check for more versions, we
[20:07] And if we check for more versions, we
[20:07] And if we check for more versions, we can see that almost all versions are
[20:09] can see that almost all versions are
[20:09] can see that almost all versions are big. So, I went with the FP8 scaled
[20:12] big. So, I went with the FP8 scaled
[20:12] big. So, I went with the FP8 scaled version in my case.
[20:14] version in my case.
[20:14] version in my case. The Guff version I found online was much
[20:17] The Guff version I found online was much
[20:17] The Guff version I found online was much slower than FP8. So, if you do not have
[20:19] slower than FP8. So, if you do not have
[20:20] slower than FP8. So, if you do not have enough VRAM, it will be really slow, or
[20:22] enough VRAM, it will be really slow, or
[20:22] enough VRAM, it will be really slow, or it will not work.
[20:24] it will not work.
[20:24] it will not work. Under the download button, you have the
[20:26] Under the download button, you have the
[20:26] Under the download button, you have the download location where the model should
[20:28] download location where the model should
[20:28] download location where the model should be, so this workflow can recognize it.
[20:31] be, so this workflow can recognize it.
[20:31] be, so this workflow can recognize it. Let me click download to show you for
[20:32] Let me click download to show you for
[20:32] Let me click download to show you for the first model.
[20:34] the first model.
[20:34] the first model. You go to the ComfyUI folder,
[20:36] You go to the ComfyUI folder,
[20:36] You go to the ComfyUI folder, then to models, look for the diffusion
[20:39] then to models, look for the diffusion
[20:39] then to models, look for the diffusion models folder,
[20:40] models folder,
[20:40] models folder, and then, to keep it organized, since it
[20:43] and then, to keep it organized, since it
[20:43] and then, to keep it organized, since it is a 1 2.1 model,
[20:46] is a 1 2.1 model,
[20:46] is a 1 2.1 model, I made a folder with that name and
[20:47] I made a folder with that name and
[20:47] I made a folder with that name and placed the model there.
[20:49] placed the model there.
[20:49] placed the model there. Then you repeat the same steps for all
[20:51] Then you repeat the same steps for all
[20:51] Then you repeat the same steps for all the other models, but use the folders
[20:53] the other models, but use the folders
[20:53] the other models, but use the folders that it says they should be in. For
[20:56] that it says they should be in. For
[20:56] that it says they should be in. For example, LoRAs go in the LoRAs folder,
[20:59] example, LoRAs go in the LoRAs folder,
[20:59] example, LoRAs go in the LoRAs folder, inside that 1 2.1 subfolder, and so on.
[21:03] inside that 1 2.1 subfolder, and so on.
[21:03] inside that 1 2.1 subfolder, and so on. Then you do the same for the clip model,
[21:05] Then you do the same for the clip model,
[21:05] Then you do the same for the clip model, the clip vision model, and the VAE.
[21:08] the clip vision model, and the VAE.
[21:09] the clip vision model, and the VAE. After all are downloaded, press the R
[21:11] After all are downloaded, press the R
[21:11] After all are downloaded, press the R key to refresh the node definitions, and
[21:13] key to refresh the node definitions, and
[21:14] key to refresh the node definitions, and they should appear in the nodes so you
[21:16] they should appear in the nodes so you
[21:16] they should appear in the nodes so you can select the models.
[21:17] can select the models.
[21:17] can select the models. Once you have all five downloaded and
[21:19] Once you have all five downloaded and
[21:19] Once you have all five downloaded and selected, you are ready for the first
[21:21] selected, you are ready for the first
[21:21] selected, you are ready for the first test.
[21:22] test.
[21:22] test. So, download the models. Step one. Then,
[21:26] So, download the models. Step one. Then,
[21:26] So, download the models. Step one. Then, for step two, we set the size and load
[21:29] for step two, we set the size and load
[21:29] for step two, we set the size and load the image and video. You might notice
[21:31] the image and video. You might notice
[21:31] the image and video. You might notice another new node here that lets me
[21:33] another new node here that lets me
[21:33] another new node here that lets me easily switch from landscape to
[21:34] easily switch from landscape to
[21:34] easily switch from landscape to portrait. Many video workflows usually
[21:37] portrait. Many video workflows usually
[21:37] portrait. Many video workflows usually use a certain size, and only the
[21:39] use a certain size, and only the
[21:39] use a certain size, and only the orientation is different. So, for these
[21:41] orientation is different. So, for these
[21:41] orientation is different. So, for these exact cases, I created this simple node
[21:44] exact cases, I created this simple node
[21:44] exact cases, I created this simple node called portrait landscape pixarama.
[21:47] called portrait landscape pixarama.
[21:47] called portrait landscape pixarama. You can choose portrait or landscape,
[21:49] You can choose portrait or landscape,
[21:49] You can choose portrait or landscape, and no matter what order you put the
[21:51] and no matter what order you put the
[21:51] and no matter what order you put the width and height in, it will always set
[21:53] width and height in, it will always set
[21:53] width and height in, it will always set the orientation correctly. Based on the
[21:56] the orientation correctly. Based on the
[21:56] the orientation correctly. Based on the taller size, it will know which one is
[21:58] taller size, it will know which one is
[21:58] taller size, it will know which one is portrait and which one is landscape, so
[22:00] portrait and which one is landscape, so
[22:00] portrait and which one is landscape, so you do not mess up the orientation
[22:02] you do not mess up the orientation
[22:02] you do not mess up the orientation anymore.
[22:04] anymore.
[22:04] anymore. This size is the size that this workflow
[22:06] This size is the size that this workflow
[22:06] This size is the size that this workflow works well with. So, if you plan to
[22:08] works well with. So, if you plan to
[22:08] works well with. So, if you plan to upload a landscape video and image, then
[22:10] upload a landscape video and image, then
[22:10] upload a landscape video and image, then use landscape. But, if you make shorts
[22:12] use landscape. But, if you make shorts
[22:12] use landscape. But, if you make shorts or portrait videos, use the portrait
[22:14] or portrait videos, use the portrait
[22:14] or portrait videos, use the portrait option.
[22:16] option.
[22:16] option. Then, we need the image that we want to
[22:17] Then, we need the image that we want to
[22:17] Then, we need the image that we want to animate. It can be any image of a
[22:19] animate. It can be any image of a
[22:19] animate. It can be any image of a character, real or cartoon, since this
[22:22] character, real or cartoon, since this
[22:22] character, real or cartoon, since this workflow is good for character
[22:23] workflow is good for character
[22:23] workflow is good for character animation. So, upload the image you
[22:26] animation. So, upload the image you
[22:26] animation. So, upload the image you want.
[22:27] want.
[22:27] want. I am using this cartoon dancer for this
[22:29] I am using this cartoon dancer for this
[22:29] I am using this cartoon dancer for this example.
[22:30] example.
[22:30] example. Then, we need the video from where we
[22:31] Then, we need the video from where we
[22:31] Then, we need the video from where we want to copy the character movement, the
[22:33] want to copy the character movement, the
[22:33] want to copy the character movement, the animation.
[22:35] animation.
[22:35] animation. I have a dancer video here.
[22:37] I have a dancer video here.
[22:37] I have a dancer video here. It helps if the character is at a
[22:38] It helps if the character is at a
[22:38] It helps if the character is at a similar distance from the camera, so the
[22:40] similar distance from the camera, so the
[22:40] similar distance from the camera, so the animation matches better, but it does
[22:42] animation matches better, but it does
[22:42] animation matches better, but it does not need to be the same pose.
[22:45] not need to be the same pose.
[22:45] not need to be the same pose. Honestly, I got a frame from the video
[22:47] Honestly, I got a frame from the video
[22:47] Honestly, I got a frame from the video and used that to generate a cartoon
[22:48] and used that to generate a cartoon
[22:48] and used that to generate a cartoon image, and it happened to have the same
[22:51] image, and it happened to have the same
[22:51] image, and it happened to have the same pose also. But, it does not need to be
[22:53] pose also. But, it does not need to be
[22:53] pose also. But, it does not need to be like that. It can be simply standing,
[22:56] like that. It can be simply standing,
[22:56] like that. It can be simply standing, and it will still animate it.
[22:58] and it will still animate it.
[22:58] and it will still animate it. And by the way, this load video node is
[23:00] And by the way, this load video node is
[23:00] And by the way, this load video node is also a new node I made, since I tried to
[23:03] also a new node I made, since I tried to
[23:03] also a new node I made, since I tried to reduce the number of custom nodes needed
[23:05] reduce the number of custom nodes needed
[23:05] reduce the number of custom nodes needed in the workflow.
[23:06] in the workflow.
[23:06] in the workflow. That is why I only have two custom nodes
[23:09] That is why I only have two custom nodes
[23:09] That is why I only have two custom nodes in this workflow, Pixel Roma nodes and
[23:11] in this workflow, Pixel Roma nodes and
[23:11] in this workflow, Pixel Roma nodes and KJ nodes.
[23:13] KJ nodes.
[23:13] KJ nodes. And I have play options here, so you can
[23:15] And I have play options here, so you can
[23:15] And I have play options here, so you can see what I want my cartoon character to
[23:16] see what I want my cartoon character to
[23:16] see what I want my cartoon character to do.
[23:25] You can also click once on the video to
[23:27] You can also click once on the video to
[23:27] You can also click once on the video to play it, and click again on the video to
[23:29] play it, and click again on the video to
[23:29] play it, and click again on the video to stop it.
[23:30] stop it.
[23:30] stop it. Other options that are now included in
[23:32] Other options that are now included in
[23:32] Other options that are now included in load video and also in save MP4 video,
[23:35] load video and also in save MP4 video,
[23:35] load video and also in save MP4 video, are the download button and the full
[23:37] are the download button and the full
[23:37] are the download button and the full screen button.
[23:39] screen button.
[23:39] screen button. So, for the settings part, you only need
[23:41] So, for the settings part, you only need
[23:41] So, for the settings part, you only need to do three settings.
[23:43] to do three settings.
[23:43] to do three settings. You decide the orientation, upload the
[23:45] You decide the orientation, upload the
[23:45] You decide the orientation, upload the image you want to animate, and upload
[23:47] image you want to animate, and upload
[23:47] image you want to animate, and upload the video animation for that character.
[23:50] the video animation for that character.
[23:50] the video animation for that character. So, I tried to make it as simple as
[23:52] So, I tried to make it as simple as
[23:52] So, I tried to make it as simple as possible in two parts.
[23:54] possible in two parts.
[23:54] possible in two parts. First, you load the models, and then in
[23:58] First, you load the models, and then in
[23:58] First, you load the models, and then in the second part, you do the settings.
[24:00] the second part, you do the settings.
[24:00] the second part, you do the settings. And that is all. You run the workflow
[24:02] And that is all. You run the workflow
[24:03] And that is all. You run the workflow and wait, depending on how much VRAM you
[24:05] and wait, depending on how much VRAM you
[24:05] and wait, depending on how much VRAM you have and how long the video is. The
[24:08] have and how long the video is. The
[24:08] have and how long the video is. The first run is slower, but the second try
[24:10] first run is slower, but the second try
[24:10] first run is slower, but the second try is faster.
[24:11] is faster.
[24:11] is faster. It takes me around 7 to 8 minutes for a
[24:13] It takes me around 7 to 8 minutes for a
[24:13] It takes me around 7 to 8 minutes for a 15 second video. I did not have the
[24:16] 15 second video. I did not have the
[24:16] 15 second video. I did not have the patience to give it longer, but it
[24:18] patience to give it longer, but it
[24:18] patience to give it longer, but it should work.
[24:19] should work.
[24:19] should work. So, as you can see, it starts doing the
[24:21] So, as you can see, it starts doing the
[24:21] So, as you can see, it starts doing the first pass. It generates the first 3
[24:23] first pass. It generates the first 3
[24:23] first pass. It generates the first 3 seconds from the video. It does not need
[24:26] seconds from the video. It does not need
[24:26] seconds from the video. It does not need a positive prompt for this, since it
[24:28] a positive prompt for this, since it
[24:28] a positive prompt for this, since it knows what to do from the video
[24:29] knows what to do from the video
[24:29] knows what to do from the video reference.
[24:30] reference.
[24:30] reference. Then, using the 1 2.1 scale to video
[24:33] Then, using the 1 2.1 scale to video
[24:33] Then, using the 1 2.1 scale to video node, it generates the first part. That
[24:36] node, it generates the first part. That
[24:36] node, it generates the first part. That took around 2 minutes, and I got a
[24:38] took around 2 minutes, and I got a
[24:38] took around 2 minutes, and I got a preview.
[24:39] preview.
[24:39] preview. So, you can stop it from here if the
[24:41] So, you can stop it from here if the
[24:41] So, you can stop it from here if the preview of the first part does not look
[24:43] preview of the first part does not look
[24:43] preview of the first part does not look right. So, let me check how it looks.
[24:52] It looks good, so I let it run. And you
[24:54] It looks good, so I let it run. And you
[24:54] It looks good, so I let it run. And you can see now it is in the multi-pass part
[24:57] can see now it is in the multi-pass part
[24:57] can see now it is in the multi-pass part where we use the loops. So, depending on
[24:59] where we use the loops. So, depending on
[24:59] where we use the loops. So, depending on how long the reference video is, it will
[25:01] how long the reference video is, it will
[25:01] how long the reference video is, it will keep looping until it finishes.
[25:04] keep looping until it finishes.
[25:04] keep looping until it finishes. It is doing some math here with the
[25:05] It is doing some math here with the
[25:05] It is doing some math here with the total number of frames to figure out how
[25:08] total number of frames to figure out how
[25:08] total number of frames to figure out how many times it should loop, so it gets a
[25:10] many times it should loop, so it gets a
[25:10] many times it should loop, so it gets a similar number of frames at the end. I
[25:12] similar number of frames at the end. I
[25:13] similar number of frames at the end. I have to thank ASD from Discord for
[25:14] have to thank ASD from Discord for
[25:14] have to thank ASD from Discord for helping me with this complex workflow. I
[25:17] helping me with this complex workflow. I
[25:17] helping me with this complex workflow. I could not figure out all the parts
[25:19] could not figure out all the parts
[25:19] could not figure out all the parts without you.
[25:20] without you.
[25:20] without you. I just adapted the workflow I got from
[25:22] I just adapted the workflow I got from
[25:22] I just adapted the workflow I got from him to make it easier to use, and I
[25:24] him to make it easier to use, and I
[25:24] him to make it easier to use, and I simplified the parts I could. So, at the
[25:26] simplified the parts I could. So, at the
[25:26] simplified the parts I could. So, at the end, when it exits this final loop end
[25:29] end, when it exits this final loop end
[25:29] end, when it exits this final loop end node, we have all the video frames, and
[25:32] node, we have all the video frames, and
[25:32] node, we have all the video frames, and it combines them to create the final
[25:34] it combines them to create the final
[25:34] it combines them to create the final video.
[25:36] video.
[25:36] video. You can see I have this set to save
[25:37] You can see I have this set to save
[25:37] You can see I have this set to save instead of preview, so it only saves the
[25:40] instead of preview, so it only saves the
[25:40] instead of preview, so it only saves the final video in the output folder.
[25:42] final video in the output folder.
[25:42] final video in the output folder. And this is the same node, but I changed
[25:45] And this is the same node, but I changed
[25:45] And this is the same node, but I changed the title and put it in preview mode, so
[25:47] the title and put it in preview mode, so
[25:47] the title and put it in preview mode, so we can see it in this grid view and
[25:49] we can see it in this grid view and
[25:49] we can see it in this grid view and check if it compares the images
[25:50] check if it compares the images
[25:50] check if it compares the images correctly.
[25:51] correctly.
[25:51] correctly. So, let's see the final preview result.
[25:54] So, let's see the final preview result.
[25:54] So, let's see the final preview result. >> [music]
[26:05] >> And the final video that is exported is
[26:07] >> And the final video that is exported is
[26:07] >> And the final video that is exported is this,
[26:08] this,
[26:08] this, and it should be good enough for shorts.
[26:10] and it should be good enough for shorts.
[26:10] and it should be good enough for shorts. You can use an upscaler like CVR2 or
[26:12] You can use an upscaler like CVR2 or
[26:12] You can use an upscaler like CVR2 or Topaz if you need it bigger.
[26:15] Topaz if you need it bigger.
[26:15] Topaz if you need it bigger. But, if you use this workflow a lot, you
[26:17] But, if you use this workflow a lot, you
[26:17] But, if you use this workflow a lot, you can try the compact version, so you do
[26:20] can try the compact version, so you do
[26:20] can try the compact version, so you do not have to scroll to the end to find
[26:22] not have to scroll to the end to find
[26:22] not have to scroll to the end to find the results. Let me show you.
[26:24] the results. Let me show you.
[26:24] the results. Let me show you. So, let me choose another video. I have
[26:26] So, let me choose another video. I have
[26:26] So, let me choose another video. I have the same character, but with a 5-second
[26:29] the same character, but with a 5-second
[26:29] the same character, but with a 5-second duration. And then, for the image, let's
[26:31] duration. And then, for the image, let's
[26:31] duration. And then, for the image, let's say I take this ballerina. You can see
[26:34] say I take this ballerina. You can see
[26:34] say I take this ballerina. You can see it is a different pose, but it should
[26:36] it is a different pose, but it should
[26:36] it is a different pose, but it should still work.
[26:37] still work.
[26:37] still work. The orientation setting is correct on
[26:39] The orientation setting is correct on
[26:39] The orientation setting is correct on portrait, so we can just run it, and we
[26:42] portrait, so we can just run it, and we
[26:42] portrait, so we can just run it, and we wait for the first 3 seconds to see if
[26:44] wait for the first 3 seconds to see if
[26:44] wait for the first 3 seconds to see if they look okay.
[26:45] they look okay.
[26:45] they look okay. If we look at the collapse group, you
[26:47] If we look at the collapse group, you
[26:47] If we look at the collapse group, you can see now it is green, and it shows
[26:49] can see now it is green, and it shows
[26:49] can see now it is green, and it shows what nodes are running right now, like
[26:51] what nodes are running right now, like
[26:51] what nodes are running right now, like the sampler.
[26:52] the sampler.
[26:52] the sampler. I can expand it if I need to. And if I
[26:54] I can expand it if I need to. And if I
[26:55] I can expand it if I need to. And if I zoom out, you can see that the sampler
[26:57] zoom out, you can see that the sampler
[26:57] zoom out, you can see that the sampler is running. So, by default, I put that
[26:59] is running. So, by default, I put that
[27:00] is running. So, by default, I put that group folded. Let me do that again.
[27:02] group folded. Let me do that again.
[27:02] group folded. Let me do that again. So, in a few minutes, I got the first 3
[27:04] So, in a few minutes, I got the first 3
[27:04] So, in a few minutes, I got the first 3 seconds. You can see only the first 3
[27:07] seconds. You can see only the first 3
[27:07] seconds. You can see only the first 3 seconds are animated, [music] even
[27:09] seconds are animated, [music] even
[27:09] seconds are animated, [music] even though it shows 5 seconds.
[27:12] though it shows 5 seconds.
[27:12] though it shows 5 seconds. Then comes the looping part, which can
[27:13] Then comes the looping part, which can
[27:13] Then comes the looping part, which can take another few minutes.
[27:15] take another few minutes.
[27:15] take another few minutes. Let's see what we got.
[27:22] >> [music]
[27:26] >> That is all for today.
[27:29] >> That is all for today.
[27:29] >> That is all for today. Hey. Hey. Thank you, legends, [music]
[27:31] Hey. Hey. Thank you, legends, [music]
[27:31] Hey. Hey. Thank you, legends, [music] and everyone who subscribed to the
[27:32] and everyone who subscribed to the
[27:32] and everyone who subscribed to the membership. I hope you enjoyed today's
[27:35] membership. I hope you enjoyed today's
[27:35] membership. I hope you enjoyed today's video and the new nodes. [music] Leave a
[27:37] video and the new nodes. [music] Leave a
[27:37] video and the new nodes. [music] Leave a like and a comment to help with the
[27:39] like and a comment to help with the
[27:40] like and a comment to help with the YouTube algorithm.
[27:42] YouTube algorithm.
[27:42] YouTube algorithm. HAVE A GREAT DAY.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-obnczdgc` — delete when done._
