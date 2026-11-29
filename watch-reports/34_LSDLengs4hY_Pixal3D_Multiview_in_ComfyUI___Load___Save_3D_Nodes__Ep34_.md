[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-7j3d9487
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=LSDLengs4hY
- **Title:** Pixal3D Multiview in ComfyUI | Load & Save 3D Nodes (Ep34)
- **Uploader:** pixaroma
- **Duration:** 17:33 (1053.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 925 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Welcome to a new episode. Today I will
[00:02] Welcome to a new episode. Today I will
[00:02] Welcome to a new episode. Today I will talk about pixel 3D multiv- view so we
[00:05] talk about pixel 3D multiv- view so we
[00:05] talk about pixel 3D multiv- view so we can get more accurate 3D models using
[00:07] can get more accurate 3D models using
[00:07] can get more accurate 3D models using multiple image views plus some load and
[00:09] multiple image views plus some load and
[00:10] multiple image views plus some load and save 3D nodes I made. First, we need to
[00:13] save 3D nodes I made. First, we need to
[00:13] save 3D nodes I made. First, we need to update Pixaroma nodes and Comfy UI. If
[00:16] update Pixaroma nodes and Comfy UI. If
[00:16] update Pixaroma nodes and Comfy UI. If you have Easy Installer, just go to the
[00:18] you have Easy Installer, just go to the
[00:18] you have Easy Installer, just go to the launcher, run update Easy Install, and
[00:21] launcher, run update Easy Install, and
[00:21] launcher, run update Easy Install, and wait for it to finish. Then update Comfy
[00:24] wait for it to finish. Then update Comfy
[00:24] wait for it to finish. Then update Comfy UI to the stable version, and you should
[00:26] UI to the stable version, and you should
[00:26] UI to the stable version, and you should be good to go. If you do not have easy
[00:28] be good to go. If you do not have easy
[00:28] be good to go. If you do not have easy install, you should have an update
[00:30] install, you should have an update
[00:30] install, you should have an update folder or something similar where you
[00:32] folder or something similar where you
[00:32] folder or something similar where you can update Comfy UI to the stable
[00:34] can update Comfy UI to the stable
[00:34] can update Comfy UI to the stable version. Then for Pixaroma nodes, the
[00:37] version. Then for Pixaroma nodes, the
[00:37] version. Then for Pixaroma nodes, the manager update is behind, so you need to
[00:39] manager update is behind, so you need to
[00:39] manager update is behind, so you need to update them manually. From the Comfy UI
[00:41] update them manually. From the Comfy UI
[00:41] update them manually. From the Comfy UI folder, look for the custom nodes
[00:43] folder, look for the custom nodes
[00:43] folder, look for the custom nodes folder. Then open the Comfy UI Pixaroma
[00:46] folder. Then open the Comfy UI Pixaroma
[00:46] folder. Then open the Comfy UI Pixaroma folder. In the address bar, type cmd and
[00:50] folder. In the address bar, type cmd and
[00:50] folder. In the address bar, type cmd and press enter. Then type get pull and
[00:53] press enter. Then type get pull and
[00:53] press enter. Then type get pull and press enter. And it will pull the latest
[00:55] press enter. And it will pull the latest
[00:55] press enter. And it will pull the latest version of my nodes. You can see mine is
[00:57] version of my nodes. You can see mine is
[00:58] version of my nodes. You can see mine is already updated. Then you can start with
[01:00] already updated. Then you can start with
[01:00] already updated. Then you can start with kitchen attention if you want to speed
[01:01] kitchen attention if you want to speed
[01:02] kitchen attention if you want to speed up the workflow a little. If I look at
[01:04] up the workflow a little. If I look at
[01:04] up the workflow a little. If I look at the BAT file that starts comfy UI with
[01:06] the BAT file that starts comfy UI with
[01:06] the BAT file that starts comfy UI with kitchen attention, you can see it has
[01:08] kitchen attention, you can see it has
[01:08] kitchen attention, you can see it has these arguments there. So it does not
[01:11] these arguments there. So it does not
[01:11] these arguments there. So it does not need any node inside the workflow to run
[01:13] need any node inside the workflow to run
[01:13] need any node inside the workflow to run with kitchen attention. You can use the
[01:16] with kitchen attention. You can use the
[01:16] with kitchen attention. You can use the same argument if your Comfy UI is
[01:17] same argument if your Comfy UI is
[01:18] same argument if your Comfy UI is updated and place it in the BAT file
[01:20] updated and place it in the BAT file
[01:20] updated and place it in the BAT file that starts your Comfy UI somewhere here
[01:23] that starts your Comfy UI somewhere here
[01:23] that starts your Comfy UI somewhere here after the other arguments you might
[01:24] after the other arguments you might
[01:24] after the other arguments you might already have. then save it. After that,
[01:27] already have. then save it. After that,
[01:27] already have. then save it. After that, it will always start with kitchen
[01:29] it will always start with kitchen
[01:29] it will always start with kitchen attention enabled. So, I will start my
[01:31] attention enabled. So, I will start my
[01:31] attention enabled. So, I will start my Comfy UI with kitchen attention using
[01:33] Comfy UI with kitchen attention using
[01:33] Comfy UI with kitchen attention using the launcher since it is easier for me
[01:35] the launcher since it is easier for me
[01:35] the launcher since it is easier for me this way. Now, I can add a version check
[01:38] this way. Now, I can add a version check
[01:38] this way. Now, I can add a version check node so I can show you my versions at
[01:40] node so I can show you my versions at
[01:40] node so I can show you my versions at the time of recording. This is my comfy
[01:42] the time of recording. This is my comfy
[01:42] the time of recording. This is my comfy UI version and these are the Pixarroma
[01:45] UI version and these are the Pixarroma
[01:45] UI version and these are the Pixarroma nodes versions I am using in this
[01:46] nodes versions I am using in this
[01:46] nodes versions I am using in this tutorial. So, you need to have these
[01:48] tutorial. So, you need to have these
[01:48] tutorial. So, you need to have these versions or newer for everything to work
[01:50] versions or newer for everything to work
[01:50] versions or newer for everything to work correctly. In this version, you will
[01:53] correctly. In this version, you will
[01:53] correctly. In this version, you will have two new nodes, one for loading 3D
[01:55] have two new nodes, one for loading 3D
[01:56] have two new nodes, one for loading 3D models and one for saving 3D models. So,
[01:59] models and one for saving 3D models. So,
[01:59] models and one for saving 3D models. So, you can download the workflows for free.
[02:01] you can download the workflows for free.
[02:01] you can download the workflows for free. Check the video description. I will
[02:03] Check the video description. I will
[02:03] Check the video description. I will start with the first one since it is
[02:04] start with the first one since it is
[02:04] start with the first one since it is faster. It generates a 3D model from an
[02:07] faster. It generates a 3D model from an
[02:07] faster. It generates a 3D model from an image with no colors or textures. This
[02:10] image with no colors or textures. This
[02:10] image with no colors or textures. This is more like a continuation of the
[02:12] is more like a continuation of the
[02:12] is more like a continuation of the previous episode, so I will not explain
[02:14] previous episode, so I will not explain
[02:14] previous episode, so I will not explain all of that again. What is different now
[02:17] all of that again. What is different now
[02:17] all of that again. What is different now is that the models it needs are these
[02:18] is that the models it needs are these
[02:18] is that the models it needs are these ones from the note. And this is a
[02:20] ones from the note. And this is a
[02:20] ones from the note. And this is a different model specialized in multiv-
[02:22] different model specialized in multiv-
[02:22] different model specialized in multiv- view. So now we can tell it how the side
[02:24] view. So now we can tell it how the side
[02:24] view. So now we can tell it how the side or the back should look because before
[02:27] or the back should look because before
[02:27] or the back should look because before it just invented those parts. Make sure
[02:29] it just invented those parts. Make sure
[02:29] it just invented those parts. Make sure you check the notes I added there and
[02:31] you check the notes I added there and
[02:31] you check the notes I added there and then you can collapse them or delete
[02:33] then you can collapse them or delete
[02:33] then you can collapse them or delete them if you want. And at the end there
[02:35] them if you want. And at the end there
[02:35] them if you want. And at the end there are some tests I did with Claude using
[02:37] are some tests I did with Claude using
[02:37] are some tests I did with Claude using different settings so you can learn what
[02:38] different settings so you can learn what
[02:38] different settings so you can learn what each one does and what worked best for
[02:40] each one does and what worked best for
[02:40] each one does and what worked best for me. After you have all the models
[02:42] me. After you have all the models
[02:42] me. After you have all the models downloaded, press R to refresh the node
[02:45] downloaded, press R to refresh the node
[02:45] downloaded, press R to refresh the node definitions and they should appear in
[02:46] definitions and they should appear in
[02:46] definitions and they should appear in those nodes. If you are using different
[02:48] those nodes. If you are using different
[02:48] those nodes. If you are using different folders, just load the models manually
[02:51] folders, just load the models manually
[02:51] folders, just load the models manually in each node. Then we have four load
[02:53] in each node. Then we have four load
[02:53] in each node. Then we have four load image nodes, one for each view. You can
[02:56] image nodes, one for each view. You can
[02:56] image nodes, one for each view. You can see I have front, back, and both side
[02:58] see I have front, back, and both side
[02:58] see I have front, back, and both side views. I made the workflow so you can
[03:01] views. I made the workflow so you can
[03:01] views. I made the workflow so you can use any of the views. So if you only
[03:03] use any of the views. So if you only
[03:03] use any of the views. So if you only have front and back, you can use just
[03:05] have front and back, you can use just
[03:06] have front and back, you can use just those. But with all four views, the AI
[03:08] those. But with all four views, the AI
[03:08] those. But with all four views, the AI model knows how the object looks from
[03:10] model knows how the object looks from
[03:10] model knows how the object looks from every side. So the result should be more
[03:13] every side. So the result should be more
[03:13] every side. So the result should be more accurate. You can use Flux Klein,
[03:15] accurate. You can use Flux Klein,
[03:15] accurate. You can use Flux Klein, Quenedit, Nano Banana or Chat GPT to
[03:18] Quenedit, Nano Banana or Chat GPT to
[03:18] Quenedit, Nano Banana or Chat GPT to create the different views. I usually
[03:20] create the different views. I usually
[03:20] create the different views. I usually use either chat GPT or Nano Banana since
[03:22] use either chat GPT or Nano Banana since
[03:22] use either chat GPT or Nano Banana since they are more smarter models. After you
[03:25] they are more smarter models. After you
[03:25] they are more smarter models. After you load each view, you can select from here
[03:27] load each view, you can select from here
[03:27] load each view, you can select from here which views you are using. Right now I
[03:29] which views you are using. Right now I
[03:29] which views you are using. Right now I have all four views enabled. So just
[03:31] have all four views enabled. So just
[03:31] have all four views enabled. So just turn off any view you are not using. Now
[03:34] turn off any view you are not using. Now
[03:34] turn off any view you are not using. Now I will run the workflow. Now the
[03:36] I will run the workflow. Now the
[03:36] I will run the workflow. Now the workflow takes all four views, removes
[03:38] workflow takes all four views, removes
[03:38] workflow takes all four views, removes the background, crops them to a square
[03:40] the background, crops them to a square
[03:40] the background, crops them to a square ratio, and adds a black background so
[03:43] ratio, and adds a black background so
[03:43] ratio, and adds a black background so the AI model can read the images better.
[03:46] the AI model can read the images better.
[03:46] the AI model can read the images better. Then this pixel 3D multiv- view
[03:48] Then this pixel 3D multiv- view
[03:48] Then this pixel 3D multiv- view conditioning node reads all four views
[03:51] conditioning node reads all four views
[03:51] conditioning node reads all four views or only the views that you enabled in
[03:53] or only the views that you enabled in
[03:53] or only the views that you enabled in this node. Using a random seed in this
[03:56] this node. Using a random seed in this
[03:56] this node. Using a random seed in this case, it will first generate a lower
[03:58] case, it will first generate a lower
[03:58] case, it will first generate a lower quality 3D blob and then in stages two
[04:01] quality 3D blob and then in stages two
[04:01] quality 3D blob and then in stages two and three, it refineses those shapes. In
[04:03] and three, it refineses those shapes. In
[04:03] and three, it refineses those shapes. In the final steps, we get the final
[04:05] the final steps, we get the final
[04:05] the final steps, we get the final geometry of the model. There are no
[04:07] geometry of the model. There are no
[04:07] geometry of the model. There are no colors in this case, but later we will
[04:09] colors in this case, but later we will
[04:09] colors in this case, but later we will see a version with colors and textures.
[04:12] see a version with colors and textures.
[04:12] see a version with colors and textures. So, we got a 3D model that looks like
[04:14] So, we got a 3D model that looks like
[04:14] So, we got a 3D model that looks like this. And you can rotate it and zoom in
[04:16] this. And you can rotate it and zoom in
[04:16] this. And you can rotate it and zoom in and out to inspect the model. For
[04:18] and out to inspect the model. For
[04:18] and out to inspect the model. For example, you can see that it has a bad
[04:21] example, you can see that it has a bad
[04:21] example, you can see that it has a bad spot here. And it also has a few holes.
[04:24] spot here. And it also has a few holes.
[04:24] spot here. And it also has a few holes. So, we do not get perfect models no
[04:26] So, we do not get perfect models no
[04:26] So, we do not get perfect models no matter how much I tried to adjust the
[04:28] matter how much I tried to adjust the
[04:28] matter how much I tried to adjust the workflow. That is mostly because of how
[04:30] workflow. That is mostly because of how
[04:30] workflow. That is mostly because of how the AI model was trained, and depending
[04:32] the AI model was trained, and depending
[04:32] the AI model was trained, and depending on the seed, we can get better or worse
[04:35] on the seed, we can get better or worse
[04:35] on the seed, we can get better or worse results. The first generation was slower
[04:37] results. The first generation was slower
[04:37] results. The first generation was slower because of the warm-up, but the second
[04:39] because of the warm-up, but the second
[04:39] because of the warm-up, but the second one is faster. You can see it took 19
[04:42] one is faster. You can see it took 19
[04:42] one is faster. You can see it took 19 seconds to generate this 3D model. Now,
[04:44] seconds to generate this 3D model. Now,
[04:44] seconds to generate this 3D model. Now, it fixed the bottom part on the back,
[04:46] it fixed the bottom part on the back,
[04:46] it fixed the bottom part on the back, but it has a hole on the top part. The
[04:49] but it has a hole on the top part. The
[04:49] but it has a hole on the top part. The front looks much better in this case
[04:51] front looks much better in this case
[04:51] front looks much better in this case with fewer problems, but it still has
[04:54] with fewer problems, but it still has
[04:54] with fewer problems, but it still has some holes. I could not fix those from
[04:56] some holes. I could not fix those from
[04:56] some holes. I could not fix those from the nodes. I tried for 3 days and
[04:59] the nodes. I tried for 3 days and
[04:59] the nodes. I tried for 3 days and created four different nodes. Some
[05:01] created four different nodes. Some
[05:01] created four different nodes. Some working with quads and some trying to
[05:02] working with quads and some trying to
[05:02] working with quads and some trying to fix holes, but all of them recreated
[05:05] fix holes, but all of them recreated
[05:05] fix holes, but all of them recreated parts of the geometry. Even if they
[05:07] parts of the geometry. Even if they
[05:07] parts of the geometry. Even if they closed the holes, they also messed up
[05:09] closed the holes, they also messed up
[05:09] closed the holes, they also messed up the model. So, the only real solution is
[05:12] the model. So, the only real solution is
[05:12] the model. So, the only real solution is Blender and trying different plugins
[05:14] Blender and trying different plugins
[05:14] Blender and trying different plugins there. I also included one plugin I made
[05:16] there. I also included one plugin I made
[05:16] there. I also included one plugin I made if you want to play around with it. It
[05:18] if you want to play around with it. It
[05:18] if you want to play around with it. It can fix some models depending on the
[05:20] can fix some models depending on the
[05:20] can fix some models depending on the settings. On a different seed, I got two
[05:22] settings. On a different seed, I got two
[05:22] settings. On a different seed, I got two small holes instead of one big one. So
[05:25] small holes instead of one big one. So
[05:25] small holes instead of one big one. So you will probably need to try different
[05:26] you will probably need to try different
[05:26] you will probably need to try different seeds or adjust the back image so it has
[05:29] seeds or adjust the back image so it has
[05:29] seeds or adjust the back image so it has a design without small holes that the
[05:31] a design without small holes that the
[05:31] a design without small holes that the model cannot recreate properly. So maybe
[05:33] model cannot recreate properly. So maybe
[05:33] model cannot recreate properly. So maybe in a few months or a year we will get an
[05:36] in a few months or a year we will get an
[05:36] in a few months or a year we will get an actual AI model that is trained on good
[05:38] actual AI model that is trained on good
[05:38] actual AI model that is trained on good topology. I saw a research project
[05:40] topology. I saw a research project
[05:40] topology. I saw a research project online called quad GPT and that is more
[05:43] online called quad GPT and that is more
[05:43] online called quad GPT and that is more like what we want but they have not
[05:45] like what we want but they have not
[05:45] like what we want but they have not released any code for it yet so I cannot
[05:47] released any code for it yet so I cannot
[05:47] released any code for it yet so I cannot test it. From the previews it looks like
[05:50] test it. From the previews it looks like
[05:50] test it. From the previews it looks like something close to what we want. So in
[05:52] something close to what we want. So in
[05:52] something close to what we want. So in theory it should be possible. We will
[05:54] theory it should be possible. We will
[05:54] theory it should be possible. We will see in the future if we get something
[05:56] see in the future if we get something
[05:56] see in the future if we get something like that for free or paid. 10 cent also
[05:58] like that for free or paid. 10 cent also
[05:58] like that for free or paid. 10 cent also has some interesting projects, but the
[06:00] has some interesting projects, but the
[06:00] has some interesting projects, but the license does not cover Europe, so I
[06:03] license does not cover Europe, so I
[06:03] license does not cover Europe, so I cannot use them. For this device, many
[06:05] cannot use them. For this device, many
[06:05] cannot use them. For this device, many of the holes I got on the back were
[06:07] of the holes I got on the back were
[06:07] of the holes I got on the back were caused by the back image because of that
[06:09] caused by the back image because of that
[06:09] caused by the back image because of that grill and because it did not have enough
[06:10] grill and because it did not have enough
[06:10] grill and because it did not have enough geometry, or maybe it was not trained
[06:13] geometry, or maybe it was not trained
[06:13] geometry, or maybe it was not trained well enough to recreate that accurately,
[06:15] well enough to recreate that accurately,
[06:15] well enough to recreate that accurately, even though with some seeds, I got it
[06:17] even though with some seeds, I got it
[06:17] even though with some seeds, I got it right. Then I removed those holes from
[06:19] right. Then I removed those holes from
[06:19] right. Then I removed those holes from the actual image in Photoshop. So now it
[06:22] the actual image in Photoshop. So now it
[06:22] the actual image in Photoshop. So now it has a flat surface and I can add those
[06:24] has a flat surface and I can add those
[06:24] has a flat surface and I can add those holes later in Blender if I need them.
[06:26] holes later in Blender if I need them.
[06:26] holes later in Blender if I need them. And the result looks like this with a
[06:28] And the result looks like this with a
[06:28] And the result looks like this with a much cleaner back view because it did
[06:29] much cleaner back view because it did
[06:29] much cleaner back view because it did not try to generate all that small
[06:31] not try to generate all that small
[06:31] not try to generate all that small geometry and those holes. So the more
[06:33] geometry and those holes. So the more
[06:33] geometry and those holes. So the more details your model has, the more errors
[06:35] details your model has, the more errors
[06:35] details your model has, the more errors it can make when it generates. Maybe try
[06:37] it can make when it generates. Maybe try
[06:38] it can make when it generates. Maybe try to use cleaner 3D looking images with
[06:40] to use cleaner 3D looking images with
[06:40] to use cleaner 3D looking images with simpler surfaces for this workflow. If
[06:42] simpler surfaces for this workflow. If
[06:42] simpler surfaces for this workflow. If you do not have all four views, you can
[06:45] you do not have all four views, you can
[06:45] you do not have all four views, you can turn off the ones you do not have and
[06:47] turn off the ones you do not have and
[06:47] turn off the ones you do not have and leave only the view you want to use,
[06:49] leave only the view you want to use,
[06:49] leave only the view you want to use, like the front view for example. So now
[06:51] like the front view for example. So now
[06:51] like the front view for example. So now I can run it using only that front view.
[06:54] I can run it using only that front view.
[06:54] I can run it using only that front view. But the AI model will invent the sides,
[06:57] But the AI model will invent the sides,
[06:57] But the AI model will invent the sides, the bottom and the back because it does
[06:59] the bottom and the back because it does
[06:59] the bottom and the back because it does not know how thick the model is and so
[07:01] not know how thick the model is and so
[07:01] not know how thick the model is and so on. Now I got the result but we can see
[07:03] on. Now I got the result but we can see
[07:03] on. Now I got the result but we can see that it is a little different. It is a
[07:05] that it is a little different. It is a
[07:06] that it is a little different. It is a much thicker device and it repeated the
[07:08] much thicker device and it repeated the
[07:08] much thicker device and it repeated the front on the back as well. So it is not
[07:10] front on the back as well. So it is not
[07:10] front on the back as well. So it is not bad but we need to try different seeds
[07:12] bad but we need to try different seeds
[07:12] bad but we need to try different seeds and pick one that is closer to what we
[07:14] and pick one that is closer to what we
[07:14] and pick one that is closer to what we imagined. You have less control and give
[07:16] imagined. You have less control and give
[07:16] imagined. You have less control and give the AI more freedom when you use only
[07:18] the AI more freedom when you use only
[07:18] the AI more freedom when you use only one view. You can use upload to upload a
[07:21] one view. You can use upload to upload a
[07:21] one view. You can use upload to upload a new model or pick one from the input
[07:23] new model or pick one from the input
[07:23] new model or pick one from the input folder. I will use this tiki head. Now
[07:26] folder. I will use this tiki head. Now
[07:26] folder. I will use this tiki head. Now the design is clean with no rough
[07:28] the design is clean with no rough
[07:28] the design is clean with no rough textures. So we should get a pretty
[07:30] textures. So we should get a pretty
[07:30] textures. So we should get a pretty clean result, but I did not include the
[07:32] clean result, but I did not include the
[07:32] clean result, but I did not include the sides and back. So it does not know what
[07:34] sides and back. So it does not know what
[07:34] sides and back. So it does not know what those should look like. And this is the
[07:36] those should look like. And this is the
[07:36] those should look like. And this is the result. You can see that the back is not
[07:39] result. You can see that the back is not
[07:39] result. You can see that the back is not that bad, but on top it has some big
[07:41] that bad, but on top it has some big
[07:41] that bad, but on top it has some big holes. From the front, we can still use
[07:44] holes. From the front, we can still use
[07:44] holes. From the front, we can still use it in different projects for rendering,
[07:46] it in different projects for rendering,
[07:46] it in different projects for rendering, but probably not for games or 3D
[07:48] but probably not for games or 3D
[07:48] but probably not for games or 3D printing.
[07:49] printing.
[07:49] printing. Let me move now to the second workflow
[07:51] Let me move now to the second workflow
[07:52] Let me move now to the second workflow which is similar to this one but creates
[07:53] which is similar to this one but creates
[07:54] which is similar to this one but creates more geometry so you can get higher
[07:55] more geometry so you can get higher
[07:55] more geometry so you can get higher quality. I am using the same device for
[07:58] quality. I am using the same device for
[07:58] quality. I am using the same device for this one with all four views enabled.
[08:01] this one with all four views enabled.
[08:01] this one with all four views enabled. What is different here is how many
[08:02] What is different here is how many
[08:02] What is different here is how many triangles it has for the upsample. I
[08:05] triangles it has for the upsample. I
[08:05] triangles it has for the upsample. I actually got better results with this
[08:07] actually got better results with this
[08:07] actually got better results with this size than with a bigger one. So I kept
[08:09] size than with a bigger one. So I kept
[08:09] size than with a bigger one. So I kept this setting and we got our device but
[08:11] this setting and we got our device but
[08:12] this setting and we got our device but it took around three times longer to
[08:14] it took around three times longer to
[08:14] it took around three times longer to generate. You can see in this
[08:16] generate. You can see in this
[08:16] generate. You can see in this information that it has no colors, 21
[08:18] information that it has no colors, 21
[08:18] information that it has no colors, 21 pieces. So it is not one single piece
[08:21] pieces. So it is not one single piece
[08:21] pieces. So it is not one single piece and it has a lot of open edges and
[08:23] and it has a lot of open edges and
[08:23] and it has a lot of open edges and broken edges. So the more triangles it
[08:26] broken edges. So the more triangles it
[08:26] broken edges. So the more triangles it has, the more holes and broken edges it
[08:28] has, the more holes and broken edges it
[08:28] has, the more holes and broken edges it can also have. But visually it can look
[08:31] can also have. But visually it can look
[08:31] can also have. But visually it can look more detailed and it can capture more
[08:33] more detailed and it can capture more
[08:33] more detailed and it can capture more subtle details like smaller lines and
[08:36] subtle details like smaller lines and
[08:36] subtle details like smaller lines and things that were in the original image.
[08:38] things that were in the original image.
[08:38] things that were in the original image. It is still not perfect on the back, but
[08:40] It is still not perfect on the back, but
[08:40] It is still not perfect on the back, but it has nicer edges. So it depends on the
[08:43] it has nicer edges. So it depends on the
[08:43] it has nicer edges. So it depends on the project. Sometimes I use the first
[08:45] project. Sometimes I use the first
[08:45] project. Sometimes I use the first workflow and sometimes I use this one.
[08:47] workflow and sometimes I use this one.
[08:47] workflow and sometimes I use this one. This save 3D Pixaroma node has more
[08:50] This save 3D Pixaroma node has more
[08:50] This save 3D Pixaroma node has more settings. You can center the model if it
[08:52] settings. You can center the model if it
[08:52] settings. You can center the model if it is not centered or you can snap it to
[08:55] is not centered or you can snap it to
[08:55] is not centered or you can snap it to the ground. You can also rotate it. So
[08:57] the ground. You can also rotate it. So
[08:57] the ground. You can also rotate it. So if you see that your models come in with
[08:59] if you see that your models come in with
[08:59] if you see that your models come in with the wrong position, you can adjust that
[09:01] the wrong position, you can adjust that
[09:01] the wrong position, you can adjust that here. Then when you run the workflow, it
[09:04] here. Then when you run the workflow, it
[09:04] here. Then when you run the workflow, it will be saved correctly. I added a front
[09:06] will be saved correctly. I added a front
[09:06] will be saved correctly. I added a front arrow there so you can see what the
[09:08] arrow there so you can see what the
[09:08] arrow there so you can see what the actual front of the scene is and align
[09:10] actual front of the scene is and align
[09:10] actual front of the scene is and align the model correctly. You also have more
[09:12] the model correctly. You also have more
[09:12] the model correctly. You also have more settings here, so you can turn off
[09:14] settings here, so you can turn off
[09:14] settings here, so you can turn off different elements in the preview to
[09:16] different elements in the preview to
[09:16] different elements in the preview to make it easier to work with. You can
[09:18] make it easier to work with. You can
[09:18] make it easier to work with. You can change the background and so on. All my
[09:20] change the background and so on. All my
[09:20] change the background and so on. All my Pixaroma nodes have help. So, if the
[09:23] Pixaroma nodes have help. So, if the
[09:23] Pixaroma nodes have help. So, if the node is selected, you can click the
[09:25] node is selected, you can click the
[09:25] node is selected, you can click the orange question mark and read more about
[09:27] orange question mark and read more about
[09:27] orange question mark and read more about what that node does. And if you still do
[09:29] what that node does. And if you still do
[09:29] what that node does. And if you still do not understand something, you can copy
[09:31] not understand something, you can copy
[09:31] not understand something, you can copy that help text and give it to ChatGpt or
[09:34] that help text and give it to ChatGpt or
[09:34] that help text and give it to ChatGpt or Gemini to explain it to you. Let me move
[09:37] Gemini to explain it to you. Let me move
[09:37] Gemini to explain it to you. Let me move now to the third workflow which lets you
[09:39] now to the third workflow which lets you
[09:39] now to the third workflow which lets you save the model together with the colors.
[09:41] save the model together with the colors.
[09:41] save the model together with the colors. I rarely use this one. It is faster than
[09:44] I rarely use this one. It is faster than
[09:44] I rarely use this one. It is faster than the workflow with textures but slower
[09:46] the workflow with textures but slower
[09:46] the workflow with textures but slower than the previous two workflows. The
[09:49] than the previous two workflows. The
[09:49] than the previous two workflows. The colors can look a little smudged because
[09:51] colors can look a little smudged because
[09:51] colors can look a little smudged because we have triangles and we do not have
[09:53] we have triangles and we do not have
[09:53] we have triangles and we do not have nice loops and clean lines to get smooth
[09:55] nice loops and clean lines to get smooth
[09:55] nice loops and clean lines to get smooth colors on the geometry. So the result
[09:57] colors on the geometry. So the result
[09:57] colors on the geometry. So the result looks like this. You can see it looks a
[09:59] looks like this. You can see it looks a
[09:59] looks like this. You can see it looks a little like a lowquality texture even
[10:02] little like a lowquality texture even
[10:02] little like a lowquality texture even though these are only colors applied to
[10:03] though these are only colors applied to
[10:04] though these are only colors applied to those triangles. And because the
[10:05] those triangles. And because the
[10:06] those triangles. And because the geometry is made from triangles, we do
[10:08] geometry is made from triangles, we do
[10:08] geometry is made from triangles, we do not get those nice clean lines there.
[10:10] not get those nice clean lines there.
[10:10] not get those nice clean lines there. Each color fills one of those triangles,
[10:13] Each color fills one of those triangles,
[10:13] Each color fills one of those triangles, which is why the edges can look jagged.
[10:15] which is why the edges can look jagged.
[10:15] which is why the edges can look jagged. So when I use this workflow, it is
[10:17] So when I use this workflow, it is
[10:18] So when I use this workflow, it is usually when I need the 3D model to
[10:19] usually when I need the 3D model to
[10:20] usually when I need the 3D model to generate a clean render later with flux
[10:21] generate a clean render later with flux
[10:22] generate a clean render later with flux cline, like you will see in a minute.
[10:24] cline, like you will see in a minute.
[10:24] cline, like you will see in a minute. Since the model already has some color
[10:25] Since the model already has some color
[10:26] Since the model already has some color information, I can use that as a base
[10:28] information, I can use that as a base
[10:28] information, I can use that as a base and then create the look I want from it.
[10:30] and then create the look I want from it.
[10:30] and then create the look I want from it. Workflows four and five do not create
[10:33] Workflows four and five do not create
[10:33] Workflows four and five do not create colors. they create textures instead. I
[10:36] colors. they create textures instead. I
[10:36] colors. they create textures instead. I will not show the lowquality version
[10:38] will not show the lowquality version
[10:38] will not show the lowquality version because it is similar to the
[10:39] because it is similar to the
[10:39] because it is similar to the high-quality one, just with a smaller
[10:41] high-quality one, just with a smaller
[10:41] high-quality one, just with a smaller texture size and some different
[10:43] texture size and some different
[10:43] texture size and some different settings. So, if you want a model that
[10:45] settings. So, if you want a model that
[10:45] settings. So, if you want a model that looks more similar to your original
[10:47] looks more similar to your original
[10:47] looks more similar to your original images, this one is the slowest of all,
[10:49] images, this one is the slowest of all,
[10:49] images, this one is the slowest of all, but probably the most accurate, too. I
[10:51] but probably the most accurate, too. I
[10:51] but probably the most accurate, too. I will run this one with this robot. You
[10:53] will run this one with this robot. You
[10:54] will run this one with this robot. You can see I added all four views, so the
[10:56] can see I added all four views, so the
[10:56] can see I added all four views, so the AI does not have to guess what the other
[10:58] AI does not have to guess what the other
[10:58] AI does not have to guess what the other sides look like. In that switch, I have
[11:00] sides look like. In that switch, I have
[11:00] sides look like. In that switch, I have all four views enabled. For the
[11:02] all four views enabled. For the
[11:02] all four views enabled. For the textures, I used the higher quality
[11:05] textures, I used the higher quality
[11:05] textures, I used the higher quality texture option, and it took 2 minutes
[11:07] texture option, and it took 2 minutes
[11:07] texture option, and it took 2 minutes and 41 seconds on my 24 GB VRAMm card.
[11:10] and 41 seconds on my 24 GB VRAMm card.
[11:10] and 41 seconds on my 24 GB VRAMm card. So, the final result looks like this. We
[11:13] So, the final result looks like this. We
[11:13] So, the final result looks like this. We got the model with textures, but we
[11:15] got the model with textures, but we
[11:15] got the model with textures, but we still have some problems with the
[11:16] still have some problems with the
[11:16] still have some problems with the geometry. There are some big holes
[11:18] geometry. There are some big holes
[11:18] geometry. There are some big holes around the neck area and in a few other
[11:20] around the neck area and in a few other
[11:20] around the neck area and in a few other places. That is for this seed at least.
[11:23] places. That is for this seed at least.
[11:23] places. That is for this seed at least. With a different seed, you might get
[11:24] With a different seed, you might get
[11:24] With a different seed, you might get better results, just like with image
[11:26] better results, just like with image
[11:26] better results, just like with image generation. Some seeds simply work
[11:29] generation. Some seeds simply work
[11:29] generation. Some seeds simply work better than others. And if you already
[11:31] better than others. And if you already
[11:31] better than others. And if you already have your own 3D models, whether you
[11:33] have your own 3D models, whether you
[11:33] have your own 3D models, whether you generated them, created them in Blender,
[11:36] generated them, created them in Blender,
[11:36] generated them, created them in Blender, or downloaded them from the internet, it
[11:38] or downloaded them from the internet, it
[11:38] or downloaded them from the internet, it is really easy to get a 3D render from
[11:40] is really easy to get a 3D render from
[11:40] is really easy to get a 3D render from that model using a Flux Client workflow.
[11:43] that model using a Flux Client workflow.
[11:43] that model using a Flux Client workflow. So for this workflow, I will use this
[11:45] So for this workflow, I will use this
[11:45] So for this workflow, I will use this weapon to test it. On the left, you have
[11:48] weapon to test it. On the left, you have
[11:48] weapon to test it. On the left, you have all the AI models you need to download.
[11:50] all the AI models you need to download.
[11:50] all the AI models you need to download. We used them in many previous episodes,
[11:53] We used them in many previous episodes,
[11:53] We used them in many previous episodes, just with a load image node instead of a
[11:55] just with a load image node instead of a
[11:55] just with a load image node instead of a load 3D model node. Now, we are loading
[11:58] load 3D model node. Now, we are loading
[11:58] load 3D model node. Now, we are loading a 3D model. And because I use the load
[12:00] a 3D model. And because I use the load
[12:00] a 3D model. And because I use the load 3D pixarrooma node, I can easily switch
[12:03] 3D pixarrooma node, I can easily switch
[12:03] 3D pixarrooma node, I can easily switch between different views. So I can
[12:04] between different views. So I can
[12:04] between different views. So I can generate an image from the side I want.
[12:07] generate an image from the side I want.
[12:07] generate an image from the side I want. I can also change the size easily from
[12:09] I can also change the size easily from
[12:09] I can also change the size easily from here. And you can use the settings to
[12:11] here. And you can use the settings to
[12:11] here. And you can use the settings to add more sizes. You can see how it
[12:13] add more sizes. You can see how it
[12:13] add more sizes. You can see how it adapts here to get the right size, which
[12:15] adapts here to get the right size, which
[12:15] adapts here to get the right size, which we could not get right in the previous
[12:17] we could not get right in the previous
[12:17] we could not get right in the previous episode with the default nodes. So let's
[12:19] episode with the default nodes. So let's
[12:19] episode with the default nodes. So let's say I will do a square image since most
[12:21] say I will do a square image since most
[12:21] say I will do a square image since most AI models do well with that size. But
[12:23] AI models do well with that size. But
[12:23] AI models do well with that size. But feel free to try the other sizes too.
[12:25] feel free to try the other sizes too.
[12:25] feel free to try the other sizes too. Just make sure that if it is not square,
[12:27] Just make sure that if it is not square,
[12:27] Just make sure that if it is not square, you choose portrait or landscape before
[12:30] you choose portrait or landscape before
[12:30] you choose portrait or landscape before you run it. So I am running the workflow
[12:32] you run it. So I am running the workflow
[12:32] you run it. So I am running the workflow and it takes a few seconds. I put a kind
[12:35] and it takes a few seconds. I put a kind
[12:35] and it takes a few seconds. I put a kind of universal prompt here, but feel free
[12:37] of universal prompt here, but feel free
[12:37] of universal prompt here, but feel free to adapt it for your own subject. And we
[12:39] to adapt it for your own subject. And we
[12:39] to adapt it for your own subject. And we got something like this. And now we can
[12:41] got something like this. And now we can
[12:41] got something like this. And now we can compare. It looks pretty nice with a
[12:43] compare. It looks pretty nice with a
[12:43] compare. It looks pretty nice with a clean design. But I will use the upload
[12:46] clean design. But I will use the upload
[12:46] clean design. But I will use the upload button now because I want to try one
[12:47] button now because I want to try one
[12:47] button now because I want to try one from the output folder that we generated
[12:49] from the output folder that we generated
[12:49] from the output folder that we generated earlier. In the 3D folder, the last one
[12:52] earlier. In the 3D folder, the last one
[12:52] earlier. In the 3D folder, the last one was that robot. So I am sorting them by
[12:55] was that robot. So I am sorting them by
[12:55] was that robot. So I am sorting them by date and I pick the model and now I can
[12:57] date and I pick the model and now I can
[12:57] date and I pick the model and now I can see it here. So I will zoom in a little
[12:59] see it here. So I will zoom in a little
[12:59] see it here. So I will zoom in a little and generate.
[13:01] and generate.
[13:01] and generate. And now we can compare the before and
[13:03] And now we can compare the before and
[13:03] And now we can compare the before and after and see how good this render looks
[13:06] after and see how good this render looks
[13:06] after and see how good this render looks with AI in just around 3 seconds. Just
[13:08] with AI in just around 3 seconds. Just
[13:08] with AI in just around 3 seconds. Just change the prompt if you want different
[13:10] change the prompt if you want different
[13:10] change the prompt if you want different results. Let me try one at an angle. And
[13:13] results. Let me try one at an angle. And
[13:13] results. Let me try one at an angle. And again the result looks pretty good. In
[13:15] again the result looks pretty good. In
[13:15] again the result looks pretty good. In the future I am sure we will get 3D
[13:18] the future I am sure we will get 3D
[13:18] the future I am sure we will get 3D models that already look like these
[13:19] models that already look like these
[13:19] models that already look like these renders but it might still take a while
[13:21] renders but it might still take a while
[13:21] renders but it might still take a while to get the right training. I will also
[13:23] to get the right training. I will also
[13:23] to get the right training. I will also try a bigger one in portrait mode and it
[13:26] try a bigger one in portrait mode and it
[13:26] try a bigger one in portrait mode and it works great each time. And even if it
[13:28] works great each time. And even if it
[13:28] works great each time. And even if it does not just generate again to get a
[13:30] does not just generate again to get a
[13:30] does not just generate again to get a different seed. The problem with this
[13:32] different seed. The problem with this
[13:32] different seed. The problem with this workflow is that if you zoom in too
[13:34] workflow is that if you zoom in too
[13:34] workflow is that if you zoom in too much, it is harder to keep the pose and
[13:37] much, it is harder to keep the pose and
[13:37] much, it is harder to keep the pose and details consistent. So if I arrange it
[13:39] details consistent. So if I arrange it
[13:39] details consistent. So if I arrange it like this and run the workflow for this
[13:42] like this and run the workflow for this
[13:42] like this and run the workflow for this one, it kind of kept it similar, but it
[13:44] one, it kind of kept it similar, but it
[13:44] one, it kind of kept it similar, but it lost the face for this seed. Still, the
[13:46] lost the face for this seed. Still, the
[13:46] lost the face for this seed. Still, the rest is not bad. But I have another
[13:48] rest is not bad. But I have another
[13:48] rest is not bad. But I have another workflow that keeps the angle and
[13:50] workflow that keeps the angle and
[13:50] workflow that keeps the angle and details better, although it is less
[13:52] details better, although it is less
[13:52] details better, although it is less creative. So we usually get a version
[13:54] creative. So we usually get a version
[13:54] creative. So we usually get a version that stays closer to the original image.
[13:57] that stays closer to the original image.
[13:57] that stays closer to the original image. So I zoom in here on the model and
[13:58] So I zoom in here on the model and
[13:58] So I zoom in here on the model and generate again. And we can see it kept
[14:01] generate again. And we can see it kept
[14:01] generate again. And we can see it kept all the details and gave a good result
[14:03] all the details and gave a good result
[14:03] all the details and gave a good result for this seed. But for a different seed,
[14:05] for this seed. But for a different seed,
[14:05] for this seed. But for a different seed, it also kept some imperfections from the
[14:07] it also kept some imperfections from the
[14:07] it also kept some imperfections from the original image. So we can adjust the
[14:09] original image. So we can adjust the
[14:09] original image. So we can adjust the prompt, change the seed, and correct
[14:12] prompt, change the seed, and correct
[14:12] prompt, change the seed, and correct some of those. All that is happening
[14:14] some of those. All that is happening
[14:14] some of those. All that is happening because I reduced the den noiseise to
[14:16] because I reduced the den noiseise to
[14:16] because I reduced the den noiseise to 0.7. So it keeps more from the original
[14:19] 0.7. So it keeps more from the original
[14:19] 0.7. So it keeps more from the original image. You can increase that if you want
[14:21] image. You can increase that if you want
[14:21] image. You can increase that if you want to give it more freedom. And at a value
[14:23] to give it more freedom. And at a value
[14:23] to give it more freedom. And at a value of one, it is basically like the
[14:25] of one, it is basically like the
[14:25] of one, it is basically like the previous workflow I showed which does
[14:27] previous workflow I showed which does
[14:27] previous workflow I showed which does not always keep the angle. And I will
[14:29] not always keep the angle. And I will
[14:29] not always keep the angle. And I will try it with the robot again. For the
[14:31] try it with the robot again. For the
[14:31] try it with the robot again. For the first seed, it kept everything very
[14:34] first seed, it kept everything very
[14:34] first seed, it kept everything very similar, but it also kept some
[14:35] similar, but it also kept some
[14:35] similar, but it also kept some imperfections. For another seed, it lost
[14:38] imperfections. For another seed, it lost
[14:38] imperfections. For another seed, it lost a little from the eye because the other
[14:40] a little from the eye because the other
[14:40] a little from the eye because the other eye was not visible. So maybe it did not
[14:43] eye was not visible. So maybe it did not
[14:43] eye was not visible. So maybe it did not know exactly how the robot face should
[14:45] know exactly how the robot face should
[14:45] know exactly how the robot face should look. For the third seed, it got a
[14:47] look. For the third seed, it got a
[14:47] look. For the third seed, it got a little better result. So play with the
[14:49] little better result. So play with the
[14:49] little better result. So play with the noise, play with the seed, and try
[14:51] noise, play with the seed, and try
[14:52] noise, play with the seed, and try different prompts and eventually you
[14:53] different prompts and eventually you
[14:53] different prompts and eventually you should get something that looks good. So
[14:55] should get something that looks good. So
[14:55] should get something that looks good. So let me go to the first workflow to show
[14:57] let me go to the first workflow to show
[14:57] let me go to the first workflow to show you how I do a simple project. Let's say
[15:00] you how I do a simple project. Let's say
[15:00] you how I do a simple project. Let's say I want a tiki head. I will change the
[15:02] I want a tiki head. I will change the
[15:02] I want a tiki head. I will change the name here to tiki so I can find it
[15:04] name here to tiki so I can find it
[15:04] name here to tiki so I can find it easily later, then generate it to get a
[15:06] easily later, then generate it to get a
[15:06] easily later, then generate it to get a 3D model. And I got something like this.
[15:09] 3D model. And I got something like this.
[15:09] 3D model. And I got something like this. It looks good on the front, but not so
[15:11] It looks good on the front, but not so
[15:11] It looks good on the front, but not so good on the back, but I will use the
[15:12] good on the back, but I will use the
[15:12] good on the back, but I will use the front anyway. Then I go to workflow 6
[15:15] front anyway. Then I go to workflow 6
[15:15] front anyway. Then I go to workflow 6 and I upload that tiki model I just
[15:17] and I upload that tiki model I just
[15:17] and I upload that tiki model I just generated. I zoom in and place it in the
[15:19] generated. I zoom in and place it in the
[15:19] generated. I zoom in and place it in the position I like because if I used only
[15:22] position I like because if I used only
[15:22] position I like because if I used only an image, it would be hard to get the
[15:24] an image, it would be hard to get the
[15:24] an image, it would be hard to get the exact pose I want. But with 3D, I can
[15:27] exact pose I want. But with 3D, I can
[15:27] exact pose I want. But with 3D, I can get exactly that pose. Now, for the
[15:30] get exactly that pose. Now, for the
[15:30] get exactly that pose. Now, for the prompt, since the current one is more
[15:32] prompt, since the current one is more
[15:32] prompt, since the current one is more universal, I want to personalize it to
[15:34] universal, I want to personalize it to
[15:34] universal, I want to personalize it to get better results. So, I mentioned that
[15:36] get better results. So, I mentioned that
[15:36] get better results. So, I mentioned that it is a tiki and that I want it to be
[15:38] it is a tiki and that I want it to be
[15:38] it is a tiki and that I want it to be made from brown orange wood. I remove
[15:41] made from brown orange wood. I remove
[15:41] made from brown orange wood. I remove the previous color information since I
[15:43] the previous color information since I
[15:43] the previous color information since I want that wood look. And then I generate
[15:45] want that wood look. And then I generate
[15:45] want that wood look. And then I generate again and I got this really nice looking
[15:47] again and I got this really nice looking
[15:47] again and I got this really nice looking tiki head on a studio background. It has
[15:50] tiki head on a studio background. It has
[15:50] tiki head on a studio background. It has nice textures and looks better than what
[15:52] nice textures and looks better than what
[15:52] nice textures and looks better than what I could probably do in 3D rendering
[15:54] I could probably do in 3D rendering
[15:54] I could probably do in 3D rendering software. But right now, it has that
[15:56] software. But right now, it has that
[15:56] software. But right now, it has that gray background, so I want something
[15:58] gray background, so I want something
[15:58] gray background, so I want something that fits better. Maybe a jungle
[16:00] that fits better. Maybe a jungle
[16:00] that fits better. Maybe a jungle background instead. And look at this
[16:02] background instead. And look at this
[16:02] background instead. And look at this result. How good it looks. Pretty cool,
[16:04] result. How good it looks. Pretty cool,
[16:04] result. How good it looks. Pretty cool, right? I love it. If I want more similar
[16:07] right? I love it. If I want more similar
[16:07] right? I love it. If I want more similar results, I can use a fixed seed. Then I
[16:10] results, I can use a fixed seed. Then I
[16:10] results, I can use a fixed seed. Then I can change the angle and try again. And
[16:12] can change the angle and try again. And
[16:12] can change the angle and try again. And you can see how similar the result
[16:13] you can see how similar the result
[16:13] you can see how similar the result stays. So if you find a seed that you
[16:15] stays. So if you find a seed that you
[16:15] stays. So if you find a seed that you like, keep that one and just change the
[16:18] like, keep that one and just change the
[16:18] like, keep that one and just change the angle. And you can build on top of that.
[16:20] angle. And you can build on top of that.
[16:20] angle. And you can build on top of that. Maybe I want some ruby eyes now to make
[16:22] Maybe I want some ruby eyes now to make
[16:22] Maybe I want some ruby eyes now to make it more interesting. Even though that
[16:24] it more interesting. Even though that
[16:24] it more interesting. Even though that was not in the original geometry of the
[16:26] was not in the original geometry of the
[16:26] was not in the original geometry of the model, I can still add it. That is one
[16:28] model, I can still add it. That is one
[16:28] model, I can still add it. That is one of the advantages of using AI. And of
[16:30] of the advantages of using AI. And of
[16:30] of the advantages of using AI. And of course, by using different seeds, we get
[16:33] course, by using different seeds, we get
[16:33] course, by using different seeds, we get a lot of new versions. is based on the
[16:35] a lot of new versions. is based on the
[16:35] a lot of new versions. is based on the same idea and we can keep generating
[16:37] same idea and we can keep generating
[16:37] same idea and we can keep generating until we get something we like. It is
[16:39] until we get something we like. It is
[16:39] until we get something we like. It is way faster than doing a full 3D render
[16:42] way faster than doing a full 3D render
[16:42] way faster than doing a full 3D render and you do not need such a powerful GPU
[16:44] and you do not need such a powerful GPU
[16:44] and you do not need such a powerful GPU to run a workflow like this. For the
[16:46] to run a workflow like this. For the
[16:46] to run a workflow like this. For the last one, I will try putting it on a
[16:48] last one, I will try putting it on a
[16:48] last one, I will try putting it on a rock and I got exactly that. It is
[16:51] rock and I got exactly that. It is
[16:51] rock and I got exactly that. It is really fun to play with. Just keep in
[16:53] really fun to play with. Just keep in
[16:53] really fun to play with. Just keep in mind that for people who need perfect 3D
[16:55] mind that for people who need perfect 3D
[16:56] mind that for people who need perfect 3D models, it is not fully there yet, but
[16:58] models, it is not fully there yet, but
[16:58] models, it is not fully there yet, but we are moving in the right direction.
[17:00] we are moving in the right direction.
[17:00] we are moving in the right direction. And that's it for today. Thanks so much
[17:02] And that's it for today. Thanks so much
[17:02] And that's it for today. Thanks so much to all the legends and everyone who
[17:04] to all the legends and everyone who
[17:04] to all the legends and everyone who became a member or donated to support
[17:06] became a member or donated to support
[17:06] became a member or donated to support the channel. I really appreciate it. I
[17:08] the channel. I really appreciate it. I
[17:08] the channel. I really appreciate it. I hope you enjoyed the video. If you did,
[17:11] hope you enjoyed the video. If you did,
[17:11] hope you enjoyed the video. If you did, leave a like and a comment to help the
[17:13] leave a like and a comment to help the
[17:13] leave a like and a comment to help the channel. Thanks for watching. Have a
[17:14] channel. Thanks for watching. Have a
[17:14] channel. Thanks for watching. Have a great day and I'll see you in the next
[17:16] great day and I'll see you in the next
[17:16] great day and I'll see you in the next one.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-7j3d9487` — delete when done._
