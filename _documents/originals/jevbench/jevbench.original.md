# JevBench: decision model benchmark and leaderboard

Benchmark Heaven, <https://benchmarkheaven.com/jev-models>, version v1.8.119 of the page, captured 2026-12-26.

*Archive note: the page holds about 56,000 words, almost all of them notes on 549 systems. This excerpt keeps the explanations, the rules, the answers to questions and the first rows of two rankings.*

## JevBench Capability Score (all groups)

Capability Score averages Intelligence and Calibration. H2O-Lightning-27B v2.0, Qoder Decision 1, Starlord-27B-v2.5, Starlord-27B-v2.6.1-EVoD-preview, Strands Decider v2 31B, UbiAgent Meteor v1.0 27B, Torchcast Decision 31B v1.0, Jev 1.16.0, Starlord-27B-v2.2-preview, IF-YFXJ-27B-v4, MetaDecision-31B-Rain share rank 1.

Jev-class means at most 2× the cost and median latency of Jev (v1.5 reference).

Wide coloured bar = Capability Score (0–100). Thin bars: cost above, median latency below; shared log ratio scale 0.25× … 64× Jev (v1.5 reference), ticks at 1× and 2× (cap). Shorter is cheaper or faster. * = est. (estimated cost). Numbers show score positions within each group; ties share a number. Measurement and scale-conversion details are in ⓘ. Tap ⓘ or hover a row or thin bar for details.

Cost and latency correlate here (Spearman ρ = 0.38, n = 534).

Use = run this open-weights model yourself: own endpoint, API, local install or hardware, on Decision Models. Decision Models is run by the same company as Benchmark Heaven. Every open-weights row gets the same link, whether or not we serve the model; it never affects scores or ranks.

Numbered by Capability Score within this group; wrappers and systems without a price follow the priced systems. Each row says which limit it misses, measured against Jev ($0.032 per 1,000 decisions, median 0.62 s).

Jev-class = cost per decision at most 2× Jev's (≤ $0.065 per 1,000 decisions) and median latency at most 2× Jev's (≤ 1.23 s), the adjusted p50 — the same median the speed chart plots, not the four-axis Speed score. 453 of 547 systems qualify; the other 94, including the general-purpose LLMs, are listed below the divider in the ranking. The charts below show speed and cost beside Capability Score; the official JevBench Score weighs all four axes.

| Position | System | Intelligence | Cost score | Capability Score |
| --- | --- | --- | --- | --- |
| 1 | H2O-Lightning-27B v2.0 | 85.2 | 56.5 | 91.3 |
| 1 | Qoder Decision 1 | 84.2 | 55.5 | 91.3 |
| 1 | Starlord-27B-v2.5 | 83.3 | 55.8 | 91.2 |
| 1 | Starlord-27B-v2.6.1-EVoD-preview | 84.1 | 52.2 | 90.6 |
| 1 | Strands Decider v2 31B | 85.3 | 58.1 | 90.4 |
| 1 | UbiAgent Meteor v1.0 27B | 83.1 | 56.1 | 90.0 |
| 1 | Torchcast Decision 31B v1.0 | 85.5 | 59.4 | 89.5 |
| 1 | Jev 1.16.0 | 79.3 | 56.9 | 89.4 |
| 1 | Starlord-27B-v2.2-preview | 85.1 | 53.5 | 89.3 |
| 1 | IF-YFXJ-27B-v4 | 77.1 | 58.7 | 88.5 |
| 1 | MetaDecision-31B-Rain | 85.0 | 55.0 | 88.3 |
| 12 | H2O-Lightning-31B v1.3.4 | 85.0 | 60.2 | 87.9 |
| 12 | PKU-KCL-Meteor-v1.5-27B | 78.1 | 55.9 | 87.4 |
| 12 | APUS-Reflex-2.2-Loop | 77.9 | 54.6 | 87.2 |
| 12 | Karpo-Decision-31B | 80.2 | 57.9 | 87.2 |
| 12 | GLiDE-27B | 76.6 | 56.8 | 87.1 |
| 12 | IF-YFXJ-32B-v2 | 76.5 | 55.3 | 87.1 |
| 12 | APUS-Reflex-v2.3 | 76.5 | 53.0 | 86.5 |
| 12 | Vera Large 3o | 76.3 | 56.3 | 86.4 |
| 12 | kettei-fat | 79.8 | 57.4 | 86.3 |

## Pareto frontier: capability against cost and speed

