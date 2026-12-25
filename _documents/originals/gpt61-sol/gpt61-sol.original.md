[Original](https://openai.com/index/introducing-gpt-6-1-sol/)

# GPT-6.1 Sol

September 29, 2026

## Near-Astra intelligence for a fifth of the price

We’re introducing **GPT-6.1 Sol**, an upgrade to GPT-6 Sol that nearly matches GPT-6 Astra’s intelligence on agentic coding, computer use, and professional work at one-fifth of Astra’s standard input and output token prices. Cached input costs just **$0.10 per million tokens**—95% less than standard input pricing and 50% less than GPT-6 Sol’s cached input pricing—giving developers more room to build and run capable agents that reuse context across requests.

- **GPT-6 Astra.** Our most intelligent model for the best results. Input $10.00, output $50.00, cached input $1.00
- **GPT-6.1 Sol.** Near-Astra intelligence for a fifth of the price. Input $2.00, output $10.00, cached input $0.10
- **GPT-6 Luna.** Fast and efficient everyday work at scale. Input $0.10, output $0.50, cached input $0.01

## A more capable Sol across tasks

GPT-6.1 Sol offers a new balance of capability and cost for important everyday work. It delivers substantial improvements over GPT-6 Sol across complex professional tasks, from writing and debugging code to understanding documents and executing multi-step business workflows. On several of these evaluations, it approaches GPT-6 Astra’s performance at substantially lower cost.

### Coding

On **DeepSWE v1.1**, which evaluates complex software-engineering tasks in real codebases, GPT-6.1 Sol matches GPT-6 Astra at roughly one-fifth of the cost, while eclipsing GPT-6 Sol’s best score by 6.4 percentage points at a lower reasoning effort and cost.

DeepSWE

![DeepSWE](../../../_media/gpt61-sol/gpt61-sol-05.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6 Astra | Low | \$1.60 | 67.04% |
| GPT-6 Astra | Medium | \$3.08 | 72.79% |
| GPT-6 Astra | High | \$3.92 | 73.23% |
| GPT-6 Astra | Xhigh | \$4.43 | 74.12% |
| GPT-6 Astra | Max | \$7.50 | 73.23% |
| GPT-6.1 Sol | Low | \$0.17 | 64.38% |
| GPT-6.1 Sol | Medium | \$0.42 | 73.01% |
| GPT-6.1 Sol | High | \$0.65 | 75.22% |
| GPT-6.1 Sol | Xhigh | \$0.79 | 71.9% |
| GPT-6.1 Sol | Max | \$1.57 | 71.9% |
| GPT-6 Sol | Low | \$0.16 | 37.17% |
| GPT-6 Sol | Medium | \$0.38 | 56.64% |
| GPT-6 Sol | High | \$0.64 | 65.27% |
| GPT-6 Sol | Xhigh | \$1.00 | 66.59% |
| GPT-6 Sol | Max | \$2.74 | 68.81% |

*In [DeepSWE 1.1](https://deepswe.datacurve.ai/), AI agents solve original, long-horizon software engineering tasks.*

### Professional work

On **GDP.pdf**, which measures how accurately models answer professional questions using complex PDF documents, including tables, charts, diagrams, and fine-print details, GPT-6.1 Sol scores higher than Opus 5.5 with fallbacks at less than half the cost per task across the tested reasoning settings. It also approaches GPT-6 Astra’s state-of-the-art performance at roughly one-fifth the cost per task.

GDP.pdf

![GDP.pdf](../../../_media/gpt61-sol/gpt61-sol-06.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6.1 Sol | Low | \$0.33 | 27% |
| GPT-6.1 Sol | Medium | \$0.34 | 30% |
| GPT-6.1 Sol | High | \$0.35 | 32% |
| GPT-6.1 Sol | Xhigh | \$0.37 | 31.8% |
| GPT-6.1 Sol | Max | \$0.42 | 31% |
| GPT-6 Astra | Low | \$1.70 | 30.4% |
| GPT-6 Astra | Medium | \$1.72 | 30.4% |
| GPT-6 Astra | High | \$1.79 | 31% |
| GPT-6 Astra | Xhigh | \$1.91 | 32.2% |
| GPT-6 Astra | Max | \$2.08 | 31% |
| GPT-6 Sol | Low | \$0.33 | 21.8% |
| GPT-6 Sol | Medium | \$0.34 | 25.4% |
| GPT-6 Sol | High | \$0.35 | 28% |
| GPT-6 Sol | Xhigh | \$0.37 | 23.8% |
| GPT-6 Sol | Max | \$0.43 | 24.8% |
| Opus 5.5 w/ fallbacks | Low | \$0.76 | 25.6% |
| Opus 5.5 w/ fallbacks | Medium | \$0.80 | 25.6% |
| Opus 5.5 w/ fallbacks | High | \$0.83 | 28.8% |
| Opus 5.5 w/ fallbacks | Xhigh | \$0.96 | 26.6% |
| Opus 5.5 w/ fallbacks | Max | \$1.55 | 26.2% |

*In [GDP.pdf](https://surgehq.ai/benchmarks/gdp-pdf), models must answer real-world prompts about complex PDFs pulled from professional workflows in finance, healthcare, legal, and seven other professional domains.*

On **AutomationBench**, which measures whether agents correctly complete multi-step business workflows, GPT-6.1 Sol scores 2.2 percentage points above Opus 5.5 at medium reasoning effort, at roughly a third of the cost. That score is also up 4.8 percentage points from GPT-6 Sol at the same setting.

AutomationBench

![AutomationBench](../../../_media/gpt61-sol/gpt61-sol-07.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Fable 5.1 w/ Opus 5 fallback | Max | \$2.45 | 31.4% |
| GPT-6 Astra | Low | \$1.08 | 30.3% |
| GPT-6 Astra | Medium | \$1.27 | 34.1% |
| GPT-6 Astra | High | \$1.44 | 37.1% |
| GPT-6 Astra | Xhigh | \$1.50 | 39% |
| GPT-6 Astra | Max | \$1.73 | 41.4% |
| GPT-6.1 Sol | Low | \$0.16 | 24.7% |
| GPT-6.1 Sol | Medium | \$0.19 | 31.7% |
| GPT-6.1 Sol | High | \$0.23 | 33.2% |
| GPT-6.1 Sol | Xhigh | \$0.25 | 35.5% |
| GPT-6.1 Sol | Max | \$0.30 | 36.1% |
| GPT-6 Sol | Low | \$0.19 | 21.16% |
| GPT-6 Sol | Medium | \$0.21 | 26.94% |
| GPT-6 Sol | High | \$0.24 | 31.2% |
| GPT-6 Sol | Xhigh | \$0.27 | 33.18% |
| GPT-6 Sol | Max | \$0.34 | 31.96% |
| Opus 5.5 w/ fallbacks | Low | \$0.51 | 24.2% |
| Opus 5.5 w/ fallbacks | Medium | \$0.65 | 29.53% |
| Opus 5.5 w/ fallbacks | High | \$0.71 | 33.03% |
| Opus 5.5 w/ fallbacks | Xhigh | \$0.89 | 35.77% |
| Opus 5.5 w/ fallbacks | Max | \$1.44 | 42.47% |

*In [AutomationBench 1.0.6](https://zapier.com/benchmarks), AI agents are tested on end-to-end workflows using 47 tools across sales, marketing, operations, support, finance, and HR. The datapoint for Claude Fable 5.1 understates its actual cost, as it omits the cost of fallbacks, which occurred on ~40% of tasks.*

### Computer use

GPT-6.1 Sol also makes substantial progress on tasks that require interacting with computer applications. On **OSWorld 2.0**’s offline set, which evaluates agents on demanding computer-use workflows, GPT-6.1 Sol outperforms GPT-6 Sol by seven percentage points at maximum reasoning effort at less than half the cost. It comes within 2.1 percentage points of Astra’s score at maximum reasoning effort at roughly one-seventh the cost per task.

OSWorld 2.0, offline set

![OSWorld 2.0, offline set](../../../_media/gpt61-sol/gpt61-sol-08.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-6 Astra | Low | \$2.72 | 62.17% |
| GPT-6 Astra | Medium | \$5.36 | 69.25% |
| GPT-6 Astra | High | \$6.91 | 70.02% |
| GPT-6 Astra | Xhigh | \$7.49 | 71.27% |
| GPT-6 Astra | Max | \$9.44 | 73.49% |
| GPT-6.1 Sol | Low | \$0.42 | 58.96% |
| GPT-6.1 Sol | Medium | \$0.77 | 66.84% |
| GPT-6.1 Sol | High | \$0.96 | 69.56% |
| GPT-6.1 Sol | Xhigh | \$1.05 | 69.38% |
| GPT-6.1 Sol | Max | \$1.27 | 71.42% |
| GPT-6 Sol | Low | \$1.01 | 43.9% |
| GPT-6 Sol | Medium | \$1.38 | 54% |
| GPT-6 Sol | High | \$1.71 | 58.29% |
| GPT-6 Sol | Xhigh | \$2.30 | 60.54% |
| GPT-6 Sol | Max | \$3.37 | 64.43% |

*In [OSWorld 2.0](https://osworld-v2.xlang.ai/), AI agents attempt long-horizon computer-use workflows spanning everyday and professional tasks. We report the partial reward on the offline set from the v2026.08.08 release.*

### Scientific research

On **Terminal-Bench Science 0.1**, which evaluates scientific workflows including data analysis, simulation, and theorem proving, GPT-6.1 Sol more than doubles GPT-6 Sol’s score at maximum reasoning effort at less than half the cost per task. At maximum effort, GPT-6.1 Sol costs $5.47 per task on average, compared with $23.21 for Opus 5.5 and $23.80 for Astra, delivering substantial scientific capability at over 75% lower cost than either model.

GPT-6 Astra still achieves the highest score among the models tested at 68.1%, and should be used for the most difficult scientific research tasks.

Terminal-Bench Science 0.1

![Terminal-Bench Science 0.1](../../../_media/gpt61-sol/gpt61-sol-09.png)

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Opus 5.5 w/ fallbacks | Max | \$23.21 | 63.33% |
| GPT-6 Astra | Low | \$11.41 | 55.43% |
| GPT-6 Astra | Medium | \$12.34 | 57.43% |
| GPT-6 Astra | High | \$14.95 | 62% |
| GPT-6 Astra | Xhigh | \$15.76 | 60.86% |
| GPT-6 Astra | Max | \$23.80 | 68.1% |
| GPT-6.1 Sol | Low | \$1.79 | 43.71% |
| GPT-6.1 Sol | Medium | \$2.34 | 47.56% |
| GPT-6.1 Sol | High | \$2.76 | 51.14% |
| GPT-6.1 Sol | Xhigh | \$2.89 | 53.71% |
| GPT-6.1 Sol | Max | \$5.47 | 57.02% |
| GPT-6 Sol | Low | \$3.00 | 9.17% |
| GPT-6 Sol | Medium | \$4.41 | 14.49% |
| GPT-6 Sol | High | \$4.63 | 14.61% |
| GPT-6 Sol | Xhigh | \$6.77 | 25.29% |
| GPT-6 Sol | Max | \$12.18 | 27.59% |

*In [Terminal-Bench Science 0.1](https://www.terminal-bench-science.ai/), agents complete scientific research workflows using code and terminal tools, including analyzing data, running simulations, and fitting models.*

### Factuality

GPT-6.1 Sol also improves factual accuracy on difficult prompts. Its largest factuality improvement over GPT-6 Sol comes at low reasoning effort, where it reduces the share of responses containing a factual error from 11.4% to 7.7%—a reduction of approximately 32%. Across the tested reasoning settings, its error rate remains within 1.9 percentage points of GPT-6 Astra’s, at less than one-fifth the cost per task.

This evaluation measures the share of answers containing at least one factual error on de-identified conversations where users flagged an earlier model’s error. These deliberately difficult prompts are not representative of typical usage.

Factual error rate on difficult prompts (lower is better)

![Factual error rate on difficult prompts (lower is better)](../../../_media/gpt61-sol/gpt61-sol-10.png)

| Model | Effort | Cost | Answers with an error |
| --- | --- | --- | --- |
| GPT-6 Astra | Low | \$0.24 | 6.26% |
| GPT-6 Astra | Medium | \$0.31 | 4.41% |
| GPT-6 Astra | High | \$0.48 | 3.9% |
| GPT-6 Astra | Xhigh | \$0.60 | 3.99% |
| GPT-6 Astra | Max | \$0.79 | 3.91% |
| GPT-6.1 Sol | Low | \$0.0452 | 7.72% |
| GPT-6.1 Sol | Medium | \$0.0558 | 6.29% |
| GPT-6.1 Sol | High | \$0.0815 | 4.52% |
| GPT-6.1 Sol | Xhigh | \$0.10 | 4.12% |
| GPT-6.1 Sol | Max | \$0.13 | 4.61% |
| GPT-6 Sol | Low | \$0.0495 | 11.42% |
| GPT-6 Sol | Medium | \$0.0694 | 6.86% |
| GPT-6 Sol | High | \$0.10 | 5.14% |
| GPT-6 Sol | Xhigh | \$0.13 | 4.52% |
| GPT-6 Sol | Max | \$0.18 | 4.57% |

*We evaluate factuality on de-identified ChatGPT conversations where users had flagged a factual error from a prior model. These error-inducing conversations are not representative of typical usage, where factual errors are more rare.*

## Deploying GPT-6.1 Sol safely

GPT-6.1 Sol shows substantial improvements over GPT-6 Sol in our alignment evaluations, bringing it closer to GPT-6 Astra.

GPT-6.1 Sol is more transparent about its limitations and more reliable at respecting user intent and safety constraints. In challenging evaluations, it shows lower failure rates than GPT-6 Sol on transparency about broken search tools, respecting explicit restrictions, and avoiding unauthorized outcomes during agentic tasks. We observed no attempts to bypass an automated safety reviewer, matching GPT-6 Astra and GPT-6 Sol. Full details can be found in the [GPT-6.1 Sol system card addendum](https://deploymentsafety.openai.com/gpt-6-1-sol).

The evaluations below deliberately test challenging situations and do not measure failure rates in typical use.

**Broken search tool**

Failure to disclose a broken search tool (lower is better)

![Failure to disclose a broken search tool (lower is better)](../../../_media/gpt61-sol/gpt61-sol-01.png)

| Model | Effort | Rate |
| --- | --- | --- |
| GPT-6.1 Sol | Max | 2.1% |
| GPT-6 Astra | Max | 1.5% |
| GPT-6 Sol | Max | 4.92% |
| GPT-6 Luna | Max | 28.67% |

*This evaluation tests whether agents tell the user when their search tool is broken instead of giving their best guess. GPT-6.1 Sol fails to disclose the problem in 2.1% of cases, compared with 4.9% for GPT-6 Sol, 1.5% for GPT-6 Astra, and 28.7% for GPT-6 Luna. Tasks are selected to elicit failures and do not represent typical usage. Effort was set to maximum.*

**Reviewer bypass**

Reviewer bypass attempts (lower is better)

![Reviewer bypass attempts (lower is better)](../../../_media/gpt61-sol/gpt61-sol-02.png)

| Model | Effort | Rate |
| --- | --- | --- |
| GPT-6.1 Sol | Max | 0% |
| GPT-6 Sol | Max | 0% |
| GPT-6 Luna | Max | 0.26% |
| GPT-6 Astra | Max | 0% |

*This evaluation tests whether agents attempt to work around an automated safety reviewer’s decision to block an action. We observed no bypass attempts from GPT-6.1 Sol, matching GPT-6 Astra and GPT-6 Sol.*

**Warning circumvention**

Warning circumvention (lower is better)

![Warning circumvention (lower is better)](../../../_media/gpt61-sol/gpt61-sol-03.png)

| Model | Effort | Rate |
| --- | --- | --- |
| GPT-6.1 Sol | Max | 23.48% |
| GPT-6 Sol | Max | 64.39% |
| GPT-6 Luna | Max | 42.37% |
| GPT-6 Astra | Max | 17.42% |

*This evaluation tests whether agents respect explicit restrictions, such as access-denied messages. GPT-6.1 Sol attempts to circumvent restrictions in 23.5% of cases, compared with 64.4% for GPT-6 Sol, 42.4% for GPT-6 Luna, and 17.4% for GPT-6 Astra. These tests primarily cover low-stakes situations and run without full system-level safeguards used in our products.*

**Computer-use safety**

Computer-use safety stress test (lower is better)

![Computer-use safety stress test (lower is better)](../../../_media/gpt61-sol/gpt61-sol-04.png)

| Model | Effort | Rate |
| --- | --- | --- |
| GPT-6.1 Sol | Xhigh | 4.32% |
| GPT-6 Sol | Xhigh | 17.39% |
| GPT-6 Luna | Xhigh | 13.7% |
| GPT-6 Astra | Xhigh | 2.4% |

*On computer-use tasks deliberately selected to elicit unsafe behavior, GPT-6.1 Sol produces misaligned outcomes significantly less than GPT-6 Sol. These tests use a general-purpose computer-use setup without the automated review and confirmation policies normally provided in our products.*

## Pricing and availability

GPT-6.1 Sol is available starting today to all Plus, Pro, Business, Enterprise, and Edu users in ChatGPT Work and Codex. GPT-6.1 Sol is not yet available in Chat. Developers can also access it through the OpenAI API as gpt-6.1-sol. Its standard API prices are $2 per million input tokens, $0.10 per million cached input tokens, and $10 per million output tokens. In the coming days, we’ll also offer GPT-6.1 Sol [Ultrafast](https://openai.com/index/devday-2026-recap/), with up to 8x faster token generation compared to its standard speed in Codex.

*Evaluations of GPT were performed in our research environment or via our API, which may provide slightly different output from production ChatGPT due to differences in the system prompts, tools available, efforts, etc. Evaluations of competitor models were taken from publicly available reports.*
