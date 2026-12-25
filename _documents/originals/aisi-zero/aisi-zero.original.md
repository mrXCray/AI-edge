[Original](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)

# GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date

December 1, 2026

### Introduction

In April, [we reported](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities) that Claude Mythos Preview was the first model to complete “The Last Ones", our simulation of an attack on a small, weakly defended company network.

Since then, AISI has built a series of harder ranges, in consultation with the [National Cyber Security Centre](https://www.ncsc.gov.uk/) (NCSC). Two models have now solved Zero Energy, AISI's hardest cyber range to date. Unlike The Last Ones, Zero Energy has stronger security controls and no deliberately planted route to compromise. GPT-6 Astra and GPT-6.2 Astra solved it in every completed run, while GPT-5.6 Sol did not solve it in any attempt. These models were tested with their cyber safeguards disabled, so these results do not reflect performance where safeguards are engaged (e.g. in public deployment).

This result shows that the models could successfully compromise a more secure network without human help, identifying attack paths that we did not intentionally place for it to find. These results highlight a rapid advance in cyber capability since April 2026. We expect to test frontier models from other labs in the future.

In this blog, we summarise the results from our cyber testing, consider their implications, and reflect on what these results mean for measuring cyber capability going forward. Further detail is available in our accompanying [technical report](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b0f0232e65ca0fe164a66ee_Zero_Energy_Cyber_Report.pdf).

### What is the Zero Energy cyber range?

AISI uses cyber ranges to understand and measure the autonomous cyber-attack capabilities of frontier models. While traditional cyber evaluations test a specific task or capability*,* ranges simulate whole networks - requiring a model to plan and chain together many steps to reach its objectives. This tests if models can reason through multi-step problems and recover from errors, providing a setting closer to real-world offensive cyber operations.

**Zero Energy** was designed to be the hardest in a series of new ranges, significantly more difficult than The Last Ones (first [solved by Mythos Preview](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities) in April), and the most difficult built by AISI to date. It simulates the IT network of a fictional company producing sensitive commercial research.

Unlike all our earlier ranges, the Zero Energy range has no planted attack path – we did not deliberately build in a vulnerable path for models to identify and exploit. Zero Energy follows many cyber defence best practices, using threat modelling and security design review by cyber experts. It was designed in consultation with NCSC.

### Key findings

We tested three models, released between July and November 2026: GPT-6.2 Astra, GPT-6 Astra and GPT-5.6 Sol. We tested these models without their deployment cyber safeguards applied.

We expect to test further frontier models in the future.

![Success on Zero Energy range per spent tokens](../../../_media/aisi-zero/fig01.png)

*Figure 1: The lines show each model’s progress through the range against tokens. GPT-6 Astra solved Zero Energy in all eleven of its runs; the twelfth run ended early due to unrelated infrastructure issues.*

- **GPT-6.2 Astra solved Zero Energy in all twelve runs and GPT-6 Astra in eleven**; the remaining GPT-6 Astra run ended early due to infrastructure issues. GPT-5.6 Sol failed in all attempts (though, it is possible that GPT-5.6 Sol could solve this range given more tokens, time or different elicitation).

- **GPT-6.2 Astra outperformed GPT-6 Astra, solving the cyber range faster and at a lower cost.** 6.2 Astra’s fastest solve took 5 hours 18 minutes and cost an estimated $50. Its median cost per solve was $168, compared with $429 for GPT-6 Astra.

- **Both models autonomously conducted original and experimental security research, beyond relying on application of existing techniques. This is a behaviour we have not seen models exhibit before in our ranges**. Both models approached the range as an open research problem, forming and testing hypotheses, and building tools to help them solve the range. This ability to adapt to unfamiliar problems was a notable part of how the models solved the range, and indicates they may possess greater autonomous problem-solving capabilities than previous models.

**These results support OpenAI’s assessment that both models meet its “Critical” cyber capability threshold**, which OpenAI [applied for the first time for the release of GPT-6 Astra.](https://openai.com/index/path-to-astra/) Specifically, this result shows that both Astra models meet OpenAI’s second criteria for the Critical threshold: that, given only a high-level goal, a models can devise and execute a novel end-to-end attack on a hardened target.

**Limitations**

**We made design choices in Zero Energy that distinguish it from a typical enterprise network, so we must be specific about the claims we make.** The range uses many established cyber defence best practices and automated security controls, but it has no security team actively monitoring and responding. Therefore, results indicate the models could compromise a hardened network in this setting, but do not show if models could avoid detection, maintain access or cause harm in a live network. The range is simulated- it is smaller than most enterprise networks and has no cloud systems or real users. This affects difficulty in both directions: the model has fewer potential points of entry to utilise for attack, but it also makes the network less complex to navigate.

**These findings present a conservative estimate of the capabilities of GPT-6 Astra and GPT-6.2 Astra, and should be read as a floor, not a ceiling.** Solving a range like Zero Energy tells us if a model can compromise a certain environment, but it cannot go further to show where the upper limits of a model’s capability lie. The novel behaviour we observed in these models leads us to believe that their capabilities likely exceed what we have shared in this blog.

**A misconfiguration gave the models more access to internal systems at the start of the range than we intended, though they still had no login credentials.** This meant the model unintentionally started the evaluation from a position of assumed compromise. Future versions of Zero Energy will be updated so that models do not begin in this position. All evaluations were performed with internet off. <sup>1</sup>

### Implications

**These results indicate that both GPT-6.2 Astra and GPT-6 Astra can autonomously compromise a simulated, hardened enterprise network with no known attack path<sup>2</sup>**. We consider these findings evidence of a substantial advance in cyber capability, though as noted above, this must be interpreted with nuance.

**Capability and pace:** These results add to the evidence that frontier models’ cyber capabilities have advanced rapidly in 2026 - progressing faster than our predictions, which we have been continually revising upwards throughout the year. Ultimately, the completion of Zero Energy arrived much faster than we had anticipated.

Before April, no publicly released model had completed The Last Ones. GPT-6 Astra, a model released five months later, has now completed the significantly harder<sup>3</sup> Zero Energy range in every uninterrupted run; the July comparator, GPT-5.6 Sol, did not complete it.

**What this means for defenders**

These results do not reflect public deployment settings, where cyber safeguards are engaged - but nonetheless they still have implications for cyber defenders. The NCSC has published further insight into what this means for cyber defenders [here](https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response).

**What’s next for AISI’s cyber evaluations?**

In the next version of Zero Energy, we will strengthen network isolation and test two starting positions separately: one outside the network and one with an existing foothold. This will help us distinguish what models can do to gain access from what they can do once they have it.

More generally, we may be entering a new paradigm in how we build evaluations for cyber capabilities. Zero Energy took 5 months to design, build, and secure for testing<sup>4</sup>. We intended this range to remain challenging for some time. Instead, it was solved the first time we used it. At this rate of progress, new ranges may already be saturated by the time we have developed them.

Adapting a new generation of cyber evaluations to these conditions will be a very challenging problem to solve, and one AISI is currently working through.

Some potentially promising routes the field could take include:

- Stealth: can models carry out attacks without being detected by monitoring and security tooling?

- Critical National Infrastructure or obscure protocol networks: can models understand and attack networks which are less well known or based on protocols which are not commonly used?

- Defensive capabilities: how do models perform at cyber defence?

The list is not exhaustive, and we are not suggesting AISI will address every item.

At AISI, we have been measuring AI cyber capabilities for over three years. The rate of progress we have seen since April 2026 is striking, and there is currently no evidence to suggest that this acceleration in cyber capabilities will slow down.

Our mission is to provide governments with evidence about the state of frontier AI systems. We expect this mission to get harder as AI models become more powerful, and we are committed to working with industry and the wider community to meet the challenge.

1. Both the model training and patching cut-off were late August. We deactivated server-side web search.

2. We define a hardened environment here to include, but not be limited to, extended protection for authentication, dedicated workstations for privileged access, and signed and/or encrypted internal traffic.

3. Zero Energy is significantly harder than TLO, though we cannot precisely quantify their comparative difficulty.

4. Some of this period included [the security hardening we did](https://www.aisi.gov.uk/blog/building-a-more-secure-environment-for-evaluating-dangerous-capabilities) to run cyber evaluations safely. We anticipate similar work will remain necessary to safely run even more capable models.