The red line joins the systems nobody beats on both axes at once; blue marks Jev, the reference, on or off the frontier; hover or tap a point for the system that beats it. Shaded: beyond the Jev-class cap.

15 of 453 systems on the frontier: no other system is both cheaper and more capable.

3 of 453 systems on the frontier: no other system is both faster and more capable.

## JevBench Composite Score (all groups): 529 ranked systems

Official· four axes 0–100, equal-weight harmonic mean ·

Qoder Decision Lite 1 (formerly Starlord-4B-v2.4), Starlord-4B-v2.5, H2O-Lightning-4B v2.0 (JevBench mode), Strands Decider v2 26B-A4B, Torchcast Decision 4B (v1.3) and H2O-Lightning-4B v2.0 are tied within the comparison margin of 2.1 points.

549 of 549 systems, sorted by official rank, #1 first.

| Position | System | Base model | Composite Score | Intelligence | Calibration | Speed | Cost | Cost per 1,000 decisions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Qoder Decision Lite 1 | undisclosed | 82.1 | 70 | 92 | 94 | 77 | $0.0094 (estimate) |
| 1 | Starlord-4B-v2.5 | Qwen/Qwen3.5-4B | 81.8 | 68 | 91 | 96 | 78 | $0.0085 (estimate) |
| 1 | H2O-Lightning-4B v2.0 (JevBench mode) | Qwen/Qwen3.5-4B | 81.8 | 67 | 94 | 96 | 78 | $0.0087 (estimate) |
| 1 | Strands Decider v2 26B-A4B | google/gemma-4-26B-A4B-it | 80.7 | 73 | 91 | 89 | 74 | $0.0073 (estimate) |
| 1 | Torchcast Decision 4B (v1.3) | Qwen/Qwen3.5-4B | 80.5 | 67 | 88 | 92 | 79 | $0.0049 (estimate) |
| 1 | H2O-Lightning-4B v2.0 | Qwen/Qwen3.5-4B | 80.3 | 68 | 93 | 93 | 73 | $0.013 (estimate) |
| 7 | decide-1.1 | undisclosed | 79.9 | 73 | 90 | 91 | 70 | $0.0098 |
| 8 | H2O-Lightning-4B v1.4.1 | Qwen/Qwen3.5-4B | 79.5 | 62 | 88 | 94 | 83 | $0.0036 (estimate) |
| 8 | Jev 1.16.0 | undisclosed | 79.4 | 79 | 99 | 99 | 57 | $0.044 |
| 8 | H2O-Lightning-31B v1.3.4 | google/gemma-4-31B-it | 79.3 | 85 | 91 | 90 | 60 | $0.021 (estimate) |
| 8 | Starlord-4B-v2.2-preview | Qwen/Qwen3.5-4B | 79.2 | 67 | 86 | 94 | 75 | $0.0068 (estimate) |
| 8 | Torchcast Decision 31B v1.0 | google/gemma-4-31B-it | 78.9 | 85 | 93 | 87 | 59 | $0.023 (estimate) |

## Intelligence gate and Noul decisiveness

The Composite applies a soft gate below Intelligence 50 (× (I/50)²). Rows under it show their value with a "below gate" label. The decisive rate is the share of valid Noul answers with P(yes) ≥ 0.80 or ≤ 0.20 (for systems that return only a label, every valid label counts as decisive); only decisive answers count as answers. Accuracy among decisive answers is a diagnostic and does not enter any score.

## What a decision costs

Every price here is US dollars per 1,000 decisions, not per 1,000 tokens. One decision is a whole typed request (state, rubric and options), not a single token.

Rows with a public tariff (per token or per request) are priced at that tariff times the tokens they used; 24 rows on this board carry one. Open-weights rows have no tariff of their own: they carry the market reference price of their base model (the list price of the same weights at a large inference provider) times their tokens, marked “est.”. Most rows keep their documented v1.5 cost per 1,000 decisions; each row's basis below and in its cost cell says how it was priced. We do not use per-minute GPU rental or our own CPU time; the GPU cost calculator on the main board shows that view separately. 14 rows have no eligible price and are listed as unpriced.

Price rules. Only public, bookable list prices that have been in effect for at least 30 days count; a manufacturer's standard, non-promotional launch list price counts from day one, and promotions, subsidies, credits and free tiers never do. A self-hosted open-weights row is never priced below its base model's market reference price; API offerings are ranked at their own list price. A system without any eligible price is listed as unpriced. A later price change triggers a re-score with a visible note on the row.

