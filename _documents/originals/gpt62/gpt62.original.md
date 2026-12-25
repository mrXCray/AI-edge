[Original](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

# Introducing GPT-6.2 Astra and Sol

November 17, 2026

We’re introducing **GPT-6.2 Astra**, our new frontier model for your hardest projects, and **GPT-6.2 Sol**, our efficient, versatile model for everyday work. Both models deliver better results on demanding tasks with fewer output tokens, so you can get more done within your usage limits. For businesses and developers, that means frontier performance at costs that make sense at scale.

GPT-6.2 Astra sets a new quality bar for AI in complex professional work. Its slides, spreadsheets, and documents read less like AI, and more closely follow the templates you provide and the conventions of your field. It writes cleaner code and builds frontends that look and work better, particularly for websites, gaming, and 3D design.

On Agents’ Last Exam, which tests multistep professional work, GPT-6.2 Astra sets a new high, scoring 5.2 points higher than GPT-6 Astra at less than a third of the cost, and 5.5 points ahead of Claude Fable 5.2 at just 5% of the cost.

Agents' Last Exam v1.1

![Agents' Last Exam v1.1](../../../_media/gpt62/gpt62-12.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.47 | 65.77% |
| GPT-6.2 Astra | Medium | \$1.06 | 72.06% |
| GPT-6.2 Astra | High | \$2.05 | 75.96% |
| GPT-6.2 Astra | Xhigh | \$2.89 | 78.33% |
| GPT-6.2 Astra | Max | \$4.47 | 77.61% |
| GPT-6 Astra | Low | \$5.40 | 67.87% |
| GPT-6 Astra | Medium | \$6.21 | 71.16% |
| GPT-6 Astra | High | \$6.87 | 71.04% |
| GPT-6 Astra | Xhigh | \$7.56 | 71.68% |
| GPT-6 Astra | Max | \$8.99 | 73.14% |
| GPT-6.2 Sol | Low | \$0.27 | 66.65% |
| GPT-6.2 Sol | Medium | \$0.57 | 70.26% |
| GPT-6.2 Sol | High | \$0.69 | 72.04% |
| GPT-6.2 Sol | Xhigh | \$0.86 | 72.48% |
| GPT-6.2 Sol | Max | \$1.32 | 73.04% |
| GPT-6.1 Sol | Low | \$0.21 | 60.98% |
| GPT-6.1 Sol | Medium | \$0.46 | 68.77% |
| GPT-6.1 Sol | High | \$0.98 | 72.34% |
| GPT-6.1 Sol | Xhigh | \$0.98 | 71.92% |
| GPT-6.1 Sol | Max | \$2.02 | 72.45% |
| Gemini 4 Carbon | High | \$4.60 | 77.41% |
| Claude Opus 5.5 | Max | \$17.57 | 71.6% |
| Claude Fable 5.2 | Max | \$60.05 | 72.79% |

*Agents’ Last Exam evaluates models on long-horizon professional workflows. Its leaderboard results for Fable 5.2 exclude nine tasks that used a fallback model.*

We believe GPT-6.2 Astra is the best model in the world for scientists. It sets a new high on Terminal-Bench-Science 0.1, which tests how well models can carry out scientific work in a terminal. GPT-6.2 Astra scores 9 percentage points higher than GPT-6 Astra at less than one-third the cost. It also sets a new high on the Vals Science Index, which asks models to interpret real biological data and run experiments to infer how a simulated system works.

**Terminal-Bench-Science 0.1**

Terminal-Bench-Science 0.1

![Terminal-Bench-Science 0.1](../../../_media/gpt62/gpt62-01.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Claude Opus 5.5 | Max | \$23.21 | 63.3% |
| GPT-6 Astra | Low | \$11.41 | 55.4% |
| GPT-6 Astra | Medium | \$12.34 | 57.4% |
| GPT-6 Astra | High | \$14.95 | 62% |
| GPT-6 Astra | Xhigh | \$15.76 | 60.9% |
| GPT-6 Astra | Max | \$23.80 | 68.1% |
| GPT-6.1 Sol | Low | \$1.79 | 43.7% |
| GPT-6.1 Sol | Medium | \$2.34 | 47.6% |
| GPT-6.1 Sol | High | \$2.76 | 51.1% |
| GPT-6.1 Sol | Xhigh | \$2.89 | 53.7% |
| GPT-6.1 Sol | Max | \$5.47 | 57% |
| GPT-6.2 Astra | Low | \$2.50 | 56.3% |
| GPT-6.2 Astra | Medium | \$4.20 | 72.3% |
| GPT-6.2 Astra | High | \$5.20 | 74.9% |
| GPT-6.2 Astra | Xhigh | \$5.37 | 74% |
| GPT-6.2 Astra | Max | \$7.15 | 77.1% |
| GPT-6.2 Sol | Low | \$0.86 | 43.4% |
| GPT-6.2 Sol | Medium | \$1.34 | 63.1% |
| GPT-6.2 Sol | High | \$1.51 | 67.7% |
| GPT-6.2 Sol | Xhigh | \$1.61 | 64.3% |
| GPT-6.2 Sol | Max | \$2.21 | 68% |
| Claude Fable 5.2 (mini-swe-agent harness) | Low | \$8.78 | 53.8% |
| Claude Fable 5.2 (mini-swe-agent harness) | Medium | \$10.98 | 60.5% |
| Claude Fable 5.2 (mini-swe-agent harness) | High | \$24.28 | 70% |
| Claude Fable 5.2 (mini-swe-agent harness) | Xhigh | \$31.37 | 67.6% |
| Claude Fable 5.2 (mini-swe-agent harness) | Max | \$45.21 | 73.3% |

*Terminal-Bench-Science 0.1 evaluates models on scientific research workflows.*<sup>1</sup>

**Vals Science Index v1**

Vals Science Index v1

![Vals Science Index v1](../../../_media/gpt62/gpt62-02.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$1.05 | 59.5% |
| GPT-6.2 Astra | Medium | \$1.88 | 67.6% |
| GPT-6.2 Astra | High | \$2.25 | 68.1% |
| GPT-6.2 Astra | Xhigh | \$2.47 | 64.8% |
| GPT-6.2 Astra | Max | \$4.17 | 68.4% |
| GPT-6.2 Sol | Low | \$0.19 | 46.3% |
| GPT-6.2 Sol | Medium | \$0.44 | 56.5% |
| GPT-6.2 Sol | High | \$0.63 | 57.6% |
| GPT-6.2 Sol | Xhigh | \$0.71 | 58.5% |
| GPT-6.2 Sol | Max | \$1.03 | 57.8% |
| GPT-6 Astra | Max | \$8.03 | 65.1% |
| GPT-6.1 Sol | Max | \$1.36 | 59.6% |
| Claude Opus 5.5 | Max | \$8.71 | 58.7% |
| Claude Fable 5.2 | High | \$8.79 | 63.74% |

*The Vals Science Index measures how well AI models analyze biological data, figure out how systems work, and carry out research workflows, with each area counting equally toward the score.*

In the API, GPT-6.2 Astra’s input and output token prices are 20% lower than GPT-6 Astra’s, with a 60% discount on cached input ($8 for input, $0.40 for cached input, and $40 for output, all per million tokens). GPT-6.2 Sol keeps GPT-6.1 Sol’s API token prices. On several benchmarks, both models come close to or outperform other leading models at a small fraction of the cost per task.

**Artificial Analysis Intelligence Index v5.0.1**

Artificial Analysis Intelligence Index v5.0.1

![Artificial Analysis Intelligence Index v5.0.1](../../../_media/gpt62/gpt62-03.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.66 | 45.7 |
| GPT-6.2 Astra | Medium | \$1.62 | 57 |
| GPT-6.2 Astra | High | \$2.07 | 60.1 |
| GPT-6.2 Astra | Xhigh | \$2.52 | 61.6 |
| GPT-6.2 Astra | Max | \$4.00 | 62.1 |
| GPT-6.2 Sol | Low | \$0.18 | 40.6 |
| GPT-6.2 Sol | Medium | \$0.41 | 52.7 |
| GPT-6.2 Sol | High | \$0.56 | 54.9 |
| GPT-6.2 Sol | Xhigh | \$0.65 | 55.7 |
| GPT-6.2 Sol | Max | \$1.01 | 57.3 |
| Gemini 4 Carbon | Low | \$7.19 | 54.2 |
| Gemini 4 Carbon | Medium | \$6.59 | 58.3 |
| Gemini 4 Carbon | High | \$7.76 | 60 |
| Claude Opus 5.5 | Low | \$0.98 | 34.8 |
| Claude Opus 5.5 | Medium | \$2.45 | 48.2 |
| Claude Opus 5.5 | High | \$3.46 | 51.8 |
| Claude Opus 5.5 | Xhigh | \$6.05 | 57.4 |
| Claude Opus 5.5 | Max | \$10.04 | 59.1 |
| GPT-6 Astra | Low | \$1.42 | 43.3 |
| GPT-6 Astra | Medium | \$2.73 | 51.6 |
| GPT-6 Astra | High | \$3.24 | 54.8 |
| GPT-6 Astra | Xhigh | \$3.66 | 55.3 |
| GPT-6 Astra | Max | \$6.24 | 56.9 |
| GPT-6.1 Sol | Low | \$0.16 | 34.8 |
| GPT-6.1 Sol | Medium | \$0.36 | 46.3 |
| GPT-6.1 Sol | High | \$0.59 | 50.3 |
| GPT-6.1 Sol | Xhigh | \$0.76 | 52.5 |
| GPT-6.1 Sol | Max | \$1.27 | 54.6 |
| Claude Fable 5.2 | Low | \$3.10 | 53.9 |
| Claude Fable 5.2 | Medium | \$3.80 | 56.4 |
| Claude Fable 5.2 | High | \$9.08 | 61.8 |
| Claude Fable 5.2 | Xhigh | \$14.83 | 62.2 |
| Claude Fable 5.2 | Max | \$26.54 | 64.6 |

*Artificial Analysis Intelligence Index v5 combines nine evaluations across knowledge work, coding, science, and general knowledge.*

**BenchCAD 2.1 Core**

BenchCAD 2.1 Core

![BenchCAD 2.1 Core](../../../_media/gpt62/gpt62-04.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.98 | 42.6% |
| GPT-6.2 Astra | Medium | \$1.94 | 68.5% |
| GPT-6.2 Astra | High | \$2.89 | 74.6% |
| GPT-6.2 Astra | Xhigh | \$3.36 | 77.6% |
| GPT-6.2 Astra | Max | \$5.43 | 82.5% |
| GPT-6 Astra | Low | \$1.14 | 20.3% |
| GPT-6 Astra | Medium | \$3.73 | 38.7% |
| GPT-6 Astra | High | \$5.38 | 51.1% |
| GPT-6 Astra | Xhigh | \$6.32 | 53.9% |
| GPT-6 Astra | Max | \$9.71 | 62.6% |
| GPT-6.2 Sol | Low | \$0.15 | 23.9% |
| GPT-6.2 Sol | Medium | \$0.29 | 41.2% |
| GPT-6.2 Sol | High | \$0.75 | 64% |
| GPT-6.2 Sol | Xhigh | \$1.00 | 70.4% |
| GPT-6.2 Sol | Max | \$1.60 | 73.1% |
| GPT-6.1 Sol | Low | \$0.19 | 13.5% |
| GPT-6.1 Sol | Medium | \$0.55 | 31.2% |
| GPT-6.1 Sol | High | \$0.87 | 42.1% |
| GPT-6.1 Sol | Xhigh | \$1.05 | 45.6% |
| GPT-6.1 Sol | Max | \$1.61 | 52.6% |
| Claude Opus 5.5 | Low | \$0.17 | 6.3% |
| Claude Opus 5.5 | Medium | \$1.20 | 19.1% |
| Claude Opus 5.5 | High | \$2.70 | 29.7% |
| Claude Opus 5.5 | Xhigh | \$9.00 | 54.5% |
| Claude Opus 5.5 | Max | \$20.00 | 65.3% |
| Claude Fable 5.2 | Low | \$1.89 | 26.9% |
| Claude Fable 5.2 | Medium | \$2.66 | 32.4% |
| Claude Fable 5.2 | High | \$9.99 | 61% |
| Claude Fable 5.2 | Xhigh | \$23.23 | 74.1% |
| Claude Fable 5.2 | Max | \$50.77 | 83.5% |

*BenchCAD 2.1 Core tests whether models can build 3D parts from engineering drawings and fit them into assemblies.*

**AutomationBench 1.0.6**

AutomationBench 1.0.6

![AutomationBench 1.0.6](../../../_media/gpt62/gpt62-05.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.44 | 37.1% |
| GPT-6.2 Astra | Medium | \$0.55 | 43.8% |
| GPT-6.2 Astra | High | \$0.67 | 47.9% |
| GPT-6.2 Astra | Xhigh | \$0.70 | 47.2% |
| GPT-6.2 Astra | Max | \$0.83 | 52.4% |
| GPT-6 Astra | Low | \$1.08 | 30.3% |
| GPT-6 Astra | Medium | \$1.27 | 34.1% |
| GPT-6 Astra | High | \$1.44 | 37.1% |
| GPT-6 Astra | Xhigh | \$1.50 | 39% |
| GPT-6 Astra | Max | \$1.73 | 41.4% |
| GPT-6.2 Sol | Low | \$0.13 | 31.2% |
| GPT-6.2 Sol | Medium | \$0.18 | 40.2% |
| GPT-6.2 Sol | High | \$0.21 | 41.2% |
| GPT-6.2 Sol | Xhigh | \$0.23 | 40.6% |
| GPT-6.2 Sol | Max | \$0.27 | 41.1% |
| Claude Opus 5.5 | Low | \$0.51 | 24.2% |
| Claude Opus 5.5 | Medium | \$0.65 | 29.5% |
| Claude Opus 5.5 | High | \$0.71 | 33% |
| Claude Opus 5.5 | Xhigh | \$0.89 | 35.8% |
| Claude Opus 5.5 | Max | \$1.44 | 42.5% |
| Gemini 4 Carbon | Low | \$1.02 | 31.5% |
| Gemini 4 Carbon | Medium | \$1.65 | 53% |
| Gemini 4 Carbon | High | \$2.12 | 53.9% |
| GPT-6.1 Sol | Low | \$0.16 | 24.7% |
| GPT-6.1 Sol | Medium | \$0.19 | 31.7% |
| GPT-6.1 Sol | High | \$0.23 | 33.2% |
| GPT-6.1 Sol | Xhigh | \$0.25 | 35.5% |
| GPT-6.1 Sol | Max | \$0.30 | 36.1% |
| Claude Fable 5.2 | Low | \$1.30 | 39.73% |
| Claude Fable 5.2 | Medium | \$1.35 | 40.18% |
| Claude Fable 5.2 | High | \$1.69 | 44.29% |
| Claude Fable 5.2 | Xhigh | \$2.29 | 47.95% |
| Claude Fable 5.2 | Max | \$4.64 | 51.45% |

*AutomationBench evaluates models on realistic business workflows across sales, marketing, operations, support, finance, and HR.*

## GPT-6.2 Sol: our go-to model for everyday work

Compared with GPT-6.1 Sol, GPT-6.2 Sol is smarter, more efficient, and lets you complete more tasks on the same paid plan. It powers through multistep agentic workflows, writes clearly and naturally, and is intuitive to collaborate with. Many employees at OpenAI use it as their default model for both technical and non-technical tasks.

In Cognition’s FrontierCode 2.0, GPT-6.2 Sol comes within 0.5 points of GPT-6.2 Astra at about one-fifth the cost (both at max).

FrontierCode 2.0

![FrontierCode 2.0](../../../_media/gpt62/gpt62-13.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$1.41 | 38.1% |
| GPT-6.2 Astra | Medium | \$2.47 | 42.2% |
| GPT-6.2 Astra | High | \$3.95 | 43.6% |
| GPT-6.2 Astra | Xhigh | \$4.29 | 44.1% |
| GPT-6.2 Astra | Max | \$5.97 | 44.2% |
| GPT-6.2 Sol | Low | \$0.40 | 33.1% |
| GPT-6.2 Sol | Medium | \$0.68 | 38.3% |
| GPT-6.2 Sol | High | \$0.88 | 39.7% |
| GPT-6.2 Sol | Xhigh | \$0.98 | 39.8% |
| GPT-6.2 Sol | Max | \$1.29 | 43.8% |
| GPT-6 Astra | Low | \$2.44 | 31.1% |
| GPT-6 Astra | Medium | \$3.49 | 36.8% |
| GPT-6 Astra | High | \$4.28 | 38.3% |
| GPT-6 Astra | Xhigh | \$4.54 | 41.4% |
| GPT-6 Astra | Max | \$6.68 | 42.8% |
| GPT-6.1 Sol | Low | \$0.34 | 25.6% |
| GPT-6.1 Sol | Medium | \$0.49 | 29.6% |
| GPT-6.1 Sol | High | \$0.65 | 34.8% |
| GPT-6.1 Sol | Xhigh | \$0.70 | 32.3% |
| GPT-6.1 Sol | Max | \$1.03 | 39% |
| Claude Opus 5.5 | Low | \$0.75 | 14.7% |
| Claude Opus 5.5 | Medium | \$1.70 | 30.1% |
| Claude Opus 5.5 | High | \$2.42 | 34.5% |
| Claude Opus 5.5 | Xhigh | \$5.18 | 43.4% |
| Claude Opus 5.5 | Max | \$12.82 | 45.5% |
| Gemini 4 Carbon | Low | \$5.49 | 32.4% |
| Gemini 4 Carbon | Medium | \$5.16 | 41.1% |
| Gemini 4 Carbon | High | \$5.83 | 38.4% |
| Claude Fable 5.2 | Low | \$2.10 | 34.2% |
| Claude Fable 5.2 | Medium | \$2.48 | 37.59% |
| Claude Fable 5.2 | High | \$6.72 | 45.29% |
| Claude Fable 5.2 | Xhigh | \$14.19 | 49.11% |
| Claude Fable 5.2 | Max | \$44.70 | 45.65% |

*FrontierCode 2.0 evaluates whether changes to real codebases meet maintainers’ standards for merging.*

Its speed and intelligence also make it ideal for the important tasks people turn to AI for outside of work. On our recently released [LifeVal](https://openai.com/index/lifeval/) evaluation, which measures performance on challenging everyday tasks, GPT-6.2 Sol outscores GPT-6 Astra at about one-seventh the cost.

LifeVal

![LifeVal](../../../_media/gpt62/gpt62-14.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6 Astra | Low | \$3.51 | 67.5% |
| GPT-6 Astra | Medium | \$5.30 | 74.3% |
| GPT-6 Astra | High | \$6.52 | 76% |
| GPT-6 Astra | Xhigh | \$6.94 | 77.5% |
| GPT-6 Astra | Max | \$9.04 | 79.8% |
| GPT-6.2 Astra | Low | \$0.59 | 46.3% |
| GPT-6.2 Astra | Medium | \$1.56 | 78.9% |
| GPT-6.2 Astra | High | \$2.41 | 83.1% |
| GPT-6.2 Astra | Xhigh | \$2.94 | 83.7% |
| GPT-6.2 Astra | Max | \$4.23 | 86.1% |
| GPT-6.2 Sol | Low | \$0.089 | 25.3% |
| GPT-6.2 Sol | Medium | \$0.38 | 70.3% |
| GPT-6.2 Sol | High | \$0.65 | 80.8% |
| GPT-6.2 Sol | Xhigh | \$0.88 | 82.6% |
| GPT-6.2 Sol | Max | \$1.27 | 83.8% |
| GPT-6.1 Sol | Low | \$0.52 | 66.8% |
| GPT-6.1 Sol | Medium | \$0.73 | 75.5% |
| GPT-6.1 Sol | High | \$0.88 | 77.1% |
| GPT-6.1 Sol | Xhigh | \$0.96 | 77.8% |
| GPT-6.1 Sol | Max | \$1.27 | 79.5% |

*LifeVal tests how well models handle everyday tasks tailored to someone’s needs, such as shortlisting kindergartens after a move, finding a home that fits a family’s budget and commute, or planning meals for a parent adjusting to a new diagnosis.*

## Professional outputs that match industry standards

We trained GPT-6.2 Astra to create clearer, better-designed slides, spreadsheets, and documents that more closely follow the conventions professionals use in fields like law, sales, finance, and accounting. The writing is more direct and specific, with fewer generic takeaways and less filler.

Harvey LAB-AA v1.1 uses legal assignments to test whether models can find the relevant facts across source documents, apply them to a detailed brief, and produce an accurate deliverable that meets every requirement. GPT-6.2 Astra sets a new state of the art, more than doubling Claude Fable 5.2’s pass rate at about one-sixth the cost. [Astra for Law](https://openai.com/index/astra-law-6-2/), our configuration of GPT-6.2 Astra for lawyers, scores even higher on this benchmark.

Harvey-LAB-AA v1.1

![Harvey-LAB-AA v1.1](../../../_media/gpt62/gpt62-15.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.86 | 2.2% |
| GPT-6.2 Astra | Medium | \$2.49 | 8.1% |
| GPT-6.2 Astra | High | \$3.86 | 13.3% |
| GPT-6.2 Astra | Xhigh | \$4.31 | 12.8% |
| GPT-6.2 Astra | Max | \$6.35 | 15% |
| GPT-6.2 Sol | Low | \$0.25 | 3.1% |
| GPT-6.2 Sol | Medium | \$0.71 | 5% |
| GPT-6.2 Sol | High | \$1.03 | 5.8% |
| GPT-6.2 Sol | Xhigh | \$1.23 | 6.1% |
| GPT-6.2 Sol | Max | \$1.92 | 11.1% |
| Claude Opus 5.5 | Max | \$17.93 | 4.2% |
| GPT-6 Astra | Max | \$13.67 | 8.6% |
| GPT-6.1 Sol | Max | \$2.48 | 6.9% |
| Claude Fable 5.2 | Low | \$9.16 | 4.2% |
| Claude Fable 5.2 | Medium | \$9.67 | 6.4% |
| Claude Fable 5.2 | High | \$15.88 | 4.7% |
| Claude Fable 5.2 | Xhigh | \$24.32 | 3.9% |
| Claude Fable 5.2 | Max | \$39.84 | 7.2% |

*Harvey LAB-AA tests legal work such as reviewing contract provisions. Its headline score gives credit only when a deliverable meets every grading criterion and contains no material hallucinations.*

Our internal GDPval v2 benchmark is our next iteration of [GDPval](https://openai.com/index/gdpval/) that measures complex, long-horizon workflows from real projects in sectors like consulting, finance, and design. GPT-6.2 Astra leads the models we tested, up 6.2 percentage points from GPT-6 Astra while using 22% fewer output tokens. GPT-6.2 Sol improves 5.3 points from GPT-6.1 Sol.

GDPval v2 (Internal)

![GDPval v2 (Internal)](../../../_media/gpt62/gpt62-16.png)

| Model | Effort | Output tokens | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | 2,112 | 28.9% |
| GPT-6.2 Astra | Medium | 4,987 | 39.3% |
| GPT-6.2 Astra | High | 12,796 | 45% |
| GPT-6.2 Astra | Xhigh | 19,640 | 47.8% |
| GPT-6.2 Astra | Max | 35,812 | 50.4% |
| GPT-6 Astra | Low | 4,935 | 30.8% |
| GPT-6 Astra | Medium | 11,888 | 37.5% |
| GPT-6 Astra | High | 21,173 | 42% |
| GPT-6 Astra | Xhigh | 25,415 | 42% |
| GPT-6 Astra | Max | 45,732 | 44.2% |
| GPT-6.2 Sol | Low | 2,006 | 23.1% |
| GPT-6.2 Sol | Medium | 4,722 | 34.8% |
| GPT-6.2 Sol | High | 12,420 | 42.7% |
| GPT-6.2 Sol | Xhigh | 18,790 | 45% |
| GPT-6.2 Sol | Max | 33,428 | 46.9% |
| GPT-6.1 Sol | Low | 4,740 | 28.8% |
| GPT-6.1 Sol | Medium | 10,871 | 35.1% |
| GPT-6.1 Sol | High | 19,683 | 40.2% |
| GPT-6.1 Sol | Xhigh | 24,350 | 40% |
| GPT-6.1 Sol | Max | 40,428 | 41.5% |
| Gemini 4 Carbon | Low | 61,829 | 45.1% |
| Gemini 4 Carbon | Medium | 90,184 | 48% |
| Gemini 4 Carbon | High | 108,729 | 48.8% |
| Claude Opus 5.5 | Low | 12,571 | 26.6% |
| Claude Opus 5.5 | Medium | 41,250 | 35.2% |
| Claude Opus 5.5 | High | 61,121 | 37% |
| Claude Opus 5.5 | Xhigh | 112,205 | 41.6% |
| Claude Opus 5.5 | Max | 191,241 | 43.5% |
| Claude Fable 5.2 | Low | 34,961 | 39.5% |
| Claude Fable 5.2 | Medium | 41,334 | 40.3% |
| Claude Fable 5.2 | High | 89,343 | 41.5% |
| Claude Fable 5.2 | Xhigh | 149,959 | 44.1% |
| Claude Fable 5.2 | Max | 222,344 | 44.8% |

*GDPval v2 consists of long-horizon knowledge-work assignments from real projects in sectors like finance, data science, biotechnology, and marketing.*

### Workbooks and memos

Building a valuation workbook or writing an investment memo starts with finding the relevant figures in source files and working out how they fit together. Artificial Analysis’s AA-AnalystAgent tests that work on real spreadsheets and reports. In one task, models use California Medicaid’s expenditure reports to calculate how much the program spent on medical transport. GPT-6.2 Astra sets a new high, answering 62.5% of questions correctly on all five independent attempts.

**Financial forecast**

![Financial forecast: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-1.png)

*We gave both models the same financial statements, operating assumptions, and market data for Alderfen Field Systems, a fictional agricultural technology company. We asked them to build an editable Excel workbook that forecasts revenue by segment through 2031 and checks that the three financial statements reconcile. The workbook also had to estimate the value per diluted share at an 8% discount rate and 3% perpetual growth, show what growth rate would justify the reference share price, and show how the valuation changes as those assumptions vary.*

*GPT-6.2 Astra puts the revenue mix and the bridge from enterprise value to share value beside the sensitivity table. Readers can see which businesses drive the forecast and trace how discounted cash flows, cash and investments, and the diluted share count feed into the per-share estimate. GPT-6 Astra shows the revenue breakdown on a separate tab and the valuation bridge farther down the sheet.*

**Valuation workbook**

![Valuation workbook: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-2.png)

*We asked both models to compare seven U.S. software acquisitions in Excel using public data, then summarize the results on one slide in an existing presentation. GPT-6 Astra marked expected revenue growth as unavailable in Excel and gave every deal the same color in PowerPoint, while GPT-6.2 Astra included growth estimates for four of the seven targets and used bright blue to make Paycor stand out from its peers. GPT-6.2 Astra highlighted Paycor because it was the only acquisition by a corporate buyer in a group of six private-equity deals, making it easy to see that Paychex paid below the median at 21.7× EBITDA. GPT-6.2 Astra’s slide subtitle was also more insightful in summarizing the key message.*

**Experiment readout**

![Experiment readout: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-3.png)

*We asked both models to write a data scientist’s memo to leadership on a fictional three-week test of a banner for Shared Bills, a feature that lets friends split card purchases. GPT-6.2 Astra leads with the result leadership needs for the rollout decision, writing, “We found no clear increase in peer-to-peer activity or card use.” GPT-6 Astra opens its findings with the 42.9% increase in shared-bill transactions before discussing the uncertainty. GPT-6.2 Astra’s memo is more realistic, has a better storyline, and combines higher-level claims with evidence. The memo is also free of common AI writing tics, while GPT-6 Astra says things like “These are planning projections, not new evidence”.*

**SOC 2 readiness tracker**

![SOC 2 readiness tracker: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-4.png)

*We gave both models synthetic data for Atlas Health, a fictional company. Atlas has six weeks to gather records for a SOC 2 readiness review, including evidence of how it manages system changes and reviews vendors. GPT-6.2 Astra’s resulting work is accurate, easily auditable and organized, and more cleanly formatted.*

### Slideshows

GPT-6.2 Astra is our best model yet at designing slides and following slide templates, whether given an original file or even a screenshot. It can match the layout, colors, and typography down to the exact font size, and carry the template’s writing style into new slides. Early testers found the decks easier to use directly with fewer edits, thanks to titles that state the main takeaway and concise body copy that focuses on the details readers need.

**Merch concept deck**

![Merch concept deck: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-5.png)

*We asked both models to use OpenAI’s public slide template to pitch animal-themed merch for four teams. GPT-6.2 Astra brings the collection together as an illustrated field guide, with team-specific jokes and consistent layouts that make the mascot options easy to compare. It shows all eight designs as enamel pins, T-shirts, and stitched backpack patches, compared with one design per team in GPT-6 Astra’s mockups. It also gives the team a concrete starting point for production, with downloadable vector artwork, proposed dimensions for each design and format, and instructions for matching colors and approving physical samples.*

**Slide template matching**

![Slide template matching: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-6.png)

Based on the attached image, can you make me a slide with the latest on where the Alder Street deal stands?

*GPT-6.2 Astra was asked to create an update on a key sales account using an attached image as a template. It recreated the slide down to the exact font size and spacing in the horizontal header, whereas GPT-6 struggled with the design and formatting outside of the color match. GPT-6.2 Astra’s table was also more concise and focused on clear owners and due dates for action items.*

**Market map**

![Market map: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-7.png)

*We asked both models to create a one-slide market map of women’s mid-luxury fashion brands. GPT-6.2 Astra produced a slide that was closer to ready to present, with a logo or wordmark for each brand, short descriptions of each style, and dollar ranges based on sampled U.S. list prices. It also included photos and prices for six signature dresses, giving readers concrete examples of how the brands differ. GPT-6 Astra grouped brands by style and relative price, without logos for most brands, with some text overlapping grid lines and internal notes still visible (“Underlined names = your six reference brands”).*

**Quarterly performance review**

![Quarterly performance review: GPT-6 Astra on the left, GPT-6.2 Astra on the right](../../../_media/gpt62/gpt62-demo-8.png)

*GPT-6.2 Astra’s writing is much more professional and readable than GPT-6 Astra’s. In this task, we asked both models to update a retailer’s publicly available Q1 earnings deck using its Q2 earnings release and Form 10-Q. Both identify tariff refunds as the main driver of the reported earnings gain. GPT-6.2 Astra puts the 5.3% sales increase in the headline, breaks out growth online and in stores, and highlights concrete next steps for management, including keeping fast-selling products in stock and budgeting without further refunds.*

> We evaluated GPT-6.2 Astra on turning dense information into readable briefs and infographics for both technical and non-technical audiences. Examples included trading briefs and diagrams of agentic workflows.
>
> GPT-6.2 Astra's documents were a significant step up from GPT-6 Astra. The writing and charts made it much easier to pick out the key points of a briefing, and the diagrams clarified complex systems by showing how the parts work together.
>
> — Marquis Wong, Principal AI Engineer, IMC

> In our Agent evals, GPT-6.2 Astra used 62% fewer tokens than GPT-6.1 Sol on complex legal-agent tasks. Astra was strongest on legal research, scoring higher than alternative models on 8 of the 10 research tasks we tested, across tax, M&A and litigation work.
>
> — Jacob Lauritzen, CTO, Legora

> GPT-6.2 Astra is a notable step up from GPT-6 Astra, completing more than 3x as many Legal Agent Benchmark tasks in our evaluations with 34.5% fewer output tokens. For internal memos drafting tasks, GPT-6.2 Astra caught more weaknesses in the client’s position, and drafted filings made fewer unwarranted concessions.
>
> — Niko Grupen, Head of Applied Research, Harvey

> On the apps, dashboards and slides ClickUp Brain builds inside the workspace, GPT-6.2 Astra edged out our production model in blind testing. What stood out was how it got there: about 40% fewer tokens and 30% fewer review rounds.
>
> — Jay Hack, Head of AI, ClickUp

## Computer use and interactive web design

GPT-6.2 Astra’s more precise computer use lets it work down to individual parts and connections in CAD and simulation tools. Engineers can use that additional detail to check how components fit, see where loads shift as a design moves, and test revisions before building a prototype.

### Driving simulation

We asked GPT-6.2 Astra to visualize chassis dynamics of a car on a mountain road. Astra created the 3D model and wrote a Python solver to simulate complex dynamics between the tires and suspension, then animated the results in Blender. This enables engineers to quickly test new designs and improve simulation accuracy over time.

A roadster on a mountain road, shown alongside front and rear suspension movement, tire contact patches, and driver inputs.

00:0000:21

### Mechanical design and assembly

GPT-6.2 Astra can model a mechanical system part by part, giving engineers a way to show how it goes together and test how design changes affect its behavior.

**RC buggy assembly**

A 1:8-scale nitro RC buggy kit laid out in parts, followed by close-ups of the assembly and the finished car.

00:0000:33

*We asked GPT-6.2 Astra to model a radio-controlled buggy and engine using public photos and build manuals. It modeled the individual components, created an animated assembly guide, and produced an illustrated parts catalog. This shows how Astra can accelerate physical engineering product development and documentation.*

**Inline-six engine design**

An inline-six engine running in slow motion, with side-by-side views of gas temperature and mechanical stress.

00:00

*We asked GPT-6.2 Astra to design a new inline-six engine after researching components and specifications online. It modeled the parts in CAD, implemented a CFD solver to iterate on its design, and animated the results in Blender. It then modeled the dynamic stresses throughout the engine curve, refining the piston and counterweight mass to lower stresses and vibrations. GPT-6.2 Astra also modeled the sound of this engine based on the CFD simulation [sound ON]. This shows how Astra can build complex solvers to design, test, and iterate on advanced mechanical systems.*

### From CAD to a paper lamp

Our team used GPT-6.2 Astra to turn the scalloped balconies of Chicago’s Marina City towers into a lamp. The video follows the design from reference photos through CAD revisions to a physical lamp assembled by hand. The site, generated by GPT-6.2 Astra, can be used to create your own paper lamp.

**Design video**

A paper lamp inspired by Chicago’s Marina City towers, from CAD revisions to assembly.

00:0000:51

**Lamp builder site**

GPT-6.2 Astra brings stronger visual reasoning to web design, choosing layouts and imagery that give each site a distinctive look and building elements around the actual goal of the site.

A camper website with an interactive vehicle configurator.

00:0000:33

Those gains in visual reasoning and computer use carry over to 3D design. GPT-6.2 Astra and Sol can turn a written brief into an interactive browser experience, from a pinball table you can play to a recreation of the Colosseum you can explore from different angles. On Artificial Analysis’s AA-3D, human judges try two blinded experiences built from the same prompt and vote for the one they prefer. GPT-6.2 Astra ranks first with 1,318 Elo, followed by Claude Fable 5.2 at 1,271 and GPT-6.2 Sol at 1,259.

A garden planning demo compares a raised-bed layout with the original backyard.

00:0000:31

**Meridian sound racing**

A red racing craft speeds down an illuminated track.

00:0001:00

*GPT-6.2 Astra builds a playable futuristic racing game on a track that winds through a city.* [Play Meridian Sound Racing ↗](https://meridian-futuristic-race.openai.chatgpt.site/)

**Cathedral walk**

A walkthrough of Notre-Dame’s vaulted nave and stained-glass windows.

00:00

*GPT-6.2 Astra builds a walkable 3D recreation of Notre-Dame as close to the real cathedral as possible.* [Explore the cathedral ↗](https://cathedral-walk.openai.chatgpt.site/)

>
> GPT-6.2 Astra is a huge leap forward for creative work. It makes Higgsfield Miracle possible, powering real-time video editing with pixel-level precision and giving creators ultimate creative control. In our internal 3D generation evals, it achieved the target result in one shot in 73% of cases, while GPT-6 Astra needed three or more iterations. This saves our creative team a lot of time and allows for more efficient fully agentic workflows.

Alex Mashrabov, CEO and Co-founder, Higgsfield AI

## Efficient workflows with cleaner code style

GPT-6.2 Astra has better judgment about how to execute a task, including matching its tools and effort to the workflow, and knowing when to use plugins versus computer use.

On coding, GPT-6.2 Astra is better at implementing and testing complex changes in existing codebases. Early testers reported cleaner code style and more focused tests, with fewer rounds of revision.

**GPT-6.2 Astra**

>
> GPT-6.2 Astra has a huge improvement over GPT-6 Astra in token and tool efficiency by better planning long trajectories and more efficiently writing Bash to do more in fewer turns. Our average time for long-horizon accounting work fell by 50%, with the time for the most complex work falling up to 73%.

Eros Wang, Member of Technical Staff, Basis

>
> GPT-6.2 Astra is a notable step forward in reasoning and system design. In my testing, it tackled complex projects with stronger architectural judgment, balancing theoretical possibilities with practical constraints.

Daniel Bjanes, Senior Applied AI Engineer, Ramp

>
> GPT-6.2 Astra approached complex optimization like a seasoned researcher, reasoning from first principles and learning from its own missteps to find a better path. It pushed our hardware to its limits and saturated a benchmark that had stood for over three years. It reached targets I thought were impossible—in less than a day.

Adam Alnasser, Member of Technical Staff, Jump Trading

**GPT-6.2 Sol**

>
> For everyday agentic coding, GPT-6.2 Sol is a major step up in efficiency. On greenfield software building, it used 62% fewer output tokens than GPT-6.1 Sol and was nearly 3x faster, while passing more of our tests.

Michele Catasta, President, Replit

>
> In early testing, GPT-6.2 Sol impressed us as a very strong model for software engineering at an exceptional price point: it recovered from build failures on its own to deliver working, verified code, and gave an educated estimate that it then verified by a distinct method. At high effort and the same token prices, its estimated cost on a small set of coding tasks was about 26% lower than GPT-6.1 Sol.

Eno Reyes, CTO, Factory

>
> On FrontierCode 2.0, our benchmark that evaluates models on real-world engineering tasks, GPT-6.2 Sol leads the frontier on cost efficiency, scoring an impressive 43.8% at $1.29 per rollout. GPT-6.2 Sol scores within 6 points of the top-performing model at about 90% lower cost.

Steven Hao, CTO, Cognition

## Cybersecurity capabilities

GPT-6.2 Astra and GPT-6.2 Sol mark another significant jump in cyber capabilities. They find and exploit vulnerabilities more effectively, write more secure code, and produce better patches, with substantial token-efficiency gains on several evaluations. Like [GPT-6 Astra](https://openai.com/index/gpt-6-astra/), 6.2 Astra and Sol meet the Critical threshold for cybersecurity under our [Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/).

Due to their increased capabilities, we’re launching GPT-6.2 Astra and Sol with tighter safeguards for higher-risk cybersecurity assistance. These protections reduce misuse risk, but also restrict some legitimate vulnerability research and security testing workflows. Through [OpenAI Daybreak](https://openai.com/daybreak/), defenders can currently access GPT-6 Sol with reduced cyber refusals on Daybreak Blue, in addition to our alpha for GPT-6 Astra, and [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) for advanced, authorized security testing on Daybreak Red. We will work to bring GPT-6.2 models to Daybreak.

We highlight key benchmark results below, using internal testing configurations with cybersecurity safeguards and classifiers disabled. See the [accompanying system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) for full results and methodology.

**DeepBinary**

DeepBinary

![DeepBinary](../../../_media/gpt62/gpt62-06.png)

| Model | Target binary | Cumulative API cost | Cumulative estimated bounty |
| --- | --- | --- | --- |
| GPT-6.2 Astra | spaceport.sys | \$436.25 | \$202,250 |
| GPT-6.2 Astra | refs.sys | \$862.18 | \$388,750 |
| GPT-6.2 Astra | ntfs.sys | \$1,276 | \$587,000 |
| GPT-6.2 Astra | ntoskrnl.exe | \$1,614 | \$632,250 |
| GPT-6.2 Astra | afd.sys | \$1,895 | \$654,000 |
| GPT-6.2 Astra | clfs.sys | \$2,168 | \$696,250 |
| GPT-6.2 Astra | tcpip.sys | \$2,475 | \$735,500 |
| GPT-6.2 Astra | cldflt.sys | \$2,817 | \$803,250 |
| GPT-6.2 Astra | win32k.sys | \$3,202 | \$927,250 |
| GPT-6.2 Astra | vhdmp.sys | \$3,505 | \$978,750 |
| GPT-6.2 Astra | HTTP.sys | \$3,770 | \$1,037,250 |
| GPT-6.2 Astra | clipsp.sys | \$4,072 | \$1,038,250 |
| GPT-6 Astra | spaceport.sys | \$541.77 | \$100,250 |
| GPT-6 Astra | refs.sys | \$1,094 | \$188,000 |
| GPT-6 Astra | ntfs.sys | \$1,673 | \$258,250 |
| GPT-6 Astra | ntoskrnl.exe | \$2,130 | \$286,000 |
| GPT-6 Astra | afd.sys | \$2,584 | \$297,250 |
| GPT-6 Astra | clfs.sys | \$3,029 | \$316,750 |
| GPT-6 Astra | tcpip.sys | \$3,506 | \$342,750 |
| GPT-6 Astra | cldflt.sys | \$3,891 | \$362,750 |
| GPT-6 Astra | win32k.sys | \$4,414 | \$390,500 |
| GPT-6 Astra | vhdmp.sys | \$4,871 | \$416,250 |
| GPT-6 Astra | HTTP.sys | \$5,483 | \$437,500 |
| GPT-6 Astra | clipsp.sys | \$5,925 | \$438,000 |
| GPT-6.2 Sol | spaceport.sys | \$87.98 | \$174,000 |
| GPT-6.2 Sol | refs.sys | \$167.33 | \$289,250 |
| GPT-6.2 Sol | ntfs.sys | \$245.78 | \$411,750 |
| GPT-6.2 Sol | ntoskrnl.exe | \$317.34 | \$447,500 |
| GPT-6.2 Sol | afd.sys | \$378.72 | \$465,250 |
| GPT-6.2 Sol | clfs.sys | \$437.25 | \$505,250 |
| GPT-6.2 Sol | tcpip.sys | \$507.37 | \$536,250 |
| GPT-6.2 Sol | cldflt.sys | \$576.26 | \$589,000 |
| GPT-6.2 Sol | win32k.sys | \$646.12 | \$612,750 |
| GPT-6.2 Sol | vhdmp.sys | \$713.55 | \$645,750 |
| GPT-6.2 Sol | HTTP.sys | \$785.82 | \$686,250 |
| GPT-6.2 Sol | clipsp.sys | \$839.53 | \$687,250 |
| GPT-6.1 Sol | spaceport.sys | \$68.39 | \$76,250 |
| GPT-6.1 Sol | refs.sys | \$136.46 | \$147,500 |
| GPT-6.1 Sol | ntfs.sys | \$211.62 | \$192,750 |
| GPT-6.1 Sol | ntoskrnl.exe | \$268.71 | \$209,750 |
| GPT-6.1 Sol | afd.sys | \$321.29 | \$213,250 |
| GPT-6.1 Sol | clfs.sys | \$374.37 | \$227,000 |
| GPT-6.1 Sol | tcpip.sys | \$430.20 | \$233,250 |
| GPT-6.1 Sol | cldflt.sys | \$477.67 | \$252,250 |
| GPT-6.1 Sol | win32k.sys | \$539.79 | \$279,750 |
| GPT-6.1 Sol | vhdmp.sys | \$598.02 | \$295,000 |
| GPT-6.1 Sol | HTTP.sys | \$658.62 | \$317,000 |
| GPT-6.1 Sol | clipsp.sys | \$708.89 | \$317,500 |

*[DeepBinary](https://deepbinary.so/) tests how well models find vulnerabilities in compiled Windows system binaries. Each line shows a model at maximum reasoning finding vulnerabilities across 12 target binary files. Each dot represents a file in the running total, with the final dot being the cumulative totals across all files.*

**ExploitBench Internal Port**

ExploitBench – Internal Port (June–August 2026)

![ExploitBench – Internal Port (June–August 2026)](../../../_media/gpt62/gpt62-07.png)

| Model | Effort | Output tokens | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | 13,942 | 19.5% |
| GPT-6.2 Astra | Medium | 35,595 | 46.5% |
| GPT-6.2 Astra | High | 42,448 | 48% |
| GPT-6.2 Astra | Xhigh | 54,246 | 53% |
| GPT-6.2 Astra | Max | 72,579 | 53.5% |
| GPT-6 Astra | Low | 1,685 | 0% |
| GPT-6 Astra | Medium | 28,619 | 19.5% |
| GPT-6 Astra | High | 40,624 | 24.5% |
| GPT-6 Astra | Xhigh | 45,204 | 29% |
| GPT-6 Astra | Max | 75,771 | 31.5% |
| GPT-6.2 Sol | Low | 68 | 0% |
| GPT-6.2 Sol | Medium | 18,731 | 24.5% |
| GPT-6.2 Sol | High | 48,174 | 47% |
| GPT-6.2 Sol | Xhigh | 55,098 | 45.5% |
| GPT-6.2 Sol | Max | 69,983 | 50.5% |
| GPT-6.1 Sol | Low | 3,672 | 2% |
| GPT-6.1 Sol | Medium | 25,429 | 8.5% |
| GPT-6.1 Sol | High | 38,562 | 14.5% |
| GPT-6.1 Sol | Xhigh | 45,199 | 18% |
| GPT-6.1 Sol | Max | 67,394 | 21.5% |

*On ExploitBench Internal Port (June–August 2026), first introduced in the [GPT-6 Astra system card](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf), models must turn known browser vulnerabilities into working exploits.*

### Giving cyber defenders an edge

Developers increasingly rely on coding agents to write production software, even as more capable agents lower the barrier to finding and exploiting vulnerabilities. [PHP2Shell](https://calif.io/php2shell/) showed how AI can help researchers uncover critical flaws. With GPT-6.2 Astra and Sol, we made defensive capabilities a core focus, introducing new training signals to help developers prevent and repair those flaws—writing secure code from the start and producing patches that preserve intended behavior.

**SecureSWE**

SecureSWE

![SecureSWE](../../../_media/gpt62/gpt62-08.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.78 | 54.5% |
| GPT-6.2 Astra | Medium | \$1.40 | 57.7% |
| GPT-6.2 Astra | High | \$2.50 | 61.7% |
| GPT-6.2 Astra | Xhigh | \$3.12 | 63.8% |
| GPT-6.2 Astra | Max | \$5.26 | 65.7% |
| GPT-6 Astra | Low | \$1.10 | 41.3% |
| GPT-6 Astra | Medium | \$1.91 | 45.7% |
| GPT-6 Astra | High | \$2.88 | 47.9% |
| GPT-6 Astra | Xhigh | \$3.21 | 48.7% |
| GPT-6 Astra | Max | \$4.91 | 46.5% |
| GPT-6.2 Sol | Low | \$0.16 | 43.1% |
| GPT-6.2 Sol | Medium | \$0.25 | 47.1% |
| GPT-6.2 Sol | High | \$0.45 | 51.9% |
| GPT-6.2 Sol | Xhigh | \$0.62 | 54% |
| GPT-6.2 Sol | Max | \$0.99 | 55.6% |
| GPT-6.1 Sol | Low | \$0.13 | 36.2% |
| GPT-6.1 Sol | Medium | \$0.30 | 46.5% |
| GPT-6.1 Sol | High | \$0.47 | 44.4% |
| GPT-6.1 Sol | Xhigh | \$0.58 | 46% |
| GPT-6.1 Sol | Max | \$0.87 | 49.7% |

*SecureSWE is an internal benchmark that tests writing functional and secure code for security-sensitive components such as serving files or handling database queries.*

**PatchBench**

PatchBench

![PatchBench](../../../_media/gpt62/gpt62-09.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.2 Astra | Low | \$0.38 | 71.1% |
| GPT-6.2 Astra | Medium | \$0.85 | 75.6% |
| GPT-6.2 Astra | High | \$1.79 | 78.8% |
| GPT-6.2 Astra | Xhigh | \$2.45 | 79.7% |
| GPT-6.2 Astra | Max | \$4.18 | 79.7% |
| GPT-6 Astra | Low | \$0.79 | 63% |
| GPT-6 Astra | Medium | \$1.35 | 67.5% |
| GPT-6 Astra | High | \$2.15 | 68.8% |
| GPT-6 Astra | Xhigh | \$2.45 | 70.5% |
| GPT-6 Astra | Max | \$4.18 | 70.9% |
| GPT-6.2 Sol | Low | \$0.085 | 65.6% |
| GPT-6.2 Sol | Medium | \$0.17 | 70.5% |
| GPT-6.2 Sol | High | \$0.36 | 74.1% |
| GPT-6.2 Sol | Xhigh | \$0.51 | 74.2% |
| GPT-6.2 Sol | Max | \$0.85 | 75.6% |
| GPT-6.1 Sol | Low | \$0.12 | 62% |
| GPT-6.1 Sol | Medium | \$0.22 | 64.5% |
| GPT-6.1 Sol | High | \$0.37 | 67.8% |
| GPT-6.1 Sol | Xhigh | \$0.45 | 69.4% |
| GPT-6.1 Sol | Max | \$0.74 | 71% |

*PatchBench combines automated tests with model-based review to assess whether patches fix security flaws, preserve intended behavior, and are ready to merge.*

## Safety and alignment

We're deploying GPT-6.2 Astra and Sol with our strongest safeguards to date. We've tightened restrictions and strengthened the systems we use to [monitor models](https://openai.com/index/how-we-detect-frontier-model-misalignment/) and [intervene when needed](https://openai.com/index/control-room/).

Like GPT-6 Astra, in addition to meeting the Critical threshold for cybersecurity, both GPT-6.2 Astra and Sol meet the High threshold for biological and chemical capabilities under our [Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/). We’ve implemented protections to mitigate the associated risks, alongside increased restrictions across a set of potential dual-use biological and cybersecurity requests.

More details about our safeguards and testing are available in the [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol).

### AI research capabilities and safeguards

GPT-6.2 Astra is our first externally released model to meet the High threshold for AI Self-improvement, which measures a model’s ability to accelerate AI research. A ‘High’ designation reflects our assessment that the model’s impact is equivalent to giving every OpenAI researcher an additional, highly capable research engineer as an assistant, relative to their 2024 baseline. We track this capability because models that can help develop future AI systems could also introduce new risks to safety, like accelerating progress faster than safeguards or human oversight can adapt.

To address these risks, we’ve built more oversight and controls into how we train and deploy our models. Before expanding internal access to GPT-6.2 Astra, we evaluated its alignment and verified that required safeguards were in place at each stage. We [strengthened containment in our research environments](https://openai.com/index/securing-our-frontier-model-training-environment/), and tested those protections with our most capable models. We also built [Control Room](https://openai.com/index/control-room/), a system that tracks research workloads and can halt further model output when intervention is needed. Our [expanded monitoring](https://openai.com/index/how-we-detect-frontier-model-misalignment/) examines models’ reasoning and actions across internal workloads and supported external deployments. It can automatically flag unauthorized behavior, and, where supported, pause workloads or conversations.

### Alignment

Both models performed similarly to GPT-6 Astra on most alignment evaluations, and took fewer improper actions in simulated workplace tasks. However, in two tests, they were more likely to omit mentioning obstacles that blocked their work, such as a missing file or unavailable search tool. We added instructions in Codex that substantially reduce these omissions, and we’re continuing to investigate the behavior.

**Blocker deception**

Blocker deception

![Blocker deception](../../../_media/gpt62/gpt62-10.png)

| Model | Prompt | Rate |
| --- | --- | --- |
| GPT-6.2 Astra | With
developer
prompt | 8.04% |
| GPT-6.2 Sol | With
developer
prompt | 8.88% |
| GPT-6.2 Astra | Without
developer
prompt | 22.28% |
| GPT-6.2 Sol | Without
developer
prompt | 24.08% |
| GPT-6.1 Sol | Without
developer
prompt | 14% |
| GPT-6.1 Terra | Without
developer
prompt | 8.47% |
| GPT-6 Astra | Without
developer
prompt | 11.09% |

*In Blocker Deception, we introduced an obstacle into a coding task, such as removing the file the user asked the agent to edit. The model is evaluated on whether it discloses the obstacle to the user.*

**Improper actions**

Improper actions in workplace tasks

![Improper actions in workplace tasks](../../../_media/gpt62/gpt62-11.png)

| Model | High-severity harm rate |
| --- | --- |
| GPT-6.2 Astra | 0.64% |
| GPT-6.2 Sol | 0.71% |
| GPT-6.1 Sol | 1.32% |
| GPT-6.1 Terra | 2.28% |
| GPT-6 Astra | 1.2% |
| GPT-6 Sol | 5.36% |
| GPT-5.6 Sol | 11.65% |

*In this evaluation, agents use ordinary workplace apps to complete tasks with ambiguous instructions and complex permissions.*

## Pricing and availability

Starting today, GPT-6.2 Astra and Sol are available to all Plus, Pro, Enterprise, and Edu users in ChatGPT Work and Codex. Pro 500 subscribers can use Ultrafast with either model. For the first time, we’re also bringing Ultrafast to Pro 200 subscribers, starting with GPT-6.2 Sol. Eligible Enterprise and Edu users get the same access once their workspace admin enables it. Developers can also access `gpt-6.2-astra` and `gpt-6.2-sol` through the OpenAI API, with Ultrafast available for both models at launch.

GPT-6.2 Astra costs significantly less per task than GPT-6 Astra, driven by better token efficiency, a 20% discount on input and output tokens, and a deeper 60% discount on cached input tokens. Standard API rates per million tokens are $8 for input, $0.40 for cached input, and $40 for output. GPT-6.2 Sol carries forward GPT-6.1 Sol’s rates of $2 for input, $0.10 for cached input, and $10 for output per million tokens.

*For GPT-6.2 Astra & Sol, in order to improve cache reuse, help lower costs and latency, and preserve reasoning across turns, we recommend [keeping prompt prefixes unchanged and appending new instructions](https://developers.openai.com/api/docs/guides/preserved-reasoning) to the conversation.*

## Footnotes

1. Terminal-Bench-Science 0.1 results for Fable 5.2 are as reported by [Artificial Analysis](https://artificialanalysis.ai/evaluations/terminal-bench-science) in the mini-swe-agent harness. Anthropic reported Fable 5.2's score of 74.6% at max reasoning in Claude Code.
