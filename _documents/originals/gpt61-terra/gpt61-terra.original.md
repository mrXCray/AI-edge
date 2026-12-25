[Original](https://openai.com/index/introducing-gpt-6-1-terra/)

# GPT-6.1 Terra

October 26, 2026

## Delivering fast and capable computer use at scale

We’re introducing **GPT-6.1 Terra**, a fast, efficient model that combines detailed visual reasoning and precise computer use alongside clearer, more natural writing. A significant step up from GPT-5.6 Terra, it excels at the communication and computer-based tasks that fill the workday, from drafting proposals and interpreting technical drawings to filling out forms and editing videos.

Terra continues to advance the cost-intelligence frontier across our model families, providing a new balance of speed, capability, and cost. Its standard API prices are 50% lower than those of GPT-5.6 Terra and GPT-6.1 Sol, making it practical for developers to automate high-volume work, like reading incoming invoices and entering their details into accounting software. In ChatGPT Work and Codex, your plan goes further with GPT-6.1 Terra—the same usage allowance covers more tasks than with GPT-5.6 Terra and substantially more than with GPT-6.1 Sol or GPT-6 Astra.

## From visual understanding to action

We measured GPT-6.1 Terra’s computer-use capabilities on **Agents’ Last Exam,** a benchmark of professional tasks that includes turning architectural drawings into a 3D model and reviewing an animated film shot by shot to create a time-coded log for a restoration team. At medium reasoning effort, GPT-6.1 Terra scores 15 percentage points higher than GPT-5.6 Terra at about one-third the cost. It even performs on par with GPT-6 Astra at only one-tenth its price per token. At max effort, Terra is over three times as token efficient as Claude Opus 5.5, and one-fourth its price per token, resulting in a ~9x lower cost per task. Terra is also much quicker, completing tasks **over three times faster** than both GPT-6 Astra and GPT-6.1 Sol.

![Agents’ Last Exam v1](../../../_media/gpt61-terra/gpt61-terra-01.png)

*Archive note: the chart is redrawn from the data embedded in the page; the colours are ours.*

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Claude Opus 5.5 | Max | \$8.82 | 63.2% |
| GPT-5.6 Terra | Low | \$0.59 | 40.2% |
| GPT-5.6 Terra | Medium | \$0.84 | 42.6% |
| GPT-5.6 Terra | High | \$1.72 | 46.6% |
| GPT-5.6 Terra | Xhigh | \$2.50 | 48.5% |
| GPT-5.6 Terra | Max | \$3.58 | 50.7% |
| GPT-6 Astra | Low | \$3.55 | 53.4% |
| GPT-6 Astra | Medium | \$4.82 | 57.6% |
| GPT-6 Astra | High | \$5.15 | 57.8% |
| GPT-6 Astra | Xhigh | \$5.91 | 58.3% |
| GPT-6 Astra | Max | \$7.24 | 59.3% |
| GPT-6 Luna | Low | \$0.022 | 36.3% |
| GPT-6 Luna | Medium | \$0.093 | 46.8% |
| GPT-6 Luna | High | \$0.087 | 43.6% |
| GPT-6 Luna | Xhigh | \$0.093 | 47.9% |
| GPT-6 Luna | Max | \$0.14 | 50.9% |
| GPT-6.1 Sol | Low | \$0.70 | 52.4% |
| GPT-6.1 Sol | Medium | \$1.31 | 53.8% |
| GPT-6.1 Sol | High | \$1.45 | 55.3% |
| GPT-6.1 Sol | Xhigh | \$1.45 | 56.5% |
| GPT-6.1 Sol | Max | \$2.00 | 58.6% |
| GPT-6.1 Terra | Low | \$0.16 | 55.9% |
| GPT-6.1 Terra | Medium | \$0.29 | 57.6% |
| GPT-6.1 Terra | High | \$0.39 | 57.2% |
| GPT-6.1 Terra | Xhigh | \$0.66 | 58.5% |
| GPT-6.1 Terra | Max | \$1.01 | 60% |

On **MMMU-Pro**, a benchmark of visual reasoning, GPT-6.1 Terra outperforms GPT-5.6 Terra at every reasoning setting. It even nearly matches the scores of our most capable frontier model, GPT-6 Astra, and GPT-6.1 Sol at much lower cost.

![MMMU-Pro (Vision)](../../../_media/gpt61-terra/gpt61-terra-02.png)

*Archive note: the chart is redrawn from the data embedded in the page; the colours are ours.*

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| GPT-5.6 Terra | Low | \$0.011 | 74.9% |
| GPT-5.6 Terra | Medium | \$0.012 | 76.4% |
| GPT-5.6 Terra | High | \$0.014 | 77.5% |
| GPT-5.6 Terra | Xhigh | \$0.02 | 78.7% |
| GPT-5.6 Terra | Max | \$0.079 | 81.7% |
| GPT-6 Astra | Low | \$0.038 | 85.3% |
| GPT-6 Astra | Medium | \$0.039 | 85.3% |
| GPT-6 Astra | High | \$0.044 | 86.4% |
| GPT-6 Astra | Xhigh | \$0.051 | 86.5% |
| GPT-6 Astra | Max | \$0.065 | 86.7% |
| GPT-6 Luna | Low | \$0.0005 | 73.5% |
| GPT-6 Luna | Medium | \$0.0006 | 75.1% |
| GPT-6 Luna | High | \$0.0007 | 76.5% |
| GPT-6 Luna | Xhigh | \$0.0009 | 77.9% |
| GPT-6 Luna | Max | \$0.0021 | 79.9% |
| GPT-6.1 Sol | Low | \$0.0076 | 84% |
| GPT-6.1 Sol | Medium | \$0.0079 | 84.7% |
| GPT-6.1 Sol | High | \$0.0088 | 85.8% |
| GPT-6.1 Sol | Xhigh | \$0.01 | 85.8% |
| GPT-6.1 Sol | Max | \$0.013 | 86.3% |
| GPT-6.1 Terra | Low | \$0.0038 | 83.7% |
| GPT-6.1 Terra | Medium | \$0.0041 | 84.6% |
| GPT-6.1 Terra | High | \$0.0045 | 85% |
| GPT-6.1 Terra | Xhigh | \$0.0055 | 85.4% |
| GPT-6.1 Terra | Max | \$0.012 | 85.5% |

**OSWorld 2.1** tests how well AI agents use desktop apps to complete multistep tasks, such as building a 3D model from a technical drawing. At medium reasoning effort, GPT-6.1 Terra surpasses GPT-5.6 Terra’s best score at a fraction of the cost per task.

![OSWorld 2.1, offline set](../../../_media/gpt61-terra/gpt61-terra-03.png)

*Archive note: the chart is redrawn from the data embedded in the page; the colours are ours.*

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Claude Sonnet 5.5 | Low | \$0.68 | 57.8% |
| Claude Sonnet 5.5 | Medium | \$0.93 | 65.9% |
| Claude Sonnet 5.5 | High | \$1.39 | 73.3% |
| Claude Sonnet 5.5 | Xhigh | \$2.22 | 81% |
| Claude Sonnet 5.5 | Max | \$5.74 | 83.9% |
| GPT-5.6 Terra | Low | \$0.44 | 24.1% |
| GPT-5.6 Terra | Medium | \$0.59 | 27.4% |
| GPT-5.6 Terra | High | \$1.19 | 37.7% |
| GPT-5.6 Terra | Xhigh | \$2.25 | 48.4% |
| GPT-5.6 Terra | Max | \$4.76 | 57.1% |
| GPT-6 Astra | Low | \$2.32 | 63.3% |
| GPT-6 Astra | Medium | \$4.37 | 75.4% |
| GPT-6 Astra | High | \$5.76 | 78.3% |
| GPT-6 Astra | Xhigh | \$6.60 | 79% |
| GPT-6 Astra | Max | \$8.17 | 80.9% |
| GPT-6 Luna | Low | \$0.02 | 7.5% |
| GPT-6 Luna | Medium | \$0.079 | 26.3% |
| GPT-6 Luna | High | \$0.14 | 39.7% |
| GPT-6 Luna | Xhigh | \$0.19 | 44.6% |
| GPT-6 Luna | Max | \$0.30 | 55.5% |
| GPT-6.1 Sol | Low | \$0.38 | 60.9% |
| GPT-6.1 Sol | Medium | \$0.65 | 73.5% |
| GPT-6.1 Sol | High | \$0.90 | 75.5% |
| GPT-6.1 Sol | Xhigh | \$0.95 | 75.9% |
| GPT-6.1 Sol | Max | \$1.15 | 78% |
| GPT-6.1 Terra | Low | \$0.36 | 53.8% |
| GPT-6.1 Terra | Medium | \$0.50 | 66.7% |
| GPT-6.1 Terra | High | \$0.51 | 68.7% |
| GPT-6.1 Terra | Xhigh | \$0.62 | 71.3% |
| GPT-6.1 Terra | Max | \$1.19 | 74.2% |

## A significant step up on factuality and coding

This year, we’ve invested heavily in reducing hallucinations and factual errors produced by our models. On our internal benchmark of error-inducing prompts, the error rate at low reasoning effort fell from 53.6% with GPT-5.6 Terra to 16.7% with GPT-6.1 Terra, a drop of nearly 37 percentage points. At maximum effort, the error rate fell by 18 percentage points to 4.3%, nearly matching the rates for GPT-6 Astra and GPT-6.1 Sol.

![Factual error rate on difficult prompts (lower is better)](../../../_media/gpt61-terra/gpt61-terra-04.png)

*Archive note: the chart is redrawn from the data embedded in the page; the colours are ours.*

| Model | Effort | Cost | Answers with an error |
| --- | --- | --- | --- |
| GPT-5.6 Terra | Low | \$0.055 | 53.6% |
| GPT-5.6 Terra | Medium | \$0.061 | 51.5% |
| GPT-5.6 Terra | High | \$0.078 | 41.1% |
| GPT-5.6 Terra | Xhigh | \$0.11 | 33.9% |
| GPT-5.6 Terra | Max | \$0.25 | 22.3% |
| GPT-6 Astra | Low | \$0.26 | 13.3% |
| GPT-6 Astra | Medium | \$0.29 | 9.7% |
| GPT-6 Astra | High | \$0.43 | 5.9% |
| GPT-6 Astra | Xhigh | \$0.55 | 4.6% |
| GPT-6 Astra | Max | \$0.66 | 4.2% |
| GPT-6 Luna | Low | \$0.0025 | 44.3% |
| GPT-6 Luna | Medium | \$0.0035 | 31.2% |
| GPT-6 Luna | High | \$0.0047 | 27.6% |
| GPT-6 Luna | Xhigh | \$0.0061 | 24.5% |
| GPT-6 Luna | Max | \$0.013 | 18.4% |
| GPT-6.1 Sol | Low | \$0.048 | 14.7% |
| GPT-6.1 Sol | Medium | \$0.056 | 12% |
| GPT-6.1 Sol | High | \$0.079 | 6.6% |
| GPT-6.1 Sol | Xhigh | \$0.10 | 5.5% |
| GPT-6.1 Sol | Max | \$0.12 | 4.4% |
| GPT-6.1 Terra | Low | \$0.024 | 16.7% |
| GPT-6.1 Terra | Medium | \$0.029 | 10.1% |
| GPT-6.1 Terra | High | \$0.036 | 7.7% |
| GPT-6.1 Terra | Xhigh | \$0.05 | 5% |
| GPT-6.1 Terra | Max | \$0.12 | 4.3% |

GPT-6.1 Terra marks a substantial improvement over GPT-5.6 Terra for software engineering. **Terminal-Bench 4.0** tests how well coding agents solve problems from the command line, such as fixing a webpage whose layout shifts as it loads. At maximum reasoning effort, GPT-6.1 Terra solves 50.3% of tasks, more than double GPT-5.6 Terra’s published score of 21.5%. For the most complex coding tasks, GPT-6.1 Sol and GPT-6 Astra remain the better choice.

![Terminal-Bench 4.0](../../../_media/gpt61-terra/gpt61-terra-05.png)

*Archive note: the chart is redrawn from the data embedded in the page; the colours are ours.*

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Claude Sonnet 5.5 | Low | \$0.62 | 20% |
| Claude Sonnet 5.5 | Medium | \$0.68 | 28.8% |
| Claude Sonnet 5.5 | High | \$1.46 | 43% |
| Claude Sonnet 5.5 | Xhigh | \$4.34 | 61.5% |
| Claude Sonnet 5.5 | Max | \$10.44 | 70.6% |
| GPT-5.6 Terra | Max | \$5.25 | 21.5% |
| GPT-6 Astra | Low | \$4.93 | 50.6% |
| GPT-6 Astra | Medium | \$6.06 | 54.4% |
| GPT-6 Astra | High | \$7.18 | 58.1% |
| GPT-6 Astra | Xhigh | \$7.45 | 57.9% |
| GPT-6 Astra | Max | \$10.34 | 58.2% |
| GPT-6.1 Sol | Low | \$0.76 | 47.1% |
| GPT-6.1 Sol | Medium | \$1.02 | 52.7% |
| GPT-6.1 Sol | High | \$1.28 | 53% |
| GPT-6.1 Sol | Xhigh | \$1.28 | 53.4% |
| GPT-6.1 Sol | Max | \$1.98 | 55.9% |
| GPT-6.1 Terra | Low | \$0.24 | 24.8% |
| GPT-6.1 Terra | Medium | \$0.46 | 35.8% |
| GPT-6.1 Terra | High | \$0.65 | 41.8% |
| GPT-6.1 Terra | Xhigh | \$0.99 | 46.4% |
| GPT-6.1 Terra | Max | \$1.84 | 50.3% |

**Terminal-Bench-Science 0.1** tests how well agents use code to carry out scientific research tasks, such as tracking cell divisions in a time-lapse video. At max reasoning, GPT-6.1 Terra surpasses GPT-6.1 Sol at lower cost, coming within five points of Opus 5.5 at less than one-fifth the estimated cost.

![Terminal-Bench-Science 0.1](../../../_media/gpt61-terra/gpt61-terra-06.png)

*Archive note: the chart is redrawn from the data embedded in the page; the colours are ours.*

| Model | Effort | Cost | Score |
| --- | --- | --- | --- |
| Claude Opus 5.5 w/ fallbacks | Max | \$23.21 | 63.3% |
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
| GPT-6.1 Terra | Low | \$0.47 | 24.3% |
| GPT-6.1 Terra | Medium | \$0.95 | 34.3% |
| GPT-6.1 Terra | High | \$1.24 | 39.7% |
| GPT-6.1 Terra | Xhigh | \$1.72 | 43.4% |
| GPT-6.1 Terra | Max | \$4.15 | 58.3% |

## Safety and alignment

As we make powerful AI more efficient and accessible, we continue training, testing, and refining our safeguards. GPT-6.1 Terra meets the Critical threshold in cybersecurity under our Preparedness Framework, and maintains the protections developed for GPT-6 Astra.

GPT-6.1 Terra brings with it the alignment improvements of the GPT-6 series. According to our evaluations, GPT-6.1 Terra is more likely to stay within scope and honestly disclose limitations and potential blockers to the user compared to GPT-5.6 Terra. In our prompt-injection tests, GPT-6.1 Terra also showed strong resistance to malicious instructions designed to divert it from the user’s task. More detail is available in the [system card](https://deploymentsafety.openai.com/gpt-6-1-terra).

## Pricing and availability

Starting today, GPT-6.1 Terra is available to all Plus, Pro, Enterprise, and Edu users in ChatGPT Work and Codex. Developers can also access it through the OpenAI API as `gpt-6.1-terra`.

Standard API pricing is $1 per million input tokens, $0.05 per million cached input tokens, and $5 per million output tokens.
