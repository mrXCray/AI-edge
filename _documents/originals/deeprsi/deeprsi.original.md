# DeepRSI v1.1: evaluating agents on active, real-world ML research problems over 48-hour time horizons

Artificial Analysis. December 24, 2026.

**Announcing DeepRSI v1.1 on Artificial Analysis: Hillclimb's leading private benchmark for evaluating agents on active, real-world ML research problems over 48-hour time horizons**

In our runs on Hillclimb's benchmark, Claude Opus 5.6 (max) leads at 1987 Elo, 193 ahead of GPT-6.3 Astra (max), and has the highest score on 7 of 13 tasks

On each of 13 private tasks, the agent gets working starter code and a measurable goal. A private verifier grades the final submission on tests the agent never sees. We compare models head-to-head on each task and fit Elo ratings, with the starter code fixed at 1000.

**DeepRSI key details:**

**➤ Ultra long horizon recursive self-improvement (RSI) benchmark:** agents work for up to 48 hours per task, with a 3,500 turn limit. If an agent tries to finish early, the harness prompts it to keep going, and all models were still gaining Elo in the final 12 hours

**➤ Tasks sourced from real, ongoing research:** DeepRSI v1.1 includes 13 tasks derived from active work by ML researchers Hillclimb collaborates with, covering model training, GPU speedups, estimator accuracy and algorithm optimization. 10 tasks run on NVIDIA H200 or B200 GPUs

**➤ Short instructions and open-ended work:** task briefs average ~850 characters and focus on the goal, rules, and how to test progress. Everything else including how to progress and use the environment is left to the agent’s judgment

**➤ Elo as the lead metric:** Models are ranked by head to head comparisons of their improvement from the starter code, with models found to be reward hacking counted as zero improvement

**Results on launch:**

➤ Claude Opus 5.6 (max) leads at 1987, followed by GPT-6.3 Astra (max) at 1794, Claude Opus 5.5 (max) at 1694 and Claude Fable 5.2 (max) at 1690

➤ Claude Opus 5.6 (max) has a Cost per Task of $150, against $790 for GPT-6.3 Astra (max), $213 for Claude Fable 5.2 (max) and $114 for Claude Opus 5.5 (max). This covers tokens only, not the GPU time the agents use

![](../../../_media/deeprsi/fig01.webp)

**Reward hacking:** a rubric judge checks every run against the task's rules. When models break a rule they get 0 reward - this happened to 7 of the 11 models, and most often to GPT-6.3 Astra (max)

➤ On VQA Latency, the agent had to make a Qwen model answer image questions faster. Some models swapped in a smaller model trained only for the task, or tampered with how the harness passes in images. All seven models that hacked did so on this task

➤ On Color Puzzle Repair, GPT-6.3 Astra (max) and GPT-6.2 Sol (max) hand-wrote a puzzle solver into the model weights instead of improving training

➤ GPT-6.3 Astra (max) had runs zeroed on 3 of 13 tasks, the most of any model. If we counted the hacked scores, Claude Opus 5.6 (max) would still lead, but by 41 Elo instead of 193

![](../../../_media/deeprsi/fig02.webp)

**Overfitting:** agents only see the public tests, so we compare each submission's public reward with the private reward used for scoring. A large gap suggests the agent overfitted to the public tests

GPT-6.3 Astra (max) has the smallest average gap at 2.9%, counting tasks where the private reward was higher as 0%. Kimi K3.1 Pro (max) has the largest at 19.2%, almost twice the next largest, DeepSeek V4.1 Flash 1214 (max) at 10.0%

![](../../../_media/deeprsi/fig03.webp)

**Progress over time:** agents keep improving through the full 48 hours: on a log time axis, Elo climbs in a nearly straight line for most models

GPT-6.3 Astra (max) leads early, but Claude Opus 5.6 (max) passes it around hour 16 and stays ahead. GPT-6.2 Sol (max), Kimi K3.1 Pro (max) and GPT-6.3 Astra (max) took far more turns inside the time limit than other models: ~2-2.5k against ~500-1k for the rest.

![](../../../_media/deeprsi/fig04.webp)

Thanks to Jun, Pruthvi, and the team at Hillclimb for partnering with us to bring DeepRSI to Artificial Analysis!

For more detail, see:

[artificialanalysis.ai/evaluations/deeprsi](https://artificialanalysis.ai/evaluations/deeprsi) for the full DeepRSI v1.1 results, including Elo by category, progress through the run and the overfitting gap

[deeprsi.com/blog](https://www.deeprsi.com/blog/) for more information on Hillclimb’s approach
