# SlopCodeBench 10/2026 – Opus 5.5, Astra wins overall, xhigh considered harmful

Hacker News, 2026-10-15. Posted by dhorthy. 309 points and 122 comments at the time of capture.

Link in the post: <https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-new-models-on-slop-code-bench.md>

## Post

Quick update here since a lot of folks asked about what slopcodebench is / where it fits in

Slop code bench is unique among benchmarks in that it makes a model work against a progressively disclosed list of features (checkpoints) that it doesn’t know it advance, inheriting the same codebase through the lifecycle of a single multi-checkpoint challenge

I like this because it much more mirrors how real software dev happens, rather than most benchmarks with one off tasks where slop code doesn’t hinder future progress

The original post[1] and the SOL/fable follow up[2] went into a bit more detail on the benchmark and its challenges

1. <https://news.ycombinator.com/item?id=49076391>

2. <https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-sol-fable-kimi-on-slop-code-bench.md>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Is there a reasonable way to run a representative subset myself?
>
> Edit:
>
> > For folks who want to try to repro these findings: I used the pinned v1.0 catalog, the stock just-solve prompt, seed 42, the any-case runner pass policy, and Docker with Python 3.12 and uv.
>
> And <https://github.com/gabeorlanski/scb-problems/>

Yeah and I started with subsets although I did not find them representative, eg I picked 6 challenges for a subset and fable scored 33%, while on the full challenge it landed closer to 14-15% range

The part II post linked in my top comment has a list of the challenges I used for that.

To run them, just point your model at the paper, it can find the repo, etc and with a key or sub, get it running

### 2

> LLMs write. It sounds glib but it's what they do, and so every problem they encounter they will try to write their way out of it without lots of hand holding.

they yearn to create content, generate more tokens, etc etc - agree

### 3

> All I can say is give it a try.  We can debate hypotheticals all day, but it costs nothing to try and see.
>
> The Paseo harness/orchestrator is doing something right.  I switched from TUI after trying it as a candidate for a non-TUI user.
>
> It's not the same behavior as Claude starting a Claude sub-agent.

or someone could clone the SCB repo and make a fork that proves it one way or another

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 900 words. Names are omitted.*

### Reader 1

Astra writes well (which is why I often like to work with it over Claude), but it tends to produce code golf that's borderline unreadable, like completely omitting line breaks. I thought I had something funky with my config, but it seems to be a known issue.

<https://lucumr.pocoo.org/2026/9/7/astra-why/>

EDIT: You can search for "tenobrus astra" on X, but link removed.

The generated code certainly does what's asked of it, but it's as sloppy as anything else I've seen. I don't think this benchmark can control for that. Maybe if it had a metric for minimum diff to satisfy the new requirement with the existing constraints on dead code etc?

### Reader 2

Great benchmark!

I believe *effort* can mean both "solve harder problems" and "produce more stuff". I mostly don't want more stuff than I asked for, so a capable model at lower effort can indeed be the wiser choice. Faster response too.

### Reader 3

Is there a reasonable way to run a representative subset myself?

Edit:

> For folks who want to try to repro these findings: I used the pinned v1.0 catalog, the stock just-solve prompt, seed 42, the any-case runner pass policy, and Docker with Python 3.12 and uv.

And <https://github.com/gabeorlanski/scb-problems/>

### Reader 4

For most things I find medium to be the highest quality output. However if I want it to do spatial reasoning or if I want it be funny / write something (not code) of almost-passable quality, then xhigh is where it's at.

### Reader 5

IMO slop usually comes from overly defensive programming from LLMs. They’re loath to remove code and simplify, because unless we humans tell them some code / use case is unimportant, they have no reason to not care about it.

So agents can make these overly complex solutions trying to make bulletproof implementations and prevent regressions.

It requires a human to look at code, ask about complexity, and guide simplification by subtracting requirements implicit in the code.

### Reader 6

First of all, what happened to Max and Ultra?

Secondly, I’m mostly using Astra Ultra or Sol 6.1 when tight on quota. I pay $200/month and rarely if ever run out. Am I doing something wrong? Or perhaps I’m not that productive as you guys?

### Reader 7

GPT 5.5 on Medium is all I use lately, I don't understand why anyone would pay drastically more for slightly more, when Opus has been good enough for a year now to do most things.

### Reader 8

I have a simplify skill built from a rich hickey talk that basically solves the erosion and verbosity metrics SCB flagged (i.e. erosion and verbosity are way better and improve over time). However, after running the SCB benchmark I cannot find any evidence that it actually improves test pass rate trajectories. Food for thought on maintainability metrics.

### Reader 9

For Opus, I don't really buy that xhigh is worse that medium. When scores are ~15%, it's unclear how much is just in the noise. The only things in favor of medium are the score and price: strict goes from (xhigh -> medium) 25 -> 28 and core goes 141 -> 145 out of 196. xhigh is better on strict, opus medium has _by far_ the most leftover code, callables, and not poor complexity of those callables.

If cost and score are the only things that matter, maybe medium is slightly better for a software factory. But I'd be curious if there were tasks in this benchmark that had twice as many checkpoints if medium's excess code would make it compare worse with xhigh.

### Reader 10

I dove into the scoring a bit and must say that there are quite some overly subjective rules in the Verbosity set. Also some that go against pep8. This sounds like trying to make the llm pass an exam without telling it it will fail if it uses a blue pen…

I’m rerunning some now without those rules.

And also, couldn’t we greatly improve the outcome if we *give* the llm those quality gates? That is more interesting to me.

### Reader 11

Why they didn't test on high? (and also other levels for that matter, but high looks like the most obvious one because xhigh is to costly and doesn't give much benefit)

### Reader 12

> The irony is the article is very sloppy. Can we at least write it and review it properly..

This is true. I was unfamiliar with this concept (I use codex/claude daily), and am trying to get to the "bottom line".

Oh, it's there at bottom under "my takeaway". But I still didn't get it initially.

Slop Code Bench? Need a Slop Writing Bench too

### Reader 13

> Why not GPT-{5.6, 6, 6.1} Sol? They're all cheaper than GPT 5.5, and as "smart", if not "smarter", at least to me.
>
> Though, it has been a while since I've used 5.5.

I have no data to support this, but when working on SaaS systems I find anthropic models more effective.

But for webdev, deep research, code review, and a few other tasks I find the current 6.1 sol better.

But I use both. And I use codex more.

### Reader 14

> Astra writes well (which is why I often like to work with it over Claude), but it tends to produce code golf that's borderline unreadable, like completely omitting line breaks. I thought I had something funky with my config, but it seems to be a known issue.
>
> <https://lucumr.pocoo.org/2026/9/7/astra-why/>
>
> EDIT: You can search for "tenobrus astra" on X, but link removed.
>
>  […]

I use the frontier models only in plan mode; coding is held out to cheaper models.

I run Paseo as an orchestrator with agent profiles.  "Distinguished Member of Technical Staff" -> Fable, plan mode.  "End-User Customer Advocate" -> Astra, plan mode.  A few others.  Basically, these agents (with profile prompts) can only be "consulted" for input on design elements; it's OK if they produce a bit of verbosity here.  This has worked fantastically for me, really awesome to see a self-constructed team own the work end-to-end.

A "Director of Engineering" (6.1 Sol or Opus 5.5) also in plan mode organizes the team for the task and then owns coordination and instruction.  You can think of this in essence like a "model router".

Coding is handled by Haiku 5.5/GPT 6 Luna/DeepSeek v4.1 Flash.  One "Principal Engineer" Sonnet 5.5 or 6.1 Sol for some tasks.