API models with a known base model. On this board they also show a striped second bar: the score and rank they would have at the base-model reference price.

## How the epochs are combined

December-only results are converted to the Epoch 1 scale using 7 models measured on both pools. Systems measured in Epoch 1 retain their published scores. The comparison margins are 2.1 points for Composite A and 3.5 for Capability. Systems within the comparison margin share a rank number when either score uses an estimated scale conversion; details are in ⓘ.

No model was measured on both the 22 Nov 2026 draw and another draw, so there is no shared reference model. Every draw does contain the same 300 public questions. On the reference draw, a line is fitted from public to held-out Intelligence (and from public Intelligence to Calibration) over rows with public Intelligence of at least 45. The shift is the median distance from that line on the reference draw minus the same median on the new draw; Intelligence is halved because held-out items carry half its weight. Intervals: 1,000 bootstrap resamples of systems, seed 16. A shift is applied only when its 95% interval excludes zero. The same estimate on the 27 Oct draw agrees with the shift measured there with four reference models. Fewer rows support this estimate than a reference-model run would. It assumes the 22 Nov systems were tuned on the public questions about as much as the reference systems.

See the original measurements on Pool Epoch 1 and Pool Epoch 2.

Each converted axis adds the median of Epoch 1 minus Epoch 2 across the reference models. Intelligence +16.42, Calibration +9.02, Speed +3.40 and Cost +6.25. Adjusted axes are clipped to 0–100. Capability averages Intelligence and Calibration. Composite A, B and C use the published weighted harmonic means and quadratic floors. Cost in dollars, measured latency and the eligibility caps retain their original basis.

The references span 71.3–89.5 on the Epoch 1 Capability scale. Outside that range, the conversion extrapolates. Six pairs share an exact model pin. Quyet uses the same hosted model identifier across both epochs. Residuals are measured Epoch 1 points minus estimated Epoch 1 points. The root mean square residual is 1.66 points for Composite A and 3.54 for Capability.

## Frequently asked questions

### What is JevBench?

JevBench is Benchmark Heaven’s benchmark for AI decision models, including Jev-compatible systems: state and a bounded rubric in, a typed answer out. It measures Intelligence, Calibration, Speed and Cost.

### How close are the highest JevBench Capability scores?

H2O-Lightning-27B v2.0 (JevBench mode), Qoder Decision 1 (formerly Starlord-27B-v2.4), Starlord-27B-v2.5, Starlord-27B-v2.6.1-EVoD-preview, Strands Decider v2 31B, UbiAgent Meteor v1.0 27B, Torchcast Decision 31B v1.0, Jev 1.16.0 (TypeSafe AI), Starlord-27B-v2.2-preview, IF-YFXJ-27B-v4 and MetaDecision-31B-Rain are tied within the comparison margin of 3.5 points.

### How is the Capability Score computed?

Capability averages Intelligence and Calibration. The official Capability ranking includes models within the frozen dollar-cost and median-latency caps. Open-weight models and hosted APIs appear together.

### What does ≈E2 mean?

The result was measured only on Pool Epoch 2 and converted to the Epoch 1 scale using reference models measured on both pools.

### Why does JevBench have a 10-second limit per decision?

A decision model runs inside live software, where an answer that arrives half a minute late is usually as useless as no answer. A median time hides this: a system can answer most items in a fraction of a second and still spend 30 seconds or more on many of them. From v1.7.0 the limit makes the slow tail count, in Intelligence (a late decision counts as failed) and in Speed (all times count).

## Release history (the first entries)

- The unified leaderboard keeps the Epoch 1 score scale. December-only results are converted using models measured in both epochs. See the conversion method and reference results.
- Since v1.7.0: a decision that takes longer than 10 seconds (measured time) counts as a wrong answer and as zero calibration for that item, and Speed uses all decisions. The v1.6 values stay visible on every row.
- JevBench v1.8.119 · 2026-12-26 · Added two more rows on d1223: RSI-Jev v7.1-VL 4B and RSI-Jev v7.0-VL 4B.

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=49800574> · 154 points and 39 comments at the time of capture.

## Post

Hi HN! I built JevBench because Jev kicks ass, and the world deserves to know how the serious open source and fake lookalike projects *really* perform in comparison.

Jev-class models return bounded choices and probabilities instead of text, and are disruptively faster and cheaper than LLMs, while being similarly intelligent on the text input they operate on.

