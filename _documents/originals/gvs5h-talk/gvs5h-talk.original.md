# Five Qwen3.8-27B models match Fable 5 Using GVS5H Harness

Hacker News, 2026-10-25. Posted by rzk. 196 points and 75 comments at the time of capture.

Link in the post: <https://github.com/slee-persis/GVS5H>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 900 words. Names are omitted.*

### Reader 1

So using this harness five qwen3.8-27b models roughly matched Fable 5 on a saturated coding benchmark from early 2025. No comparison to astra/6.1 sol/fable 5.1/opus 5.5. No comparison on a benchmark that reflects actual agentic work (and agentic behavior is what modern models optimize for anyway - probably makes qwen look worse than it is?). And also obviously using a very old benchmark like this:

> The updated release of the dataset with problems released between May 2023 and Apr 2025 containing 1055 problems

means essentially guarenteed contamination.

I have no idea if this harness is any good. Agressive orchestration could be interesting given how hard models are RLed on orchestration? But the methods used to evaluate this harness are not informative

### Reader 2

I tried to compare with a workflow i built with this harness : <https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve>

The main issue i found is that Qwen3.8-27B thinks a lot. On a hard problem the planner runs 32K tokens of reasoning and never writes the plan. Even with thinking off on Cerebras, a problem takes roughly 3 minutes and the 100 problems about 1.5 hours.

### Reader 3

Everybody is converging on similar ideas, but the execution isn't super clean in a lot of "software factories" popping up. Coordinating through shared written state becomes obvious once you build something complex enough. Anyways, I have been building Pullboard (open source). The original concept came from needing agent coherency on a very complicated project.

<https://github.com/pullboard-dev/pullboard>

### Reader 4

it definitely feels like sooner than later there will be “Mythos level” cyber threats available on open source / uncensorable models. I think the only thing that can be done is continued work on hardening anything that is remotely close to “critical infrastructure” and software supply chain.

On one hand, self hosting will always be niche so you could pass a law like “if your serving inference at scale you need to have safeguards/ classifiers in place” since > 95% of inference will go through hosted services in the long run … but that could turn into thought policing dystopia real quick.

### Reader 5

What are people using for a local offline harness? I've heard that OpenCode has lax approach to security and has some default dial home settings. Aider? Want to use Qwen3.8-27b locally for coding on 24gb VRAM. Best option?

### Reader 6

… on one benchmark, that has 2 modes of running. 1 shot and 1 shot with repair. Zero tools.

Then ignore the rules of the bench (which is a pretty obsolete one anyway), give it an agentic loop of sorts via delegation and python eyes and then win.

Sorry but this is not how benchmarking works

### Reader 7

Harness changes dynamically depending on your LLM intelligence.

The smarter LLMs get, you apply less, as LLM takes care of pre-existing harnesses.

This is a shitty, unreliable, and unmaintainable way of using harness because the harness is built around for the sake of getting good benchmark scores (someone mentioned overfitting in comments, so that)

### Reader 8

I'm not surprised. I used Claude Code for the first time again since April because I had been hearing good things about Opus 5.5 and Fable 5.1, but I was shocked by how bad the harness is and how its only gotten worse since spring? I may be doing something wrong, but getting Opus/Fable to properly spin up non-blocking sub-agents takes like four or five attempts and it *still* cannot reliably poll tasks like test suites that take more than 30 seconds for proper completion.

I think even if you have the world's best model (not my opinion, but seems to be the popular consensus these days with Anthropic), if the harness around it sucks none of that intelligence is going to matter.

### Reader 9

> Interesting but (from the PDF):
>
> [code]
>
> Then they describe how there is a ping-pong between manager and worker with fresh context for the worker, but i wonder, is that part or even the worker really necessary?
>
> My use of Qwen 3.8 27B (which is the only model i use almost since it came out) is really doing something very similar […]

This is pretty close to a process I use (regardless of model size) and I would agree getting it into a workflow I can run with a one-liner is a good idea. There are a few ways of doing this and I have tended to fallback to markdown engineering. (custom agents and subs in opencode)

It's really interesting to see the progress in the 27-30B range, they have gotten quite good but still make noticeably more hallucinations or bad assumptions (ime).

### Reader 10

> I'm not surprised. I used Claude Code for the first time again since April because I had been hearing good things about Opus 5.5 and Fable 5.1, but I was shocked by how bad the harness is and how its only gotten worse since spring? I may be doing something wrong, but getting Opus/Fable to properly spin up non-blocking sub-agents […]

Not fanboying or playing favorite, but I've never come across what you mentioned while using Claude Code. You may indeed be doing something wrong or some part of your config isn't right.

I use Copilot CLI at work, and Claude Code at home, and all harnesses are pretty good these days.

### Reader 11

> I've been running Qwen 3.8 Flash Next on Strix Halo with halogen-flash-server which is a pretty good experience (although unfortunately halogen is closed source).
>
> But for coding and cybersec tasks I think GLM 5.3 might be the best one to use still.

Nobody's running GLM 5.3 on a Strix Halo. But, yes, I'm using cloud models for everything hard, including coding. I use local models for smaller API tasks or sub-agent tasks and experiments with fine-tuning and benchmarking.

### Reader 12

> What are people using for a local offline harness? I've heard that OpenCode has lax approach to security and has some default dial home settings. Aider? Want to use Qwen3.8-27b locally for coding on 24gb VRAM. Best option?

I wrote my own harness designed to feel like a unix util. If you're worried about security, mine is a single file shell script less than 1,000 loc. It only depends on llama-cli and a few posix shell tools. So it has no way to dial anywhere and no security problems hiding in some dependency.

But it's not optimized for coding specifically. It can edit files fine using Aider style edits. I've used it to write to do lists as a test. But I more designed it with the idea to be my personal debugging tool if I ran into any weird things while using Linux on a laptop.

github.com/patrickjh/ssa

### Reader 13

> > There isn't any real harness driving this, i just give it a task, tell it how it'll be handled and off it goes.
>
> The tool that implements this is the harness. An LLM by itself cannot "go off" and "do things" - it can only complete text blocks. A harness bridges this to real world actions or just a chat box interface.

I can't edit it to clarify, but what i meant is that the process i use isn't driven by a harness but done "by hand", not that there isn't any harness at all. The PDF describes a harness that is actually used to drive the manager/worker role.
