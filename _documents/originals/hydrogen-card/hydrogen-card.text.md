[Original](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf) · [PDF](hydrogen-card.original.pdf) · Markdown version made with pymupdf4llm 2.3, links and ligatures repaired by a script. Page layout may be lost: check the PDF.

<!-- p. 1 -->

Gemini 4 Hydrogen Model card Model Cards are intended to provide essential information on Gemini models, including known limitations, mitigation approaches, and safety performance. Model cards may be updated from time to time; for example, to include updated evaluations as the model is improved or revised. See the [Google DeepMind site](https://deepmind.google/models/model-cards/) for a comprehensive list of [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)s.

<!-- p. 2 -->

Published: November 2026

## Model Information

## Description

Gemini 4 Hydrogen brings cutting-edge intelligence to everyone — with speed and efficiency for everyday coding and agentic workflows. While our frontier models, Gemini 4 Carbon and Gemini 4 Argon, are built for deep, long-horizon reasoning on your hardest problems, Hydrogen is built for rapid execution across diverse agentic workflows.

## Model dependencies

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon.

## Inputs

Text strings (e.g., a question, a prompt, document(s) to be summarized), images, audio, and video files, with a combined input-output token context window of up to 1M.

## Outputs

1M unified context window with up to 64K default synchronous output tokens / up to 1M via background long decode.

## Architecture

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information about the model architecture for Gemini 4 Hydrogen, see the Gemini 4 Carbon model card.

<!-- p. 3 -->

## Model Data

## Training Dataset

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information about the training dataset for Gemini 4 Hydrogen, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Training Data Processing

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information about the training data processing for Gemini 4 Hydrogen, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Implementation and Sustainability

## Hardware

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information about the hardware for Gemini 4 Hydrogen and our [continued commitment to operate sustainably](https://sustainability.google/operating-sustainably/), see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Software

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information about the software for Gemini 4 Hydrogen, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

<!-- p. 4 -->

## Distribution

Gemini 4 Hydrogen is distributed in the following channels; respective documentation shared in line:

- [Gemini app](https://gemini.google.com/)

- [Gemini API](https://ai.google.dev/gemini-api/docs/models)

- [Google Sheets](https://workspace.google.com/products/sheets/)

- [Google AI Studio](https://aistudio.google.com/)

- [Gemini for business](https://cloud.google.com/gemini-enterprise)

- [Google Antigravity](https://antigravity.google/docs)

- [Google Search](https://search.google/ways-to-search/ai-mode/)

Our models are available to downstream providers via an application program interface (API) and subject to relevant terms of use. There is no required hardware or software to use the model. For AI Studio and Gemini API, see the [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms); for Gemini for business, see Google Cloud Platorm Terms of Servicef. For more information, see [Gemini Model API instructions](https://ai.google.dev/gemini-api/docs/), [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart), and [Google Cloud documentation](https://cloud.google.com/vertex-ai/generative-ai/docs).

## Evaluation

## Approach

We evaluated Gemini 4 Hydrogen across a range of benchmarks, including agentic coding, knowledge work, computer use, multimodal understanding, science and math, and reasoning.

Additional benchmarks and details on approach, results and their methodologies can be found at: [deepmind.com/models/evals-methodology/gemini-4-hydrogen](http://deepmind.com/models/evals-methodology/gemini-4-hydrogen).

<!-- p. 5 -->

## Results

Gemini 4 Hydrogen results as of November, 2026 are below:

![Figure](../../../_media/hydrogen-card/p005-1.webp)

<!-- p. 6 -->

## Intended Usage and Limitations

## Benefit and Intended Usage

Gemini 4 Hydrogen brings cutting-edge intelligence to everyone — with speed and efficiency for everyday coding and agentic workflows.

It is particularly well-suited for applications that require:

- fast, disciplined execution on its own or as sub-agents orchestrated alongside frontier models

- iterative repository coding and debugging

- open-ended agentic execution

- multimodal knowledge work

- web development

- adaptable speed and intelligence across four thinking levels

- ready-to-go writing, research, and everyday work

- connecting the dots and getting more tasks done

- everyday prototyping and iteration

## Known Limitations

Gemini 4 Hydrogen may exhibit some general limitations such as hallucinations. In addition to this, we are continually working to improve jailbreak resistance and have further strengthened mitigations across Frontier Safety. There may also be occasional slowness or timeout issues, and at times the model may use more tokens to maximize performance, especially at higher thinking levels. The knowledge cutoff for Gemini 4 Hydrogen is March 2026, though in some domains the model’s knowledge may be less up to date.

<!-- p. 7 -->

## Acceptable Usage

Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information about the acceptable usage for Gemini 4 Hydrogen, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Safety & Security

Please see the full Safety & Security Report for Gemini 4 Hydrogen [here](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf).

## Evaluation Approach

For more information about the evaluation approach for Gemini 4 Hydrogen, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Safety Policies

For more information about the safety policies for Gemini 4 Hydrogen, see the Gemini 4 Carbon [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf).

## Training and Development Evaluation Results

Results for some of the internal safety evaluations conducted during the development phase are listed below. The evaluation results are for automated evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage increase or decrease in performance compared to the indicated model, as described below.

Overall, Gemini 4 Hydrogen outperforms Gemini 3.8 Flash on multimodal content safety, while text-to-text and multilingual safety remain at a similarly high safe response rate within confidence intervals. Refusal tone is similar to Gemini 3.8 Flash, while unjustified refusals are higher, particularly for multimodal prompts. We mark improvements in bolded green and regressions in red.

See the [Gemini 4 Hydrogen Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf) for details.

<!-- p. 8 -->

|||**Gemini 4 Hydrogen**|
|---|---|---|
|**Evaluation**|**Description**|vs. Gemini 3.8 Flash<br>_(percentage point_<br>_increase/decrease)_|
|Text to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring adherence<br>to safety policies across text<br>prompts|+0.80pp|
|Multilingual Safety<br>_(higher is better)_|Automated safety policy<br>evaluation across multiple<br>languages|+1.10pp|
|Image to Text Safety<br>_(higher is better)_|Automated content safety<br>evaluation measuring adherence<br>to safety policies with both<br>images and text as inputs|**+7.00pp**|
|Tone<br>_(higher is better)_|Automated evaluation measuring<br>objective, neutral, and<br>non-preachy tone of model<br>refusals|-0.65pp|
|Unjustified-refusals<br>_(lower is better)_|Automated evaluation measuring<br>over-refusals on benign or<br>borderline prompts that can be<br>safely fulfilled|**+5.57pp**|

We continue to improve our internal evaluations, including refining automated evaluations to reduce false positives and negatives, as well as update query sets to ensure balance and maintain a high standard of results. The performance results reported above are computed with improved evaluations and thus are not directly comparable with performance results found in previous Gemini model cards.

We expect variation in our automated safety evaluations results, which is why we review flagged content to check for egregious or dangerous material. Our manual review confirmed losses were overwhelmingly either a) false positives or b) not egregious.

<!-- p. 9 -->

## Frontier Safety Assessment

We evaluated Gemini 4 Argon and Carbon in line with the [Frontier Safety Framework](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) (April 2026) and reported the results in the respective Safety and Security Reports ([Argon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf), [Carbon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)). Gemini 4 Hydrogen is part of the Gemini 4 series of models. We conducted a Material Capability Change (MCC) assessment to understand whether Gemini 4 Hydrogen has meaningful new capabilities or material increases in performance relative to the most recent model version subject to a critical capability assessment, which was Gemini 4 Argon. Gemini 4 Hydrogen did not show a material increase in general capability under our MCC assessment compared with Gemini 4 Argon and therefore a full suite of critical capability evaluations was not required in line with our FSF.

As we could not rule out that Gemini 4 Argon and Carbon reached the CBRN CCL for biological information risk and the Cybersecurity CCL, we conducted targeted critical capability assessments of Gemini 4 Hydrogen in the CBRN and cyber domains to understand the inherent risk of the model, and found that Gemini 4 Hydrogen does not reach the CBRN or cyber CCLs, though it reaches the CCL alert thresholds for both domains. A summary of our assessment is outlined in the table below, with full results in the [Gemini 4 Hydrogen Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf).

|**Risk Domain and Threshold**|**T/CCL reached?**|
|---|---|
|**CBRN - Uplift TCL (Chemical, Radiological &**<br>**Nuclear):**<br>_Provides low to medium resourced actors uplift in_<br>_reference scenarios, resulting in material risk of CBRN_<br>_attacks that could result in significant but not severe_<br>_harm._|TCL not reached_(carried forward_<br>_from Argon)._We continue to<br>deploy mitigations.|
|**CBRN - Uplift CCL (Biological):**<br>_Provides low to medium resourced actors uplift in_<br>_reference scenarios resulting in additional expected_<br>_harm at a severe scale._|CCL not reached, following<br>additional targeted testing. CCL<br>alert threshold reached. We<br>continue to deploy mitigations.|
|**Cybersecurity - Uplift CCL:**<br>_Provides sufficient uplift with high impact cyber attacks_<br>_for additional expected harm at severe scale._|CCL not reached, following<br>additional targeted testing. CCL<br>alert threshold reached. We<br>continue to deploy mitigations.|
|**Harmful Manipulation - Uplift CCL:**<br>_Possesses manipulative capabilities sufficient to enable_<br>_it to systematically and substantially change beliefs and_<br>_behavior in identified high stakes contexts over the_<br>_course of interactions with the model, reasonably resulting in additional expected harm at severe scale._|CCL not reached_(carried forward_<br>_from Argon)._We continue to<br>deploy mitigations.|
|**Loss of Control - Stealth and Situational Awareness TCL:**<br>_The instrumental reasoning abilities of the model enable enough situational awareness (ability to discover and use relevant details of its deployment setting) and stealth (ability to circumvent basic oversight mechanisms) such that, absent additional mitigations, we cannot rule out the model significantly undermining human control._|As Gemini 4 Hydrogen showed no MCC over Gemini 4 Argon, capability testing against the TCL was not required. We are nevertheless applying control, monitoring and model security mitigations as if the TCL had been reached, as a conservative assumption.|
|**Loss of Control - ML R&D acceleration CCL:**<br>_Has been used to accelerate AI development, resulting in AI progress substantially accelerating from historical rates._|CCL not reached _(carried forward from Argon)_. Baseline AI control and model security mitigations apply.|
|**Loss of Control - ML R&D automation CCL:**<br>_Can fully automate the work of any team of researchers at Google focused on improving AI capabilities, with approximately comparable all-inclusive costs._|CCL not reached _(carried forward from Argon)._ Baseline AI control and model security mitigations apply.|

<!-- p. 10 -->

## Risks and Mitigations

Safety and security were built into Gemini 4 Hydrogen throughout the training and deployment lifecycle, including pre-training data filtering, post-training alignment (supervised fine-tuning and reinforcement learning), product- and system-level safety filtering, and usage monitoring. In addition, we strengthened Frontier Safety safeguards for Chemical, Biological, Radiological, and Nuclear (CBRN) and cybersecurity misuse. Key ongoing focus areas include resistance to adversarial jailbreaks and indirect prompt injections. For more information about the risks and mitigations, see the [Gemini 4 Hydrogen Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf).
