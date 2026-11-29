[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-mmxqxng7
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=LDqD9Fp8J6g
- **Title:** ComfyUI Nunchaku Tutorial: Install, Models, and Workflows Explained (Ep02)
- **Uploader:** pixaroma
- **Duration:** 24:14 (1454.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1151 segments (via captions (en, automatic, original))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, original)._

```
[00:00] Are you ready for a new episode? Today I
[00:02] Are you ready for a new episode? Today I
[00:02] Are you ready for a new episode? Today I will talk about Nunchaku. In short,
[00:05] will talk about Nunchaku. In short,
[00:05] will talk about Nunchaku. In short, Nunchaku is a custom node for Comfy UI
[00:08] Nunchaku is a custom node for Comfy UI
[00:08] Nunchaku is a custom node for Comfy UI that allows us to load special Nunchaku
[00:10] that allows us to load special Nunchaku
[00:10] that allows us to load special Nunchaku models that only work with this node.
[00:13] models that only work with this node.
[00:13] models that only work with this node. You might ask, why do we need another
[00:15] You might ask, why do we need another
[00:15] You might ask, why do we need another model type and another node? Well, the
[00:18] model type and another node? Well, the
[00:18] model type and another node? Well, the answer is efficiency. Nunchaku models
[00:21] answer is efficiency. Nunchaku models
[00:21] answer is efficiency. Nunchaku models are heavily optimized to use 4-bit
[00:23] are heavily optimized to use 4-bit
[00:23] are heavily optimized to use 4-bit precision, which means they need much
[00:25] precision, which means they need much
[00:25] precision, which means they need much less VRAM and can run faster while still
[00:28] less VRAM and can run faster while still
[00:28] less VRAM and can run faster while still keeping very good image quality. Think
[00:31] keeping very good image quality. Think
[00:31] keeping very good image quality. Think of it like using a compressed video
[00:33] of it like using a compressed video
[00:33] of it like using a compressed video instead of a RAW file. It looks almost
[00:35] instead of a RAW file. It looks almost
[00:35] instead of a RAW file. It looks almost the same, but it's smaller, lighter, and
[00:37] the same, but it's smaller, lighter, and
[00:38] the same, but it's smaller, lighter, and easier for your GPU to handle. Let's go
[00:40] easier for your GPU to handle. Let's go
[00:40] easier for your GPU to handle. Let's go to the folder where we have Comfy UI
[00:42] to the folder where we have Comfy UI
[00:42] to the folder where we have Comfy UI installed. Check episode 1 if you do not
[00:45] installed. Check episode 1 if you do not
[00:45] installed. Check episode 1 if you do not have Comfy UI installed yet. As you
[00:48] have Comfy UI installed yet. As you
[00:48] have Comfy UI installed yet. As you remember, we are using the easy
[00:50] remember, we are using the easy
[00:50] remember, we are using the easy installer version, which comes with a
[00:52] installer version, which comes with a
[00:52] installer version, which comes with a few extra scripts that let us install
[00:54] few extra scripts that let us install
[00:54] few extra scripts that let us install extra things easily, including the
[00:56] extra things easily, including the
[00:56] extra things easily, including the nunchaku node that we will talk about
[00:58] nunchaku node that we will talk about
[00:58] nunchaku node that we will talk about today. But first, let's update the easy
[01:01] today. But first, let's update the easy
[01:01] today. But first, let's update the easy installer using this bat file. This way,
[01:03] installer using this bat file. This way,
[01:03] installer using this bat file. This way, it has the latest files and everything
[01:05] it has the latest files and everything
[01:05] it has the latest files and everything it needs to get the latest updates for
[01:07] it needs to get the latest updates for
[01:07] it needs to get the latest updates for our Comfy UI. Once you see the message,
[01:10] our Comfy UI. Once you see the message,
[01:10] our Comfy UI. Once you see the message, press any key to exit. Press a key like
[01:13] press any key to exit. Press a key like
[01:13] press any key to exit. Press a key like enter to close that window. Then I want
[01:15] enter to close that window. Then I want
[01:15] enter to close that window. Then I want to update Comfy UI to have access to the
[01:18] to update Comfy UI to have access to the
[01:18] to update Comfy UI to have access to the latest nodes and fixes using this BAT
[01:20] latest nodes and fixes using this BAT
[01:20] latest nodes and fixes using this BAT file. Here it can take from a few
[01:22] file. Here it can take from a few
[01:22] file. Here it can take from a few seconds to a minute or so depending on
[01:24] seconds to a minute or so depending on
[01:24] seconds to a minute or so depending on the update. When it is ready, the
[01:27] the update. When it is ready, the
[01:27] the update. When it is ready, the interface will open. Now I want you to
[01:29] interface will open. Now I want you to
[01:29] interface will open. Now I want you to go to settings using these buttons and
[01:32] go to settings using these buttons and
[01:32] go to settings using these buttons and then go to about to see what version of
[01:34] then go to about to see what version of
[01:34] then go to about to see what version of Comfy UI you have. At the moment of this
[01:36] Comfy UI you have. At the moment of this
[01:36] Comfy UI you have. At the moment of this recording I have this version. Now what
[01:40] recording I have this version. Now what
[01:40] recording I have this version. Now what is important is to check these things
[01:42] is important is to check these things
[01:42] is important is to check these things because Naku needs certain dependencies
[01:44] because Naku needs certain dependencies
[01:44] because Naku needs certain dependencies to work properly. This might change in
[01:46] to work properly. This might change in
[01:46] to work properly. This might change in the future. So check Discord for
[01:48] the future. So check Discord for
[01:48] the future. So check Discord for announcements, but for now you need
[01:51] announcements, but for now you need
[01:51] announcements, but for now you need PyTorch 2.9 and the CUDA version to be
[01:54] PyTorch 2.9 and the CUDA version to be
[01:54] PyTorch 2.9 and the CUDA version to be 13 or newer. If you have an older
[01:57] 13 or newer. If you have an older
[01:57] 13 or newer. If you have an older version of CUDA, update your graphic
[01:59] version of CUDA, update your graphic
[01:59] version of CUDA, update your graphic drivers for your video card. As for the
[02:01] drivers for your video card. As for the
[02:01] drivers for your video card. As for the Comfy UI and PyTorch versions, if you
[02:04] Comfy UI and PyTorch versions, if you
[02:04] Comfy UI and PyTorch versions, if you are using the easy installer, you
[02:06] are using the easy installer, you
[02:06] are using the easy installer, you already should have the right versions
[02:08] already should have the right versions
[02:08] already should have the right versions you need. So it is important to have
[02:10] you need. So it is important to have
[02:10] you need. So it is important to have your driver updated and your video card
[02:13] your driver updated and your video card
[02:13] your driver updated and your video card must support that CUDA 13 version. So
[02:16] must support that CUDA 13 version. So
[02:16] must support that CUDA 13 version. So let's close this window and open the
[02:18] let's close this window and open the
[02:18] let's close this window and open the command window from the taskbar. Then
[02:20] command window from the taskbar. Then
[02:20] command window from the taskbar. Then close that one as well. This way we
[02:22] close that one as well. This way we
[02:22] close that one as well. This way we close Comfy UI. And now we are ready to
[02:25] close Comfy UI. And now we are ready to
[02:25] close Comfy UI. And now we are ready to install Nunchaku. Go to the add-ons
[02:28] install Nunchaku. Go to the add-ons
[02:28] install Nunchaku. Go to the add-ons folder and look for this Nunchaku BAT
[02:30] folder and look for this Nunchaku BAT
[02:30] folder and look for this Nunchaku BAT file. If I open it with Notepad, you can
[02:33] file. If I open it with Notepad, you can
[02:33] file. If I open it with Notepad, you can see it is a script that installs
[02:35] see it is a script that installs
[02:35] see it is a script that installs everything you need. the node, the
[02:37] everything you need. the node, the
[02:37] everything you need. the node, the wheel, and the dependencies nunchaku
[02:40] wheel, and the dependencies nunchaku
[02:40] wheel, and the dependencies nunchaku needs to run. So, let's open that BAT
[02:42] needs to run. So, let's open that BAT
[02:42] needs to run. So, let's open that BAT file. Now, I want you to check here that
[02:44] file. Now, I want you to check here that
[02:44] file. Now, I want you to check here that everything is green and that it says all
[02:46] everything is green and that it says all
[02:46] everything is green and that it says all versions supported. If something is
[02:49] versions supported. If something is
[02:49] versions supported. If something is missing, then either your card does not
[02:51] missing, then either your card does not
[02:51] missing, then either your card does not support it or your drivers are not
[02:53] support it or your drivers are not
[02:53] support it or your drivers are not updated. After the installation, you
[02:56] updated. After the installation, you
[02:56] updated. After the installation, you should see this Nunchaku installation
[02:58] should see this Nunchaku installation
[02:58] should see this Nunchaku installation complete message. Press enter to close
[03:01] complete message. Press enter to close
[03:01] complete message. Press enter to close that window. We can also check what it
[03:03] that window. We can also check what it
[03:03] that window. We can also check what it did. If we go to the Comfy UI folder,
[03:07] did. If we go to the Comfy UI folder,
[03:07] did. If we go to the Comfy UI folder, then go to custom nodes, we now have
[03:09] then go to custom nodes, we now have
[03:09] then go to custom nodes, we now have this folder called Comfy UI Nunchaku.
[03:12] this folder called Comfy UI Nunchaku.
[03:12] this folder called Comfy UI Nunchaku. There is a way to install it from the
[03:14] There is a way to install it from the
[03:14] There is a way to install it from the manager, but you need to know exactly
[03:16] manager, but you need to know exactly
[03:16] manager, but you need to know exactly what versions you have and install a
[03:18] what versions you have and install a
[03:18] what versions you have and install a special wheel file for the versions of
[03:20] special wheel file for the versions of
[03:20] special wheel file for the versions of everything you have installed. That is
[03:22] everything you have installed. That is
[03:22] everything you have installed. That is too complex for beginners and might not
[03:24] too complex for beginners and might not
[03:24] too complex for beginners and might not always work. This solution with the
[03:26] always work. This solution with the
[03:26] always work. This solution with the script created by IVO works much better
[03:28] script created by IVO works much better
[03:28] script created by IVO works much better and faster. You might ask if it is worth
[03:31] and faster. You might ask if it is worth
[03:31] and faster. You might ask if it is worth the trouble installing all this. The
[03:33] the trouble installing all this. The
[03:33] the trouble installing all this. The answer is yes, especially if you have
[03:35] answer is yes, especially if you have
[03:35] answer is yes, especially if you have low VRAM. For example, on an older card,
[03:39] low VRAM. For example, on an older card,
[03:39] low VRAM. For example, on an older card, it took me 3 minutes to generate an
[03:41] it took me 3 minutes to generate an
[03:41] it took me 3 minutes to generate an image and now it generates in about half
[03:43] image and now it generates in about half
[03:43] image and now it generates in about half a minute. The speed boost for some
[03:45] a minute. The speed boost for some
[03:45] a minute. The speed boost for some models can be huge. Now, let's start
[03:48] models can be huge. Now, let's start
[03:48] models can be huge. Now, let's start Comfy UI. You can see when Comfy UI
[03:50] Comfy UI. You can see when Comfy UI
[03:50] Comfy UI. You can see when Comfy UI starts that it shows the new Nunchaku
[03:53] starts that it shows the new Nunchaku
[03:53] starts that it shows the new Nunchaku custom node in the list. After Comfy UI
[03:55] custom node in the list. After Comfy UI
[03:55] custom node in the list. After Comfy UI has started, we can doubleclick on the
[03:57] has started, we can doubleclick on the
[03:58] has started, we can doubleclick on the canvas and search for Nunchaku. Now we
[04:00] canvas and search for Nunchaku. Now we
[04:00] canvas and search for Nunchaku. Now we have a bunch of nodes that we did not
[04:02] have a bunch of nodes that we did not
[04:02] have a bunch of nodes that we did not have before. For example, this nunchaku
[04:05] have before. For example, this nunchaku
[04:05] have before. For example, this nunchaku z image node is the one we will use to
[04:07] z image node is the one we will use to
[04:07] z image node is the one we will use to load a nunchaku z image model. So now
[04:10] load a nunchaku z image model. So now
[04:10] load a nunchaku z image model. So now the nunchaku node works. All we need now
[04:13] the nunchaku node works. All we need now
[04:13] the nunchaku node works. All we need now are workflows and models. You can get
[04:16] are workflows and models. You can get
[04:16] are workflows and models. You can get the workflows for free from discord. You
[04:19] the workflows for free from discord. You
[04:19] the workflows for free from discord. You can find the link on the YouTube header.
[04:21] can find the link on the YouTube header.
[04:21] can find the link on the YouTube header. Click it. Then click on go to site.
[04:24] Click it. Then click on go to site.
[04:24] Click it. Then click on go to site. Accept the invite to the server. And
[04:26] Accept the invite to the server. And
[04:26] Accept the invite to the server. And once you are on the server on the left
[04:28] once you are on the server on the left
[04:28] once you are on the server on the left side you will see categories like comfy
[04:30] side you will see categories like comfy
[04:30] side you will see categories like comfy UI that you can collapse and expand.
[04:33] UI that you can collapse and expand.
[04:33] UI that you can collapse and expand. There is a channel called Pixaroma
[04:35] There is a channel called Pixaroma
[04:35] There is a channel called Pixaroma Workflows where I post workflows for all
[04:37] Workflows where I post workflows for all
[04:37] Workflows where I post workflows for all episodes. As you can see we have a new
[04:40] episodes. As you can see we have a new
[04:40] episodes. As you can see we have a new series here and episode two with Comfy
[04:43] series here and episode two with Comfy
[04:43] series here and episode two with Comfy UI Nunchaku. Let's click on that. This
[04:46] UI Nunchaku. Let's click on that. This
[04:46] UI Nunchaku. Let's click on that. This forum post is where I will add more info
[04:48] forum post is where I will add more info
[04:48] forum post is where I will add more info and updates for this episode and of
[04:50] and updates for this episode and of
[04:50] and updates for this episode and of course the workflows that you can
[04:51] course the workflows that you can
[04:51] course the workflows that you can download for free. You can download
[04:53] download for free. You can download
[04:54] download for free. You can download individual workflows if you want or you
[04:56] individual workflows if you want or you
[04:56] individual workflows if you want or you can download the archive with all the
[04:57] can download the archive with all the
[04:57] can download the archive with all the workflows for this episode. So let's
[05:00] workflows for this episode. So let's
[05:00] workflows for this episode. So let's click on download. This message applies
[05:02] click on download. This message applies
[05:02] click on download. This message applies to all zip files. Inside you will only
[05:05] to all zip files. Inside you will only
[05:05] to all zip files. Inside you will only find workflows. Now I want to go to the
[05:08] find workflows. Now I want to go to the
[05:08] find workflows. Now I want to go to the Comfy UI folder then user then default
[05:11] Comfy UI folder then user then default
[05:12] Comfy UI folder then user then default and finally workflows. This is where we
[05:14] and finally workflows. This is where we
[05:14] and finally workflows. This is where we save that archive. Let's go there
[05:16] save that archive. Let's go there
[05:16] save that archive. Let's go there quickly and extract the archive content.
[05:22] Right click on the archive, choose
[05:24] Right click on the archive, choose
[05:24] Right click on the archive, choose extract all. I will delete these extra
[05:27] extract all. I will delete these extra
[05:27] extract all. I will delete these extra folders because I want everything saved
[05:29] folders because I want everything saved
[05:29] folders because I want everything saved directly inside the workflows folder.
[05:32] directly inside the workflows folder.
[05:32] directly inside the workflows folder. Then click extract. After that, we can
[05:35] Then click extract. After that, we can
[05:35] Then click extract. After that, we can delete the archive. Now we have this EP2
[05:38] delete the archive. Now we have this EP2
[05:38] delete the archive. Now we have this EP2 folder with the workflows inside it that
[05:40] folder with the workflows inside it that
[05:40] folder with the workflows inside it that we can use. Let's go back to Comfy UI.
[05:43] we can use. Let's go back to Comfy UI.
[05:43] we can use. Let's go back to Comfy UI. If we go to workflows, we cannot see
[05:45] If we go to workflows, we cannot see
[05:45] If we go to workflows, we cannot see them yet because Comfy UI was already
[05:48] them yet because Comfy UI was already
[05:48] them yet because Comfy UI was already open. So click on the refresh button.
[05:50] open. So click on the refresh button.
[05:50] open. So click on the refresh button. And now we have this folder. We can open
[05:53] And now we have this folder. We can open
[05:53] And now we have this folder. We can open it. And we have access to the workflows.
[05:55] it. And we have access to the workflows.
[05:56] it. And we have access to the workflows. Let's try one. We will start with Z
[05:58] Let's try one. We will start with Z
[05:58] Let's try one. We will start with Z image first since we talked about it in
[06:00] image first since we talked about it in
[06:00] image first since we talked about it in episode 1. This workflow is very similar
[06:03] episode 1. This workflow is very similar
[06:03] episode 1. This workflow is very similar to what you saw before. If we go to the
[06:06] to what you saw before. If we go to the
[06:06] to what you saw before. If we go to the getting started folder from the first
[06:07] getting started folder from the first
[06:07] getting started folder from the first episode and open workflow 5b, we can
[06:10] episode and open workflow 5b, we can
[06:10] episode and open workflow 5b, we can compare them. They are almost identical
[06:13] compare them. They are almost identical
[06:13] compare them. They are almost identical with a small difference. Now we have
[06:15] with a small difference. Now we have
[06:15] with a small difference. Now we have this nunchaku loader which comes with
[06:17] this nunchaku loader which comes with
[06:17] this nunchaku loader which comes with the nunchaku custom node instead of the
[06:20] the nunchaku custom node instead of the
[06:20] the nunchaku custom node instead of the diffusion model loader that comes with
[06:21] diffusion model loader that comes with
[06:22] diffusion model loader that comes with the comfy UI core nodes. What this
[06:24] the comfy UI core nodes. What this
[06:24] the comfy UI core nodes. What this special node does is allow us to load
[06:26] special node does is allow us to load
[06:26] special node does is allow us to load nunchaku type models just like gguf
[06:29] nunchaku type models just like gguf
[06:29] nunchaku type models just like gguf nodes let us load gguf models. Nunchaku
[06:33] nodes let us load gguf models. Nunchaku
[06:33] nodes let us load gguf models. Nunchaku loads only nunchaku models int4 and fp4
[06:36] loads only nunchaku models int4 and fp4
[06:36] loads only nunchaku models int4 and fp4 types. So let's get the models so we can
[06:39] types. So let's get the models so we can
[06:39] types. So let's get the models so we can test the workflow. In the note, I added
[06:41] test the workflow. In the note, I added
[06:41] test the workflow. In the note, I added some instructions on how to decide which
[06:43] some instructions on how to decide which
[06:43] some instructions on how to decide which model is best for you. You use the FP4
[06:46] model is best for you. You use the FP4
[06:46] model is best for you. You use the FP4 model if you have an RTX 50 series or
[06:49] model if you have an RTX 50 series or
[06:49] model if you have an RTX 50 series or newer card. You use INT4 models if you
[06:52] newer card. You use INT4 models if you
[06:52] newer card. You use INT4 models if you have an RTX 40 series, 30 series, or
[06:55] have an RTX 40 series, 30 series, or
[06:55] have an RTX 40 series, 30 series, or older card. Depending on the model, you
[06:58] older card. Depending on the model, you
[06:58] older card. Depending on the model, you might see a letter R followed by a
[07:01] might see a letter R followed by a
[07:01] might see a letter R followed by a number like R32, R128,
[07:04] number like R32, R128,
[07:04] number like R32, R128, and so on. What you need to know is that
[07:07] and so on. What you need to know is that
[07:07] and so on. What you need to know is that the higher the number, the better the
[07:09] the higher the number, the better the
[07:09] the higher the number, the better the quality. but it uses more VRAMm. This is
[07:13] quality. but it uses more VRAMm. This is
[07:13] quality. but it uses more VRAMm. This is very similar to what we had with GGUF
[07:15] very similar to what we had with GGUF
[07:15] very similar to what we had with GGUF models and Q numbers. Let's click where
[07:17] models and Q numbers. Let's click where
[07:17] models and Q numbers. Let's click where it says here to go to hugging face where
[07:20] it says here to go to hugging face where
[07:20] it says here to go to hugging face where we have the models. You can see that
[07:22] we have the models. You can see that
[07:22] we have the models. You can see that these two have FP4. So those are for 50
[07:25] these two have FP4. So those are for 50
[07:25] these two have FP4. So those are for 50 series cards. These three are INT4
[07:28] series cards. These three are INT4
[07:28] series cards. These three are INT4 models for cards like mine from the RTX
[07:31] models for cards like mine from the RTX
[07:31] models for cards like mine from the RTX 40 series and older video cards. Try all
[07:34] 40 series and older video cards. Try all
[07:34] 40 series and older video cards. Try all of them and see which one you are happy
[07:36] of them and see which one you are happy
[07:36] of them and see which one you are happy with. I will try the biggest one since
[07:38] with. I will try the biggest one since
[07:38] with. I will try the biggest one since my card can handle it. The one with
[07:40] my card can handle it. The one with
[07:40] my card can handle it. The one with R256.
[07:42] R256.
[07:42] R256. I can download it from here. Now go to
[07:44] I can download it from here. Now go to
[07:44] I can download it from here. Now go to Comfy UI, then models, then the
[07:47] Comfy UI, then models, then the
[07:47] Comfy UI, then models, then the diffusion models folder. We already have
[07:49] diffusion models folder. We already have
[07:49] diffusion models folder. We already have the Z image folder from episode 1. If
[07:52] the Z image folder from episode 1. If
[07:52] the Z image folder from episode 1. If not, you can create that folder. Save
[07:54] not, you can create that folder. Save
[07:54] not, you can create that folder. Save the model there. We also need a clip
[07:57] the model there. We also need a clip
[07:57] the model there. We also need a clip model. You might already have it from
[07:58] model. You might already have it from
[07:58] model. You might already have it from the last episode. If not, click here.
[08:02] the last episode. If not, click here.
[08:02] the last episode. If not, click here. Then again, in the models folder, go to
[08:04] Then again, in the models folder, go to
[08:04] Then again, in the models folder, go to the text encoders folder.
[08:07] the text encoders folder.
[08:07] the text encoders folder. You can see I already have it. The last
[08:09] You can see I already have it. The last
[08:09] You can see I already have it. The last one is the VAE file. Again, you should
[08:12] one is the VAE file. Again, you should
[08:12] one is the VAE file. Again, you should have it from episode 1. If not, download
[08:15] have it from episode 1. If not, download
[08:15] have it from episode 1. If not, download it and save it in the VAE folder inside
[08:17] it and save it in the VAE folder inside
[08:17] it and save it in the VAE folder inside models.
[08:20] After the downloads finish, since this
[08:23] After the downloads finish, since this
[08:23] After the downloads finish, since this might take a while, press the R key to
[08:25] might take a while, press the R key to
[08:25] might take a while, press the R key to refresh node definitions. Then, make
[08:27] refresh node definitions. Then, make
[08:27] refresh node definitions. Then, make sure you select the correct models in
[08:29] sure you select the correct models in
[08:29] sure you select the correct models in the nodes, especially if you are using
[08:31] the nodes, especially if you are using
[08:31] the nodes, especially if you are using different models than I am. Now, we can
[08:34] different models than I am. Now, we can
[08:34] different models than I am. Now, we can run the workflow. The first time it
[08:36] run the workflow. The first time it
[08:36] run the workflow. The first time it loads the model, so it is slower. We get
[08:38] loads the model, so it is slower. We get
[08:38] loads the model, so it is slower. We get this cute result with this workflow.
[08:41] this cute result with this workflow.
[08:42] this cute result with this workflow. Let's run it again. The second time is
[08:44] Let's run it again. The second time is
[08:44] Let's run it again. The second time is faster.
[08:46] faster.
[08:46] faster. If we open the console, you can see it
[08:49] If we open the console, you can see it
[08:49] If we open the console, you can see it took less than 4 seconds on my card. If
[08:51] took less than 4 seconds on my card. If
[08:52] took less than 4 seconds on my card. If I run it again, you can see in real time
[08:54] I run it again, you can see in real time
[08:54] I run it again, you can see in real time how long it takes. It is very fast with
[08:57] how long it takes. It is very fast with
[08:57] how long it takes. It is very fast with Nunchaku.
[09:00] Let's close this console and go to the
[09:02] Let's close this console and go to the
[09:02] Let's close this console and go to the 5B workflow that uses the FP8 model with
[09:05] 5B workflow that uses the FP8 model with
[09:05] 5B workflow that uses the FP8 model with a load diffusion node. I will use the
[09:07] a load diffusion node. I will use the
[09:07] a load diffusion node. I will use the same image size for this workflow and
[09:09] same image size for this workflow and
[09:09] same image size for this workflow and the same prompt just to check the speed
[09:12] the same prompt just to check the speed
[09:12] the same prompt just to check the speed difference. The first run is always
[09:14] difference. The first run is always
[09:14] difference. The first run is always slower, but the second run took around 6
[09:17] slower, but the second run took around 6
[09:17] slower, but the second run took around 6 seconds. If we compare that with the
[09:19] seconds. If we compare that with the
[09:19] seconds. If we compare that with the speed of the nunchaku model, it is
[09:21] speed of the nunchaku model, it is
[09:21] speed of the nunchaku model, it is almost 40 to 50% faster. That is why in
[09:25] almost 40 to 50% faster. That is why in
[09:26] almost 40 to 50% faster. That is why in some cases we might want to use
[09:28] some cases we might want to use
[09:28] some cases we might want to use Nunchaku. In terms of quality, it is a
[09:31] Nunchaku. In terms of quality, it is a
[09:31] Nunchaku. In terms of quality, it is a bit hard to tell. In some cases, you
[09:33] bit hard to tell. In some cases, you
[09:33] bit hard to tell. In some cases, you might see slightly lower quality
[09:35] might see slightly lower quality
[09:35] might see slightly lower quality compared to the FP8 model, but in this
[09:38] compared to the FP8 model, but in this
[09:38] compared to the FP8 model, but in this case with the bunny image, I did not see
[09:40] case with the bunny image, I did not see
[09:40] case with the bunny image, I did not see much difference. Test it on your own
[09:43] much difference. Test it on your own
[09:43] much difference. Test it on your own computer and see which one you like
[09:44] computer and see which one you like
[09:44] computer and see which one you like more, FP8, GGUF, or Nunchaku. We saw in
[09:49] more, FP8, GGUF, or Nunchaku. We saw in
[09:49] more, FP8, GGUF, or Nunchaku. We saw in episode 1 how we built this 5B workflow
[09:52] episode 1 how we built this 5B workflow
[09:52] episode 1 how we built this 5B workflow from scratch. To convert it to a
[09:54] from scratch. To convert it to a
[09:54] from scratch. To convert it to a nunchaku workflow, we obviously need the
[09:56] nunchaku workflow, we obviously need the
[09:56] nunchaku workflow, we obviously need the nunchaku custom node and the nunchaku
[09:59] nunchaku custom node and the nunchaku
[09:59] nunchaku custom node and the nunchaku version of the model. In this case, Z
[10:01] version of the model. In this case, Z
[10:01] version of the model. In this case, Z image. It will not work with a normal Z
[10:04] image. It will not work with a normal Z
[10:04] image. It will not work with a normal Z image model. It must be converted
[10:06] image model. It must be converted
[10:06] image model. It must be converted specifically for Nunchaku to get the int
[10:09] specifically for Nunchaku to get the int
[10:09] specifically for Nunchaku to get the int 4 or FP4 version. So, let's delete this
[10:13] 4 or FP4 version. So, let's delete this
[10:13] 4 or FP4 version. So, let's delete this load diffusion model node. Double click
[10:15] load diffusion model node. Double click
[10:15] load diffusion model node. Double click on the canvas. Search for Nunchaku.
[10:18] on the canvas. Search for Nunchaku.
[10:18] on the canvas. Search for Nunchaku. Leave a space. Then add Z. We now have
[10:20] Leave a space. Then add Z. We now have
[10:20] Leave a space. Then add Z. We now have the Nunchaku Z image loader node. From
[10:23] the Nunchaku Z image loader node. From
[10:23] the Nunchaku Z image loader node. From here we can select the Nunchaku model we
[10:26] here we can select the Nunchaku model we
[10:26] here we can select the Nunchaku model we downloaded earlier for my card. This is
[10:29] downloaded earlier for my card. This is
[10:29] downloaded earlier for my card. This is the int 4 version. Then we recreate the
[10:32] the int 4 version. Then we recreate the
[10:32] the int 4 version. Then we recreate the connections. That is all. We now have a
[10:35] connections. That is all. We now have a
[10:35] connections. That is all. We now have a Naku workflow. Pretty easy. Once you
[10:38] Naku workflow. Pretty easy. Once you
[10:38] Naku workflow. Pretty easy. Once you have the Naku node installed, which is
[10:40] have the Naku node installed, which is
[10:40] have the Naku node installed, which is the harder part for most people,
[10:42] the harder part for most people,
[10:42] the harder part for most people, everything else is straightforward. I
[10:45] everything else is straightforward. I
[10:45] everything else is straightforward. I can now run the workflow and it works
[10:47] can now run the workflow and it works
[10:47] can now run the workflow and it works exactly how it should. There are many
[10:49] exactly how it should. There are many
[10:49] exactly how it should. There are many other models that the Nunchaku team has
[10:51] other models that the Nunchaku team has
[10:51] other models that the Nunchaku team has converted to work with Nunchaku so we
[10:53] converted to work with Nunchaku so we
[10:53] converted to work with Nunchaku so we can get that speed boost. For example, I
[10:56] can get that speed boost. For example, I
[10:56] can get that speed boost. For example, I can open a Quen image workflow. The
[10:59] can open a Quen image workflow. The
[10:59] can open a Quen image workflow. The version available at the time I recorded
[11:01] version available at the time I recorded
[11:01] version available at the time I recorded this video is the first version of Quen
[11:03] this video is the first version of Quen
[11:03] this video is the first version of Quen image. Right now, there are newer
[11:05] image. Right now, there are newer
[11:05] image. Right now, there are newer versions, but not for Nunchaku yet, like
[11:08] versions, but not for Nunchaku yet, like
[11:08] versions, but not for Nunchaku yet, like Quen image 2512, which we will probably
[11:11] Quen image 2512, which we will probably
[11:11] Quen image 2512, which we will probably check in future episodes. You can see in
[11:13] check in future episodes. You can see in
[11:13] check in future episodes. You can see in this workflow that we are missing the
[11:15] this workflow that we are missing the
[11:15] this workflow that we are missing the model, but we will download it in a
[11:17] model, but we will download it in a
[11:17] model, but we will download it in a second. This workflow is again very
[11:19] second. This workflow is again very
[11:19] second. This workflow is again very similar to the Z image workflow. It even
[11:21] similar to the Z image workflow. It even
[11:22] similar to the Z image workflow. It even uses very similar sampling. You can see
[11:24] uses very similar sampling. You can see
[11:24] uses very similar sampling. You can see that most of it is the same with only
[11:26] that most of it is the same with only
[11:26] that most of it is the same with only some nodes and settings being different.
[11:29] some nodes and settings being different.
[11:29] some nodes and settings being different. We have a Nunchaku Quen image loader
[11:31] We have a Nunchaku Quen image loader
[11:31] We have a Nunchaku Quen image loader instead. The sampling logic is the same
[11:34] instead. The sampling logic is the same
[11:34] instead. The sampling logic is the same but settings like steps, samplers, and
[11:37] but settings like steps, samplers, and
[11:37] but settings like steps, samplers, and schedulers are different. If you compare
[11:39] schedulers are different. If you compare
[11:39] schedulers are different. If you compare it with Zimage, you can clearly see the
[11:42] it with Zimage, you can clearly see the
[11:42] it with Zimage, you can clearly see the different settings. For the load clip
[11:44] different settings. For the load clip
[11:44] different settings. For the load clip node, we use a different model here with
[11:47] node, we use a different model here with
[11:47] node, we use a different model here with type luminina 2. For Quen image, we use
[11:50] type luminina 2. For Quen image, we use
[11:50] type luminina 2. For Quen image, we use a different text encoder with typew
[11:53] a different text encoder with typew
[11:53] a different text encoder with typew image. For the VAE, again, it is a
[11:57] image. For the VAE, again, it is a
[11:57] image. For the VAE, again, it is a different one specific towen. So, let's
[12:00] different one specific towen. So, let's
[12:00] different one specific towen. So, let's download these new models and test them.
[12:02] download these new models and test them.
[12:02] download these new models and test them. I know there are a lot of models and
[12:04] I know there are a lot of models and
[12:04] I know there are a lot of models and they can take up space on your hard
[12:06] they can take up space on your hard
[12:06] they can take up space on your hard drive. Test them, see how they work, and
[12:08] drive. Test them, see how they work, and
[12:08] drive. Test them, see how they work, and then delete the ones you do not like.
[12:11] then delete the ones you do not like.
[12:11] then delete the ones you do not like. Let's click here to open the hugging
[12:13] Let's click here to open the hugging
[12:13] Let's click here to open the hugging face page where the models are. Just
[12:15] face page where the models are. Just
[12:15] face page where the models are. Just like with the previous models, we have
[12:18] like with the previous models, we have
[12:18] like with the previous models, we have the FP4 versions for those with RTX50
[12:21] the FP4 versions for those with RTX50
[12:21] the FP4 versions for those with RTX50 series cards or newer and the INT4
[12:23] series cards or newer and the INT4
[12:23] series cards or newer and the INT4 versions for RTX 40 series and older
[12:26] versions for RTX 40 series and older
[12:26] versions for RTX 40 series and older Nvidia cards. The numbers with R work
[12:28] Nvidia cards. The numbers with R work
[12:28] Nvidia cards. The numbers with R work the same way. The higher the number, the
[12:31] the same way. The higher the number, the
[12:31] the same way. The higher the number, the better the quality, but it also needs
[12:33] better the quality, but it also needs
[12:33] better the quality, but it also needs more VRAM. There are three versions of
[12:35] more VRAM. There are three versions of
[12:35] more VRAM. There are three versions of this model. There is the full version
[12:38] this model. There is the full version
[12:38] this model. There is the full version which needs more steps. There is version
[12:41] which needs more steps. There is version
[12:41] which needs more steps. There is version 1.0 which needs four steps in K sampler.
[12:45] 1.0 which needs four steps in K sampler.
[12:45] 1.0 which needs four steps in K sampler. And there is version 1.1 which needs
[12:47] And there is version 1.1 which needs
[12:47] And there is version 1.1 which needs eight steps. Size is pretty much the
[12:50] eight steps. Size is pretty much the
[12:50] eight steps. Size is pretty much the same but one needs four steps so it is
[12:52] same but one needs four steps so it is
[12:52] same but one needs four steps so it is faster and the other one needs eight
[12:54] faster and the other one needs eight
[12:54] faster and the other one needs eight steps so it takes longer to generate. I
[12:57] steps so it takes longer to generate. I
[12:57] steps so it takes longer to generate. I will test on my card the one with eight
[12:59] will test on my card the one with eight
[12:59] will test on my card the one with eight steps. If you download a different
[13:01] steps. If you download a different
[13:01] steps. If you download a different version make sure you adapt the steps in
[13:03] version make sure you adapt the steps in
[13:03] version make sure you adapt the steps in K sampler. So let's download it. We
[13:06] K sampler. So let's download it. We
[13:06] K sampler. So let's download it. We place it in the diffusion models folder.
[13:08] place it in the diffusion models folder.
[13:08] place it in the diffusion models folder. Since this is a different model, let's
[13:10] Since this is a different model, let's
[13:10] Since this is a different model, let's make a folder called Quen so we stay
[13:13] make a folder called Quen so we stay
[13:13] make a folder called Quen so we stay organized and place the model inside
[13:15] organized and place the model inside
[13:15] organized and place the model inside that folder. Next, we need the text
[13:18] that folder. Next, we need the text
[13:18] that folder. Next, we need the text encoder.
[13:20] encoder.
[13:20] encoder. You can see here there are two versions,
[13:22] You can see here there are two versions,
[13:22] You can see here there are two versions, but one of them is quite big. So, I
[13:24] but one of them is quite big. So, I
[13:24] but one of them is quite big. So, I choose the small one in this case. It
[13:26] choose the small one in this case. It
[13:26] choose the small one in this case. It says clip here, but I will edit that
[13:28] says clip here, but I will edit that
[13:28] says clip here, but I will edit that after I finish recording. Back in the
[13:31] after I finish recording. Back in the
[13:31] after I finish recording. Back in the day, we only had one folder called clip
[13:33] day, we only had one folder called clip
[13:33] day, we only had one folder called clip where we placed clip models and text
[13:35] where we placed clip models and text
[13:35] where we placed clip models and text encoders. Now, we also have a text
[13:38] encoders. Now, we also have a text
[13:38] encoders. Now, we also have a text encoders folder, but many models still
[13:40] encoders folder, but many models still
[13:40] encoders folder, but many models still work in both folders. So, let's download
[13:43] work in both folders. So, let's download
[13:43] work in both folders. So, let's download it. Go to the models folder, and you can
[13:45] it. Go to the models folder, and you can
[13:45] it. Go to the models folder, and you can see this was the old folder, and now we
[13:48] see this was the old folder, and now we
[13:48] see this was the old folder, and now we also have the text encoders folder. We
[13:50] also have the text encoders folder. We
[13:50] also have the text encoders folder. We can place the model there. The last
[13:52] can place the model there. The last
[13:52] can place the model there. The last model we need is the VAE. We can
[13:55] model we need is the VAE. We can
[13:55] model we need is the VAE. We can download it from here. Again, go to the
[13:58] download it from here. Again, go to the
[13:58] download it from here. Again, go to the models folder and place it in the VAE
[14:00] models folder and place it in the VAE
[14:00] models folder and place it in the VAE folder. Now, we have everything we need.
[14:03] folder. Now, we have everything we need.
[14:03] folder. Now, we have everything we need. We just wait for the downloads to
[14:05] We just wait for the downloads to
[14:05] We just wait for the downloads to finish. Then press the R key to refresh
[14:07] finish. Then press the R key to refresh
[14:08] finish. Then press the R key to refresh node definitions. After that, we select
[14:10] node definitions. After that, we select
[14:10] node definitions. After that, we select the models we downloaded in the nodes.
[14:13] the models we downloaded in the nodes.
[14:13] the models we downloaded in the nodes. In my case, it is the quenantint 4
[14:15] In my case, it is the quenantint 4
[14:15] In my case, it is the quenantint 4 model. You can see in the name it says
[14:18] model. You can see in the name it says
[14:18] model. You can see in the name it says eight steps. So I also set eight steps
[14:21] eight steps. So I also set eight steps
[14:21] eight steps. So I also set eight steps here. If you use the four-step version,
[14:23] here. If you use the four-step version,
[14:24] here. If you use the four-step version, you adapt that value. Then for clip, we
[14:27] you adapt that value. Then for clip, we
[14:27] you adapt that value. Then for clip, we select the correct one for this
[14:28] select the correct one for this
[14:28] select the correct one for this workflow. And we do the same for the VAE
[14:31] workflow. And we do the same for the VAE
[14:31] workflow. And we do the same for the VAE model. Now that everything is set, let's
[14:34] model. Now that everything is set, let's
[14:34] model. Now that everything is set, let's test the workflow. For me, this Quen
[14:37] test the workflow. For me, this Quen
[14:37] test the workflow. For me, this Quen model loaded the slowest the first time
[14:39] model loaded the slowest the first time
[14:39] model loaded the slowest the first time compared to the others, but after that,
[14:41] compared to the others, but after that,
[14:41] compared to the others, but after that, it was much faster. This is the result.
[14:44] it was much faster. This is the result.
[14:44] it was much faster. This is the result. This version of Quen image, as I said,
[14:46] This version of Quen image, as I said,
[14:46] This version of Quen image, as I said, is the first one. It is good for
[14:49] is the first one. It is good for
[14:49] is the first one. It is good for illustration and all kinds of stylized
[14:51] illustration and all kinds of stylized
[14:51] illustration and all kinds of stylized content, but not so good for realism.
[14:53] content, but not so good for realism.
[14:53] content, but not so good for realism. For realism, Z image is better. In terms
[14:56] For realism, Z image is better. In terms
[14:56] For realism, Z image is better. In terms of speed, it takes around 9 to 10
[14:59] of speed, it takes around 9 to 10
[14:59] of speed, it takes around 9 to 10 seconds on my card to generate an image.
[15:02] seconds on my card to generate an image.
[15:02] seconds on my card to generate an image. One thing I really like about the Quen
[15:03] One thing I really like about the Quen
[15:03] One thing I really like about the Quen model is that I can do full HD images
[15:06] model is that I can do full HD images
[15:06] model is that I can do full HD images and the speed is not affected that much
[15:08] and the speed is not affected that much
[15:08] and the speed is not affected that much unlike other models when you go to
[15:09] unlike other models when you go to
[15:09] unlike other models when you go to bigger image sizes. Some models cannot
[15:12] bigger image sizes. Some models cannot
[15:12] bigger image sizes. Some models cannot even handle sizes that large. So in
[15:15] even handle sizes that large. So in
[15:15] even handle sizes that large. So in about 15 seconds I can get a full HD
[15:18] about 15 seconds I can get a full HD
[15:18] about 15 seconds I can get a full HD image with nice clean details, maybe a
[15:21] image with nice clean details, maybe a
[15:21] image with nice clean details, maybe a bit too clean, which is why some people
[15:23] bit too clean, which is why some people
[15:23] bit too clean, which is why some people prefer Zimage for realism. But for
[15:26] prefer Zimage for realism. But for
[15:26] prefer Zimage for realism. But for illustrations, this might be exactly
[15:28] illustrations, this might be exactly
[15:28] illustrations, this might be exactly what you need. Right now for height
[15:32] what you need. Right now for height
[15:32] what you need. Right now for height because it uses multiples of 16 we
[15:34] because it uses multiples of 16 we
[15:34] because it uses multiples of 16 we cannot get exactly 1080. So we can add a
[15:37] cannot get exactly 1080. So we can add a
[15:37] cannot get exactly 1080. So we can add a node like image crop and place that node
[15:40] node like image crop and place that node
[15:40] node like image crop and place that node between the VAE decode node and the save
[15:42] between the VAE decode node and the save
[15:42] between the VAE decode node and the save image node. Now we can set the exact
[15:45] image node. Now we can set the exact
[15:45] image node. Now we can set the exact full HD size we want. So it fits better
[15:48] full HD size we want. So it fits better
[15:48] full HD size we want. So it fits better with other workflows like image to video
[15:50] with other workflows like image to video
[15:50] with other workflows like image to video and similar ones. If I run it now, you
[15:53] and similar ones. If I run it now, you
[15:53] and similar ones. If I run it now, you can see we get exactly the size we
[15:55] can see we get exactly the size we
[15:55] can see we get exactly the size we wanted even though we cropped 8 pixels.
[15:58] wanted even though we cropped 8 pixels.
[15:58] wanted even though we cropped 8 pixels. Let's go to workflows again and try
[16:00] Let's go to workflows again and try
[16:00] Let's go to workflows again and try another nunchaku workflow. This time for
[16:03] another nunchaku workflow. This time for
[16:03] another nunchaku workflow. This time for the flux model. At the moment of this
[16:05] the flux model. At the moment of this
[16:05] the flux model. At the moment of this recording, there is a flux version 2
[16:08] recording, there is a flux version 2
[16:08] recording, there is a flux version 2 model, but there is no nunchaku version
[16:10] model, but there is no nunchaku version
[16:10] model, but there is no nunchaku version for it yet. That is why in this episode
[16:13] for it yet. That is why in this episode
[16:13] for it yet. That is why in this episode I show you version one dev. The workflow
[16:16] I show you version one dev. The workflow
[16:16] I show you version one dev. The workflow is again similar to the others we used.
[16:18] is again similar to the others we used.
[16:18] is again similar to the others we used. I tried not to make it too complex yet.
[16:21] I tried not to make it too complex yet.
[16:21] I tried not to make it too complex yet. Just one or two nodes changed. If we
[16:23] Just one or two nodes changed. If we
[16:23] Just one or two nodes changed. If we look at the previous workflow, we had a
[16:25] look at the previous workflow, we had a
[16:26] look at the previous workflow, we had a nunchaku quen loader. The node has the
[16:28] nunchaku quen loader. The node has the
[16:28] nunchaku quen loader. The node has the model name in the title. If we go to Z
[16:31] model name in the title. If we go to Z
[16:31] model name in the title. If we go to Z image, it is the same. So, it is easy to
[16:33] image, it is the same. So, it is easy to
[16:33] image, it is the same. So, it is easy to remember. If we look at the flux model,
[16:36] remember. If we look at the flux model,
[16:36] remember. If we look at the flux model, we now have the Nunchaku Flux Loader.
[16:39] we now have the Nunchaku Flux Loader.
[16:39] we now have the Nunchaku Flux Loader. So, let's go and get the models. Same
[16:41] So, let's go and get the models. Same
[16:41] So, let's go and get the models. Same naming convention as the others.
[16:44] naming convention as the others.
[16:44] naming convention as the others. We have the FP4 version for those with
[16:46] We have the FP4 version for those with
[16:46] We have the FP4 version for those with RTX 50 series cards. By the way, the IN4
[16:50] RTX 50 series cards. By the way, the IN4
[16:50] RTX 50 series cards. By the way, the IN4 version should also work on 50 series
[16:52] version should also work on 50 series
[16:52] version should also work on 50 series cards, but you should get better speed
[16:55] cards, but you should get better speed
[16:55] cards, but you should get better speed with FP4 from what I know. Then we have
[16:58] with FP4 from what I know. Then we have
[16:58] with FP4 from what I know. Then we have the IN4 model for RTX 40 series or older
[17:01] the IN4 model for RTX 40 series or older
[17:01] the IN4 model for RTX 40 series or older cards. I will download this one since I
[17:03] cards. I will download this one since I
[17:03] cards. I will download this one since I have a 40 series card. Now we go to
[17:06] have a 40 series card. Now we go to
[17:06] have a 40 series card. Now we go to models, then diffusion models. As you
[17:09] models, then diffusion models. As you
[17:09] models, then diffusion models. As you saw, all the image generation models
[17:12] saw, all the image generation models
[17:12] saw, all the image generation models from this episode go into the diffusion
[17:14] from this episode go into the diffusion
[17:14] from this episode go into the diffusion models folder. Here I will create a
[17:16] models folder. Here I will create a
[17:16] models folder. Here I will create a folder called flux to stay organized and
[17:19] folder called flux to stay organized and
[17:19] folder called flux to stay organized and save the model there.
[17:21] save the model there.
[17:21] save the model there. For the clip loader, we actually need a
[17:24] For the clip loader, we actually need a
[17:24] For the clip loader, we actually need a double one called dual clip loader.
[17:27] double one called dual clip loader.
[17:27] double one called dual clip loader. There is a normal version and a GGUF
[17:29] There is a normal version and a GGUF
[17:29] There is a normal version and a GGUF version. In this workflow, I use the
[17:32] version. In this workflow, I use the
[17:32] version. In this workflow, I use the GGUF version, so you can switch to
[17:34] GGUF version, so you can switch to
[17:34] GGUF version, so you can switch to smaller models if your card cannot
[17:36] smaller models if your card cannot
[17:36] smaller models if your card cannot handle the larger ones. For the first
[17:38] handle the larger ones. For the first
[17:38] handle the larger ones. For the first model, I have enough VRAM, so I will use
[17:41] model, I have enough VRAM, so I will use
[17:41] model, I have enough VRAM, so I will use the Q8 version. You can click here and
[17:44] the Q8 version. You can click here and
[17:44] the Q8 version. You can click here and see multiple versions with different
[17:46] see multiple versions with different
[17:46] see multiple versions with different sizes. The smaller the Q version, the
[17:49] sizes. The smaller the Q version, the
[17:49] sizes. The smaller the Q version, the less capable it is. I will download the
[17:51] less capable it is. I will download the
[17:51] less capable it is. I will download the Q8 version. Since this is a text
[17:54] Q8 version. Since this is a text
[17:54] Q8 version. Since this is a text encoder, we place it in the text
[17:56] encoder, we place it in the text
[17:56] encoder, we place it in the text encoders folder.
[17:59] encoders folder.
[17:59] encoders folder. Then we need another smaller one called
[18:01] Then we need another smaller one called
[18:01] Then we need another smaller one called clip L and we save it in the same
[18:03] clip L and we save it in the same
[18:03] clip L and we save it in the same folder. Flux uses two text encoders
[18:06] folder. Flux uses two text encoders
[18:06] folder. Flux uses two text encoders because it combines clip L, which is
[18:09] because it combines clip L, which is
[18:09] because it combines clip L, which is strong at style and visual keywords,
[18:11] strong at style and visual keywords,
[18:11] strong at style and visual keywords, with T5, which is strong at deeper
[18:13] with T5, which is strong at deeper
[18:13] with T5, which is strong at deeper language understanding and longer
[18:15] language understanding and longer
[18:15] language understanding and longer prompts. Merging both embeddings gives
[18:18] prompts. Merging both embeddings gives
[18:18] prompts. Merging both embeddings gives more accurate and more controllable
[18:20] more accurate and more controllable
[18:20] more accurate and more controllable generations. The last model we need is
[18:22] generations. The last model we need is
[18:22] generations. The last model we need is the VAE for Flux. By now, you know what
[18:25] the VAE for Flux. By now, you know what
[18:25] the VAE for Flux. By now, you know what flux means. It appeared when Flux was
[18:27] flux means. It appeared when Flux was
[18:27] flux means. It appeared when Flux was released, and more models have been
[18:29] released, and more models have been
[18:29] released, and more models have been using it since then. This is one of the
[18:31] using it since then. This is one of the
[18:31] using it since then. This is one of the advantages of having split models
[18:33] advantages of having split models
[18:33] advantages of having split models instead of everything in one file. You
[18:36] instead of everything in one file. You
[18:36] instead of everything in one file. You can use the same VAE with multiple
[18:38] can use the same VAE with multiple
[18:38] can use the same VAE with multiple workflows if it is compatible. In this
[18:40] workflows if it is compatible. In this
[18:40] workflows if it is compatible. In this case, we use it both with Z image and
[18:43] case, we use it both with Z image and
[18:43] case, we use it both with Z image and with Flux. Now wait for the models to
[18:45] with Flux. Now wait for the models to
[18:46] with Flux. Now wait for the models to finish downloading. Then press the R key
[18:48] finish downloading. Then press the R key
[18:48] finish downloading. Then press the R key to refresh node definitions.
[18:51] to refresh node definitions.
[18:51] to refresh node definitions. Select the model you downloaded. I have
[18:53] Select the model you downloaded. I have
[18:53] Select the model you downloaded. I have the INT4 version for my card. And you
[18:56] the INT4 version for my card. And you
[18:56] the INT4 version for my card. And you can see how easy it is to find now that
[18:58] can see how easy it is to find now that
[18:58] can see how easy it is to find now that everything is organized in folders. Then
[19:00] everything is organized in folders. Then
[19:00] everything is organized in folders. Then we select the T5 model and of course the
[19:03] we select the T5 model and of course the
[19:03] we select the T5 model and of course the clip L model. Make sure the type is set
[19:06] clip L model. Make sure the type is set
[19:06] clip L model. Make sure the type is set to flux. What is different here is that
[19:09] to flux. What is different here is that
[19:09] to flux. What is different here is that we have a node called flux guidance.
[19:11] we have a node called flux guidance.
[19:11] we have a node called flux guidance. This node controls how strongly flux
[19:13] This node controls how strongly flux
[19:14] This node controls how strongly flux follows your prompt. Higher values mean
[19:16] follows your prompt. Higher values mean
[19:16] follows your prompt. Higher values mean stricter prompt adherence and lower
[19:18] stricter prompt adherence and lower
[19:18] stricter prompt adherence and lower values give more freedom. Keep it
[19:21] values give more freedom. Keep it
[19:21] values give more freedom. Keep it somewhere between two and five, but most
[19:23] somewhere between two and five, but most
[19:23] somewhere between two and five, but most of the time I use 3.5 as a default. The
[19:27] of the time I use 3.5 as a default. The
[19:27] of the time I use 3.5 as a default. The settings are also different here. We use
[19:29] settings are also different here. We use
[19:29] settings are also different here. We use more steps compared to other workflows,
[19:31] more steps compared to other workflows,
[19:31] more steps compared to other workflows, but around 20 to 35 steps are usually
[19:34] but around 20 to 35 steps are usually
[19:34] but around 20 to 35 steps are usually fine depending on the image. Sometimes
[19:37] fine depending on the image. Sometimes
[19:37] fine depending on the image. Sometimes you can go lower for certain types of
[19:39] you can go lower for certain types of
[19:39] you can go lower for certain types of images. It is a bit random. If the image
[19:42] images. It is a bit random. If the image
[19:42] images. It is a bit random. If the image looks a little blurry, I usually
[19:44] looks a little blurry, I usually
[19:44] looks a little blurry, I usually increase it to around 30 or 35 steps.
[19:48] increase it to around 30 or 35 steps.
[19:48] increase it to around 30 or 35 steps. This is the resulting image generated
[19:49] This is the resulting image generated
[19:50] This is the resulting image generated with Flux. Let's generate a few more
[19:52] with Flux. Let's generate a few more
[19:52] with Flux. Let's generate a few more times to see how long it takes. On my
[19:54] times to see how long it takes. On my
[19:54] times to see how long it takes. On my card with the models I used, it takes
[19:57] card with the models I used, it takes
[19:57] card with the models I used, it takes around 7 to 8 seconds per image.
[20:00] around 7 to 8 seconds per image.
[20:00] around 7 to 8 seconds per image. I want to compare one more thing using
[20:02] I want to compare one more thing using
[20:02] I want to compare one more thing using these three workflows, Zimage, the Quen
[20:05] these three workflows, Zimage, the Quen
[20:05] these three workflows, Zimage, the Quen workflow, and Flux 1Dev. I will leave
[20:08] workflow, and Flux 1Dev. I will leave
[20:08] workflow, and Flux 1Dev. I will leave the seed set to random for all of them,
[20:10] the seed set to random for all of them,
[20:10] the seed set to random for all of them, and I will use this prompt portrait of a
[20:13] and I will use this prompt portrait of a
[20:13] and I will use this prompt portrait of a white cat with a black hat in the
[20:14] white cat with a black hat in the
[20:14] white cat with a black hat in the forest. You can see that each time I run
[20:17] forest. You can see that each time I run
[20:17] forest. You can see that each time I run the workflow, I get a random seed, but
[20:19] the workflow, I get a random seed, but
[20:19] the workflow, I get a random seed, but some models show more variation in the
[20:21] some models show more variation in the
[20:21] some models show more variation in the generated images than others. For
[20:24] generated images than others. For
[20:24] generated images than others. For example, no matter how many seeds I try,
[20:27] example, no matter how many seeds I try,
[20:27] example, no matter how many seeds I try, the results can look kind of similar.
[20:29] the results can look kind of similar.
[20:29] the results can look kind of similar. That can help if you want more
[20:30] That can help if you want more
[20:30] That can help if you want more consistent results, but sometimes you
[20:33] consistent results, but sometimes you
[20:33] consistent results, but sometimes you want a different seed to give you
[20:34] want a different seed to give you
[20:34] want a different seed to give you something clearly different. You cannot
[20:37] something clearly different. You cannot
[20:37] something clearly different. You cannot really get that unless you also change
[20:39] really get that unless you also change
[20:39] really get that unless you also change the prompt each time to describe exactly
[20:41] the prompt each time to describe exactly
[20:41] the prompt each time to describe exactly what you want. That is how you get more
[20:44] what you want. That is how you get more
[20:44] what you want. That is how you get more variation in the results.
[20:46] variation in the results.
[20:46] variation in the results. Let's also test the Quen image model.
[20:49] Let's also test the Quen image model.
[20:49] Let's also test the Quen image model. Just like Z image, you do not get much
[20:52] Just like Z image, you do not get much
[20:52] Just like Z image, you do not get much variation from different seeds with this
[20:54] variation from different seeds with this
[20:54] variation from different seeds with this model either. To get real variation, you
[20:57] model either. To get real variation, you
[20:57] model either. To get real variation, you need to change the prompt, not just the
[20:59] need to change the prompt, not just the
[20:59] need to change the prompt, not just the seed. But the flux model is different.
[21:02] seed. But the flux model is different.
[21:02] seed. But the flux model is different. Here we get much more variety. Sometimes
[21:05] Here we get much more variety. Sometimes
[21:05] Here we get much more variety. Sometimes the cat looks different, sometimes the
[21:07] the cat looks different, sometimes the
[21:07] the cat looks different, sometimes the hat changes, and so on. From all the
[21:10] hat changes, and so on. From all the
[21:10] hat changes, and so on. From all the workflows tested in this episode, Z
[21:12] workflows tested in this episode, Z
[21:12] workflows tested in this episode, Z image was the fastest, followed by Flux,
[21:14] image was the fastest, followed by Flux,
[21:14] image was the fastest, followed by Flux, and the slowest for me was Quen. But
[21:17] and the slowest for me was Quen. But
[21:17] and the slowest for me was Quen. But again, if you use smaller models, the
[21:19] again, if you use smaller models, the
[21:19] again, if you use smaller models, the results and the speed can change.
[21:22] results and the speed can change.
[21:22] results and the speed can change. I almost forgot to tell you, if you get
[21:25] I almost forgot to tell you, if you get
[21:25] I almost forgot to tell you, if you get results like this with the flux model,
[21:27] results like this with the flux model,
[21:27] results like this with the flux model, it usually means your video card is
[21:29] it usually means your video card is
[21:29] it usually means your video card is using a different data type. You have
[21:31] using a different data type. You have
[21:31] using a different data type. You have two options here. On my newer PC, it
[21:34] two options here. On my newer PC, it
[21:34] two options here. On my newer PC, it works fine with Bflat 16, but on an
[21:37] works fine with Bflat 16, but on an
[21:37] works fine with Bflat 16, but on an older PC, it only works with float 16
[21:40] older PC, it only works with float 16
[21:40] older PC, it only works with float 16 instead. So, if you get this kind of
[21:42] instead. So, if you get this kind of
[21:42] instead. So, if you get this kind of image error, try switching to the other
[21:44] image error, try switching to the other
[21:44] image error, try switching to the other data type. Sometimes you can also get
[21:47] data type. Sometimes you can also get
[21:47] data type. Sometimes you can also get similar issues if you use the wrong
[21:49] similar issues if you use the wrong
[21:49] similar issues if you use the wrong model combinations, for example, a wrong
[21:51] model combinations, for example, a wrong
[21:51] model combinations, for example, a wrong VAE.
[21:53] VAE.
[21:53] VAE. I compared 20 different generations with
[21:55] I compared 20 different generations with
[21:56] I compared 20 different generations with each workflow. Here on top, you have the
[21:58] each workflow. Here on top, you have the
[21:58] each workflow. Here on top, you have the prompt and on the bottom the model I
[22:00] prompt and on the bottom the model I
[22:00] prompt and on the bottom the model I used. I will leave you with a song while
[22:03] used. I will leave you with a song while
[22:03] used. I will leave you with a song while you watch it.
[22:05] you watch it.
[22:05] you watch it. >> After you watch the long episode one for
[22:07] >> After you watch the long episode one for
[22:07] >> After you watch the long episode one for this new series,
[22:09] this new series,
[22:09] this new series, I hope you learned some basis to come
[22:11] I hope you learned some basis to come
[22:11] I hope you learned some basis to come for UI. Made it feel less scary.
[22:15] for UI. Made it feel less scary.
[22:15] for UI. Made it feel less scary. Now you see the layout. You know [music]
[22:17] Now you see the layout. You know [music]
[22:17] Now you see the layout. You know [music] the flow. You [singing] know what
[22:18] the flow. You [singing] know what
[22:18] the flow. You [singing] know what connects. It's nose and wires, but it's
[22:20] connects. It's nose and wires, but it's
[22:20] connects. It's nose and wires, but it's really just steps. No stress. No stress.
[22:23] really just steps. No stress. No stress.
[22:23] really just steps. No stress. No stress. No stress. [music and singing]
[22:26] No stress. [music and singing]
[22:26] No stress. [music and singing] In today's episode, we talked about new
[22:28] In today's episode, we talked about new
[22:28] In today's episode, we talked about new chakos [music] and new chak models. how
[22:30] chakos [music] and new chak models. how
[22:30] chakos [music] and new chak models. how they move, what they do. Keep it clean,
[22:32] they move, what they do. Keep it clean,
[22:32] they move, what they do. Keep it clean, keep it logical. We tested three
[22:33] keep it logical. We tested three
[22:34] keep it logical. We tested three different workflows, three different
[22:35] different workflows, three different
[22:35] different workflows, three different models. [music] Same goal, different
[22:36] models. [music] Same goal, different
[22:36] models. [music] Same goal, different setups, different output. Why we did
[22:39] setups, different output. Why we did
[22:39] setups, different output. Why we did that? Because we [music] can and because
[22:41] that? Because we [music] can and because
[22:41] that? Because we [music] can and because we can learn new things, learn something
[22:44] we can learn new things, learn something
[22:44] we can learn new things, learn something new every day. So use the one that
[22:46] new every day. So use the one that
[22:46] new every day. So use the one that generates the best images for what you
[22:48] generates the best images for what you
[22:48] generates the best images for what you need. [music] It might be Z image. It
[22:51] need. [music] It might be Z image. It
[22:51] need. [music] It might be Z image. It might be flux. It depends on your taste.
[22:54] might be flux. It depends on your taste.
[22:54] might be flux. It depends on your taste. And remember this rule. Yeah, it
[22:55] And remember this rule. Yeah, it
[22:55] And remember this rule. Yeah, it matters. Don't ignore it. New chocolate
[22:58] matters. Don't ignore it. New chocolate
[22:58] matters. Don't ignore it. New chocolate only load model
[23:02] [music]
[23:03] [music]
[23:03] [music] only model
[23:07] only model
[23:07] only model [music]
[23:09] [music]
[23:09] [music] only load. If it won't load, if it won't
[23:11] only load. If it won't load, if it won't
[23:11] only load. If it won't load, if it won't run, if it's acting [music] brand new,
[23:13] run, if it's acting [music] brand new,
[23:13] run, if it's acting [music] brand new, check the model [singing] type first.
[23:14] check the model [singing] type first.
[23:14] check the model [singing] type first. That's the number one clue. Of course,
[23:16] That's the number one clue. Of course,
[23:16] That's the number one clue. Of course, we got the real on that Bruce Lee used
[23:18] we got the real on that Bruce Lee used
[23:18] we got the real on that Bruce Lee used [music] back in the day. But we talking
[23:19] [music] back in the day. But we talking
[23:19] [music] back in the day. But we talking come for you. I know this. Okay, this is
[23:21] come for you. I know this. Okay, this is
[23:21] come for you. I know this. Okay, this is workflow kung fu clean moves, [music] no
[23:23] workflow kung fu clean moves, [music] no
[23:24] workflow kung fu clean moves, [music] no drama. Click it connected. Then you hit
[23:26] drama. Click it connected. Then you hit
[23:26] drama. Click it connected. Then you hit Runners Karma. Hope you learn something
[23:27] Runners Karma. Hope you learn something
[23:27] Runners Karma. Hope you learn something new with each [music and singing]
[23:28] new with each [music and singing]
[23:28] new with each [music and singing] episode that I release. More tips, more
[23:30] episode that I release. More tips, more
[23:30] episode that I release. More tips, more tools, more workflows, more ways to
[23:32] tools, more workflows, more ways to
[23:32] tools, more workflows, more ways to increase. And if you got value, if it
[23:34] increase. And if you got value, if it
[23:34] increase. And if you got value, if it helps you even a [music] little tonight,
[23:35] helps you even a [music] little tonight,
[23:35] helps you even a [music] little tonight, I hope you press that like button. Yeah,
[23:39] I hope you press that like button. Yeah,
[23:39] I hope you press that like button. Yeah, make it like. Did you hit that like?
[23:41] make it like. Did you hit that like?
[23:41] make it like. Did you hit that like? >> Did you do it now? [music]
[23:46] Chocolate is only loading model [music]
[23:52] only.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-mmxqxng7` — delete when done._
