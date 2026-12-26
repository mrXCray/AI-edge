# Five small models against a frontier model: the team-solve result

Five Qwen3.8-27B agents as a Memdoor workflow: a mean of **9.8 of 10** on
the first ten problems of GVS5H's LiveCodeBench Hard list, five passes. The
authors' harness: 9.6. Fable 5, one call: 8.0. All 50 runs published with
every request and reply.
Thread: [Hacker News, 2026-10-31](https://news.ycombinator.com/item?id=50320995).

| pass | Memdoor workflow | authors' harness | Fable 5, one call |
| --- | --- | --- | --- |
| 1 | **10** / 10 | 9 | 7 |
| 2 | **10** / 10 | 10 | 8 |
| 3 | **10** / 10 | 10 | 10 |
| 4 | **10** / 10 | 9 | 8 |
| 5 | **9** / 10 | 10 | 7 |
| mean | **9.8** | 9.6 | 8.0 |

## What was measured

[GVS5H](https://github.com/slee-persis/GVS5H) (Lee, 2026): a planner, two
ideators, a solver, a manager and a repair worker, each from a fresh context,
talking only through files on disk; a script that runs the samples decides
success. The paper's claim: five copies of an open 27B organised this way
match Fable 5 on hard competitive-programming problems.

The rebuild: eight YAML files, no code, no model named. Prompts,
temperatures, the 128K reply cap, the ten-round loop and the cut-off handling
are the authors', checked byte for byte against their code with a scripted
model. Model: the same Qwen3.8-27B through OpenRouter. Problems: the first
ten of their list, five passes each, graded on every hidden test with their
corrected grader. The authors' columns: the regraded result files in their
repository.

Cost: a median of 40 minutes and $0.39 a run; $35.79 for the 50.

## What it does and does not show

- Sample: ten problems, five passes, against the authors' 100. 9.8 and 9.6
  are within noise. The result is parity with their harness.
- Contamination: the contests date from spring 2025; the model may have seen
  them. Not ruled out for any column.
- Fable 5: one call per problem, from the authors' files, no harness.
- On these ten, the authors' own five-pass data: Fable 5 at 80, their harness
  at 96. The workflow's 98 reproduces that gap. Across their full 100: 92.4
  and 90.4 (their `patched_verdicts.json`).
- The loop sees the public samples; the score is the hidden tests.
- Host: OpenRouter, not a local machine.
- The lost problem: the manager invented a counterexample with a wrong answer
  and the team rewrote a correct program. Twice elsewhere a correct program
  was overwritten by a later round and recovered before the end. Both are gaps
  in the authors' loop, kept as is.

Runs, with each call's tokens, cost and host:
[bench/results/parity-5pass](https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve/bench/results/parity-5pass).
Parity check, hosts, what the rebuild took, where it lost:
[NOTES.md](https://github.com/guregodevo/memdoor/blob/main/examples/workflows/team-solve/NOTES.md).

## Run it on your own problem

```
curl -fsSL https://memdoor.ai/install.sh | bash
memdoor connect                     # any provider: a sign-in or a key
memdoor connect local               # or no key: a model on this machine (Ollama, llama.cpp, vLLM, LM Studio)
mkdir my-problem && cd my-problem
memdoor workflow run team-solve --wait   # built in; an empty folder gets the sample problem; exit 0 when every sample passes
```

The built-in takes any task a prompt defines: `/w team-solve <the task>`
in the window, or `memdoor workflow run team-solve "<the task>"` in the
project. The output is
what the task asks for: changes across a repository, a program, a document. A
fresh judge checks what no command can. It ships in the binary, seeded into
`~/.memdoor/workflows` at the gateway's first boot; `--model <id>` puts every
step on one model. Its prompts are not the authors', so the 9.8 above is not
the built-in's: it has no benchmark score yet. The published runs used the
steps in `examples/workflows/team-solve`, kept as they were. Your problem without a
prompt: `task.md` and paired `tests/N.in` / `tests/N.out` in the folder.
Program:
`solution.py`, stdin in, compared to the samples with `diff`. The steps name
no model; the `/model` pin answers, a local one included.

No key: `memdoor connect local` reaches Ollama, llama.cpp, vLLM or LM Studio
on this machine ([how](https://memdoor.ai/docs/providers#a-local-runtime-no-key); [the whole path](https://memdoor.ai/docs/open-weight)). Ollama's default window is 4,096 tokens, too short
for the coder's prompt: set 32K first, as that page shows. A hard problem:
about 300K output tokens a run. Floor: a 27B at Q5 or above on a 24 GB card.

## How it works

```
plan ──┬── ideate-a ──┬── solve ── test ── review ── repair ── verify
       └── ideate-b ──┘
```

Every agent prompt: "fresh context, read the files, do not rely on chat"; the
paper credits that ledger discipline for the gain. `test` and `verify` are
command steps that run the samples; `verify` alone decides the run. One YAML
file per step; `requires:` is the DAG; a role is its prompt. The files:
[examples/workflows/team-solve](https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve).

00:00-05:51

The team on a ledger: a planner, two ideators in parallel, a solver, the samples, a manager, a repair round, the final check

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=50320995> · “Memdoor: A team of 5 Qwen3.8-27B models beats Fable 5 on LiveCodeBench Hard” · 465 points and 233 comments at the time of capture.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> GVS5H, which this is based on, was discussed here a week ago: <https://news.ycombinator.com/item?id=50228167>

Here the intent is to replicate GVS5H with memdoor a headless coding agent I created months ago. Anyone can reshape the harness by redefining the steps in yaml files , models and temperatures. Up to you guys to try you have the recipe in this repo.

### 2

> I'd like to see this done with qwen 3.8-flash-next (Q8 or full precision) which beats 3.8-27B on just about every coding/command line use benchmark. In particular comparisons like terminalbench 4.0.
>
> <https://artificialanalysis.ai/models/comparisons/qwen3-8-flash-next-vs-qwen3-8-27b>

will definitively try it. Overall with a smarter model the improvement is in the token usage and latency. Tbh I think i could get a 10 score if i tuned the prompt and temperature a little more. The original author harness is already giving 9.6 score which is pretty good. However this harness loop can take more than 1 hour on the hardest problem at 100 token /sec. A smarter model such as 3.8-flash-next could get 10 score and resolve the hardest problem faster. That's my estimate i'll give it a try. Thx

### 3

> Remember those gpus into chips <https://inference-docs.cerebras.ai/models/qwen-3.8-27b> , where you have this chip that implements a model that run at those extremely high speeds... the ones that people ask "why do we need that"... if this is true... one of those chips with the correct harness is all that's needed to get fable like intelligence in every single computer in this planet...
>
> Happy hallowen Tax Ramltman and Amowhateverwayyournameiswritten...

Happy hallowen! ::::

Actually we tried Cerebras. It caps output at 32K tokens so the 128K reasoning  (the author budget) didn't fit. Cerebras speed is real though

### 4

> This working journal is so much slop it’s basically impossible to read. Perhaps the author could write a short human written and readable summary so we can evaluate if this is interesting or not.

This is a benchmark that solves ten hard problems in five passes. It scores 9.8 against the authors' 9.6 and Fable 5's 8.0. Memdoor workflows are the harness that replicates the original GVS5H thread harness posted in HN last week. Raw results (i.e. each call's tokens, cost and host) are in the bench folder for verification.

### 5

> How are you running these? Not locally, I assume?

For this benchmark i 've been using OpenRouter. If you have enough RAM or you can ssh a cloud shell this intro <https://memdoor.ai/docs/open-weight> can work too. I have reached with the ssh door a Google Cloud Box where the 27B model ran with an L4 g2-standard-16. A inference engine server is setup easily with memdoor (<https://github.com/guregodevo/janis>) on any CPU or GPU box. Ideally i think we need  a quorum of SSH boxes like this, distributed that you can ping with a mention such as @box:coder. It's WIP . Any suggestion for running a team of workers in remote machine is welcome. I'd like to find a cheap solution.

### 6

> There was some other research out there that says a weaker model can't just think forever and become a smarter model.  What is different about this setup?

The gain comes from checking and restarting, not from reasoning. This harness is built using Mario orchestration which works pretty much like any DAG orchestrator. It's ideal for long repeatable thinking tasks.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 600 words. Names are omitted.*

### Reader 1

We desperately need to keep local models competitive with the hyper scalers. I won't want to be beholden to them and their whims forever. With anthropic now restricting game reverse engineering I think we're about to cross a Rubicon of censorship.

### Reader 2

I spent several weeks working on trying to get swarms of cheap models to match the coding ability of a single expensive one. My take: it's remarkably easy to build a harness that improves a single eval, and remarkably difficult to build one that generalizes.

### Reader 3

If Qwen is so great, why did they use Claude to do the write-up? This text is pure, unfiltered Claude. (e.g. "Ten problems, five passes, not the authors' 100. On a sample this small, 9.8 and 9.6 are the same number. The claim is parity with their harness, not a gain on it.")

### Reader 4

Remember those gpus into chips <https://inference-docs.cerebras.ai/models/qwen-3.8-27b> , where you have this chip that implements a model that run at those extremely high speeds... the ones that people ask "why do we need that"... if this is true... one of those chips with the correct harness is all that's needed to get fable like intelligence in every single computer in this planet...

Happy hallowen Tax Ramltman and Amowhateverwayyournameiswritten...

### Reader 5

That's pretty interesting, because with the Bonsai 2 quantisations it is quite achievable to get Qwen 27B running at 50 t/s on reasonably priced gaming machine [0]. Which in turn suggests that Fable 5 coding performance can be achieved locally with a bit of clever harnessing.

Although the same harnessing should also improve Fable's performance. The important thing here is the cap for local performance looks like it could be quite high.

[0] <https://store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam> suggests 16GB VRAM, 32 GB system.

### Reader 6

So far, the comments have focused on hopes for the effectiveness of open-weight models versus proprietary frontier models. That's fine, but I'm thinking about the approach and the results, as opposed to the model.

Taking the results at face value, what is it about the "team" that makes the system so effective? That's the key here: presumably, the approach should work regardless of the model, open-weight or otherwise.

My guess would be that the division of labor makes the separate contexts more effective. This is an optimization around the limits of context. Some of that is simply the net amount of context brought to bear: each team member has a context, so the net amount of context is multiplied by the number of team members. Also, since the division limits the scope of each team member's focus, the context a team member has is used more effectively.

### Reader 7

I'd like to see this done with qwen 3.8-flash-next (Q8 or full precision) which beats 3.8-27B on just about every coding/command line use benchmark. In particular comparisons like terminalbench 4.0.

<https://artificialanalysis.ai/models/comparisons/qwen3-8-flash-next-vs-qwen3-8-27b>

### Reader 8

> >The nice thing is that current local modes don't go away.
>
> Given pace of advance I'm not convinced this is a winning strategy. The models of today (open or not) are way smarter than those of a year ago.
>
> ...so we really do need open models to keep pace, not just be statically competitive at a given point in time

Even if Deepseek v4.1 is the last open source LLM I have access to, I would be perfectly fine with that. My secret is that I have this relatively unknown technique for solving problems where I use this quantum engine that developed from just atoms over 4.54 billion years into the most sophisticated machine in the known universe. It's a frontier model that every human has access too, actually.

So when I really want to solve a problem, I just think on it. And when I need something to iterate through the things I thought of quickly, I use deepseek.

### Reader 9

> They aren't "Just as accurate". What you see with these quants is the providers only ever show performance on already saturated benchmarks. You'll see labs put out 1-bit quants Deepseek v4.1 claiming only 1% degradation because they're only showing the benchmarks which tell that story. Then you look at the performance on those same benchmarks for significantly weaker models like […]

All I know is that Strata and these models are the most I have ever gotten out of my machine. I get 70 t/s on a standard gaming rig 9070 XT /  5900X / 64 GB DDR4 @3400.
