# Getting Started with Open Models

Hacker News, 2026-12-21. Posted by abalashov. 1398 points and 197 comments at the time of capture.

Link in the post: <https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0>

## Post

Author here. This is a tidied-up GiST of a comment thread on another article: <https://news.ycombinator.com/item?id=50990354>

I apologise for the appearance of self-promotion. I chose a GiST rather than to link back to a company or personal blog to avoid the appearance of advancing one's "brand". I'm just trying to get the word out for folks who have heard of open models but haven't taken the leap, and, with the Anthropic news of late, it seemed a good a time as any for this write-up.

Suggestions for improvements or clarifications welcome and encouraged.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Going forward, if you have something you want to share, prefix the title of your post with "*Show HN:*".  That's the easiest way to avoid running afoul of self-promotion rules.

Sorry about that. I really assumed that "Show HN:" was for projects and software. There's not really much to "show" here, just info. I'll keep that in mind, though, if that's the convention. That's my bad.

Fixed now.

### 2

> Going forward, if you have something you want to share, prefix the title of your post with "*Show HN:*".  That's the easiest way to avoid running afoul of self-promotion rules.

Having read this <https://news.ycombinator.com/showhn.html>, I'm not sure I agree with you, though.

### 3

> One more thing to add is that if you decide to go with llamacpp you don't actually need a frontend (like LMStudio provides). llamacpp-server, which is part of llamacpp codebase, sets up a Web-based chat interface that you connect to through an IP port of your choice. So your inference can be on dedicated server and you can connect to […]

Excellent suggestions! I may indeed take up some of them. I'm trying to find a balance between still keeping this of a relatively approachable "quick and dirty tutorial" length, and brain dump of everything there is to say on the topic.

### 4

> Could you add a section on sandboxing as well?

To be honest, apart from running the harness in a container and tinkering attentively with permissions, I don't know a lot about it. Can you suggest some leading tools for agent sandboxing?

### 5

> I'm not sure what you intend to convey with the opening, "This is an opinionated..." but I stopped reading right there.

What I intend to convey is that I'm offering a particular path for exploring this stuff that is heavily influenced by my own experiences, tastes and biases. It doesn't aim to be the definitive guide on all the possible ways to do that. I'm sharing "my" way, to give folks a starting point so they can find their way.

### 6

> One issue is that you will probably get less usage out of $20 at API rates for DS and GLM vs. an OAI or ANT subscription for the same money. So unless you are working on something that the frontier models refuse to do like reverse engineering, you a probably better off with a subscription.
>
> OpenCode offers subscriptions for open […]

They're probably not, but I do address that in the article.

I do not recommend short-term cost savings on subscriptions as a motivation for switching to open models.

### 7

> This is all interesting and seems fairly practical, thanks. I wrote up something related earlier today on a different thread, but it's more from a perspective of someone tinkering with local models on limited hardware: <https://news.ycombinator.com/item?id=51033885#51041192>

That was really interesting, thanks. It reminds me a lot of my friend's explorations with his RTX 3090s compared to my giant unified memory Mac. He's very VRAM-limited, so he has had to do things that sounds a lot like this, and in any case, become very conversant with quants.

### 8

> It would be great if you said that instead. It's very clear that way!

I hear you, but it's a lot of words.

### 9

> Nice. Regarding the "local" stuff:
>
> I would say that Mac users with recent (M3-M5) Pro/Max/Ultra Macs should be looking at Inco AI's Splash as an inference server for the major models:
>
> <https://github.com/incoai/splash>
>
> Or Erik Paperniuk's M1/M2 port of it:
>
> <https://github.com/paperniuk/splash>
>
> Both of which put the two main dense models (Qwen 3.8 27B and Muse Glimmer 1.5) within reach of agentic […]

All excellent notes and suggestions. Thank you very much. I will think about how to incorporate some of them in a future version of the document.

I thought about mentioning Splash, but it seemed like only a small handful of models are supported, and I haven't had a chance to evaluate it for myself.

### 10

> Do you worry about Block donating Goose, from a future improvements perspective? Or have you found this to not be a challenge?
>
> I worry that development will stall, which is a death sentence in this current world. (Or a benefit, depending on your use case)

We use Goose as core tech and haven't found this to be a problem so far.

### 11

> Currently I'm using the Claude Code extension in VS Code. If I try one of these setups that lets me switch to different models and providers, can I use my Claude subscription when using Anthropic models? It sounds like I have to pay again when using Claude through, say, OpenRouter. (?)

