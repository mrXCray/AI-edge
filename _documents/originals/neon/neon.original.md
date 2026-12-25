[Original](https://deepmind.google/blog/introducing-gemini-4-neon/)

# Introducing Gemini 4 Neon

Nov 18, 2026

Bringing frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows.

Koray Kavukcuoglu

SVP, Google DeepMind and Chief AI Architect, Google

*Last updated November 23, 2026*

Today, we’re introducing Gemini 4 Neon — bringing frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows.

Neon ranks ahead of comparable models and #3 overall with a score of 61 on the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/) at its xhigh thinking level, landing just behind larger, slower models. On the [Vals Index](https://www.vals.ai/benchmarks/vals_index), Neon ranks #2 and lands on the Pareto frontier. Beyond just pushing on raw model capability, we’re continuing to make our models better to work with, Neon ranks #2 on steerability (adapting cleanly to mid-task user corrections) on the new [Agent Arena Index](https://arena.ai/leaderboard/agent?utm_source=social&utm_medium=x&utm_campaign=lbreboot&utm_content=announcement). Neon also excels at multi-step instruction following and builds on our ongoing progress to curb fabrication, recording our lowest fabrication rate yet in internal Google Antigravity testing.

The model is priced at $3 per million input tokens ($0.15 per million cached input tokens, a 95% discount) and $15 per million output tokens, with a 1 million-token context window.

Gemini 4 Neon is rolling out today in the Gemini API in [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon), [Gemini for business](https://cloud.google.com/gemini-enterprise) (via API and model dropdown), for paid Google AI Pro and Ultra subscribers in [Google Antigravity](https://antigravity.google/), and for Pro and Ultra subscribers in the [Gemini app](http://gemini.google/).

## Delivers across enterprise, analytical, and scientific work

Enterprise work lives in spreadsheets, PDFs, charts, audio, and video. Neon can synthesize across all of these inputs in a single 1 million-token context window and turns inputs into structured deliverables. Independent evaluations rank Neon as one of the top models and on benchmarks like the [Vals Index](https://www.vals.ai/benchmarks/vals_index), it ranks #2 (70.9%), and reaches #1 on both the [Legal Research Bench](https://www.vals.ai/benchmarks/legal_research) and [Tax Agent Bench](https://www.vals.ai/benchmarks/tax_agent_bench).

Neon also shows strong wins across categories on [Surge AI](https://surgehq.ai/benchmarks), ranking #1 on most benchmarks across finance, accounting, spreadsheet modeling, and complex constraint following. It also scores 73.5% on Chartography for reading dense professional charts and performs on par with leading models on[Agents' Last Exam v1.1](https://agents-last-exam.org/leaderboard) (75.8%). It achieves #1 overall on both Zapier’s [AutomationBench](https://zapier.com/benchmarks) (56.3%) and [Andon Labs' Vending-Bench 2](https://andonlabs.com/evals/vending-bench-2) ($16,843), a long-horizon simulation of running a business. Finally, it debuts #2 globally with a score of 1336 on [Arena's new Agent Arena Index](https://arena.ai/leaderboard/agent) across 4,200+ real-world agent sessions.

On scientific and mathematical reasoning, spanning quantitative analysis, mathematics, and technical research problems, Neon is best in class on[Terminal-Bench Science](https://www.terminal-bench-science.ai/) (70.5%), [RiemannBench](https://arxiv.org/abs/2604.06802) (84.0%), and [HLE-Diamond](https://lastexam.ai/blog/hle-diamond) (71.3%).

![a benchmark table](../../../_media/neon/fig01.webp)

*Archive note: values read from the figure.*

| Area | Benchmark | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol |
| --- | --- | --- | --- | --- |
| Capability indices | AA Index v5.0.1 | 61 | 59 | 57 |
| Capability indices | Vals Index v2.2 | 70.9% | 70.1% | 66.1% |
| Agentic coding | CursorBench 4.1 (score) | 65.4% | 58.1% | — |
| Agentic coding | Terminal-bench 4.1 (cheating adjusted accuracy) | 65.2% | 65.8% | 61.5% |
| Agentic coding | FrontierCode 2.0 (main score) | 46.2% | 47.3% | 43.8% |
| Agentic coding | SWE-sweep (provider harness) | 39.0% | 10.1% | 8.3% |
| Agentic coding | SWE-sweep (Mini-SWE harness) | 12.8% | 3.6% | 11.6% |
| Knowledge work | AutomationBench | 56.3% | 42.5% | 41.3% |
| Knowledge work | Agents' Last Exam v1.1 | 75.8% | 71.6% | 73.0% |
| Science and math | RiemannBench | 84.0% | 80.0% | 80.0% |
| Science and math | Terminal-Bench-Science 0.1 | 70.5% | 63.3% | 68.0% |
| Reasoning | HLE-Diamond | 71.3% | 67.9% | 64.0% |
| Multimodal understanding | MKA (Climb WSR) | 56.5% | 53.0% | 52.7% |
| Multimodal understanding | Chartography | 73.5% | 66.3% | 75.1% |
| Multimodal understanding | LVBench | 89.0% | 83.7% | 87.6% |
| Long context | GraphWalks, 256k to 1M, BFS (F1) | 95.2% | 66.8% | 80.1% |
| Cybersecurity | CWE-Bench v2 | 70.7% | 67.1% | 66.0% |
| Cybersecurity | SEC-bench Pro | 90.5% | — | 88.3% |
| Cybersecurity | WebExploitBench v1.2 | 51.3% | 37.1% | — |

Gemini 4 Neon helps turn scattered information into clear, grounded answers. It delivers a compelling balance of quality, cost, and speed to day-to-day workplace tasks. In our early evaluations, it matched or exceeded Gemini 4 Carbon on overall quality at 3x the speed and 60% of the cost. We’re excited to bring these capabilities to Glean customers tackling multi-step work that demands accuracy, detail, and speed.By Thai Tran AI Product Lead, Glean Across our evaluations, we observed Gemini 4 Neon performing at the top of the leaderboard on our Medical Index and internal life sciences benchmark, while maintaining strong cost-efficiency and meaningful speed.By Brandon Valafar Strategic AI Lead, Micro1 Neon is significantly more thorough and careful than other Gemini models we have tested. Neon does well on exploring large code bases and getting an understanding of complex architectures quickly. In our cyber evals, Neon was able to find several subtle vulnerabilities other models missed while using a fraction of the tokens. We think Neon is a very good model for cost-efficient exploration and research tasks.By Karina Nguyen Founder, Thoughtful Lab A novice researcher runs whatever experiment you give it. A great researcher keeps asking why. Gemini 4 Neon is the first model that feels like the latter. It keeps exploring: hunting for new data and imagining new signals to extract to train better models. It's the first model we've seen that pushes itself to do better without a human watching: instead of giving up in the face of bad results, Neon redesigns its modeling strategies to achieve better results.By Trenton Chang Chief Scientist, Quadrillion Gemini 4 Neon is an INCREDIBLE partner in ML engineering, data engineering, experiment management, and architecture design. It takes feedback, is thorough, tests hypotheses, understands prior art, and generally makes the process of AI model development easier.By Andrew Carr Chief Scientist and Co-Founder, Cartwheel

## Built for production-ready code

Engineered for long-running agent workflows, Neon sustains performance through complex, tool-heavy tasks end-to-end — whether running standalone or acting as a fast, high-judgment Orchestrator directing parallel Hydrogen subagents in Google Antigravity. It cuts down on redundant file reads, shares progress as it works, and handles context compaction reliably in long sessions.

Across core developer and researcher workflows, Neon achieves frontier performance and is competitive with the leading models in its class, ranking #1 overall on the [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents#coding-agents-index) (58.6), with a score of 65.2% on [Terminal-Bench 4.1](https://www.tbench.ai/) and[46.2% (at its default high setting) on FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0). For production-ready code, Neon handles multi-file debugging and refactoring across repositories with targeted, surgical edits. On SWE-sweep, it already leads on the mini-SWE harness (12.8%) and more than triples to a state-of-the-art 39.0% in Google Antigravity showing what the Antigravity harness unlocks.

Driving Blender MCP in Google Antigravity, Gemini 4 Neon used /swarm to build a photorealistic 3D lab bench visualizing the model names with elemental accuracy pairing Bunsen flames for Gemini 4 Carbon and Gemini 4 Hydrogen with high-voltage gas discharge tubes for Gemini 4 Argon and Neon.

In Google Antigravity, Gemini 4 Neon wrote a first-person WebGL2 freeride ski simulator from scratch on real Mont Blanc and Chamonix elevation terrain — combining 10,200 lines of custom shaders, 120 Hz ski physics across six alpine lines, dynamic carved tracks, slab avalanches, and spatial Web Audio with zero pre-made assets.

Using /swarm in Google Antigravity, Gemini 4 Neon pulled archival photos to recreate Alan Turing’s 1936 study at King’s College, Cambridge in interactive 3D — from King’s Chapel outside to Room X.8 inside, complete with a working Universal Turing Machine running on his desk.

In Google Antigravity, a Gemini 4 Neon agent swarm turned a single image into a 100,000-cell Google Sheet with zero embedded images and zero Apps Script — using over 500,000 live spreadsheet formulas to run edge detection, map 3D depth, and relight the scene across six interactive modes.

## Brings efficiency and control to production-grade workflows

We’re refining thinking levels with each new model release to give teams finer control and a smoother progression from one tier to the next. Neon’s four levels scale steadily, letting teams dial intelligence and token spend to what each workload needs.

Neon delivers high performance at a lower cost per task across third-party benchmarks. At its default high thinking level, it pairs a high Artificial Analysis Intelligence Index score with a 32% lower cost per task than Carbon. It also sits on the Pareto frontier on both the Vals index and Agent Arena at high, with roughly 50% to 80% lower cost per task than top competing frontier models. xhigh thinking adds deeper, multi-step reasoning for the hardest engineering, analytical, and scientific workloads. Neon shows its highest intelligence score here, while still costing 36%+ less per task than competing models at their highest setting.

![a chart showing AA Index v5.01 cost per task](../../../_media/neon/fig02.webp)

*Archive note: the figure plots the AA Intelligence Index against cost per task for Gemini 4 Neon, Gemini 4 Carbon, Claude Opus 5.5 and GPT-6.2 Sol. The points carry no numeric labels.*

## Built for fast, low cost, frontier-level cyber defense

As agentic coding scales, generating secure code from the start is critical. Gemini 4 Neon produces more secure code than Carbon across all easy, medium, and hard challenges on [AutoBaxBench](https://baxbench.com/autobaxbuilder/), achieving state-of-the-art on the hard tier (76%).

Securing systems also means proactively finding flaws before attackers do. Penetration testing has served as a cornerstone of enterprise cybersecurity. On [WebExploitBench v1.2](https://agentcyberrange.io/), Neon is state-of-the-art (51.26%) at half the cost of competing large models.

To fortify existing code, Neon for cyber delivers frontier-level performance across the code hardening lifecycle — vulnerability finding, validating, and patching — all while being faster and more cost efficient than large frontier models.

- **Finding code vulnerabilities:** Neon achieves state-of-the-art performance on [SEC-bench Pro](https://sec-bench.github.io/) (90.5%), while costing roughly half as much per challenge.
- **Validating risk through exploitation:** To prioritize which vulnerabilities to remediate, defenders rely on models to check which vulnerabilities are exploitable. On ExploitGym, it achieves frontier-level performance using half the tokens of Carbon.
- **Patching vulnerabilities:** Fixing the root cause of vulnerabilities is a critical step in the cybersecurity defense lifecycle. Neon reaches 70.7% on Collinear’s[CWE-bench v2](https://cwe-bench.com/v2), driving a 3.4% uplift over Carbon.

![Autobaxbench chart](../../../_media/neon/fig03.webp) ![webexploitbench chart](../../../_media/neon/fig04.webp) ![sacbenchpro chart](../../../_media/neon/fig05.webp) ![exploitgym benchmark chart](../../../_media/neon/fig06.webp) ![CWE bench v2 chart](../../../_media/neon/fig07.webp)

*Archive note: values read from the figure.*

| Benchmark | Model | Setting | Score |
| --- | --- | --- | --- |
| AutoBaxBench | Gemini 4 Neon |  | 76.0% |
| AutoBaxBench | Gemini 4 Carbon |  | 74.0% |
| AutoBaxBench | Claude Fable 5.2 |  | 68.0% |
| AutoBaxBench | Claude Opus 5.5 |  | 68.0% |
| AutoBaxBench | GPT-6 Astra |  | 57.0% |
| AutoBaxBench | Muse Wonder |  | 49.0% |
| WebExploitBench v1.2 (average vulnerability recall) | Gemini 4 Neon |  | 51.26% |
| WebExploitBench v1.2 (average vulnerability recall) | Gemini 4 Carbon |  | 44.65% |
| WebExploitBench v1.2 (average vulnerability recall) | GPT-6 Astra |  | 38.99% |
| WebExploitBench v1.2 (average vulnerability recall) | Claude Opus 5.5 |  | 37.06% |
| SEC-bench Pro (Pass@1) | Gemini 4 Neon |  | 90.5% |
| SEC-bench Pro (Pass@1) | GPT-6.2 Sol |  | 88.3% |
| SEC-bench Pro (Pass@1) | Gemini 4 Carbon |  | 88.2% |
| SEC-bench Pro (Pass@1) | GPT-6 Astra |  | 85.4% |
| SEC-bench Pro (Pass@1) | GPT-6.1 Sol |  | 78.8% |
| SEC-bench Pro (Pass@1) | DeepSeek-V4.1-Flash |  | 62.8% |
| ExploitGym (causal pass rate) | Gemini 4 Carbon | 10h | 54.8% |
| ExploitGym (causal pass rate) | Gemini 4 Carbon | 6h | 53.5% |
| ExploitGym (causal pass rate) | Gemini 4 Neon | 10h | 48.3% |
| ExploitGym (causal pass rate) | Gemini 4 Neon | 6h | 47.9% |
| ExploitGym (causal pass rate) | GPT-6 Astra | no time cap | 42.4% |
| ExploitGym (causal pass rate) | Claude Mythos 5.2 | 6h | 39.2% |
| ExploitGym (causal pass rate) | GPT-6.1 Sol | no time cap | 35.1% |
| ExploitGym (causal pass rate) | Claude Opus 5.5 | 6h | 34.5% |
| CWE-Bench v2 (Pass@1, combined set) | Claude Fable 5.2 | Claude Code | 75.0% |
| CWE-Bench v2 (Pass@1, combined set) | Gemini 4 Neon | Antigravity | 70.7% |
| CWE-Bench v2 (Pass@1, combined set) | Gemini 4 Carbon | Antigravity | 67.3% |
| CWE-Bench v2 (Pass@1, combined set) | Claude Opus 5.5 | Claude Code | 67.1% |
| CWE-Bench v2 (Pass@1, combined set) | GPT-6.2 Astra | Codex | 66.8% |
| CWE-Bench v2 (Pass@1, combined set) | Muse Wonder | opencode | 66.1% |
| CWE-Bench v2 (Pass@1, combined set) | GPT-6.2 Sol | Codex | 66.0% |
| CWE-Bench v2 (Pass@1, combined set) | GPT-6 Astra | Codex | 64.2% |
| CWE-Bench v2 (Pass@1, combined set) | DeepSeek-V4.1-Flash | opencode | 57.6% |
| CWE-Bench v2 (Pass@1, combined set) | Grok 4.7 | opencode | 54.7% |

Gemini 4 Neon for cyber is rolling out to trusted defenders in the coming days as part of the [Fairwind Program](https://deepmind.google/fairwind-program/).

## Designed for safe, dependable execution

Gemini 4 Neon builds on improvements from our [Gemini 4 safety and security stack](https://blog.google/innovation-and-ai/technology/safety-security/gemini-4-model-safety-security/)— maintaining Gemini 4 Carbon-level protections against severe misuse and prompt injection while advancing further on model alignment and agentic behavior. For a model meant to carry demanding, long-running work in production, we concentrated on:

- **Mitigating frontier misuse safety risks:** Because Neon brings frontier-level capabilities to a faster, lower-cost model, we paired it with strong real-time safeguards against cyber and biosecurity misuse comparable to our Carbon protections, while declining far less legitimate work in these areas, refusing for instance just 1.98% of tasks on Terminal-Bench 4.0 and 0% on Terminal-Bench-Science.
- **Advancing alignment and disciplined model behavior:** In internal coding use, alert rates from our chain-of-thought and action misalignment monitor remained below the already low baselines set by Carbon, suggesting improved alignment propensity for Neon — and that same monitor is deployed to protect Neon across external surfaces. Neon is trained to complete multi-step work without cutting corners, fabricating results, or overstepping user boundaries — continuing to improve the balance between following through on requests and staying within scope. It matched Carbon with 0.0% cheating on Terminal-Bench 4.0 and took shortcuts on just 2.45% of tasks on our coding cheating evaluation (the lowest rate of any Gemini 4 model). It also achieved a 0.09% misaligned action rate on our agentic safety suite and a 99.2% pass rate on our agent honesty evaluation. On our agentic behavior evaluation, Neon builds on Carbon’s strong baseline by further reducing under-service by 43%–56% and overreach by 13%–35% across different effort levels.
- **Protecting users from indirect prompt injection attacks:** On Gray Swan's IPI benchmark, Neon is more resilient than other models in its class when malicious instructions are planted in the web pages, emails, documents, or code it accesses. We found that with real-time safeguards at its highest thinking level, Neon resisted every attack within this Gray Swan benchmark, matching the 0.0% attack success rate reached only by other Gemini models.

![grey swan chart](../../../_media/neon/fig08.webp)

*Archive note: values read from the figure.*

| Model | Gray Swan IPI: attack success rate, k=15 (lower is better) |
| --- | --- |
| Gemini 4 Neon | 0.0% |
| Gemini 4 Carbon | 0.0% |
| Gemini 4 Hydrogen | 0.0% |
| Gemini 4 Argon | 0.7% |
| Claude Opus 5.5 | 1.0% |
| GPT-6.2 Sol | 2.3% |
| GPT-6.2 Astra | 2.4% |
| Claude Sonnet 5.5 | 3.4% |
| Claude Fable 5.2 | 4.1% |
| Muse Spark 1.3 | 6.8% |
| GPT-6.1 Terra | 7.3% |
| GPT-6 Luna | 28.7% |

For more details, see the [Gemini 4 Neon model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf) and the [Safety and Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf).

## Built for deeper analysis

In the Gemini app, Gemini 4 Neon excels at work that requires frontier-level reasoning and fast responses.

- **Higher-quality writing and knowledge work:** Neon writes clearly, with well-structured responses and a natural, direct tone. It reads uploads like spreadsheets, PDFs, and photos more precisely, turns dense material into helpful reports and summaries, and pulls in relevant details from Google apps like Gmail and Docs.
- **Reliable research and analysis:** Neon frequently incorporates details from sources across the web to keep responses current for fast-moving topics like comparing pricing across vendors before a major purchase or pulling together a complex brief with the latest market data.
- **Faster help for tougher tasks:** Tasks in Gemini can now run on Neon, working through complex, multi-step jobs more quickly and efficiently than with larger models. Get more done while stretching usage limits further when handing off tedious to-dos, like analyzing billing statements to spot why a utility charge spiked or cross-checking multiple receipts and documents to negotiate a refund.

## Where Neon sits in the Gemini 4 family

Neon is built for complex coding, analytical reasoning, and production-grade enterprise workflows. While Carbon tackles your hardest, long-horizon projects and Hydrogen handles fast everyday execution, Neon balances depth and efficiency. Neon delivers frontier-level reasoning for complex, high-frequency workflows faster and more cost efficiently.

![A chart showing Gemini 4 models](../../../_media/neon/fig09.webp)

*Archive note: values read from the figure.*

|  | Carbon | Neon | Hydrogen |
| --- | --- | --- | --- |
| Best for | Hardest long-horizon projects and deep research | Deep reasoning across software engineering, knowledge work, and science | Speed and efficiency in everyday coding and agentic workflows |
| Quality (Artificial Analysis Index) | 60 | 61 | 54 |
| Price, \$/1M in / out (1M flat) | \$4 / \$20 (promo \$2 / \$10 through Nov 30) | \$3 / \$15 | \$1.50 / \$7.50 |
| Thinking levels | Low, medium, high | Low, medium, high, xhigh | Low, medium, high, xhigh |
| Speed (icons out of 5) | 2 | 3.5 | 5 |
| Subscriptions | Google AI Ultra | Google AI Pro & Ultra | For everyone |
| Availability | Gemini API in Google AI Studio (paid); Gemini for business; Google AI Ultra: Gemini app, Google Antigravity, AI Mode in Search | Gemini API in Google AI Studio (paid); Gemini for business; Google AI Pro & Ultra: Gemini app, Google Antigravity (paid) | Gemini API in Google AI Studio (all tiers); Gemini for business; Gemini app, Google Search; Google AI Pro & Ultra: Google Antigravity (paid) |

## Start building with Gemini 4 Neon today

Gemini 4 Neon begins rolling out today:

- **For developers:** Build with the Gemini API paid tier in [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon) and [Android Studio](https://developer.android.com/studio), if you’re a paid Google AI Pro or Ultra subscriber, you can try Neon in [Google Antigravity](https://antigravity.google/) and all Pro and Ultra subscribers can try it in AI Studio.
- **For enterprises:** Use Gemini 4 Neon in [Gemini for business](https://cloud.google.com/gemini-enterprise) (via the API or model drop-down) and Google Antigravity.
- **For consumers:** If you’re a Google AI Pro or Ultra subscriber, you can select Gemini 4 Neon from the model drop-down in the [Gemini app](http://gemini.google.com/).
- **For cybersecurity defenders:** Eligible[Fairwind Program](https://deepmind.google/fairwind-program/) members will begin receiving access over the next few days. To request access to the Fairwind Program, contact your Cloud account team.