JevBench allows looking at accuracy, latency and price all at once, in a weighted way - you can even configure the weighting.

A full run asks 534 English decisions. The v1.3 score combines chance-corrected Intelligence, Calibration, Speed and Cost.

Leaderboard right now:

```
  #1 - Jev            74.4
  #2 - SemIf          73.1
  #3 - djev           73.0
  #4 - Winnow-12B Q8  71.2
  #5 reflex 4B        70.3.
```

MIT harness, public items, frozen artifacts, scoring code and public per-task outcomes:

<https://github.com/fstandhartinger/jevbench>

Two no-signup demos:

<https://who-is-right.app.mintapis.com>

<https://is-it-ai-slop.app.mintapis.com>

Limitations: English-only; latency from one German server; local/demo latency gets a disclosed ×2 adjustment (+150 ms on my servers) which is an informed assumption; held-out prompts still reach evaluated services; ~1-point gaps can be noise.

Wdyt?

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> It is strange that you put the BGE reranker in the list but not BART which is an actual zero shot classifier.

Good call... BART-large-MNLI is the classic zero-shot baseline and it should be there. Adding it to the next run.

### 2

> I think it’s much more likely that these benchmarks are not good, in that they do not explore much of the space that jev was (likely) trained to cover. The doom demo is a good example — I’d like to see a wide variety of things like that included in any benchmark, not just ‘email classification’ or what have you.
>
>  […]

Agree the coverage question is real. Today it's text decisions (intent, routing, extraction, scoring, harder multi-constraint cases). We're working on screen/computer-use and image decisions (a noindex preview exists) because that's closer to where Jev-class models will actually be used. Suggestions for task families are very welcome as GitHub issues.

### 3

> <https://is-it-ai-slop.app.mintapis.com/> is a fun tool. Is the source or methodology for that in the github repo? I couldn't find it immediately.
>
> We've been experimenting with Jev for classifying email, some thoughts here: <https://housecat.com/blog/classifying-email>
>
> Flagging AI written email is a much requested feature too.

Thanks! Yeah, the code is open: <https://github.com/fstandhartinger/who-is-right>.
Email classifying is definitely a good Jev usecase, I agree

### 4

> Can you please add our model to benchmark?
> <https://gambler-relay-us-west1.leo-fish.ts.net/demo>

Happy to — please open an issue at <https://github.com/fstandhartinger/jevbench/issues> with an endpoint or runnable code, the model and licence, and whether it was trained on the public items. Every entrant runs through the same harness, including the sealed set.
I definitely prefer open models I can run locally, because sending our private held-out set of tasks to an external API produces some headaches on ur side and basically means we have to rotate the test set a lot, to avoid contaimination.
We can call API hosted models though, we'll just flag the leaderboard entries appropriately.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 400 words. Names are omitted.*

### Reader 1

$40m in funding, 2 years in stealth.

Performs on-par with SemIf which was built in a couple days and apparently uses *raw* Qwen, with no fine-tuning. SemIf runs in your freaking browser. Oh and Jev is twice as expensive?

Is it surprising that Jev consistently thinks it's Qwen?

I'm almost convinced that Jev is a scam. Take Qwen, fine tune it a little, tell investors it cost $10m, spend $1m on advertising, profit.

### Reader 2

You can spot vibecoded websites by how they include the prompt or commit-style comments into the literal interface, instead of communicating it via visual context (or simply excluding it)

> Sort by any column; values the run could not produce always sort last. Hover a cost for how it was priced, a latency for the endpoint. Names link to each project.

A designer would never write this, but an LLM just inserts it by making it small grey text next to the interface, just like it does with inane code comments.

### Reader 3

I was trying to figure out what exactly the tests here are. I guess I found some of the questions (here: <https://github.com/fstandhartinger/jevbench/blob/main/datasets/public/easy.jsonl>)

e.g.,

```
  "instructions": "Which intent does the user's message express?",
  "labels":["set_alarm", "play_music", "weather", "send_message", "turn_off_lights"],
  "state": "Play some Taylor Swift.",
  "expected": "play_music"
```

### Reader 4

<https://is-it-ai-slop.app.mintapis.com/> is a fun tool. Is the source or methodology for that in the github repo? I couldn't find it immediately.

We've been experimenting with Jev for classifying email, some thoughts here: <https://housecat.com/blog/classifying-email>

Flagging AI written email is a much requested feature too.