Yes, you can use multiple providers and use certain models only with particular providers, although I don't know if you can hard-pin that via some sort of deterministic rule. However, I do this all the time since I use OpenRouter for most things and a direct European inference provider for Chinese Flash models.

### 12

> > Dense models on consumer hardware will be slow.
>
> Not necessarily; slower than MoEs for sure but there are optimised kernels.
>
> >  On top of that Qwen3.8-27B is simply outdated. Qwen4 35B A3B blows it out of the water easily.
>
> Not "easily" in my experience. It's better in some ways, it writes worse though. It also has problems a lot […]

Yeah, that matches my experience. The dense model is still smarter. It's just impractically slow on the Mac, though I'm going to look into some better inference backends.

### 13

> anything below q8 is non sensical to use.

That depends on the grid onto which the model was trained. I don't think that's a very supportable blanket statement.

### 14

> a "getting started" guide is not the hill that people need to be able to surmount in order to ditch hosted models.
>
> it's expensive hardware. not everyone works for major tech companies. not everyone wants to spend $80k to get parity.

I hear you. Some of that was discussed in the comments on the GiST.

But, I certainly don't disagree! I do not and have never worked for a major tech company (I'm a self-employed individual with a very middling income), and have done everything I did with self-hosted on a $6K Mac, but $6K is nothing to sneeze at, either. If I wanted more serious compute, at current street prices, it'd certainly be out of my budget.

Edit: I think my 128 GB Mac, at _current_ street prices, would be out of my budget.

### 15

> I use two alternative versions:
>
> - the whole harness runs on a server within Docker and is accessible via a web interface
>
> - the harness uses devcontainers to execute commands within a container
>
> I think both have their strength and weaknesses, and sometimes I don't use any sandbox at all :-/

> sometimes I don't use any sandbox at all

Aw yeah. Raw dog.

(Me too.)

### 16

> Price aside, I think it's much harder to get your workflow to be such that it makes use of constant AI agents. I haven't run the numbers, but it seems quite hard to justify the hardware investment over paying prepaid on tokens at openrouter.

Absolutely! You'd have to be cooking 24/7 inference workloads for like a full year, 24/7/365, to get any sort of payback on an even slightly serious GPU.

Plus, factor in depreciation, obsolescence, just overall questions of shelf life, uncertainty, AI progress, etc.

If I had $800K to spend on a GPU rig, the entirely justifiable anxiety would be: after 2-3 years, what do I have?

<makes coughing sounds and shifts uncomfortably, gestures toward the overall collateral of the AI bubble CAPEX>

### 17

> Love the write-up. I would only add a section on ollama( edit: expand on lms ) for people who are not quite ready to delve into harness/agent part.

I kind of intended for LMStudio to play that role.

### 18

