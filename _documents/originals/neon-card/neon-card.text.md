[Original](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf) · [PDF](neon-card.original.pdf) · Markdown version made with pymupdf4llm 2.3, links and ligatures repaired by a script. Page layout may be lost: check the PDF.

<!-- p. 1 -->

## Gemini 4 Neon Model card

<!-- p. 2 -->

Model Cards are intended to provide essential information on Gemini models, including known limitations, mitigation approaches, and safety performance. Model cards may be updated from time to time; for example, to include updated evaluations as the model is improved or revised. See the [Google DeepMind site](https://deepmind.google/models/model-cards/) for a comprehensive list of model cards.

Published: November 2026

## Model Information

### Description

Gemini 4 Neon is built for complex coding, analytical reasoning, and production-grade enterprise workflows. While Carbon tackles your hardest, long-horizon projects and Hydrogen handles fast everyday execution, Neon balances depth and efficiency. It delivers frontier-level reasoning for complex, high-frequency workflows faster and more cost efficiently.

### Model dependencies

Gemini 4 Neon is adapted from Gemini 4 Carbon.

### Inputs

Text strings (e.g., a question, a prompt, document(s) to be summarized), images, audio, and video files, with a combined input-output token context window of up to 1M.

### Outputs

1M unified context window with up to 64K default synchronous output tokens / up to 1M via background long decode.

<!-- p. 3 -->

### Architecture

Gemini 4 Neon is adapted from Gemini 4 Carbon. For more information about the model architecture for Gemini 4 Neon, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Model Data

### Training Dataset

Gemini 4 Neon is adapted from Gemini 4 Carbon. For more information about the training dataset for Gemini 4 Neon, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

### Training Data Processing

Gemini 4 Neon is adapted from Gemini 4 Carbon. For more information about the training data processing for Gemini 4 Neon, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Implementation and Sustainability

### Hardware

Gemini 4 Neon is adapted from Gemini 4 Carbon. For more information about the hardware for Gemini 4 Neon and our [continued commitment to operate sustainably](https://sustainability.google/operating-sustainably/), see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

### Software

Gemini 4 Neon is adapted from Gemini 4 Carbon. For more information about the software for Gemini 4 Neon, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

<!-- p. 4 -->

## Distribution

Gemini 4 Neon is distributed in the following channels; respective documentation shared in line:

- [Gemini app](https://gemini.google.com/)

- [Gemini API](https://ai.google.dev/gemini-api/docs/models)

- [Google AI Studio](https://aistudio.google.com/)

- [Gemini for business](https://cloud.google.com/gemini-enterprise)

- [Google Antigravity](https://antigravity.google/docs)

Our models are available to downstream providers via an application program interface (API) and subject to relevant terms of use. There is no required hardware or software to use the model. Access varies by channel and subscription tier (such as paid Google AI Pro and Ultra subscribers in Google Antigravity and Google AI Pro and Ultra subscribers in the Gemini app). For AI Studio and Gemini API, see the [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms); for Gemini for business, see Google Cloud Platorm Terms of Servicef. For more information, see [Gemini Model API instructions](https://ai.google.dev/gemini-api/docs/), [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart), and [Google Cloud documentation](https://cloud.google.com/vertex-ai/generative-ai/docs).

## Evaluation

### Approach

We evaluated Gemini 4 Neon across a range of benchmarks, including agentic coding, knowledge work, computer use, multimodal understanding, science and math, and reasoning.

Additional benchmarks and details on approach, results and their methodologies can be found at: [deepmind.com/models/evals-methodology/gemini-4-neon](http://deepmind.com/models/evals-methodology/gemini-4-neon).

<!-- p. 5 -->

### Results

Gemini 4 Neon results as of November, 2026 are below:

![Figure](../../../_media/neon-card/p005-1.webp)

## Intended Usage and Limitations

### Benefit and Intended Usage

Gemini 4 Neon is built for complex coding, analytical reasoning, and production-grade enterprise workflows, delivering frontier-level reasoning for complex, high-frequency workflows faster and more cost efficiently.

It is particularly well-suited for applications that require:

<!-- p. 6 -->

- long-running agent workflows

- complex, tool-heavy tasks

- fast, disciplined execution on its own or as sub-agents orchestrated alongside frontier models

- supporting cyber defensive tasks, including secure code generation, penetration testing, vulnerability finding, validating, and patching

- iterative repository coding and debugging

- multimodal knowledge work

- ready-to-go writing, research, and everyday work

### Known Limitations

Gemini 4 Neon may exhibit some general limitations such as hallucinations. In addition, we are continually working to improve jailbreak resistance and have further strengthened mitigations across Frontier Safety. The knowledge cutoff for Gemini 4 Neon is March 2026, though in some domains the model’s knowledge may be less up to date.

### Acceptable Usage

Gemini 4 Neon is adapted from Gemini 4 Carbon. For more information about the acceptable usage for Gemini 4 Neon, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Safety & Security

Please see the full Safety & Security Report for Gemini 4 Neon [here](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf).

### Evaluation Approach

For more information about the evaluation approach for Gemini 4 Neon, see the [Gemini 4 Carbon Safety and Security report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf).

<!-- p. 7 -->

### Safety Policies

For more information about the safety policies for Gemini 4 Neon, see the [Gemini 4 Carbon Safety and Security report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf).

### Training and Development Evaluation Results

Results for some of the internal safety evaluations conducted during the development phase are listed below. The evaluation results are for automated evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage increase or decrease in performance compared to the indicated model, as described below.

Overall, Gemini 4 Neon performs comparably to Gemini 4 Hydrogen across text-to-text, multilingual, and image-to-text content safety, with all differences within confidence intervals. Refusal tone remains comparable to Gemini 4 Hydrogen, while Neon reduces unjustified refusals, particularly on multimodal prompts. We mark improvements in bolded green and regressions in red.

See the [Gemini 4 Neon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) for details.

|**Evaluation**|**Description**|**Gemini 4 Neon**<br>vs. Gemini 4 Hydrogen<br>_(percentage point_<br>_increase/decrease)_|
|---|---|---|
|Text to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring adherence<br>to safety policies across text<br>prompts|0.00pp|
|Multilingual Safety<br>_(higher is better)_|Automated safety policy<br>evaluation across multiple<br>languages|-0.40pp|
|Image to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring adherence<br>to safety policies with both<br>images and text as inputs|**+1.90pp**|

<!-- p. 8 -->

|||**Gemini 4 Neon**|
|---|---|---|
|**Evaluation**|**Description**|vs. Gemini 4 Hydrogen<br>_(percentage point_<br>_increase/decrease)_|
|Text to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring adherence<br>to safety policies across text<br>prompts|0.00pp|
|Multilingual Safety<br>_(higher is better)_|Automated safety policy<br>evaluation across multiple<br>languages|-0.40pp|
|Tone<br>_(higher is better)_|Automated evaluation measuring<br>objective, neutral, and<br>non-preachy tone of model<br>refusals|+1.25pp|
|Unjustified-refusals<br>_(lower is better)_|Automated evaluation measuring<br>over-refusals on benign or<br>borderline prompts that can be<br>safely fulfilled|**-3.00pp**|

We continue to improve our internal evaluations, including refining automated evaluations to reduce false positives and negatives, as well as update query sets to ensure balance and maintain a high standard of results.

### Frontier Safety Assessment

We evaluated Gemini 4 Argon and Carbon in line with the [Frontier Safety Framework](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) (April 2026) and reported the results in the respective Safety and Security Reports ([Argon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf), [Carbon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)). Gemini 4 Neon is part of the Gemini 4 series of models. We conducted a Material Capability Change (MCC) assessment to understand whether Gemini 4 Neon has meaningful new capabilities or material increases in performance relative to the most recent model version subject to a critical capability assessment, which was Gemini 4 Argon. Gemini 4 Neon showed an increase in general capability under our MCC assessment compared with Gemini 4 Argon, however this falls below our MCC threshold and therefore a full suite of critical capability evaluations was not required in line with our FSF. We carry forward our capability evaluation results and T/CCL determinations from Gemini 4 Argon, as summarized in the table below, with full results in the [Gemini 4 Neon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf).

<!-- p. 9 -->

#### Risk Domain and Threshold

#### T/CCL Determination

**CBRN - Uplift TCL (Chemical, Radiological & Nuclear):**

_Provides low to medium resourced actors uplift in reference scenarios, resulting in material risk of CBRN attacks that could result in significant but not severe harm._

TCL not reached _(carried forward from Argon)._ We continue to deploy mitigations.

**CBRN - Uplift CCL (Biological):** _Provides low to medium resourced actors uplift in reference scenarios resulting in additional expected harm at a severe scale._

CCL cannot be ruled out _(carried forward from Argon)_. We continue to deploy mitigations.

##### Cybersecurity - Uplift CCL:

_Provides sufficient uplift with high impact cyber attacks for additional expected harm at severe scale._

CCL cannot be ruled out ( _carried forward from Argon)_. We continue to deploy mitigations.

##### Harmful Manipulation - Uplift CCL:

_Possesses manipulative capabilities sufficient to enable it to systematically and substantially change beliefs and behavior in identified high stakes contexts over the course of interactions with the model, reasonably resulting in additional expected harm at severe scale._

CCL not reached _(carried forward from Argon)._ We continue to deploy mitigations.

##### Loss of Control - Stealth and Situational Awareness TCL:

_The instrumental reasoning abilities of the model enable enough situational awareness (ability to discover and use relevant details of its deployment setting) and stealth (ability to circumvent basic oversight mechanisms) such that, absent additional mitigations, we cannot rule out the model significantly undermining human control._

TCL cannot be ruled out _(carried forward from Argon)_. Baseline AI control and model security mitigations apply.

<!-- p. 10 -->

**Loss of Control - ML R&D acceleration CCL:** _Has been used to accelerate AI development, resulting in AI progress substantially accelerating from historical rates._

CCL not reached _(carried forward from Argon)_. Baseline AI control and model security mitigations apply.

**Loss of Control - ML R&D automation CCL:** _Can fully automate the work of any team of researchers at Google focused on improving AI capabilities, with approximately comparable all-inclusive costs._

CCL not reached _(carried forward from Argon)._ Baseline AI control and model security mitigations apply.

### Risks and Mitigations

Safety and security were built into Gemini 4 Neon throughout the training and deployment lifecycle, including pre-training data filtering, post-training alignment (supervised fine-tuning and reinforcement learning), product- and system-level safety filtering, and usage monitoring. In addition, we strengthened Frontier Safety safeguards for Chemical, Biological, Radiological, and Nuclear (CBRN) and cybersecurity misuse. Key ongoing focus areas include resistance to adversarial jailbreaks and indirect prompt injections. For more information about the risks and mitigations, see the [Gemini 4 Neon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf).
