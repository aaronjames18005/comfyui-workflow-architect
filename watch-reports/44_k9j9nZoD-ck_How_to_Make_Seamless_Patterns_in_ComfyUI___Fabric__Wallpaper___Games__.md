[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-s7phxkuf
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=k9j9nZoD-ck
- **Title:** How to Make Seamless Patterns in ComfyUI | Fabric, Wallpaper & Games (Ep44)
- **Uploader:** pixaroma
- **Duration:** 12:17 (737.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 205 segments (via captions (en-US, manual, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en-US, manual, unknown)._

```
[00:00] Generate a pattern that repeats with no visible line.
[00:03] Print it on fabric, or cover a whole floor in your game with it.
[00:07] You can start from a photo of a mug you like, or from just a few words.
[00:11] I generated all of these in ComfyUI, on my own computer.
[00:16] Welcome to a new episode.
[00:18] Today I will show you how to generate seamless patterns
[00:21] in ComfyUI, with two new Pixaroma nodes.
[00:25] I wanted to make seamless patterns for a while now, but for me only SDXL could
[00:30] really do it, and it was not so good at following the prompt, or at quality.
[00:34] Now I can finally do it with the newer models.
[00:37] One makes the edges of the image join.
[00:39] The other one shows the pattern repeated, like on a wall or on
[00:43] a piece of fabric, so you can check it with your own eyes.
[00:46] I made eight workflows with four models,
[00:49] so you can pick the one that fits your card and your license.
[00:52] We will test them all, and see what each
[00:54] model does well, and where it struggles.
[00:57] These workflows use two new nodes,
[01:00] so please check two things before you open them.
[01:03] For the Pixaroma nodes you just need the latest version,
[01:06] and the update steps are on the help page, with the link in the description.
[01:10] I tested the workflows on the newest ComfyUI,
[01:13] so if yours is older, update it too.
[01:18] In the description you have a free download
[01:20] with all the workflows of this episode.
[01:22] Inside there is a folder with the eight workflows,
[01:25] and a folder called Media Inputs with the photo of a mug.
[01:29] I use that photo later in the video.
[01:31] Copy it straight into your ComfyUI input folder,
[01:34] so the workflow opens with it in place.
[01:36] The notes work the same way as in the last episodes.
[01:39] Download Models tells you which files you need and where they go.
[01:43] The Info buttons open the other notes, like How to Use and Run Times.
[01:48] The blue nodes with a number are the steps you
[01:50] set, and you can leave the rest as it is.
[01:55] I have this tile of roses.
[01:57] When I place it next to itself, the flowers carry on across
[02:00] the join, so you cannot tell where one tile ends.
[02:04] That is what a seamless pattern is,
[02:06] and wallpaper is printed like that too, from one small tile.
[02:10] Many people think it is enough to write seamless in the prompt.
[02:13] So I tried that in a normal workflow.
[02:16] When I placed the image next to itself,
[02:18] there was a clear line where the edges meet.
[02:20] You can see it right here.
[02:22] The model does not know that the left edge has to continue on the right side.
[02:26] It only sees one image.
[02:28] That is why I made two new nodes for this.
[02:32] The first one is Seamless Tile Pixaroma,
[02:34] and it goes right after the model loader.
[02:37] On Both, every edge joins, so the pattern repeats in every direction.
[02:41] Left and right joins only those two edges, for a border.
[02:45] Off gives you a normal image again.
[02:47] I leave it on Both.
[02:48] It changes the model and also the VAE, so the VAE Decode node
[02:53] takes its VAE from Seamless Tile, and when I tried a plain
[02:56] VAE instead, I still got a faint line at the edges.
[03:00] It works with the models on screen, and with another
[03:02] model it just tells you that it does not know it yet.
[03:07] To see if a pattern really works, you need to see it repeated,
[03:10] and that is what Seamless Preview Pixaroma does.
[03:14] You click the view row to pick how it repeats.
[03:17] Offset moves the tile by half, so the four corners meet
[03:20] in the middle, where a line would be easy to see.
[03:23] Half-drop moves every second column down by half a tile.
[03:27] Half-brick does that with the rows, like bricks in a wall.
[03:30] These two only work for a tile made for that layout.
[03:33] The workflows here make the normal repeat,
[03:36] so you see a line where the rows meet.
[03:38] It also checks the edges for you.
[03:40] Pass means no line where the edges meet, and fail means a line you can see.
[03:45] Warn means you should look closer, because it can be a line that
[03:49] belongs to the pattern, like the gap between two planks.
[03:52] The check looks only at the join, not at the image itself.
[03:56] A tester on Discord used a game texture prompt on cherries,
[04:00] and when I tried it, the tile got plank lines.
[04:03] Those lines repeated as stripes, and the check still said pass.
[04:07] So look at the repeat too.
[04:11] So let me start with the first workflow, which uses Krea 2.
[04:15] You need three files, and the Download Models note has
[04:18] a button for each, with the folder where it goes.
[04:21] In step one you describe your pattern, not a scene.
[04:25] I start my prompt with the words on screen,
[04:27] and then I name the kind of print, and here it is an English
[04:30] chintz, a flower print you often see on old curtains and sofas.
[04:34] Then I describe the flowers and how they are painted,
[04:37] and I pick one colour for the background.
[04:40] At the end, I ask for the flowers to fill the whole
[04:43] surface evenly, so no corner stays empty.
[04:46] You do not need the word seamless here,
[04:48] because the node makes the edges join anyway.
[04:51] In step two you pick the size of one tile.
[04:54] I use the biggest one, because the flowers came out at
[04:57] a natural size there, and smaller on the small size.
[05:01] In step three, F gives you the same pattern
[05:03] every Run, and R gives you a new one.
[05:06] I leave Seamless Tile on Both, and now I will run the workflow.
[05:10] It took about thirteen seconds for me.
[05:13] And this is the result.
[05:14] In the Offset view the corners meet in the middle,
[05:17] and I cannot see where the tile ends.
[05:19] Before Save Image there is a switch, and on it, Tile saves the one tile you use
[05:24] in other apps, and Repeated pattern saves the bigger image from the preview.
[05:29] If you want to print it, click the gear on
[05:31] Save Image and turn on Print resolution.
[05:34] The pixels stay the same, but print apps then open the file at its print size.
[05:39] Just keep in mind that the Krea 2 license has a limit
[05:41] for paid work, and you can read it on screen.
[05:46] If you want to sell what you make, the second workflow uses Z-Image Turbo.
[05:52] Its license lets you use the images for anything, and it is also very fast.
[05:57] It is good at real materials, so this time I asked for an
[06:00] old brick wall, painted white, seen straight from above.
[06:04] For a texture like this, my prompt starts with the words on screen.
[06:08] It also asks for flat, even light, so no corner is darker than the rest.
[06:13] In about two seconds I got this wall.
[06:15] The bricks continue across every edge.
[06:18] My prompt asked for about eight rows of bricks, and I got a few more,
[06:22] so next time I would ask for fewer rows, because fewer rows give you bigger bricks.
[06:28] The third workflow uses FLUX 2 Klein, and it is the fastest one here.
[06:33] It takes under two seconds.
[06:36] Its license is non-commercial, so for paid work you use the Z-Image workflow.
[06:41] This time my prompt is a spaceship floor,
[06:44] made of steel panels with yellow hazard stripes.
[06:47] When I zoomed in, some panels had tiny made-up letters on them.
[06:51] That is why I look at every tile at full size,
[06:55] and I try another seed when I see them.
[06:59] FLUX 3 Klein is the newest model in these workflows,
[07:02] and before you can download it, you need a free approval on Hugging Face.
[07:06] You log in, and you open the model page with
[07:09] the button in the Download Models note.
[07:11] Then you click Agree.
[07:12] Now the download links work.
[07:14] I used it for a texture for a fantasy game, with hand-painted stone
[07:18] tiles and a bit of moss in the gaps, and after about two seconds,
[07:22] the painted edges of the stones carry on across the join.
[07:26] Its license also has a limit for paid work, so read it before you sell anything.
[07:32] I have this photo of a mug with blue tulips,
[07:35] and I want a new pattern in the same style.
[07:38] The fifth workflow uses AI Prompt Pixaroma,
[07:41] a small model that looks at your image and writes the prompt for you.
[07:45] It uses the same model that already reads the prompt
[07:48] for Krea 2, so there is nothing new to download.
[07:51] That keeps it fast.
[07:52] When I left its box empty, the tulips came out with thin outlines.
[07:56] So I typed my wish in the box, and now they are solid, like on the mug.
[08:01] The new pattern is not a copy of your photo,
[08:04] because Krea 2 generates its own tulips in the same style.
[08:08] I also learned to write a wish as what I want
[08:10] to see, and not as what I do not want.
[08:14] The sixth workflow starts from a few words, so I typed my idea in AI Prompt.
[08:20] It turned my idea into a full pattern prompt,
[08:23] and you can read it in the lower box.
[08:25] I always read it first.
[08:26] When the idea names no style, it picks one,
[08:29] and when I tried, it usually chose hand-drawn ink.
[08:33] If you want watercolour instead, just add that word to your idea.
[08:37] In the settings of AI Prompt, under Presets,
[08:40] there is also one for fabric prints and one for game textures.
[08:46] The seventh workflow makes several patterns in one Run, one for each idea.
[08:50] You write one idea per row in Prompt Each,
[08:53] and the Add row button gives you another row.
[08:56] AI Prompt writes a prompt for every idea.
[08:59] Then Image Grid shows all the tiles together,
[09:02] so you can pick the ones you like.
[09:04] My four ideas took about one minute together.
[09:07] Seamless Preview shows them one at a time, with its arrows.
[09:13] The last workflow turns a tile into a material for 3D
[09:17] programs like Blender, so it needs more than colour.
[09:20] A 3D material also needs to know which parts are deep and which parts are shiny.
[09:25] So I asked FLUX 3 Klein for cobblestones seen
[09:28] from above, with dark gaps between the stones.
[09:32] Then Seamless Material Pixaroma turns that tile into five maps,
[09:36] and every map joins at the edges, just like the tile.
[09:40] It uses no model, so it takes less than a second.
[09:43] You type a name in save to, and it saves the five files
[09:47] in a new folder, with names that Blender understands.
[09:50] The height comes from the brightness, so dark means deep.
[09:54] That works well for stone, bricks and wood, but on a print with dark flowers,
[09:59] the flowers would look like holes, so I use it only on materials.
[10:05] As a bonus, I will show you how to put this material on an object in Blender.
[10:10] The first time, go to Edit, Preferences,
[10:13] Add-ons, search for Node Wrangler,
[10:15] and tick it, because it comes with Blender but it is switched off.
[10:19] I add a plane, I open the Shading tab, and I click New to give it a material.
[10:24] Then I click the Principled BSDF node and press Ctrl+Shift+T.
[10:30] In the folder from ComfyUI, I select all five
[10:33] files and click Add Principled Texture Setup.
[10:36] Node Wrangler connects the colour, the roughness, the normal map and the height.
[10:41] You do not have to wire anything.
[10:44] The tile shows only once on the plane, so in the Mapping node I set the
[10:47] scale to four, and now it repeats four times each way with no line.
[10:52] Here is the floor with only the colour.
[10:54] And now with the roughness, the normal and the
[10:57] height, so you can see the depth they add.
[11:01] There is one kind of pattern that still does not work well,
[11:04] and that is long diagonal stripes, like a candy cane.
[11:08] The stripes join at the edge, but halfway across the tile they bend or
[11:13] break, because the model cannot count how many stripes fit in one tile.
[11:17] Straight stripes and plaid came out clean when I tried them.
[11:22] And that was all eight workflows to generate seamless patterns and materials.
[11:26] You can download all the workflows for free, the link is in the description.
[11:31] If this episode helped you, a like or a hype
[11:33] in the first week helps the channel a lot.
[11:35] And if you'd like to support the channel,
[11:37] you can become a member with the Join button.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-s7phxkuf` — delete when done._