> Suggestion for improvement: Mention OpenCode Go $10 and $20 plans, which provide many open models, some hosted by Anomaly (OpenCode's company) themselves in the U.S, *at subscription subsidized pricing* which is MUCH cheaper (and imho, more reliable in general!) than OpenRouter

Interesting. I didn't know about this. Amazing the Swiss cheese knowledge we have...

Added. Thank you!

### 19

> Have you tried using Goose for coding? I’m curious why you didn’t include it in the coding harness choice section

I have tried using it for that, but it was a while back, and I didn't get the sense it was as specialised in that area as some of the more explicitly coding-focused TUIs. I'm not really sure why I didn't include it. Does it work well?

Don't get me wrong, I love Goose. It's core tech for us. We're big on operational / infrastructure agents.

### 20

> > For speech recognition, Whisper dominates the leaderboard, seemingly.
>
> Last year maybe. Recently Cohere 2 and Cohere 2 nano have been treating me very well.

Thanks! I've updated the listing to reflect that.

### 21

> I would like to run my own open model on some sort of local setup. However, I cannot seem to get a good read on how useful local models actually are.
>
> I can appreciate the argument that the privacy benefits and lack of guardrails outweigh any performance benefits that SOTA model provide.
>
> Then again, I easily foresee a future where […]

Just depends on the task, the length of the context, and other factors.

But--and I am not being hyperbolic here--the answer is definitely: way better than you might think! Just don't expect frontier quality.

### 22

> As someone using local models from the early days (had the hardware already because of own ML work), here are my takeaways:
>
> ・even a single or dual XX90 card(s) system (with 32 to 64gb system ram and a mid tier cpu) will blow away any mac for local llm capability (for similar budget). don't waste your money on macs. google […]

I largely agree with all of this, especially the "don't waste your money on Macs" bit. If I could go back...

I also agree that MoE models will always be dumber, but I have to tell you, the utility of the Qwen4 MoE relative to prior dense 27B versions has impressively crept up.

### 23

> Is there a reason OpenClaw isn't mentioned anywhere? I know it had some notoriety for eating too many tokens, but I've actually found it's gotten more solid with each release, and it packs a lot of features in a friendly web interface. It's pretty much all I use.

I had to be choosy about what to put in this guide, which was intended for a fairly technical audience. The ambition wasn't to write a comprehensive or encylopaedic guide to the entire universe of possibilities--it'd be much too long!

OpenClaw didn't really make the cut in terms of overall utility.

### 24

> Heard.
>
> I don't expect frontier quality, of course. But I just wish I could figure out how large of hit I would be taking by going local.
>
> I am still pretty green in terms of LLM experience. I do not use them for my work, so all my experience with them comes from mucking around in my spare time.
>
> Can […]

You can access your local model via your phone when away, and I make mention of this in the guide (see OpenCode). Also, some larger agent harnesses, like OpenClaw, have text/Telegram/Matrix chat interfaces.

As far as finding the boundary, there's really nothing I can tell you that would be a substitute for experimentation. My advice would be to come up with a few non-trivial but not impossible programming tasks as personal benchmarks, and see how well various models do at them.

### 25

> hi, thanks for the kind comment. very nice write up in the days of dario, apt timing, more power to open weight models and less to dario (who thought that the day would come when i would prefer sam over dario). i surely hope more people will get into local serving because of your post. i strongly believe local models […]

But if you _are_ stuck with a Mac, as I am, do you have an opinion Splash vs. TensorFold vs. vllm-mlx?

### 26

> I’ve had mixed experience with companies running their own DeepSeek and trying to promote lots of tokens. From cache misses, crawling token speed, and questions of them dumbing down the model to save costs, I ended up just using DeepSeek platform which is always fast and reliable.

As long as you're willing to pay API pricing, you will not be treated this way. I recently learned about Entrim.ai from an HN discussion, and, although it runs slower than the typical OpenRouter inference backend, I am pleased.

### 27

> i'm using lm-studio and open-code on a mac with qwen3.8 27b and am quite happy with the result - <https://github.com/mikestaas/waui> - the documentation could do with some work

Curious, what kind of speed are you getting out of it on a Mac? What kind of Mac?

I have an M4 Max 128 GB and, while I've got plenty of VRAM to load it, the compute speed is absolutely miserable, presumably due to prefill and memory bandwidth limitations. It pokes along at 8 tok/s or so. Granted, I've only tried serving it with LMStudio.

### 28

> True.  But a 32GB AMD AI card is current going for around $2400--just a bit over $200 per month for a year.  That's not out of reason for a professional tool.  Solidworks charges more than that per year, for example.
>
> That 32GB AMD card should pretty much locally run all the reasonable open weight models available right now. Is it […]

People will argue with me on this, but I just don't think 32 GB VRAM is enough VRAM for real local model utility.

### 29

> - you forgot the most important part of the writeup
>
> - asking people to run everything inside vmware or an equivalent sandbox / virtual machine
>
> - the writeup needs to give a landscape of all the virtual machine / sandbox options people need to hear and make it painfully clear that it is extremely risky to run "full access" without a sandbox

It's true. This is an area about which I'm still learning, myself.

### 30

> Hi, a suggestion for your 128gb mac:
>
> Please try unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF (try the UD-Q8_K_XL quant plus mtp Q8_0 quant, total about 65gb, a bit more if you want vision (<https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF>))
>
> Ask google in ai mode (google.com/ai) which files you will need, including if you want vision. google ai mode can be surprisingly detailed and helpful for these kind of things, it […]

I followed the suggestion, and am quite impressed at the quality of what comes out!

Overall throughput is not fast: 15-40 tok/s. And activity monitor does show a good 100+ GB of RAM used by the Q8. But the quality level is considerably higher than Qwen4, I can already see that. I had Kimi K3 check the chonker's work on multiple occasions and, it seemed very satisfied that nothing was fundamentally wrong or missing

There is a temptation to explore the quants, just because I'm accustomed to running multiple models / inference servers at the same time. On the other hand, doesn't seem like I would save much RAM with the Q4, and would only start to see real savings at Q3 or below, with attendant quality losses as well, I presume.

Either way, very interesting suggestion. Thank you! I did not think this model could fit on my hardware, so I had not tried it.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 600 words. Names are omitted.*

### Reader 1

If you are running a model locally, prefill and compaction are always quite slow and a bottleneck.

I highly recommend VCC, which does a session summary on the CPU with an excellent vcc-recall hook.

<https://github.com/sting8k/pi-vcc>

For a local server, I'm using <https://github.com/freriadoc/Avalon> with <https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF> running on xhigh, which runs just as fast as thinking off while using the same volume of output tokens, plus it solves Qwen4's terrible self doubting thinking loops.

IMHO Stock qwen4 is borderline unusable in comparison once you've used this version, if you're reading it's thinking or waiting for a turn to complete.

With some tuning, merging in some open PRs I'm getting 5-6k prefill and 110-150 tok/s on Windows with a RX 7900 XT 20gb with 64GB

I have an open PR which solves some issues with commit growth, otherwise it eventually eats memory and OOMs
<https://github.com/freriadoc/Avalon/pull/200>

### Reader 2

If you have AMD hardware, check out Radiance (<https://codeberg.org/StillDeadcode/radiance>).

RustingStrata (<https://github.com/RustingStudio/RustingStrata>) is good alternative.

llama.cpp continues to be the baseline.

Qwen4 35B A3B is quite powerful for what it is and gives me ~2500 pp and ~200 tg at 500K context on my 9070 XT (16 GB VRAM) + 128 GB RAM system.

---

edit: My experience with Radiance and RustingStrata on Qwen4 35B A3B with the exact model and all the parameters I used --- <https://bhashika.org.in/logs/2026/qwen4-35b-a3b-and-radiance>

### Reader 3

Suggestion for improvement: Mention OpenCode Go $10 and $20 plans, which provide many open models, some hosted by Anomaly (OpenCode's company) themselves in the U.S, *at subscription subsidized pricing* which is MUCH cheaper (and imho, more reliable in general!) than OpenRouter

### Reader 4

Thank you for this guide. I personally only tried to run local AI in a single way: using the lemonade tool by AMD. It is available with a simple apt-get command and is so easy to use, you can simply tell it to run a model and it will download it from hugging face and run it locally for you. Nothing to configure at all, and you have a chat. Then you just configure an ACP in Zed and you are ready to work. I see everyone talking about Nvidia and Apple but honestly AMD are the only ones providing open tools and their hardware is great, so definitely my go-to.

### Reader 5

I know self-promotion can feel icky, but so long as you're providing something substantial there are benefits to doing so that extend to your readers, such as making it easier for them to to find and follow your work and share it with others. I know a gist is low friction, and that's seriously not nothing, but given the quality of what you've done here, I think you should reconsider your motives for avoiding self promo.

### Reader 6

Going forward, if you have something you want to share, prefix the title of your post with "*Show HN:*".  That's the easiest way to avoid running afoul of self-promotion rules.

### Reader 7

> Could you add a section on sandboxing as well?

I use two alternative versions:

- the whole harness runs on a server within Docker and is accessible via a web interface

- the harness uses devcontainers to execute commands within a container

I think both have their strength and weaknesses, and sometimes I don't use any sandbox at all :-/

### Reader 8

> One issue is that you will probably get less usage out of $20 at API rates for DS and GLM vs. an OAI or ANT subscription for the same money. So unless you are working on something that the frontier models refuse to do like reverse engineering, you a probably better off with a subscription.
>
> OpenCode offers subscriptions for open […]

Not true at all. with DS, and with heavy usage I end up spending barely $20 for 3 months. I use Goose as my main harness. It is good enough for my use-case.

### Reader 9

> I've been using open models for the entire time. I've done post-tuning and fine tuning had luck with both, but the main thing that I implemented that made the biggest difference solved three problems:
>
> 1. It solved out-of-date information that all models have.
> 2. It helped stop hallucinations and incorrect answers.
> 3. It raises the intelligence level of any open-source […]

Even when I used a closed model at my former job, I would make it "search the web" when asking it for a solution. Make them justify their responses with sources. These things make kick-ass research assistants, and using them as such helps reduce skill atrophy and brainrot.
