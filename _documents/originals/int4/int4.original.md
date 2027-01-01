# INTELLECT-4

Prime Intellect Team. December 18, 2026.

Today we're releasing INTELLECT-4, a 284B-parameter Mixture-of-Experts model with 13B active parameters and a 1M-token context window, trained natively as a recursive language model (RLM), to handle long-running agentic work.

We took the DeepSeek-V4-Flash base model and did the full post-training ourselves: data generation, supervised fine-tuning, asynchronous reinforcement learning and evaluation, all on one stack, [Model Factory](https://app.primeintellect.ai/dashboard/training?tab=recipes).

We co-designed and trained it for Prime Agent, our harness for multi-agent and long-horizon work. It writes Python in a persistent kernel, calls tools from code, hands subtasks to sub-agents, and compacts its own context to keep working past the end of the context window.

The weights are on [Hugging Face](https://huggingface.co/PrimeIntellect/INTELLECT-4), together with the open-source stack that produced them: [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl), [verifiers](https://github.com/PrimeIntellect-ai/verifiers) and [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent).

Read the [INTELLECT-4 technical report](https://www.primeintellect.ai/papers/intellect-4.pdf) for the full training recipe and evaluation results.

## Benchmarks

We evaluate INTELLECT-4 on a range of software engineering, long-horizon tasks, such as DeepSWE, SWE-sweep and ProgramBench. We also test its capabilities in knowledge work tasks, such as AutomationBench, APEX-Agents and PI-OfficeQA v2. We further compare it in open-ended, out-of-distribution benchmarks such as RuneScapeBench and FutureSim.

We compare the model against open-weight models of similar or bigger size: GLM-5.3 Flash, Inkling 2 Small and Mini, Beam 1.0 and DeepSeek-V4-Flash-0731. We run those models in production harnesses, such as Claude Code, Pi and DeepSeek Harness, to push the capabilities of the models. As the model was co-designed with the RLM harness in mind, we evaluate INTELLECT-4 using it. For each benchmark, we report the higher of the score published by the model or benchmark authors and the score obtained in our own evaluation.

The best result in each row is in bold.

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4-Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
| --- | --- | --- | --- | --- | --- | --- |
| Active / total parameters | 13B/284B | 18B/320B | 13B/284B | 17B/594B | 3.4B/26.4B | 23.4B/501B |
| DeepSWE 1.1 | 58.0 | 63.7 | 54.4 | **72.1** | 48.2 | 44.4 |
| SWE-sweep | **2.35** | 0.76 | 0.47 | 2.24 | 0.54 | 0.47 |
| ProgramBench (alm. res.) | **16.5** | 16.0 | 6.5 | 14.5 | 1.0 | 2.0 |
| Terminal-Bench 2.1 | 81.0 | **84.3** | 82.7 | 81.3 | 71.6 | 80.2 |
| AutomationBench v1.0.6 | **74.5** | 70.0 | 65.3 | 64.1 | 60.0 | 64.9 |
| PI-AutomationBench | **89.5** | 87.6 | 86.9 | 85.8 | 83.9 | 82.8 |
| EnterpriseOps-Gym | 45.0 | 39.9 | 42.7 | **46.8** | 42.0 | 43.3 |
| APEX-Agents 1.1 (pass@1) | **64.3** | 52.8 | 55.3 | 56.2 | 51.9 | 48.8 |
| GDP.pdf 1.0 | 16.3 | 15.4 | 11.0 | **25.2** | 10.5 | 11.6 |
| PI-OfficeQA v2 | **76.3** | 73.1 | 70.8 | **76.3** | 49.0 | 58.7 |
| HLE-Diamond (text only) | **68.3** | 42.9 | 63.9 | 64.3 | 42.9 | 40.3 |
| RuneScapeBench (30m log-skill) | 5.19 | 3.83 | 4.20 | 5.01 | 3.93 | **5.26** |
| FutureSim (Brier Skill) | 0.117 | 0.111 | 0.074 | **0.126** | 0.024 | 0.111 |
| GameDevBench | 58.1 | **60.4** | 44.7 | 58.9 | 33.9 | 45.9 |

INTELLECT-4 achieves scores that match or exceed models above its size class, especially in long-horizon tasks and knowledge work. It does so while being more cost-efficient.

![Mean benchmark score against theoretical inference cost: overall, coding and knowledge work](../../../_media/int4/fig01.webp)

Mean benchmark score by area. The dashed line on the chart is the Pareto frontier.

| Model | Overall | Coding | Knowledge work |
| --- | --- | --- | --- |
| INTELLECT-4 | 54.3% | 43.2% | 62.0% |
| GLM-5.3 Flash | 49.3% | 45.0% | 54.5% |
| DS-V4-Flash-0731 | 48.0% | 37.8% | 56.6% |
| Inkling 2 Small | 54.0% | 45.8% | 59.8% |
| Inkling 2 Mini | 40.9% | 31.0% | 48.6% |
| Beam 1.0 | 45.3% | 34.6% | 50.1% |

*Archive note: the table above was typed from the labels of the chart on the page.*

Theoretical inference cost per episode (log scale): (0.25 × input tokens + output tokens) × active parameters × α

## How we built it

### Model Factory

We trained INTELLECT-4 end to end on [Model Factory](https://app.primeintellect.ai/dashboard/training?tab=recipes), our post-training platform: SFT, asynchronous RL and evaluation all ran there. Its core, prime-rl, decouples inference, training and orchestration, because a single agentic rollout can run for up to 48 hours. Each rollout runs in its own [Prime Sandboxes](https://app.primeintellect.ai/dashboard/sandboxes) microVM, with more than 60,000 running at peak.

![Model Factory: how inference, rollouts, sandboxes and the trainer are connected](../../../_media/int4/fig02.webp)

RL ran for 1,130 steps over 9.5 days on 456 B200 GPUs, with more than 5M rollouts and over 20,000 in flight. One run trained three reasoning efforts. On DeepSWE, max effort rose from 38.0% to 56.6%, and low effort ended above the starting max score while using 33% fewer tokens.

**DeepSWE during RL**

![DeepSWE pass rate and mean tokens per attempt during RL at three reasoning efforts](../../../_media/int4/fig03.webp)

Each point shows one checkpoint. The reported 56.6% is the average of the last five checkpoints at max effort.

### Data Factory

We built all of INTELLECT-4's data in-house with Data Factory, our multi-agent pipeline that proposes, solves and reviews tasks, then calibrates each one against a reference model. It runs on the same inference and sandbox infrastructure as training, and produced 5.2M SFT sequences and about 21,400 RL tasks in software engineering, terminal work, enterprise knowledge work and science.

## Get started

- **Technical report:** [INTELLECT-4 Technical Report](https://www.primeintellect.ai/papers/intellect-4.pdf)
- **Weights:** [huggingface.co/PrimeIntellect/INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4)
- **Try it in Prime Agent:** [Installation instructions](https://github.com/PrimeIntellect-ai/prime-agent#install)
- **Run it on Prime Inference:** [Open INTELLECT-4](https://app.primeintellect.ai/dashboard/inference/serverless/PrimeIntellect/INTELLECT-4)
- **Run it on OpenRouter:** [Paid](https://openrouter.ai/prime-intellect/intellect-4) · [Free](https://openrouter.ai/prime-intellect/intellect-4:free)
- **The open-source stack:** [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl), [verifiers](https://github.com/PrimeIntellect-ai/verifiers), [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent)
- **Train your own:** [Model Factory training recipes](https://app.primeintellect.ai/dashboard/training?tab=recipes)

By releasing INTELLECT-4 together with the stack that trained it, we want to give everyone a reproducible foundation for open agentic post-training.
