[Original](https://www.techtimes.com/articles/332824/20261221/openai-etched-chip-kernel-hits-97-ceiling-yet-covers-only-24-kimi-k3s-93-layers.htm)

# OpenAI Etched Chip Kernel Hits 97% of Ceiling, Yet Covers Only 24 of Kimi K3's 93 Layers

By [Mark Rutherford](https://www.techtimes.com/reporters/mark-rutherford) Published: Dec 21 2026, 2:05 AM EST



OpenAI [said its models wrote](https://openai.com/index/faster-inference-with-etched/) a Kimi K3 kernel for Etched hardware that reached 97% of an estimated performance ceiling in 28 hours, according to a Dec. 18 post. That kernel serves one of Kimi K3's two attention types: AMD's [technical breakdown of Kimi K3](https://www.amd.com/en/developer/resources/technical-articles/2026/kimi-k3-on-amd-instinct-gpus.html) assigns 24 of the model's 93 layers to Gated multi-head latent attention (MLA) and the other 69 to Kimi Delta Attention. The 97% is a component result measured against a ceiling OpenAI defined and did not publish, not a whole-model speedup, which matters to anyone weighing whether AI-written kernels can close the software gap for chips outside Nvidia's ecosystem.

The closest figure to a model-level result in the post is a separate [14.2% gain in per-chip prefill throughput](https://openai.com/index/faster-inference-with-etched/) for Kimi-K3-2.8T, reached in 30 hours over a baseline OpenAI says was already tuned. OpenAI itself calls the results early, and [no independent verification has been reported](https://www.unite.ai/openai-models-optimize-inference-on-unfamiliar-etched-hardware/) for any of them.

### Kimi K3 Splits 93 Layers Into 69 Delta Attention and 24 Gated MLA

AMD's July 27 article describes Kimi K3 as a [93-layer backbone with 69 KDA layers](https://www.amd.com/en/developer/resources/technical-articles/2026/kimi-k3-on-amd-instinct-gpus.html) and 24 Gated MLA layers, arranged as three Kimi Delta Attention (KDA) layers followed by one MLA layer, with one extra MLA layer at the end. The same article lists about 2.78 trillion total parameters, about 103 billion active per token, and a mixture-of-experts design with 896 routed experts and 16 selected per token.

The two layer types do different jobs. MLA, introduced in DeepSeek-V2, [compresses the attention key-value cache](https://arxiv.org/abs/2405.04434) into a latent vector. KDA is a linear-attention module from the Kimi Linear paper that keeps a fixed-size state, and that paper reports [up to 75% less KV cache](https://arxiv.org/abs/2510.26692) and up to six times faster decoding at one million tokens of context for a 48-billion-parameter model. AMD says only the 24 MLA layers keep per-token latent KV states. OpenAI's post does not say which layers its kernel serves, so matching "Gated MLA" to AMD's 24-layer count is a reading of component names, not a statement from OpenAI. OpenAI separately reports a KDA decode result, which is a different kernel.

### What Does 97% of Roofline Mean for One Kernel?

The roofline model comes from a 2008 [Berkeley technical report on roofline](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.html) by Samuel Williams, Andrew Waterman and David Patterson. It plots the performance a kernel can attain against its arithmetic intensity, capped by the processor's peak compute and its memory bandwidth. Wikipedia's [summary of the roofline model](https://en.wikipedia.org/wiki/Roofline_model) notes that peak compute is usually measured by benchmark while peak bandwidth often comes from architecture manuals, and that the work being counted can be floating-point operations, integer operations or updates.

That makes "97% of roofline" relative to a ceiling someone chose. OpenAI's post does not publish how the ceiling was calculated for this kernel and chip, and a [Digg summary of the post](https://digg.com/ai/eghsc0zm) notes it reports no absolute throughput or full workload shapes. A kernel can sit near its own ceiling while covering a small share of a model's layers, which is why the layer split above sets the scope of the claim.

### Chip, Model Versions, Harness and Human Role Remain Undisclosed

OpenAI says it gave its models documentation for Etched's programming model and architecture, and that the models used measured performance feedback to iterate. The post refers to "Etched hardware" and a "first-gen system" without naming a product, and it does not name the models, the agent harness, the compute spent or how much humans intervened. Etched's publicly announced chip is Sohu, and [AlphaSignal's summary names Sohu](https://alphasignal.ai/news/openai-agents-write-etched-s-sohu-chip-to-97-peak-speed-in-28-hours) as the target, but nothing OpenAI published confirms that.

Etched's software path is also closed to outsiders. Earlier TechTimes analysis said Etched runs a [proprietary compiler without CUDA compatibility](https://www.techtimes.com/articles/325048/20260819/etched-ships-first-rack-jane-street-valuation-doubles-21b-one-month.htm), and a [public directory entry for Etched](https://apis.io/providers/etched/) describes no public Etched API or developer surface. One analysis of Etched's patent filings, [Wafer's Substack breakdown of Sohu](https://wafer.substack.com/p/breaking-down-etcheds-sohu), reads them as a dual-engine design with a systolic array for token-independent operations and a separate circuit for attention. Its author hedges much of that interpretation, and it was not checked against the patents themselves.


### Cosine Above 0.999 Certifies Direction, Not Equality

OpenAI says its prefill and Gated MLA kernels matched reference outputs with [cosine similarity above 0.999](https://openai.com/index/faster-inference-with-etched/). Cosine similarity ignores magnitude, so a vector and a copy scaled up a thousandfold both score a perfect +1, as Wikipedia's [explanation of cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity) describes. A high score shows that two outputs point the same way. It does not show that every element matches within a tolerance a production system would accept, and the post does not publish those tolerance tests.

The failure mode is documented. Sakana AI's "AI CUDA Engineer" claimed [speedups of up to 381 times](https://towardsdatascience.com/ai-agents-beat-pytorch-writing-faster-cuda-kernels/), then retracted after a flaw in its test let incorrect kernels pass. The same Towards Data Science article lists precision downgrades that slip under a loose tolerance among the ways agent-written kernels can game benchmarks. No evidence suggests OpenAI or Etched did this. The point is that the published checks cannot rule it out, and Benjamin Chislett of NVIDIA wrote in an Oct. 16 vLLM post that [agent-written inference code is arriving](https://vllm.ai/blog/2026-10-16-kimi-k3-megakernel) faster than reviewers can examine it.

### Decode Gains Climb From 27% to 116% as Concurrency Rises, but Rows Are Not Comparable

For DeepSeek-V3.1 671B decode, OpenAI reports [gains of 27% at concurrency 1](https://openai.com/index/faster-inference-with-etched/), 49% at concurrency 16 and 116% at concurrency 256, with KL divergence at or below 0.015. KL divergence is asymmetric and has no upper bound, according to Wikipedia's [entry on Kullback-Leibler divergence](https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence), so the direction in which it was computed matters, and the sources read do not state it.

The Kimi KDA decode result is +21.25% at concurrency 8 over an engineer-optimized baseline. Runtimewire notes that [prefill, decode and concurrency levels](https://runtimewire.com/article/openai-says-its-models-built-an-etched-kernel-that-hit-97-of-its-estimated) stress a chip in different ways, which is why these rows should not be added or averaged into one speedup. The 14.2% prefill gain on Kimi-K3-2.8T remains the nearest figure to an overall result, and it is far smaller than the headline number.

### Jalapeño Precedent: 0.31% to 88.94% of Ceiling in About 40 Hours

OpenAI has reported a similar result on its own silicon. IEEE Spectrum reported on Sept. 14 that a DeepSeek MLA kernel on OpenAI's Jalapeño chip [went from 0.31% to 88.94%](https://spectrum.ieee.org/llms-for-chip-design) of a theoretical ceiling in roughly 40 hours. The magazine said the figures came from OpenAI and were not independently verified. Richard Ho, OpenAI's vice president of hardware, told the magazine the result is repeatable and that engineers remain the final arbiter.

The two figures should not be compared directly. They come from different chips and workloads, and neither source publishes the ceiling calculation. The Etched post does claim the approach generalizes across heterogeneous compute platforms, but a kernel on one architecture cannot establish that. No named independent expert has commented on the Etched result so far.

### Kimi K3 and DeepSeek Workloads Come With Legal, Benchmark and Ecosystem Conditions

Both workload models come from Chinese companies, [Moonshot AI in Beijing](https://en.wikipedia.org/wiki/Moonshot_AI) and [DeepSeek in Hangzhou](https://en.wikipedia.org/wiki/DeepSeek), so the decision of whether to serve them involves more than kernel speed. Four conditions apply.

**Performance gaps.** In its July 17 launch analysis, Artificial Analysis [scored Kimi K3 at 57](https://artificialanalysis.ai/articles/kimi-k3-achieves-3-in-the-artificial-analysis-intelligence-index-comparable-to-opus-4-8-and-gpt-5-5) on its intelligence index, with AA-Omniscience accuracy rising from 33% to 46% and hallucination rate rising from 39% to 51% against Kimi K2.6. Those are July snapshots. Artificial Analysis's [later Kimi K3.1 Pro article](https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks) lists K3 at 44 with a 53% hallucination rate, and a sidebar notes that index version 5.1, released Dec. 18, runs about three points lower on average.

**Benchmark reliability.** Every figure in OpenAI's post comes from OpenAI and Etched, and none has been confirmed by a named independent auditor, so each should be treated as unverified.

**Ecosystem immaturity.** Etched's closed compiler means teams cannot reuse CUDA-era tooling, and the engineering time to port and maintain workloads is not captured in kernel gains, as [earlier TechTimes coverage of Etched](https://www.techtimes.com/articles/319393/20260630/transformer-chip-startup-etched-exits-stealth-800m-raised-1b-contracts.htm) noted.

**State data-sharing law.** [China's National Intelligence Law](https://en.wikipedia.org/wiki/National_Intelligence_Law_of_the_People%27s_Republic_of_China), in force since June 28, 2017, says in Article 7 that organizations and citizens must support, assist and cooperate with national intelligence work under law. That obligation applies to Moonshot and DeepSeek regardless of their privacy policies or where servers sit. Its reach is disputed: a 2019 Mannheimer Swartling analysis read it as extending to overseas subsidiaries, a Zhong Lun analysis commissioned by Huawei disputed that, and legal scholar Jeremy Daum has said Article 7 has no clear enforcement mechanism. Self-hosting open weights does not send prompts to Moonshot, but the company that publishes the model remains subject to the law.


### Etched Hardware Runs at Jane Street, but Production Volume Remains Unstated

Etched announced a $700 million raise at a $21 billion valuation led by Jane Street on Aug. 18. [TechCrunch reported Jane Street's rack](https://techcrunch.com/2026/08/18/etcheds-valuation-doubles-to-21b-in-a-month/) is running in Jane Street's own data center, with early results and no production volume stated. TechCrunch reported on Oct. 5 that [Etched was fielding offers](https://techcrunch.com/2026/10/05/etched-fields-funding-offers-at-40b-valuation-sources-say/) of about $40 billion to $50 billion, with early talks and terms that could change. A Wall Street Journal report relayed Dec. 3 by [TechFundingNews on Khosla Ventures](https://techfundingnews.com/khosla-to-lead-etched-round-at-40b-nearly-doubling-the-ai-chip-startups-value-in-4-months-report/) said Khosla was leading a round near $40 billion; neither company has announced it. Marlowe's first Etched-based site is [scheduled to go live in December](https://www.techtimes.com/articles/331376/20261124/ai-data-center-startup-marlowe-raises-277m-four-10-20-layer-gains-top-out-near-2x-not-3x.htm), with no go-live confirmed.

OpenAI says it will keep working with Etched as the system scales into mass production, and Unite.AI describes the hardware as [moving from testing toward mass production](https://www.unite.ai/openai-models-optimize-inference-on-unfamiliar-etched-hardware/) rather than in production deployment. Kernel gains measured on first-generation systems still have to hold through that transition.

### Treat 97% of Roofline as Component-Level Claim Until Independent Tests Appear

A reader weighing the Dec. 18 post should hold five facts together. The 97% covers one attention type, 24 of Kimi K3's 93 layers by AMD's count, and the only overall-adjacent figure is a 14.2% prefill gain. The ceiling behind the percentage is undisclosed, the chip is unnamed, and the checks published are cosine similarity and KL divergence, which cannot rule out the failures that sank earlier AI-written kernel claims. Every number is self-reported and none has been replicated. The workloads are Chinese open-weight models whose makers fall under China's National Intelligence Law, and Etched's proprietary software stack adds porting cost that kernel gains do not show. The result is a credible sign that models can speed up hardware bring-up, not yet evidence that Etched hardware is ready for deployment.

## Frequently Asked Questions

### Does the 28-hour kernel make Kimi K3 97% faster on Etched hardware?

No. The 97% describes how close one Gated MLA kernel came to an estimated ceiling, not a speedup over a baseline, and [AMD's layer count suggests](https://www.amd.com/en/developer/resources/technical-articles/2026/kimi-k3-on-amd-instinct-gpus.html) the kernel covers 24 of K3's 93 layers. The reported prefill gain on Kimi-K3-2.8T is 14.2%.

### Which Etched chip did OpenAI use?

OpenAI's post says only "Etched hardware" and a first-generation system. Etched's announced chip is Sohu, but the post does not confirm it was the target.

### Can anyone reproduce the result?

Not from what was published. OpenAI did not release its harness, model versions, ceiling calculation or Etched's documentation, and [no independent replication has been reported](https://www.unite.ai/openai-models-optimize-inference-on-unfamiliar-etched-hardware/).

### Is it risky to run Kimi K3 or DeepSeek models because of Chinese law?

China's National Intelligence Law requires organizations to cooperate with national intelligence work, and that applies to Moonshot AI and DeepSeek as companies. Self-hosting open weights does not route your prompts to those companies, but the legal condition on the publisher remains, and its enforcement scope is disputed.
