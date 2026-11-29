[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-garfe67z
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=OBZDYDFay9o
- **Title:** ComfyUI Qwen Image 2.1 Tutorial | Generate, Edit, Inpaint & More (Ep36)
- **Uploader:** pixaroma
- **Duration:** 30:08 (1808.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 1604 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] Welcome to another episode. Today I've
[00:02] Welcome to another episode. Today I've
[00:02] Welcome to another episode. Today I've got a lot to show you with Quen Image
[00:04] got a lot to show you with Quen Image
[00:04] got a lot to show you with Quen Image 2.1. We'll generate images, edit them,
[00:07] 2.1. We'll generate images, edit them,
[00:07] 2.1. We'll generate images, edit them, use Loras, inpaint and outpaint, remove
[00:10] use Loras, inpaint and outpaint, remove
[00:10] use Loras, inpaint and outpaint, remove backgrounds, and test a bunch of other
[00:12] backgrounds, and test a bunch of other
[00:12] backgrounds, and test a bunch of other workflows I created for this model. You
[00:15] workflows I created for this model. You
[00:15] workflows I created for this model. You should know by now how to update. For
[00:17] should know by now how to update. For
[00:17] should know by now how to update. For today's episode, you need to update easy
[00:19] today's episode, you need to update easy
[00:19] today's episode, you need to update easy install so you also get the latest
[00:21] install so you also get the latest
[00:21] install so you also get the latest version of Pixarroma nodes. If you do
[00:24] version of Pixarroma nodes. If you do
[00:24] version of Pixarroma nodes. If you do not have easy install, you need to
[00:25] not have easy install, you need to
[00:26] not have easy install, you need to update manually. You can check the help
[00:28] update manually. You can check the help
[00:28] update manually. You can check the help section on the Pixarroma website. Then
[00:30] section on the Pixarroma website. Then
[00:30] section on the Pixarroma website. Then you also need to update Comfy UI because
[00:32] you also need to update Comfy UI because
[00:32] you also need to update Comfy UI because we are using a new model that needs some
[00:34] we are using a new model that needs some
[00:34] we are using a new model that needs some new nodes that Comfy UI added and
[00:37] new nodes that Comfy UI added and
[00:37] new nodes that Comfy UI added and without those nodes, you cannot run it.
[00:39] without those nodes, you cannot run it.
[00:39] without those nodes, you cannot run it. Run Comfy UI normally. I will use
[00:41] Run Comfy UI normally. I will use
[00:41] Run Comfy UI normally. I will use kitchen attention inside the workflow.
[00:43] kitchen attention inside the workflow.
[00:43] kitchen attention inside the workflow. So for today's workflows, you do not
[00:45] So for today's workflows, you do not
[00:45] So for today's workflows, you do not need any special attention enabled at
[00:47] need any special attention enabled at
[00:47] need any special attention enabled at startup. After Comfy UI starts, you can
[00:50] startup. After Comfy UI starts, you can
[00:50] startup. After Comfy UI starts, you can add a version check Pixaroma node to see
[00:52] add a version check Pixaroma node to see
[00:52] add a version check Pixaroma node to see if you have at least the versions I show
[00:53] if you have at least the versions I show
[00:54] if you have at least the versions I show here or newer. I am using this comfy UI
[00:56] here or newer. I am using this comfy UI
[00:56] here or newer. I am using this comfy UI version and this version of Pixarroma
[00:58] version and this version of Pixarroma
[00:58] version and this version of Pixarroma nodes or newer. Then you download the
[01:01] nodes or newer. Then you download the
[01:01] nodes or newer. Then you download the workflows for free. I also included all
[01:03] workflows for free. I also included all
[01:03] workflows for free. I also included all the images I use for testing. So if you
[01:06] the images I use for testing. So if you
[01:06] the images I use for testing. So if you copy the images from the media inputs
[01:08] copy the images from the media inputs
[01:08] copy the images from the media inputs folder into your input folder before you
[01:10] folder into your input folder before you
[01:10] folder into your input folder before you open the workflow, it should recognize
[01:12] open the workflow, it should recognize
[01:12] open the workflow, it should recognize those images too. You can see I have
[01:14] those images too. You can see I have
[01:14] those images too. You can see I have over 20 workflows to show you today
[01:16] over 20 workflows to show you today
[01:16] over 20 workflows to show you today since we can do so much with Quen Image
[01:18] since we can do so much with Quen Image
[01:18] since we can do so much with Quen Image 2.1. But we will also see what this
[01:20] 2.1. But we will also see what this
[01:20] 2.1. But we will also see what this model is good at and what it is not so
[01:23] model is good at and what it is not so
[01:23] model is good at and what it is not so good at. Let me start with text to
[01:25] good at. Let me start with text to
[01:25] good at. Let me start with text to image. You know, I put a lot of useful
[01:27] image. You know, I put a lot of useful
[01:27] image. You know, I put a lot of useful information inside the Pixarroama note.
[01:29] information inside the Pixarroama note.
[01:29] information inside the Pixarroama note. So, if you do not know how to update
[01:30] So, if you do not know how to update
[01:30] So, if you do not know how to update Pixaroma nodes, I also added a link here
[01:33] Pixaroma nodes, I also added a link here
[01:33] Pixaroma nodes, I also added a link here that takes you to the Pixarroma website
[01:35] that takes you to the Pixarroma website
[01:35] that takes you to the Pixarroma website where you can learn how to update the
[01:37] where you can learn how to update the
[01:37] where you can learn how to update the nodes using gitpull. So, back to the
[01:39] nodes using gitpull. So, back to the
[01:39] nodes using gitpull. So, back to the textto image workflow. Today, we will
[01:41] textto image workflow. Today, we will
[01:41] textto image workflow. Today, we will use this Quen image 2.1 model and for
[01:44] use this Quen image 2.1 model and for
[01:44] use this Quen image 2.1 model and for the version I am using an int 8 version.
[01:47] the version I am using an int 8 version.
[01:47] the version I am using an int 8 version. Now, what you should know is that this
[01:49] Now, what you should know is that this
[01:49] Now, what you should know is that this model has a different license from what
[01:51] model has a different license from what
[01:51] model has a different license from what we are used to. It has a non-commercial
[01:54] we are used to. It has a non-commercial
[01:54] we are used to. It has a non-commercial license. That means you can have fun
[01:55] license. That means you can have fun
[01:55] license. That means you can have fun with it for personal projects, but not
[01:58] with it for personal projects, but not
[01:58] with it for personal projects, but not for commercial projects. You can read
[02:00] for commercial projects. You can read
[02:00] for commercial projects. You can read more about the license here in case they
[02:02] more about the license here in case they
[02:02] more about the license here in case they change it in the future. But you can
[02:04] change it in the future. But you can
[02:04] change it in the future. But you can clearly see that it says non-commercial.
[02:06] clearly see that it says non-commercial.
[02:06] clearly see that it says non-commercial. But can you use it for commercial work?
[02:09] But can you use it for commercial work?
[02:09] But can you use it for commercial work? They have this option here that says you
[02:10] They have this option here that says you
[02:10] They have this option here that says you need to request a license using that
[02:12] need to request a license using that
[02:12] need to request a license using that email address if you want to use it
[02:14] email address if you want to use it
[02:14] email address if you want to use it commercially. I sent an email to that
[02:16] commercially. I sent an email to that
[02:16] commercially. I sent an email to that address a few days ago, but I have not
[02:18] address a few days ago, but I have not
[02:18] address a few days ago, but I have not received a response yet. So back to the
[02:20] received a response yet. So back to the
[02:20] received a response yet. So back to the text to image workflow. You need three
[02:23] text to image workflow. You need three
[02:23] text to image workflow. You need three models for it to work. This is the main
[02:25] models for it to work. This is the main
[02:25] models for it to work. This is the main model which you place in the diffusion
[02:27] model which you place in the diffusion
[02:27] model which you place in the diffusion folder. Create a Quen folder there if
[02:29] folder. Create a Quen folder there if
[02:29] folder. Create a Quen folder there if you do not already have one so we keep
[02:31] you do not already have one so we keep
[02:31] you do not already have one so we keep things organized. Then for the text
[02:34] things organized. Then for the text
[02:34] things organized. Then for the text encoder, download this one into the text
[02:36] encoder, download this one into the text
[02:36] encoder, download this one into the text encoders folder. And this is the VAE.
[02:39] encoders folder. And this is the VAE.
[02:39] encoders folder. And this is the VAE. Once everything is downloaded, press R
[02:42] Once everything is downloaded, press R
[02:42] Once everything is downloaded, press R to refresh the node definitions and
[02:44] to refresh the node definitions and
[02:44] to refresh the node definitions and select the models in the nodes if you
[02:46] select the models in the nodes if you
[02:46] select the models in the nodes if you use different models or folders. Now,
[02:49] use different models or folders. Now,
[02:49] use different models or folders. Now, let me explore the text to image
[02:50] let me explore the text to image
[02:50] let me explore the text to image workflow. You only need three settings.
[02:53] workflow. You only need three settings.
[02:53] workflow. You only need three settings. So, three easy steps. First, you pick
[02:56] So, three easy steps. First, you pick
[02:56] So, three easy steps. First, you pick the orientation, whether you want
[02:58] the orientation, whether you want
[02:58] the orientation, whether you want landscape or portrait. I included some
[03:00] landscape or portrait. I included some
[03:00] landscape or portrait. I included some sizes here that I tested, but you can
[03:03] sizes here that I tested, but you can
[03:03] sizes here that I tested, but you can click on settings and add more sizes if
[03:05] click on settings and add more sizes if
[03:05] click on settings and add more sizes if you want. So, for the first test, I will
[03:08] you want. So, for the first test, I will
[03:08] you want. So, for the first test, I will use a square image and a smaller size
[03:10] use a square image and a smaller size
[03:10] use a square image and a smaller size since it is faster. I also added this
[03:13] since it is faster. I also added this
[03:13] since it is faster. I also added this node so we can use kitchen attention. If
[03:15] node so we can use kitchen attention. If
[03:15] node so we can use kitchen attention. If you remove this node, you can instead
[03:17] you remove this node, you can instead
[03:17] you remove this node, you can instead use the launcher to start Comfy UI with
[03:20] use the launcher to start Comfy UI with
[03:20] use the launcher to start Comfy UI with kitchen attention enabled. Then we need
[03:22] kitchen attention enabled. Then we need
[03:22] kitchen attention enabled. Then we need a long detailed prompt. Just make sure
[03:25] a long detailed prompt. Just make sure
[03:25] a long detailed prompt. Just make sure there are no contradictions in the
[03:26] there are no contradictions in the
[03:26] there are no contradictions in the prompt because it seems that can
[03:28] prompt because it seems that can
[03:28] prompt because it seems that can influence the results. You can get bad
[03:30] influence the results. You can get bad
[03:30] influence the results. You can get bad hands and all kinds of strange things
[03:33] hands and all kinds of strange things
[03:33] hands and all kinds of strange things because the model tries to follow your
[03:34] because the model tries to follow your
[03:34] because the model tries to follow your prompt more accurately, but sometimes it
[03:36] prompt more accurately, but sometimes it
[03:36] prompt more accurately, but sometimes it can get lost in all those instructions.
[03:39] can get lost in all those instructions.
[03:39] can get lost in all those instructions. Then use either a fixed or random seed.
[03:42] Then use either a fixed or random seed.
[03:42] Then use either a fixed or random seed. And now run the workflow. You can see it
[03:44] And now run the workflow. You can see it
[03:44] And now run the workflow. You can see it is using this node and no image is
[03:47] is using this node and no image is
[03:47] is using this node and no image is connected. So we are doing text to
[03:49] connected. So we are doing text to
[03:49] connected. So we are doing text to image. Later we will connect one or more
[03:52] image. Later we will connect one or more
[03:52] image. Later we will connect one or more images to edit images. And in a few
[03:54] images to edit images. And in a few
[03:54] images to edit images. And in a few seconds I got this bunny. Check on the
[03:57] seconds I got this bunny. Check on the
[03:57] seconds I got this bunny. Check on the right to see how long it takes on my
[03:59] right to see how long it takes on my
[03:59] right to see how long it takes on my card at different sizes. The bigger the
[04:01] card at different sizes. The bigger the
[04:01] card at different sizes. The bigger the image is, the more time it takes. For
[04:03] image is, the more time it takes. For
[04:04] image is, the more time it takes. For the steps, I set all the workflows to 25
[04:07] the steps, I set all the workflows to 25
[04:07] the steps, I set all the workflows to 25 steps. You can go up to 40, but I did
[04:09] steps. You can go up to 40, but I did
[04:10] steps. You can go up to 40, but I did not see much improvement. Read all the
[04:12] not see much improvement. Read all the
[04:12] not see much improvement. Read all the other details in the note so you can
[04:13] other details in the note so you can
[04:13] other details in the note so you can learn more about this workflow. Each
[04:15] learn more about this workflow. Each
[04:15] learn more about this workflow. Each workflow has a different note. And on
[04:17] workflow has a different note. And on
[04:17] workflow has a different note. And on the left, so I do not have to repeat
[04:19] the left, so I do not have to repeat
[04:19] the left, so I do not have to repeat this in every episode, I added a short
[04:21] this in every episode, I added a short
[04:21] this in every episode, I added a short explanation of what each node in the
[04:23] explanation of what each node in the
[04:23] explanation of what each node in the workflow does so you can learn about the
[04:25] workflow does so you can learn about the
[04:25] workflow does so you can learn about the nodes too. So basically that is the text
[04:28] nodes too. So basically that is the text
[04:28] nodes too. So basically that is the text to image workflow and I will do a few
[04:30] to image workflow and I will do a few
[04:30] to image workflow and I will do a few more tests to show you. Writing long
[04:33] more tests to show you. Writing long
[04:33] more tests to show you. Writing long prompts can be timeconuming so I prefer
[04:35] prompts can be timeconuming so I prefer
[04:35] prompts can be timeconuming so I prefer to use other AI models to generate
[04:37] to use other AI models to generate
[04:37] to use other AI models to generate prompts. I included here a link to a
[04:40] prompts. I included here a link to a
[04:40] prompts. I included here a link to a free Google Gemini gem and I also put
[04:42] free Google Gemini gem and I also put
[04:42] free Google Gemini gem and I also put formulas in the workflows for Gemini and
[04:44] formulas in the workflows for Gemini and
[04:44] formulas in the workflows for Gemini and Claude and you can adjust them to fit
[04:47] Claude and you can adjust them to fit
[04:47] Claude and you can adjust them to fit your projects. Later I will also show
[04:49] your projects. Later I will also show
[04:49] your projects. Later I will also show you how to use the included Quen model
[04:51] you how to use the included Quen model
[04:51] you how to use the included Quen model for prompts. So if you open this link
[04:54] for prompts. So if you open this link
[04:54] for prompts. So if you open this link and you are logged in with any Gmail
[04:56] and you are logged in with any Gmail
[04:56] and you are logged in with any Gmail account, you can generate prompts with
[04:58] account, you can generate prompts with
[04:58] account, you can generate prompts with Gemini. I will add a short prompt for
[05:00] Gemini. I will add a short prompt for
[05:00] Gemini. I will add a short prompt for what I want and it looks like it tried
[05:02] what I want and it looks like it tried
[05:02] what I want and it looks like it tried to generate an image but I made the
[05:04] to generate an image but I made the
[05:04] to generate an image but I made the formula so it does not. And you can see
[05:06] formula so it does not. And you can see
[05:06] formula so it does not. And you can see I got a long prompt. I just click the
[05:08] I got a long prompt. I just click the
[05:08] I got a long prompt. I just click the copy button. Then I go to the prompt
[05:10] copy button. Then I go to the prompt
[05:10] copy button. Then I go to the prompt area and click the replace button. And
[05:12] area and click the replace button. And
[05:12] area and click the replace button. And that will replace it with that long
[05:14] that will replace it with that long
[05:14] that will replace it with that long detailed prompt because it would take me
[05:16] detailed prompt because it would take me
[05:16] detailed prompt because it would take me a while to write that detailed prompt
[05:18] a while to write that detailed prompt
[05:18] a while to write that detailed prompt myself. Now it is not always perfect,
[05:21] myself. Now it is not always perfect,
[05:21] myself. Now it is not always perfect, but you can generate again to get a
[05:23] but you can generate again to get a
[05:23] but you can generate again to get a different prompt. I would say Quen is
[05:25] different prompt. I would say Quen is
[05:25] different prompt. I would say Quen is smart, but not as smart as Nano Banana
[05:28] smart, but not as smart as Nano Banana
[05:28] smart, but not as smart as Nano Banana yet, and it still makes mistakes. I
[05:30] yet, and it still makes mistakes. I
[05:30] yet, and it still makes mistakes. I asked for dark and I got dark, but with
[05:32] asked for dark and I got dark, but with
[05:32] asked for dark and I got dark, but with this seed, I am not so happy with it. It
[05:35] this seed, I am not so happy with it. It
[05:35] this seed, I am not so happy with it. It took only 6 seconds for me. Let me try a
[05:38] took only 6 seconds for me. Let me try a
[05:38] took only 6 seconds for me. Let me try a different seed now. And this one seems a
[05:40] different seed now. And this one seems a
[05:40] different seed now. And this one seems a little better. But like I said, it
[05:42] little better. But like I said, it
[05:42] little better. But like I said, it depends on the prompt and the seed. As
[05:44] depends on the prompt and the seed. As
[05:44] depends on the prompt and the seed. As you will see later, Quen is more
[05:46] you will see later, Quen is more
[05:46] you will see later, Quen is more powerful at editing than at text to
[05:48] powerful at editing than at text to
[05:48] powerful at editing than at text to image. I still kind of prefer Crea 2 for
[05:51] image. I still kind of prefer Crea 2 for
[05:51] image. I still kind of prefer Crea 2 for text to image. One advantage is that you
[05:53] text to image. One advantage is that you
[05:53] text to image. One advantage is that you can create bigger images like 2K images.
[05:57] can create bigger images like 2K images.
[05:57] can create bigger images like 2K images. So let me try this size and see how it
[05:59] So let me try this size and see how it
[05:59] So let me try this size and see how it works. This is the result. And it is not
[06:01] works. This is the result. And it is not
[06:02] works. This is the result. And it is not as good as I expected. I noticed that if
[06:04] as good as I expected. I noticed that if
[06:04] as good as I expected. I noticed that if I do bigger sizes, sometimes it can get
[06:06] I do bigger sizes, sometimes it can get
[06:06] I do bigger sizes, sometimes it can get oversharpened or too textured. And this
[06:09] oversharpened or too textured. And this
[06:09] oversharpened or too textured. And this one kind of lacks contrast. So, the
[06:11] one kind of lacks contrast. So, the
[06:12] one kind of lacks contrast. So, the prompt affects this too. But the model
[06:14] prompt affects this too. But the model
[06:14] prompt affects this too. But the model also has some problems with certain
[06:16] also has some problems with certain
[06:16] also has some problems with certain styles. I will try now a big portrait
[06:18] styles. I will try now a big portrait
[06:18] styles. I will try now a big portrait image again to see. I will try to create
[06:20] image again to see. I will try to create
[06:20] image again to see. I will try to create a portrait of a blonde woman this time.
[06:23] a portrait of a blonde woman this time.
[06:23] a portrait of a blonde woman this time. And I will add the text pixa on her
[06:25] And I will add the text pixa on her
[06:25] And I will add the text pixa on her t-shirt. I get the prompt, make sure the
[06:27] t-shirt. I get the prompt, make sure the
[06:27] t-shirt. I get the prompt, make sure the settings are right, and replace the
[06:29] settings are right, and replace the
[06:29] settings are right, and replace the prompt and run the workflow. And for the
[06:31] prompt and run the workflow. And for the
[06:31] prompt and run the workflow. And for the first try, this is the result. Like I
[06:33] first try, this is the result. Like I
[06:33] first try, this is the result. Like I said, I prefer not to do such big images
[06:36] said, I prefer not to do such big images
[06:36] said, I prefer not to do such big images since they can introduce more
[06:37] since they can introduce more
[06:37] since they can introduce more imperfections, but I show you what I get
[06:39] imperfections, but I show you what I get
[06:40] imperfections, but I show you what I get because sometimes it can work. I will
[06:42] because sometimes it can work. I will
[06:42] because sometimes it can work. I will also try one in full HD since that is
[06:44] also try one in full HD since that is
[06:44] also try one in full HD since that is more like what I usually generate. And
[06:46] more like what I usually generate. And
[06:46] more like what I usually generate. And you can see it looks okay, kind of
[06:48] you can see it looks okay, kind of
[06:48] you can see it looks okay, kind of better than the bigger size, but it
[06:50] better than the bigger size, but it
[06:50] better than the bigger size, but it depends on the style. Try different
[06:52] depends on the style. Try different
[06:52] depends on the style. Try different sizes and keep what you like. Let me try
[06:54] sizes and keep what you like. Let me try
[06:54] sizes and keep what you like. Let me try some adjustments to that prompt. This is
[06:56] some adjustments to that prompt. This is
[06:56] some adjustments to that prompt. This is the advantage of using AI. I can ask for
[06:59] the advantage of using AI. I can ask for
[06:59] the advantage of using AI. I can ask for changes. So, I got the changes, but I do
[07:02] changes. So, I got the changes, but I do
[07:02] changes. So, I got the changes, but I do not like that simple text. From my
[07:04] not like that simple text. From my
[07:04] not like that simple text. From my tests, it can do short words, but it is
[07:07] tests, it can do short words, but it is
[07:07] tests, it can do short words, but it is not as good with text as I would like.
[07:09] not as good with text as I would like.
[07:09] not as good with text as I would like. And you can see it is kind of missing
[07:11] And you can see it is kind of missing
[07:11] And you can see it is kind of missing some bottom part. Let me try a different
[07:13] some bottom part. Let me try a different
[07:13] some bottom part. Let me try a different seed. So, when it comes to arms and
[07:16] seed. So, when it comes to arms and
[07:16] seed. So, when it comes to arms and feet, it definitely can be improved. I
[07:19] feet, it definitely can be improved. I
[07:19] feet, it definitely can be improved. I want to see if I can change that text
[07:21] want to see if I can change that text
[07:21] want to see if I can change that text since it is too simple and boring, and I
[07:23] since it is too simple and boring, and I
[07:23] since it is too simple and boring, and I want to do more like graffiti text. When
[07:26] want to do more like graffiti text. When
[07:26] want to do more like graffiti text. When I record the tutorial, I show the first
[07:28] I record the tutorial, I show the first
[07:28] I record the tutorial, I show the first things that come to my mind, so you can
[07:30] things that come to my mind, so you can
[07:30] things that come to my mind, so you can see both the good and the bad of what
[07:32] see both the good and the bad of what
[07:32] see both the good and the bad of what the AI model can do. So, it did the
[07:35] the AI model can do. So, it did the
[07:35] the AI model can do. So, it did the graffiti text now, but it is kind of
[07:37] graffiti text now, but it is kind of
[07:37] graffiti text now, but it is kind of exaggerated. I am not sure if the prompt
[07:39] exaggerated. I am not sure if the prompt
[07:40] exaggerated. I am not sure if the prompt introduced that or if the model wanted
[07:41] introduced that or if the model wanted
[07:41] introduced that or if the model wanted to do that. For a different seed, it got
[07:44] to do that. For a different seed, it got
[07:44] to do that. For a different seed, it got even worse. Luckily, I did not use red
[07:47] even worse. Luckily, I did not use red
[07:48] even worse. Luckily, I did not use red colors or it would have looked bloody.
[07:50] colors or it would have looked bloody.
[07:50] colors or it would have looked bloody. So, anything you add in the prompt, it
[07:52] So, anything you add in the prompt, it
[07:52] So, anything you add in the prompt, it kind of tries to add, but if you mention
[07:54] kind of tries to add, but if you mention
[07:54] kind of tries to add, but if you mention something multiple times, it can create
[07:57] something multiple times, it can create
[07:57] something multiple times, it can create duplicates. I also included a low VR RAM
[08:00] duplicates. I also included a low VR RAM
[08:00] duplicates. I also included a low VR RAM version here. It is similar to the first
[08:02] version here. It is similar to the first
[08:02] version here. It is similar to the first workflows, and I can test it really
[08:04] workflows, and I can test it really
[08:04] workflows, and I can test it really quickly to make sure I did not mess
[08:06] quickly to make sure I did not mess
[08:06] quickly to make sure I did not mess anything up. It has fewer sizes to
[08:08] anything up. It has fewer sizes to
[08:08] anything up. It has fewer sizes to choose from here, and you can see how
[08:10] choose from here, and you can see how
[08:10] choose from here, and you can see how much time it takes to generate depending
[08:12] much time it takes to generate depending
[08:12] much time it takes to generate depending on the size. The bigger the size, the
[08:14] on the size. The bigger the size, the
[08:14] on the size. The bigger the size, the more time it takes. So what takes around
[08:17] more time it takes. So what takes around
[08:17] more time it takes. So what takes around 6 seconds for me can take over a minute
[08:19] 6 seconds for me can take over a minute
[08:19] 6 seconds for me can take over a minute on an older video card with 6 GB of
[08:21] on an older video card with 6 GB of
[08:21] on an older video card with 6 GB of VRAM. So it still works just slower and
[08:25] VRAM. So it still works just slower and
[08:25] VRAM. So it still works just slower and it depends a lot on the image size. I
[08:27] it depends a lot on the image size. I
[08:27] it depends a lot on the image size. I also added a version with prompt
[08:29] also added a version with prompt
[08:29] also added a version with prompt enhancer for those who want to use
[08:30] enhancer for those who want to use
[08:30] enhancer for those who want to use everything locally and do not want to
[08:32] everything locally and do not want to
[08:32] everything locally and do not want to use Gemini or something similar. What we
[08:34] use Gemini or something similar. What we
[08:34] use Gemini or something similar. What we have here is an AI prompt pixaroma node.
[08:37] have here is an AI prompt pixaroma node.
[08:37] have here is an AI prompt pixaroma node. You can add a short idea and when you
[08:40] You can add a short idea and when you
[08:40] You can add a short idea and when you run it, it will use this node. If you go
[08:42] run it, it will use this node. If you go
[08:42] run it, it will use this node. If you go to settings, you can adjust those
[08:44] to settings, you can adjust those
[08:44] to settings, you can adjust those formulas if you want. I added this
[08:46] formulas if you want. I added this
[08:46] formulas if you want. I added this formula to the node presets and it is
[08:49] formula to the node presets and it is
[08:49] formula to the node presets and it is using the existing text encoder to
[08:51] using the existing text encoder to
[08:51] using the existing text encoder to generate the long prompt. This one from
[08:53] generate the long prompt. This one from
[08:53] generate the long prompt. This one from here. So now we have the long prompt and
[08:56] here. So now we have the long prompt and
[08:56] here. So now we have the long prompt and that prompt is then used with the text
[08:58] that prompt is then used with the text
[08:58] that prompt is then used with the text to image workflow like the first
[09:00] to image workflow like the first
[09:00] to image workflow like the first workflow I showed you. Now if you want a
[09:03] workflow I showed you. Now if you want a
[09:03] workflow I showed you. Now if you want a different prompt, not just a different
[09:04] different prompt, not just a different
[09:04] different prompt, not just a different seed, click this roll button. You can
[09:07] seed, click this roll button. You can
[09:07] seed, click this roll button. You can see that it generates another long
[09:09] see that it generates another long
[09:09] see that it generates another long prompt for you since some prompts are
[09:11] prompt for you since some prompts are
[09:11] prompt for you since some prompts are better than others. The seed is
[09:13] better than others. The seed is
[09:13] better than others. The seed is different now, but it will stay fixed.
[09:15] different now, but it will stay fixed.
[09:15] different now, but it will stay fixed. So now because that seed is fixed for
[09:17] So now because that seed is fixed for
[09:17] So now because that seed is fixed for the prompt generator, it will be faster
[09:20] the prompt generator, it will be faster
[09:20] the prompt generator, it will be faster and it only uses a different kampler
[09:22] and it only uses a different kampler
[09:22] and it only uses a different kampler seed to generate the image. I will try a
[09:25] seed to generate the image. I will try a
[09:25] seed to generate the image. I will try a different random prompt now to see how
[09:26] different random prompt now to see how
[09:26] different random prompt now to see how it works. Again, it is not perfect. It
[09:30] it works. Again, it is not perfect. It
[09:30] it works. Again, it is not perfect. It is hard when the models are not that
[09:32] is hard when the models are not that
[09:32] is hard when the models are not that smart, but you cannot have a small model
[09:34] smart, but you cannot have a small model
[09:34] smart, but you cannot have a small model that is also fast and also very good.
[09:37] that is also fast and also very good.
[09:37] that is also fast and also very good. So, we work with what we have. For this
[09:39] So, we work with what we have. For this
[09:39] So, we work with what we have. For this portrait of a woman with pink hair, I
[09:41] portrait of a woman with pink hair, I
[09:41] portrait of a woman with pink hair, I got something like this. And I would say
[09:43] got something like this. And I would say
[09:43] got something like this. And I would say it looks quite good. Not bad. So, I got
[09:46] it looks quite good. Not bad. So, I got
[09:46] it looks quite good. Not bad. So, I got a good prompt this time. Let me see if I
[09:48] a good prompt this time. Let me see if I
[09:48] a good prompt this time. Let me see if I can also do an interior. You can use
[09:50] can also do an interior. You can use
[09:50] can also do an interior. You can use this generate button instead of run. And
[09:53] this generate button instead of run. And
[09:53] this generate button instead of run. And it will run the workflow. And this is
[09:54] it will run the workflow. And this is
[09:54] it will run the workflow. And this is the result. I am sure we can still find
[09:57] the result. I am sure we can still find
[09:57] the result. I am sure we can still find some mistakes when the objects are far
[09:59] some mistakes when the objects are far
[09:59] some mistakes when the objects are far away and small. With another seed, I got
[10:02] away and small. With another seed, I got
[10:02] away and small. With another seed, I got this result. So, we can get good results
[10:04] this result. So, we can get good results
[10:04] this result. So, we can get good results many times with text to image, but I
[10:07] many times with text to image, but I
[10:07] many times with text to image, but I still prefer editing with this model. I
[10:09] still prefer editing with this model. I
[10:09] still prefer editing with this model. I can roll to get a different prompt. So,
[10:11] can roll to get a different prompt. So,
[10:11] can roll to get a different prompt. So, the result will also be different and
[10:13] the result will also be different and
[10:13] the result will also be different and many mistakes can be fixed later with
[10:15] many mistakes can be fixed later with
[10:15] many mistakes can be fixed later with editing. Now, let me do one that
[10:17] editing. Now, let me do one that
[10:17] editing. Now, let me do one that generates a prompt from an image and
[10:19] generates a prompt from an image and
[10:19] generates a prompt from an image and then uses that prompt to generate a new
[10:21] then uses that prompt to generate a new
[10:21] then uses that prompt to generate a new image. So it is still a text to image
[10:24] image. So it is still a text to image
[10:24] image. So it is still a text to image workflow. We are just getting the prompt
[10:26] workflow. We are just getting the prompt
[10:26] workflow. We are just getting the prompt from an image. In this AI prompt
[10:28] from an image. In this AI prompt
[10:28] from an image. In this AI prompt Pixaroma node, a different preset is
[10:31] Pixaroma node, a different preset is
[10:31] Pixaroma node, a different preset is selected. So it uses a different
[10:33] selected. So it uses a different
[10:33] selected. So it uses a different formula. I made quite a few formulas for
[10:35] formula. I made quite a few formulas for
[10:35] formula. I made quite a few formulas for Quen, but the right formula is already
[10:37] Quen, but the right formula is already
[10:37] Quen, but the right formula is already selected by default in each workflow. So
[10:40] selected by default in each workflow. So
[10:40] selected by default in each workflow. So you do not have to edit anything unless
[10:42] you do not have to edit anything unless
[10:42] you do not have to edit anything unless you want to experiment more. And this is
[10:44] you want to experiment more. And this is
[10:44] you want to experiment more. And this is the result. Considering that it did not
[10:46] the result. Considering that it did not
[10:46] the result. Considering that it did not see the actual image since it is only
[10:48] see the actual image since it is only
[10:48] see the actual image since it is only using a prompt to generate a new image,
[10:51] using a prompt to generate a new image,
[10:51] using a prompt to generate a new image, the result is not bad. Later, we will
[10:53] the result is not bad. Later, we will
[10:53] the result is not bad. Later, we will use the actual image inside the workflow
[10:56] use the actual image inside the workflow
[10:56] use the actual image inside the workflow so the model can see it. But this one is
[10:58] so the model can see it. But this one is
[10:58] so the model can see it. But this one is useful for other projects where you want
[11:00] useful for other projects where you want
[11:00] useful for other projects where you want variations or new ideas based on an
[11:02] variations or new ideas based on an
[11:02] variations or new ideas based on an image. I will try it now with this cat
[11:04] image. I will try it now with this cat
[11:04] image. I will try it now with this cat to see what I get. So, the result is a
[11:06] to see what I get. So, the result is a
[11:06] to see what I get. So, the result is a new cat with a similar background and
[11:08] new cat with a similar background and
[11:08] new cat with a similar background and pose. This can be useful for getting
[11:11] pose. This can be useful for getting
[11:11] pose. This can be useful for getting prompts. But if you only want the
[11:13] prompts. But if you only want the
[11:13] prompts. But if you only want the prompts, then I have this workflow. It
[11:15] prompts, then I have this workflow. It
[11:15] prompts, then I have this workflow. It is just a simple workflow using that
[11:17] is just a simple workflow using that
[11:17] is just a simple workflow using that Quen text encoder. You load an image.
[11:19] Quen text encoder. You load an image.
[11:19] Quen text encoder. You load an image. The AI prompt Pixaroma node uses the
[11:22] The AI prompt Pixaroma node uses the
[11:22] The AI prompt Pixaroma node uses the formula to describe that image and you
[11:24] formula to describe that image and you
[11:24] formula to describe that image and you get a long prompt that you can copy from
[11:26] get a long prompt that you can copy from
[11:26] get a long prompt that you can copy from here and use in other workflows. And if
[11:28] here and use in other workflows. And if
[11:28] here and use in other workflows. And if you want a new prompt, just click the
[11:31] you want a new prompt, just click the
[11:31] you want a new prompt, just click the roll button so you get a new seed. Now,
[11:33] roll button so you get a new seed. Now,
[11:33] roll button so you get a new seed. Now, let me move to a different workflow that
[11:35] let me move to a different workflow that
[11:35] let me move to a different workflow that lets you generate images with a
[11:37] lets you generate images with a
[11:37] lets you generate images with a transparent background since those can
[11:39] transparent background since those can
[11:39] transparent background since those can be useful for different projects. It is
[11:41] be useful for different projects. It is
[11:41] be useful for different projects. It is the same workflow as the first one we
[11:43] the same workflow as the first one we
[11:43] the same workflow as the first one we tested, but to get a transparent
[11:45] tested, but to get a transparent
[11:45] tested, but to get a transparent background, you have to mention it in
[11:47] background, you have to mention it in
[11:47] background, you have to mention it in the prompt. You can see how I mentioned
[11:49] the prompt. You can see how I mentioned
[11:49] the prompt. You can see how I mentioned RGBA here and later I also mentioned
[11:52] RGBA here and later I also mentioned
[11:52] RGBA here and later I also mentioned that it has an alpha channel and the
[11:54] that it has an alpha channel and the
[11:54] that it has an alpha channel and the result is this character with a
[11:55] result is this character with a
[11:55] result is this character with a transparent background and it removed
[11:57] transparent background and it removed
[11:57] transparent background and it removed the background quite well. Let me see if
[11:59] the background quite well. Let me see if
[12:00] the background quite well. Let me see if I can generate a new image with a
[12:01] I can generate a new image with a
[12:01] I can generate a new image with a transparent background using the Gemini
[12:03] transparent background using the Gemini
[12:03] transparent background using the Gemini Gem. I want a basket with flowers and I
[12:06] Gem. I want a basket with flowers and I
[12:06] Gem. I want a basket with flowers and I mentioned that I want a transparent PNG
[12:08] mentioned that I want a transparent PNG
[12:08] mentioned that I want a transparent PNG file. I can see it gave me the right
[12:10] file. I can see it gave me the right
[12:10] file. I can see it gave me the right prompt because RGBA appears in the
[12:13] prompt because RGBA appears in the
[12:13] prompt because RGBA appears in the prompt. That stands for red, green,
[12:16] prompt. That stands for red, green,
[12:16] prompt. That stands for red, green, blue, and alpha. So, I paste the prompt
[12:19] blue, and alpha. So, I paste the prompt
[12:19] blue, and alpha. So, I paste the prompt and run the workflow. You saw that for
[12:21] and run the workflow. You saw that for
[12:21] and run the workflow. You saw that for the robot illustration, I got really
[12:23] the robot illustration, I got really
[12:23] the robot illustration, I got really good and clean results. And it also
[12:25] good and clean results. And it also
[12:25] good and clean results. And it also worked for a realistic image in this
[12:27] worked for a realistic image in this
[12:27] worked for a realistic image in this case, but I had some tests where the
[12:29] case, but I had some tests where the
[12:29] case, but I had some tests where the result was not that good. So, this one
[12:31] result was not that good. So, this one
[12:31] result was not that good. So, this one is also good, but when we have a lot of
[12:33] is also good, but when we have a lot of
[12:33] is also good, but when we have a lot of texture, like small leaves, it can make
[12:36] texture, like small leaves, it can make
[12:36] texture, like small leaves, it can make more mistakes.
[12:38] more mistakes.
[12:38] more mistakes. We also have a turbo version that is
[12:40] We also have a turbo version that is
[12:40] We also have a turbo version that is faster, but it can reduce the quality a
[12:42] faster, but it can reduce the quality a
[12:42] faster, but it can reduce the quality a little in some cases. This workflow has
[12:44] little in some cases. This workflow has
[12:44] little in some cases. This workflow has a Laura loader node that loads this
[12:46] a Laura loader node that loads this
[12:46] a Laura loader node that loads this Laura. You can download the Laura from
[12:48] Laura. You can download the Laura from
[12:48] Laura. You can download the Laura from here. I gave Claude the job of testing
[12:51] here. I gave Claude the job of testing
[12:51] here. I gave Claude the job of testing and building this workflow and for some
[12:53] and building this workflow and for some
[12:53] and building this workflow and for some reason it used the advanced sampler
[12:55] reason it used the advanced sampler
[12:55] reason it used the advanced sampler instead of the K sampler. So if I run
[12:58] instead of the K sampler. So if I run
[12:58] instead of the K sampler. So if I run the workflow, it is quite fast. You can
[13:00] the workflow, it is quite fast. You can
[13:00] the workflow, it is quite fast. You can see that in some cases it takes around 1
[13:03] see that in some cases it takes around 1
[13:03] see that in some cases it takes around 1 second to generate an image that would
[13:04] second to generate an image that would
[13:04] second to generate an image that would usually take around 6 seconds. So you
[13:07] usually take around 6 seconds. So you
[13:07] usually take around 6 seconds. So you get a nice speed boost because it uses
[13:09] get a nice speed boost because it uses
[13:09] get a nice speed boost because it uses fewer steps, only six instead of the 25
[13:12] fewer steps, only six instead of the 25
[13:12] fewer steps, only six instead of the 25 steps that we usually use with the full
[13:14] steps that we usually use with the full
[13:14] steps that we usually use with the full model without the Laura. The bigger the
[13:16] model without the Laura. The bigger the
[13:16] model without the Laura. The bigger the image is, the more time you save when
[13:18] image is, the more time you save when
[13:18] image is, the more time you save when using the Laura. But as you remember, if
[13:21] using the Laura. But as you remember, if
[13:21] using the Laura. But as you remember, if I go too big, I can get those overly
[13:23] I go too big, I can get those overly
[13:23] I go too big, I can get those overly textured results where the fur looks a
[13:25] textured results where the fur looks a
[13:25] textured results where the fur looks a little too sharp and the textures in
[13:27] little too sharp and the textures in
[13:27] little too sharp and the textures in general become too strong. That is a
[13:30] general become too strong. That is a
[13:30] general become too strong. That is a little too much for my taste. Let me see
[13:32] little too much for my taste. Let me see
[13:32] little too much for my taste. Let me see if I can generate a large transparent
[13:34] if I can generate a large transparent
[13:34] if I can generate a large transparent PNG image with this workflow. So, it
[13:37] PNG image with this workflow. So, it
[13:37] PNG image with this workflow. So, it works, but it depends on the subject.
[13:39] works, but it depends on the subject.
[13:39] works, but it depends on the subject. Here where I have small leaves, it
[13:42] Here where I have small leaves, it
[13:42] Here where I have small leaves, it introduces some kind of textured pattern
[13:44] introduces some kind of textured pattern
[13:44] introduces some kind of textured pattern that I do not like. The other leaves and
[13:46] that I do not like. The other leaves and
[13:46] that I do not like. The other leaves and the basket look okay, but those small
[13:48] the basket look okay, but those small
[13:48] the basket look okay, but those small leaves are where it starts to mess
[13:50] leaves are where it starts to mess
[13:50] leaves are where it starts to mess things up. In some areas, it can also
[13:53] things up. In some areas, it can also
[13:53] things up. In some areas, it can also look a little smudged with less clean
[13:55] look a little smudged with less clean
[13:55] look a little smudged with less clean lines and edges. I can try a slightly
[13:57] lines and edges. I can try a slightly
[13:57] lines and edges. I can try a slightly smaller size, but I think I will get the
[13:59] smaller size, but I think I will get the
[13:59] smaller size, but I think I will get the same problem with those small leaves. So
[14:02] same problem with those small leaves. So
[14:02] same problem with those small leaves. So maybe when you prompt you can describe
[14:04] maybe when you prompt you can describe
[14:04] maybe when you prompt you can describe the leaves as bigger and avoid very
[14:06] the leaves as bigger and avoid very
[14:06] the leaves as bigger and avoid very small details using flowers and plants
[14:08] small details using flowers and plants
[14:08] small details using flowers and plants that work better. So we finish the text
[14:11] that work better. So we finish the text
[14:11] that work better. So we finish the text to image workflows. They are good and
[14:13] to image workflows. They are good and
[14:13] to image workflows. They are good and can be fast for some projects. And we
[14:15] can be fast for some projects. And we
[14:15] can be fast for some projects. And we can also use CEA 2 for text to image
[14:17] can also use CEA 2 for text to image
[14:18] can also use CEA 2 for text to image when Quen cannot do something well. And
[14:20] when Quen cannot do something well. And
[14:20] when Quen cannot do something well. And now we get to the part where Quen really
[14:22] now we get to the part where Quen really
[14:22] now we get to the part where Quen really shines and can beat Korea since Korea
[14:25] shines and can beat Korea since Korea
[14:25] shines and can beat Korea since Korea has not released an edit model yet. This
[14:27] has not released an edit model yet. This
[14:27] has not released an edit model yet. This is the editing part. Quinn is quite good
[14:30] is the editing part. Quinn is quite good
[14:30] is the editing part. Quinn is quite good at editing for many use cases. Not all
[14:32] at editing for many use cases. Not all
[14:32] at editing for many use cases. Not all of them, but it can do a lot of things
[14:34] of them, but it can do a lot of things
[14:34] of them, but it can do a lot of things really well. So, I will start with a
[14:37] really well. So, I will start with a
[14:37] really well. So, I will start with a simple workflow that uses one image and
[14:39] simple workflow that uses one image and
[14:39] simple workflow that uses one image and we edit that single image. From here,
[14:42] we edit that single image. From here,
[14:42] we edit that single image. From here, you can choose the output size if you
[14:44] you can choose the output size if you
[14:44] you can choose the output size if you want it bigger. By default, it is 1
[14:47] want it bigger. By default, it is 1
[14:47] want it bigger. By default, it is 1 megapixel. Then, you add the prompt that
[14:50] megapixel. Then, you add the prompt that
[14:50] megapixel. Then, you add the prompt that describes what you want to change and
[14:52] describes what you want to change and
[14:52] describes what you want to change and run the workflow. In this case, I wanted
[14:54] run the workflow. In this case, I wanted
[14:54] run the workflow. In this case, I wanted to create a night scene from the same
[14:56] to create a night scene from the same
[14:56] to create a night scene from the same image. And it is quite good at editing,
[14:59] image. And it is quite good at editing,
[14:59] image. And it is quite good at editing, even if it is not perfect. I will try
[15:01] even if it is not perfect. I will try
[15:01] even if it is not perfect. I will try something else now. Maybe I will add a
[15:03] something else now. Maybe I will add a
[15:03] something else now. Maybe I will add a black cat on that chair on the left and
[15:05] black cat on that chair on the left and
[15:05] black cat on that chair on the left and run the workflow. And look at that. The
[15:08] run the workflow. And look at that. The
[15:08] run the workflow. And look at that. The cat magically appeared on the chair. So,
[15:10] cat magically appeared on the chair. So,
[15:10] cat magically appeared on the chair. So, if the instructions are precise and the
[15:12] if the instructions are precise and the
[15:12] if the instructions are precise and the model understands what is there, you
[15:14] model understands what is there, you
[15:14] model understands what is there, you should get good results. I also made a
[15:16] should get good results. I also made a
[15:16] should get good results. I also made a turbo version of this workflow. For this
[15:19] turbo version of this workflow. For this
[15:19] turbo version of this workflow. For this one, I will choose a different image
[15:21] one, I will choose a different image
[15:21] one, I will choose a different image like this mug. And I want to add a
[15:23] like this mug. And I want to add a
[15:23] like this mug. And I want to add a golden star on that mug. You will notice
[15:25] golden star on that mug. You will notice
[15:25] golden star on that mug. You will notice that the generation is much faster and
[15:28] that the generation is much faster and
[15:28] that the generation is much faster and we got that star on the mug just like I
[15:30] we got that star on the mug just like I
[15:30] we got that star on the mug just like I asked. So if I run it again, you can see
[15:33] asked. So if I run it again, you can see
[15:33] asked. So if I run it again, you can see it edited the image in around 3 seconds,
[15:35] it edited the image in around 3 seconds,
[15:35] it edited the image in around 3 seconds, which is quite good. It regenerates the
[15:38] which is quite good. It regenerates the
[15:38] which is quite good. It regenerates the image like all AI models do. It creates
[15:41] image like all AI models do. It creates
[15:41] image like all AI models do. It creates a new image that is similar to yours but
[15:43] a new image that is similar to yours but
[15:43] a new image that is similar to yours but edited. Here I have a workflow that lets
[15:46] edited. Here I have a workflow that lets
[15:46] edited. Here I have a workflow that lets you create character sheets. So, I have
[15:48] you create character sheets. So, I have
[15:48] you create character sheets. So, I have this bunny and I like to use a landscape
[15:50] this bunny and I like to use a landscape
[15:50] this bunny and I like to use a landscape ratio so there is enough space to add
[15:52] ratio so there is enough space to add
[15:52] ratio so there is enough space to add the other poses. Here, I added a longer
[15:55] the other poses. Here, I added a longer
[15:55] the other poses. Here, I added a longer prompt split into parts so you can edit
[15:58] prompt split into parts so you can edit
[15:58] prompt split into parts so you can edit the prompt more easily, but it should
[16:00] the prompt more easily, but it should
[16:00] the prompt more easily, but it should work with most images even if you do not
[16:02] work with most images even if you do not
[16:02] work with most images even if you do not change the prompt. And the result is
[16:04] change the prompt. And the result is
[16:04] change the prompt. And the result is this one with different views of that
[16:06] this one with different views of that
[16:06] this one with different views of that bunny. So, this can be useful in
[16:08] bunny. So, this can be useful in
[16:08] bunny. So, this can be useful in different projects where you need
[16:09] different projects where you need
[16:09] different projects where you need multiple views. Let's say I change the
[16:12] multiple views. Let's say I change the
[16:12] multiple views. Let's say I change the background from white to black and run
[16:14] background from white to black and run
[16:14] background from white to black and run it again. And now I got a new image with
[16:16] it again. And now I got a new image with
[16:16] it again. And now I got a new image with everything on a black background. Now I
[16:18] everything on a black background. Now I
[16:18] everything on a black background. Now I will pick this portrait of a man and run
[16:20] will pick this portrait of a man and run
[16:20] will pick this portrait of a man and run it again. You can see I got different
[16:22] it again. You can see I got different
[16:22] it again. You can see I got different views of him, but it invented the body.
[16:25] views of him, but it invented the body.
[16:25] views of him, but it invented the body. So it works with both portraits and full
[16:27] So it works with both portraits and full
[16:27] So it works with both portraits and full body images as references. I will change
[16:30] body images as references. I will change
[16:30] body images as references. I will change the background back to white. And let me
[16:32] the background back to white. And let me
[16:32] the background back to white. And let me see what happens if I choose an object.
[16:34] see what happens if I choose an object.
[16:34] see what happens if I choose an object. This workflow is made for characters,
[16:36] This workflow is made for characters,
[16:36] This workflow is made for characters, not objects, based on the way the prompt
[16:38] not objects, based on the way the prompt
[16:38] not objects, based on the way the prompt is written, but you can adapt the prompt
[16:40] is written, but you can adapt the prompt
[16:40] is written, but you can adapt the prompt however you want. Because of that
[16:42] however you want. Because of that
[16:42] however you want. Because of that prompt, now my vase became a character
[16:45] prompt, now my vase became a character
[16:45] prompt, now my vase became a character and it has different views too. And if I
[16:47] and it has different views too. And if I
[16:47] and it has different views too. And if I try a different seed, I get another one.
[16:50] try a different seed, I get another one.
[16:50] try a different seed, I get another one. So, it is quite fun to play with. You
[16:52] So, it is quite fun to play with. You
[16:52] So, it is quite fun to play with. You also have a low VRAMm version there that
[16:54] also have a low VRAMm version there that
[16:54] also have a low VRAMm version there that limits how large you can make the image.
[16:56] limits how large you can make the image.
[16:56] limits how large you can make the image. So, it does not crash or take forever.
[16:59] So, it does not crash or take forever.
[16:59] So, it does not crash or take forever. And here is one that I like for Inpaint
[17:01] And here is one that I like for Inpaint
[17:01] And here is one that I like for Inpaint because it keeps the original image and
[17:03] because it keeps the original image and
[17:03] because it keeps the original image and attaches only the edited part to it. So,
[17:05] attaches only the edited part to it. So,
[17:05] attaches only the edited part to it. So, you load the image you want to edit.
[17:07] you load the image you want to edit.
[17:07] you load the image you want to edit. Then, we have this inpaint and crop
[17:09] Then, we have this inpaint and crop
[17:09] Then, we have this inpaint and crop node. You need to open it in the mask
[17:11] node. You need to open it in the mask
[17:11] node. You need to open it in the mask editor just like it says on that label.
[17:13] editor just like it says on that label.
[17:13] editor just like it says on that label. Once it is open, you have access to a
[17:15] Once it is open, you have access to a
[17:16] Once it is open, you have access to a brush that lets you paint the area you
[17:17] brush that lets you paint the area you
[17:17] brush that lets you paint the area you want to mask. Imagine that this creates
[17:19] want to mask. Imagine that this creates
[17:19] want to mask. Imagine that this creates a hole in the original image where you
[17:21] a hole in the original image where you
[17:21] a hole in the original image where you will see through to the new edited
[17:23] will see through to the new edited
[17:23] will see through to the new edited image. So if in the edited image you ask
[17:26] image. So if in the edited image you ask
[17:26] image. So if in the edited image you ask for changes that move the pose, it will
[17:29] for changes that move the pose, it will
[17:29] for changes that move the pose, it will not fit correctly through that hole. You
[17:31] not fit correctly through that hole. You
[17:31] not fit correctly through that hole. You need to edit things in place. So I want
[17:33] need to edit things in place. So I want
[17:33] need to edit things in place. So I want to replace the tie color and make it
[17:35] to replace the tie color and make it
[17:35] to replace the tie color and make it red. And we can see it changed only that
[17:37] red. And we can see it changed only that
[17:38] red. And we can see it changed only that area. The rest of the image is intact
[17:40] area. The rest of the image is intact
[17:40] area. The rest of the image is intact and no other pixels were changed. Try a
[17:43] and no other pixels were changed. Try a
[17:43] and no other pixels were changed. Try a few seeds because it is not always right
[17:45] few seeds because it is not always right
[17:45] few seeds because it is not always right on the spot. Let me try one in orange
[17:47] on the spot. Let me try one in orange
[17:47] on the spot. Let me try one in orange now. And look at that. The tie is
[17:49] now. And look at that. The tie is
[17:49] now. And look at that. The tie is edited. So, I hope you like this
[17:51] edited. So, I hope you like this
[17:51] edited. So, I hope you like this workflow. Once you understand how it
[17:53] workflow. Once you understand how it
[17:53] workflow. Once you understand how it works, you can control it much better.
[17:55] works, you can control it much better.
[17:55] works, you can control it much better. Moving now to the next one, which lets
[17:57] Moving now to the next one, which lets
[17:57] Moving now to the next one, which lets you remove a background. The same AI
[18:00] you remove a background. The same AI
[18:00] you remove a background. The same AI model we used is also good for
[18:01] model we used is also good for
[18:01] model we used is also good for generating images with transparency or
[18:04] generating images with transparency or
[18:04] generating images with transparency or removing the background from existing
[18:06] removing the background from existing
[18:06] removing the background from existing images. You can use a simple prompt like
[18:08] images. You can use a simple prompt like
[18:08] images. You can use a simple prompt like this one and the model will understand
[18:10] this one and the model will understand
[18:10] this one and the model will understand what to do and the result is the bunny
[18:13] what to do and the result is the bunny
[18:13] what to do and the result is the bunny with the background removed. So it is
[18:15] with the background removed. So it is
[18:15] with the background removed. So it is nice that now we can use the same model
[18:17] nice that now we can use the same model
[18:17] nice that now we can use the same model for both generation and background
[18:19] for both generation and background
[18:19] for both generation and background removal. That means we can build more
[18:21] removal. That means we can build more
[18:21] removal. That means we can build more complex workflows without loading
[18:23] complex workflows without loading
[18:23] complex workflows without loading different models. I will try one now
[18:25] different models. I will try one now
[18:25] different models. I will try one now with a more complex background and it
[18:27] with a more complex background and it
[18:27] with a more complex background and it still works. It understands what to do
[18:29] still works. It understands what to do
[18:29] still works. It understands what to do correctly. I did not do a lot of tests
[18:31] correctly. I did not do a lot of tests
[18:32] correctly. I did not do a lot of tests with this workflow but the ones I did
[18:33] with this workflow but the ones I did
[18:34] with this workflow but the ones I did were okay. Maybe around the fur it could
[18:36] were okay. Maybe around the fur it could
[18:36] were okay. Maybe around the fur it could have kept the edges a little better.
[18:38] have kept the edges a little better.
[18:38] have kept the edges a little better. Moving now to a workflow that uses AI to
[18:41] Moving now to a workflow that uses AI to
[18:41] Moving now to a workflow that uses AI to improve the editing prompt. So you put
[18:43] improve the editing prompt. So you put
[18:43] improve the editing prompt. So you put your idea here and when you generate it
[18:46] your idea here and when you generate it
[18:46] your idea here and when you generate it first creates a new more detailed
[18:48] first creates a new more detailed
[18:48] first creates a new more detailed editing prompt and then it generates the
[18:50] editing prompt and then it generates the
[18:50] editing prompt and then it generates the new image. And this is the result. I
[18:53] new image. And this is the result. I
[18:53] new image. And this is the result. I would say it is a little too cold for my
[18:55] would say it is a little too cold for my
[18:55] would say it is a little too cold for my taste. So I will add some warm light and
[18:57] taste. So I will add some warm light and
[18:57] taste. So I will add some warm light and maybe a Santa Claus sitting on that
[18:59] maybe a Santa Claus sitting on that
[18:59] maybe a Santa Claus sitting on that chair. So now we have multiple edits at
[19:01] chair. So now we have multiple edits at
[19:01] chair. So now we have multiple edits at once. And it worked. We got both the
[19:04] once. And it worked. We got both the
[19:04] once. And it worked. We got both the warm lights and Santa Claus. It has
[19:06] warm lights and Santa Claus. It has
[19:06] warm lights and Santa Claus. It has maybe a little too little snow, but you
[19:08] maybe a little too little snow, but you
[19:08] maybe a little too little snow, but you can ask for more of that, too. Try
[19:10] can ask for more of that, too. Try
[19:10] can ask for more of that, too. Try different seeds and see what works and
[19:12] different seeds and see what works and
[19:12] different seeds and see what works and what does not. The next one has the word
[19:14] what does not. The next one has the word
[19:14] what does not. The next one has the word sketch in the name because I created a
[19:16] sketch in the name because I created a
[19:16] sketch in the name because I created a new node called Sketch Pixarroma. This
[19:19] new node called Sketch Pixarroma. This
[19:19] new node called Sketch Pixarroma. This is more of a node that can be used for
[19:21] is more of a node that can be used for
[19:21] is more of a node that can be used for editing with different models, and it
[19:23] editing with different models, and it
[19:23] editing with different models, and it lets you add annotations on the image so
[19:25] lets you add annotations on the image so
[19:25] lets you add annotations on the image so the AI knows what to edit. You can see I
[19:28] the AI knows what to edit. You can see I
[19:28] the AI knows what to edit. You can see I have a blue and a red rectangle, each
[19:30] have a blue and a red rectangle, each
[19:30] have a blue and a red rectangle, each with its own prompt. So you can search
[19:32] with its own prompt. So you can search
[19:32] with its own prompt. So you can search for sketch Pixarroma and this is how the
[19:34] for sketch Pixarroma and this is how the
[19:34] for sketch Pixarroma and this is how the node looks by default. You can connect
[19:37] node looks by default. You can connect
[19:37] node looks by default. You can connect an image and it outputs both the image
[19:39] an image and it outputs both the image
[19:39] an image and it outputs both the image and the prompt. But let me show you the
[19:41] and the prompt. But let me show you the
[19:41] and the prompt. But let me show you the actual example. I will use this delete
[19:43] actual example. I will use this delete
[19:44] actual example. I will use this delete button so we get a clean image. Then you
[19:46] button so we get a clean image. Then you
[19:46] button so we get a clean image. Then you can use different tools like a rectangle
[19:49] can use different tools like a rectangle
[19:49] can use different tools like a rectangle or a circle and just drag to create the
[19:51] or a circle and just drag to create the
[19:51] or a circle and just drag to create the size you want. You can add the prompt
[19:53] size you want. You can add the prompt
[19:53] size you want. You can add the prompt here. Use undo if you did not create the
[19:56] here. Use undo if you did not create the
[19:56] here. Use undo if you did not create the right shape or remove it. You can also
[19:58] right shape or remove it. You can also
[19:58] right shape or remove it. You can also sketch on the image, but keep in mind
[20:00] sketch on the image, but keep in mind
[20:00] sketch on the image, but keep in mind that these are only guides for the AI.
[20:03] that these are only guides for the AI.
[20:03] that these are only guides for the AI. It is not masking the area and changing
[20:05] It is not masking the area and changing
[20:05] It is not masking the area and changing only that part. Some seeds might change
[20:08] only that part. Some seeds might change
[20:08] only that part. Some seeds might change the right area while others might change
[20:10] the right area while others might change
[20:10] the right area while others might change more. It depends on how well the model
[20:12] more. It depends on how well the model
[20:12] more. It depends on how well the model understands the instruction. You can
[20:14] understands the instruction. You can
[20:14] understands the instruction. You can also add arrows and each new thing you
[20:17] also add arrows and each new thing you
[20:17] also add arrows and each new thing you add gets a new color. I will use the
[20:19] add gets a new color. I will use the
[20:19] add gets a new color. I will use the rectangle because it is the easiest to
[20:21] rectangle because it is the easiest to
[20:21] rectangle because it is the easiest to use. I will make a rectangle around the
[20:23] use. I will make a rectangle around the
[20:23] use. I will make a rectangle around the tie and write that I want the tie to be
[20:25] tie and write that I want the tie to be
[20:25] tie and write that I want the tie to be red. But notice that the final prompt is
[20:28] red. But notice that the final prompt is
[20:28] red. But notice that the final prompt is automatically adapted for editing. Look
[20:30] automatically adapted for editing. Look
[20:30] automatically adapted for editing. Look how it says inside the red box. Then it
[20:33] how it says inside the red box. Then it
[20:33] how it says inside the red box. Then it adds your text. And after that, it adds
[20:35] adds your text. And after that, it adds
[20:35] adds your text. And after that, it adds the instruction to remove those marks
[20:37] the instruction to remove those marks
[20:37] the instruction to remove those marks because we do not want them in the final
[20:39] because we do not want them in the final
[20:39] because we do not want them in the final image. Then on top of the head, I added
[20:42] image. Then on top of the head, I added
[20:42] image. Then on top of the head, I added another rectangle. And for that one, I
[20:44] another rectangle. And for that one, I
[20:44] another rectangle. And for that one, I want to add a black hat. So now this is
[20:46] want to add a black hat. So now this is
[20:46] want to add a black hat. So now this is the final prompt. The image and the
[20:49] the final prompt. The image and the
[20:49] the final prompt. The image and the prompt will continue through the
[20:50] prompt will continue through the
[20:50] prompt will continue through the workflow. So if I run this, the result
[20:53] workflow. So if I run this, the result
[20:53] workflow. So if I run this, the result looks like this. I got the man, the hat,
[20:56] looks like this. I got the man, the hat,
[20:56] looks like this. I got the man, the hat, and the red tie. Everything I asked for.
[20:59] and the red tie. Everything I asked for.
[20:59] and the red tie. Everything I asked for. Just make sure that when you create
[21:00] Just make sure that when you create
[21:00] Just make sure that when you create those marks, you do not cover important
[21:03] those marks, you do not cover important
[21:03] those marks, you do not cover important parts of the image. The model cannot see
[21:05] parts of the image. The model cannot see
[21:05] parts of the image. The model cannot see what is under those marked lines. For
[21:07] what is under those marked lines. For
[21:07] what is under those marked lines. For example, with the blue one, I touched
[21:09] example, with the blue one, I touched
[21:10] example, with the blue one, I touched the eyebrows, so it had to invent some
[21:12] the eyebrows, so it had to invent some
[21:12] the eyebrows, so it had to invent some parts of the eyebrows when it removed
[21:13] parts of the eyebrows when it removed
[21:13] parts of the eyebrows when it removed the blue rectangle. But those are small
[21:15] the blue rectangle. But those are small
[21:15] the blue rectangle. But those are small details. AI invents things anyway most
[21:18] details. AI invents things anyway most
[21:18] details. AI invents things anyway most of the time. If you want exact control,
[21:21] of the time. If you want exact control,
[21:21] of the time. If you want exact control, use the inpaint workflow from workflow
[21:23] use the inpaint workflow from workflow
[21:23] use the inpaint workflow from workflow 3, which keeps the original image and
[21:25] 3, which keeps the original image and
[21:25] 3, which keeps the original image and only edits the masked area. I also added
[21:28] only edits the masked area. I also added
[21:28] only edits the masked area. I also added another workflow that can sometimes
[21:30] another workflow that can sometimes
[21:30] another workflow that can sometimes improve consistency using a Laura. You
[21:32] improve consistency using a Laura. You
[21:32] improve consistency using a Laura. You can download the consistency Laura from
[21:34] can download the consistency Laura from
[21:34] can download the consistency Laura from here, and that Laura is selected in this
[21:37] here, and that Laura is selected in this
[21:37] here, and that Laura is selected in this node. So, I will run this workflow with
[21:39] node. So, I will run this workflow with
[21:39] node. So, I will run this workflow with the Laura, and usually it helps keep the
[21:41] the Laura, and usually it helps keep the
[21:41] the Laura, and usually it helps keep the subject in place without jumping a few
[21:43] subject in place without jumping a few
[21:43] subject in place without jumping a few pixels like it sometimes does. Well, the
[21:46] pixels like it sometimes does. Well, the
[21:46] pixels like it sometimes does. Well, the hat was not right this time. I will
[21:48] hat was not right this time. I will
[21:48] hat was not right this time. I will change the prompt to add a black hat.
[21:50] change the prompt to add a black hat.
[21:50] change the prompt to add a black hat. And now it fits the head shape better.
[21:52] And now it fits the head shape better.
[21:52] And now it fits the head shape better. So first try new seeds and then try new
[21:55] So first try new seeds and then try new
[21:55] So first try new seeds and then try new prompts until something works. If we
[21:57] prompts until something works. If we
[21:57] prompts until something works. If we look at the eyes and face, they do not
[22:00] look at the eyes and face, they do not
[22:00] look at the eyes and face, they do not move too much. But in the previous
[22:02] move too much. But in the previous
[22:02] move too much. But in the previous workflow without the Laura, there was a
[22:04] workflow without the Laura, there was a
[22:04] workflow without the Laura, there was a little more movement.
[22:06] little more movement.
[22:06] little more movement. For the next workflow, I also used the
[22:09] For the next workflow, I also used the
[22:09] For the next workflow, I also used the consistency Laura for different types of
[22:11] consistency Laura for different types of
[22:11] consistency Laura for different types of editing where you want to keep things in
[22:12] editing where you want to keep things in
[22:12] editing where you want to keep things in the same place. Do not use it for
[22:14] the same place. Do not use it for
[22:14] the same place. Do not use it for changing poses. Use it for style
[22:16] changing poses. Use it for style
[22:16] changing poses. Use it for style changes, clothes, colors, and things
[22:20] changes, clothes, colors, and things
[22:20] changes, clothes, colors, and things like that. For example, I can turn this
[22:22] like that. For example, I can turn this
[22:22] like that. For example, I can turn this image into a watercolor painting. I
[22:25] image into a watercolor painting. I
[22:25] image into a watercolor painting. I could add more watercolor related words
[22:27] could add more watercolor related words
[22:27] could add more watercolor related words to improve the result, but you get the
[22:29] to improve the result, but you get the
[22:29] to improve the result, but you get the idea. It keeps the image similar, but
[22:31] idea. It keeps the image similar, but
[22:31] idea. It keeps the image similar, but changes the style. I can also do an oil
[22:33] changes the style. I can also do an oil
[22:33] changes the style. I can also do an oil painting. And the result looks like this
[22:35] painting. And the result looks like this
[22:36] painting. And the result looks like this one, but the brush strokes are kind of
[22:38] one, but the brush strokes are kind of
[22:38] one, but the brush strokes are kind of subtle. So, I will add some brush
[22:40] subtle. So, I will add some brush
[22:40] subtle. So, I will add some brush strokes and impasto and make it more
[22:42] strokes and impasto and make it more
[22:42] strokes and impasto and make it more colorful. And this is the result. It
[22:45] colorful. And this is the result. It
[22:45] colorful. And this is the result. It looks more like how I like painting
[22:46] looks more like how I like painting
[22:46] looks more like how I like painting styles to look with visible brush
[22:48] styles to look with visible brush
[22:48] styles to look with visible brush strokes and more variety in the colors.
[22:51] strokes and more variety in the colors.
[22:51] strokes and more variety in the colors. It looks pretty nice. And moving now to
[22:53] It looks pretty nice. And moving now to
[22:53] It looks pretty nice. And moving now to the last workflow for single image
[22:55] the last workflow for single image
[22:55] the last workflow for single image editing. We will have more with multiple
[22:57] editing. We will have more with multiple
[22:57] editing. We will have more with multiple images in a minute. This one is useful
[22:59] images in a minute. This one is useful
[22:59] images in a minute. This one is useful for outpainting when you want to expand
[23:01] for outpainting when you want to expand
[23:02] for outpainting when you want to expand one or more sides of an image. So you
[23:04] one or more sides of an image. So you
[23:04] one or more sides of an image. So you have this node and you can decide the
[23:06] have this node and you can decide the
[23:06] have this node and you can decide the new ratio you want for the image and it
[23:08] new ratio you want for the image and it
[23:08] new ratio you want for the image and it automatically calculates how much it
[23:10] automatically calculates how much it
[23:10] automatically calculates how much it needs to add on the edges. Or you can
[23:12] needs to add on the edges. Or you can
[23:12] needs to add on the edges. Or you can choose the buy side option and drag the
[23:14] choose the buy side option and drag the
[23:14] choose the buy side option and drag the side you want to expand and choose how
[23:16] side you want to expand and choose how
[23:16] side you want to expand and choose how much you want to add. Then choose how
[23:19] much you want to add. Then choose how
[23:19] much you want to add. Then choose how big you want the final image to be and
[23:20] big you want the final image to be and
[23:20] big you want the final image to be and run it. And this is the result. We have
[23:23] run it. And this is the result. We have
[23:23] run it. And this is the result. We have that side expanded and the AI generated
[23:25] that side expanded and the AI generated
[23:25] that side expanded and the AI generated new details there based on the existing
[23:27] new details there based on the existing
[23:27] new details there based on the existing image. So you can do it really quickly.
[23:30] image. So you can do it really quickly.
[23:30] image. So you can do it really quickly. Choose the ratio you want and generate
[23:32] Choose the ratio you want and generate
[23:32] Choose the ratio you want and generate and the result is this one. So I hope
[23:34] and the result is this one. So I hope
[23:34] and the result is this one. So I hope you find this one useful because it can
[23:36] you find this one useful because it can
[23:36] you find this one useful because it can easily generate different ratios from
[23:38] easily generate different ratios from
[23:38] easily generate different ratios from your images. So far, we learned that we
[23:41] your images. So far, we learned that we
[23:41] your images. So far, we learned that we can do text to image and edit a single
[23:43] can do text to image and edit a single
[23:43] can do text to image and edit a single image in different ways. Now, it is time
[23:46] image in different ways. Now, it is time
[23:46] image in different ways. Now, it is time for multi-image editing since this model
[23:48] for multi-image editing since this model
[23:48] for multi-image editing since this model can use multiple images as references.
[23:51] can use multiple images as references.
[23:51] can use multiple images as references. And let me start with a fun one, a tryon
[23:53] And let me start with a fun one, a tryon
[23:53] And let me start with a fun one, a tryon workflow that lets you change the
[23:55] workflow that lets you change the
[23:55] workflow that lets you change the outfit. It is easy to use. You load one
[23:57] outfit. It is easy to use. You load one
[23:57] outfit. It is easy to use. You load one image of the person you want to dress
[23:59] image of the person you want to dress
[23:59] image of the person you want to dress up. I have this woman in green. Then,
[24:01] up. I have this woman in green. Then,
[24:01] up. I have this woman in green. Then, you load an image with only the outfit,
[24:03] you load an image with only the outfit,
[24:03] you load an image with only the outfit, like this t-shirt and jeans I have here.
[24:06] like this t-shirt and jeans I have here.
[24:06] like this t-shirt and jeans I have here. Then I suggest using a ratio similar to
[24:08] Then I suggest using a ratio similar to
[24:08] Then I suggest using a ratio similar to the person you want to dress for better
[24:10] the person you want to dress for better
[24:10] the person you want to dress for better results. In this case, I have this
[24:12] results. In this case, I have this
[24:12] results. In this case, I have this portrait ratio and I run it. And now the
[24:14] portrait ratio and I run it. And now the
[24:14] portrait ratio and I run it. And now the outfit changed from the dress to that
[24:16] outfit changed from the dress to that
[24:16] outfit changed from the dress to that t-shirt and jeans. But you can try a
[24:18] t-shirt and jeans. But you can try a
[24:18] t-shirt and jeans. But you can try a different ratio if you want. Though you
[24:20] different ratio if you want. Though you
[24:20] different ratio if you want. Though you might get some cropping. So if I try a
[24:22] might get some cropping. So if I try a
[24:22] might get some cropping. So if I try a square ratio now, you can see I still
[24:24] square ratio now, you can see I still
[24:24] square ratio now, you can see I still got the woman, but we got a crop above
[24:26] got the woman, but we got a crop above
[24:26] got the woman, but we got a crop above the knees compared to the original. I
[24:28] the knees compared to the original. I
[24:28] the knees compared to the original. I will put it back to a portrait ratio and
[24:30] will put it back to a portrait ratio and
[24:30] will put it back to a portrait ratio and then choose a different outfit. Maybe I
[24:32] then choose a different outfit. Maybe I
[24:32] then choose a different outfit. Maybe I want to add this jacket. you will need
[24:34] want to add this jacket. you will need
[24:34] want to add this jacket. you will need to adjust the prompt to match your
[24:36] to adjust the prompt to match your
[24:36] to adjust the prompt to match your outfit. You can see I still mentioned
[24:37] outfit. You can see I still mentioned
[24:37] outfit. You can see I still mentioned the t-shirt there. So, I will adjust it
[24:40] the t-shirt there. So, I will adjust it
[24:40] the t-shirt there. So, I will adjust it and mention that jacket instead. And now
[24:42] and mention that jacket instead. And now
[24:42] and mention that jacket instead. And now I got the woman wearing that jacket. You
[24:44] I got the woman wearing that jacket. You
[24:44] I got the woman wearing that jacket. You can have a subtle movement sometimes
[24:46] can have a subtle movement sometimes
[24:46] can have a subtle movement sometimes since that is what the Quen model does
[24:48] since that is what the Quen model does
[24:48] since that is what the Quen model does sometimes, but you can add a consistency
[24:50] sometimes, but you can add a consistency
[24:50] sometimes, but you can add a consistency Laura if you want. So, it reduces that
[24:52] Laura if you want. So, it reduces that
[24:52] Laura if you want. So, it reduces that movement. I am adding the Laura loader
[24:54] movement. I am adding the Laura loader
[24:54] movement. I am adding the Laura loader Pixaroma. I connect the Laura here and
[24:57] Pixaroma. I connect the Laura here and
[24:57] Pixaroma. I connect the Laura here and the model goes to the Laura node. Then I
[24:59] the model goes to the Laura node. Then I
[24:59] the model goes to the Laura node. Then I click add Laura and I go to the Quen 2.1
[25:02] click add Laura and I go to the Quen 2.1
[25:02] click add Laura and I go to the Quen 2.1 folder and I select the consistency
[25:04] folder and I select the consistency
[25:04] folder and I select the consistency Laura. Now I can run it again and you
[25:07] Laura. Now I can run it again and you
[25:07] Laura. Now I can run it again and you can see before the woman moved a little
[25:09] can see before the woman moved a little
[25:09] can see before the woman moved a little and after the Laura is added there is
[25:11] and after the Laura is added there is
[25:11] and after the Laura is added there is not that movement anymore. There is a
[25:13] not that movement anymore. There is a
[25:13] not that movement anymore. There is a little movement in the hand on the left
[25:15] little movement in the hand on the left
[25:15] little movement in the hand on the left for this seed but you can always try
[25:17] for this seed but you can always try
[25:17] for this seed but you can always try different seeds. Let's try now one that
[25:19] different seeds. Let's try now one that
[25:19] different seeds. Let's try now one that lets you add your logo on a product. In
[25:22] lets you add your logo on a product. In
[25:22] lets you add your logo on a product. In this case I have a black mug as the
[25:24] this case I have a black mug as the
[25:24] this case I have a black mug as the product and I have my logo here in
[25:26] product and I have my logo here in
[25:26] product and I have my logo here in black. So obviously black on black is
[25:29] black. So obviously black on black is
[25:29] black. So obviously black on black is not that visible. So in the prompt I
[25:31] not that visible. So in the prompt I
[25:31] not that visible. So in the prompt I added that I want the logo to be orange
[25:33] added that I want the logo to be orange
[25:33] added that I want the logo to be orange instead of black. And this is the result
[25:35] instead of black. And this is the result
[25:35] instead of black. And this is the result with the logo orange and on the mug.
[25:38] with the logo orange and on the mug.
[25:38] with the logo orange and on the mug. Again you can add the consistency Laura
[25:40] Again you can add the consistency Laura
[25:40] Again you can add the consistency Laura here also if you want to keep things in
[25:42] here also if you want to keep things in
[25:42] here also if you want to keep things in place. The third workflow lets you add a
[25:45] place. The third workflow lets you add a
[25:45] place. The third workflow lets you add a character into a scene. Now most of
[25:47] character into a scene. Now most of
[25:47] character into a scene. Now most of these three workflows are similar. They
[25:49] these three workflows are similar. They
[25:49] these three workflows are similar. They just use two images as a reference and
[25:51] just use two images as a reference and
[25:51] just use two images as a reference and the prompt is different. But I wanted to
[25:53] the prompt is different. But I wanted to
[25:53] the prompt is different. But I wanted to do them separately so you can see what
[25:55] do them separately so you can see what
[25:55] do them separately so you can see what you can do with the model. So in this
[25:57] you can do with the model. So in this
[25:57] you can do with the model. So in this case I have the scene which is this
[25:59] case I have the scene which is this
[25:59] case I have the scene which is this exterior image and this man in the suit.
[26:02] exterior image and this man in the suit.
[26:02] exterior image and this man in the suit. And if I run it I get that man in the
[26:04] And if I run it I get that man in the
[26:04] And if I run it I get that man in the scene. It can struggle sometimes with
[26:06] scene. It can struggle sometimes with
[26:06] scene. It can struggle sometimes with proportions and can make the man smaller
[26:09] proportions and can make the man smaller
[26:09] proportions and can make the man smaller or bigger sometimes. So I will try
[26:11] or bigger sometimes. So I will try
[26:11] or bigger sometimes. So I will try another one. But instead of standing, I
[26:13] another one. But instead of standing, I
[26:13] another one. But instead of standing, I want the man to sit on that armchair. Be
[26:16] want the man to sit on that armchair. Be
[26:16] want the man to sit on that armchair. Be careful what you tell it to do since if
[26:18] careful what you tell it to do since if
[26:18] careful what you tell it to do since if you mention something like a plastic
[26:20] you mention something like a plastic
[26:20] you mention something like a plastic chair or something that is not there, it
[26:22] chair or something that is not there, it
[26:22] chair or something that is not there, it will add it. So, make sure you mention
[26:24] will add it. So, make sure you mention
[26:24] will add it. So, make sure you mention the things that are already in the scene
[26:26] the things that are already in the scene
[26:26] the things that are already in the scene if you want him to sit on existing
[26:28] if you want him to sit on existing
[26:28] if you want him to sit on existing items. So, we got the man on the chair
[26:30] items. So, we got the man on the chair
[26:30] items. So, we got the man on the chair now, but we got again a little movement
[26:32] now, but we got again a little movement
[26:32] now, but we got again a little movement in the scene like it made space to fit
[26:34] in the scene like it made space to fit
[26:34] in the scene like it made space to fit the man there or something. So, use a
[26:37] the man there or something. So, use a
[26:37] the man there or something. So, use a consistency Laura if you want to keep it
[26:38] consistency Laura if you want to keep it
[26:38] consistency Laura if you want to keep it consistent and mention things that you
[26:41] consistent and mention things that you
[26:41] consistent and mention things that you do not want to change like keep the same
[26:43] do not want to change like keep the same
[26:43] do not want to change like keep the same scene identical or something like that.
[26:45] scene identical or something like that.
[26:45] scene identical or something like that. You can also copy a pose from a second
[26:47] You can also copy a pose from a second
[26:47] You can also copy a pose from a second image, but it can be tricky sometimes,
[26:50] image, but it can be tricky sometimes,
[26:50] image, but it can be tricky sometimes, though it can be done. I have this
[26:52] though it can be done. I have this
[26:52] though it can be done. I have this portrait of the woman, and I want her to
[26:54] portrait of the woman, and I want her to
[26:54] portrait of the woman, and I want her to do some yoga poses, like in this image.
[26:57] do some yoga poses, like in this image.
[26:57] do some yoga poses, like in this image. You can see how I created the prompt
[26:59] You can see how I created the prompt
[26:59] You can see how I created the prompt where you mention how you want image one
[27:01] where you mention how you want image one
[27:01] where you mention how you want image one to have the same pose as image two, and
[27:04] to have the same pose as image two, and
[27:04] to have the same pose as image two, and so on. So, we got the woman in a similar
[27:06] so on. So, we got the woman in a similar
[27:06] so on. So, we got the woman in a similar pose. It is not identical, but it is
[27:09] pose. It is not identical, but it is
[27:09] pose. It is not identical, but it is similar. Sometimes, it can also make the
[27:11] similar. Sometimes, it can also make the
[27:11] similar. Sometimes, it can also make the person's head bigger. I am not sure why,
[27:13] person's head bigger. I am not sure why,
[27:14] person's head bigger. I am not sure why, but it can struggle with getting the
[27:15] but it can struggle with getting the
[27:15] but it can struggle with getting the proportions right.
[27:17] proportions right.
[27:17] proportions right. For the next workflow, I will use three
[27:20] For the next workflow, I will use three
[27:20] For the next workflow, I will use three images as references. I have a portrait
[27:22] images as references. I have a portrait
[27:22] images as references. I have a portrait of a man, then a mug with a logo on it,
[27:25] of a man, then a mug with a logo on it,
[27:25] of a man, then a mug with a logo on it, and a home interior. And I want to
[27:27] and a home interior. And I want to
[27:27] and a home interior. And I want to create a scene with all three subjects.
[27:29] create a scene with all three subjects.
[27:29] create a scene with all three subjects. You can see the format I used to mention
[27:31] You can see the format I used to mention
[27:31] You can see the format I used to mention each image in the prompt and explain how
[27:33] each image in the prompt and explain how
[27:33] each image in the prompt and explain how I want everything to look. And here is
[27:35] I want everything to look. And here is
[27:35] I want everything to look. And here is the result. It is the right man and the
[27:38] the result. It is the right man and the
[27:38] the result. It is the right man and the right mug, but it is still not quite
[27:40] right mug, but it is still not quite
[27:40] right mug, but it is still not quite perfect in the way he is sitting on the
[27:42] perfect in the way he is sitting on the
[27:42] perfect in the way he is sitting on the chair. So, try a lot of seeds until you
[27:44] chair. So, try a lot of seeds until you
[27:44] chair. So, try a lot of seeds until you get one that looks good. Let's try the
[27:47] get one that looks good. Let's try the
[27:47] get one that looks good. Let's try the next workflow, which uses four images as
[27:49] next workflow, which uses four images as
[27:49] next workflow, which uses four images as references. But keep in mind that the
[27:51] references. But keep in mind that the
[27:51] references. But keep in mind that the more images it has to handle, the more
[27:53] more images it has to handle, the more
[27:54] more images it has to handle, the more mistakes it can make. It is kind of like
[27:56] mistakes it can make. It is kind of like
[27:56] mistakes it can make. It is kind of like asking you to remember a lot of things
[27:58] asking you to remember a lot of things
[27:58] asking you to remember a lot of things at once. You might not remember every
[28:00] at once. You might not remember every
[28:00] at once. You might not remember every single detail perfectly. So, for this
[28:03] single detail perfectly. So, for this
[28:03] single detail perfectly. So, for this one, I want a woman with a cat and a dog
[28:05] one, I want a woman with a cat and a dog
[28:06] one, I want a woman with a cat and a dog outside on that terrace. You can use
[28:08] outside on that terrace. You can use
[28:08] outside on that terrace. You can use different custom ratios, but I preferred
[28:10] different custom ratios, but I preferred
[28:10] different custom ratios, but I preferred square here so it can use that exterior
[28:12] square here so it can use that exterior
[28:12] square here so it can use that exterior scene better since it has the same
[28:14] scene better since it has the same
[28:14] scene better since it has the same ratio. And here is the result. It has
[28:17] ratio. And here is the result. It has
[28:17] ratio. And here is the result. It has everything there. It just decided to
[28:19] everything there. It just decided to
[28:19] everything there. It just decided to hide the hands, maybe because it knew it
[28:21] hide the hands, maybe because it knew it
[28:21] hide the hands, maybe because it knew it could struggle with them and decided to
[28:23] could struggle with them and decided to
[28:23] could struggle with them and decided to avoid the problem. The next workflow
[28:25] avoid the problem. The next workflow
[28:25] avoid the problem. The next workflow uses six images as references. And as
[28:28] uses six images as references. And as
[28:28] uses six images as references. And as you saw, you can add multiple images
[28:30] you saw, you can add multiple images
[28:30] you saw, you can add multiple images just by adding another load image node
[28:32] just by adding another load image node
[28:32] just by adding another load image node and connecting it to the text encode
[28:33] and connecting it to the text encode
[28:34] and connecting it to the text encode quen node. And the result is this group
[28:36] quen node. And the result is this group
[28:36] quen node. And the result is this group photo with all six people from the
[28:38] photo with all six people from the
[28:38] photo with all six people from the reference images. So it is a little
[28:40] reference images. So it is a little
[28:40] reference images. So it is a little better than flux client when it comes to
[28:42] better than flux client when it comes to
[28:42] better than flux client when it comes to using multiple reference images. For the
[28:44] using multiple reference images. For the
[28:44] using multiple reference images. For the next one, it uses two images as
[28:47] next one, it uses two images as
[28:47] next one, it uses two images as references and we have a prompt
[28:48] references and we have a prompt
[28:48] references and we have a prompt enhancer. So we get better prompts for
[28:51] enhancer. So we get better prompts for
[28:51] enhancer. So we get better prompts for editing. And the last one is basically
[28:53] editing. And the last one is basically
[28:53] editing. And the last one is basically the first workflow with a turbola. So I
[28:56] the first workflow with a turbola. So I
[28:56] the first workflow with a turbola. So I will not present that one in detail. It
[28:58] will not present that one in detail. It
[28:58] will not present that one in detail. It is just a faster version. So I will show
[29:00] is just a faster version. So I will show
[29:00] is just a faster version. So I will show this one as the last workflow. I am
[29:03] this one as the last workflow. I am
[29:03] this one as the last workflow. I am using two images and this is the idea I
[29:05] using two images and this is the idea I
[29:05] using two images and this is the idea I have for those two images. When I run
[29:07] have for those two images. When I run
[29:07] have for those two images. When I run it, I get a more detailed editing
[29:09] it, I get a more detailed editing
[29:09] it, I get a more detailed editing prompt. And this is the final result,
[29:11] prompt. And this is the final result,
[29:12] prompt. And this is the final result, the woman in that outfit on a different
[29:13] the woman in that outfit on a different
[29:13] the woman in that outfit on a different background. But maybe I want a different
[29:15] background. But maybe I want a different
[29:16] background. But maybe I want a different type of edit, not an outfit change. So I
[29:18] type of edit, not an outfit change. So I
[29:18] type of edit, not an outfit change. So I am adding this cat. Then I add a short
[29:21] am adding this cat. Then I add a short
[29:21] am adding this cat. Then I add a short prompt saying that I want the woman to
[29:22] prompt saying that I want the woman to
[29:22] prompt saying that I want the woman to hold the cat in her arms and I want them
[29:25] hold the cat in her arms and I want them
[29:25] hold the cat in her arms and I want them to be in a jungle. You can see I got a
[29:27] to be in a jungle. You can see I got a
[29:27] to be in a jungle. You can see I got a more detailed prompt here that explains
[29:29] more detailed prompt here that explains
[29:29] more detailed prompt here that explains better how to edit the images using the
[29:31] better how to edit the images using the
[29:31] better how to edit the images using the right image tagging. And this is the
[29:33] right image tagging. And this is the
[29:33] right image tagging. And this is the final result with the woman in the
[29:34] final result with the woman in the
[29:34] final result with the woman in the jungle holding that cat. So, it works
[29:36] jungle holding that cat. So, it works
[29:36] jungle holding that cat. So, it works quite well. That's all for today. A big
[29:40] quite well. That's all for today. A big
[29:40] quite well. That's all for today. A big thank you to all the legends, everyone
[29:42] thank you to all the legends, everyone
[29:42] thank you to all the legends, everyone who joined the channel membership and
[29:44] who joined the channel membership and
[29:44] who joined the channel membership and everyone who donated to support the
[29:45] everyone who donated to support the
[29:45] everyone who donated to support the channel. I hope you enjoyed the video.
[29:47] channel. I hope you enjoyed the video.
[29:48] channel. I hope you enjoyed the video. If you did, leave a like and a comment
[29:50] If you did, leave a like and a comment
[29:50] If you did, leave a like and a comment to help with the YouTube algorithm.
[29:52] to help with the YouTube algorithm.
[29:52] to help with the YouTube algorithm. Thanks for watching and have a great
[29:53] Thanks for watching and have a great
[29:53] Thanks for watching and have a great day.
[29:56] day.
[29:56] day. [music]
[30:02] [music]
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-garfe67z` — delete when done._
