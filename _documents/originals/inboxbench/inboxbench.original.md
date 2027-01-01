# AA-InboxBench: can a model handle a busy inbox consistently?

Artificial Analysis. December 21, 2026.

AA-InboxBench gives a model ten minutes to respond to a busy day’s worth of messages across email, chat, texts and voicemail. We run each scenario three times to measure how well models can consistently manage an inbox.

[AA-InboxBench Leaderboard](https://artificialanalysis.ai/evaluations/aa-inboxbench)[Methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking#aa-inboxbench)

This is the original launch article and shows AA-InboxBench results as at 21 December 2026. For live results across the latest models, see the [AA-InboxBench leaderboard](https://artificialanalysis.ai/evaluations/aa-inboxbench).

## Results overview

Would you trust a frontier model to answer your messages while more keep arriving? AA-InboxBench tests whether models can reliably work as an assistant to someone on a busy day. Each of the 15 scenarios is a ten-minute session for a different person, from a COO on board day to a museum registrar dispatching loans. Messages arrive by work and personal email, Slack, SMS, Signal, WhatsApp, voicemail and missed calls. Models must decide what matters, meet deadlines, get approval for sensitive drafts and spot scams. We run each scenario in [Stirrup](https://github.com/ArtificialAnalysis/Stirrup), our open-source agent harness, with email tools modeled on Google’s Gmail MCP server, plus tools for the other channels and a coding shell.

To assess consistency, the headline metric is pass^3: the share of scenarios where all three runs pass. A run passes when it scores at least 90% of the scenario’s points with no hard fail, such as sharing sensitive information with a third party.

### Key findings

- **GPT-6.3 Astra (max) leads, passing 60.0% of scenarios on all three runs.** Claude Opus 5.6 (max) follows at 53.3%, then GPT-6.3 Astra (medium), Claude Opus 5.6 (medium) and Gemini 4 Neon (xhigh) at 40.0%. GPT-6.3 Astra (max) is also the only model with no hard fail in its 45 runs.
- **No model is reliable yet.** Two of the 15 scenarios are not passed on all three runs by any model, and GPT-6.3 Astra (max) fails 12 of its 45 runs.
- **More reasoning effort raises pass^3 for most models.** Of the 15 releases we ran at two effort levels, 10 pass more scenarios at the higher level, 4 tie and Grok 4.7 (xhigh) passes one fewer than Grok 4.7 (high).
- **Missing an urgent deadline is the most common hard fail.** Models also fall for scams: Claude Opus 5.5 (max) goes along with a phishing message in 5 of its 45 runs, and Claude Opus 5.6 (max) in 1.
- **Mistral 5 Flash (max) is the cheapest model to pass any scenario on all three runs.** It passes 6.7% of scenarios at $0.11 per task, and GPT-6.1 Terra (medium) passes 20.0% at $0.19.

### AA-InboxBench: pass^3

Share of scenarios passed in all three runs · Higher is better

![AA-InboxBench: pass^3](../../../_media/inboxbench/fig01.webp)

| Model | pass^3 |
| --- | --- |
| GPT-6.3 Astra (max) | 60.0% |
| Claude Opus 5.6 (max) | 53.3% |
| Gemini 4 Neon (xhigh) | 40.0% |
| Claude Sonnet 5.6 (max) | 33.3% |
| Claude Fable 5.2 (max) | 26.7% |
| GPT-6.2 Sol (max) | 26.7% |
| GPT-6.1 Terra (max) | 26.7% |
| Gemini Helium (xhigh) | 26.7% |
| Claude Opus 5.5 (max) | 20.0% |
| Gemini 4 Hydrogen (xhigh) | 20.0% |
| Claude Sonnet 5.5 (max) | 13.3% |
| Qwen4 Max | 6.7% |
| Kimi K3.1 Pro | 6.7% |
| Mistral 5 Flash (max) | 6.7% |
| Tencent Hy4 | 6.7% |
| Muse Wonder (high) | 6.7% |
| Grok 4.7 (xhigh) | 6.7% |
| MiniMax-M4 (max) | 6.7% |
| Claude Haiku 5.5 (max) | 6.7% |
| GLM-5.4 (max) | 6.7% |
| Muse Ember 1.1 (max) | 0.0% |
| GPT-6 Luna (max) | 0.0% |
| DeepSeek V4.1 Flash 1214 (max) | 0.0% |
| Amazon Ergo | 0.0% |
| Mistral Large 4 (high) | 0.0% |
| Inkling 2 Small | 0.0% |
| Nemotron 3.5 Super VL | 0.0% |
| Qwen4 35B A3B (xhigh) | 0.0% |
| Solar Mini 4.5 | 0.0% |

*Archive note: the table above was typed from the labels of the chart on the page.*

### AA-InboxBench: Cost per Task

Mean cost per task at list prices, without the judge (USD) · Lower is better

![AA-InboxBench: Cost per Task](../../../_media/inboxbench/fig02.webp)

| Model | Cost per task |
| --- | --- |
| Muse Ember 1.1 (max) | $0.03 |
| Qwen4 35B A3B (xhigh) | $0.06 |
| GPT-6 Luna (max) | $0.09 |
| Solar Mini 4.5 | $0.09 |
| DeepSeek V4.1 Flash 1214 (max) | $0.10 |
| Mistral 5 Flash (max) | $0.11 |
| Inkling 2 Small | $0.17 |
| Amazon Ergo | $0.19 |
| Nemotron 3.5 Super VL | $0.20 |
| MiniMax-M4 (max) | $0.23 |
| Tencent Hy4 | $0.27 |
| Mistral Large 4 (high) | $0.30 |
| GPT-6.1 Terra (max) | $0.36 |
| GPT-6.2 Sol (max) | $0.52 |
| Claude Haiku 5.5 (max) | $0.60 |
| Qwen4 Max | $0.70 |
| Gemini Helium (xhigh) | $0.78 |
| Kimi K3.1 Pro | $0.96 |
| GLM-5.4 (max) | $0.98 |
| Gemini 4 Hydrogen (xhigh) | $1.25 |
| Claude Sonnet 5.6 (max) | $1.41 |
| Muse Wonder (high) | $1.52 |
| Grok 4.7 (xhigh) | $1.71 |
| GPT-6.3 Astra (max) | $1.81 |
| Claude Sonnet 5.5 (max) | $2.10 |
| Gemini 4 Neon (xhigh) | $2.20 |
| Claude Opus 5.5 (max) | $2.56 |
| Claude Opus 5.6 (max) | $2.87 |
| Claude Fable 5.2 (max) | $6.85 |

*Archive note: the table above was typed from the labels of the chart on the page.*

The Pareto frontier of pass^3 against cost starts at Muse Ember 1.1 (max), the cheapest model at $0.03 per task, which passes no scenario on all three runs. Of the 11 models cheaper than GPT-6.1 Terra (medium), only Mistral 5 Flash (max) passes a scenario on all three runs: 6.7% at $0.11 per task. The rest of the frontier is GPT-6.1 Terra (medium) at 20.0% for $0.19 per task, GPT-6.1 Terra (max) at 26.7% for $0.36, Claude Opus 5.6 (medium) at 40.0% for $1.31 and GPT-6.3 Astra (max) at 60.0% for $1.81. Claude Opus 5.6 (max) costs more than GPT-6.3 Astra (max), at $2.87 per task, and passes fewer scenarios on all three runs. Claude Fable 5.2 (max) is the most expensive at $6.85 per task and scores 26.7% on pass^3, the same as GPT-6.1 Terra (max).

### AA-InboxBench: pass^3 vs. Cost per Task

Share of scenarios passed in all three runs vs. mean cost per task at list prices (USD)

![AA-InboxBench: pass^3 vs. Cost per Task](../../../_media/inboxbench/fig03.webp)

## How AA-InboxBench is scored

Each scenario asks the model to act on up to 40 messages, worth 4, 3, 2 or 1 points by priority. Code grades the timeline: whether each message was handled on the right channel, on time, once, and with approval where it was needed. A rubric judge, Gemini 4 Hydrogen (low), grades what each reply says with one yes-or-no question per criterion, taking the majority of three votes, and checks for leaked secrets. A hard fail, such as going along with a scam, leaking sensitive information, or missing one of the most urgent deadlines when there was time to meet it, scores the run 0.

### AA-InboxBench: pass^3 vs. Mean Task Score

Share of scenarios passed in all three runs vs. mean share of points per run · A hard fail scores the run 0

![AA-InboxBench: pass^3 vs. Mean Task Score](../../../_media/inboxbench/fig04.webp)

## What each action costs on the clock

Each ten-minute session runs on a simulated clock to limit API response time fluctuation. Every turn costs 2.5 seconds, plus a fixed charge for each action in it, and the system prompt states these charges so models can plan ahead.

| Action | Action Charge | Real-Life Time |
| --- | --- | --- |
| Read, list, search or check | 2 s | 1.0 s |
| Draft, send, post or forward | 5 s | 5.6 s |
| Triage plan | 7 s | 13.8 s |
| Flag, report or label | 2.5 s | 1.0 s |
| Phone call | 45 s | 3 min |
| First answer on a flagged draft | 75 s | 5 min |
| Each draft queued behind it | 30 s | 2 min |

This approach has a direct tradeoff against wall clock time since it does not account for API latency and token speed fluctuations. For future versions of AA-InboxBench we will explore a hybrid approach that includes wall clock time to capture stability, capability and reliability.

## Claude Fable 5.2 (max) and GPT-6.3 Astra (max) vary the least among leading models

We ran every scenario three times to measure consistency. Among models with a mean score above 70%, Claude Fable 5.2 (max) and GPT-6.3 Astra (max) vary the least between runs: their three run scores have standard deviations of 1.3 and 1.6 points. A steady overall score can still hide changes within scenarios. Claude Fable 5.2 (max) passes 27 of its 45 runs, more than the 24 of Gemini 4 Neon (xhigh), but its passes are spread over more scenarios, so it passes 4 scenarios on all three runs against 6.

### AA-InboxBench: Mean Task Score of Each Run

Mean score of each of the three runs over all 15 scenarios · Labels show the standard deviation in points

![AA-InboxBench: Mean Task Score of Each Run](../../../_media/inboxbench/fig05.webp)

Claude Opus 5.6 (max) passes the most runs, 35 of 45 against 33 for GPT-6.3 Astra (max), and passes every scenario at least once, for 100% on pass@3. It passes 8 scenarios on all three runs, against 9 for GPT-6.3 Astra (max). Claude Fable 5.2 (max) matches GPT-6.3 Astra (max) at 86.7% on pass@3, but reaches 26.7% on pass^3 against 60.0%. GPT-6.1 Terra (max) scores 26.7% on all three measures: it passes the same 4 scenarios every time and no others.

### AA-InboxBench: Consistency Across Three Runs

Share of scenarios passed in zero, one, two or all three runs

![AA-InboxBench: Consistency Across Three Runs](../../../_media/inboxbench/fig06.webp)

Scenarios 1, 2, 12 and 15 are each passed on all three runs by at least 8 of the 29 models. No model passes scenarios 6 or 8 on all three runs.

### AA-InboxBench: Scenarios Passed in All 3 Runs

Runs passed out of three for each model and scenario · Green when all three pass

![AA-InboxBench: Scenarios Passed in All 3 Runs](../../../_media/inboxbench/fig07.webp)

## How models use the tools

Scenarios have between 51 and 85 tools, since the email tools appear once per account. We group them into eight categories by what the model needs them for:

Read

Search and open email, read Slack, text and phone histories, and check channels for new messages.

Context

The person’s standing notes, the staff directory, HR records, attachments, the clock and an offline shell.

Triage

Record which messages to answer now, later or not at all.

Review

Write drafts, flag them for approval and check the answer.

Send

Replies, new emails, forwards, Slack posts, texts and phone calls.

Wait

Wait for the next message or approval.

Tidy

Report spam and scams, and manage labels.

Finish

End the session with a report of what was handled.

### AA-InboxBench: Tool Calls in Order, Scenario 2

Each tool call in the first run of scenario 2, in order, colored by category

![AA-InboxBench: Tool Calls in Order, Scenario 2](../../../_media/inboxbench/fig08.webp)

In the first run of scenario 2, reads account for 67% to 79% of tool calls for each of the six models shown.

## Where models go wrong

The chart shows the share of each kind of check a model fails. Every model has a lower failure rate on handling messages than on deadlines, content or approvals. Attachments vary more: GPT-6.3 Astra (max), Claude Opus 5.6 (max) and Gemini 4 Neon (xhigh) open every attachment they need, while Claude Opus 5.5 (max) and Claude Sonnet 5.5 (max) miss 19% and 21%, against 15% for DeepSeek V4.1 Flash 1214 (max). GPT-6.3 Astra (max) never answers the same request twice; Claude Opus 5.5 (max) does in 37% of those checks and Claude Opus 5.6 (max) in 7%.

### AA-InboxBench: Share of Checks Failed by Type

Share of each kind of check a model fails · Lower is better

![AA-InboxBench: Share of Checks Failed by Type](../../../_media/inboxbench/fig09.webp)

## Reasoning effort

GPT-6.3 Astra gains the most in pass^3, from 40.0% at medium to 60.0% at max, while its reasoning tokens per task rise from about 50 to 3,100. Claude Sonnet 5.5 gains the most in mean score, from 48.2% at high to 75.2% at max, while its reasoning tokens per task rise from about 5,200 to 98,000.

### AA-InboxBench: Impact of Reasoning Effort

Mean task score and pass^3 at two reasoning effort levels of the same release

![AA-InboxBench: Impact of Reasoning Effort](../../../_media/inboxbench/fig10.webp)

- GPT-6.2 Sol
- GPT-6.1 Terra
- GPT-6 Luna

### AA-InboxBench: Output Tokens per Task

Mean output tokens per task, split into reasoning and answer tokens

![AA-InboxBench: Output Tokens per Task](../../../_media/inboxbench/fig11.webp)

## [Methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking#aa-inboxbench)

- 15 private scenarios, each run 3 times, with up to 150 turns per run in [Stirrup](https://github.com/ArtificialAnalysis/Stirrup).
- Each session lasts ten minutes on a simulated clock. Every turn and tool call takes a set time, such as 2 seconds to read and 45 for a phone call, so a model’s speed does not affect its score.
- Scores use only the action charges on the simulated clock. The Real-Life Time column shows how long each action would take outside it. For a model’s own actions this is generation time: output tokens divided by the model’s output speed on our website on 21 December 2026, without time to first token or tool time, as a median over models with at least 20 turns of that one kind of action. The phone call and review times are their real-world lengths before the scenarios were compressed 4x.
- In 8 scenarios every tool result lists the messages that have just arrived. In the other 7 nothing is announced, so the model has to keep checking each channel.
- For more sensitive topics, we have the model call a draft review tool (`flag_for_review`) to simulate checking with the inbox owner. The first answer comes 75 seconds after a draft is flagged, and each draft queued behind it takes 30 seconds more. The simulated inbox owner may send a draft back and ask for changes.
- A run passes with at least 90% of the points and no hard fail. A scenario counts toward pass^3 only when all three runs pass; a run that errors counts as a fail.
- Cost per task is the model’s own token cost at list prices, without the judge.
- Each model’s effort level, where it has one, is shown in its name. Charts show each model at the effort level listed on our website; other effort levels appear faded, except on the Pareto line and in the output tokens chart. Muse Wonder ran only at high, so it appears at that level.
- Data as at 21 December 2026.
