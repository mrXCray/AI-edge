# StarSkirmish Bench v0.2

Kai McPheeters · October 15, 2026

## TL;DR

- StarSkirmish is a benchmark where LLMs write bots for StarCraft: Brood War
- Each LLM gets one hour to write a Protoss bot in C++, which is then evaluated against other LLMs' bots and established human written bots
- StarSkirmish tests long horizon reasoning and agentic coding as LLMs must incorporate learnings from practice games to improve their StarCraft bot

## StarSkirmish Bench v0.2

The StarSkirmish Bench evaluates how strong of a StarCraft bot can each LLM write given 1 hour of wall clock time. v0.2 updates [StarSkirmish Bench v0.1](https://starskirmish.com/bench/v0-1/) with flagship models from OpenAI, Anthropic, Google and Meta, each running in its lab's 1st party CLI harness.

An LLM’s score reflects its win rate against a roster of competitive human written bots and demo bots.

### StarSkirmish Bench v0.2

1 hour runs, in its 1st party CLI harness. Scores are average win rates (0–100) of each model's 5 runs against a roster of competitive human written bots.

![Average win rate of nine models](../../../_media/starskirmish/score.png)

*Archive note: values read from the figures of this page. The cost and the number of practice games are read by position and are approximate.*

| Model | Win rate, % | σ | Win rate vs the three strongest bots, % | Cost per run, $ | Practice games vs the 7 strongest bots, median run |
| --- | --- | --- | --- | --- | --- |
| GPT-6 Astra | 57 | 3.4 | 7 | 18 | 159 |
| GPT-6.1 Sol | 46 | 6.0 | 4 | 2.0 | 87 |
| Gemini 4 Argon | 39 | 7.0 | 2 | 3.6 | 54 |
| Claude Opus 5.5 | 39 | 3.2 | 2 | 5.1 | 18 |
| Claude Fable 5.1 | 37 | 2.9 | 2 | 7.8 | 0 |
| Claude Sonnet 5.5 | 26 | 8.4 | <1 | 2.4 | 22 |
| Muse Wonder Full | 21 | 3.0 | <1 | 5.9 | 5 |
| Claude Haiku 5.5 | 21 | 6.1 | <1 | 0.98 | 0 |
| GPT-6 Luna | 13 | 5.6 | 0 | 0.57 | 0 |

Gemini 4 Argon runs at `high`, the highest reasoning effort available to it; every other model runs at `max`.

GPT-6 Astra is the top scoring StarSkirmish Bench v0.2 LLM, a clear step ahead of GPT-6.1 Sol in second. Gemini 4 Argon, Claude Opus 5.5 and Claude Fable 5.1 are functionally tied behind them, all scoring between 37 and 39.

### StarSkirmish Bench vs. Cost

StarSkirmish Bench score against the average API cost of one 1 hour run. Cost is on a log scale.

![Win rate against the cost of one run](../../../_media/starskirmish/cost.png)

Muse Wonder Full's pricing is based on Muse Wonder's API pricing.

GPT-6.1 Sol offers uniquely good value: it is the only LLM in the most attractive quadrant, scoring second at just over a tenth of GPT-6 Astra's cost per run.

## No Signs of Saturating

The strongest human written bots are still well ahead of every model. Against Stardust, PurpleWave and BananaBrain, the best model, GPT-6 Astra, wins only 7% of its games.

### Win rates vs the top human written bots

Average win rate of each model's 5 bots against top human written bots Stardust, PurpleWave, and BananaBrain.

![Win rate against the three strongest bots](../../../_media/starskirmish/top-bots.png)

1 hour reasoning limits are a factor, but these matches are played on three 2 player maps. Real human written bot tournament conditions are significantly harder.

## New AI Model Highlights

Google and Meta's new flagships replace v0.1's Gemini 3.8 Flash and Muse Spark 1.3: Gemini 4 Argon places 3rd, and Muse Wonder Full 7th. GPT-6 Astra and Claude Opus 5.5 were covered in [v0.1](https://starskirmish.com/bench/v0-1/#model-breakdown).

## AI Model Behaviors

Each run's agent trace records how it spent its hour. The strongest predictor of a model's score is how much it practiced against the 7 strongest bots on the roster.

### Win Rates vs. Practice Against Strong Bots

StarSkirmish Bench score against the number of practice games a model's median run played against the 7 strongest roster bots during the hour. The dashed line is a linear fit across the 9 models.

![Win rate against the number of practice games](../../../_media/starskirmish/practice.png)

GPT-6 Astra, GPT-6.1 Sol and Gemini 4 Argon start playing these bots early in the hour, while their own bots still lose to them. Muse Wonder Full, Claude Haiku 5.5 and GPT-6 Luna rarely or never do. Claude Fable 5.1 is the outlier: it scores 37 while practicing almost entirely against weaker bots.

### Run-to-Run Variance

Win rates of each model's 5 runs. Each dot is one run's final bot; the line spans the lowest to the highest run, the bar marks their mean (the model's Bench score) and the band one standard deviation (σ).

![Spread of the five runs of each model](../../../_media/starskirmish/variance.png)

Results also vary between runs of the same model. Gemini 4 Argon varies far more than the other labs' flagships: its best and worst runs are 18 points apart, against 9 for GPT-6 Astra and 8 for Claude Opus 5.5.

## Implementation Details

## Objective

Each LLM writes a Protoss bot in C++ against [BWAPI 4.4.0](https://github.com/bwapi/bwapi), played on [OpenBW](https://github.com/OpenBW/openbw). Games are Protoss versus Protoss on three ladder maps: Heartbreak Ridge, Benzene and Destination. A game ends when one side's buildings are all destroyed. Games that reach the 60 minute cap (86,400 frames) are decided as on the [BASIL](https://www.basil-ladder.net/ranking.html) ladder: the higher kills + razings score wins.

The LLM starts from a skeleton bot that only mines, with the source code of the three demo bots and two standard bot libraries: FAP, a combat simulator, and BWEM, a map analyzer. Whatever is in its bot folder when the hour ends is its final bot, so it has to keep the bot compiling.

The LLM has tools to compile its bot, play practice games, and read each game's summary, transcript and its bot's own log. Practice opponents are grouped into tiers: D (the three demo bots), C and B (three mid-ranked human written bots each), A (BananaBrain, Locutus) and S (Stardust, PurpleWave).

## Tournament Setup

Each model's 5 final bots play each of the 13 roster bots, the 10 competitive human written bots and the 3 demo bots, 6 times on each map, on fresh seeds. Unlike v0.1, the LLM bots don't play each other.

## Harness and Reasoning

[StarSkirmish Bench v0.1](https://starskirmish.com/bench/v0-1/) ran every model in the same harness at 'high' reasoning. v0.2 runs each model in its lab's 1st party CLI harness at the highest reasoning setting it offers.

### Harness

v0.1 ran every model in one neutral 3rd party harness; v0.2 runs each lab's models in its 1st party CLI harness. Both versions give each model 1 hour.

| | v0.1 | v0.2 |
| --- | --- | --- |
| Harness | Inspect ReAct deepagent for all models | Claude Code (Claude Opus 5.5, Fable 5.1, Sonnet 5.5, Haiku 5.5), Codex (GPT-6 Astra, GPT-6.1 Sol, GPT-6 Luna), Antigravity CLI (Gemini 4 Argon), Muse Code (Muse Wonder Full) |
| Models | Claude Opus 5.5, GPT-6 Astra, Sol, Luna, Gemini 3.8 Flash, Muse Spark 1.3 | nine models |

CLI versions: Claude Code 2.1.296, Codex 0.162.1, Antigravity CLI 1.3.5 and Muse Code 1.4.7.

### Reasoning Effort

v0.1 ran every model at high reasoning effort; v0.2 runs them at max.

Gemini 4 Argon runs at `high`, the highest effort supported.

Every v0.2 harness compacts the model's context at about 250k tokens. When a conversation nears that point, the CLI condenses it and the model carries on. Codex, OpenAI's CLI, for example, gives the GPT models its default 272k token window and triggers compression once 90% filled.

The CLIs' web search and web fetch tools are turned off, and the agent has no other internet access. The CLI is installed before the clock starts, and the hour counts from when the agent starts. There is no submit tool: the harness collects the bot when the time runs out.

## Scoring

v0.2 replaces v0.1's Elo ratings with plain win rates. A bot's score is its win rate over its tournament games, and a model's StarSkirmish Bench score is the average of its 5 bots' scores, from 0 (every game lost) to 100 (every game won).

Because every bot plays the same fixed roster, its games don't depend on the other LLM bots in the field. They all run in parallel, and a new model's bots can be scored without replaying anyone else's. A fixed roster also keeps the bar the same over time, so scores from different model generations are more directly comparable than Elo ratings fitted within one field.

## Benchmark Correlations

StarSkirmish no longer tracks the most widely reported evals. It barely moves with the Artificial Analysis Intelligence Index (ρ 0.26), where GPT-6 Astra, the top model here, only ties for 4th of these 9 models. It has also drifted away from Terminal-Bench 4.0, which it tracked closely in v0.1. Claude Sonnet 5.5 and Muse Wonder Full both rank near the top of Terminal-Bench 4.0 but near the bottom here.

### Benchmark Correlation

Each model's StarSkirmish Bench score against its Vals IOI and WeirdML v3 scores, with the Spearman ρ between them. The dashed line is the best straight-line fit.

*Archive note: the figure gives ρ 0.95 for Vals IOI and ρ 1.00 for WeirdML v3 (n = 7).*

WeirdML v3 scores 7 of the 9 models: Gemini 4 Argon and Muse Wonder Full have not been included at time of writing.

StarSkirmish still tracks Vals IOI, olympiad programming problems solved in C++, and WeirdML, an independent benchmark of unusual machine learning coding tasks. One reading is that the most heavily benchmarked evals have become targets that models are tuned for, while less targeted tests of long horizon, difficult coding tasks still move together.

## Hacker News thread

*Archive note: this section comes from the discussion of the project, not from the author's page.*

Hacker News, 2026-10-16. Posted by __cayenne__. 254 points at the time of capture.

Link in the post: <https://starskirmish.com/bench/v0-2/>

### Post

I've refreshed StarSkirmish Bench, a benchmark where LLMs play StarCraft BW by writing code, with results from the flagship models of OpenAI, Anthropic, Google, and Muse

### Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

#### 1

> They should benchmark it against Pluto. It's a artificial neutral network bot that can easily take games off the best broodwar players.

I did a live stream where Astra played Pluto. Astra went 0 - 1000 <https://x.com/kaimcpheeters/status/2106782151622504911>

#### 2

> This is an interesting benchmark - I like that time is limited, as it often isn't in other benchmarks.
>
> It would be interesting to see the reverse, how long does each model take to get >50% WR against bots of various tiers.

I did a 48 hour live stream - Astra cleared in 43 hours.

Although I should caveat the format advantaged the LLM bots compared to traditional tournament rules.

#### 3

> It's beyond insane that Astra achieves above 50%. Are models allowed to "play against" the specific bot they're up against? What explains the fact that it drops to single-digits against strong bots?

Yes during the 1 hour window they are allowed to play practice matches against opponents they are graded against - though they do not have access to their opponents source code.

They drop to single digits against the A tier and S tier bots because those bots are just generally harder opponents to beat.

#### 4

> Is there anything interesting to learn from the agent written bots? Or are they just inferior versions of the best bots because the time limit is so short? Is there any indication that they’re trained on the code from the human written bots (like, do they magically “guess” creating functionality that requires experimental feedback or domain experience?) How much are […]

Dan Gant (author of Purple Wave) has written about some of this.

I did a 48 hour test with GPT-6 Astra and Claude Opus 5.5 and we saw some interesting uses of Psionic Storm.

I've open sourced some of GPT-Astra's work (below). It actually did an interesting amount of changes in strategy over time as it's opponents became more difficult.

<https://github.com/llmskirmish/starskirmish-hillclimb>

#### 5

> none of these games really require a lot of experimental feedback, the goals are well stated and known; experiments may drive optimization if thats the question.
>
> as far as the on rails comment : there's no good way to know the provenance of an LLM output, but the LLM made bots generally look like very small, modular, sometimes functionalized versions […]

I would disagree that creating a StarCraft: BW bot doesn't require experimental feedback. The way a human author typically improves their bot is by having it play opponents and A/B test tactics and strategies.

There's also a pretty high profile StarCraft: BW bot right now called Pluto trained exclusively by self play RL (AlphaStar style).

#### 6

> The video shows GLM but it's not in any graphs. Are there more complete charts anywhere else? Ones that include the 45 LLMs?

GLM 5.3 is captured in the v0.1 write up here: <https://starskirmish.com/bench/v0-1/>

#### 7

> why protoss?

Protoss has the most mature human written SC BW bot scene right now. If you look on BASIL ladder much of the top 10 are Protoss.

Protoss vs Protoss only also helps downscope the problem given the time constraints

#### 8

> What if we let the agents play directly instead of writing bots?

I think we want to move beyond code based bots asking the LLMs to try to train a custom neural net, in a limited time + compute, to play StarCraft BW is probably the most promising direction

I am considering an experiment where the task is to try to win by adversarially targeting Pluto (a high profile self play based RL model)

#### 9

> Wow this is interesting to me from another angle. A friend of mine created a benchmark to evaluate LLMs on 9x9 Go (using KataGo opponents as Elo anchors) [1]. The relative rankings of this (StarSkirmish Bench v0.2) benchmark (GPT-6 Astra > GPT-6.1 Sol > Gemini 4 Argon > Claude Opus 5.5 > Claude Fable 5.1 > Claude Sonnet 5.5) matches […]

I am very interested in benchmark correlations.

Vals IOI, olympiad programming problems solved in C++, and WeirdML v3, unusual machine learning coding tasks also mirror StarSkirmish Bench.

I did a StarCraft: BW hillclimb experiment with GPT-6 Astra and Claude 5.5 Opus. Peter Gostev did a Chess hillclimb saw similar behavior as I did with GPT-6 Astra.

#### 10

> StarCraft probably has hundreds of bot implementations lying on GitHub. Which makes this bench a recall-from-the-training-set competition, essentially. I tried that method on old games that certainly do not have a ton of bot implementations on GitHub. It revealed some interesting aspects about LLM reasoning and ways to use it.  <https://replicated.live/blog/games>
>
> Overall, this is a useful benchmarking approach. May take some newer papers and evaluate them this way.

When I shared the initial results with the Brood War AI community they also had these concerns about recall-from-the-training-set.

I have shared examples that the tested AI models have written. It turns out that the AI models write code that does not resemble any of the bots in the training data.

<https://github.com/llmskirmish/starskirmish-hillclimb>

#### 11

> It's a 51 hour video but I still don't think that's enough time to play 1000 games. How did it work?

Up to 30 games could be played simultaneously - this makes it easier to test the impact of strategy changes.
