[watch] working dir: /Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-w30oupyd
[watch] checking metadata/captions via yt-dlp…

# watch: video report

- **Source:** https://www.youtube.com/watch?v=MxDXleDkVvM
- **Title:** Pause LLM Text and Create a Reusable Prompt Library in ComfyUI (Ep28)
- **Uploader:** pixaroma
- **Duration:** 16:55 (1015.0s)
- **Detail:** transcript
- **Frames:** skipped (transcript detail)
- **Transcript:** 940 segments (via captions (en, automatic, unknown))

## Frames

_No frames extracted._

## Transcript

_Source: captions (en, automatic, unknown)._

```
[00:00] What if you could organize all your
[00:01] What if you could organize all your
[00:01] What if you could organize all your favorite prompts, insert them into any
[00:03] favorite prompts, insert them into any
[00:03] favorite prompts, insert them into any comfy UI workflow in seconds, and even
[00:06] comfy UI workflow in seconds, and even
[00:06] comfy UI workflow in seconds, and even randomize them for endless variations?
[00:08] randomize them for endless variations?
[00:09] randomize them for endless variations? In this tutorial, I'll show you how to
[00:11] In this tutorial, I'll show you how to
[00:11] In this tutorial, I'll show you how to build and manage a powerful prompt tag
[00:13] build and manage a powerful prompt tag
[00:13] build and manage a powerful prompt tag library, so you can stop rewriting the
[00:15] library, so you can stop rewriting the
[00:15] library, so you can stop rewriting the same prompts again and again. I'll also
[00:18] same prompts again and again. I'll also
[00:18] same prompts again and again. I'll also show you how to pause your workflow
[00:19] show you how to pause your workflow
[00:19] show you how to pause your workflow after an LLM generates text, edit the
[00:22] after an LLM generates text, edit the
[00:22] after an LLM generates text, edit the result manually, and then continue the
[00:24] result manually, and then continue the
[00:24] result manually, and then continue the workflow using your modified version. I
[00:26] workflow using your modified version. I
[00:26] workflow using your modified version. I am adding a version check node, so you
[00:28] am adding a version check node, so you
[00:28] am adding a version check node, so you can see what version of comfy UI and
[00:30] can see what version of comfy UI and
[00:30] can see what version of comfy UI and pixel Roman nodes I have at the time of
[00:32] pixel Roman nodes I have at the time of
[00:32] pixel Roman nodes I have at the time of this recording. You need this version or
[00:35] this recording. You need this version or
[00:35] this recording. You need this version or a newer one for the workflow to work.
[00:37] a newer one for the workflow to work.
[00:37] a newer one for the workflow to work. Download the free workflows, check the
[00:39] Download the free workflows, check the
[00:39] Download the free workflows, check the video description, and let's get started
[00:41] video description, and let's get started
[00:41] video description, and let's get started with the first workflow. I will use a
[00:44] with the first workflow. I will use a
[00:44] with the first workflow. I will use a create two workflow to show you some
[00:45] create two workflow to show you some
[00:45] create two workflow to show you some examples, but you should already know
[00:47] examples, but you should already know
[00:47] examples, but you should already know how to get the models and everything
[00:49] how to get the models and everything
[00:49] how to get the models and everything else you need from the previous
[00:50] else you need from the previous
[00:50] else you need from the previous episodes. The only thing that is
[00:52] episodes. The only thing that is
[00:52] episodes. The only thing that is different from the previous workflow is
[00:54] different from the previous workflow is
[00:54] different from the previous workflow is this clip model. I replaced it with one
[00:57] this clip model. I replaced it with one
[00:57] this clip model. I replaced it with one that does not refuse to generate some of
[00:58] that does not refuse to generate some of
[00:58] that does not refuse to generate some of my prompts like the default clip model
[01:00] my prompts like the default clip model
[01:00] my prompts like the default clip model sometimes does.
[01:02] sometimes does.
[01:02] sometimes does. You can read more about that model here
[01:04] You can read more about that model here
[01:04] You can read more about that model here and find other versions if you want to
[01:06] and find other versions if you want to
[01:06] and find other versions if you want to try them.
[01:07] try them.
[01:07] try them. I am running the workflow first, so you
[01:08] I am running the workflow first, so you
[01:08] I am running the workflow first, so you can see what it does. It is just a
[01:10] can see what it does. It is just a
[01:10] can see what it does. It is just a simple text to image workflow. Instead
[01:13] simple text to image workflow. Instead
[01:13] simple text to image workflow. Instead of adding the prompt directly inside the
[01:15] of adding the prompt directly inside the
[01:15] of adding the prompt directly inside the clip text encode node, I added it to
[01:18] clip text encode node, I added it to
[01:18] clip text encode node, I added it to this new prompt pixel Roman node and
[01:20] this new prompt pixel Roman node and
[01:20] this new prompt pixel Roman node and connected it to the input where we
[01:22] connected it to the input where we
[01:22] connected it to the input where we normally enter our prompts. Until now, I
[01:25] normally enter our prompts. Until now, I
[01:25] normally enter our prompts. Until now, I used the previous text pixel Roman node
[01:27] used the previous text pixel Roman node
[01:27] used the previous text pixel Roman node to add prompts or prompt stack and other
[01:29] to add prompts or prompt stack and other
[01:30] to add prompts or prompt stack and other pixel Roman nodes, but this new node
[01:32] pixel Roman nodes, but this new node
[01:32] pixel Roman nodes, but this new node called prompt pixel Roman is a little
[01:34] called prompt pixel Roman is a little
[01:34] called prompt pixel Roman is a little different. As you can see here, we have
[01:37] different. As you can see here, we have
[01:37] different. As you can see here, we have some commands and tags that we can use.
[01:40] some commands and tags that we can use.
[01:40] some commands and tags that we can use. Let me show you with a real example.
[01:42] Let me show you with a real example.
[01:42] Let me show you with a real example. Instead of typing this long prompt every
[01:44] Instead of typing this long prompt every
[01:44] Instead of typing this long prompt every time, I will delete it. As I type, it
[01:47] time, I will delete it. As I type, it
[01:47] time, I will delete it. As I type, it shows suggestions for the tags you can
[01:49] shows suggestions for the tags you can
[01:49] shows suggestions for the tags you can use.
[01:50] use.
[01:50] use. If I type the @ sign, the one you
[01:52] If I type the @ sign, the one you
[01:52] If I type the @ sign, the one you usually use to tag people on Discord or
[01:54] usually use to tag people on Discord or
[01:54] usually use to tag people on Discord or YouTube, it lets you insert a prompt
[01:57] YouTube, it lets you insert a prompt
[01:57] YouTube, it lets you insert a prompt that you have already defined. All those
[01:59] that you have already defined. All those
[01:59] that you have already defined. All those prompts are saved in a library that you
[02:01] prompts are saved in a library that you
[02:01] prompts are saved in a library that you create. If you click this tags button, a
[02:03] create. If you click this tags button, a
[02:03] create. If you click this tags button, a new tag library opens with a lot of
[02:05] new tag library opens with a lot of
[02:05] new tag library opens with a lot of options to organize your tags. I will
[02:08] options to organize your tags. I will
[02:08] options to organize your tags. I will click on these three dots and then
[02:09] click on these three dots and then
[02:09] click on these three dots and then choose delete everything so I can start
[02:12] choose delete everything so I can start
[02:12] choose delete everything so I can start with a clean library.
[02:14] with a clean library.
[02:14] with a clean library. On the left, we have two types of
[02:16] On the left, we have two types of
[02:16] On the left, we have two types of categories, text categories and list
[02:18] categories, text categories and list
[02:18] categories, text categories and list categories.
[02:20] categories.
[02:20] categories. I will explain the difference in a few
[02:21] I will explain the difference in a few
[02:21] I will explain the difference in a few minutes.
[02:22] minutes.
[02:22] minutes. Let me add a new text category first. I
[02:25] Let me add a new text category first. I
[02:25] Let me add a new text category first. I will call it styles since I want to save
[02:27] will call it styles since I want to save
[02:27] will call it styles since I want to save some art styles that I can easily reuse.
[02:29] some art styles that I can easily reuse.
[02:29] some art styles that I can easily reuse. Here you type a short tag name, the word
[02:32] Here you type a short tag name, the word
[02:32] Here you type a short tag name, the word you will use later when you want to
[02:33] you will use later when you want to
[02:33] you will use later when you want to insert it. Then you enter the longer
[02:36] insert it. Then you enter the longer
[02:36] insert it. Then you enter the longer prompt that should be inserted when that
[02:37] prompt that should be inserted when that
[02:37] prompt that should be inserted when that tag is used.
[02:39] tag is used.
[02:39] tag is used. This is where you save those long
[02:40] This is where you save those long
[02:40] This is where you save those long prompts that take time to type every
[02:42] prompts that take time to type every
[02:42] prompts that take time to type every time.
[02:43] time.
[02:43] time. Then you click create tag and the tag is
[02:46] Then you click create tag and the tag is
[02:46] Then you click create tag and the tag is added to the library.
[02:48] added to the library.
[02:48] added to the library. You can see that this category now
[02:49] You can see that this category now
[02:49] You can see that this category now contains one tag. From here, you can
[02:52] contains one tag. From here, you can
[02:52] contains one tag. From here, you can insert it into the prompt, delete it, or
[02:55] insert it into the prompt, delete it, or
[02:55] insert it into the prompt, delete it, or edit either the tag name or the long
[02:57] edit either the tag name or the long
[02:57] edit either the tag name or the long prompt at any time.
[02:59] prompt at any time.
[02:59] prompt at any time. Let me add another one for watercolor
[03:00] Let me add another one for watercolor
[03:00] Let me add another one for watercolor painting. Maybe I will just call it
[03:02] painting. Maybe I will just call it
[03:02] painting. Maybe I will just call it watercolor to keep it shorter, then
[03:04] watercolor to keep it shorter, then
[03:04] watercolor to keep it shorter, then paste in the longer prompt. By the way,
[03:07] paste in the longer prompt. By the way,
[03:07] paste in the longer prompt. By the way, before you save a tag, you can choose
[03:09] before you save a tag, you can choose
[03:09] before you save a tag, you can choose which category it belongs to or create a
[03:11] which category it belongs to or create a
[03:11] which category it belongs to or create a new category if you need one.
[03:13] new category if you need one.
[03:13] new category if you need one. I will leave this one in styles and
[03:15] I will leave this one in styles and
[03:15] I will leave this one in styles and click create. Now, let me create a
[03:17] click create. Now, let me create a
[03:17] click create. Now, let me create a different category, maybe one for
[03:19] different category, maybe one for
[03:19] different category, maybe one for characters.
[03:20] characters.
[03:20] characters. One thing you should know is that it
[03:21] One thing you should know is that it
[03:21] One thing you should know is that it depends on which category you currently
[03:23] depends on which category you currently
[03:23] depends on which category you currently have selected. If you have all selected,
[03:27] have selected. If you have all selected,
[03:27] have selected. If you have all selected, it will show every tag, but when you
[03:29] it will show every tag, but when you
[03:29] it will show every tag, but when you create a new tag, you still need to
[03:31] create a new tag, you still need to
[03:31] create a new tag, you still need to choose which category it should be saved
[03:33] choose which category it should be saved
[03:33] choose which category it should be saved in.
[03:34] in.
[03:34] in. If you have styles selected, for
[03:36] If you have styles selected, for
[03:36] If you have styles selected, for example, new tags will be saved there
[03:38] example, new tags will be saved there
[03:38] example, new tags will be saved there unless you change the category. Let's
[03:40] unless you change the category. Let's
[03:40] unless you change the category. Let's say I have all tags selected and I
[03:43] say I have all tags selected and I
[03:43] say I have all tags selected and I create a tag for this bunny. Here I
[03:45] create a tag for this bunny. Here I
[03:45] create a tag for this bunny. Here I write the description of that bunny.
[03:47] write the description of that bunny.
[03:47] write the description of that bunny. Since I am on all tags, it would
[03:49] Since I am on all tags, it would
[03:49] Since I am on all tags, it would normally save it in the default text
[03:51] normally save it in the default text
[03:51] normally save it in the default text category, which works like an
[03:52] category, which works like an
[03:53] category, which works like an uncategorized folder. But in this case,
[03:55] uncategorized folder. But in this case,
[03:55] uncategorized folder. But in this case, I will choose the characters category
[03:57] I will choose the characters category
[03:57] I will choose the characters category before creating the tag. Now that I have
[04:00] before creating the tag. Now that I have
[04:00] before creating the tag. Now that I have three tags across two categories, I can
[04:02] three tags across two categories, I can
[04:02] three tags across two categories, I can show you how to use them. The moment I
[04:04] show you how to use them. The moment I
[04:04] show you how to use them. The moment I type the at sign, it lets me search
[04:07] type the at sign, it lets me search
[04:07] type the at sign, it lets me search through all the tags. The list is
[04:09] through all the tags. The list is
[04:09] through all the tags. The list is filtered as I type more letters.
[04:11] filtered as I type more letters.
[04:12] filtered as I type more letters. Let's say I select the bunny tag, then
[04:14] Let's say I select the bunny tag, then
[04:14] Let's say I select the bunny tag, then insert another tag and choose one of the
[04:16] insert another tag and choose one of the
[04:16] insert another tag and choose one of the styles.
[04:17] styles.
[04:17] styles. Now when I run the workflow, I should
[04:19] Now when I run the workflow, I should
[04:19] Now when I run the workflow, I should get that bunny in a watercolor style, as
[04:22] get that bunny in a watercolor style, as
[04:22] get that bunny in a watercolor style, as you can see here.
[04:23] you can see here.
[04:23] you can see here. Now let's say I want a different style.
[04:26] Now let's say I want a different style.
[04:26] Now let's say I want a different style. I will replace the watercolor tag with
[04:28] I will replace the watercolor tag with
[04:28] I will replace the watercolor tag with the oil painting tag and run it again.
[04:31] the oil painting tag and run it again.
[04:31] the oil painting tag and run it again. Now the result is the same bunny, but in
[04:33] Now the result is the same bunny, but in
[04:33] Now the result is the same bunny, but in an oil painting style. I am going back
[04:36] an oil painting style. I am going back
[04:36] an oil painting style. I am going back to the tag library. With the styles
[04:38] to the tag library. With the styles
[04:38] to the tag library. With the styles category selected, I will add a new one
[04:40] category selected, I will add a new one
[04:40] category selected, I will add a new one called steampunk, just to have some more
[04:43] called steampunk, just to have some more
[04:43] called steampunk, just to have some more variety.
[04:44] variety.
[04:44] variety. Back in the prompt Pix-A-Roma node,
[04:46] Back in the prompt Pix-A-Roma node,
[04:46] Back in the prompt Pix-A-Roma node, instead of selecting each style
[04:48] instead of selecting each style
[04:48] instead of selecting each style individually, I will use the asterisk
[04:51] individually, I will use the asterisk
[04:51] individually, I will use the asterisk sign.
[04:52] sign.
[04:52] sign. That lets me choose an entire category
[04:55] That lets me choose an entire category
[04:55] That lets me choose an entire category instead of a single tag.
[04:57] instead of a single tag.
[04:57] instead of a single tag. You can see here that the styles
[04:58] You can see here that the styles
[04:58] You can see here that the styles category has three tags.
[05:00] category has three tags.
[05:00] category has three tags. If I select it and expand this, you can
[05:03] If I select it and expand this, you can
[05:03] If I select it and expand this, you can see it is using the bunny tag, then
[05:05] see it is using the bunny tag, then
[05:05] see it is using the bunny tag, then randomly picking one of the styles.
[05:08] randomly picking one of the styles.
[05:08] randomly picking one of the styles. Now if I run the workflow, I get an oil
[05:10] Now if I run the workflow, I get an oil
[05:10] Now if I run the workflow, I get an oil painting on the first run. The second
[05:13] painting on the first run. The second
[05:13] painting on the first run. The second time I run it, I get a watercolor style,
[05:15] time I run it, I get a watercolor style,
[05:15] time I run it, I get a watercolor style, and the third time I get a steampunk
[05:17] and the third time I get a steampunk
[05:17] and the third time I get a steampunk style.
[05:18] style.
[05:18] style. Since we are talking about
[05:19] Since we are talking about
[05:19] Since we are talking about randomization, there is one more feature
[05:22] randomization, there is one more feature
[05:22] randomization, there is one more feature you should know about. We can also
[05:23] you should know about. We can also
[05:24] you should know about. We can also create lists.
[05:25] create lists.
[05:25] create lists. When you create a new tag, before you
[05:27] When you create a new tag, before you
[05:27] When you create a new tag, before you type anything, you can choose whether it
[05:29] type anything, you can choose whether it
[05:29] type anything, you can choose whether it is a list or a text tag.
[05:32] is a list or a text tag.
[05:32] is a list or a text tag. If I select list,
[05:33] If I select list,
[05:34] If I select list, you can see it says one option per line.
[05:36] you can see it says one option per line.
[05:36] you can see it says one option per line. A text tag is for a single prompt.
[05:40] A text tag is for a single prompt.
[05:40] A text tag is for a single prompt. Let me create a new category called
[05:41] Let me create a new category called
[05:41] Let me create a new category called animals.
[05:42] animals.
[05:42] animals. I make sure it is a list type. You can
[05:45] I make sure it is a list type. You can
[05:45] I make sure it is a list type. You can also choose whether the list is
[05:46] also choose whether the list is
[05:47] also choose whether the list is shuffled, random, or goes through the
[05:49] shuffled, random, or goes through the
[05:49] shuffled, random, or goes through the items in order. You can set that now or
[05:52] items in order. You can set that now or
[05:52] items in order. You can set that now or change it later.
[05:53] change it later.
[05:53] change it later. For the tag, I will call it cute
[05:56] For the tag, I will call it cute
[05:56] For the tag, I will call it cute animals.
[05:57] animals.
[05:57] animals. Then I will add one animal per line,
[05:59] Then I will add one animal per line,
[05:59] Then I will add one animal per line, pressing enter after each one.
[06:02] pressing enter after each one.
[06:02] pressing enter after each one. Once I have the complete list, I click
[06:04] Once I have the complete list, I click
[06:04] Once I have the complete list, I click create. Now we have both text categories
[06:07] create. Now we have both text categories
[06:07] create. Now we have both text categories and list categories. You can quickly see
[06:10] and list categories. You can quickly see
[06:10] and list categories. You can quickly see which ones are lists because they have
[06:12] which ones are lists because they have
[06:12] which ones are lists because they have this shuffle option and the category
[06:14] this shuffle option and the category
[06:14] this shuffle option and the category type is list instead of text.
[06:17] type is list instead of text.
[06:17] type is list instead of text. The others are text tags.
[06:19] The others are text tags.
[06:19] The others are text tags. You can also convert a list into a text
[06:21] You can also convert a list into a text
[06:21] You can also convert a list into a text tag if you want. Now that you know how
[06:23] tag if you want. Now that you know how
[06:23] tag if you want. Now that you know how to create a list, let me show you how to
[06:25] to create a list, let me show you how to
[06:25] to create a list, let me show you how to use it. We use the at sign for tags and
[06:28] use it. We use the at sign for tags and
[06:28] use it. We use the at sign for tags and the asterisk for random categories. To
[06:31] the asterisk for random categories. To
[06:31] the asterisk for random categories. To use a list, you type the number sign.
[06:34] use a list, you type the number sign.
[06:34] use a list, you type the number sign. Now I can select the cute animals list.
[06:36] Now I can select the cute animals list.
[06:37] Now I can select the cute animals list. You can see it will pick a different
[06:38] You can see it will pick a different
[06:38] You can see it will pick a different animal each time the workflow runs. You
[06:41] animal each time the workflow runs. You
[06:41] animal each time the workflow runs. You can also add more text before or after
[06:43] can also add more text before or after
[06:43] can also add more text before or after the list and make the prompt as complex
[06:46] the list and make the prompt as complex
[06:46] the list and make the prompt as complex as you want. Maybe I will also add a
[06:48] as you want. Maybe I will also add a
[06:48] as you want. Maybe I will also add a random style at the end. Now when I run
[06:51] random style at the end. Now when I run
[06:51] random style at the end. Now when I run the workflow, I get a random animal in a
[06:54] the workflow, I get a random animal in a
[06:54] the workflow, I get a random animal in a random style. I can change the number of
[06:56] random style. I can change the number of
[06:56] random style. I can change the number of runs to 10 and let it generate 10
[06:58] runs to 10 and let it generate 10
[06:59] runs to 10 and let it generate 10 images. Each run will use a different
[07:01] images. Each run will use a different
[07:01] images. Each run will use a different animal and a different style. It is a
[07:03] animal and a different style. It is a
[07:04] animal and a different style. It is a great way to explore different prompts.
[07:06] great way to explore different prompts.
[07:06] great way to explore different prompts. You set it up once, then let it generate
[07:08] You set it up once, then let it generate
[07:08] You set it up once, then let it generate lots of random combinations so you can
[07:10] lots of random combinations so you can
[07:10] lots of random combinations so you can see which ones work best.
[07:12] see which ones work best.
[07:12] see which ones work best. But you can do even more. You can see it
[07:15] But you can do even more. You can see it
[07:15] But you can do even more. You can see it has a text input here, so you can
[07:17] has a text input here, so you can
[07:17] has a text input here, so you can connect text from other nodes that
[07:18] connect text from other nodes that
[07:18] connect text from other nodes that output text. For example, let me add
[07:21] output text. For example, let me add
[07:21] output text. For example, let me add this text node here. You could use it
[07:23] this text node here. You could use it
[07:23] this text node here. You could use it for Laura trigger words or any other
[07:25] for Laura trigger words or any other
[07:25] for Laura trigger words or any other text you need. You could also save the
[07:27] text you need. You could also save the
[07:27] text you need. You could also save the Laura trigger words in the library, but
[07:29] Laura trigger words in the library, but
[07:29] Laura trigger words in the library, but let's say you want to edit them easily
[07:31] let's say you want to edit them easily
[07:31] let's say you want to edit them easily and keep them visible. When I connect
[07:33] and keep them visible. When I connect
[07:33] and keep them visible. When I connect this node, you can see the top part
[07:35] this node, you can see the top part
[07:35] this node, you can see the top part changes. By default, it uses my prompt
[07:38] changes. By default, it uses my prompt
[07:38] changes. By default, it uses my prompt first, followed by the connected text.
[07:41] first, followed by the connected text.
[07:41] first, followed by the connected text. If I change it to wired first, I get
[07:44] If I change it to wired first, I get
[07:44] If I change it to wired first, I get those trigger words first and my prompt
[07:46] those trigger words first and my prompt
[07:46] those trigger words first and my prompt after them.
[07:47] after them.
[07:47] after them. When you run the workflow, you get both
[07:49] When you run the workflow, you get both
[07:49] When you run the workflow, you get both prompts combined together. So, you can
[07:51] prompts combined together. So, you can
[07:51] prompts combined together. So, you can change the text and arrange it in
[07:53] change the text and arrange it in
[07:53] change the text and arrange it in whatever order is easiest for you.
[07:55] whatever order is easiest for you.
[07:55] whatever order is easiest for you. The way those two prompts are joined can
[07:57] The way those two prompts are joined can
[07:57] The way those two prompts are joined can also be changed here.
[07:59] also be changed here.
[07:59] also be changed here. By default, it uses a comma, but you can
[08:02] By default, it uses a comma, but you can
[08:02] By default, it uses a comma, but you can use something else instead, like a pipe
[08:04] use something else instead, like a pipe
[08:04] use something else instead, like a pipe character or any other separator you
[08:06] character or any other separator you
[08:06] character or any other separator you want to appear in the prompt.
[08:08] want to appear in the prompt.
[08:08] want to appear in the prompt. I will leave it as the default comma
[08:10] I will leave it as the default comma
[08:10] I will leave it as the default comma because that makes the most sense.
[08:13] because that makes the most sense.
[08:13] because that makes the most sense. I am back in the tag library.
[08:15] I am back in the tag library.
[08:15] I am back in the tag library. From these three dots, you can also
[08:17] From these three dots, you can also
[08:17] From these three dots, you can also rename or export a category, delete a
[08:20] rename or export a category, delete a
[08:20] rename or export a category, delete a category, or delete a category together
[08:22] category, or delete a category together
[08:23] category, or delete a category together with all its tags, so you can organize
[08:25] with all its tags, so you can organize
[08:25] with all its tags, so you can organize everything however you want.
[08:27] everything however you want.
[08:27] everything however you want. If I delete only the category, the tags
[08:30] If I delete only the category, the tags
[08:30] If I delete only the category, the tags are kept and moved into the default text
[08:32] are kept and moved into the default text
[08:32] are kept and moved into the default text category.
[08:34] category.
[08:34] category. Or, if you want, you can delete both the
[08:36] Or, if you want, you can delete both the
[08:36] Or, if you want, you can delete both the category and all the tags at the same
[08:39] category and all the tags at the same
[08:39] category and all the tags at the same time.
[08:40] time.
[08:40] time. If you want to delete the entire
[08:41] If you want to delete the entire
[08:41] If you want to delete the entire library, use this delete button. You
[08:44] library, use this delete button. You
[08:44] library, use this delete button. You cannot undo that. So, I recommend
[08:46] cannot undo that. So, I recommend
[08:46] cannot undo that. So, I recommend exporting a backup first. Once you are
[08:49] exporting a backup first. Once you are
[08:49] exporting a backup first. Once you are sure, press the delete button.
[08:51] sure, press the delete button.
[08:51] sure, press the delete button. I also created some example categories
[08:53] I also created some example categories
[08:53] I also created some example categories with AI. If I click import, I can select
[08:57] with AI. If I click import, I can select
[08:57] with AI. If I click import, I can select this file that comes with the workflows.
[08:59] this file that comes with the workflows.
[08:59] this file that comes with the workflows. It is a JSON file, but it is not a
[09:01] It is a JSON file, but it is not a
[09:01] It is a JSON file, but it is not a workflow.
[09:02] workflow.
[09:03] workflow. After importing it, you can see that it
[09:05] After importing it, you can see that it
[09:05] After importing it, you can see that it adds several example categories.
[09:07] adds several example categories.
[09:07] adds several example categories. You can even give that JSON file to
[09:09] You can even give that JSON file to
[09:09] You can even give that JSON file to ChatGPT or another AI and ask it to
[09:12] ChatGPT or another AI and ask it to
[09:12] ChatGPT or another AI and ask it to replace the categories and prompts with
[09:14] replace the categories and prompts with
[09:14] replace the categories and prompts with your own while keeping the same format.
[09:16] your own while keeping the same format.
[09:16] your own while keeping the same format. When I click import, all those new
[09:18] When I click import, all those new
[09:18] When I click import, all those new categories are added. They are just
[09:20] categories are added. They are just
[09:20] categories are added. They are just examples to give you ideas on how you
[09:22] examples to give you ideas on how you
[09:22] examples to give you ideas on how you can build your own prompt library. For
[09:25] can build your own prompt library. For
[09:25] can build your own prompt library. For example, from the characters category, I
[09:27] example, from the characters category, I
[09:27] example, from the characters category, I will select this knight tag.
[09:30] will select this knight tag.
[09:30] will select this knight tag. When I insert it, it is added to the
[09:32] When I insert it, it is added to the
[09:32] When I insert it, it is added to the prompt PixelRoma node.
[09:34] prompt PixelRoma node.
[09:34] prompt PixelRoma node. Then I go to the scene category and
[09:36] Then I go to the scene category and
[09:36] Then I go to the scene category and choose cozy cafe.
[09:38] choose cozy cafe.
[09:38] choose cozy cafe. Next, I go to styles and choose oil
[09:40] Next, I go to styles and choose oil
[09:40] Next, I go to styles and choose oil painting. Now, if I close the library,
[09:43] painting. Now, if I close the library,
[09:43] painting. Now, if I close the library, you can see that all those inserted tags
[09:45] you can see that all those inserted tags
[09:45] you can see that all those inserted tags are now inside the prompt together with
[09:47] are now inside the prompt together with
[09:47] are now inside the prompt together with any other text you already had.
[09:49] any other text you already had.
[09:49] any other text you already had. Since I deleted the old categories, you
[09:51] Since I deleted the old categories, you
[09:52] Since I deleted the old categories, you can see that one tag is now red.
[09:54] can see that one tag is now red.
[09:54] can see that one tag is now red. That means it no longer exists in the
[09:56] That means it no longer exists in the
[09:56] That means it no longer exists in the library. So, it is treated as plain text
[09:59] library. So, it is treated as plain text
[09:59] library. So, it is treated as plain text instead of a tag. The same happens when
[10:01] instead of a tag. The same happens when
[10:02] instead of a tag. The same happens when you type a new tag. It stays red until
[10:04] you type a new tag. It stays red until
[10:04] you type a new tag. It stays red until you select a valid tag from the library,
[10:07] you select a valid tag from the library,
[10:07] you select a valid tag from the library, then it turns orange.
[10:09] then it turns orange.
[10:09] then it turns orange. Now, when I run the workflow, I get that
[10:11] Now, when I run the workflow, I get that
[10:11] Now, when I run the workflow, I get that knight in a cozy cafe painted in an oil
[10:13] knight in a cozy cafe painted in an oil
[10:13] knight in a cozy cafe painted in an oil painting style. Pretty cool, right? Now,
[10:16] painting style. Pretty cool, right? Now,
[10:16] painting style. Pretty cool, right? Now, let's replace the knight with a
[10:17] let's replace the knight with a
[10:17] let's replace the knight with a different character, maybe an explorer.
[10:20] different character, maybe an explorer.
[10:20] different character, maybe an explorer. When I run it again, I get the explorer
[10:22] When I run it again, I get the explorer
[10:22] When I run it again, I get the explorer instead.
[10:23] instead.
[10:23] instead. If you are curious how the JSON file
[10:25] If you are curious how the JSON file
[10:25] If you are curious how the JSON file looks and how the library is stored, it
[10:28] looks and how the library is stored, it
[10:28] looks and how the library is stored, it looks something like this.
[10:30] looks something like this.
[10:30] looks something like this. It contains all the text categories and
[10:32] It contains all the text categories and
[10:32] It contains all the text categories and list categories first followed by all
[10:35] list categories first followed by all
[10:35] list categories first followed by all the tags.
[10:36] the tags.
[10:36] the tags. Like I said, you will probably want to
[10:38] Like I said, you will probably want to
[10:38] Like I said, you will probably want to let an AI generate or edit that file for
[10:40] let an AI generate or edit that file for
[10:40] let an AI generate or edit that file for you or simply use the interface, which
[10:43] you or simply use the interface, which
[10:43] you or simply use the interface, which is much easier than editing the JSON
[10:45] is much easier than editing the JSON
[10:45] is much easier than editing the JSON manually.
[10:46] manually.
[10:46] manually. Try importing that example file first,
[10:49] Try importing that example file first,
[10:49] Try importing that example file first, then delete it and build your own
[10:50] then delete it and build your own
[10:51] then delete it and build your own library the way you want. That is all
[10:53] library the way you want. That is all
[10:53] library the way you want. That is all for the prompt picker aroma node.
[10:55] for the prompt picker aroma node.
[10:55] for the prompt picker aroma node. Now, let me show you another interesting
[10:57] Now, let me show you another interesting
[10:57] Now, let me show you another interesting node that lets you pause text coming
[10:58] node that lets you pause text coming
[10:58] node that lets you pause text coming from an LLM.
[11:00] from an LLM.
[11:00] from an LLM. I am opening this Krea workflow with
[11:02] I am opening this Krea workflow with
[11:02] I am opening this Krea workflow with prompt enhancer. It still has the prompt
[11:04] prompt enhancer. It still has the prompt
[11:04] prompt enhancer. It still has the prompt picker aroma node here, but I am not
[11:06] picker aroma node here, but I am not
[11:06] picker aroma node here, but I am not using any tags in this example.
[11:08] using any tags in this example.
[11:08] using any tags in this example. Instead, it is connected to this text
[11:11] Instead, it is connected to this text
[11:11] Instead, it is connected to this text join node, which contains a formula that
[11:14] join node, which contains a formula that
[11:14] join node, which contains a formula that is combined with my prompt.
[11:16] is combined with my prompt.
[11:16] is combined with my prompt. That is then passed to the text generate
[11:18] That is then passed to the text generate
[11:18] That is then passed to the text generate node to generate the final prompt. For
[11:21] node to generate the final prompt. For
[11:21] node to generate the final prompt. For the LLM, I am using the same Kwen text
[11:24] the LLM, I am using the same Kwen text
[11:24] the LLM, I am using the same Kwen text encoder that I mentioned before because
[11:26] encoder that I mentioned before because
[11:26] encoder that I mentioned before because it does not refuse to generate prompts
[11:28] it does not refuse to generate prompts
[11:28] it does not refuse to generate prompts like the default model many people use.
[11:30] like the default model many people use.
[11:30] like the default model many people use. That means I can generate a prompt
[11:32] That means I can generate a prompt
[11:32] That means I can generate a prompt almost every time instead of getting a
[11:34] almost every time instead of getting a
[11:34] almost every time instead of getting a message saying, "Sorry, I can't generate
[11:36] message saying, "Sorry, I can't generate
[11:36] message saying, "Sorry, I can't generate that." The note I want to show you is
[11:38] that." The note I want to show you is
[11:38] that." The note I want to show you is called pause text.
[11:40] called pause text.
[11:40] called pause text. Search for pause text and add it after
[11:43] Search for pause text and add it after
[11:43] Search for pause text and add it after the text generate node.
[11:45] the text generate node.
[11:45] the text generate node. Without this node, the text would go
[11:46] Without this node, the text would go
[11:46] Without this node, the text would go directly into the workflow and you would
[11:49] directly into the workflow and you would
[11:49] directly into the workflow and you would not have a chance to edit it. I can
[11:51] not have a chance to edit it. I can
[11:51] not have a chance to edit it. I can simulate that by using pass mode.
[11:53] simulate that by using pass mode.
[11:53] simulate that by using pass mode. Now, when I run the workflow, it
[11:55] Now, when I run the workflow, it
[11:55] Now, when I run the workflow, it generates the prompt, sends it straight
[11:58] generates the prompt, sends it straight
[11:58] generates the prompt, sends it straight through the workflow, and creates the
[11:59] through the workflow, and creates the
[11:59] through the workflow, and creates the image in about 25 seconds.
[12:02] image in about 25 seconds.
[12:02] image in about 25 seconds. But, if I switch it to pause mode, the
[12:04] But, if I switch it to pause mode, the
[12:04] But, if I switch it to pause mode, the workflow stops there.
[12:06] workflow stops there.
[12:06] workflow stops there. I also added this regenerate button.
[12:08] I also added this regenerate button.
[12:08] I also added this regenerate button. As you know, the text generate node uses
[12:10] As you know, the text generate node uses
[12:10] As you know, the text generate node uses a fixed seed. So, normally you would
[12:12] a fixed seed. So, normally you would
[12:12] a fixed seed. So, normally you would have to change it manually.
[12:14] have to change it manually.
[12:14] have to change it manually. Instead, I can just click regenerate and
[12:17] Instead, I can just click regenerate and
[12:17] Instead, I can just click regenerate and it automatically assigns a new random
[12:19] it automatically assigns a new random
[12:19] it automatically assigns a new random seed and generates a new prompt. Now, I
[12:22] seed and generates a new prompt. Now, I
[12:22] seed and generates a new prompt. Now, I can decide if I like the prompt or not.
[12:24] can decide if I like the prompt or not.
[12:24] can decide if I like the prompt or not. I can edit it, then press continue, and
[12:27] I can edit it, then press continue, and
[12:27] I can edit it, then press continue, and the workflow will continue from that
[12:28] the workflow will continue from that
[12:28] the workflow will continue from that point, giving me a new image.
[12:31] point, giving me a new image.
[12:31] point, giving me a new image. For example, let's say I change the text
[12:33] For example, let's say I change the text
[12:33] For example, let's say I change the text on the T-shirt so it says bunny instead.
[12:36] on the T-shirt so it says bunny instead.
[12:36] on the T-shirt so it says bunny instead. You can see it now shows edited here.
[12:38] You can see it now shows edited here.
[12:38] You can see it now shows edited here. When I click continue, it generates a
[12:40] When I click continue, it generates a
[12:40] When I click continue, it generates a new image using that edited prompt. So,
[12:43] new image using that edited prompt. So,
[12:43] new image using that edited prompt. So, you can edit, remove, or add anything
[12:46] you can edit, remove, or add anything
[12:46] you can edit, remove, or add anything you want before continuing. There are
[12:48] you want before continuing. There are
[12:48] you want before continuing. There are also a few more buttons on this node.
[12:50] also a few more buttons on this node.
[12:50] also a few more buttons on this node. For example, you can use this one to
[12:53] For example, you can use this one to
[12:53] For example, you can use this one to copy the text and you can reset the
[12:55] copy the text and you can reset the
[12:55] copy the text and you can reset the prompt back to the original LLM output
[12:57] prompt back to the original LLM output
[12:57] prompt back to the original LLM output before you started editing.
[12:59] before you started editing.
[12:59] before you started editing. Let's say I edit the prompt so it says
[13:01] Let's say I edit the prompt so it says
[13:01] Let's say I edit the prompt so it says the character is a cat, then click
[13:03] the character is a cat, then click
[13:03] the character is a cat, then click continue.
[13:04] continue.
[13:04] continue. I get a cat.
[13:05] I get a cat.
[13:05] I get a cat. But, instead of clicking continue, if I
[13:08] But, instead of clicking continue, if I
[13:08] But, instead of clicking continue, if I click run, it starts the entire workflow
[13:10] click run, it starts the entire workflow
[13:10] click run, it starts the entire workflow from the beginning. Since the seed is
[13:12] from the beginning. Since the seed is
[13:12] from the beginning. Since the seed is fixed, it generates the original LLM
[13:15] fixed, it generates the original LLM
[13:15] fixed, it generates the original LLM prompt again for that seed. There is
[13:18] prompt again for that seed. There is
[13:18] prompt again for that seed. There is also a way to use the run button without
[13:20] also a way to use the run button without
[13:20] also a way to use the run button without replacing your edited prompt or running
[13:22] replacing your edited prompt or running
[13:22] replacing your edited prompt or running the LLM again.
[13:23] the LLM again.
[13:23] the LLM again. That is what this keep option is for. It
[13:26] That is what this keep option is for. It
[13:26] That is what this keep option is for. It keeps your edited prompt and only runs
[13:28] keeps your edited prompt and only runs
[13:28] keeps your edited prompt and only runs the workflow from that point onward.
[13:30] the workflow from that point onward.
[13:30] the workflow from that point onward. For example, I can edit the prompt and I
[13:33] For example, I can edit the prompt and I
[13:33] For example, I can edit the prompt and I even change the continue button to run,
[13:35] even change the continue button to run,
[13:35] even change the continue button to run, so it is clear that it works with the
[13:36] so it is clear that it works with the
[13:36] so it is clear that it works with the run button as well.
[13:38] run button as well.
[13:38] run button as well. Now, I can click run
[13:40] Now, I can click run
[13:40] Now, I can click run and it uses my edited prompt.
[13:42] and it uses my edited prompt.
[13:42] and it uses my edited prompt. I can also use the main run button at
[13:44] I can also use the main run button at
[13:44] I can also use the main run button at the top and it generates a different
[13:46] the top and it generates a different
[13:46] the top and it generates a different image using a new seed while keeping the
[13:48] image using a new seed while keeping the
[13:48] image using a new seed while keeping the same prompt.
[13:49] same prompt.
[13:49] same prompt. So, now you have much more control over
[13:51] So, now you have much more control over
[13:51] So, now you have much more control over your prompts.
[13:52] your prompts.
[13:52] your prompts. Whenever you want the LLM to generate a
[13:54] Whenever you want the LLM to generate a
[13:54] Whenever you want the LLM to generate a new prompt, just use pause mode. It lets
[13:57] new prompt, just use pause mode. It lets
[13:57] new prompt, just use pause mode. It lets you regenerate the prompt, edit it if
[13:59] you regenerate the prompt, edit it if
[13:59] you regenerate the prompt, edit it if you want, then continue with the updated
[14:01] you want, then continue with the updated
[14:01] you want, then continue with the updated version to create a new image.
[14:03] version to create a new image.
[14:03] version to create a new image. Keep in mind that all PixAI Roma nodes
[14:05] Keep in mind that all PixAI Roma nodes
[14:05] Keep in mind that all PixAI Roma nodes include a help button, so you can learn
[14:07] include a help button, so you can learn
[14:07] include a help button, so you can learn more about how they work. I also plan to
[14:10] more about how they work. I also plan to
[14:10] more about how they work. I also plan to add a settings button next to the help
[14:11] add a settings button next to the help
[14:11] add a settings button next to the help button to make it easier to access each
[14:13] button to make it easier to access each
[14:13] button to make it easier to access each node's settings.
[14:15] node's settings.
[14:15] node's settings. I am also working on a searchable help
[14:17] I am also working on a searchable help
[14:17] I am also working on a searchable help system.
[14:18] system.
[14:18] system. Hopefully, it will be ready next week.
[14:21] Hopefully, it will be ready next week.
[14:21] Hopefully, it will be ready next week. Speaking of prompt enhancer, you already
[14:23] Speaking of prompt enhancer, you already
[14:23] Speaking of prompt enhancer, you already know that it can generate a prompt from
[14:24] know that it can generate a prompt from
[14:24] know that it can generate a prompt from an image.
[14:26] an image.
[14:26] an image. In this workflow, I can load any image I
[14:28] In this workflow, I can load any image I
[14:28] In this workflow, I can load any image I want as a reference.
[14:30] want as a reference.
[14:30] want as a reference. When I run it, it generates a prompt
[14:32] When I run it, it generates a prompt
[14:32] When I run it, it generates a prompt describing that image.
[14:33] describing that image.
[14:33] describing that image. I can then edit that prompt however I
[14:35] I can then edit that prompt however I
[14:35] I can then edit that prompt however I want, click continue, and the workflow
[14:38] want, click continue, and the workflow
[14:38] want, click continue, and the workflow continues from there. The final image
[14:40] continues from there. The final image
[14:40] continues from there. The final image should be similar to the reference,
[14:42] should be similar to the reference,
[14:42] should be similar to the reference, depending on the seed and how accurately
[14:44] depending on the seed and how accurately
[14:44] depending on the seed and how accurately the generated prompt describes the
[14:46] the generated prompt describes the
[14:46] the generated prompt describes the original image. Let's say I want a
[14:48] original image. Let's say I want a
[14:48] original image. Let's say I want a different top cube, maybe orange instead
[14:50] different top cube, maybe orange instead
[14:50] different top cube, maybe orange instead of red. I click continue and now I get
[14:53] of red. I click continue and now I get
[14:53] of red. I click continue and now I get an orange cube on top.
[14:55] an orange cube on top.
[14:55] an orange cube on top. Let me use a fixed seed for the
[14:56] Let me use a fixed seed for the
[14:56] Let me use a fixed seed for the workflow, so we get similar images with
[14:58] workflow, so we get similar images with
[14:58] workflow, so we get similar images with only small color changes. Now, I will
[15:01] only small color changes. Now, I will
[15:01] only small color changes. Now, I will change it to purple and use the keep
[15:03] change it to purple and use the keep
[15:03] change it to purple and use the keep option, so it does not regenerate the
[15:05] option, so it does not regenerate the
[15:05] option, so it does not regenerate the prompt. This gives me this image. Next,
[15:09] prompt. This gives me this image. Next,
[15:09] prompt. This gives me this image. Next, I change it to orange and you can see
[15:11] I change it to orange and you can see
[15:11] I change it to orange and you can see the image is very similar, but with a
[15:14] the image is very similar, but with a
[15:14] the image is very similar, but with a different colored cube. Now, I will
[15:16] different colored cube. Now, I will
[15:16] different colored cube. Now, I will change it to yellow and again, the image
[15:18] change it to yellow and again, the image
[15:18] change it to yellow and again, the image should stay fairly similar because we
[15:20] should stay fairly similar because we
[15:20] should stay fairly similar because we only changed one thing.
[15:22] only changed one thing.
[15:22] only changed one thing. Keep in mind that it depends on what you
[15:24] Keep in mind that it depends on what you
[15:24] Keep in mind that it depends on what you change. Some words have a stronger
[15:26] change. Some words have a stronger
[15:26] change. Some words have a stronger influence and can affect more parts of
[15:28] influence and can affect more parts of
[15:28] influence and can affect more parts of the image. Most of the time, it will
[15:30] the image. Most of the time, it will
[15:30] the image. Most of the time, it will change small details besides the cube as
[15:33] change small details besides the cube as
[15:33] change small details besides the cube as well.
[15:34] well.
[15:34] well. A fixed seed does not mean every part of
[15:36] A fixed seed does not mean every part of
[15:36] A fixed seed does not mean every part of the image stays exactly the same. It
[15:38] the image stays exactly the same. It
[15:38] the image stays exactly the same. It only means the generation starts from
[15:40] only means the generation starts from
[15:40] only means the generation starts from the same point, but changing the prompt
[15:42] the same point, but changing the prompt
[15:42] the same point, but changing the prompt can still lead to different results.
[15:45] can still lead to different results.
[15:45] can still lead to different results. You also have a workflow that only
[15:46] You also have a workflow that only
[15:46] You also have a workflow that only generates prompts from images if you
[15:48] generates prompts from images if you
[15:48] generates prompts from images if you want to use that separately.
[15:50] want to use that separately.
[15:50] want to use that separately. It includes a seed node set to random,
[15:52] It includes a seed node set to random,
[15:52] It includes a seed node set to random, so it generates a new prompt each time
[15:54] so it generates a new prompt each time
[15:54] so it generates a new prompt each time you run it. You can also connect this
[15:56] you run it. You can also connect this
[15:56] you run it. You can also connect this workflow to any other workflow, such as
[15:58] workflow to any other workflow, such as
[15:58] workflow to any other workflow, such as Z image, Kwen, or any other workflow
[16:01] Z image, Kwen, or any other workflow
[16:01] Z image, Kwen, or any other workflow that accepts a text prompt.
[16:03] that accepts a text prompt.
[16:03] that accepts a text prompt. Speaking of this Kwen model, you have
[16:05] Speaking of this Kwen model, you have
[16:05] Speaking of this Kwen model, you have several versions available. I use the
[16:08] several versions available. I use the
[16:08] several versions available. I use the INT8 version because it is faster on my
[16:10] INT8 version because it is faster on my
[16:10] INT8 version because it is faster on my PC, but you can also try the FP8
[16:13] PC, but you can also try the FP8
[16:13] PC, but you can also try the FP8 version, or if you have an RTX 50 series
[16:16] version, or if you have an RTX 50 series
[16:16] version, or if you have an RTX 50 series card, the FP4 version.
[16:18] card, the FP4 version.
[16:18] card, the FP4 version. Test them on your PC and see which one
[16:20] Test them on your PC and see which one
[16:20] Test them on your PC and see which one gives you the best speed.
[16:21] gives you the best speed.
[16:21] gives you the best speed. >> Drop drop drop.
[16:24] Prompts are everywhere.
[16:26] Prompts are everywhere.
[16:27] Prompts are everywhere. Drop. [music]
[16:27] Drop. [music]
[16:27] Drop. [music] Drop.
[16:28] Drop.
[16:28] Drop. Drop.
[16:29] Drop.
[16:29] Drop. Prompts are everywhere. If you like
[16:31] Prompts are everywhere. If you like
[16:31] Prompts are everywhere. If you like today's video, [music] drop a like and
[16:34] today's video, [music] drop a like and
[16:34] today's video, [music] drop a like and leave a comment to help this channel
[16:36] leave a comment to help this channel
[16:36] leave a comment to help this channel grow. Thanks legends for all the
[16:38] grow. Thanks legends for all the
[16:38] grow. Thanks legends for all the support. Have a [music] good week full
[16:39] support. Have a [music] good week full
[16:39] support. Have a [music] good week full of creative prompts. That's it all for
[16:42] of creative prompts. That's it all for
[16:42] of creative prompts. That's it all for today.
[16:44] today.
[16:44] today. Made of prompts
[16:45] Made of prompts
[16:45] Made of prompts lead your way.
```

---
_Work dir: `/Users/aaronjames/.openmausbot/task-workspaces/72787a02-7b96-4b41-9e47-743baa7f52de/738d72c3-2566-4c9f-b73a-8598bf064503/watch-reports/watch-w30oupyd` — delete when done._
