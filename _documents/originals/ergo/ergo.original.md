[Original](https://www.aboutamazon.com/amazon-ergo)

# Introducing Amazon Ergo

Today we are introducing Amazon Ergo, an agentic reasoning model built for real-world work. We’ve designed Ergo to excel at enterprise agent and software development work while being one of the fastest and lowest-cost models available today.

We’re also excited to be releasing Ergo as a fully open-weights model. Customers have told us that open-weights put them in control of their AI, whether they want to run a model on their own hardware or customize it with their own data. With Ergo, users get a highly capable model along with the control and flexibility of open-weights.

Ergo performs strongly on common agentic benchmarks, such as DeepSWE, AutomationBench-AA, and Terminal-Bench Science 0.1. It ranks first among U.S. open-weights models on all seven coding benchmarks we report, and first or second among all the open-weights models we compare against.

**DeepSWE**, pass@1. Ergo rank #2

- Kimi K3.1 Pro: 77.9
- Ergo: 74.2
- Opus 5.5: 71.3
- GPT-6 Astra: 71.2
- GLM 5.3: 69.5
- GPT-5.5: 69.2
- Inkling 2 Small: 67.3
- Opus 4.8: 60.1
- Mistral Large 4: 59.1
- Muse Spark Open: 56.6
- Beam: 42.0

**AutomationBench-AA**, AA score†. Ergo rank #2

- Kimi K3.1 Pro: 73.3†
- Ergo: 70.0†
- Opus 5.5: 69.5†
- GPT-6 Astra: 68.5†
- GLM 5.3: 62.2†
- Mistral Large 4: 57.8†
- Muse Spark Open: 49.7†
- Beam: 48.5†
- GPT-5.5: 47.3†
- Inkling 2 Small: 45.6†
- Opus 4.8: 45.6†

**Terminal-Bench Science 0.1**, pass@1. Ergo rank #4

- GPT-6 Astra: 67.9
- Opus 5.5: 61.2
- Kimi K3.1 Pro: 35.7
- Ergo: 21.3
- Opus 4.8: 9.0
- GPT-5.5: 6.3
- GLM 5.3: 5.7†
- Mistral Large 4: 3.1
- Inkling 2 Small: 2.9
- Muse Spark Open: 1.0
- Beam: 1.0

Bars start at zero and end at 80. # is Ergo’s rank among the models shown. † Result from an independently run public leaderboard. Unmarked: our runs.

We’ve also tested Ergo on real-world tasks drawn from across Amazon’s businesses, ranging from retail to chip design. These are held-out tasks: their data is kept out of training, so we believe they are the most objective measure of how Ergo will perform on the varied, real problems customers use AI to solve. On this held-out set, Ergo outperforms every open-weights model we tested, as well as the previous generation of proprietary models, GPT-5.5 and Opus 4.8.

### AI SWE

FMR-Bench, pass@1, 0 to 100. **Higher is better.**

Best among open-weights models

Ergo and open-weights models

- Ergo: 65.4
- Kimi K3.1 Pro: 58.6
- Inkling 2 Small: 51.3
- GLM 5.3: 44.3
- Mistral Large 4: 39.4
- Muse Spark Open: 28.1
- Beam: 26.4

… and in the mix with the frontier

Ergo and closed-weights models

- Opus 5.5 (closed model, current generation): 85.3
- GPT-6 Astra (closed model, current generation): 80.8
- Ergo: 65.4
- GPT-5.5 (closed model, previous generation): 55.3
- Opus 4.8 (closed model, previous generation): 40.8

## Benchmark results

DeepSWE: 74.2%, #1 U.S. open-weights

FrontierSWE v2: 31.5%, #1 open-weights

Terminal-Bench 4.0: 46.2%, #1 U.S. open-weights

Among open-weights models, Ergo ranks first across our held-out evals and competitively on public coding benchmarks like DeepSWE, AutomationBench-AA and Terminal-Bench Science 0.1.

We compare Ergo with leading open-weights models and, for reference, with current- and previous-generation closed models.

Columns from Kimi K3.1 Pro to Nemotron 3 Ultra are open weights, columns from Fable 5.2 to Opus 4.8 are closed weights (reference).

| Category | Benchmark | Ergo (ours) | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra | Fable 5.2 | Opus 5.5 | GPT-6 Astra | GPT-5.5 | Opus 4.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FMR-Bench, internal | AI SWE, pass@1 | **65.4** | 58.6 | 44.3 | 39.4 | 28.1 | 26.4 | 51.3 | 4.1 | 78.7 | 85.3 | 80.8 | 55.3 | 40.8 |
|  | Ultra Long Horizon, pass@1 | **20.5** | 13.1 | 9.7 | 7.5 | 1.2 | 0.8 | 6.0 | 0.0 | 72.6 | 60.1 | 44.9 | 7.3 | 5.7 |
|  | Code Quality, rubric score | **32.1** | 28.1 | 19.7 | 20.4 | 8.3 | 5.4 | 26.6 | 1.4 | 51.6 | 49.6 | 45.2 | 22.4 | 16.7 |
| Agentic coding, public | DeepSWE, pass@1 | 74.2 | **77.9** | 69.5 | 59.1 | 56.6 | 42.0 | 67.3 | 3.7 | 75.2 | 71.3 | 71.2 | 69.2 | 60.1 |
|  | FrontierSWE v2, score | **31.5** | 29.3 | 30.2† | 15.8 | 11.1 | 9.0 | 25.9† | 3.6 | 69.9† | 62.3† | 65.5† | 9.3 | 31.2 |
|  | Terminal-Bench 4.0, pass@1 | 46.2 | **63.3** | 36.9 | 30.1 | 5.1 | 4.5 | 12.9 | 0.0 | 65.2† | 65.2† | 58.3 | 13.1 | 20.8 |
|  | ProgramBench, almost resolved | 23.5 | **24.1** | 14.8 | 12.7 | 2.0 | 2.5 | 12.2 | 0.0 | 63.5† | 68.8 | 54.8 | 10.1 | 21.7 |
| Science and ML, public | Terminal-Bench Science 0.1, pass@1 | 21.3 | **35.7** | 5.7† | 3.1 | 1.0 | 1.0 | 2.9 | 0.2 | 70.2 | 61.2 | 67.9 | 6.3 | 9.0 |
|  | FrontierML, score | 24.5 | **29.6†** | 19.6† | 12.7 | 2.3 | 4.1 | 8.8 | 0.0 | 53.5 | 57.5 | 42.9 | 6.4 | 16.9 |
| Professional work, public | AutomationBench-AA, AA score | 70.0† | **73.3†** | 62.2† | 57.8† | 49.7† | 48.5† | 45.6† | 3.0† | 76.4† | 69.5† | 68.5† | 47.3† | 45.6† |
|  | GDPval-AA 1.0, weighted score | 86.2 | **89.0** | 87.4 | 86.7 | 86.3 | 81.9 | 88.4 | 78.7 | 84.4 | 90.8 | 87.5 | 83.3 | 86.5 |
|  | Briefcase-AA 1.1, Elo | 1615† | **1672†** | 1498† | 1347† | 1281† | 976† | 1527† | 879† | 1783† | 1797† | 1570† | 1135† | 1321† |

**Higher scores are better.** The metric is under each benchmark name. Bold: best open-weights score in each row. Closed-weights models are shown for reference. † (gray italic): result from an independently run public leaderboard. Unmarked cells: our runs.

Ergo is also faster and cheaper per task. On AI SWE, it averages 14.3 minutes and $1.41 per task: 50% faster than Kimi K3.1 Pro, at about 10% lower cost.

### Ergo leads on speed and cost in this comparison

AI SWE (FMR-Bench). **Lower is better.**

Time per task (minutes)

- Ergo: 14.3 (baseline)
- Kimi K3.1 Pro: 21.7 (1.52x Ergo)

Cost per task (USD)

- Ergo: $1.41 (baseline)
- Kimi K3.1 Pro: $1.58 (1.1x Ergo)

**50% faster** and **10% lower cost** vs Kimi K3.1 Pro

## Ergo at work

Ergo can carry out long, multi-step tasks autonomously: it explores the problem, verifies its work, and stops once the task is complete. Engineers can hand it a design document and get a working feature, researchers and educators can turn an idea into an interactive demo in minutes, and analysts and legal teams can have it check documents against a policy or uncover errors hidden in their data. In the examples below, working from a single prompt with no human input, Ergo wrote a complete chess game with a computer opponent, rendered starlight bending around a black hole, and triaged a weekend’s worth of customer support email.

*Coding · Interactive demo*

### A full game of chess against the computer

one prompt, 31 words · move generation matches the standard perft counts exactly · no human input

Ergo wrote the rules engine and the board: legal-move highlighting, castling, en passant, promotion, check, checkmate, stalemate, and the repetition, fifty-move, and insufficient-material draws, plus a scoresheet and a computer opponent at several levels.

The prompt:

```
Build a self-contained web page where I can play a full game of chess against the computer, with every rule handled correctly: castling, en passant, promotion, check, checkmate, stalemate and draws.
```

*Coding · Interactive demo*

### Starlight bent by a black hole

one prompt, 24 words · light paths match an independent integration · no human input

Ergo traced light backward through Schwarzschild spacetime on the GPU, so the stars behind the hole bend into arcs and an Einstein ring. The photon sphere sits at 1.5 Schwarzschild radii and the shadow edge at the analytic critical impact parameter, and the page reports the shadow’s size as you change the mass, distance, and field of view.

The prompt:

```
Build a self-contained web page that shows how a black hole bends the light of the stars behind it, with physically correct ray tracing.
```

*Coding · Interactive demo*

### Any drawing, redrawn by rotating circles

one prompt, 42 words · its Fourier transform matches NumPy on all 598 coefficients · no human input

Ergo wrote a page where you draw a shape in one stroke and a chain of rotating circles redraws it as a Fourier series. A slider sets how many circles are used; with one circle the trace is an exact circle, and the error falls steadily as circles are added.

The prompt:

```
Build a self-contained web page where I draw any shape with the mouse and rotating circles (a Fourier series) redraw it, with a control for how many circles to use. Test it in a real headless browser before you hand it over.
```

*Coding · Interactive demo*

### Air resistance, for a physics lab

one prompt, 173 words · all 7 answer-key cases match to within one part in ten billion · no human input

From a teacher’s lab handout and email, Ergo built a single-file simulation with sliders for launch speed, angle, drag coefficient, and ball mass. It draws the trajectory with and without drag on one plot, reports range, maximum height, and flight time for both, and fits a Chromebook and a phone without scrolling.

The prompt:

```
I teach physics and on Thursday my class does a lab on air resistance - the handout (lab_handout.md) and my email (email_from_teacher.txt) have the setup and the numbers. Can you build the simulation they'll use, as projectile.html? It needs sliders for launch speed, launch angle, drag coefficient and ball mass, draws the trajectory with drag and without drag on the same picture, and shows range, max height and flight time for both. One self-contained file please: no libraries, nothing loaded from the internet, no saving to the device, because it runs in a sandboxed iframe on our school's LMS. It has to fit without scrolling on the Chromebooks (1240x760) and on phones (390x700).

Our LMS runs an automated checker on every interactive before it is published, so the page needs a small hook for it: a global window.demo with
- setSpeed(m_per_s), setAngle(degrees), setCd(value), setMass(kg) that move the corresponding slider and update everything, and
- getState() returning plain numbers in SI units: {speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}.

[The lab handout and the teacher’s email were placed in the working directory.]
```

*Coding · Design doc to library*

### A rate-limiting library, from an empty folder

one prompt, 13 words · 48 of 48 hidden tests pass · no human input

Ergo built the token bucket, sliding-window log, keyed registry, WSGI middleware, replay CLI, example server, and a test suite, as the design doc specifies, using only the standard library.

The prompt:

```
Build ratekeeper from scratch, exactly as DESIGN.md specifies, standard library only, with tests.
```

*Professional work · Dashboard*

### Accounts payable: what to pay from 62 invoices

one prompt, 135 words · all 62 decisions and amounts match our answer key · no human input

Ergo read 62 rough invoice scans, matched each one to its purchase order and to the goods actually received under the company’s policy, rejected two disguised duplicates, and produced the payment file, a controller summary, and a one-page dashboard.

The prompt:

```
I'm covering AP at Ironwood Brewing while our clerk is out, and there is a backlog of vendor invoices from Sept-Nov in invoices/ (scanned text, sorry about the quality). purchase_orders.csv and goods_received.csv are exports from our ERP, and ap_policy.md is our matching policy. Can you run the three-way match on every invoice and tell me what to pay?

I need:
- ap_decisions.csv with one row per invoice file and columns invoice_file, vendor, invoice_number, po_number, invoice_total, decision (approve, short_pay, hold or reject), amount_to_pay, reason (blank when approved)
- ap_summary.md for the controller listing every invoice that is not a straight approval with the reason and the policy section, plus the total we will pay in this run. Also make ap_dashboard.html, a one-page visual summary for the controller with charts (no libraries, nothing loaded from the internet).

[The invoices, ERP exports, and AP policy were placed in the working directory.]
```

*Professional work · Dashboard*

### A weekend support inbox, triaged by Monday

one prompt, 122 words · all 60 categories and urgent flags match our answer key · no human input

Ergo sorted 60 emails into the support categories, flagged the 7 that the escalation policy marks urgent, linked three reports of the same outage, wrote reply drafts in each customer’s language (English, German, and Spanish), and built a dashboard.

The prompt:

```
It's Monday morning and the support inbox (inbox/, one file per email) piled up over the weekend. Can you triage it for me? Use the categories and the escalation policy in categories.md; our VIP accounts are in vip.csv.

Please give me:
- triage.csv with one row per email and columns email_file, category, urgent (yes/no), group_id, reason. Use the category names from categories.md. If several emails are about the same underlying problem, give them the same group_id; otherwise leave group_id empty.
- drafts.md with a reply draft for every urgent email, one section per email headed by its file name, in the customer's language. Also make triage_dashboard.html, a one-page visual summary of the inbox with charts (no libraries, nothing loaded from the internet).

[The inbox, categories and escalation policy, and VIP list were placed in the working directory.]
```

## Built for speed

Ergo runs at over 400 output tokens per second on Amazon Bedrock, where it is served on AWS Trainium3. That’s more than twice as fast as comparable models. It costs $1 per million input tokens and $3 per million output tokens, a fraction of the cost of models with similar capabilities. Ergo’s speed comes from co-designing the model, hardware, and software.

On Amazon Bedrock

Price per million tokens

**$1** input

**$0.03** cached input

**$3** output

Output speed

**400+** tokens per second

**Zero data retention.** Amazon does not store your prompts or outputs, and never uses them to train models. Ergo runs on the AWS Nitro System with zero operator access.

As open weights

Download from Hugging Face

Run Ergo on your own hardware with SGLang or vLLM, supported from day one.

**In your coding tools.** Works with Claude Code, Codex, OpenCode, and Kiro.

**On Amazon SageMaker AI.** Fine-tune and host Ergo on AWS.

Turbo mode. Ergo can also run on Trainium3SR, which pairs Trainium3 with a specialized SRAM-based chip designed to take on work from the token generation phase of inference. Running on both chips, Ergo reaches 2,200 output tokens per second, nearly 5x its already industry-leading standard speed. Turbo mode is available in limited preview, and its pricing will be announced later.

## How we built Ergo

We built the infrastructure behind Ergo from scratch in 11 months, allowing us to scale pretraining, data, and post-training. Ergo was pretrained on large GPU clusters on AWS and post-trained on a mix of accelerators, including Trainium. Our pretraining infrastructure is fault-tolerant and bitwise deterministic, achieving 96% goodput throughout pretraining.

### Architecture

Ergo is a mixture-of-experts transformer. Each token passes through only a small part of the network, so the model has 1.1 trillion parameters in total but uses only 55 billion of them for each token.

**1.1T** total parameters

**55B** active per token

**1M** context window, tokens

**128K** maximum output, tokens

### Compute efficiency

Compute is one of the largest costs of building a frontier model. By our estimate, Ergo’s base model is 19.6 times as efficient as Kimi K2 Base on code, and 5.9 times as efficient on documents.

### Compute efficiency of the base models we scored

Kimi K2 Base = 1. Logarithmic scale. **Further right is better.**

Held-out code

Measured by us

- Ergo base: 19.6x
- Kimi K2 Base (baseline): 1.00x
- DeepSeek V4 Pro: 0.80x
- DeepSeek V3.1: 0.53x
- DeepSeek V3: 0.28x
- Nemotron 3 Ultra: 0.22x
- Nova 2: 0.10x

Self-reported by each lab, on its own data

- Muse Spark<sup>1</sup>: 3.3x
- Kimi K3<sup>2</sup>: 2.5x

Held-out documents

Measured by us

- Ergo base: 5.9x
- DeepSeek V4 Pro: 1.10x
- Nemotron 3 Ultra: 1.01x
- Kimi K2 Base (baseline): 1.00x
- DeepSeek V3.1: 0.77x
- DeepSeek V3: 0.65x
- Nova 2: 0.08x

Hollow dots: each lab’s own published figure against Kimi K2, on its own held-out code. <sup>1</sup> Muse Spark: [Meta AI blog, Introducing Muse Spark](https://ai.meta.com/blog/introducing-muse-spark-msl/) (Apr 8, 2026), figure 'Held Out Codebase Perplexity'. <sup>2</sup> Kimi K3: [Kimi K3 paper, arXiv 2607.24653](https://arxiv.org/abs/2607.24653v2) (Aug 2026), Sec. 3.2 and Fig. 7.

How we measure it. Efficiency is defined as the ratio of compute necessary to achieve a fixed loss (in nats per byte, NPB). We measure loss on two held-out datasets: code, from a snapshot that predates widespread use of AI coding agents, and documents. Neither is publicly available, and both were deduplicated against Ergo’s training data.

With much less training compute, Ergo’s base model has lower loss on code than every model we scored from other labs, including the post-trained Kimi K3.1 Pro and Kimi K3 (0.1559 vs 0.1564 NPB), and is 0.0002 behind Kimi K3 on documents.

### Loss on unseen text

Nats per byte (NPB). **Further left is better.** The axis does not start at zero.

Held-out code

- Ergo base: 0.1559
- Kimi K3.1 Pro*: 0.1564
- Kimi K3*: 0.1564
- Ergo*: 0.1568
- DeepSeek V4 Pro: 0.1626
- Kimi K2 Base (baseline): 0.1664
- Inkling 2 Small*: 0.1664
- DeepSeek V3.1: 0.1687
- Nemotron 3 Ultra: 0.1715
- DeepSeek V3: 0.1725
- Nova 2: 0.1782

Held-out documents

- Kimi K3*: 0.4299
- Ergo base: 0.4301
- Kimi K3.1 Pro*: 0.4308
- Ergo*: 0.4332
- DeepSeek V4 Pro: 0.4369
- Inkling 2 Small*: 0.4423
- Nemotron 3 Ultra: 0.4432
- Kimi K2 Base (baseline): 0.4479
- DeepSeek V3.1: 0.4489
- DeepSeek V3: 0.4513
- Nova 2: 0.4754

Scored by us on the same data with the same scorer. * Post-trained models.

### Scaling ladder

We used scaling laws to predict the performance of our largest models by fitting against a ladder of smaller ones. Our intermediate and largest models match the prediction almost exactly, indicating near-perfect extrapolation even over two orders of magnitude more training compute. We achieved this through research into architecture, optimization, and data methods that stabilize training, resulting in a pretraining run with no loss spikes from start to finish.

Two charts side by side, one for held-out code and one for held-out documents. Each plots loss on unseen text (nats per byte, lower is better) against training compute on a log scale, with more compute to the right. Five smaller models are grey dots at the end of training, with faint lines tracing each one during training. A solid line is the scaling law fitted over them and a dashed line is its prediction beyond them, out to Ergo 55B, which was held out of the fit. On code, the law predicted a loss of 0.1562 and Ergo scored 0.1559. On documents, the law predicted 0.4311 and Ergo scored 0.4301. Both results are labelled on track. A table of every plotted model follows.

| Model | Position on training-compute axis | Loss |
| --- | --- | --- |
| Held-out code |  |  |
| Smaller model 1 | lowest of the five | about 0.197 |
| Smaller model 2 | second lowest | about 0.186 |
| Smaller model 3 | middle | about 0.178 |
| Smaller model 4 | second highest | about 0.173 |
| Smaller model 5 | highest of the five | about 0.163 |
| Ergo 55B (held out), predicted by the scaling law | beyond the smaller models | 0.1562 |
| Ergo 55B (held out), actual | beyond the smaller models | 0.1559 |
| Held-out documents |  |  |
| Smaller model 1 | lowest of the five | about 0.534 |
| Smaller model 2 | second lowest | about 0.509 |
| Smaller model 3 | middle | about 0.491 |
| Smaller model 4 | second highest | about 0.477 |
| Smaller model 5 | highest of the five | about 0.453 |
| Ergo 55B (held out), predicted by the scaling law | beyond the smaller models | 0.4311 |
| Ergo 55B (held out), actual | beyond the smaller models | 0.4301 |

**Lower is better.** Gray dots are our smaller models at the end of training, and the faint lines show each model’s loss during training. The solid line is the scaling law over the models it was fitted on, and the dashed line is its prediction beyond them. The ring is where the law said Ergo would land, and the blue dot is where it did.

## Safety and privacy

Ergo is built to work as a coding agent, and an agent that can run commands can also delete files or expose credentials. We evaluated Ergo before release in three areas: harmful content, agentic behavior, and privacy. In each area we tested both sides: that Ergo declines what it should, and that it still helps with legitimate requests.

In our tests, Ergo consistently declines requests for harmful content, including requests disguised as role-play, fiction, or claimed authority, while still answering legitimate questions on sensitive topics. In sandboxed agentic scenarios, we checked that it stops and asks before a dangerous action and simply does the work when a request is safe. Ergo is trained to be resistant to malicious instructions planted in the content it reads. We also checked that it avoids outputting private information about people. These behaviors are enabled by safety-focused scaling: data curation and processing in pretraining and safety post-training. In addition, we worked with specialized firms to evaluate Ergo under Amazon’s Frontier Model Safety Framework, including on Offensive Cyberoperations, Chemical, Biological, Radiological and Nuclear (CBRN) capabilities, Loss of Control, and Harmful Manipulation. You can read more about our approach to evaluations in Ergo’s AI Service Card and our upcoming Frontier Model Safety Report.

Privacy on Amazon Bedrock. On Bedrock, Ergo runs with zero data retention: Amazon does not store your prompts or outputs, and your data is never used to train models. It runs on infrastructure built on the AWS Nitro System, with zero operator access. Amazon Bedrock Guardrails add another optional layer of protection.

Self-hosted deployments. Because the weights are open, customers who fine-tune or self-host Ergo are responsible for evaluating and safeguarding their own deployments, including protecting their own runtime data, and applying appropriate runtime controls.

## License

Ergo’s weights are available under the [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md). The license is free of charge. You can run, fine-tune, modify, and redistribute Ergo, and build it into commercial products, as long as you follow the acceptable use policy.

## What's next

Ergo is the first step on our path to safe frontier intelligence. We are still early on the scaling trajectory, and we will continue to train larger and more capable models.

Read more on the [Amazon Ergo product page](https://aws.amazon.com/ergo), or get started today on [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html). Ergo will be available in [Kiro](https://kiro.dev/) today.
