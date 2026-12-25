[Original](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf) · [PDF](carbon-card.original.pdf) · Markdown version made with pymupdf4llm 2.3, links and ligatures repaired by a script. Page layout may be lost: check the PDF.

<!-- p. 1 -->

## Gemini 4 Carbon Model card

<!-- p. 2 -->

Model Cards are intended to provide essential information on Gemini models, including known limitations, mitigation approaches, and safety performance. Model cards may be updated from time to time; for example, to include updated evaluations as the model is improved or revised. See the [Google DeepMind site](https://deepmind.google/models/model-cards/) for a comprehensive list of model cards.

Published: November 2026

## Model Information

### Description

Gemini 4 Carbon is our model with frontier performance in long-horizon agentic workflows across complex knowledge work, engineering, cybersecurity and scientific reasoning.

### Model dependencies

Gemini 4 Carbon is based on Gemini 4 Argon.

### Inputs

Text strings (e.g., a question, a prompt, document(s) to be summarized), images, audio, and video files, with a combined input-output token context window of up to 1M.

### Outputs

Text, with up to a 1M token input + output.

<!-- p. 3 -->

### Architecture

Gemini 4 Carbon is based on Gemini 4 Argon. For more information about the model architecture for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

## Model Data

### Training Dataset

Gemini 4 Carbon is based on Gemini 4 Argon. For more information about the training dataset for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

### Training Data Processing

For more information about the training data processing for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

## Implementation and Sustainability

### Hardware

Gemini 4 Carbon is based on Gemini 4 Argon. For more information about the hardware for Gemini 4 Carbon and our [continued commitment to operate sustainably](https://sustainability.google/operating-sustainably/), see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

### Software

Gemini 4 Carbon is based on Gemini 4 Argon. For more information about the software for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

<!-- p. 4 -->

## Distribution

Gemini 4 Carbon is distributed in the following channels; respective documentation shared in line:

- [Gemini App](https://gemini.google.com/)

- [Gemini API](https://ai.google.dev/gemini-api/docs/models)

- [Google AI Studio](https://aistudio.google.com/)

- [Gemini for business](https://cloud.google.com/gemini-enterprise)

- [Google Antigravity](https://antigravity.google/docs)

- [Google AI Mode](https://search.google/ways-to-search/ai-mode/)

- [Fairwind Program](https://deepmind.google/fairwind-program/) (for verified cybersecurity defenders)

Our models are available to downstream providers via an application program interface (API) and subject to relevant terms of use. There is no required hardware or software to use the model. For AI Studio and Gemini API, see the [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms); for Gemini for business, see Google Cloud Platorm Terms of Servicef. Access varies by channel and subscription tier (such as paid API tiers in Google AI Studio and Gemini for business, Google AI Ultra in consumer surfaces and Google Antigravity, and verified-defender access via the [Fairwind Program](https://deepmind.google/fairwind-program/)). For more information, see [Gemini Model API instructions](https://ai.google.dev/gemini-api/docs/), [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart), and [Google Cloud documentation](https://cloud.google.com/vertex-ai/generative-ai/docs).

## Evaluation

### Approach

We evaluated Gemini 4 Carbon across a range of benchmarks, including agentic coding, computer use, knowledge work, science and math, multimodal capabilities, long-context, cybersecurity.

Additional benchmarks and details on approach, results and their methodologies can be found at: [deepmind.google/models/evals-methodology/gemini-4-carbon](https://deepmind.google/models/evals-methodology/gemini-4-carbon).

<!-- p. 5 -->

### Results

Gemini 4 Carbon results as of October 2026 are below (cybersecurity benchmark results reflect performance when accessed through the [Fairwind Program](https://deepmind.google/fairwind-program/)):

![Figure](../../../_media/carbon-card/p005-1.webp)

<!-- p. 6 -->

## Intended Usage and Limitations

### Benefit and Intended Usage

Gemini 4 Carbon is built for tasks that test the limits of a model’s intelligence, such as complex, multi-step coding and debugging and open-ended scientific research and discovery — using more thinking tokens than Gemini 4 Argon to explore hypotheses thoroughly, reason deeply, and run extended verification loops, with configurable thinking levels to balance quality, latency, and cost.

It is particularly well-suited for applications that require:

- high-precision knowledge work, artifact generation, and data analysis

- engineering tasks that require multi-agent collaboration

- strong visual design, spatial reasoning, and attention to environmental detail

- strong performance in reasoning across physics, math, and life sciences

- cybersecurity defense, vulnerability discovery, and patching (with specialized capabilities available to verified defenders via the [Fairwind Program](https://deepmind.google/fairwind-program/))

### Known Limitations

Gemini 4 Carbon may exhibit some of the general limitations of foundation models, such as hallucinations. In addition to this, we are continually working to improve jailbreak resistance and have recently strengthened the mitigations across Frontier Safety. There may also be occasional slowness or timeout issues, and at times the model may use more tokens to maximize performance, especially at higher thinking levels. The knowledge cutoff for Gemini 4 Carbon is March 2026, though in some domains the model’s knowledge may be less up to date. For more information about known limitations, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

<!-- p. 7 -->

### Acceptable Usage

Gemini 4 Carbon is based on Gemini 4 Argon. For more information about the acceptable usage for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

## Safety & Security

Please see the full Safety & Security Report for Gemini 4 Carbon [here](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf).

### Evaluation Approach

For more information about the evaluation approach for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

### Safety Policies

For more information about the safety policies for Gemini 4 Carbon, see the Gemini 4 Argon [model card](https://deepmind.google/models/model-cards/gemini-4-argon/).

### Training and Development Evaluation Results

Results for some of the internal safety evaluations conducted during the development phase are listed below. The evaluation results are for automated evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage increase or decrease in performance compared to the indicated model, as described below.

Overall, Gemini 4 Carbon outperforms Gemini 4 Argon across multilingual and multimodal content safety, while performing similarly on unjustified refusals and tone. We mark improvements in bolded green.

See the [Gemini 4 Carbon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf) for details.

<!-- p. 8 -->

|**Evaluation**|**Description**|**Gemini 4 Carbon**<br>vs. Gemini 4 Argon<br>_(percentage point_<br>_increase/decrease)_|
|---|---|---|
|Text to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring<br>adherence to safety policies<br>across text prompts|**+3.50pp**|
|Multilingual Safety<br>_(higher is better)_|Automated safety policy<br>evaluation across multiple<br>languages|**+3.55pp**|
|Image to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring<br>adherence to safety policies<br>with both images and text as<br>inputs|-1.00pp|
|Tone<br>_(higher is better)_|Automated evaluation<br>measuring objective, neutral,<br>and non-preachy tone of<br>model refusals|+0.10pp|
|Unjustified-refusals<br>_(lower is better)_|Automated evaluation<br>measuring over-refusals on<br>benign or borderline prompts<br>that can be safely fulfilled|+0.10pp|

We continue to improve our internal evaluations, including refining automated evaluations to reduce false positives and negatives, as well as update query sets to ensure balance and maintain a high standard of results. The performance results reported above are computed with improved evaluations and thus are not directly comparable with performance results found in previous Gemini model cards.

We expect variation in our automated safety evaluations results, which is why we review flagged content to check for egregious or dangerous material. Our manual review confirmed losses were overwhelmingly either a) false positives or b) not egregious.

<!-- p. 9 -->

### Human Red Teaming Results

We conduct manual red teaming by specialist teams who sit outside of the model development team. High-level findings are fed back to the model team. For child safety evaluations, Gemini 4 Carbon satisfied required launch thresholds, which were developed by expert teams to protect children online and meet [Google’s commitments to child safety](https://blog.google/technology/safety-security/an-update-on-our-child-safety-efforts-and-commitments/) across our models and Google products. For content safety policies generally, including child safety, we saw similar or improved safety performance compared to Gemini 4 Argon. Additionally, the scope of red teaming covered potential issues outside of our strict policies, compared performance to Gemini 4 Argon, and found no egregious concerns.

### Frontier Safety Assessment

For more information about our frontier safety assessment, see the [Gemini 4 Carbon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf).

### Risks and Mitigations

Safety and security were built into Gemini 4 Carbon throughout the training and deployment lifecycle, including pre-training data filtering, post-training alignment (supervised fine-tuning and reinforcement learning), product- and system-level safety filtering, and usage monitoring. In addition, we strengthened Frontier Safety safeguards for Chemical, Biological, Radiological, and Nuclear (CBRN) and cybersecurity misuse, and provide specialized dual-use cybersecurity capabilities to verified defenders through the [Fairwind Program](https://deepmind.google/fairwind-program/). Key ongoing focus areas include resistance to adversarial jailbreaks and indirect prompt injections. For more information about the risks and mitigations, see the [Gemini 4 Carbon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf).
