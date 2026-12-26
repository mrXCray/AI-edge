# Show HN: Hob - Open-source, on device alternative to Claude Cowork and ChatGPT

Hacker News, 2026-10-26. Posted by pancomplex. 180 points and 44 comments at the time of capture.

Link in the post: <https://github.com/FrigadeHQ/hob>

## Post

Hey HN, I'm Christian and this is a new OSS project I've been noodling on for the last couple of weeks. Hob is a free, MIT-licensed desktop app for Mac, Windows and Linux that works on your files the way the Claude and ChatGPT desktop apps do, except the model runs on your own computer. It uses open-weight models (currently Gemma 4 and gpt-oss). All your chats and files never leave your system. The only things that go online are web search (can be turned off in settings) and any MCP connectors you add yourself.

Main features:

- Automatically finds the best open-weight model for your hardware on first install (Mac/Linux/Windows)

- Writes sandboxed Python code for ad hoc tools (data processing, document conversion, graphs etc.)

- Built-in web search (powered by SearXNG)

- MCP support

- Image recognition

- CRUD to your local filesystem

- Works fully offline with no internet

Before building this I tried every local AI app I could find, but it seemed each one had different problems. The main thing I noticed is that none of them could do what the ChatGPT and Claude apps do with your files, e.g. read and change files in a folder, look at images, run code in a sandbox, draw a chart. The most advanced thing any of them did was paste a plain text file into a small context window, which basically failed as soon as you had a file larger than a few KB. I couldn't find anything that could easily parse images and bigger PDFs.

The OSS solutions that were more advanced all seemed to default to hosted models (either OSS or closed), which defeats the entire point of the privacy that on-device OSS offers. They also seemed to push towards an account/open-core style business.

I build it using Electron bridged with llama.cpp in its own process. On initial load, the system will try and figure out if you have a compatible graphics card and if not default to CPU-only (I ran into a lot of issues of graphics card beeing seemingly compatible but then crashing on first query, there's a whole saga to this lol). Code execution happens in a sandbox that can only write to the chat's folder and has no network unless asked (sandbox-exec on macOS, Landlock on Linux and a low-integrity process on Windows). Images go to a small Qwen3-VL model. Dictation is a local Whisper model.

The hardest part was definitely to get the smaller models to use tools reliably. Ran into a ton of issues of 4B models happily saying "here's your chart" without ever calling the chart tool or get stuck in an infinite call loop. I spent a fair amount of the work building guards vs tweaking prompts (that didn't really work for small models).

I understand the pushback that local models are weaker than frontier cloud models. This is true, but for most tasks for most normal people, I'd argue you rarely need the newest frontier model. From my own evals, systems with 16+ GB of RAM do really well, and if you have a GPU or more RAM, you get very close to what you'll get out of the box with a frontier hosted model.

Excited to hear what you think and see how it runs on other systems!

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> So there are a zillion of these, including ones that do what yours does. But that being said, I'm going to always upvote every single one of them because this is better and more important that what the big companies are doing across the board.

Thank you! Would love to hear which ones you've used. Working with local files without anything going to the cloud was the main thing I wanted. I tried Jan, OpenWork, Chatbox and Lobe, and couldn't get that working well in any of them. If there's one I missed it would be great to check it out!!

### 2

> Why does it have to be JS? With all this AI, why can't we ship native apps.

It's still pretty tricky to do this as a solo dev to keep feature parity in my experience (fun fact, even Claude's own Desktop app is made in Electron).

That being said, majority of the heavy LLM lifting happens natively with llama.cpp :)

### 3

> > Automatically finds the best open-weight model for your hardware on first install
>
> Do you have examples of what hardware runs what models?

Here's roughly what it picks today from my testing:

- 8 GB Mac (M1/M2): Gemma 4 E2B

- 16 to 18 GB Mac: Gemma 4 E4B

- 24 to 64 GB Mac: Gemma 4 26B A4B

- 128 GB Mac Studio: gpt-oss 120B

- Windows/Linux with an RTX 3060 or 4070 (12 GB) and 32 GB RAM: Gemma 4 26B, split between the GPU and system memory

- RTX 4090: Gemma 4 26B fully on the GPU

- No GPU, 16 GB RAM: a compressed Gemma 4 E4B on the CPU

High level, it looks at your memory and memory bandwidth and then picks the smartest one that stays above about 15 tokens a second with room for a decent context.

### 4

> I'm actually building something similar and thank you very much for sharing you gave me a few inspirations. I want mine to integrate seemlesly with an animated Ai companion (it's harder than it sounds haha). Anyways great stuff! Gave it a star.

Thank you. Yes please fork that's exactly why I put it out on MIT license :)

### 5

> Haven't tried it yet, but I like that you shared your process in such an honest way, and kept it no frills, as in no LLM wall-of-text readme in the repo. Wish we could see that more often these days.

thank you! Haha I always make it a point these days do handwrite these things. I think everyone is tired of overly verbose perfectly written AI text.

### 6

> Can we configure it to use local models but in LAN? Like Ollama or Strata.

So basically allow you to point the LLM to a hosted model on your local network if I understand correctly?

### 7

> What made you change it's name from 'Garth'?

I went back and forth with my coworkers on the naming and we essentially voted on Hob vs Garth. Vote came to Hob. Do you prefer Garth?

### 8

> I did not enjoy that there was no way for it to clean up the 18GB of models it installed after I determined it was not really usable for any real work.

Sorry about that. I’ll make sure it cleans up after itself in the next update. What was the main issue you ran into?

### 9

> Interesting, thanks for sharing this. I have some questions? I have a Macbook M5 with 16GB unified memory. What Model would you suggest I use with this. I want something that would replace dot or grokbot , do posting, some marketing work, and email handling. Not coding. What would you suggest?

It will automatically pick the best one for your HW on install

### 10

> Thank you so much, that's helpful. Do you offer any benchmarks comparing with others?

Not yet, but that sounds like a useful overview to add to the landing page!

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 300 words. Names are omitted.*

### Reader 1

So there are a zillion of these, including ones that do what yours does. But that being said, I'm going to always upvote every single one of them because this is better and more important that what the big companies are doing across the board.

### Reader 2

Haven't tried it yet, but I like that you shared your process in such an honest way, and kept it no frills, as in no LLM wall-of-text readme in the repo. Wish we could see that more often these days.

### Reader 3

Looks great. One thing I am missing is the ability to change the installation directory for the models. For space reasons, I want them to be on a different partition.

### Reader 4

I did not enjoy that there was no way for it to clean up the 18GB of models it installed after I determined it was not really usable for any real work.

### Reader 5

Interesting, thanks for sharing this. I have some questions? I have a Macbook M5 with 16GB unified memory. What Model would you suggest I use with this. I want something that would replace dot or grokbot , do posting, some marketing work, and email handling. Not coding. What would you suggest?

### Reader 6

With the raise of AI, I believe: open-source and local software's will be on the rise, but with the open-source environment there is a real security issues that rise.

Never the less, really appreciate your contribution

### Reader 7

> Thank you! Would love to hear which ones you've used. Working with local files without anything going to the cloud was the main thing I wanted. I tried Jan, OpenWork, Chatbox and Lobe, and couldn't get that working well in any of them. If there's one I missed it would be great to check it out!!

I am using Hermes and I did not try charts, but the rest it can do with ease. And I use DeepSeek flash API as a driver most of the time.
