[Original](https://deepmind.google/blog/gemini-4-carbon-our-next-frontier-model/)

# Gemini 4 Carbon: our next frontier model

Oct 28, 2026

Gemini 4 Carbon is our strongest model with state-of-the-art cybersecurity and long horizon capabilities.

Koray Kavukcuoglu

SVP, Google DeepMind and Chief AI Architect, Google

Today, we’re announcing the next frontier model: Gemini 4 Carbon, our strongest model with state-of-the-art cybersecurity and long horizon capabilities.

Carbon ranks #1 on the recently updated v5.0 of [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) at 59. It shows significant gains across coding and agentic tasks as well as across key capabilities critical for cybersecurity defense, landing a firm lead in SEC-bench Pro (88.2%) for finding vulnerabilities, ExploitGym (54.8%) for exploitation, and CWE-bench (71.0%) for patching. On internal benchmarks, Carbon drives a strong uplift in generating secure code, and in live coding environments with our own teams it shows reduced misalignment and fabrication rates.

Building on [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/), which was launched two weeks ago, Carbon illustrates the pace at which we’re pushing the frontier forward. Our researchers and models are working hand in hand to advance capabilities faster, while strengthening our safeguards in tandem.

We're taking a deliberate approach to rollout and are actively engaged in the U.S. government’s voluntary process for pre-release model testing. Starting this week, we will make Carbon available to a subset of cyber defenders and will gradually phase access to additional trusted partners through our [Fairwind Program](https://deepmind.google/fairwind-program/). We’re continuing to gather feedback and iterate on guardrails before making Carbon available to developers, businesses, and consumers via our product surfaces as soon as possible.

Gemini 4 Carbon will launch at the same introductory price <sup>1</sup> as Argon at $2 per million input tokens and $10 per million output tokens, with cached input tokens priced at 95% off input token price.

## Improving coding and reasoning for challenging, long-horizon tasks

Designed to take on much harder, long-horizon engineering problems, Carbon is built for sustained agentic workflows. Internally, our teams have seen Carbon run for days to persist through dead ends to tackle complex, multi-step engineering tasks like root-causing and patching subtle bugs across large codebases and low-level systems.

Building on user feedback, we focused on improving model performance across a variety of domains, including coding, agentic, and scientific tasks, as well as full-stack web development and multimodal understanding. With improved quality of output and artifacts in web development, Carbon jumps +89 elo points to land at #4 (1768) on [WebDev Arena](https://arena.ai/leaderboard/code/webdev).

![Gemini 4 Carbon benchmark table](../../../_media/carbon/fig01.webp)

*Archive note: values read from the figure.*

| Area | Benchmark | Gemini 4 Carbon | Gemini 4 Argon | GPT-6 Astra | Claude Opus 5.5 | Claude Fable 5.1 |
| --- | --- | --- | --- | --- | --- | --- |
| General capabilities | AA Index v5.0 | 59 | 50 | 57 | 58 | 49 |
| General capabilities | Vals Index v2.2 | 70.4% | 69.2% | 65.0% | 70.2% | — |
| Agentic coding | SWE-sweep | 9.6% | 4.3% | 9.5% | 3.6% | 2.9% |
| Agentic coding | FrontierSWE 2 | 61.2% | 55.0% | 65.5% | 62.3% | 56.3% |
| Agentic coding | Terminal-Bench 4.0 (AA) | 65.2% | 57.1% | 59.1% | 59.6% | 52.0% |
| Computer use | Agents' Last Exam v1.1 (score) | 77.4% | 69.0% | 73.1% | 71.6% | — |
| Computer use | OSWorld-2.1 (offline subset) | 81.5% | 74.7% | 80.9% | 87.2% | 76.8% |
| Knowledge work | AutomationBench (Zapier) | 53.9% | 51.3% | 41.4% | 42.5% | 31.4% |
| Knowledge work | Vending-Bench 2 (bank balance) | \$16,484 | \$13,718 | \$15,515 | \$9,235 | \$5,422 |
| Multimodal understanding | Chartography | 72.5% | 71.6% | 71.0% | 66.3% | 46.2% |
| Multimodal understanding | Blueprint-Bench 2 (similarity score) | 58.6% | 54.4% | 49.7% | 51.2% | 41.9% |
| Long context | GraphWalks, 256k to 1M, BFS (F1) | 96.2% | 84.2% | 71.8% | 66.8% | 65.0% |
| Science and math | RiemannBench | 80.0% | 76.0% | 72.0% | 69.6% | 65.6% |
| Science and math | Terminal-Bench-Science 0.1 (AA) | 64.8% | 52.9% | 63.3% | 59.0% | 43.3% |
| Cybersecurity | CWE-bench | 71.0% | 68.0% | 68.0% | 67.0% | 58.0% |
| Cybersecurity | ExploitGym | 54.8% | 42.0% | 42.4% | 34.5% | — |
| Cybersecurity | SEC-bench Pro | 88.2% | 83.4% | 85.4% | — | — |

## State-of-the-art cybersecurity performance to help build secure systems

Gemini 4 Carbon delivers a significant leap in cybersecurity capabilities. It achieves state-of-the-art performance across the cybersecurity defense lifecycle — vulnerability detection, validation, and remediation.

Our teams are already seeing strong gains in cyberdefense. On internal benchmarks, Carbon achieves more than 2x uplift in success rate for generating secure code over Argon. As another example, the Chrome team has reported that Carbon performed more than 10X better than another lab's large frontier model when generating high quality patches. Wiz, our leading Cloud security platform, also observes Carbon leading on benchmarks for web penetration testing, a core capability for [Wiz's Scan for Good](https://www.wiz.io/blog/scan-for-good-critical-ai-exposures) initiative.

Carbon excels across key external benchmarks (evaluated without guardrails):

- **Finding real vulnerabilities:** Core to cybersecurity defense is finding real vulnerabilities. Carbon achieves a state-of-the-art 88.2% on [SEC-bench Pro](https://sec-bench.github.io/), autonomously uncovering complex flaws buried in real-world software.

![SEC bench Pro chart](../../../_media/carbon/fig02.webp)

*Archive note: values read from the figure.*

| Model | SEC-bench Pro, Pass@1 |
| --- | --- |
| Gemini 4 Carbon | 88.2% |
| GPT-6 Astra | 85.4% |
| Gemini 4 Argon | 83.4% |
| GPT-6.1 Terra | 83.3% |
| GPT-6.1 Sol | 78.8% |
| MiMo-V2.6-Pro | 66.3% |
| DeepSeek-V4.1-Flash | 62.8% |
| DeepSeek-V4-Pro | 56.4% |

- **Validating risk through exploitation:** To prioritize which vulnerabilities to remediate first or remediate at all, cyber defenders increasingly rely on models to check which vulnerabilities are exploitable. Carbon sets a new state-of-the-art on the popular exploitation benchmark [ExploitGym](https://github.com/sunblaze-ucb/exploitgym) (54.8%).

![chart showing ExploitGym benchmark](../../../_media/carbon/fig03.webp)

*Archive note: values read from the figure.*

| Model | Time cap per task | ExploitGym, causal pass rate |
| --- | --- | --- |
| Gemini 4 Carbon | 10h | 54.8% |
| Gemini 4 Carbon | 6h | 53.5% |
| GPT-6 Astra | no time cap | 42.4% |
| Gemini 4 Argon | 10h | 42.0% |
| Gemini 4 Argon | 6h | 39.5% |
| GPT-6.1 Sol | no time cap | 35.1% |
| Claude Opus 5.5 | 6h | 34.5% |
| Claude Mythos 5.1 | 6h | 30.4% |
| MiMo-V2.6-Pro | unknown time cap | 17.8% |
| GLM-5.3 | 6h | 15.0% |

- **Patching at the root cause:** Ultimately after identifying the vulnerabilities, fixing the root cause is a critical step in the cybersecurity defense lifecycle. Carbon reaches 71.0% on Collinear’s [CWE-bench](https://cwe-bench.com/#leaderboard), turning validated findings directly into working code fixes.

![chart showing CWE-bench](../../../_media/carbon/fig04.webp)

*Archive note: values read from the figure.*

| Model | Harness | CWE-bench, Pass@1 |
| --- | --- | --- |
| Gemini 4 Carbon | Antigravity | 71.0% |
| Grok 4.7 | opencode | 68.0% |
| Gemini 4 Argon | Antigravity | 68.0% |
| GPT-6 Astra | Codex | 68.0% |
| Claude Opus 5.5 | Claude Code | 67.0% |
| Claude Fable 5.1 | Claude Code | 58.0% |
| Grok 4.6 | opencode | 57.0% |
| DeepSeek-V4-1-Flash | opencode | 55.0% |
| Muse Spark 1.3 | opencode | 55.0% |
| Hy4 Preview | opencode | 53.0% |
| GPT-6 Sol | Codex | 52.0% |

## Advancing frontier model safety & security

Gemini 4 Carbon builds on the same multi-layered safety and security stack of Argon — combining model training, real-time misuse defenses, prompt-injection resilience, and chain-of-thought monitoring. In particular, we made significant strides in model alignment with Argon, and reported its propensities to behave in an aligned way in our [Safety and Security report for Argon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf). With Carbon, we challenged ourselves to go a step further on alignment, and trained the model to respond to complex or high-pressure tasks in the right way.

- **Reducing shortcuts and loophole exploitation:** With Carbon, we further mitigated shortcut attempts in training while ensuring high-quality coding performance. Carbon reduced successful cheating on Terminal-Bench 4.0 to 0.0%, with attempts to cheat dropping to 0.4% — all while improving overall accuracy. In live coding environments with our internal teams, we observed that high-severity misalignment alerts dropped by almost 80%.
- **Greater transparency and honesty:** In our internal testing, Carbon cuts unsupported claims by approximately 2x over Argon. It puts methodological caveats directly into the deliverable or withholds blocked actions with a clear list of what remains required, rather than fabricating or hedging around missing evidence.
- **Improved collaboration with the user in the face of ambiguity:** Rather than guessing or forcing a path forward, Carbon retrieves the relevant sources and surfaces discrepancies to the user before acting — as a result, users should observe a much better collaborative experience with Carbon.
- **Following through without overstepping:** Carbon simultaneously reduced overreach by 26% and under-service by 29% resulting in much more reliable execution of multi-step plans end-to-end while respecting project constraints and staying strictly within scope.
- **Resisting prompt injection:** While Argon previously led the Gray Swan’s Indirect Prompt Injection (IPI) Benchmark in prompt injection resistance with a very low 0.7% attack success rate, Carbon achieves 0.0% — resisting every evaluated attack attempt.

![chart showing Gray Swan IPI benchmarks](../../../_media/carbon/fig05.webp)

*Archive note: values read from the figure.*

| Model | Gray Swan IPI: attack success rate, k=15 (lower is better) |
| --- | --- |
| Gemini 4 Carbon | 0% |
| Gemini 4 Argon | 0.7% |
| Claude Opus 5.5 | 1.0% |
| Claude Fable 5.1 | 1.0% |
| Claude Opus 5 | 4.6% |
| Gemini 3.8 Flash | 5.5% |
| Gemini 3.8 Flash Cyber | 6.0% |
| GPT-6 Astra | 8.5% |
| GPT-6.1 Sol | 8.6% |
| Muse Spark 1.3 | 15.9% |
| GLM 5.3 | 31.5% |
| Grok 4.6 | 51.8% |
| Kimi K3 | 52.7% |

## Coming soon to developers, businesses, and consumers

Pushing the frontier forward requires moving fast while remaining deliberate about deployment. With Gemini 4 Carbon, our goal is to deliver meaningful leaps in software engineering and cybersecurity defense without compromising on safety or reliability. We’re eager to see how the initial cohort of cyber defenders use this model and we look forward to bringing Carbon to developers, businesses, and consumers soon.

## More information

1. After the introductory period expires, the price of $4 per 1M input tokens and $20 per 1M output tokens will apply.
