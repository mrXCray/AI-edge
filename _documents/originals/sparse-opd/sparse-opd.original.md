[Machine learning](https://www.amazon.science/research-areas/machine-learning)

# Extremely sparse supervision in LLM post-training

## In on-policy distillation of reasoning models, keeping the teacher's feedback on just one or two tokens per trajectory can match or beat feedback on every token.

By Zhishuai Liu, [Xingzi Xu](https://www.amazon.science/author/xingzi-xu), [Karim Bouyarmane](https://www.amazon.science/author/karim-bouyarmane)

December 21, 2026

8 min read

Key takeaways

- When a large language model is trained by knowledge distillation, a "teacher" model usually scores every token output by the "student" model. But keeping those scores for just one or two well-chosen tokens per output can match or beat full scoring.
- Even one randomly chosen token per output improved reasoning in all nine Qwen3 teacher–student pairings, but the best method kept two tokens, the one the teacher most wanted to make more likely and the one it most wanted to make less likely. In the main experiment, sparse training let a Qwen3 student beat both a densely trained student and its own teacher.
- The selected tokens fall into clear categories like numbers, math operators, and discourse markers, and only about 10% of the model's parameters need meaningful updates. Because most tokens are dropped from the calculation, memory use falls sharply, which helps when training models with very large vocabularies on limited GPUs.

Post-training is crucial for improving the reasoning capabilities of large language models (LLMs). Typically, the LLM is asked to perform a series of reasoning tasks, and a teacher model scores every token — word or word part — the LLM outputs for each task. Those scores are used to compute gradients, or adjustments to the model’s parameters that improve its performance.

A single post-training run typically involves hundreds of millions of tokens, each with its own gradient signal. Taking mathematical reasoning as an example, just one post-training task usually requires the LLM to generate several thousand tokens.

This raises a natural question: could sparser gradient signals improve training efficiency without compromising quality too much? In particular, what would happen if the gradient signal from only one token were retained for parameter updates? Would training collapse?

A [study](https://arxiv.org/pdf/2609.04565) we recently published to arXiv (by Zhishuai Liu, Xingzi Xu, Mehmet Saygin Seyfioglu, Pan Xu, and Karim Bouyarmane) reveals a surprising finding: under such extremely sparse gradient supervision, training not only remains stable but can in fact yield *superior* reasoning performance than conventional dense supervision.

The method in 36 seconds.

The student’s written reasoning is split into tokens, one cell per token. Standard, dense distillation trains the student on the teacher’s score for all 5,000 tokens; extremely sparse supervision keeps only two tokens, the one whose likelihood the teacher most wants to increase *(blue)* and the one whose likelihood it most wants to decrease *(red)*. Then two copies of the student train side by side, and at every step, each copy writes a new solution, shown here for steps 1, 2, 10, 40, 90, and 135 of the Qwen3-8B run.

The surprising richness of single tokens

On-policy distillation (OPD) has recently attracted attention in both industry and academia as an effective approach to improving model capabilities and enabling efficient knowledge transfer during frontier LLM training. OPD provides a natural form of dense token-level supervision: the student model generates a reasoning trajectory — a sequence of actions and their explanations — and the teacher model provides feedback at every token position along that trajectory. This dense supervision has long been regarded as a key ingredient in the success of OPD, though it also renders the underlying learning dynamics more difficult to analyze.

Starting from this observation, we designed an extreme experiment: for each trajectory produced by the student model, we randomly retained the gradient signal from only one token, masking all remaining token-level signals so that they do not contribute to the parameter update. If a trajectory contains 5,000 tokens, only 0.02% of the sequence receives teacher supervision.

The experimental results were surprising: even under such an extremely sparse learning signal, the reasoning ability of the student model still improved significantly.

We constructed nine different teacher-student configurations based on the Qwen3 family, covering

1. A smaller student model distilled from a larger teacher model;
2. Teacher and student models of the same scale;
3. A larger student model distilled from a smaller teacher model.

Across all configurations, supervising just one randomly selected token per rollout consistently led to measurable improvements in the student's reasoning performance.

Extremely sparse supervision outperforms dense supervision

Having established that a single token of supervision suffices for learning, we next investigated whether the choice of token could further amplify the effect. In OPD, the supervision signal at each token position reflects the magnitude of disagreement between the teacher and student distributions. We therefore adopted a simple heuristic: select the token exhibiting the largest teacher-student divergence in each rollout.

Which tokens of one student trajectory enter the loss under plain on-policy distillation (OPD) and four sparse variants; the bars sketch the per-token teacher-student log-probability gap *rₜ*.

The experimental results demonstrate that the supervision signal from only one or two strategically selected tokens can match or even exceed the performance obtained from training with the full dense signal. In our headline results (with a Qwen3-8B student learning from a Qwen3-4B-Instruct-2507 teacher), the sparsely supervised student not only outperformed its densely supervised counterpart but also surpassed the teacher model itself.

The performance of the four sparse variants, the teacher model, a student supervised through conventional OPD, and a raw pretrained student model on the AIME 2025 benchmark, as measured by pass rate over *k* attempts (pass@*k*). In all cases, a Qwen3-8B student was distilled from a Qwen3-4B-Instruct-2507 teacher. Each sparse variant uses one token per trajectory. Shaded bands: 95% confidence intervals over 256 samples per problem.

Using the gradient signals from two tokens — those whose likelihood the teacher would most like to increase and decrease, respectively — boosts performance over any of the one-token methods.

Also of note is that, although the standard OPD objective seeks to minimize the distributional gap between student and teacher outputs, the student models achieving the strongest reasoning performance under sparse supervision actually exhibit an *increased* [Kullback-Leibler divergence](https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence) from the teacher. This suggests that under the extremely sparse supervision paradigm, the student does not improve merely by imitating the teacher. Rather, the sparse signal appears to catalyze a qualitatively different mode of learning.

Generality

To assess the generality of this phenomenon, we conducted validation experiments across multiple axes:

1. *Task domain*: extension from mathematical reasoning to coding reasoning;
2. *Model family*: works across model families; and
3. *Training paradigm*: extension from OPD to reinforcement learning with verifiable reward (RLVR) based on proximal policy optimization (PPO).

All settings exhibit the same core phenomenon: extremely sparse supervision is sufficient to improve the reasoning ability of LLMs and in many cases outperforms dense alternatives.

Coding reasoning OPD: Qwen3-4B student ← Qwen3-30B-A3B-Instruct-2507 teacher, pass@*k* on 50 prompts each from LiveCodeBench v6 (out of distribution) and the Eurus-RL-Code validation set (in distribution). The paper's figure five adds 95% confidence bands.

The underlying mechanism

Our empirical results indicate that a successful post-training run may require gradients from only a few thousand tokens, in stark contrast to the hundreds of millions of tokens typically used. At this scale, it becomes feasible to directly examine the semantic content of the activated tokens and their effects on learning dynamics.

We categorized the tokens selected by our best-performing sparse supervision mechanism — minmaxtok, the one that uses gradients from tokens with the most negative and most positive rewards — and found that they fall into interpretable categories (e.g., numerals and values, mathematical operators, discourse markers, and content words). This suggests that the selection process identifies semantically meaningful tokens rather than arbitrary ones.

The table below shows some activated tokens that receive positive rewards from minmaxtok, meaning that the teacher model prefers that their probabilities increase.

Tokens with extremely positive reward that minmaxtok selected in the first 20 training steps (Qwen3-1.7B student, Qwen3-4B-Instruct-2507 teacher).

The table below shows some activated tokens that receive negative rewards, meaning that the teacher model prefers that their probabilities decrease.

Tokens with extremely negative reward from the same audit. Most are correct tokens that the teacher dislikes; a small fraction are genuine math errors.

Through systematic ablation experiments, we arrived at several additional findings:

1. *Reasoning performance is non-monotonic in supervision density.* As the number of supervised tokens decreases from full coverage, performance initially degrades. However, as supervision becomes extremely sparse, performance recovers and can surpass the dense baseline. Beyond a certain minimum threshold, the signal becomes insufficient and performance deteriorates again. This non-monotonic relationship suggests an interplay between the informational content of the signal and the noise introduced by redundant or conflicting gradients.
2. *The role of reward polarity depends on capacity asymmetry.* In our OPD experiments, tokens with positive rewards (where the teacher prefers higher probability) more effectively stimulate reasoning when the student model has sufficient representational capacity. Conversely, when the student's capacity is weaker than the teacher's, tokens with negative rewards yield better training outcomes. This finding points to a nuanced interaction between the direction of the learning signal and the student's ability to absorb it.
3. *Sparse supervision induces sparse parameter updates.* With approximately 0.01% of the supervision signal retained, only around 10% of the model parameters require meaningful updates to achieve substantial reasoning improvements. This observation hints at a low-dimensional structure in the space of beneficial post-training modifications.

Memory efficiency

Sparse supervision offers a tangible practical benefit: reduced memory consumption. With standard OPD, we don’t just compare a single output token selected by the teacher with a single token selected by the student; instead, we compare distributions over the model’s entire output vocabulary, which might be hundreds of thousands of tokens. This lets us align the teacher and student’s predictions much more precisely, but it also consumes a huge amount of memory.

With sparse supervision, since only a small number of tokens contributes to the gradient calculation, we can discard the distributional information for the majority of masked tokens: if taken care of properly, the distributional memory is effectively erased. This can be potentially useful when fine-tuning an LLM with a large vocabulary, such as those in the Qwen3.5 series (about 250,000-token vocabulary size) and Gemma3 series (260,000-token vocabulary size), on GPUs with limited memory.

How can a single token's signal be so effective?

This remains an open question. We offer one intuitive framing: extremely sparse supervision more closely resembles the natural human learning process. When people learn a complex task, given sufficient prior knowledge and foundational skills, they rarely require exhaustive, fine-grained feedback. A small number of corrective signals can meaningfully redirect subsequent reasoning strategies.

Analogously, an LLM that has already undergone pretraining, supervised fine-tuning, and reinforcement learning has developed a good deal of reasoning capability. During further post-training, it may not be necessary to provide dense supervision at every token position. A small number of well-targeted learning signals may suffice to guide the model toward meaningful adjustments, yielding substantial improvements in downstream reasoning performance.

**Acknowledgments**

This work was led by [Zhishuai Liu](https://zhishuailiu.github.io/) (PhD candidate, Duke University) during his internship at Amazon, with Xingzi Xu (applied scientist, Amazon Selection and Catalog System (ASCS) AI Lab), Mehmet Saygin Seyfioglu (senior applied scientist, ASCS AI Lab), Pan Xu (assistant professor, Duke University), and Karim Bouyarmane (senior manager, applied science, head of ASCS AI Lab).
