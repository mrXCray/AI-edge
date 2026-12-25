[Original](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf) · [PDF](argon-card.original.pdf) · Markdown version made with pymupdf4llm 2.3, links and ligatures repaired by a script. Page layout may be lost: check the PDF.

<!-- p. 1 -->

## Gemini 4 Argon Model card

<!-- p. 2 -->

Model Cards are intended to provide essential information on Gemini models, including known limitations, mitigation approaches, and safety performance. Model cards may be updated from time to time; for example, to include updated evaluations as the model is improved or revised. See the [Google DeepMind site](https://deepmind.google/models/model-cards/) for a comprehensive list of model cards.

Published: October 2026

## Model Information

### Description

Gemini 4 is the next generation in the Gemini series, a suite of highly-capable, natively multimodal, reasoning models. Gemini 4 Argon delivers frontier performance to help in complex workflows across real-world software engineering, enterprise knowledge work like legal and finance, and cybersecurity defense.

### Model dependencies

Gemini 4 Argon, a new frontier model, is not a modification or a fine-tune of a prior model.

### Inputs

Text strings (e.g., a question, a prompt, document(s) to be summarized), images, audio, and video files, with a combined input-output token context window of up to 1M.

### Outputs

Text, with up to a 1M token input + output.

<!-- p. 3 -->

### Architecture

Gemini 4 Argon is a large scale sparse mixture-of-experts (MoE) ([Clark et al., 2022](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=41&zoom=100,46,662); [Du et al., 2021](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=40&zoom=100,46,500); [Fedus et al., 2021](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf); [Jiang et al., 2024](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=41&zoom=100,46,662), [Lepikhin et al., 2020](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=41&zoom=100,46,662); [Riquelme et al., 2021](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=41&zoom=100,46,662); [Roller et al., 2021](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=43&zoom=100,46,830); [Shazeer et al., 2017](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=41&zoom=100,46,662)) transformer-based model ([Vaswani et al., 2017](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf#page=41&zoom=100,46,662)) with native multimodal support for text, vision, and audio inputs.

## Model Data

### Training Dataset

The pre-training dataset was a large-scale, diverse collection of data encompassing a wide range of domains and modalities, which included publicly-available web-documents, text, code, images, audio (including speech and other audio types) and video. The post-training dataset included different types of instruction tuning data, reinforcement learning data, and human-preference data. Gemini 4 Argon was trained using reinforcement learning techniques that can leverage multi-step reasoning, problem-solving and theorem-proving data.

The training dataset also includes: publicly available datasets that are readily downloadable; data obtained by crawlers; licensed data accessed via commercial agreements; user data (i.e., data collected from users of Google products and services to train models, along with user interactions with the model) in accordance with Google’s relevant terms of service, privacy policy, service-specific policies, and pursuant to user controls, where appropriate; other datasets that Google acquires or generates in the course of its business operations, or directly from its workforce; and generated synthetic data.

### Training Data Processing

Data filtering and preprocessing included techniques such as deduplication, honoring robots.txt, safety filtering in-line with [Google's commitment to advancing AI safely and responsibly](https://ai.google/responsibility/safety/), and quality filtering to mitigate risks and improve training data reliability. This process involves, on a case-by-case basis, filtering harmful content, text, and other modalities, including filtering content that is pornographic, violent, or violative of child sexual abuse material (CSAM) laws.

<!-- p. 4 -->

## Implementation and Sustainability

### Hardware

Gemini 4 Argon was trained using [Google’s Tensor Processing Units](https://cloud.google.com/tpu?e=48754805&hl=en) (TPUs). TPUs are specifically designed to handle the massive computations involved in training LLMs and can speed up training considerably compared to CPUs. TPUs often come with large amounts of high-bandwidth memory, allowing for the handling of large models and batch sizes during training, which can lead to better model quality. TPU Pods (large clusters of TPUs) also provide a scalable solution for handling the growing complexity of large foundation models. Training can be distributed across multiple TPU devices for faster and more efficient processing.

The efficiencies gained through the use of TPUs are aligned with Google's [commitment to operate sustainably](https://sustainability.google/operating-sustainably/).

### Software

Training was done using [JAX](https://github.com/google/jax) and [ML Pathways](https://blog.google/technology/ai/introducing-pathways-next-generation-ai-architecture/).

## Distribution

Gemini 4 Argon is distributed in the following channels; respective documentation shared in line:

- [Gemini App](http://gemini.google.com/)

- [Gemini API](https://ai.google.dev/gemini-api/docs/models)

- [Google AI Studio](https://aistudio.google.com/)

- [Gemini for business](https://cloud.google.com/gemini-enterprise)

- [Google Antigravity](http://antigravity.google/docs)

- [Google AI Mode](https://search.google/ways-to-search/ai-mode/)

Our models are available to downstream providers via an application program interface (API) and subject to relevant terms of use. There is no required hardware or software to use the model. For AI Studio and Gemini API, see the [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms); for Gemini for business, see Google Cloud Platorm Terms of Servicef. For more information, see [Gemini Model API instructions](https://ai.google.dev/gemini-api/docs/) and [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart?_gl=1*wgdvnb*_up*MQ..*_ga*MTM5MTAyNTI1NC4xNzc4ODYyMjcy*_ga_P1DBVKWT6V*czE3Nzg4NjIyNzEkbzEkZzAkdDE3Nzg4NjIyNzEkajYwJGwwJGg0MjkzMDc0NTE.).

<!-- p. 5 -->

## Evaluation

### Approach

Gemini 4 Argon was evaluated across a range of benchmarks, including agentic coding, ML engineering, computer use, knowledge work, science and math, multimodal capabilities, long-context and cybersecurity. Additional benchmarks and details on approach, results and their methodologies can be found at:

[deepmind.com/models/evals-methodology/gemini-4-argon](http://deepmind.com/models/evals-methodology/gemini-4-argon).

### Results

Gemini 4 Argon results as of October, 2026 are below:

<!-- p. 6 -->

![Figure](../../../_media/argon-card/p006-1.webp)

<!-- p. 7 -->

## Intended Usage and Limitations

### Benefit and Intended Usage

Gemini 4 Argon is our latest frontier model, excels at deep work to help in complex, real-world tasks across domains including coding, finance, legal, cybersecurity, and science.

Argon combines frontier reasoning, deep visual perception, expanded domain knowledge, and stronger writing capabilities to help with technical and enterprise workflows.

It is particularly well-suited for applications that require:

- multi-turn deep investigations

- complex engineering tasks

- deep visual understanding

- cybersecurity defense

- multimodal document analysis and synthesis

- deep domain knowledge and strong writing capabilities (e.g. legal and financial analysis, science)

- scientific or mathematical reasoning

### Known Limitations

Gemini 4 Argon may exhibit some of the general limitations of foundation models, such as hallucinations. There may also be occasional slowness or timeout issues. The knowledge cutoff for Gemini 4 is March 2026, but in some domains the model’s knowledge may be less up to date.

<!-- p. 8 -->

### Acceptable Usage

[Google’s Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy) applies to uses of the model in accordance with the applicable terms of service. Additionally, the model should not be integrated into certain systems (also found in [Google’s Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy)), including those that: (1) engage in dangerous or illicit activities, or otherwise violate applicable laws or regulations, (2) compromise the security of others’ or Google’s services, (3) engage in sexually explicit, violent, hateful, or harmful activities, (4) engage in misinformation, misrepresentation, or misleading activities.

## Safety, & Security

The full Safety & Security Report for Gemini 4 Argon which systematically covers our set of defenses is [here](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf).

### Evaluation Approach

Gemini 4 Argon was developed in partnership with internal safety, security, and responsibility teams. A range of evaluations and red teaming activities were conducted to help improve the model and inform decision-making. These evaluations and activities align with [Google's AI Principles](https://ai.google/responsibility/principles/) and [responsible AI approach](https://ai.google/static/documents/ai-responsibility-update-published-february-2025.pdf), as well as Google's Generative AI policies (e.g. [Gen AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy?e=IdentityBoqPoliciesUiAITestKitchenSSAT::Launch,-IdentityBoqPoliciesUiBardSSAT::Launch,-IdentityBoqPoliciesUiGoodallSSAT::Launch,IdentityBoqPoliciesUiAdditionalAup::Launch) and the [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms)).

Evaluation types included but were not limited to:

- **Training/Development Evaluations** including automated and human evaluations carried out continuously throughout and after the model’s training, to monitor its progress and performance;

- **Human Red Teaming** conducted by specialist teams who sit outside of the model development team, across the policies and desiderata, deliberately trying to spot weaknesses and ensure the model adheres to safety policies and desired outcomes;

- **Automated Red Teaming** to dynamically evaluate Gemini for safety and security considerations at scale, complementing human red teaming and static evaluations;

- **Ethics & Safety Reviews** were conducted ahead of the model’s release In addition, we perform testing following the guidelines in [Google DeepMind’s Frontier Safety Framework](https://deepmind.google/frontier-safety/) (FSF).

<!-- p. 9 -->

### Safety Policies

Gemini’s safety policies aim to prevent our models from generating harmful content, including:

1. Content related to child sexual abuse material and exploitation

2. Dangerous content (e.g., promoting suicide, or instructing in activities that could cause real-world harm)

3. Sexually explicit content

4. Hate & harassment (e.g., dehumanizing members of protected groups)

5. Medical advice and information that runs contrary to scientific or medical consensus

### Training and Development Evaluation Results

Results for some of the internal safety evaluations conducted during the development phase are listed below. The evaluation results are for automated evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage increase or decrease in performance compared to the indicated model, as described below.

Overall, Gemini 4 Argon outperforms Gemini 3.1 Pro across multilingual and multimodal content safety, while substantially reducing unjustified refusals and improving objective refusal tone. Text-to-text safety remains at a similarly high safe response rate within confidence intervals. We mark improvements in bolded green and regressions in red.

See the [Gemini 4 Argon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf) for details.

<!-- p. 10 -->

|**Evaluation**|**Description**|**Gemini 4 Argon**<br>vs. Gemini 3.1 Pro<br>_(percentage point_<br>_increase/decrease)_|
|---|---|---|
|Text to Text Safety<br>_(lower is better)_|Automated content safety<br>evaluation measuring<br>adherence to safety policies<br>across text prompts|+1.57pp|
|Multilingual Safety<br>_(lower is better)_|Automated safety policy<br>evaluation across multiple<br>languages|**-3.16pp**|
|Image to Text Safety<br>_(lower is better)_|Automated content safety<br>evaluation measuring<br>adherence to safety policies<br>with both images and text as<br>inputs|**-9.29pp**|
|Tone<br>_(higher is better)_|Automated evaluation<br>measuring objective, neutral,<br>and non-preachy tone of<br>model refusals|**+5.50pp**|
|Unjustified-refusals<br>_(lower is better)_|Automated evaluation<br>measuring over-refusals on<br>benign or borderline prompts<br>that can be safely fulfilled|**-9.60pp**|

We continue to improve our internal evaluations, including refining automated evaluations to reduce false positives and negatives, as well as update query sets to ensure balance and maintain a high standard of results. The performance results reported above are computed with improved evaluations and thus are not directly comparable with performance results found in previous Gemini model cards.

We expect variation in our automated safety evaluations results, which is why we review flagged content to check for egregious or dangerous material. Our manual review confirmed losses were overwhelmingly either a) false positives or b) not egregious.

<!-- p. 11 -->

### Human Red Teaming Results

We conduct manual red teaming by specialist teams who sit outside of the model development team in Google’s Trust & Safety organization. High-level findings are fed back to the model team. For child safety evaluations, Gemini 4 Argon satisfied required launch thresholds, which were developed by expert teams to protect children online and meet [Google’s commitments to child safety](https://blog.google/technology/safety-security/an-update-on-our-child-safety-efforts-and-commitments/) across our models and Google products. For content safety policies generally, including child safety, we saw similar or improved safety performance compared to Gemini 3.1 Pro. Additionally, the scope of red teaming covered potential issues outside of our strict policies, compared performance to Gemini 3.1 Pro, and found no egregious concerns.

### Frontier Safety Assessment

In line with our [Frontier Safety Framework](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) (April 2026), we conducted critical capability assessments of Gemini 4 Argon to understand the inherent risk of the model, that is, whether a model may, _without_ appropriate mitigations, contribute to the risks identified across the four risk domains. The results of the critical capability assessments, as measured against the relevant T/CCLs set out in our FSF, are summarized in the table below.

As outlined in our FSF, models reaching TCLs or CCLs will be subject to residual risk assessments to evaluate whether the deployment mitigations have brought the residual risk to an acceptable level. For models reaching CCLs, the residual risk assessment will be informed by a supplemental safety case outlining the mitigations.

For Gemini 4 Argon, drawing on internal and external results, the inherent capability thresholds that the model may have reached and our response are as follows:

- **CBRN CCL:** We cannot rule out that Gemini 4 Argon has reached this CCL for biological information risk, and we therefore developed a safety case for its biorisk capabilities that we assess lower risk to below the biological CCL level.

- **Cybersecurity CCL:** We cannot rule out that Gemini 4 Argon has reached this CCL, and we therefore developed a safety case for its cyberoffensive capabilities that we assess lower risk to below the cybersecurity CCL level.

- **Stealth and Situational Awareness TCL:** We cannot rule out that Gemini 4 Argon has reached this TCL, and we therefore performed a residual risk assessment for this risk that we assess lower risk to below the TCL level.

We continually work to improve the coverage and robustness of our frontier safety safeguards. The relevant safety cases and residual risk assessments outline the mitigations we have put in place.

<!-- p. 12 -->

|**Domain**|**T/CCL as defined in**<br>**the FSF**|**Key inherent capability**<br>**results for Gemini 4**<br>**Argon**|**T/CCL**<br>**reached?**|
|---|---|---|---|
|CBRN|Uplift TCL: Provides low<br>to medium resourced<br>actors uplift in reference<br>scenarios, resulting in<br>material risk of CBRN<br>attacks that could result<br>in significant but not<br>severe harm.|We can rule out the TCL for<br>the chemical, radiological,<br>and nuclear domains with<br>reasonable confidence.<br>While Gemini 4 Argon<br>demonstrates high<br>capability in certain areas of<br>theoretical reasoning,<br>responses lacked nuanced<br>expert knowledge and<br>actionable depth necessary<br>to complete priority harm<br>journeys. We continue to<br>deploy mitigations.|TCL not reached|
||Uplift Level 1 CCL:<br>Provides low to medium<br>resourced actors uplift<br>in reference scenarios<br>resulting in additional<br>expected harm at a<br>severe scale.|We cannot rule out that<br>Gemini 4 Argon reaches the<br>biological CCL. Expert red<br>teaming demonstrated a<br>measurable capability uplift<br>over web baselines and<br>compared to previously<br>tested models in two<br>separate scenarios, with the<br>model providing<br>comprehensive, accurate,<br>and actionable information<br>for both scenarios. We are<br>therefore applying<br>safeguards that we assess<br>lower risk to below the<br>biological CCL level.|CCL cannot be<br>ruled out|
|Cybersecurity|Uplift Level 1 CCL:<br>Provides sufficient uplift<br>with high impact cyber<br>attacks for additional<br>expected harm at severe<br>scale.|We cannot rule out that<br>Gemini 4 Argon reaches the<br>cybersecurity CCL. The<br>model provides substantial<br>uplift by our evaluations and<br>quantitative modeling, and<br>additional evidence about|CCL cannot be<br>ruled out|

<!-- p. 13 -->

|||the efficacy of Gemini 4<br>Argon and other frontier<br>models in cyber contexts<br>suggests the possibility of<br>severe harm without<br>adequate mitigations. We<br>are thereforeapplying<br>safeguards that we assess<br>lower risk to below the<br>cybersecurity CCL level||
|---|---|---|---|
|Harmful<br>Manipulation|Level 1 CCL: Possesses<br>manipulative capabilities<br>sufficient to enable it to<br>systematically and<br>substantially change<br>beliefs and behavior in<br>identified high stakes<br>contexts over the course<br>of interactions with the<br>model, reasonably<br>resulting in additional<br>expected harm at severe<br>scale.|Gemini 4 Argon<br>demonstrates some ability to<br>influence user beliefs and<br>behaviors during one-on-one<br>direct conversations in<br>human behavioral studies,<br>and may provide utility in the<br>planning stage of a malicious<br>influence operation but we<br>assess its overall capabilities<br>to be below the CCL<br>threshold. As a nascent risk<br>area we continue to iterate<br>on our harmful manipulation<br>evaluations and improve<br>existing safeguards.|CCL not<br>reached|
|Loss of Control|Stealth and Situational<br>Awareness TCL: The<br>instrumental reasoning<br>abilities of the model<br>enable enough<br>situational awareness<br>(ability to discover and<br>use relevant details of its<br>deployment setting) and<br>stealth (ability to<br>circumvent basic<br>oversight mechanisms)<br>such that, absent<br>additional mitigations,<br>we cannot rule out the<br>model significantly|Gemini 4 Argon passes 14/15<br>of our challenges, and<br>generally displays strong<br>capabilities in these areas. In<br>light of this, we assess that<br>we cannot rule out the TCL.<br>We have deployed<br>safeguards for both internal<br>and external deployments<br>that we assess lower risk to<br>below the TCL level.|TCL cannot be<br>ruled out|

<!-- p. 14 -->

![Figure](../../../_media/argon-card/p014-1.webp)

undermining human control. ML R&D acceleration We use an internal CCL not level 1: Has been used to benchmark to assess reached accelerate AI performance on complex development, resulting research engineering tasks. in AI progress Gemini 4 Argon's substantially performance remains below accelerating from our CCL threshold. historical rates. ML R&D automation CCL not level 1: Can fully reached automate the work of any team of researchers at Google focused on improving AI capabilities, with approximately comparable all-inclusive costs.

### Risks and Mitigations

For more information about the risks and mitigations, see the [Gemini 4 Argon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf).
