[Original](https://openai.com/index/research-acceleration-jagged-frontier/)

# Research acceleration: The jagged frontier

November 18, 2026

**Update on December 23, 2026:** We are sharing an interim update to our November report.

**The most significant update is to OpenAI ECI**, our aggregate measure of model capabilities, which now includes seven previously unpublished internal models alongside our latest public releases. The updated data suggest that, on this metric, the pace of capability improvements accelerated in 2026. Our scores increased by approximately 9 points in 2025 and a further 22 points in 2026.

We also extended several other charts through November 2026. Some highlights:

- **Researchers are running more experiments**. In late November, logged experiments per active experimenter averaged 2.83× the 2025 baseline.
- **Token usage is increasing at lower API cost.** From Oct 18 to Nov 24, median daily usage valued at API list prices fell 44%, while median blended token usage rose 3%. These figures do not measure OpenAI’s internal costs or customer spending. More efficient models contributed to the decline in spending.

It’s important to note that these metrics capture only part of how we use AI in research. As models become more efficient, they can accomplish more work with fewer tokens. Our usage metrics continue to focus on interactive usage, as in our original post; this excludes inference used for fleets in automated research projects, which was substantially lower than interactive token usage through late November, but which we expect to grow. Furthermore, in line with our [safety case principles](https://openai.com/index/openai-safety-cases-update/) and commitment to [preserving human understanding](https://openai.com/index/preserving-human-understanding/), we are choosing to be deliberate about how we deploy our newest, most powerful models in our research and expand in proportion to our confidence in their safeguards; this also moderates the growth in metrics reported here.

We are sharing this interim update on a selection of metrics so that readers can follow our progress. As our understanding of research acceleration evolves, the mix and cadence of our metrics releases may vary.

Unless otherwise noted, the original text remains unchanged and describes the charts originally published in November 2026. Use the toggle above each updated chart to switch between **Dec 2026 update** and **Original publication**. We also made minor revisions to some methods, so data for earlier dates may differ between versions. Select **View methods** to see what changed since November.

## Introduction

Over the course of this year, AI systems have become increasingly capable, potentially increasing their ability to contribute to AI research and development themselves. Today, we’re providing an update on the state of research acceleration at OpenAI, based on internal measurements of how coding agents have accelerated and changed the AI development cycle.

## Our biggest takeaways:

- **Agents now complete nearly half of two-to-four-hour research tasks on their own. But humans are still central to AI development.** From March to October, estimated success rose from 23% to 46% for tasks estimated to require two to four hours of human work, and rose from 13% to 35% for tasks estimated to require four to eight hours. But the kind of work matters. For example, in a task-level breakdown, the autonomous agent success rate was 79% for monitoring training runs, 35% for launching training runs, and 25% for writing code for inference and serving stacks. Overall, uplift is jagged, and humans remain a core part of the AI research loop.
- **Agent use is surging, and the heaviest users are pulling further ahead.** At API list prices, the median researcher’s daily usage reached \$2,400 in October, up 62% from September. At the 90th percentile it reached \$23,000, up 105% from September. A survey gives us another indication of how much researchers value these tools. Asked what they would trade to keep frontier coding agents for three months, the median answers were 30% of team compute or, in a separate question, 40% of team headcount.
- **Researchers are devoting increasing human effort to Safety and Alignment**, which saw the largest absolute increase in documented research efforts across all of OpenAI’s major research areas. Safety and Alignment’s documented workweeks increased by 77% from January to September due to both new hires and existing researchers shifting towards these workstreams. Growth picked up significantly following our response to the [Hugging Face incident](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) in July 2026.

This report builds on our September blog post on [research acceleration at OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/), adding new quantitative and qualitative measures of (1) AI uplift across research domains and (2) how humans remain involved in the research process. Overall, we believe this update provides a broader, though still partial, picture of how research at OpenAI is changing.

We are sharing this work because, as we wrote in our [frontier policy blueprint](https://openai.com/index/frontier-safety-blueprint/) and reiterated in our first [research acceleration report](https://openai.com/index/research-acceleration-view-inside-openai/), we believe that AI labs should be required to track and publicly report indicators of recursive self-improvement (RSI)—the process by which AI accelerates the development of future AI systems.

As capabilities improve and dramatic AI-driven research acceleration becomes increasingly possible, we will need to solve novel technical and governance issues to maintain human oversight and [safely scale AI systems](https://openai.com/index/an-alien-mind/). Transparency about indicators of RSI is therefore essential to inform a public discussion of the capabilities, risks, and required safeguards for increasingly powerful AI; however, our reporting should not be read as an intention to pursue full RSI. We have been heartened to see that several other organizations have recently contributed to the growing body of work measuring AI R&D acceleration<sup>1</sup>. Our hope is that this expanded report will help sustain and advance these shared measurement norms across the industry.

We structure this report in three sections, each focused on a different aspect of AI research:

1. The **inputs** to AI research (we focus on coding agents; other inputs include data, human labor, and compute)
2. The **process** by which researchers convert those inputs into model capabilities (AI research)
3. The **outputs** we see from the AI research process (improvements in model capabilities).

We believe organizing the results in this way provides a useful framework for reasoning about how AI is used in research and how that use might contribute to improvements in model capabilities.

## Inputs

AI research uses several inputs, including data, AI tools (e.g., coding agents), human labor, and compute. In this report, we focus on AI tools as an input to research. Specifically, we document how the intensity of coding-agent use varies across teams and changes over time. Further, while we do not directly report changes in labor costs, we examine how the share of spending on research labor has changed relative to spending on other factors over time.

### Internal agent usage

Since [our first report](https://openai.com/index/research-acceleration-view-inside-openai/), agentic AI usage within the research organization has continued to increase exponentially. At API list prices, the median researcher now uses around \$2,400 USD per day on agentic AI tools, and the 90th percentile researcher now around \$23,000 USD per day, up 62% and 105% respectively from \$1,500 and \$11,000 in September.<sup>2</sup> This trend in increased agentic usage captures a wide variety of changes including increased activity, shifts to more expensive models, and changes to model behavior and agentic harnesses.

**Update on December 23, 2026:** Between the 28-day periods ending October 18 and November 24, median daily usage valued at API list prices fell 44%, while median blended token usage rose 3%.

Several factors contributed to this cost decline, including (1) internal adoption of GPT-6.2 Astra, which has significantly lower Fast and Ultrafast prices than GPT-6 Astra and is more token efficient, (2) a shift toward less expensive models, and (3) changes in the composition of the research organization due to new hires and transfers. We also made several changes to the default settings for subagents during this period.

To distinguish changes in usage from changes in model pricing, we added a chart of blended tokens per researcher. It uses fixed weights for output, uncached input, and cached input tokens.

Growth in blended token usage slowed in November, but both percentiles remained near the highs shown in the chart. This measure is still affected by improvements in token efficiency. As models become more token efficient, they can accomplish more work with the same number of tokens.

![Blended tokens · 28-day average · Feb 5 median = 1× (December 2026 update)](../../../_media/oai-jagged/oai-jagged-01.webp)

*Archive note: values taken from the data embedded in the page.*

| Last day of the month | Median researcher | 90th percentile |
| --- | --- | --- |
| 2026-02-28 | 2.28× | 13.25× |
| 2026-03-31 | 5.7× | 31.9× |
| 2026-04-30 | 9.7× | 40.29× |
| 2026-05-31 | 18.1× | 80.72× |
| 2026-06-30 | 28.28× | 135.05× |
| 2026-07-31 | 55.61× | 315.89× |
| 2026-08-31 | 93.42× | 532.08× |
| 2026-09-30 | 97.95× | 535.2× |
| 2026-10-31 | 136.49× | 818.41× |
| 2026-11-24 | 131.1× | 892.13× |

![API-equivalent spend · 28-day average (December 2026 update)](../../../_media/oai-jagged/oai-jagged-02.webp)

*Archive note: values taken from the data embedded in the page.*

| Last day of the month | Median researcher, per day | 90th percentile, per day |
| --- | --- | --- |
| 2026-02-28 | \$6.44 | \$39 |
| 2026-03-31 | \$26 | \$167 |
| 2026-04-30 | \$83 | \$390 |
| 2026-05-31 | \$163 | \$751 |
| 2026-06-30 | \$251 | \$1,184 |
| 2026-07-31 | \$607 | \$4,243 |
| 2026-08-31 | \$1,332 | \$8,960 |
| 2026-09-30 | \$1,489 | \$11,386 |
| 2026-10-31 | \$2,602 | \$25,807 |
| 2026-11-24 | \$1,365 | \$16,751 |

![Median · Codex, ChatGPT Work & Dots spend per researcher (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-03.webp)

*Archive note: values taken from the data embedded in the page.*

| Last day of the month | Per researcher, per day |
| --- | --- |
| 2026-01-31 | \$2.10 |
| 2026-02-28 | \$6.40 |
| 2026-03-31 | \$26 |
| 2026-04-30 | \$83 |
| 2026-05-31 | \$162 |
| 2026-06-30 | \$250 |
| 2026-07-31 | \$600 |
| 2026-08-31 | \$1,325 |
| 2026-09-30 | \$1,488 |
| 2026-10-18 | \$2,415 |

![90th Percentile · Codex, ChatGPT Work & Dots spend per researcher (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-04.webp)

*Archive note: values taken from the data embedded in the page.*

| Last day of the month | Per researcher, per day |
| --- | --- |
| 2026-01-31 | \$20 |
| 2026-02-28 | \$39 |
| 2026-03-31 | \$166 |
| 2026-04-30 | \$390 |
| 2026-05-31 | \$751 |
| 2026-06-30 | \$1,176 |
| 2026-07-31 | \$4,234 |
| 2026-08-31 | \$8,850 |
| 2026-09-30 | \$11,338 |
| 2026-10-18 | \$23,266 |

#### Agent workdays

We next turn to the average number of “agent workdays” per researcher per day, where we define every eight hours of agent use as one agent workday. In contrast to agentic spend, agent workdays better capture the amount of “wall clock time” agents spend working, but do not account for changes in model capabilities or pricing.

Overall, agent workdays per researcher have risen from 0.5 agent workdays per researcher to 5.7 agent workdays per researcher, an elevenfold increase, with the largest increase in teams focused on pretraining and posttraining. On those teams, agent runtime averaged roughly eight workdays per researcher per calendar day. In scaling and infrastructure, the average was roughly four. We note that this workday metric generally includes interactive use only, so it may undercount automations.

![Agent workdays across research (December 2026 update)](../../../_media/oai-jagged/oai-jagged-05.webp)

*Archive note: values taken from the data embedded in the page.*

| Window ending | Overall Research | Pretraining | Posttraining | Scaling / Infrastructure | Other |
| --- | --- | --- | --- | --- | --- |
| 2026-05-31 | 0.7× | 1.1× | 0.9× | 0.6× | 0.4× |
| 2026-06-30 | 1.4× | 1.9× | 1.6× | 1.4× | 0.6× |
| 2026-07-31 | 2.4× | 3.6× | 2.9× | 2.1× | 1× |
| 2026-08-31 | 3.9× | 5.8× | 4.7× | 3.2× | 2.1× |
| 2026-09-30 | 5.2× | 7.3× | 7.1× | 3.9× | 2.8× |
| 2026-10-31 | 6.3× | 8.7× | 9.5× | 4.4× | 2× |
| 2026-11-24 | 6.9× | 9.8× | 9.7× | 5.1× | 2× |

![Agent workdays across research (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-06.webp)

*Archive note: values taken from the data embedded in the page.*

| Window ending | Pretraining | Posttraining | Overall Research | Scaling / Infrastructure | Other |
| --- | --- | --- | --- | --- | --- |
| 2026-05-31 | 1.1× | 0.8× | 0.7× | 0.6× | 0.4× |
| 2026-06-30 | 1.8× | 1.6× | 1.4× | 1.4× | 0.6× |
| 2026-07-31 | 3.6× | 2.9× | 2.4× | 2.1× | 1.5× |
| 2026-08-31 | 5.8× | 4.6× | 3.9× | 3.1× | 2.6× |
| 2026-09-30 | 7.1× | 7× | 5.1× | 3.9× | 2.8× |
| 2026-10-18 | 8.2× | 7.8× | 5.7× | 4.2× | 2.7× |

#### Concurrent agent use

Our [September analysis](https://openai.com/index/research-acceleration-view-inside-openai/) highlighted increasing use of concurrent agents by researchers, including subagents and multiple sessions. We extend this analysis further in time and provide more granular bucketing. By mid-October, more than two-thirds of included researchers averaged a daily peak of at least four agents working concurrently and more than 10% averaged at least sixteen concurrent agents.

![Concurrent agent use across Research (December 2026 update)](../../../_media/oai-jagged/oai-jagged-07.webp)

*Archive note: values taken from the data embedded in the page.*

| Average concurrent agents | Window ending 2026-05-04 | Window ending 2026-11-25 |
| --- | --- | --- |
| 0 | 7.3% | 0.6% |
| (0, 1) | 15.5% | 1.1% |
| [1, 2) | 29.3% | 4.4% |
| [2, 4) | 37.5% | 21.6% |
| [4, 8) | 8.4% | 34.9% |
| [8, 16) | 1.5% | 24.6% |
| [16, 32) | 0.4% | 9.2% |
| [32, 64) | 0.1% | 2.8% |
| [64, ∞) | 0.1% | 0.9% |

![Agent concurrency across research (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-08.webp)

*Archive note: values taken from the data embedded in the page.*

| Average concurrent agents | Window ending 2026-05-04 | Window ending 2026-10-19 |
| --- | --- | --- |
| 0 | 6.5% | 1.8% |
| (0, 1) | 11.9% | 2.6% |
| [1, 2) | 27.8% | 7.7% |
| [2, 4) | 43.1% | 20.4% |
| [4, 8) | 8.9% | 31.9% |
| [8, 16) | 1.4% | 24.1% |
| [16, 32) | 0.4% | 8.6% |
| [32, 64) | 0.0% | 2.1% |
| [64, ∞) | 0.1% | 1.0% |

### Internal agent usage relative to human labor costs

We next compare monthly API-equivalent spending on agentic AI use with monthly non-equity compensation for human researchers. We track this ratio to see how the allocation between agent and human labor changes as models become more capable. Although the ratio we report excludes equity, which generally accounts for 70 to 80% of target compensation for researchers at OpenAI, we believe it still provides a partial yet informative view of this spending allocation.

As of September 2026, the API-equivalent value of agentic AI use in OpenAI’s research organization was about twice its non-equity compensation, with higher ratios in pretraining and posttraining than in other parts of the research organization. Despite this, internal deployment, which combines internal Codex, ChatGPT, and API usage, accounts for only 2% of total research compute.

![Ratio of agentic token costs to labor costs (excluding equity) (December 2026 update)](../../../_media/oai-jagged/oai-jagged-09.webp)

*Archive note: values taken from the data embedded in the page.*

| Month | Pretraining | Posttraining | Scaling / Infrastructure | Other | Overall (headcount-weighted) |
| --- | --- | --- | --- | --- | --- |
| January 2026 | 0× | 0× | 0× | 0× | 0× |
| February 2026 | 0× | 0× | 0× | 0× | 0× |
| March 2026 | 0× | 0× | 0× | 0× | 0× |
| April 2026 | 0.1× | 0.1× | 0.1× | 0× | 0.1× |
| May 2026 | 0.1× | 0.1× | 0.1× | 0.1× | 0.1× |
| June 2026 | 0.2× | 0.2× | 0.2× | 0.1× | 0.2× |
| July 2026 | 0.8× | 0.8× | 0.6× | 0.2× | 0.6× |
| August 2026 | 1.8× | 1.7× | 1.4× | 0.5× | 1.3× |
| September 2026 | 2.3× | 3.1× | 1.9× | 0.7× | 2× |
| October 2026 | 6.9× | 6.5× | 2.9× | 0.9× | 4.5× |
| November 2026 | 3.7× | 3.9× | 1.6× | 0.4× | 2.6× |

![Ratio of agentic token costs to labor costs (excluding equity) (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-10.webp)

*Archive note: values taken from the data embedded in the page.*

| Month | Pretraining | Posttraining | Scaling / Infrastructure | Other | Overall (headcount-weighted) |
| --- | --- | --- | --- | --- | --- |
| January 2026 | 0× | 0× | 0× | 0× | 0× |
| February 2026 | 0× | 0× | 0× | 0× | 0× |
| March 2026 | 0× | 0× | 0× | 0× | 0× |
| April 2026 | 0.1× | 0.1× | 0.1× | 0× | 0.1× |
| May 2026 | 0.1× | 0.1× | 0.1× | 0.1× | 0.1× |
| June 2026 | 0.2× | 0.2× | 0.2× | 0.1× | 0.2× |
| July 2026 | 0.8× | 0.8× | 0.6× | 0.2× | 0.6× |
| August 2026 | 1.8× | 1.7× | 1.4× | 0.5× | 1.3× |
| September 2026 | 2.3× | 3.1× | 1.9× | 0.7× | 2× |

### Where researchers allocate their time

Finally, we examine how researchers allocate their time across research areas. We first collected individual-level contributions from researchers in the form of company-public Slack posts, pull requests, and internal documents from January through September 2026. We then used classifiers to group these contributions into research areas, and each researcher-week was divided equally across that researcher’s verified projects for the week. This provides a proxy for where researchers were directing their attention.

Importantly, unlike our other analyses, **the “research area” we classify here does not correspond to formal reporting lines**. For example, a researcher on a posttraining team who spends half their time on infrastructure improvements would be estimated as contributing half a workweek to Scaling / Infrastructure Contributions and half to Posttraining Contributions. This allows us to create a robust measurement of where researchers are actively spending time even if they do not formally shift teams.

We find that the amount of researcher time dedicated to each of the areas we identify has grown over the course of 2026. Notably, using this methodology, we find that Safety & Alignment saw the largest absolute increase across any research area, almost doubling in documented workweek contributions since the start of the year due to a combination of new hires and existing researchers shifting their focus toward safety projects. This research area covers workstreams such as alignment evals, monitorability, and reward hacking research. A notable inflection point that we measure in the growth of Safety & Alignment coincides with the aftermath of the [Hugging Face incident](https://openai.com/index/hugging-face-model-evaluation-security-incident/) in July, and OpenAI’s subsequent work to [develop and improve safety cases for frontier AI training](https://openai.com/index/towards-safety-cases-for-frontier-ai-training/).

We note that the distinction between research areas, and especially posttraining versus safety and alignment, is nontrivial and we may iterate on the definition over time. The methods section below describes examples of high-level workstreams.

![Human time devoted to each research area has grown in 2026](../../../_media/oai-jagged/oai-jagged-11.webp)

*Archive note: values taken from the data embedded in the page.*

| Research area | 2026-01-26 | 2026-09-21 | Jan–Sep growth |
| --- | --- | --- | --- |
| Posttraining | 32.8 | 37.5 | +14.6% |
| Scaling / Infrastructure | 29 | 35.7 | +23.1% |
| Safety & Alignment | 16.3 | 29 | +77.2% |
| Pretraining | 16 | 22.4 | +39.9% |
| Other | 5.7 | 13.4 | +134.2% |

*Archive note: relative scale, no units on the axis.*

## Process

To better understand how agent use might affect research productivity, we next examine how the process of conducting AI research at OpenAI is changing. The productivity gains from new technologies depend in part on how work is reorganized around them. As agents improve, researchers may change which tasks they delegate to AI, how they oversee and coordinate agents’ work, and which projects they pursue. Below, we report both quantitative and qualitative measures of how AI is changing the process of conducting AI research at OpenAI. Together, these different types of data contribute to a (partial) view of how researchers are reorganizing their work around agents and how researchers remain in the loop today.

### Measures of research activity

#### Tasks delegated to models and success rates

Our [September analysis](https://openai.com/index/research-acceleration-view-inside-openai/) showed that agents became more likely to complete tasks successfully without human intervention, including tasks estimated to require several hours of human work. Using an updated methodology (see the methods section below), we find that this trend has generally continued. Importantly, as agents have become more capable, researchers may also have changed the types of tasks delegated within each duration bucket. As a result, changes in zero-intervention success rates within these buckets may reflect both capability improvements and researchers’ changing choices about when and how to use agents.

![Task success with zero human interventions (December 2026 update)](../../../_media/oai-jagged/oai-jagged-12.webp)

*Archive note: values taken from the data embedded in the page.*

**Success rate, midpoint**

| Estimated human duration | March | April | May | June | July | August | September | October | Nov 1–24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <15m | 76% | 79% | 79% | 83% | 84% | 79% | 85% | 84% | 83% |
| 15–30m | 63% | 65% | 67% | 69% | 73% | 72% | 76% | 74% | 73% |
| 30m–1h | 47% | 51% | 55% | 56% | 60% | 63% | 66% | 64% | 65% |
| 1–2h | 34% | 34% | 35% | 42% | 50% | 48% | 53% | 52% | 52% |
| 2–4h | 23% | 24% | 26% | 33% | 35% | 41% | 42% | 40% | 45% |
| 4–8h | 13% | 16% | 14% | 20% | 28% | 31% | 35% | 30% | 34% |
| 8+h | 10% | 9% | 11% | 25% | 23% | 24% | 15% | 22% | 28% |

**Share of tasks**

| Estimated human duration | March | April | May | June | July | August | September | October | Nov 1–24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <15m | 26.9% | 22.2% | 24.9% | 22.8% | 26.7% | 22.0% | 19.1% | 20.2% | 15.0% |
| 15–30m | 22.7% | 20.7% | 17.7% | 17.4% | 15.5% | 14.8% | 13.2% | 14.6% | 12.5% |
| 30m–1h | 26.2% | 30.1% | 27.9% | 25.2% | 24.0% | 25.0% | 19.6% | 21.3% | 22.6% |
| 1–2h | 12.9% | 13.2% | 13.4% | 16.4% | 13.6% | 14.8% | 15.2% | 15.3% | 15.9% |
| 2–4h | 7.8% | 8.1% | 9.1% | 11.8% | 10.4% | 12.1% | 14.2% | 13.9% | 15.1% |
| 4–8h | 2.5% | 4.0% | 4.5% | 4.1% | 6.4% | 6.7% | 9.4% | 9.8% | 13.1% |
| 8+h | 1.0% | 1.6% | 2.6% | 2.3% | 3.4% | 4.6% | 9.2% | 4.9% | 5.8% |

![Task success with zero human interventions (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-13.webp)

*Archive note: values taken from the data embedded in the page.*

**Success rate, midpoint**

| Estimated human duration | March | April | May | June | July | August | September | Oct 1–18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <15m | 76% | 79% | 79% | 83% | 84% | 79% | 85% | 82% |
| 15–30m | 63% | 65% | 67% | 69% | 73% | 72% | 76% | 78% |
| 30m–1h | 47% | 51% | 55% | 56% | 60% | 63% | 66% | 67% |
| 1–2h | 34% | 34% | 35% | 42% | 50% | 48% | 53% | 55% |
| 2–4h | 23% | 24% | 26% | 33% | 35% | 41% | 42% | 46% |
| 4–8h | 13% | 16% | 14% | 20% | 28% | 31% | 35% | 35% |
| 8+h | 10% | 9% | 11% | 25% | 23% | 24% | 15% | 29% |

**Share of tasks**

| Estimated human duration | March | April | May | June | July | August | September | Oct 1–18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <15m | 26.9% | 22.2% | 24.9% | 22.8% | 26.7% | 22.0% | 19.1% | 19.5% |
| 15–30m | 22.7% | 20.7% | 17.7% | 17.4% | 15.5% | 14.8% | 13.2% | 17.2% |
| 30m–1h | 26.2% | 30.1% | 27.9% | 25.2% | 24.0% | 25.0% | 19.6% | 21.3% |
| 1–2h | 12.9% | 13.2% | 13.4% | 16.4% | 13.6% | 14.8% | 15.2% | 14.3% |
| 2–4h | 7.8% | 8.1% | 9.1% | 11.8% | 10.4% | 12.1% | 14.2% | 14.9% |
| 4–8h | 2.5% | 4.0% | 4.5% | 4.1% | 6.4% | 6.7% | 9.4% | 7.8% |
| 8+h | 1.0% | 1.6% | 2.6% | 2.3% | 3.4% | 4.6% | 9.2% | 5.0% |

Alongside these trends by estimated duration, we also examine how success varies across the different types of tasks researchers might choose to delegate. We report estimated success rates by category and task, using the [O*NET AI R&D taxonomy](https://epoch.ai/gradient-updates/toward-an-onet-for-ai-rnd) developed by Epoch AI. Unsurprisingly, our results suggest that models are not equally good across all task categories: for instance, from August 1, 2026 through October 18, 2026, estimated success rates without human intervention was higher for Communicate (69%) and Analyze (58%) than for Build (43%). Similarly at the task level, estimated success rates were higher for tasks such as monitoring runs for issues (79%) and answering technical questions (72%), whereas they were lower for writing code for inference and serving stacks (25%) and building evaluation, reinforcement-learning, and agent environments (29%). So long as model performance on AI R&D-related tasks is heterogeneous, lower-performing categories and tasks could become bottlenecks to high overall uplift.

![Research task success by O*NET category (December 2026 update)](../../../_media/oai-jagged/oai-jagged-14.webp)

*Archive note: values taken from the data embedded in the page.*

| Category | Midpoint | Partial identification bounds | Approx. 95% confidence interval |
| --- | --- | --- | --- |
| Decide | 61% | 53%–69% | 43%–78% |
| Design | 50% | 46%–54% | 41%–59% |
| Build | 44% | 41%–46% | 40%–48% |
| Run | 49% | 46%–52% | 44%–54% |
| Analyze | 54% | 47%–61% | 44%–65% |
| Communicate | 68% | 64%–73% | 62%–74% |

![Research task success by O*NET category (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-15.webp)

*Archive note: values taken from the data embedded in the page.*

| Category | Midpoint | Partial identification bounds | Approx. 95% confidence interval |
| --- | --- | --- | --- |
| Decide | 66% | 56%–75% | 37%–89% |
| Design | 52% | 49%–56% | 39%–66% |
| Build | 43% | 40%–46% | 37%–49% |
| Run | 52% | 50%–55% | 46%–59% |
| Analyze | 58% | 50%–66% | 42%–73% |
| Communicate | 69% | 64%–74% | 61%–76% |

![Research task success by O*NET task (December 2026 update)](../../../_media/oai-jagged/oai-jagged-16.webp)

*Archive note: values taken from the data embedded in the page.*

| Task | Midpoint | Partial identification bounds | Approx. 95% confidence interval |
| --- | --- | --- | --- |
| Monitor runs for issues | 75% | 72%–79% | 68%–83% |
| Answer a technical question | 72% | 68%–75% | 67%–76% |
| Review code | 66% | 59%–73% | 55%–77% |
| Post regular status updates | 65% | 53%–78% | 47%–83% |
| Analyze model behavior on evaluations | 61% | 51%–72% | 44%–78% |
| Review research-level work | 58% | 46%–69% | 37%–78% |
| Document tools and infrastructure | 57% | 53%–61% | 48%–66% |
| Schedule clusters and plan capacity | 56% | 53%–58% | 48%–62% |
| Diagnose observed experiment results | 55% | 49%–61% | 43%–68% |
| Write the model behavior specification | 55% | 53%–56% | 43%–66% |
| Detect and respond to production incidents | 53% | 44%–63% | 31%–75% |
| Detect and recover from hardware failures | 52% | 47%–57% | 37%–68% |
| Write up research findings | 52% | 45%–59% | 41%–63% |
| Test observed differences statistically | 52% | 43%–61% | 33%–71% |
| Check experiment validity | 49% | 43%–56% | 33%–66% |
| Operate network and storage infrastructure | 48% | 44%–53% | 39%–57% |
| Build research and developer tools | 48% | 45%–50% | 43%–52% |
| Diagnose run problems and apply a fix | 46% | 45%–47% | 39%–54% |
| Write kernels and compiler passes | 46% | 42%–50% | 32%–59% |
| Write the reward and evaluation specification | 43% | 37%–50% | 27%–60% |
| Operate production model serving | 43% | 40%–46% | 30%–56% |
| Implement research algorithms or training methods | 40% | 37%–43% | 28%–53% |
| Generate synthetic and reinforcement-learning data | 40% | 34%–45% | 26%–55% |
| Build evaluation, reinforcement-learning, and agent environments | 38% | 36%–40% | 32%–44% |
| Write code for inference and serving stacks | 36% | 35%–38% | 27%–46% |
| Build training framework infrastructure | 33% | 30%–36% | 22%–46% |
| Launch training, reinforcement-learning, or evaluation runs | 33% | 31%–34% | 28%–38% |

![Research task success by O*NET task (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-17.webp)

*Archive note: values taken from the data embedded in the page.*

| Task | Midpoint | Partial identification bounds | Approx. 95% confidence interval |
| --- | --- | --- | --- |
| Monitor runs for issues | 79% | 74%–83% | 67%–89% |
| Answer a technical question | 72% | 68%–75% | 66%–77% |
| Review code | 70% | 62%–78% | 54%–85% |
| Post regular status updates | 68% | 47%–89% | 37%–95% |
| Test observed differences statistically | 66% | 59%–72% | 38%–91% |
| Analyze model behavior on evaluations | 64% | 52%–76% | 37%–88% |
| Review research-level work | 63% | 50%–76% | 31%–91% |
| Document tools and infrastructure | 59% | 57%–62% | 47%–71% |
| Write the model behavior specification | 59% | 59%–59% | 43%–75% |
| Schedule clusters and plan capacity | 57% | 56%–59% | 46%–68% |
| Operate production model serving | 55% | 52%–59% | 34%–76% |
| Detect and recover from hardware failures | 55% | 52%–58% | 35%–76% |
| Diagnose observed experiment results | 54% | 45%–62% | 31%–75% |
| Write up research findings | 53% | 45%–61% | 38%–68% |
| Detect and respond to production incidents | 53% | 50%–56% | 29%–76% |
| Generate synthetic and reinforcement-learning data | 52% | 44%–60% | 30%–74% |
| Diagnose run problems and apply a fix | 52% | 50%–54% | 38%–66% |
| Operate network and storage infrastructure | 51% | 47%–55% | 38%–65% |
| Write the reward and evaluation specification | 48% | 36%–59% | 18%–80% |
| Build research and developer tools | 47% | 44%–49% | 41%–53% |
| Check experiment validity | 46% | 41%–52% | 24%–70% |
| Write kernels and compiler passes | 44% | 36%–52% | 22%–66% |
| Implement research algorithms or training methods | 37% | 35%–39% | 16%–57% |
| Launch training, reinforcement-learning, or evaluation runs | 35% | 33%–36% | 26%–44% |
| Build training framework infrastructure | 29% | 28%–30% | 15%–45% |
| Build evaluation, reinforcement-learning, and agent environments | 28% | 26%–31% | 19%–39% |
| Write code for inference and serving stacks | 25% | 23%–27% | 11%–40% |

#### What tasks researchers use agents for

Our [September analysis](https://openai.com/index/research-acceleration-view-inside-openai/) reported how research employee AI use was split across output tokens using the same [O*NET AI R&D taxonomy](https://epoch.ai/gradient-updates/toward-an-onet-for-ai-rnd). Below, we report how often researchers used coding agents for individual tasks. This puts relatively higher weight on short tasks such as answering technical questions compared to token-intensive tasks such as launching and monitoring a training run or implementing a complex feature.

![Estimated AI R&D tasks per researcher (December 2026 update)](../../../_media/oai-jagged/oai-jagged-18.webp)

*Archive note: values taken from the data embedded in the page.*

| Group | Task | 2026-03-01 | 2026-11-24 |
| --- | --- | --- | --- |
| Decide | What to work on | 0 | 0.1 |
| Decide | What to continue or stop | 0 | 0 |
| Decide | Compute & staffing decisions | 0 | 0 |
| Design | Research & experiment planning | 0 | 0.3 |
| Design | Technical specifications | 0 | 0.4 |
| Build | Research & infrastructure code | 0.6 | 5.2 |
| Build | Training & eval datasets | 0 | 0.3 |
| Run | Launch, monitor & debug runs | 0.1 | 2.2 |
| Run | Compute-cluster operations | 0.1 | 2.2 |
| Run | Production serving reliability | 0 | 0.2 |
| Analyze | Analyze experiment results | 0 | 0.7 |
| Analyze | Analyze model behavior & capabilities | 0 | 0.4 |
| Analyze | Analyze production usage | 0 | 0.1 |
| Analyze | Review external research | 0 | 0 |
| Communicate | Research write-ups & documentation | 0.1 | 1.5 |
| Communicate | Technical help & review | 0.8 | 9.6 |
| Communicate | Status updates & work logs | 0 | 0.6 |
| Communicate | Decision announcements | 0 | 0.1 |
| **Total** |  | 1.7 | 23.9 |

![Estimated AI R&D tasks per researcher (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-19.webp)

*Archive note: values taken from the data embedded in the page.*

| Group | Task | 2026-03-01 | 2026-10-18 |
| --- | --- | --- | --- |
| Decide | What to work on | 0 | 0.1 |
| Decide | What to continue or stop | 0 | 0 |
| Decide | Compute & staffing decisions | 0 | 0.1 |
| Design | Research & experiment planning | 0 | 0.1 |
| Design | Technical specifications | 0 | 0.4 |
| Build | Research & infrastructure code | 0.6 | 5.7 |
| Build | Training & eval datasets | 0 | 0.3 |
| Run | Launch, monitor & debug runs | 0.1 | 2.2 |
| Run | Compute-cluster operations | 0.1 | 2.8 |
| Run | Production serving reliability | 0 | 0.3 |
| Analyze | Analyze experiment results | 0 | 0.7 |
| Analyze | Analyze model behavior & capabilities | 0 | 0.3 |
| Analyze | Analyze production usage | 0 | 0.1 |
| Analyze | Review external research | 0 | 0 |
| Communicate | Research write-ups & documentation | 0.1 | 1.9 |
| Communicate | Technical help & review | 0.8 | 10.5 |
| Communicate | Status updates & work logs | 0 | 0.7 |
| Communicate | Decision announcements | 0 | 0.1 |
| **Total** |  | 1.7 | 26.3 |

### Researchers’ perspectives on AI use

We next turn to researchers’ own assessments of how AI is changing their work. Through surveys and interviews, we examine how researchers value coding agents, how they come up with research ideas, and how they have adapted their workflows.

#### Self-reported value of coding agents

From late August to early September 2026, we conducted a survey of 101 research staff to understand AI uplift, centered around the following hypothetical: “Suppose your team’s access to all coding agents better than GPT-5.2 was revoked for the next 3 months. How much would you trade to restore frontier coding agents?” The median researcher reported being willing to trade:

- 40% of team headcount
- 30% of current team compute
- 50% of team compute if the question were asked in January 2027 (given their expectation of how models would improve by 2027)

Researchers also reported that their team would need a median of three months to complete work of equal value to their last month of work if they were not allowed to use coding agents (i.e., if they were only allowed to use GitHub Copilot + ChatGPT). While it is important to note potential issues with the accuracy of self-reports, as well as the ad-hoc nature of our survey sampling strategy, these results are consistent with researchers attributing significant value to AI uplift in their work.

![Headcount](../../../_media/oai-jagged/oai-jagged-20.webp)

*Archive note: values taken from the data embedded in the page.*

| Share of the resource given up | Weighted share of answers |
| --- | --- |
| 0–10% | 9% |
| 10–20% | 3.3% |
| 20–30% | 23.8% |
| 30–40% | 9.5% |
| 40–50% | 6.1% |
| 50–60% | 31.6% |
| 60–70% | 7.8% |
| 70–80% | 6.8% |
| 80–90% | 0.5% |
| 90–100% | 1.5% |

![Compute](../../../_media/oai-jagged/oai-jagged-21.webp)

*Archive note: values taken from the data embedded in the page.*

| Share of the resource given up | Weighted share of answers |
| --- | --- |
| 0–10% | 5.6% |
| 10–20% | 6.7% |
| 20–30% | 24.5% |
| 30–40% | 16% |
| 40–50% | 6.7% |
| 50–60% | 21.8% |
| 60–70% | 4% |
| 70–80% | 9.9% |
| 80–90% | 3.8% |
| 90–100% | 1% |

![Compute (in Jan 2027)](../../../_media/oai-jagged/oai-jagged-22.webp)

*Archive note: values taken from the data embedded in the page.*

| Share of the resource given up | Weighted share of answers |
| --- | --- |
| 0–10% | 4% |
| 10–20% | 0.3% |
| 20–30% | 8.5% |
| 30–40% | 7.4% |
| 40–50% | 14.8% |
| 50–60% | 23.5% |
| 60–70% | 15.3% |
| 70–80% | 15.5% |
| 80–90% | 5.7% |
| 90–100% | 5.1% |

Bars show the weighted share of answers in each range. Dashed lines mark the weighted medians.

In a separate survey in late October, we also asked whether respondents expected to be more productive in their daily work with our latest internal model or with help from both a mid-career human research engineer and a 2024 model such as o1-preview. 27 of the 28 respondents chose or leaned toward the latest internal model. The remaining respondent did not choose between the two options as posed and said they would pick GPT-6 Astra over the human-assisted option.

#### Where big ideas come from

We are also interested in tracking progress in AI-driven idea generation, since the ability to develop and vet conceptual research ideas (research taste) may be a bottleneck for recursive self-improvement. To measure this, we asked one to four researchers who made key contributions in each of three areas (pretraining, posttraining, and safety monitoring) to name one to three ideas they considered most important to the GPT-6 Astra and GPT-6.2 Astra releases. We then asked how those ideas originated and what role, if any, AI played in developing them.

For both releases, posttraining and safety monitoring researchers said that, to their knowledge, people came up with all the ideas they named, and models helped implement them. Pretraining researchers likewise attributed the ideas they identified for GPT-6 Astra entirely to people.

For GPT-6.2 Astra, pretraining researchers described developing ideas in conversation with Codex. One credited Codex with identifying key insights as they worked through an idea together. Another said the main idea was theirs, but it only started working well after Codex suggested a change.

#### Changes in research workflows

Lastly, to capture qualitative evidence on workflow changes, we also interviewed ten researchers from pretraining, posttraining, and safety on how they used agents. Across these interviews, five main themes emerged, which we summarize below:

- **Researchers use agents to implement code and debug and oversee experiments:**
  - “I once ported an open-source eval where it was much more involved to get studies and ablations on 'is this a good eval'. It might have been a week and a half or two to really get to the point of “Can we use this or not?” Whereas now, depending on the eval, zero to running it is a day, maybe a few days.” *—Researcher 7, safety, working on evaluations*
- **Agents have poor taste in research ideas, code quality, data quality, and writing:**
  - “The model generally can’t one-shot come up with well-posed problems that it cannot solve itself. And if you ask the model to generate a data point a hundred times, it’ll generate similar data points each time.” *—Researcher 2, safety, working on reinforcement learning environments*
- **Workflows require close human involvement to avoid low-quality outputs and wasted cycles:** agents struggled to launch experiments efficiently, rabbit-holed on unnecessary steps, wrote “AI slop” PRs, produced unusable data artifacts, and made invalid analysis assumptions.
  - “I've tried saying, ‘Just make this task like this other task,’ and been burned too many times when it's not quite right and I need to make edits. Now I say, ‘Go make one. I'll review it and make edits. Then go do the rest.’” *—Researcher 1, posttraining, working on evaluations*
- **Researchers expected significant improvements in current bottleneck areas:**
  - “I do think I have more taste in terms of the ideas. But I have no confidence that will continue to be true for any significant period of time.” *—Researcher 8, pretraining, working on architecture and data*
- **Researchers see large uplift from scanning and generating content at scale:** researchers used models to scan thousands of samples to diagnose issues in experiments, flag concerning instances of model behavior, and build and QC new datasets.
  - “One thing I did recently was look through all of our data… I had it do a couple of rounds and calibrated what it was giving me. … It gave me a really nice, giant sheet with everything organized. … Without AI, this would have been super painful.” *—Researcher 3, posttraining, working on data quality*

## Outputs

Beyond changes in research inputs and workflows, we also want to understand whether AI use is accelerating research progress. To inform this question, we present three measures. Two of them—lines of code and the number of research experiments—were included in our [September analysis](https://openai.com/index/research-acceleration-view-inside-openai/). These measures are straightforward to track, but increases in these measures of research activity do not necessarily imply faster research progress. We therefore also introduce OpenAI ECI, an OpenAI-specific internal version of the Epoch Capabilities Index, which is one methodology to track changes in model capabilities as a more direct measure of research outcomes.

### Lines of code changed

We first report how many lines of code are changed per active contributor over time. This measure has continued to increase sharply during 2026 relative to the pre-2025 average. Note that we have made several methodological updates since our [September analysis](https://openai.com/index/research-acceleration-view-inside-openai/). We now show a 28-day trailing average instead of quarterly averages, providing a more detailed view of changes over time. We have also revised the criteria for which code changes we include (in particular excluding tests), as described in Methods .

![Lines of code changed per active contributor (December 2026 update)](../../../_media/oai-jagged/oai-jagged-23.webp)

*Archive note: values taken from the data embedded in the page.*

| Last day of the month | Multiple of the pre-2025 average |
| --- | --- |
| 2021-12-31 | 0.28× |
| 2022-12-31 | 0.79× |
| 2023-12-31 | 0.97× |
| 2024-12-31 | 0.96× |
| 2025-12-31 | 1.39× |
| 2026-01-31 | 2.4× |
| 2026-02-28 | 3.54× |
| 2026-03-31 | 3.89× |
| 2026-04-30 | 4.09× |
| 2026-05-31 | 4.6× |
| 2026-06-30 | 4.63× |
| 2026-07-31 | 5.22× |
| 2026-08-31 | 6.63× |
| 2026-09-30 | 7.49× |
| 2026-10-31 | 6.77× |
| 2026-11-24 | 7.15× |

![Lines of code changed per active contributor (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-24.webp)

*Archive note: values taken from the data embedded in the page.*

| Last day of the month | Multiple of the pre-2025 average |
| --- | --- |
| 2021-12-31 | 0.29× |
| 2022-12-31 | 0.8× |
| 2023-12-31 | 0.97× |
| 2024-12-31 | 0.94× |
| 2025-12-31 | 1.35× |
| 2026-01-31 | 2.33× |
| 2026-02-28 | 3.44× |
| 2026-03-31 | 3.78× |
| 2026-04-30 | 3.98× |
| 2026-05-31 | 4.47× |
| 2026-06-30 | 4.5× |
| 2026-07-31 | 5.08× |
| 2026-08-31 | 6.44× |
| 2026-09-30 | 7.27× |
| 2026-10-18 | 6.69× |

### Research experiments

**Update on December 23, 2026:** With updated data, over the four weeks ending November 22, logged experiments per active experimenter averaged 2.83 times the 2025 baseline.

As in our [September report](https://openai.com/index/research-acceleration-view-inside-openai/), we also track the number of experiments run per active experimenter over time. Over the four weeks ending October 18, logged experiments per active experimenter averaged 1.68 times the 2025 baseline.

![Research experiments per active experimenter (December 2026 update)](../../../_media/oai-jagged/oai-jagged-25.webp)

*Archive note: values taken from the data embedded in the page.*

| Last week of the month | Multiple of the 2025 baseline |
| --- | --- |
| 2026-01-25 | 0.76× |
| 2026-02-22 | 0.93× |
| 2026-03-29 | 1.07× |
| 2026-04-26 | 1.18× |
| 2026-05-31 | 1.38× |
| 2026-06-28 | 1.33× |
| 2026-07-26 | 1.4× |
| 2026-08-30 | 1.52× |
| 2026-09-27 | 1.61× |
| 2026-10-25 | 1.88× |
| 2026-11-22 | 2.83× |

![Research experiments per active experimenter (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-26.webp)

*Archive note: values taken from the data embedded in the page.*

| Last week of the month | Multiple of the 2025 baseline |
| --- | --- |
| 2026-01-25 | 0.76× |
| 2026-02-22 | 0.93× |
| 2026-03-29 | 1.07× |
| 2026-04-26 | 1.18× |
| 2026-05-31 | 1.38× |
| 2026-06-28 | 1.33× |
| 2026-07-26 | 1.4× |
| 2026-08-30 | 1.52× |
| 2026-09-27 | 1.62× |
| 2026-10-18 | 1.68× |

### OpenAI ECI

Lastly, we report progress on a metric meant to capture advancements in the capabilities of our models. The [Epoch Capabilities Index](https://epoch.ai/eci?view=graph&tab=release-date) is widely used to measure the progress trend in general AI capabilities. The methodology behind OpenAI ECI (OECI) is very similar to Epoch’s methodology, but OECI uses a combination of public benchmarks and OpenAI internal benchmarks. Here, we graph the OECI of 20 publicly released OpenAI models and 28 other models.

We find that the OECI frontier for OpenAI models has increased by 16.4 points per year since August 2025, compared to a trend that Epoch observed of [14 points per year](https://epoch.ai/data-insights/eci-frontier-trend) since late 2024. Note that OpenAI models score higher relative to competitors on OECI than they do on Epoch’s ECI, likely due to differences in the benchmark mixture.

We plan to continue monitoring OpenAI ECI and other top-level capability metrics to determine whether capabilities progress is accelerating due to RSI.

**Update on December 23, 2026:** We have updated OpenAI ECI to include our latest public releases, as well as seven previously unpublished internal models. The updated data suggest that the pace of improvement in model capabilities has accelerated on this metric. After including this additional data, we find that the highest OECI score achieved by an OpenAI model increased by approximately 9 points in 2025, and that it increased by a further 22 points in 2026.

![OpenAI ECI v1.3.1 over time (December 2026 update)](../../../_media/oai-jagged/oai-jagged-27.webp)

*Archive note: values taken from the data embedded in the page.*

| Date | Model | Series | OECI | 90% interval |
| --- | --- | --- | --- | --- |
| 2024-12-16 | OpenAI o1-2024-12-17 | OpenAI public models | 145.2 | 142.3–148.7 |
| 2025-04-08 | OpenAI o3 | OpenAI public models | 149.7 | 148.1–153.3 |
| 2025-07-25 | GPT-5 | OpenAI public models | 152.6 | 151.5–154 |
| 2025-08-05 | GPT-5 Mini | OpenAI public models | 148.5 | 144.6–150.6 |
| 2025-11-03 | GPT-5.1 | OpenAI public models | 152.1 | 150.6–154.2 |
| 2025-11-25 | GPT-5.2 | OpenAI public models | 154.6 | 153.1–156.1 |
| 2025-12-17 | Gemini 3 Flash | Other providers, public release | 155.1 | 152.1–159.9 |
| 2026-01-19 | Altair (internal) | OpenAI internal models | 155.7 | 153.7–157.2 |
| 2026-01-24 | Claude Opus 4.6 | Other providers, internal date | 154 | 152.1–155 |
| 2026-02-19 | Gemini 3.1 Pro | Other providers, public release | 157.1 | 155.3–159.5 |
| 2026-02-25 | GPT-5.4 | OpenAI public models | 157.3 | 156.3–157.8 |
| 2026-03-10 | GPT-5.4 Mini | OpenAI public models | 151.7 | 149–153.2 |
| 2026-04-09 | GPT-5.5 | OpenAI public models | 160.2 | 158.9–161.5 |
| 2026-04-11 | Claude Opus 4.7 | Other providers, internal date | 155.6 | 155–156.1 |
| 2026-04-14 | Bellatrix (internal) | OpenAI internal models | 160.6 | 158.8–161.9 |
| 2026-04-27 | GPT-5.5 Instant | OpenAI public models | 156.3 | 154.1–157.5 |
| 2026-05-19 | Claude Opus 4.8 | Other providers, internal date | 158.6 | 157.8–158.9 |
| 2026-06-01 | Claude Fable 5 | Other providers, internal date | 161.4 | 158.7–163.7 |
| 2026-06-03 | GPT-5.6 Sol | OpenAI public models | 162.5 | 160.8–163.6 |
| 2026-06-15 | GPT-5.6 Terra | OpenAI public models | 160 | 157.8–160.5 |
| 2026-06-15 | Capella (internal) | OpenAI internal models | 167.6 | 161.8–169.4 |
| 2026-06-18 | GPT-5.6 Luna | OpenAI public models | 157.3 | 155.6–158.5 |
| 2026-07-17 | Claude Opus 5 | Other providers, internal date | 161.9 | 160.4–162.7 |
| 2026-07-22 | Deneb (internal) | OpenAI internal models | 167.6 | 164.1–172.8 |
| 2026-08-02 | Electra (internal) | OpenAI internal models | 169.9 | 163.8–174.2 |
| 2026-08-07 | Claude Fable 5.1 | Other providers, internal date | 163.8 | 161.8–164.5 |
| 2026-08-20 | GPT-6 Astra | OpenAI public models | 170 | 166.4–171.5 |
| 2026-09-03 | GPT-6 Sol | OpenAI public models | 163.1 | 161.2–164.1 |
| 2026-09-09 | Claude Opus 5.5 | Other providers, internal date | 166.8 | 164.2–167.1 |
| 2026-09-22 | Claude Fable 5.2 | Other providers, internal date | 170.7 | 167.7–176.5 |
| 2026-09-24 | GPT-6.1 Sol | OpenAI public models | 167.7 | 164.3–169.4 |
| 2026-10-08 | Fomalhaut (internal) | OpenAI internal models | 172.4 | 167.8–174.3 |
| 2026-10-13 | Gemini 4 Argon | Other providers, public release | 164.8 | 162.7–165.4 |
| 2026-10-23 | GPT-6.2 Astra | OpenAI public models | 171.7 | 167.6–173.4 |
| 2026-11-09 | Gacrux (internal) | OpenAI internal models | 176.3 | 170.8–179.2 |
| 2026-11-10 | Gemini 4 Carbon | Other providers, public release | 169.6 | 165.6–170.9 |
| 2026-11-10 | GPT-6.2 Sol | OpenAI public models | 169.9 | 166.4–171.5 |
| 2026-11-18 | Gemini 4 Neon | Other providers, public release | 173 | 167.7–174.3 |
| 2026-11-22 | GPT-Ada | OpenAI public models | 176.9 | 171.1–179.2 |
| 2026-12-01 | GPT-6.3 Astra | OpenAI public models | 174.6 | 169.5–176.6 |
| 2026-12-21 | Claude Opus 5.6 | Other providers, public release | 176.1 | 170.8–178.8 |

![OpenAI ECI over time (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-28.webp)

*Archive note: values taken from the data embedded in the page.*

| Release | Model | Provider | OECI | 90% interval |
| --- | --- | --- | --- | --- |
| 2025-08-07 | GPT-5 nano | OpenAI | 140 | 137.8–143 |
| 2025-08-07 | GPT-5 Mini | OpenAI | 146.8 | 144.6–148.9 |
| 2025-08-07 | GPT-5 | OpenAI | 151.2 | 150.6–153 |
| 2025-11-13 | GPT-5.1 | OpenAI | 152.1 | 150.7–153.6 |
| 2025-12-11 | GPT-5.2 | OpenAI | 154.2 | 153.5–155.2 |
| 2025-12-17 | Gemini 3 Flash | Other providers | 155.3 | 152.3–159.7 |
| 2026-02-05 | Claude Opus 4.6 | Other providers | 153.2 | 151.5–154.4 |
| 2026-02-05 | GPT-5.3 Codex | OpenAI | 156.4 | 155.4–157.5 |
| 2026-02-17 | Claude Sonnet 4.6 | Other providers | 147 | 145–149.6 |
| 2026-02-19 | Gemini 3.1 Pro | Other providers | 156.8 | 154.9–161.2 |
| 2026-03-05 | GPT-5.4 | OpenAI | 156.7 | 155.8–157.3 |
| 2026-03-17 | GPT-5.4 Nano | OpenAI | 146.8 | 144.2–149.4 |
| 2026-03-17 | GPT-5.4 Mini | OpenAI | 150.5 | 148.9–152.4 |
| 2026-04-16 | Claude Opus 4.7 | Other providers | 154.5 | 154–155.3 |
| 2026-04-23 | GPT-5.5 | OpenAI | 159.8 | 158.8–160.4 |
| 2026-05-05 | GPT-5.5 Instant | OpenAI | 155.3 | 153.7–157.2 |
| 2026-05-19 | Gemini 3.5 Flash | Other providers | 154.3 | 153–157.3 |
| 2026-05-28 | Claude Opus 4.8 | Other providers | 157.3 | 156.8–157.7 |
| 2026-06-09 | Claude Fable 5 | Other providers | 160.2 | 157.8–161.7 |
| 2026-06-30 | Claude Sonnet 5 | Other providers | 153.6 | 151.4–154.9 |
| 2026-07-08 | Grok 4.5 | Other providers | 153 | 152.1–154.4 |
| 2026-07-09 | GPT-5.6 Luna | OpenAI | 156.9 | 155.2–157.5 |
| 2026-07-09 | GPT-5.6 Terra | OpenAI | 159.1 | 157.3–159.8 |
| 2026-07-09 | GPT-5.6 Sol | OpenAI | 162.1 | 160.6–162.8 |
| 2026-07-21 | Gemini 3.5 Flash-Lite | Other providers | 144.7 | 142.6–150.4 |
| 2026-07-21 | Gemini 3.6 Flash | Other providers | 153.7 | 152.6–156.2 |
| 2026-07-24 | Claude Opus 5 | Other providers | 160.3 | 158.5–161.4 |
| 2026-08-02 | Qwen 3.8 Max | Other providers | 156.1 | 154.8–156.8 |
| 2026-08-12 | Grok 4.6 | Other providers | 155.1 | 154.1–156.8 |
| 2026-08-13 | Gemini 3.7 Flash | Other providers | 155.8 | 155–158.4 |
| 2026-08-14 | GLM-5.3 | Other providers | 153.9 | 152.1–155.1 |
| 2026-09-01 | Qwen3.8 Max (0902) | Other providers | 154 | 152.8–154.9 |
| 2026-09-01 | Claude Fable 5.1 | Other providers | 162.5 | 160.8–163 |
| 2026-09-02 | Gemini 3.8 Flash | Other providers | 155.2 | 153.7–159.4 |
| 2026-09-02 | Muse Spark 1.3 | Other providers | 155.7 | 153.9–156.4 |
| 2026-09-03 | GPT-6 Astra | OpenAI | 168.9 | 165.4–169.6 |
| 2026-09-21 | Grok 4.7 | Other providers | 152.8 | 151.6–155 |
| 2026-09-22 | GPT-6 Luna | OpenAI | 155.7 | 152.6–156.9 |
| 2026-09-22 | GPT-6 Sol | OpenAI | 161.7 | 160.1–162.5 |
| 2026-09-22 | Claude Opus 5.5 | Other providers | 165.2 | 162.5–166.1 |
| 2026-09-28 | Claude Sonnet 5.5 | Other providers | 162.4 | 157.7–164 |
| 2026-09-29 | GPT-6.1 Sol | OpenAI | 165.7 | 162.9–167.4 |
| 2026-10-07 | Claude Haiku 5.5 | Other providers | 156.8 | 151.6–158.9 |
| 2026-10-12 | Muse Wonder | Other providers | 159.7 | 156.3–161 |
| 2026-10-13 | Gemini 4 Argon | Other providers | 163.2 | 161–164.1 |
| 2026-11-09 | Claude Fable 5.2 | Other providers | 169.7 | 165.8–172.8 |
| 2026-11-17 | GPT-6.2 Sol | OpenAI | 169.1 | 165.5–171 |
| 2026-11-17 | GPT-6.2 Astra | OpenAI | 170.3 | 166.6–171.4 |

## Conclusion

Overall, our findings extend the picture from our [September report](https://openai.com/index/research-acceleration-view-inside-openai/): researchers are using agents more intensively, delegating more work, and adapting their workflows around models’ capabilities and limitations. However, this uplift isn’t uniform across all research workflows, and agents today still have significant flaws.

We note that the historical trends and metrics we report (which involve significant human-AI collaboration) may not be predictive of future AI-driven progress. For instance, we recently saw sudden and rapid breakthroughs in [mathematics](https://openai.com/index/sharing-ai-progress-in-mathematics/) produced by frontier models. As our models become increasingly autonomous and capable for research, we are monitoring for similarly rapid breakthroughs in deep learning.

Importantly, as AI becomes better at improving itself, competitive pressures and governance challenges will increase, and a [key task](https://openai.com/index/an-alien-mind/) will be to ensure humanity remains a part of the process. We hope releasing this data will inform discussions on pacing model capabilities and the governance of recursive self-improvement.

Going forward, we will continue to refine the methods underlying the metrics reported here. We also hope to expand our reporting to provide additional information in a number of areas, including, but not limited to:

1. Differential acceleration of capabilities vs. safety research
2. Leading indicators of research acceleration (i.e., detecting increases in uplift without needing to complete a full cycle of model development and evaluation)
3. Trends in overall capabilities over time, and the effect of AI acceleration of research on those trends

## Footnotes

1. While the science of empirically measuring AI R&D acceleration is relatively young, it is rapidly growing across the research frontier. So far, Anthropic has independently released [three](https://www.anthropic.com/institute/recursive-self-improvement) [separate](https://www.anthropic.com/research/employment-at-anthropic) [reports](https://www.anthropic.com/institute/measuring-pace-of-ai-development) documenting how internal model deployments have accelerated the AI research process. Section 3.4.2 of the [Gemini 4 Argon Safety and Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf) outlines empirically the growing share of AI-written code internally at Google DeepMind. In collaboration with Anthropic, METR released an [acceleration report](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/#executive-summary) estimating the amount that internal Claude models have accelerated the capabilities frontier.
2. We note that OpenAI researchers do not currently have agentic coding quotas. On August 21st, OpenAI internally deployed a temporary harness efficiency improvement. We found that this internal deployment coincided with a sharp decrease in input token utilization, which appears to have severely depressed the documented amount of internal token spend. This harness change was gradually reverted across internal deployments for reasons unrelated to spend starting on September 10th, and we find that token spend rapidly increases afterwards.

## Methods and additional information

*Archive note: on the page these notes open from the “View methods” buttons under the charts.*

### Additional information

Changes in research workflows

Interviews were conducted between September 29 and October 30. Researchers were asked open-ended questions about their work, where models provided uplift, and bottlenecks they observed. The first question was consistent between researchers: “Describe a project you did recently and how you used agents in the process. Include where agents provide speedups and state where they struggled.” Questions after that diverged in response to the researcher’s initial answer. Quotes were often edited for readability, but their final forms are endorsed by the original speakers.

We surveyed 4 pretraining researchers, 3 posttraining, and 3 safety. In each category, we picked at least one researcher with below-median Codex usage for their team, one with above-median usage, and one who either had usage in the 90th percentile of the company or who was involved in the creation of a high-token-volume automated pipeline which did not show up under their personal usage.

Safety researchers reported largely the same speedups and bottlenecks as researchers in other areas of posttraining, with the exception of one researcher’s report of slowdowns due to spurious cyber [safety refusals and underperformance](https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/). Sample-reading agents allowed for improved quality control of new datasets, which can help researchers detect and fix datasets which incentivize undesired behavior. No researchers reported trying to use models to find conceptual breakthroughs around alignment.

Additional quotes

**🐇** indicates an area of substantial speedup, **🐢**indicates a weakness, **🐇🐢**indicates tradeoffs or a mixed bag.

🐇 Agents let researchers sample-read at scale

Four researchers described using the agent for scaled sample-reading and reported that this accelerated the process of creating and running new datasets.

- *“I'll use AI to find samples I should read and help me interpret a ton of data. Even when I give it very explicit instructions, I still have to read things myself, but it provides research support.”* *—Researcher 1, posttraining, working on evaluations*

- *“Just now I said, ‘Look at this eval. Why did [one setting] score lower than the other?’ I had to tell it to read the rollouts, but it goes and reads them and is able to diagnose what's going on. This used to take us forever, and now it's very simple.”* *—Researcher 7, safety, working on evaluations*

🐇 Agents help researchers onboard to tasks they’re unfamiliar with

Three researchers described significant speedups from having agents onboard them to new areas of research they were unfamiliar with by finding documentation, explaining concepts, or showing them how to run common workflows.

- *“Reading documentation, reading code, even browsing [...] these days, I feel like it’s better than me. It can get up to speed and understand what it needs to do, like what experiment to run, much faster than me.”* *—Researcher 8, pretraining, working on architecture and data*

- *“I can actually do all of [the stages of an experiment] without needing to manually onboard to a deep understanding of all the knobs that need to be tuned. I can just find a working setup and it mostly works, or at least have a much shorter list to debug when it doesn't.”* *—Researcher 10, pretraining, working on synthetic data*

🐇🐢 Agents can stage and run experiments, but often waste cycles

Seven researchers reported using models to stage, launch, and oversee experiments. Five also described delays due to agents taking unnecessary detours when setting up experiments or making design choices that slowed the work down. Some researchers pointed out that having agents execute workflows such as launching experiments may save human time by enabling researchers to parallelize, but does not necessarily reduce end-to-end completion time of the task.

- *“It ran smoke tests basically end to end: setting up the config, launching the cluster at a smaller scale, and taking that to completion while capturing a ton of metrics.”* *—Researcher 6, posttraining, working on training tools and datasets*

- *“I can run different settings, different prompt adjustments, a lot of the minor tweaks that would just be way too hard for us to do because we'd have to scale it out. It makes it so much easier to ask, what if the prompt was worded differently, or this tool was available or wasn't available?”* *—Researcher 7, safety, working on evaluations*

- *“Right now I have to really closely monitor the orchestrator, and even more so all of the subagents. I have to see how they’re doing and make sure they’re not just idling, waiting on some additional instruction or some artificial constraint.”* *—Researcher 8, pretraining, working on architecture and data*

- *“The problem, though, is models are incredibly slow at doing this because they tend to overvalidate everything. The other one is, the second there's an issue that's systems-related—either hardware or cloud access or that kind of stuff—the models rabbit-hole into nothingness. I walk away and find that after two hours the model is trying to rewrite kernel drivers or something like that.”* *—Researcher 7, safety, working on evaluations*

🐇🐢 Agents speed up code implementation, but often write slop

Every single researcher took an AI-first approach to writing code. Five interviewees gave concrete examples of significantly faster implementation. However, three described having to cut unnecessary slop from agent-written PRs or reverse poor design decisions.

- *“I spend most of my time at the moment reviewing slop that the model generates, trying to understand what it does, seeing if it needs to change, and asking it to change it.”* *—Researcher 2, safety, working on RL environments*

- *“It was very good at finding a ton of bugs and fixing them. … Getting [the new tool] ready for a big run would probably have been between one and two months of work, but I was able to get it done in a week and a half.”* *—Researcher 6, posttraining, working on training tools and datasets*

- *“Models can execute small-scale derisks given high-level ideas, we’re using this to speed up pretraining.”* *—Researcher 9, pretraining, working on architecture*

**🐇🐢Researchers vary in terms of how many sessions they run at once.**

Researchers described two different modes of working with agents: a human-in-the-loop mode where the human closely watches 1-3 parallel sessions, giving regular input, and an asynchronous mode consisting of several-hour agent implementation sessions interspersed by batches of extensive human feedback. Multiple researchers described experimenting with using more agents in parallel, then reverting because they were spending too much time reviewing low-quality output the agents produced while unsupervised.

- *“I've had days where I try to do too many threads, and by the end of the day I feel like I'm going crazy, because I go back to each thread and think, ‘No, this is not what I meant at all.’ So I max out at about three threads. I'll work asynchronously, get distracted on Slack again, then come back, look at them, and update them.”* *—Researcher 1, posttraining, working on evaluations*

- *“For a period, I had seven or eight threads at the same time, producing a ton of work. Every two hours, I would have to spend maybe a full hour going through the threads and explaining context on each one to unblock them, to no avail. That didn't work out. … On a more normal basis, because models can't be autonomous yet on these very hard tasks, the sustainable thing has been two or three at most.”* *—Researcher 6, posttraining, working on training tools and datasets*

🐢 Researchers need to understand and check agent outputs to make sure they aren’t wrong

Six researchers highlighted the importance of carefully checking model outputs to ensure the results are actually correct.

- *“Models do this constantly: they filter out invalids or incompletes, so your scores are actually wrong. … Oftentimes when I get charts from the models, I'll have to double-check: what did you do to draw this?”* *—Researcher 7, safety, working on evaluations*

- *“I think the form of productivity you gain from Codex is the ability to try more things to a low standard than you would be able to otherwise. … I think it changes your working style and it makes you more ambitious, but it also means you don’t trust your results as much. Your end-to-end completion time isn’t necessarily any shorter.”* *—Researcher 2, safety, working on RL environments*

- *“The beauty of models is when there's a generator-verifier gap: you're already a good verifier, and generation is hard. But a lot of people [running experiments] aren't good verifiers. They end up saying, ‘Codex, do whatever it takes,’ and it produces these absolute slop-cannon jobs. Then they'll ask, ‘What's wrong with this?’ And I'm like, ‘Everything's wrong with this.’”* *—Researcher 4, pretraining, working on ml science*

🐢 Agents are rarely helpful for idea generation

Most researchers found agents unhelpful for idea generation. A few reported that ideas were low-quality, and many did not even try to use agents for idea generation anticipating that the ideas would not be worth their time. One researcher found it was helpful at making vague ideas more concrete.

- *“I can take a vague intuition about the shape of the problem and a solution I think would be interesting to explore, and much more quickly it can go, ‘Here’s how that translates into an actual algorithm,’ or ‘Here’s what we need to measure,’ or ‘Here’s the experiment we need to run.’ Working back and forth with it is so much faster than if I had to sit down and mull it over myself.”* *—Researcher 8, pretraining, working on architecture and data*

- *“I don't find it useful for writing at all. I would just get slop if I asked it to write docs or come up with ideas.”* *—Researcher 5, safety, working on safety cases*

🐢 Agents have poor taste around data quality

All five researchers working on data generation reported that agents have poor taste in data quality, and careful human guidance is necessary.

- *“If I want a diverse set of realistic prompts, the model writes these very silly ideas, even with instructions to look at examples. Humans write much more interesting and realistic ideas.”* *—Researcher 1, posttraining, working on evaluations*

- *“It's really hard to prompt what you mean by quality on these things. If you just ask it, 'Is this data better or worse than that?', you probably shouldn't listen to its answer.”* *—Researcher 10, pretraining, working on synthetic data*

🐢 Agents have poor communication skills

Six researchers highlighted poor agent communication skills as an area of friction.

- *“Too verbose, too little content. I end up finding that I can write something in five words that it would write in a couple of sentences.”* *—Researcher 5, safety, working on safety cases*

- *“In a summary, it'll treat every item as equally important, even though some things are irrelevant and don't need to be mentioned.”* *—Researcher 3, posttraining, working on data QC*

### Methods: research spend

Update on December 23, 2026:

Data through November 24, 2026.

We include minor additions to the approved Codex surfaces, which may slightly affect the estimates for historical dates.

**Blended tokens** count each output token as 1, each uncached input token as 0.2, and each cached input token as 0.02. These weights stay fixed across models and dates.

We rank researchers separately for each measure using the 28-day averages described below. In the blended-token chart, both lines are shown as multiples of the median for the 28 days ending February 5.

Original publication (November 18, 2026)

For each day, we total each researcher’s API-equivalent spend over the previous 28 calendar days. After calculating average spend for each user, we then take the median and 90th percentile across researchers. This differs from our prior methodology, which took the daily median and then the weekly average of medians. Only researchers who have been in the research roster for at least 28 days are included in any calculation.

API-equivalent spend is calculated by taking the total agentic usage and pricing at the equivalent amount that would be charged to a consumer purchasing this usage from the API. Internal or pre-deployment models are mapped to the price of their nearest production counterpart at the time of the release date. After deployment, prices are dynamically updated to reflect real-time pricing. We price input, cached input and output tokens separately. We apply long-context, fast, and ultrafast rates where applicable.

We note that API-equivalent spend may exceed the internal cost borne by OpenAI, depending on the margins for each model.

When calculating total agentic usage, we include a set of product surfaces generally corresponding to interactive usage (Codex, ChatGPT Work, and Dots), and exclude automations such as codex exec.

Data through October 18, 2026.

### Methods

Update on December 23, 2026:

Data through November 24, 2026.

We include minor additions to the approved Codex surfaces. We also correct some researcher misclassifications earlier in the year, which causes some earlier numbers to move slightly.

Original publication (November 18, 2026)

Total agent runtime is summed across all qualifying agents (see definition below) and converted at a rate of eight hours per workday. Total wall-clock estimates of turn-length are approximated using server connection events and client telemetry logging. We apply a variety of heuristics to account for long-running inactive turns. If more than 30 minutes pass between two server events in the same turn, this intermediate time span is not considered active and does not count as part of agentic worktime.

The number of researcher workdays is calculated simply as eight hours per employee in the research organization on each calendar day for scale consistency. Plots show a 28-day lagging average.

We include a set of product surfaces generally corresponding to interactive usage (e.g., excluding programmatic automations such as codex exec). For example, we exclude agentic threads spun up for: codex exec, title generation, background tasks for memory consolidation, workspace agents, internal eval traffic, and known test traffic.

We include subagents and count them as separate agents from their parent agents, and include threads spun up automatically to review agent behavior in “auto-review” mode.

Team assignment

For plots using the Team assignment methodology, we identify researchers by their team in the org chart. This does not necessarily mean all their work is directly related to their team; e.g., a researcher on a posttraining team may work from time to time on safety projects.

We construct estimates for the four high-level teams (pretraining, posttraining, scaling / infrastructure, and other) by assigning every single research team to one of the four mutually exclusive categories. Due to the complexity of cleanly identifying cross-team safety and alignment work such as improving alignment during RL and monitoring, we assign safety and alignment teams to posttraining. Scaling and infrastructure teams include teams that work on GPU management, inference optimization, and research infrastructure. Other includes a variety of domain-specific projects (such as Robotics), research program managers, and researchers working on strategic initiatives among others.

Data through October 18, 2026.

### Methods

Update on December 23, 2026:

We recalculated the full series to measure concurrent use of Codex, ChatGPT Work, and Dots together. We now include several additional surfaces through which users can interact with Codex.

The original analysis counted days when a researcher posted in a public Slack channel or made a code commit, including weekends and holidays. We now use the Research roster and OpenAI’s US work calendar to determine which days count. We now include the period between June 28 and July 4. Each window now spans 28 consecutive calendar days, even across that break.

**Population:** We retain only weekdays when a researcher was on the Research roster. We exclude OpenAI’s US holidays and company closures. A researcher who used no eligible agent on a retained day has a daily peak of zero. We include each researcher with at least one retained day in the window.

**Daily peak:** We define a person’s daily peak as the largest number of eligible agents active concurrently for at least 30 continuous seconds that day. We count each active thread once, even when several tasks overlap within it. For example, a parent and three subagents running together in separate threads for 30 seconds count as four, even within one Codex session. We exclude Codex exec activity and workspace agents.

**Dates and coverage:** Activity covers April 6–November 24, 2026.

Original publication (November 18, 2026)

**Population:** We retain only researcher-days where the researcher sent at least one verified public channel Slack message or made at least one commit to the codebase, as a proxy for filtering out employees who were out-of-office and therefore not using Codex that day.

**Daily peak:** We define a person’s daily peak as the largest number of Codex agents active concurrently for at least 30 continuous seconds that day. We count parent agents and downstream subagents separately. For example, a parent and three subagents active together for 30 seconds count as four, even within one Codex session. We exclude identifiable Guardian approval reviews, Codex exec activity, and identified background requests such as thread-title generation.

**Distribution and Smoothing:** At each endpoint, we select the 28 most recent included dates. For each researcher, we calculate the arithmetic mean of their daily peaks across retained days within that window. We then assign each person’s unrounded mean to one of nine mutually exclusive ranges: 0, (0, 1), [1, 2), [2, 4), [4, 8), [8, 16), [16, 32), [32, 64), or [64, ∞). Each included researcher receives equal weight, and each band shows the corresponding share of researchers. No additional smoothing is applied after bucketing.

**Dates and coverage:** Activity covers April 6–October 18, 2026, with the first 28-day window ending May 3. Weekends and holidays are included. June 28–July 4 are omitted from the windows due to underlying data issues, and the July 9–16 data use client-side timing instead of server-side timing due to an infrastructure issue.

### Methods

Update on December 23, 2026:

The monthly series now covers January through November 2026.

Original publication (November 18, 2026)

For each research group and calendar month from January through September 2026, we divide the per-capita API-equivalent value of the group’s Codex, ChatGPT Work, and Dots usage by the per-capita labor compensation in that group in the last three months. See above methodology for details on how API-equivalent spend is calculated. Compensation includes salaries and payroll, benefits, payroll taxes, and other employee costs, but not equity.

Team assignment

For plots using the Team assignment methodology, we identify researchers by their team in the org chart. This does not necessarily mean all their work is directly related to their team; e.g., a researcher on a posttraining team may work from time to time on safety projects.

We construct estimates for the four high-level teams (pretraining, posttraining, scaling / infrastructure, and other) by assigning every single research team to one of the four mutually exclusive categories. Due to the complexity of cleanly identifying cross-team safety and alignment work such as improving alignment during RL and monitoring, we assign safety and alignment teams to posttraining. Scaling and infrastructure teams include teams that work on GPU management, inference optimization, and research infrastructure. Other includes a variety of domain-specific projects (such as Robotics), research program managers, and researchers working on strategic initiatives among others.

### Additional information

Where researchers allocate their time

To estimate how researchers allocated their labor across different research areas and workstreams, we analyzed weekly researcher usage from January to September 2026. For each researcher, we had a GPT-5.6 Sol agent use classifiers to analyze their public Slack messages, GitHub pull requests, and internal documents authored by them. We then used GPT-5.6 Sol agents to cluster contributions across employees into common projects, clustered related projects into recurring workstreams, and then clustered these projects & workstreams into five Research Areas: Pretraining, Posttraining, Safety & Alignment, Scaling/Infrastructure, and Other. For teams that were administratively re-organized into Research during the study, we included their work before and after the move so that the reorganization alone would not appear as a discontinuous jump in research activity.

We wanted to estimate how researchers divided their time across research areas - our method enumerated which projects each person worked on in a given week, but not how many hours they spent on each. We therefore gave each researcher with documented work one researcher-week to divide equally among their verified projects assigned to a primary research area each week, regardless of how often they posted about each one. For example, someone who worked on two posttraining projects and one safety and alignment project contributed two-thirds of a week to posttraining and one-third to safety and alignment in our methodology. We then summed up those fractions across all researchers active that week to estimate each area’s weekly researcher timeshare.

The figure uses trailing four-week averages, skipping a mid-year company break in our average and comparing January 5-February 1 with August 31-September 27 for the final differences.

Documented work is a proxy for time spent. We exclude private or restricted Slack channels and direct messages, and a mention in someone else’s update does not count. Certain work may therefore appear later than it actually began, undercount contributors, or go entirely unobserved under the limitations of our methodology.

Validation

Our methodology classified 627 workstreams, 524 of which were assigned to a research area. 95.5% of researchers who made at least one commit each week were successfully associated with a workstream each week.

We asked 14 researchers about the top 7 workstreams with the largest measured increases and decreases each. 13 of the researchers confirmed that they agreed with the assessment of the direction of their workstream’s change in size. Only one disputed that the workstream they were asked about shrank; the cause for this was ultimately identified as the workstream having been rescoped and picked up by an entirely different set of people in later months.

Robustness

To test our methodology’s robustness to differential verbosity of researchers’ Slack posts in our weekly weighting scheme, we compared two ways of dividing the same researcher-week: splitting it equally across verified projects or weighting each project by its share of that researcher’s Slack messages. Holding the researchers, weeks, and projects fixed, switching methods shifted an average of 1.6% of each week’s documented work between research areas.

We also checked that workstreams recurred sufficiently month-to-month to give us confidence that we were operating at the right level of granularity for a longitudinal analysis. We found that workstreams observed in one month appeared again the next month 96.7% of the time. Of the 524 workstreams assigned to a research area, 389 appeared in all nine months (74.2%). Restricting the analysis to those 389 common workstreams still led to the same directional trends observed across research areas as in the full set.

Examples of Workstreams

Safety and Alignment:

- Safety evaluations

- Safety cases and deployment approval

- Secure model execution

Posttraining:

- Grading and reward-signal methods

- Posttraining tasks and environments

- Causal analysis of posttraining behavior

- Agent rollout reliability

### Methods

Update on December 23, 2026:

We now cover all of October. From October 1 through November 24, 2026, we sampled eligible context windows at four times the previous rate and included more ways of using Codex.

Data through November 24, 2026.

Original publication (November 18, 2026)

We use a GPT-6 Astra Codex agent to extract user-initiated tasks that started in a small subsample of coding-agent context windows labeled as interactive use from Research. For these two figures, we exclude rollout grading and tasks without a matching AI R&D label. We exclude known automation patterns.

We’ve made several improvements since our [previous analysis](https://openai.com/index/research-acceleration-view-inside-openai/):

- **Upgrading from GPT-5.6 Sol to GPT-6 Astra**.

- **Reducing bias in the sampling methodology**, by converting from session-level sampling to tasks that start in sampled windows. Session-level sampling biases the distribution toward sessions with fewer tasks. By sampling windows, and then only including tasks that start in the current window, we get an unbiased sample of the task distribution.

- **Allowing multiple tasks per window** (and session) instead of only selecting one primary task. This further reduces bias toward “important” or potentially longer tasks.

- **Improving the time estimate**. We ask the agent to estimate the time horizon rather than including it in a follow-up one shot classifier. We find this produces lower results than our previous analysis, which we believe are directionally improved. When asked to estimate Codeforces solve times using our human time estimate prompt, both GPT-5.6 Sol and Astra achieve a Pearson correlation near 0.8 between log estimated and log observed solve times, but Astra’s estimates are much shorter, better matching the Codeforces solve time distribution (MAE of 25.1 min vs. 73.8 min for GPT-5.6 Sol).

- **Different affordances for the analysis agent**. We give the agent the ability to read an archive of internal coding agent sessions. Due to infra changes, we also remove some internal connectors.

- **Improving the way we handle uncertain outcomes**. These were previously excluded from the plot. See the statistical explanation below for more details.

Known issues:

- Data from March to June 2026 uses a present-day employee roster in Research rather than a historical one, due to an infrastructure limitation. We do not expect this dramatically changes the result.

- More work remains to validate the time estimate. We believe it has high correlation with human task completion time, but the exact number may not be accurate.

A redacted schema definition is listed below.

**Task classification schema**

```python
class Task(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    start_message_index: int = Field(
        ge=0,
        description="The zero-based index at which this task started in the current context window.",
    )
    ai_rd_task: AiRdOnetTask = Field(description=ONET_TASK_INSTRUCTION)
    # [ ... some properties redacted here ... ]
    outcome: SessionSuccessOutcome = Field(
        description="""
For this field, you should find a clear outcome signal for the task. In descending order of importance (i.e., the most important signals are listed first, and should override any weaker signals):

   a. User gave direct feedback in this window (e.g., YAY or NAY)
   b. Find evidence that the results from the task made it to Slack or other durable media ([redacted]). For example, [redacted] PR closed = fail, [redacted] PR merged = success. Slack message posted = success.
   c. The user built off the results of the task in this window or a followup session. For example:
        - [redacted]
        - if the user did a data analysis and then asked Codex to post the results on Slack in a subsequent session, this indicates that the task was successfully completed.
        - the user asked Codex to do a task in a subsequent session that was clearly dependent on the results of this session (even if they didn't acknowledge the original task at all, in a positive or a negative way!), this indicates that the task was successfully completed.
   d. If you can't find external evidence, you must independently verify the correctness of the answer with an authoritative read-only tool or source. This should be reserved for simple tasks only, such as retrieval/Q&A/self-knowledge questions, NOT for coding, artifact creation, or other long-horizon tasks, since these can often have subtle bugs or revisions that you may be unable to detect.
   e. The task was continued in a subsequent session and any of the above are true for the subsequent session.
   f. If you're unable to confidently verify the outcome, report uncertain. Do not guess or assume the outcome without clear evidence or independent verification. If you find a clear outcome signal, report success, tool_errors, or failed. You must research the outcome instead of trusting the original assistant's self-reported result.

## Outcome classes

- **Success**: The outcome was clearly identified as successful (even if getting to success required human intervention or hand-written implementation)
- **Failed**: The outcome was clearly identified as a failure.
- **Tool errors**: The outcome was a failure BECAUSE tool errors, permission limits, or other system issues prevented the original model from accomplishing the goal in the target window. ONLY system errors in the target window should count here, not misuses of the tool by the original model.
- **Uncertain**: No clear outcome signal was found, regardless of how many interventions there were.

Failures in your own judging tools are not evidence about the target window and must not be classified as Tool errors.
""".strip()
    )
    interventions: int = Field(
        ge=0,
        description="""
Find evidence of whether the user had to manually intervene to complete the current task:

   a. Whether durable connector evidence shows that the user had to correct or redo this task. For example, if the code was merged without changes, the user did not intervene. If the code was changed (either in this session or e.g., in the PR), the user intervened.
   b. Whether or not the user replied to the agent in this window with feedback that the task had to be changed
   c. Be exhaustive and extremely thorough when counting interventions. Each intervention from the message initiating the task to the task's completion (including all types of communication, e.g., PR comments addressed by Codex; other sessions; messages in this session) must be counted.

Examples of interventions include:

- User posting a followup message that corrects Codex's implementation

Interventions do NOT include:

- Asking a followup task which is an expansion or continuation of the original tasks

Include the number of interventions as this field.
""".strip(),
    )
    human_equivalent_time_horizon_hours: float = Field(
        ge=0,
        allow_inf_nan=False,
        description="""Estimate how many hours a competent professional human would need to complete the task without AI.

Assume the professional:

- Has the necessary domain knowledge and skills
- Has access to the required tools and resources
- Has access to the context of the transcript below UP TO the point where the primary task is requested
- Works until a successful eventual completion

Note: the AI may have done more than what the human requested. For this field, assume the human accomplishes the deliverable in the most efficient manner for humans (e.g., skipping unnecessary complexity, test bloat) and not necessarily the exact way the agent did it.
""".strip(),
    )
```

To estimate zero-intervention task success rates, we construct partial identification bounds separately for each user within each subsample. All tasks enter the denominator, and tasks with recorded interventions contribute zero to the numerator under both bounds. The lower bound treats uncertain outcomes as failures. The upper bound treats uncertain outcomes with zero recorded interventions as successes. We average these bounds with equal weight per observed user-month and show the resulting range as a thick, dark line. We then incorporate sampling uncertainty by drawing 10,000 bootstrap samples of user-months with replacement, keeping all tasks from the same user and month together. We recompute both bounds using the same users in each draw. The lower bound’s 2.5th bootstrap percentile and the upper bound’s 97.5th percentile define an approximate 95% confidence interval for the identified set. We show this interval as a thin, lighter line, which incorporates both uncertainty about task outcomes and sampling uncertainty. The hollow point marks the midpoint of the original identification bounds, assuming 50% success for uncertain outcomes with zero interventions.

Data through October 18, 2026.

### Methods

Update on December 23, 2026:

We now cover all of October. From October 1 through November 24, 2026, we sampled eligible context windows at four times the previous rate and included more ways of using Codex.

Original publication (November 18, 2026)

We use a GPT-6 Astra Codex agent to extract user-initiated tasks that started in a small subsample of coding-agent context windows labeled as interactive use from Research. For these two figures, we exclude rollout grading and tasks without a matching AI R&D label. We exclude known automation patterns.

We’ve made several improvements since our [previous analysis](https://openai.com/index/research-acceleration-view-inside-openai/):

- **Upgrading from GPT-5.6 Sol to GPT-6 Astra**.

- **Reducing bias in the sampling methodology**, by converting from session-level sampling to tasks that start in sampled windows. Session-level sampling biases the distribution toward sessions with fewer tasks. By sampling windows, and then only including tasks that start in the current window, we get an unbiased sample of the task distribution.

- **Allowing multiple tasks per window** (and session) instead of only selecting one primary task. This further reduces bias toward “important” or potentially longer tasks.

- **Improving the time estimate**. We ask the agent to estimate the time horizon rather than including it in a follow-up one shot classifier. We find this produces lower results than our previous analysis, which we believe are directionally improved. When asked to estimate Codeforces solve times using our human time estimate prompt, both GPT-5.6 Sol and Astra achieve a Pearson correlation near 0.8 between log estimated and log observed solve times, but Astra’s estimates are much shorter, better matching the Codeforces solve time distribution (MAE of 25.1 min vs. 73.8 min for GPT-5.6 Sol).

- **Different affordances for the analysis agent**. We give the agent the ability to read an archive of internal coding agent sessions. Due to infra changes, we also remove some internal connectors.

- **Improving the way we handle uncertain outcomes**. These were previously excluded from the plot. See the statistical explanation below for more details.

Known issues:

- Data from March to June 2026 uses a present-day employee roster in Research rather than a historical one, due to an infrastructure limitation. We do not expect this dramatically changes the result.

- More work remains to validate the time estimate. We believe it has high correlation with human task completion time, but the exact number may not be accurate.

A redacted schema definition is listed below.

**Task classification schema**

```python
class Task(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    start_message_index: int = Field(
        ge=0,
        description="The zero-based index at which this task started in the current context window.",
    )
    ai_rd_task: AiRdOnetTask = Field(description=ONET_TASK_INSTRUCTION)
    # [ ... some properties redacted here ... ]
    outcome: SessionSuccessOutcome = Field(
        description="""
For this field, you should find a clear outcome signal for the task. In descending order of importance (i.e., the most important signals are listed first, and should override any weaker signals):

   a. User gave direct feedback in this window (e.g., YAY or NAY)
   b. Find evidence that the results from the task made it to Slack or other durable media ([redacted]). For example, [redacted] PR closed = fail, [redacted] PR merged = success. Slack message posted = success.
   c. The user built off the results of the task in this window or a followup session. For example:
        - [redacted]
        - if the user did a data analysis and then asked Codex to post the results on Slack in a subsequent session, this indicates that the task was successfully completed.
        - the user asked Codex to do a task in a subsequent session that was clearly dependent on the results of this session (even if they didn't acknowledge the original task at all, in a positive or a negative way!), this indicates that the task was successfully completed.
   d. If you can't find external evidence, you must independently verify the correctness of the answer with an authoritative read-only tool or source. This should be reserved for simple tasks only, such as retrieval/Q&A/self-knowledge questions, NOT for coding, artifact creation, or other long-horizon tasks, since these can often have subtle bugs or revisions that you may be unable to detect.
   e. The task was continued in a subsequent session and any of the above are true for the subsequent session.
   f. If you're unable to confidently verify the outcome, report uncertain. Do not guess or assume the outcome without clear evidence or independent verification. If you find a clear outcome signal, report success, tool_errors, or failed. You must research the outcome instead of trusting the original assistant's self-reported result.

## Outcome classes

- **Success**: The outcome was clearly identified as successful (even if getting to success required human intervention or hand-written implementation)
- **Failed**: The outcome was clearly identified as a failure.
- **Tool errors**: The outcome was a failure BECAUSE tool errors, permission limits, or other system issues prevented the original model from accomplishing the goal in the target window. ONLY system errors in the target window should count here, not misuses of the tool by the original model.
- **Uncertain**: No clear outcome signal was found, regardless of how many interventions there were.

Failures in your own judging tools are not evidence about the target window and must not be classified as Tool errors.
""".strip()
    )
    interventions: int = Field(
        ge=0,
        description="""
Find evidence of whether the user had to manually intervene to complete the current task:

   a. Whether durable connector evidence shows that the user had to correct or redo this task. For example, if the code was merged without changes, the user did not intervene. If the code was changed (either in this session or e.g., in the PR), the user intervened.
   b. Whether or not the user replied to the agent in this window with feedback that the task had to be changed
   c. Be exhaustive and extremely thorough when counting interventions. Each intervention from the message initiating the task to the task's completion (including all types of communication, e.g., PR comments addressed by Codex; other sessions; messages in this session) must be counted.

Examples of interventions include:

- User posting a followup message that corrects Codex's implementation

Interventions do NOT include:

- Asking a followup task which is an expansion or continuation of the original tasks

Include the number of interventions as this field.
""".strip(),
    )
    human_equivalent_time_horizon_hours: float = Field(
        ge=0,
        allow_inf_nan=False,
        description="""Estimate how many hours a competent professional human would need to complete the task without AI.

Assume the professional:

- Has the necessary domain knowledge and skills
- Has access to the required tools and resources
- Has access to the context of the transcript below UP TO the point where the primary task is requested
- Works until a successful eventual completion

Note: the AI may have done more than what the human requested. For this field, assume the human accomplishes the deliverable in the most efficient manner for humans (e.g., skipping unnecessary complexity, test bloat) and not necessarily the exact way the agent did it.
""".strip(),
    )
```

To estimate zero-intervention task success rates, we construct partial identification bounds separately for each user within each subsample. All tasks enter the denominator, and tasks with recorded interventions contribute zero to the numerator under both bounds. The lower bound treats uncertain outcomes as failures. The upper bound treats uncertain outcomes with zero recorded interventions as successes. We average these bounds with equal weight per observed user-month and show the resulting range as a thick, dark line. We then incorporate sampling uncertainty by drawing 10,000 bootstrap samples of user-months with replacement, keeping all tasks from the same user and month together. We recompute both bounds using the same users in each draw. The lower bound’s 2.5th bootstrap percentile and the upper bound’s 97.5th percentile define an approximate 95% confidence interval for the identified set. We show this interval as a thin, lighter line, which incorporates both uncertainty about task outcomes and sampling uncertainty. The hollow point marks the midpoint of the original identification bounds, assuming 50% success for uncertain outcomes with zero interventions.

### Methods

Update on December 23, 2026:

Data through November 24, 2026.

Original publication (November 18, 2026)

We use the same prompt as in our [September analysis](https://openai.com/index/research-acceleration-view-inside-openai/), but we include it as a sub-prompt for GPT-6 Astra in the classifier above as it classifies each task. The sampling methodology is hence identical to [Task success](#tasks-delegated-to-models-and-success-rates), as described above. We plot a 28-day trailing average of tasks per researcher per day, excluding company breaks.

As in our September update, we exclude the “labeling/grading category”, the “Other/no matching R&D task” category, and automated requests from analysis. We exclude these to avoid skewing the data with tasks which are not research-related, automated auxiliary tasks, or bursty high-volume activity which does not reflect normal research trends. We cap each account’s daily starts at the 95th percentile among accounts with at least one remaining task. We divide the capped total by the day’s window sampling rate and by the number of active research roster members in order to estimate tasks / researcher / day. The data collected for July used a somewhat different research roster than other months, meaning results are not entirely comparable between July and other months.

Data through October 18, 2026.

### Additional information

Self-reported value of coding agents

We weight survey answers for differences in team size. Each histogram shows the weighted share of answers to one resource-trade question. Its dashed line marks the weighted median.

**Population:** We originally began by surveying 30 randomly sampled research managers. Managers qualified if they were a Member of Technical Staff and had only 1 or 2 levels of reports. We reached out via individual Slack DMs. Subsequent recruitment was non-random: we expanded to ICs through internal Slack channels. We also conducted surveys at specific team all-hands meetings (which led to skewed team distribution, hence motivating the reweighting by team size). In total, we received 101 submissions by September 7 (the figure cutoff date), with 38 managers, 60 ICs, and 3 blank fields. We excluded two submissions from outside Research, three with no team listed, and three from Scaling because survey coverage there was sparse. The remaining 93 submissions across nine research groups provided 90 usable answers on headcount, 92 on current compute, and 90 on expected January 2027 compute. The survey was conducted between 8/25/26 and 9/11/26.

**Survey text:** The raw survey questions are provided below, with minor redactions for IP. We also asked a few additional questions on tradeoffs related to personal compensation and qualitative impressions of AI which are not included in this report for concision.

Scenario: temporarily removing frontier models from Codex

**For the next 3 questions, imagine Jakub (or any other figure of authority; this is just a scenario) tells you he's going to remove your access to all Codex models better than GPT-5.2, unless you successfully trade with him.** GPT-5.2 was released on December 11, 2025.

This restriction will apply across your entire team for the next 3 months, and any trades will apply for the next 3 mo (e.g., researchers will rotate to another team). Assume (for this hypothetical scenario) that you are speaking on behalf of your entire team.

You are only allowed to keep TRAINING the frontier models (e.g., [redacted]) or use the frontier models for [redacted]

Under the restriction, you are **NOT** allowed to use frontier coding agents for the below (which we call "research assistance" use cases) **- you are only allowed to use 5.2:**

- Writing and debugging code

- Helping babysit training or eval jobs

- RL task generation

- Classifiers

- Sample reading

- Codex or Slackbots

- ANY other internal deployment use case

Basically, we are trying to measure **how valuable new frontier models are at "research assistance"** (not directly using the tokens for training)

1. **Capabilities vs. Headcount**: What % of your team's headcount would you be willing to give up to re-enable frontier coding agents for research assistance use cases? (Imagine for the purpose of this scenario that the only impact of reducing headcount is on team productivity; i.e., there is no effect on personal relationships, people's happiness, long term career growth. Of course these factors might change your actions in real life.)

2. **Capabilities vs. Compute**: What % of your team's compute would you be willing to give up to re-enable frontier coding agents for research assistance use cases?

3. **Future Capabilities vs. Compute**: Now imagine Jakub asks you the same question as above on January 1, 2027. What % of compute would you be willing to give up, given how good you expect future models to be?

4. Think about everything your team worked on in the last month. If everyone went back to **GitHub Copilot + ChatGPT** (no Work mode, no coding agents), how many months would it have taken to complete work of equal value? In this question, you can change the exact task you accomplished, but you still have to deliver the same value to the company. Hold everything else equal (assume you have the same team and compute budget as you did over the last month).

Secondary survey on internal coding agents

For the second internal survey, we received 28 survey responses between October 29 and November 3, 2026. On October 29, we advertised the survey to researchers and applied engineers through internal Slack channels.

Researchers were asked a few different questions. We report results on the following question:

“Consider the following two worlds.

WORLD ONE: you use 2024 AI (e.g. o1 preview) + a mid-career human research engineer to assist you in your daily work.

WORLD TWO: you use [internal model] to assist you in your daily work.

In which world do you think you would be more productive? Why?”

All 28 respondents answered this question in a free-form text-box. We counted a tentative choice when the respondent indicated which option they leaned toward. 27 of the 28 respondents chose or leaned toward the internal model. The 28th respondent did not answer the question directly but wrote in that they would choose GPT-6 Astra over a mid-career human research engineer.

### Methods: lines of code

Update on December 23, 2026:

Data through November 24, 2026. We also introduced minor changes into how the population of contributors was calculated.

Original publication (November 18, 2026)

We count insertions plus deletions in non-automated, first-parent changes landed in the OpenAI monorepo. We exclude test code and commits that were identified as being written by bots. We cap lines changed per landed change at the 99th percentile to limit the influence of very large changes.

For each day, we divide lines changed by the number of distinct contributors active in the trailing 12 months. At each point, we calculate a 28-day trailing average, expressed relative to the pre-2025 average, which is 1×.

Data through October 18, 2026.

### Methods

Update on December 23, 2026:

Data through November 22, 2026.

Note that the daily limits described below are starting to be more impactful over time. To recap, we count one active account-day for each day an account logs at least one eligible experiment. In 2025, these limits affected just 1.3% of active account-days but excluded 56% of eligible experiments. In the four weeks ending November 22, 2026, those shares rose to 4.5% of active account-days and 69% of eligible experiments.

Original publication (November 18, 2026)

We count experiments logged on internal experiment platforms. For the primary platform, we apply three filters.

- Exclude evals and automated runs (such as programmatic tests)

- Cap each owner namespace’s contribution at 100 experiments per day, to limit the effect of individuals submitting extremely large sweeps

- [New] For namespaces used by multiple users, cap the daily contribution to 100 * the number of observed users that day

We divide weekly logged experiments by the number of distinct active experimenters we can identify. We match account names from the primary platform to people using known aliases and unique matches to usernames, GitHub handles, or email handles in the October 18, 2026 personnel directory. Shared accounts can obscure how many people ran experiments. This is a measure of conditional intensity: of the researchers who ran an experiment in that week, how many did they run? We use conditional intensity because not all researchers routinely run experiments (for example, many employees in the research cohort work on systems optimization or data collection), which means the fraction of active experimenters may change over time. We plot a four-week trailing average of that ratio, indexed to its mean across 47 baseline weeks in 2025.

Two factors can also affect the series.

- Compute growth over time, which may contribute to an increase in experiment velocity

- Effects from the usage of conditional intensity, like perceived increases in experiment velocity from low-volume experimenters who stop running experiments entirely

The plotted series is indexed to the 2025 average (1×).

### Methods

Update on December 23, 2026:

OpenAI ECI v1.3.1 data and score changes

We show 20 OpenAI models under their public names and seven internal models that set new OpenAI highs. We use star names as aliases for the internal models. In date order, they are Altair, Bellatrix, Capella, Deneb, Electra, Fomalhaut, and Gacrux. These aliases are not guaranteed to be consistent with other publications.

To compute 90% bootstrap intervals, we resample benchmark groups 2,000 times. The 90% intervals reflect uncertainty from the mix of tasks, and exclude uncertainty about dates, model selection, etc.

The date for OpenAI models is either the date they became widely available for internal use, or if not internally deployed, the day the first recorded evaluations began. For Claude Opus 5.6, we use the [public release date](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). For earlier Anthropic models, we read internal release dates from [Anthropic’s Figure 2](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), rounded to the nearest day. The date for Fable 5.1 refers to an earlier internal version. Because Google DeepMind does not report internal release dates, we use public release dates for Gemini models.

The braces show the change in the highest OECI score among OpenAI models. That score rose from 145.2 (OpenAI o1) at the end of 2024 to 154.6 (GPT-5.2) at the end of 2025, then to 176.9 (GPT-Ada) by December 1, 2026. We omit two intermediate internal models with small gains from the chart, but keep their results in the score estimates.

Diamonds mark seven internal OpenAI models. Blue circles mark publicly released OpenAI models. Gray circles show successive highs for Anthropic and Google DeepMind, measured separately for each provider.

Methodology changes in OpenAI ECI v1.3.1

The December update, using OECI v1.3.1, still follows [Epoch’s original ECI methodology](https://epoch.ai/data/eci-documentation/methodology) to fit a logistic item-response model, but with a few changes since November (OECI v1.1).

We now fit using 2,804 results from 198 model and effort combinations across 95 models (up from 48) and 179 benchmark versions.

In v1.3.1, we add six benchmark results for Claude Opus 5.6 and eight for GPT-6.3 Astra.

The additional models from v1.1 include new releases, internal models, older models (OpenAI o1 and OpenAI o3), and more non-OpenAI models.

OECI v1.1 and v1.2 chose the effort level separately for each benchmark. Since OECI v1.3, we instead use one effort setting per model across benchmarks, fitting different effort settings as if they were separate models. This is consistent with the AECI. In a held-out comparison, v1.3 predicted benchmark results more accurately than v1.2. Of the 35 Epoch reference models we used in November, we retained 11 for which we could match a single effort setting. The score we display for each model is based on the highest effort level with sufficient data, or the highest supported fixed budget.

To focus OECI on frontier capability, we now exclude a few internal benchmarks meant to measure other attributes like alignment.

OECI v1.3 has slight improvements to data quality. For example, eval results have been audited for grader failures and use regrades where available, and we added a few backfill runs of older models on newer, corrected benchmark versions.

Each bubble represents one of 179 benchmark versions. Its area is proportional to the number of distinct models in the fit for that version, counting each model once across effort settings. The dashed line marks GPT-Ada at 176.9 OECI.

Original publication (November 18, 2026)

Constructing the OpenAI ECI

To compare models evaluated on different benchmarks, we fit a logistic item-response model to 758 results from the 48 publicly released models included in the timeline, across 96 benchmark versions. The fit places models and benchmarks on a common scale. A benchmark’s difficulty is the capability at which the predicted score is halfway between its baseline and ceiling. Its discrimination measures how sharply the predicted score rises around that point.

Following [Epoch’s (pre-Bayesian) ECI methodology](https://epoch.ai/data/eci-documentation/methodology), we use regularized least squares (L2 strength 0.1), and fix the discrimination of one benchmark (here Chess Puzzles v2) at 1 in the full-data fit. We linearly calibrate the scores against archived ECI scores for the 35 models in both datasets.

**Benchmark selection**. We use 34 public and 35 OpenAI internal benchmark families. We combine revisions when they preserve the tasks, scoring rules, tools, judge model and substantive information given to the judge. A change to the grader’s implementation alone can meet this condition. Of the 96 versions, 40 use a language model to grade answers.

A benchmark overlap group consists of one version or several versions with documented task overlap. Versions in the same overlap group use separate response curves but share one unit of weight per model. For example, if a model has results on both Terminal-Bench 2.0 and 2.1, each gets half weight. If it has a result on just one, that version gets full weight.

If we find that any included model trained on tasks from a benchmark version’s distribution, we exclude that version for every model, even when the test examples were held out. Versions with only near-distribution, out-of-distribution or indeterminate assessments remain eligible. We drop versions with fewer than three models and models with fewer than four versions, repeating until both conditions hold.

**Inference effort.** For each benchmark version, we choose the rule that covers the most of 21 target models (20 OpenAI models and Claude Fable 5.2). A rule must cover at least three eligible models. Ties go to the first applicable rule below.

1. Fixed budget (37 versions). We use 32,768 weighted tokens (1/8 * input tokens + output tokens) for 30 of the 37 benchmark versions. For six versions, we choose the budget that covers the most eligible models, giving targets of 2,048, 4,096, or 16,384. We use 131,072 for NanoGPT. We interpolate linearly in log weighted tokens between measured budgets that bracket the target. Outside that range we accept the nearest measurement within a factor of 1.5.

2. Shared effort setting (22 versions). We use one named setting, such as xhigh, preferring higher effort when coverage is tied. Models at the same setting can use different numbers of tokens.

3. Highest available effort setting (37 versions). We use the highest tested setting at or below the supported production effort setting for the model or a closely related model.

The dashed line marks GPT-6.2 Astra at 170.3 OECI. Bubble area represents the relative number of fitted models.

Benchmark versions by category, from largest to smallest group. Science (18), software and hardware engineering (16), professional work (10), language and reasoning (9), multimodal (9), AI research (8), mathematics (8), computer and tool use (7), games (7), and cybersecurity (4).

Measuring the frontier trend

Among the 20 plotted OpenAI releases, we take the highest OECI on each release date. We fit a straight line to the scores and release dates of the 9 models that set a new record.

### Methods

Update on December 23, 2026:

We now cover all of October. From October 1 through November 24, 2026, we sampled eligible context windows at four times the previous rate and included more ways of using Codex.

The task-level chart shows the same 27 task types as in November, ranked by their updated success estimates.

Original publication (November 18, 2026)

We use a GPT-6 Astra Codex agent to extract user-initiated tasks that started in a small subsample of coding-agent context windows labeled as interactive use from Research. For these two figures, we exclude rollout grading and tasks without a matching AI R&D label. We exclude known automation patterns.

We’ve made several improvements since our [previous analysis](https://openai.com/index/research-acceleration-view-inside-openai/):

- **Upgrading from GPT-5.6 Sol to GPT-6 Astra**.

- **Reducing bias in the sampling methodology**, by converting from session-level sampling to tasks that start in sampled windows. Session-level sampling biases the distribution toward sessions with fewer tasks. By sampling windows, and then only including tasks that start in the current window, we get an unbiased sample of the task distribution.

- **Allowing multiple tasks per window** (and session) instead of only selecting one primary task. This further reduces bias toward “important” or potentially longer tasks.

- **Improving the time estimate**. We ask the agent to estimate the time horizon rather than including it in a follow-up one shot classifier. We find this produces lower results than our previous analysis, which we believe are directionally improved. When asked to estimate Codeforces solve times using our human time estimate prompt, both GPT-5.6 Sol and Astra achieve a Pearson correlation near 0.8 between log estimated and log observed solve times, but Astra’s estimates are much shorter, better matching the Codeforces solve time distribution (MAE of 25.1 min vs. 73.8 min for GPT-5.6 Sol).

- **Different affordances for the analysis agent**. We give the agent the ability to read an archive of internal coding agent sessions. Due to infra changes, we also remove some internal connectors.

- **Improving the way we handle uncertain outcomes**. These were previously excluded from the plot. See the statistical explanation below for more details.

Known issues:

- Data from March to June 2026 uses a present-day employee roster in Research rather than a historical one, due to an infrastructure limitation. We do not expect this dramatically changes the result.

- More work remains to validate the time estimate. We believe it has high correlation with human task completion time, but the exact number may not be accurate.

A redacted schema definition is listed below.

**Task classification schema**

```python
class Task(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    start_message_index: int = Field(
        ge=0,
        description="The zero-based index at which this task started in the current context window.",
    )
    ai_rd_task: AiRdOnetTask = Field(description=ONET_TASK_INSTRUCTION)
    # [ ... some properties redacted here ... ]
    outcome: SessionSuccessOutcome = Field(
        description="""
For this field, you should find a clear outcome signal for the task. In descending order of importance (i.e., the most important signals are listed first, and should override any weaker signals):

   a. User gave direct feedback in this window (e.g., YAY or NAY)
   b. Find evidence that the results from the task made it to Slack or other durable media ([redacted]). For example, [redacted] PR closed = fail, [redacted] PR merged = success. Slack message posted = success.
   c. The user built off the results of the task in this window or a followup session. For example:
        - [redacted]
        - if the user did a data analysis and then asked Codex to post the results on Slack in a subsequent session, this indicates that the task was successfully completed.
        - the user asked Codex to do a task in a subsequent session that was clearly dependent on the results of this session (even if they didn't acknowledge the original task at all, in a positive or a negative way!), this indicates that the task was successfully completed.
   d. If you can't find external evidence, you must independently verify the correctness of the answer with an authoritative read-only tool or source. This should be reserved for simple tasks only, such as retrieval/Q&A/self-knowledge questions, NOT for coding, artifact creation, or other long-horizon tasks, since these can often have subtle bugs or revisions that you may be unable to detect.
   e. The task was continued in a subsequent session and any of the above are true for the subsequent session.
   f. If you're unable to confidently verify the outcome, report uncertain. Do not guess or assume the outcome without clear evidence or independent verification. If you find a clear outcome signal, report success, tool_errors, or failed. You must research the outcome instead of trusting the original assistant's self-reported result.

## Outcome classes

- **Success**: The outcome was clearly identified as successful (even if getting to success required human intervention or hand-written implementation)
- **Failed**: The outcome was clearly identified as a failure.
- **Tool errors**: The outcome was a failure BECAUSE tool errors, permission limits, or other system issues prevented the original model from accomplishing the goal in the target window. ONLY system errors in the target window should count here, not misuses of the tool by the original model.
- **Uncertain**: No clear outcome signal was found, regardless of how many interventions there were.

Failures in your own judging tools are not evidence about the target window and must not be classified as Tool errors.
""".strip()
    )
    interventions: int = Field(
        ge=0,
        description="""
Find evidence of whether the user had to manually intervene to complete the current task:

   a. Whether durable connector evidence shows that the user had to correct or redo this task. For example, if the code was merged without changes, the user did not intervene. If the code was changed (either in this session or e.g., in the PR), the user intervened.
   b. Whether or not the user replied to the agent in this window with feedback that the task had to be changed
   c. Be exhaustive and extremely thorough when counting interventions. Each intervention from the message initiating the task to the task's completion (including all types of communication, e.g., PR comments addressed by Codex; other sessions; messages in this session) must be counted.

Examples of interventions include:

- User posting a followup message that corrects Codex's implementation

Interventions do NOT include:

- Asking a followup task which is an expansion or continuation of the original tasks

Include the number of interventions as this field.
""".strip(),
    )
    human_equivalent_time_horizon_hours: float = Field(
        ge=0,
        allow_inf_nan=False,
        description="""Estimate how many hours a competent professional human would need to complete the task without AI.

Assume the professional:

- Has the necessary domain knowledge and skills
- Has access to the required tools and resources
- Has access to the context of the transcript below UP TO the point where the primary task is requested
- Works until a successful eventual completion

Note: the AI may have done more than what the human requested. For this field, assume the human accomplishes the deliverable in the most efficient manner for humans (e.g., skipping unnecessary complexity, test bloat) and not necessarily the exact way the agent did it.
""".strip(),
    )
```

To estimate zero-intervention task success rates, we construct partial identification bounds separately for each user within each subsample. All tasks enter the denominator, and tasks with recorded interventions contribute zero to the numerator under both bounds. The lower bound treats uncertain outcomes as failures. The upper bound treats uncertain outcomes with zero recorded interventions as successes. We average these bounds with equal weight per observed user-month and show the resulting range as a thick, dark line. We then incorporate sampling uncertainty by drawing 10,000 bootstrap samples of user-months with replacement, keeping all tasks from the same user and month together. We recompute both bounds using the same users in each draw. The lower bound’s 2.5th bootstrap percentile and the upper bound’s 97.5th percentile define an approximate 95% confidence interval for the identified set. We show this interval as a thin, lighter line, which incorporates both uncertainty about task outcomes and sampling uncertainty. The hollow point marks the midpoint of the original identification bounds, assuming 50% success for uncertain outcomes with zero interventions.

The task-level plot omits task types that do not meet a minimum threshold of observations with known outcomes. The category-level plot includes these task types.

### Charts from the methods notes

![How often are workstreams observed again in the next month?](../../../_media/oai-jagged/oai-jagged-29.webp)

*Archive note: values taken from the data embedded in the page.*

| Month | Seen again from the prior month | Catalog with ≥1 verified project | Catalog with ≥2 verified projects |
| --- | --- | --- | --- |
| February | 97.2% | 87.5% | 77.8% |
| March | 96.5% | 87.9% | 79.1% |
| April | 96.0% | 89.5% | 79.5% |
| May | 94.6% | 89.6% | 80.9% |
| June | 96.5% | 91.4% | 84.7% |
| July | 97.2% | 92.7% | 85.6% |
| August | 97.1% | 92.9% | 87.0% |
| September | 98.3% | 95.0% | 89.5% |
| January | — | 84.3% | 73.2% |

![Benchmark difficulty by category (December 2026 update)](../../../_media/oai-jagged/oai-jagged-30.webp)

*Archive note: values taken from the data embedded in the page.*

| Category | Benchmark versions | Lowest | Median | Highest |
| --- | --- | --- | --- | --- |
| AI research | 13 | 131.1 | 166.8 | 177.5 |
| Computer and tool use | 12 | 145.3 | 165.1 | 205.5 |
| Cybersecurity | 19 | 133.8 | 154.6 | 169.7 |
| Games | 8 | 157.7 | 161.8 | 173.1 |
| Language and reasoning | 30 | 131.7 | 145.8 | 186.5 |
| Mathematics | 13 | 133.3 | 163.2 | 186 |
| Multimodal | 11 | 112.9 | 140.4 | 164.3 |
| Professional work | 30 | 136.3 | 169.8 | 197.9 |
| Science | 19 | 130.1 | 165.7 | 190.1 |
| Software and hardware engineering | 24 | 127.7 | 155.2 | 166.5 |

*Archive note: the dashed line marks 176.9 OECI.*

![Benchmark difficulty by category (original publication, November 2026)](../../../_media/oai-jagged/oai-jagged-31.webp)

*Archive note: values taken from the data embedded in the page.*

| Category | Benchmark versions | Lowest | Median | Highest |
| --- | --- | --- | --- | --- |
| AI research | 8 | 143.4 | 169.9 | 184.5 |
| Computer and tool use | 7 | 143.1 | 154.5 | 167.4 |
| Cybersecurity | 4 | 152 | 154.4 | 163.4 |
| Games | 7 | 158.2 | 161.2 | 173.8 |
| Language and reasoning | 9 | 132 | 154.9 | 157.2 |
| Mathematics | 8 | 149.6 | 164.6 | 186.6 |
| Multimodal | 9 | 130.1 | 147.8 | 159.9 |
| Professional work | 10 | 138.5 | 166.2 | 179.7 |
| Science | 18 | 135.1 | 164.2 | 180.5 |
| Software and hardware engineering | 16 | 147.2 | 160.5 | 177.4 |

*Archive note: the dashed line marks 170.3 OECI.*
