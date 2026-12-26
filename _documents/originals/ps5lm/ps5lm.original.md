# Llama.cpp on a jailbroken PS5: run any GGUF model natively on the console

Hacker News, 2026-10-16. Posted by Anon84. 375 points and 89 comments at the time of capture.

Link in the post: <https://github.com/cobanov/PS5LM>

## Comments by the person who posted the link

*Archive note: only the comments of the person who posted the link are kept, in chronological order. This person is not known to be the author of the project. Other people's names are omitted.*

### 1

> Obligatory... *"Can you imagine a Beowulf cluster of these?"*

Those were relatively big for scientific computing in the PS2 days

<https://www.ncsa.illinois.edu/2003/05/27/playing-the-supercomputer-game/>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 800 words. Names are omitted.*

### Reader 1

The project's primary site should not be GitHub, and I am serious. Playstation 5 is not some historical curiosity and Sony might strike the page down any hour now.

Those projects should default to hosts less geared toward corporate governancy; custom internet domain being the first requirement.

### Reader 2

Even though it only runs qwen 3.8 27b at a 2 bit quant, it's still highly viable, especially for things where you just need a constant token stream of slightly below average intelligence, ie this would be great for things like:

- monitoring server error rates

- reviewing security footage

- watching plant growth / controlling watering

etc. Any long running task you can now just slap a PS5 on it. 70 cents a day in power cost means you now get ~2M output tokens per day (~$3.50 worth of usage). It's not the worst thing in the world if you have one lying around. 2bit isn't even that terrible - it's ~80% the accuracy of 27b at full quant, which should put it at around GPT-5 levels of intelligence (which honestly is crazy in its own right).

### Reader 3

Conceivably this should also work on the BC250 cards, which are ex-cryptocurrency mining motherboard built around AMD's "Cyan Skillfish" APU which is a cut-down version of the PlayStation 5's custom silicon.  You can still pick them up on ebay for $150-$200.

### Reader 4

With this in mind, having LLM-powered NPCs would be a beautiful thing. There's been limited testing on PC games (PUBG Ally), but I can imagine it will be the standard.

### Reader 5

For somebody who hasn't kept up with all the different open source models and what token rates mean, how would using this compare to something like codex or claude?   I assume it would be much slower and less capable..?

### Reader 6

Kinda cool but also entirely useless given the limited VRAM.

The readme oversells it by pretending it would be something actually usable, when instead it is a cool achievement to make it happen.

### Reader 7

> For somebody who hasn't kept up with all the different open source models and what token rates mean, how would using this compare to something like codex or claude?   I assume it would be much slower and less capable..?

Qwen3.8-27B is surprisingly effective, somewhere in the vicinity of Opus 4.6, but it needs to do a lot of inference-time computation. i.e. anything moderately involved requires xhigh reasoning and it will spend literally tens of thousands of tokens turning over a problem before emitting the answer. The answer/code/whatever is often surprisingly good, but if you’re in the low tens of tok/s you’ll be waiting a long time to get it.

As sibling said, you won’t hit the same quality using a 2 bit quant like this project, which is unfortunate but that’s the reality today.
