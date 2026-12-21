[Original](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/paper/MOSS_Image_Technical_Report.pdf) · [PDF](mossreport.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# **MOSS-Image Technical Report** 

**MOSI.AI**<sup>1</sup><sup>_,_2</sup><sup>_,_3</sup><sup>_,_4</sup><sup>_,_∗</sup> 

1MOSI Intelligence 2SII 3Fudan University 4Shanghai Jiao Tong University 

### **Abstract** 

Recent closed-source image generation systems can produce diverse visual content from simple compositions to information-dense graphics, yet open-weight text-to-image models still struggle with dense text and intricate layouts. To narrow this gap, we introduce **MOSS-Image** , an open generation system that combines high-fidelity visual synthesis with intent-aware composition. First, we pretrain a 5B single-stream diffusion transformer (DiT) from scratch with a carefully designed recipe, enabling bilingual long-form text rendering and precise layout control. Second, we develop an intention-aware agentic prompt enhancement (PE) module that translates diverse user requests into detailed content and layout specifications. Together, they enable **MOSS-Image** to generate text-rich and layout-coherent images. We further introduce LongLongTextBench ( **LLTB** ) for evaluating longform English and Chinese text rendering, and RealLayoutArena ( **RLA** ) for end-to-end layout-rich generation. **MOSS-Image** achieves state-of-the-art performance among open-weight models on **LLTB** , with an average text coverage of 96.3%. On **RLA** , **MOSS-Image** ranks second in the end-to-end system comparison, while its backbone ranks first among generators evaluated with shared enhanced prompts. We will release the model, training recipe, and evaluation framework to support further research and promote the text-to-image community. 

- **GitHub:** https://github.com/OpenMOSS/MOSS-Image 

- **Online Demo:** https://huggingface.co/spaces/OpenMOSS-Team/MOSS-Image **Hugging Face:** https://huggingface.co/collections/OpenMOSS-Team/moss-image 

### **1 Introduction** 

Text-to-image (T2I) foundation models have made substantial progress in visual quality, semantic alignment, and text rendering in recent years. Proprietary systems, such as GPT Image 2 [1], Seedream 5.0 Pro [2], Qwen Image 3.0 Pro [3], and Nano Banana Pro [4] have extended image generation from artistic creation to practical visual communication, such as infographics, user interfaces, and knowledge cards. Open-weight models, including Stable Diffusion [5], SDXL [6], FLUX [7], Qwen-Image [8], Z-Image [9], ERNIE-Image [10], and Boogu-Image [11], have made these capabilities increasingly accessible, yet they still struggle with dense text and intricate layouts. For such graphics, a plausible overall appearance does not guarantee legible text, complete content, or coherent spatial organization (Figure 1). At the same time, a concise request may specify only a topic and format, leaving the actual content, information hierarchy, and spatial organization to be developed. 

We attribute this gap to two coupled challenges: _rendering_ and _specification_ . _Rendering_ involves accurately 

> ∗Full contributors can be found in the Contributors section. 

1 

###### **Prompt:** “Design an English koala knowledge infographic.” 



<!-- Start of picture text -->
Open-source DiT Open-source DiT Our DiT MOSS-Image (ours) GPT Image 2<br>Native PE Our PE Our PE Our DiT + Our PE Proprietary reference<br>Natural-language prompt Natural-language prompt Layout prompt<br>Content error Unreadable small text Distorted characters Readable body text Reference text detail<br>Sparse information Garbled headings Structured sections Coherent layout Reference result<br>Uniform row layout Unreadable small text Residual text distortion Legible dense text<br>For visual comparison<br>Wrong birth-weight claim Fragmented composition Text-image overlap Explicit layout input<br><!-- End of picture text -->

**Figure 1 Complex graphic generation from a concise user request.** The examples illustrate differences in content, composition, and text rendering across generation configurations. **MOSS-Image** combines a pretrained diffusion transformer with prompt enhancement and optional explicit layout specifications. The proprietary output provides a visual reference; quantitative comparisons are reported in Section 5. 

reproducing long text and following spatial constraints. _Specification_ involves translating a concise user request into content and layout instructions, with a level of detail appropriate to the request. Neither capability alone is sufficient: detailed specifications do not guarantee faithful rendering, while rendering ability alone does not resolve the content and design decisions left unspecified by the user. This calls for a system that connects intent-aware specification with faithful rendering, and for evaluation that assesses the resulting designs end to end. 

To address these issues, we present **MOSS-Image** , which pairs a text-and-layout-capable generator with an agent that enriches sparse requests and designs deliberate layouts. On the generation side, we pretrain a 5B single-stream diffusion transformer (DiT) from scratch for dense bilingual text and multi-element graphics. Its recipe combines broad data retention, multi-granularity and structure-aware textual supervision, and progressive-resolution training; crucially, natural-language descriptions and explicit layout specifications are learned through a single text-conditioning pathway, so the model can follow either form. On the composition side, we develop an intention-aware agentic prompt enhancement (PE) module that routes each request to task-specific guidance and retrieves knowledge and visual references as needed. Unlike such generator-agnostic agents [12], which can only communicate through natural-language prompts, our enhancer turns brief requests into structured layouts that the DiT follows for precise composition control. 

To evaluate rendering, we introduce LongLongTextBench ( **LLTB** ) for long-form English and Chinese text, complementing LongTextBench and 7Bench. These benchmarks assess the execution of specified text or spatial constraints, but do not measure whether a complete system can select and organize content into a coherent design from a concise user request. We therefore introduce RealLayoutArena ( **RLA** ) to evaluate end-to-end generation of complex graphics from short design requests. Since a request can admit multiple valid designs, **RLA** uses blind pairwise human comparisons to jointly assess instruction following, content completeness, text readability, and visual organization. We further conduct prompt-strategy ablations and cross-backbone comparisons under shared enhanced prompts to disentangle the roles of specification and generator. 

2 

On **LLTB** , **MOSS-Image** achieves state-of-the-art performance among open-weight models with a Mean-6 score of 96.3, surpassing Qwen Image 2512 (64.9) by 31.4 percentage points. On **RLA** , **MOSS-Image** achieves 1698.70 Elo, ranking second in the end-to-end comparison, behind GPT Image 2 and ahead of Seedream 5.0 Pro. With shared enhanced natural-language prompts, our backbone achieves the highest rating at 1807.34 Elo. Prompt comparisons further show that detailed specifications substantially improve human preference over concise requests. 

Our contributions are summarized as follows: 

- **A pretrained foundation model for information-dense graphics.** We develop a 5B diffusion transformer pretrained from scratch that demonstrates strong bilingual long-form text rendering and layout control through a unified text-conditioning interface. We detail its pretraining recipe, including broad data retention, multi-granularity and structure-aware textual supervision, and progressive-resolution training, providing a practical foundation for further research on complex graphic generation. 

- **An agentic end-to-end generation system.** We build **MOSS-Image** by pairing the foundation model with an intention-aware agentic prompt enhancer that translates diverse user requests, even those of fewer than ten words, into detailed, executable generation specifications. Through task-specific routing, knowledge and visual reference retrieval, and structured layout planning, the system produces graphics that remain faithful to user intent while adapting their information density to what each request calls for, from minimalist designs to information-rich layouts. 

- **Benchmarks and systematic analysis.** We introduce **LLTB** , which evaluates bilingual text rendering under extended text lengths, and **RLA** , which evaluates complex graphic generation under realistic user requests at the system level. **MOSS-Image** achieves state-of-the-art open-weight performance on **LLTB** (96.3 Mean-6), ranks second in the end-to-end **RLA** comparison, and attains the highest rating under shared enhanced prompts. Prompt comparisons further assess the effects of content and layout details. 

### **2 System Overview** 

**MOSS-Image** pairs a pretrained text-and-layout generator with an intent-aware prompt enhancer (Figure 2). The enhancer turns a concise request into a content and layout specification; the generator renders that specification into an image. 

_Text and layout rendering._ To render long text and follow spatial constraints, we pretrain a 5B single-stream DiT from scratch. Natural-language descriptions and structured layouts share one text-conditioning pathway. Broad data retention, multi-granularity and structure-aware supervision, and progressive training build this capability. Section 3 details the model pretraining recipe. 

_Intent-aware prompt enhancement._ To resolve the content and design choices left unspecified by a short request, an agent selects task-specific guidance, retrieves knowledge and visual references as needed, and constructs detailed generation specifications. Its layout output uses the same textual interface learned by the generator. Section 4 describes this inference-time module. 

### **3 Pretraining Strategy** 

We pretrain a general-purpose text-to-image foundation model and evaluate the resulting backbone on long-form text rendering and layout control. Figure 3 summarizes the recipe: corpus construction, multigranularity and structure-aware textual supervision, and multi-stage DiT pretraining. This recipe develops the rendering module in Section 2; at inference, the enhancer in Section 4 supplies content and layout specifications through the same conditioning interface. 

3 



<!-- Start of picture text -->
Main data flow Generated Poster Infographic UI Gated Feed-Forward<br>Conditioning flow<br>Graphics +<br>User Instruction Gate<br>SiTU-GLU FFN<br>Design a bee anatomy Up / Gate → SiTU-GLU → Down<br>infographic/poster/UI.<br>Time<br>Scale + Shift modulation<br>Layout-Controllable t<br>Agentic Diffusion Transformer Image Decoder RMSNorm<br>Prompt Output Head Iterative denoising (×  T  steps)<br>Enhancer<br>1 Single-Stream DiT Block ×  N<br>Text Hiddenstate |  Image Hiddenstate<br>Task Routing ⋯ ⋯ Joint Self-Attention<br>DiT ×  N +<br>2 Gated Feed-Forward (SiTUGLU)<br>Reference Blocks Gate<br>Retrieval (single-stream) Shared Modulation (Scale / Shift) embeddingTimestep Output Linear<br>3 Joint Self-Attention  t Multi-head Self-Attention<br>ConstructionPrompt ⋯ ⋯ 4D RoPE 4D RoPE<br>Text tokens | Noised image tokens<br>Q-Norm K-Norm<br>Promptor 2-Layer Text-Only Transformer Query Key Value<br>Prompt + layout-<br>formatted prompt Text Encoder Scale + Shift Time<br>(optional) Prompt or Patchify + Linear Noise latent (initial latent) RMSNorm modulation t<br>layout-formatted prompt (optional)<br><!-- End of picture text -->

**Figure 2 Overview of MOSS-Image.** An intent-aware prompt enhancer constructs content and layout specifications from user requests, and a pretrained 5B single-stream DiT renders them into images through a shared text-conditioning interface. The right panel details the renderer’s joint self-attention and gated feed-forward components. 

_Backbone architecture._ The 5B single-stream DiT jointly processes text tokens from a frozen Qwen3.5-9B encoder and image latents from a frozen FLUX.2 VAE. Its blocks use joint self-attention, shared modulation [13], and SiTU-GLU feed-forward layers [14]. For an input **x** , let **g** = _𝑊𝑔_ **x** and **u** = _𝑊𝑢_ **x** . With the smooth cap _𝑐𝛽_ ( _𝑣_ ) = _𝛽_ tanh( _𝑣_ / _𝛽_ ), the SiTU-GLU layer computes 



<!-- Start of picture text -->
FFN( x ) =  𝑊𝑜 [︁ 𝑐𝛽 𝑔 ( g ) ⊙ sigmoid( g ) ⊙ 𝑐𝛽𝑢 ( u )]︁ , (1)<br><!-- End of picture text -->

where _𝑊𝑔 , 𝑊𝑢 , 𝑊𝑜_ are learned projections, _𝛽 𝑔 , 𝛽𝑢 >_ 0 control saturation, and ⊙ denotes elementwise multiplication. 

For 4D RoPE, each query or key head is partitioned as **z** = [ **z** _𝑟_ ; **z** _𝑡_ ; **z** _𝑤_ ; **z** _ℎ_ ] and assigned coordinates **p** = ( _𝑟, 𝑡, 𝑤, ℎ_ ) for reference index, sequence position, width, and height. We apply independent rotations to the four subspaces: 



<!-- Start of picture text -->
RoPE4 𝐷 ( z ,  p ) = [ 𝑅𝑟 ( 𝑟 ) z 𝑟 ;  𝑅𝑡 ( 𝑡 ) z 𝑡 ;  𝑅𝑤 ( 𝑤 ) z 𝑤 ;  𝑅 ℎ ( ℎ ) z ℎ ] ,<br>cos( 𝑝𝑎 𝜔𝑎,𝑗 ) − sin( 𝑝𝑎 𝜔𝑎,𝑗 ) . (2)<br>𝑅𝑎 ( 𝑝𝑎 ) = diag 𝑗<br>(︃sin( 𝑝𝑎 𝜔𝑎,𝑗 ) cos( 𝑝𝑎 𝜔𝑎,𝑗 ) )︃<br><!-- End of picture text -->

Here _𝑎_ ∈{ _𝑟, 𝑡, 𝑤, ℎ_ }, _𝑗_ indexes feature pairs, _𝜔𝑎,𝑗_ is the corresponding rotary frequency, and diag _𝑗_ assembles the rotation blocks. The coordinate _𝑡_ is a positional index, distinct from the diffusion timestep. Without reference inputs, _𝑟_ = 0 gives _𝑅𝑟_ (0) = _𝐼_ , leaving the reference subspace unrotated and yielding partial RoPE. Appendix A.1 gives the model configuration. 

#### **3.1 Pretraining Corpus Construction** 

We construct the corpus from ReLAION [15], OmniCorpus [16], DataComp [17], and additional public image-text datasets. Following source-specific build preprocessing, corpus preparation uses SSCD-based deduplication [18] and removal of AI-generated images using an in-house detector, reducing the corpus from 

4 



<!-- Start of picture text -->
(a) Corpus (b) Multi-granularity, structure-aware captions (c) Progressive training<br>keep broadly, then describe one image, several descriptions of it longer text, larger images<br>16 public sources 5.5B original caption “Pour L Amour Des Belles maximum tokens per sample<br>3.2B kept 2.3B Chosesfleurs deaquarellecerisier”amour all you need is love image text<br>removed: duplicates, AI images 8,192<br>short A flat lay of a watercolor painting of<br>cherry blossoms and the text “all you need is<br>No quality filtering love” surrounded by art supplies and cherry<br>OneIG text score blossom branches. 3,072<br>unfiltered 0.52<br>medium A top-down flat lay of a watercolor<br>filtered 0.12 (43% kept) painting .. . surrounding the black calligraphic 576<br>text “all you need is love”. ... Stage 1 Stage 2 Stage 3<br>Annotate artifacts instead “...bottomwithleft.”a watermark at the layout JSON (one element) {"type":"text", long reads:... ↵ allcenteredyou ↵ needblackis ↵calligraphylove ↵ .. . text that 2.1M steps256 px 2.1M steps512 px 0.31M steps ≤ 1024 2<br>“Thepixelated.”image quality is blurry and "text":""where":"center","bbox":[all420,350,780,700you \n need is], \n .. .love } ", ↵Meanoriginalmarkslengthscaptiona line21 / 77 / 235break20%, keptrecaptionstokens.in the 80%caption.Sampling:(1 : 1 : 1). Muon–AdamWablation29–33% itsfewerlossstepsinfellallfastertostages;thethroughout:samein aloss.1B<br><!-- End of picture text -->

**Figure 3 Pretraining recipe of MOSS-Image.** (a) After deduplication and AI-image removal, we keep all images and caption their artifacts instead of filtering them out. (b) A ReLAION sample with its original caption, three recaptions, and layout JSON (excerpts); the JSON’s object and text boxes are drawn in orange and blue. Visible text, marked in blue, is transcribed verbatim, line breaks (↵) included. (c) Maximum tokens per sample in each stage. 

approximately 5 billion to 3 billion images. We mix data sources in their original proportions. 

_No additional data filtering._ At this subsequent corpus-preparation stage, we apply no further filtering beyond deduplication and AI-image removal; this does not exclude quality filters already applied during source builds, such as the ReLAION NSFW and watermark checks. This is a deliberate pretraining choice, supported by preliminary filtering experiments, to retain broad visual coverage. Residual attributes such as watermarks, blurry faces, and compression artifacts are incorporated into the textual supervision rather than used as exclusion criteria. Appendix B provides dataset details, and Appendix B.2 describes the preliminary experiments. 

- **Annotate rather than filter.** We advocate preserving real-world data distributions by annotating undesirable attributes rather than filtering out images. 

#### **3.2 Multi-granularity and Structure-aware Supervision** 

_Descriptions at multiple granularities._ We caption images with gemma4 [19] at different semantic granularities: a short sentence, a medium paragraph, or a detailed description of composition, subjects, scene attributes, and visible text. These variants are defined by content rather than fixed token budgets. Training samples among available descriptions using domain-specific policies. Appendix C.1 details generation recipes, length statistics, and conditional sampling. 

_Explicit text and structure._ For a subset of images, we additionally construct structured annotations containing global descriptions and localized elements with bounding boxes, categories, and, where applicable, transcribed text and typography attributes. The documented annotation recipes validate JSON structure and coordinate constraints. During training, annotations are geometrically aligned and optional fields undergo stochastic dropout before serialization through the text-conditioning interface in Section 2. Appendix C.2 describes annotation checks, and Appendix C.3 details the schemas and preprocessing policies. 

_Preserving line structure._ We preserve line breaks in annotated text to match its arrangement in the image. This is important because accurate transcription specifies which words appear, while line breaks additionally 

5 

**Table 1** Pretraining stages. Checkpoint steps are counted separately within each stage. 

|Stage|Resolution|Text-token cap|Training step|
|---|---|---|---|
|1|256-pixel level|320|2,100,000|
|2|512, then 256/512|512→1024→2048|2,100,000|
|3|Mixed, area≤1024<sup>2</sup><br>|4096|370,000|
|4|Mixed, up to∼2×1024<sup>2</sup>|4096|520,000|



encode how they are organized across lines. Aligning the annotation with the visible line structure provides explicit supervision for multi-line text rendering. Section 6 examines this design through a case study. 

##### � **Text line breaks are also a form of layout.** 

#### **3.3 Pretraining Schedule and Optimization** 

_Progressive training._ Training increases image resolution and text-context capacity across three stages (Table 1). The final stage preserves aspect ratio, aligns image dimensions to multiples of 16, and caps target image area at 1024<sup>2</sup> pixels. We concatenate the condition fields, apply the Qwen chat template, and tokenize with a final-stage limit of 4096 text tokens. 

_Caption sampling ratios._ We mix original captions with multi-granularity recaptions. In the standard caption branch, original captions and recaptions are sampled at a 20:80 ratio when both are available, with uniform selection among valid recaption variants (1:1:1 for short/medium/long when all three are present). Missing alternatives fall back to available descriptions. We additionally annotate a selected subset of high-quality data with layout descriptions, serialized as bbox JSON, to provide explicit text and spatial supervision. These structured annotations are sampled according to domain-specific policies and annotation availability. Appendix C.1 provides the details. 

� Detailed annotations raise the performance ceiling; diverse annotations preserve generalization. 

_RoPE design._ Preliminary ablations (Appendix D) show similar overall image-generation performance across RoPE coordinate assignments, with trade-offs across metrics. We retain a dedicated reference-index axis _𝑟_ to allow future extensions to reference-conditioned generation. In the current setting without reference inputs, all tokens use _𝑟_ = 0, so its associated feature subspace remains unrotated, while the other axes encode sequence and spatial positions. This supports more references without changing the positional encoding. 

_Muon and convergence efficiency._ We choose hybrid Muon–AdamW for its sustained convergence advantage, applying Muon to eligible matrices and AdamW to the remaining parameters throughout pretraining. Our 1B ablation shows lower denoising loss in both early and late training, reaching losses of 0.41 and 0.403 with 33.2% and 28.6% fewer steps than AdamW, respectively. Appendix E reports the convergence curves and measurement protocol; final training settings are given in Appendix A.2. 

### **4 Agentic Prompt Enhancement** 

A concise user request leaves much of the literal content and visual organization unspecified. Our agentic prompt enhancer resolves these choices before rendering, turning user intent into content and layout conditions that the generator can execute. Our _Layout PE_ uses GPT-6 with modular task instructions at inference time. 

6 

**Table 2** Benchmark size and target-text length (characters). 

**Table 3** Layout control on 7Bench. 

||LongTextBench|**LLTB**(ours)|
|---|---|---|
|EN / ZH cases|160 / 160|120 / 120|
|Total chars.|38,489|321,545|
|Mean / Median|120.3 / 91|1,339.8 / 1,250|
|Min. / Max.|16 / 482|444 / 2,863|



|Model|mIoUdet ↑|AUC↑|
|---|---|---|
|GPT Image 2|0.30|0.16|
|Nano Banana Pro|0.33|0.16|
|Qwen Image 3.0 Pro|0.31|0.18|
|Seedream 5.0 Pro|0.33|0.18|
|Ideogram 4.0|0.44|0.20|
|**MOSS-Image**|**0.88**|**0.70**|



**Table 4 LLTB** coverage (%). Scores are weighted by target-unit count within each group; Mean-6 averages the six groups equally. See Appendix G.1 for details. 

|Model|EN-S↑|EN-M↑|EN-L↑|ZH-S↑|ZH-M↑|ZH-L↑|Mean-6↑|
|---|---|---|---|---|---|---|---|
||<br>|<br>**Clos**<br>|<br>**ed-source M**<br>|<br>**odels**<br>|<br>|<br>|<br>|
|Seedream 5.0 Pro|92.8|85.8|41.7|69.8|28.3|13.3|55.3|
|Qwen Image 3.0 Pro|89.8|94.3|96.2|98.9|97.9|88.5|94.3|
|Nano Banana Pro|98.8|99.6|**97.4**|98.1|94.2|91.4|96.6|
|GPT Image 2|**99.8**|**99.8**|97.3|**99.4**|**99.2**|**98.2**|**99.0**|
|||**Ope**|**n-source M**|**odels**||||
|FLUX.2|34.1|19.6|4.8|6.1|3.2|2.9|11.8|
|Krea 2 Raw|61.2|36.9|21.6|39.1|18.2|13.7|31.8|
|Z-Image Base|51.4|42.3|24.9|70.4|31.8|24.3|40.8|
|SenseNova U1|69.9|45.7|22.8|72.4|33.9|18.7|43.9|
|ERNIE Image|69.5|63.7|48.1|79.6|43.2|30.2|55.7|
|Ideogram 4.0|44.9|**97.9**|**97.5**|48.8|59.9|31.8|63.5|
|Qwen Image 2512|88.8|86.7|48.1|89.9|44.4|31.3|64.9|
|**MOSS-Image**|**98.0**|97.1|97.1|**96.3**|**96.7**|**92.4**|**96.3**|



_Intent-specific task routing._ GPT-6 selects task modules according to the requested medium. A shared core defines constraints, the JSON interface, and validation, while task-specific modules supply content and design guidance. Modules can be extended or customized without changing the interface or pretrained DiT. 

_Knowledge and visual context._ The agent retrieves relevant knowledge and inspects visual references as needed to develop the requested content and composition. It adapts the specification to the target canvas. Reference images guide this planning process without directly conditioning the DiT. 

_Executable layout planning._ The enhancer specifies literal text, elements, bounding boxes, typography, and spatial relationships in JSON. It checks user constraints, completeness, layout consistency, and text fit before passing the specification to the shared text-conditioning interface in Section 2. This connects intent-level planning to the renderer’s text and spatial control. Sections 5.4.1 and 5.4.2 compare prompts and backbones; Appendix F covers implementation and skill rules. 

### **5 Experiments** 

#### **5.1 Experimental Setup and Benchmarks** 

We separate evaluation of the pretrained generator from evaluation of complete generation systems. LongTextBench [20] and **LLTB** measure bilingual text rendering, while 7Bench [21] measures layout control. These evaluations use the **MOSS-Image** backbone without our agentic prompt enhancer. **RLA** evaluates complete systems on concise design requests. Baseline scores on LongTextBench are collected from public 

7 

reports, whereas all results on 7Bench, **LLTB** , and **RLA** are obtained through our own evaluation. Benchmark construction, generation settings, and evaluation protocols are specified in Appendix G. 

_LongTextBench saturation._ The collected LongTextBench results cluster between 96.05 and 98.85 overall (Appendix G.4). We therefore consider LongTextBench close to saturation for current strong models under its text-coverage metric. Its targets average only 120.3 characters (Table 2); near-ceiling scores on these relatively short targets offer limited discrimination of sustained long-text rendering ability. We retain the detailed results in the appendix and emphasize longer text conditions in our main evaluation. 

**_LongLongTextBench_** _._ We construct 240 literary-text rendering tasks, with 120 each in English and Chinese and three body-length bins. Table 2 compares the two benchmarks: **LLTB** averages 1,339.8 characters per target, approximately 11 _._ 1× LongTextBench, and contains 321,545 characters in total, approximately 8 _._ 4× as many. Its shortest target (444 characters) already approaches LongTextBench’s longest (482), shifting the evaluation toward dense, page-length text. We reuse the LongTextBench OCR and word/character multiset-recall metric. Coverage is computed within each language–length group and averaged equally across the six groups (Mean-6). Construction and scoring details are given in Appendix G.1. 

_RealLayoutArena._ We construct 61 tasks from manually selected design references: 20 posters, 20 infographics, and 21 user interfaces. Raters compare two outputs for the same short request, with model names hidden, considering instruction following, rendering quality, and spatial organization. We fit Bradley–Terry ratings on an Elo scale with asymptotic 95% confidence intervals; ties and _both bad_ count as half-wins. Appendix G.2 details the protocol. 

#### **5.2 Base DiT Evaluation** 

We first evaluate capabilities acquired by the pretrained backbone independently of our prompt enhancement pipeline. These results characterize the resulting model; they do not isolate the causal contribution of individual pretraining choices. 

_Text rendering._ We emphasize **LLTB** to assess rendering under substantially longer text conditions (Table 4); supplementary LongTextBench results are reported in Appendix G.4. **MOSS-Image** obtains 96.3 Mean-6 on **LLTB** , the highest score among the open-weight models listed in the table. Its scores on the longest English and Chinese conditions are 97.1 and 92.4, respectively. Text recall is high overall but lower for the longest Chinese texts. 

_Layout control._ Table 3 reports mean IoU over detected target objects (mIoUdet) and Layout AUC. **MOSSImage** achieves 0.88 and 0.70, respectively, compared with 0.44 and 0.20 for Ideogram 4, leading all evaluated models on both metrics. These results demonstrate precise object placement through the text-conditioning interface. Appendix G.4 details the evaluation protocol, filtered outputs, detection rates, and results including undetected objects. 

#### **5.3 End-to-End Evaluation on RLA** 

We compare nine end-to-end systems on the same short design requests.Figure 4(c) reports the results. Appendix G.2 describes the evaluation protocol and configurations. 

_End-to-end results._ **MOSS-Image** achieves 1698.70 Elo (95% CI: 1655.96–1741.43), ranking second behind GPT Image 2 (1844.35) and ahead of Seedream 5.0 Pro (1661.16), Qwen Image 3.0 Pro with PE (1614.84), and Nano Banana Pro (1590.19). These results demonstrate competitive end-to-end performance on complex graphic-design requests. 

8 

|**(a)** Generators under sha|red enhancedprompts|**(b)** Prompt stra|tegies|**(c)** End-to-end systems||
|---|---|---|---|---|---|
|ERNIE Image<br>**MOSS-Image**|**1807.3**<br>1748.5|**JSON layout**|**1622.9**|GPT Image 2<br>**MOSS-Image + Layout PE**|1844.4<br>**1698.7**|
|SenseNova U1|1689.2|Direct expansion|1541.5|Seedream 5.0 Pro|1661.2|
|Qwen Image 2512|1537.9|||Qwen Image 3.0 Pro+ PE|1614.8|
|Hunyuan Image 3 Instruct|1517.3|Detailed prompt|1509.2|Nano Banana Pro|1590.2|
|FLUX.2|1466.4|||ERNIE Image+ PE|1461.6|
|Z-Image Base|1399.5|Natural prompt|1506.2|Boogu Image+ PE|1328.2|
|LongCat Image|1328.1|Sh|11|Hunyuan Image 3 Instruct+ PE|1278.8|
|Krea 2 Raw|1300.0|ort request|08.7|Ideogram 4+ local PE|1123.5|
|100|0<br>1500<br>2000|10|00<br>1500<br>2000<br>i|10<br>i|00<br>1500<br>2000|
||Bradley|–Terry rating (Elo s|cale)<br>95% confid|ience interval||



**Figure 4** Human preference on **RLA** : (a) generators under shared enhanced natural-language prompts; (b) prompt strategies; and (c) end-to-end systems. Bars show Bradley–Terry ratings on an Elo scale with asymptotic 95% confidence intervals. Ratings are fitted separately for the three comparison groups. 

_Content quality and rendering fidelity._ Arena judgments jointly assess instruction following, content completeness, text readability, and visual organization. This evaluation captures whether a system can turn a concise request into a coherent, usable design. Supplementary GPT-6 rubric-based evaluations are reported in Appendix H. 

#### **5.4 Ablation Studies** 

We examine prompt configurations for **MOSS-Image** and compare generators under shared enhanced natural-language prompts. 

##### **5.4.1 Prompt Strategies** 

Figure 4(b) compares five strategies. _Short_ and _Detailed_ use original descriptions; _Direct expansion_ expands short requests without agentic routing or reference retrieval; _Natural_ and _JSON layout_ express Layout PE plans as prose and JSON. See Appendix G.3 for generation details. 

Detailed prompts and direct expansion obtain 1509.21 and 1541.45 Elo, respectively, compared with 1081.70 for short requests. These results demonstrate the value of supplying explicit content and design instructions. Among the five configurations, JSON layout achieves the highest rating (1622.87), while the natural-language configuration scores 1506.20. 

##### **5.4.2 Backbones under Shared Enhanced Natural Prompts** 

Figure 4(a) compares nine generators using the same natural-language rewrite of each Layout PE specification, without additional prompt enhancement. **MOSS-Image** achieves the highest rating at 1807.34 Elo (95% CI: 1727.44–1887.24), followed by ERNIE Image (1748.51) and SenseNova-U1 (1689.23). These results show the backbone follows detailed text-and-layout instructions. 

### **6 Case Study** 

_Layout-Guided Zero-Shot Modification._ Modifying the layout prompt enables targeted content replacement and element rearrangement while retaining the overall design. These changes are achieved through text-to-image regeneration without conditioning on the original image or additional training. Qualitative examples are provided in Appendix I. 

_Line-Break Alignment in Text Annotations._ We observe that prompts with explicit line breaks help the model establish the character content of each line earlier and more readily during denoising, leading to better final text rendering. Appendix J provides a qualitative comparison. 

9 

_Bounding-Box Coordinate Representations._ We observe that zero-centered absolute bounding-box coordinates generalize better to resolutions unseen during training than relative coordinates normalized to [0 _,_ 1000]. Appendix K provides a qualitative comparison. 

### **7 Related Works** 

A detailed discussion of related work is provided in Appendix L. 

### **8 Limitations** 

The current **MOSS-Image** backbone supports text-to-image generation but does not directly condition on reference images or support image editing. Extending the model to image-conditioned generation and iterative design refinement would broaden its use in creative workflows; these capabilities remain future work under our current computational budget. 

The prompt enhancer relies on external language models, whose limitations in aesthetic judgment, reference interpretation, and factual errors can reduce specification quality despite faithful rendering. 

### **9 Conclusion** 

We present **MOSS-Image** , an open complex graphic generation system built around a 5B diffusion transformer pretrained from scratch. Its training recipe combines broad image-text data, multi-granularity and structureaware supervision, and multi-stage resolution training. The resulting backbone supports strong bilingual long-form text rendering and layout control, while an agentic prompt enhancer translates concise requests into detailed generation specifications. **LLTB** and **RLA** evaluate rendering capability and complete-system performance, complemented by prompt-strategy and shared-prompt cross-backbone comparisons. 

**MOSS-Image** achieves state-of-the-art performance among open-weight models on **LLTB** with a Mean-6 score of 96.3. On **RLA** , **MOSS-Image** ranks second in the end-to-end comparison, while its backbone achieves the highest rating under shared enhanced natural-language prompts. The prompt comparisons show that supplying detailed content and design instructions improves human preference over concise requests. Together, these results support combining a capable renderer with explicit generation specifications for complex graphics. 

### **Contributors** 

##### **Project Lead** 

Zhe Xu<sup>∗</sup> , Donghua Yu<sup>∗</sup> , Qinyuan Cheng, Zhaoye Fei 

##### **Core Contributors** 

Zhe Xu, Donghua Yu, Tengyue Zhang, Yanbing Zhang 

##### **Contributors** 

Ying Zhu, Yinze Luo, Qianyi Wu, Zhiyu Zhang, Wenbo Zhang, Yiyang Zhang, Ruixiao Li, Yiwei Zhao, Qian Chen, Haowei Zhang, Tianyi Liang, Chenghao Liu, Qi Luo, Zhĳie Cao, Xiangyu Peng, Yang Gao, Shimin Li 

##### **Advisor** 

Xie Chen, Xipeng Qiu 

> ∗Equal Contribution. 

10 

### **References** 

- [1] OpenAI. GPT Image 2. `https://developers.openai.com/api/docs/models/gpt-image-2` , 2026. 

- [2] ByteDance Seed Team. Seedream 5.0 Pro. `https://seed.bytedance.com/en/seedream5_0_pro` , 2026. 

- [3] Qwen Team. Qwen Image 3.0. `https://qwen.ai/blog?id=qwen-image-3.0` , 2026. 

- [4] Google DeepMind. Nano Banana Pro. `https://deepmind.google/models/gemini-image/pro/` , 2025. 

- [5] Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn Ommer. High-resolution image synthesis with latent diffusion models, 2021. 

- [6] Dustin Podell, Zion English, Kyle Lacey, Andreas Blattmann, Tim Dockhorn, Jonas Müller, Joe Penna, and Robin Rombach. Sdxl: Improving latent diffusion models for high-resolution image synthesis. In _International Conference on Learning Representations_ , volume 2024, pages 1862–1874, 2024. 

- [7] Black Forest Labs. FLUX.2: Frontier Visual Intelligence. `https://bfl.ai/blog/flux-2` , 2025. 

- [8] Chenfei Wu, Jiahao Li, Jingren Zhou, Junyang Lin, Kaiyuan Gao, Kun Yan, Sheng-ming Yin, Shuai Bai, Xiao Xu, Yilei Chen, et al. Qwen-Image technical report. _arXiv preprint arXiv:2508.02324_ , 2025. 

- [9] Huanqia Cai, Sihan Cao, Ruoyi Du, Peng Gao, Aiming Hao, Steven Hoi, Zhaohui Hou, Shĳie Huang, Dengyang Jiang, Yuming Jiang, et al. Z-Image: An efficient image generation foundation model with single-stream diffusion transformer. _arXiv preprint arXiv:2511.22699_ , 2025. 

- [10] Jiaxiang Liu, Zhida Feng, Pengyu Zou, Zhenyu Qian, Tianrui Zhu, Jun Xia, Yuehu Dong, Yanzheng Lin, Honglin Xiong, Anqi Chen, et al. ERNIE-Image technical report. _arXiv preprint arXiv:2605.25347_ , 2026. 

- [11] Guoxuan Chen, Chufeng Xiao, Haoran Yang, Siyue Xie, Binxiao Huang, Ming Zhang, Cheuk Him Chau, Xinyu Fu, Yingzhao Lian, Tom S. Y. Li, et al. Boogu-Image-0.1: Boosting open agentic multimodal generation via understanding under a minimal budget. _arXiv preprint arXiv:2607.13125_ , 2026. 

- [12] Zekai Zhang, Jiahao Li, Jie Zhang, Kaiyuan Gao, Kun Yan, Lihan Jiang, Ningyuan Tang, Shengming Yin, Tianhe Wu, Xiaoyue Chen, et al. Qwen-Image-Agent: Bridging the context gap in real-world image generation. _arXiv preprint arXiv:2606.26907_ , 2026. 

- [13] Black Forest Labs. FLUX. `https://github.com/black-forest-labs/flux` , 2024. 

- [14] Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, Jianfeng Cai, Xinyuan Cai, Peizhou Cao, Yuxuan Cao, Ziwei Chai, Y Charles, et al. Kimi K3: Open frontier intelligence. _arXiv preprint arXiv:2607.24653_ , 2026. 

- [15] LAION. Releasing re-laion-5b: transparent iteration on laion-5b with additional safety fixes. `[https://laion.ai/](https://laion.ai/blog/relaion-5b/) [blog/relaion-5b/](https://laion.ai/blog/relaion-5b/) , 2024. Accessed: 30 aug, 2024. 

- [16] Qingyun Li, Zhe Chen, Weiyun Wang, Wenhai Wang, Shenglong Ye, Zhenjiang Jin, et al. Omnicorpus: A unified multimodal corpus of 10 billion-level images interleaved with text. In _The Thirteenth International Conference on Learning Representations_ , 2025. 

- [17] Samir Yitzhak Gadre, Gabriel Ilharco, Alex Fang, Jonathan Hayase, Georgios Smyrnis, Thao Nguyen, Ryan Marten, Mitchell Wortsman, Dhruba Ghosh, Jieyu Zhang, et al. Datacomp: In search of the next generation of multimodal datasets. _Advances in Neural Information Processing Systems_ , 36:27092–27112, 2023. 

- [18] Ed Pizzi, Sreya Dutta Roy, Sugosh Nagavara Ravindra, Priya Goyal, and Matthĳs Douze. A self-supervised descriptor for image copy detection. In _2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_ , pages 14512–14522. IEEE, 2022. 

- [19] Gemma Team, Sherif El Abd, Vaibhav Aggarwal, Robin Algayres, Alek Andreev, Olivier Bachem, Ian Ballantyne, Cormac Brick, Victor Cărbune, Michelle Casbon, et al. Gemma 4 technical report. _arXiv preprint arXiv:2607.02770_ , 2026. 

- [20] Zigang Geng, Yibing Wang, Yeyao Ma, Chen Li, Yongming Rao, Shuyang Gu, Zhao Zhong, Qinglin Lu, Han Hu, Xiaosong Zhang, Linus, Di Wang, and Jie Jiang. X-Omni: Reinforcement learning makes discrete autoregressive image generative models great again. _arXiv preprint arXiv:2507.22058_ , 2025. URL `https://arxiv.org/abs/2507.22058` . 

11 

- [21] Elena Izzo, Luca Parolari, Davide Vezzaro, and Lamberto Ballan. 7Bench: A comprehensive benchmark for layout-guided text-to-image models. In _International Conference on Image Analysis and Processing_ , pages 481–493. Springer, 2025. 

- [22] Yunfei Xie, Ce Zhou, Lang Gao, Juncheng Wu, Xianhang Li, Hong-Yu Zhou, Sheng Liu, Lei Xing, James Zou, Cihang Xie, and Yuyin Zhou. Medtrinity-25m: A large-scale multimodal dataset with multigranular annotations for medicine, 2024. URL `https://arxiv.org/abs/2408.02900` . 

- [23] Fengxiang Wang, Hongzhen Wang, Di Wang, Zonghao Guo, Zhenyu Zhong, Long Lan, Wenjing Yang, and Jing Zhang. Harnessing massive satellite imagery with efficient masked image modeling. _arXiv preprint arXiv:2406.11933_ , 2025. 

- [24] Tianyu Zhu, Myong Chol Jung, and Jesse Clark. Generalized contrastive learning for multi-modal retrieval and ranking, 2024. 

- [25] Chenyang Liu, Keyan Chen, Rui Zhao, Zhengxia Zou, and Zhenwei Shi. Text2earth: Unlocking text-driven remote sensing image generation with a global-scale dataset and a foundation model. _IEEE Geoscience and Remote Sensing Magazine_ , pages 2–23, 2025. doi: 10.1109/MGRS.2025.3560455. 

- [26] Ollin Boer Bohan. Megalith-10M. `https://huggingface.co/datasets/madebyollin/megalith-10m` , 2024. 

- [27] Aaron Gokaslan, A Feder Cooper, Jasmine Collins, Landan Seguin, Austin Jacobson, Mihir Patel, Jonathan Frankle, Cory Stephenson, and Volodymyr Kuleshov. Commoncanvas: An open diffusion model trained with creative-commons images. _arXiv preprint arXiv:2310.16825_ , 2023. 

- [28] Alex Jinpeng Wang, Dongxing Mao, Jiawei Zhang, Weiming Han, Zhuobai Dong, Linjie Li, Yiqi Lin, Zhengyuan Yang, Libo Qin, Fuwei Zhang, et al. Textatlas5m: A large-scale dataset for dense text image generation. _arXiv preprint arXiv:2502.07870_ , 2025. 

- [29] Dawei Dai, Xu Long, Li Yutang, Zhang Yuanhui, and Shuyin Xia. Humanvlm: Foundation for human-scene vision-language model, 2024. URL `https://arxiv.org/abs/2411.03034` . 

- [30] chestnutlzj. t-e-x-t-re-c-a-p. `https://huggingface.co/datasets/chestnutlzj/t-e-x-t-re-c-a-p` , 2026. Hugging Face dataset repository. Accessed September 24, 2026. 

- [31] Hyeonwoo Noh, Andre Araujo, Jack Sim, Tobias Weyand, and Bohyung Han. Large-scale image retrieval with attentive deep local features. In _Proceedings of the IEEE International Conference on Computer Vision_ , 2017. 

- [32] Babak Saleh and Ahmed Elgammal. Large-scale classification of fine-art paintings: Learning the right metric on the right feature. _arXiv preprint arXiv:1505.00855_ , 2015. 

- [33] Bolei Zhou, Agata Lapedriza, Aditya Khosla, Aude Oliva, and Antonio Torralba. Places: A 10 million image database for scene recognition. _IEEE Transactions on Pattern Analysis and Machine Intelligence_ , 2017. 

- [34] Sixiang Chen, Jianyu Lai, Jialin Gao, Tian Ye, Haoyu Chen, Hengyu Shi, Shitong Shao, Yunlong Lin, Song Fei, Zhaohu Xing, Yeying Jin, Junfeng Luo, Xiaoming Wei, and Lei Zhu. Postercraft: Rethinking high-quality aesthetic poster generation in a unified framework. _arXiv preprint arXiv:2506.10741_ , 2025. 

- [35] Jiawei Yang, Zhengyang Geng, Xuan Ju, Yonglong Tian, and Yue Wang. Representation Fréchet loss for visual generation. _arXiv preprint arXiv:2604.28190_ , 2026. 

- [36] Ideogram AI. Ideogram 4. `https://ideogram.ai/blog/ideogram-4.0/` , 2026. 

- [37] William Peebles and Saining Xie. Scalable Diffusion Models with Transformers. _arXiv preprint arXiv:2212.09748_ , 2022. URL `https://arxiv.org/abs/2212.09748` . 

- [38] Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim Entezari, Jonas Müller, Harry Saini, Yam Levi, Dominik Lorenz, Axel Sauer, Frederic Boesel, Dustin Podell, Tim Dockhorn, Zion English, Kyle Lacey, Alex Goodwin, Yannik Marek, and Robin Rombach. Scaling rectified flow transformers for high-resolution image synthesis. _arXiv preprint arXiv:2403.03206_ , 2024. URL `https://arxiv.org/abs/2403.03206` . 

- [39] Qwen Team. Qwen-Image-2.1: Compact, efficient, and unified image creation, 2026. URL `[https://qwen.ai/](https://qwen.ai/blog?id=qwen-image-2.1) [blog?id=qwen-image-2.1](https://qwen.ai/blog?id=qwen-image-2.1) . 

12 

- [40] Haiwen Diao, Jiahao Wang, Chenjing Ding, Hanming Deng, Jiangnan Chen, Ruixi Zhang, Ruohui Wang, Wenwen Tong, Xiangyu Fan, Yubo Wang, et al. SenseNova-U1.5: Towards native unified visual intelligence. _arXiv preprint arXiv:2609.11929_ , 2026. 

- [41] Junsong Chen, Jincheng Yu, Chongjian Ge, Lewei Yao, Enze Xie, Yue Wu, Zhongdao Wang, James Kwok, Ping Luo, Huchuan Lu, and Zhenguo Li. PixArt- _𝛼_ : Fast training of diffusion transformer for photorealistic text-to-image synthesis. _arXiv preprint arXiv:2310.00426_ , 2023. URL `https://arxiv.org/abs/2310.00426` . 

- [42] Yukang Yang, Dongnan Gui, Yuhui Yuan, Weicong Liang, Haisong Ding, Han Hu, and Kai Chen. GlyphControl: Glyph conditional control for visual text generation. _arXiv preprint arXiv:2305.18259_ , 2023. URL `[https://arxiv.](https://arxiv.org/abs/2305.18259) [org/abs/2305.18259](https://arxiv.org/abs/2305.18259) . 

- [43] Jingye Chen, Yupan Huang, Tengchao Lv, Lei Cui, Qifeng Chen, and Furu Wei. TextDiffuser: Diffusion models as text painters. _arXiv preprint arXiv:2305.10855_ , 2023. URL `https://arxiv.org/abs/2305.10855` . 

- [44] Yuxiang Tuo, Wangmeng Xiang, Jun-Yan He, Yifeng Geng, and Xuansong Xie. AnyText: Multilingual visual text generation and editing. _arXiv preprint arXiv:2311.03054_ , 2023. URL `https://arxiv.org/abs/2311.03054` . 

- [45] Yuxiang Tuo, Yifeng Geng, and Liefeng Bo. AnyText2: Visual text generation and editing with customizable attributes. _arXiv preprint arXiv:2411.15245_ , 2024. URL `https://arxiv.org/abs/2411.15245` . 

- [46] Jingye Chen, Yupan Huang, Tengchao Lv, Lei Cui, Qifeng Chen, and Furu Wei. TextDiffuser-2: Unleashing the power of language models for text rendering. _arXiv preprint arXiv:2311.16465_ , 2023. URL `[https://arxiv.org/](https://arxiv.org/abs/2311.16465) [abs/2311.16465](https://arxiv.org/abs/2311.16465) . 

- [47] Lvmin Zhang, Anyi Rao, and Maneesh Agrawala. Adding conditional control to text-to-image diffusion models. _arXiv preprint arXiv:2302.05543_ , 2023. URL `https://arxiv.org/abs/2302.05543` . 

- [48] Chong Mou, Xintao Wang, Liangbin Xie, Yanze Wu, Jian Zhang, Zhongang Qi, Ying Shan, and Xiaohu Qie. T2I-Adapter: Learning adapters to dig out more controllable ability for text-to-image diffusion models. _arXiv preprint arXiv:2302.08453_ , 2023. URL `https://arxiv.org/abs/2302.08453` . 

- [49] Yuheng Li, Haotian Liu, Qingyang Wu, Fangzhou Mu, Jianwei Yang, Jianfeng Gao, Chunyuan Li, and Yong Jae Lee. GLIGEN: Open-set grounded text-to-image generation. _arXiv preprint arXiv:2301.07093_ , 2023. URL `[https:](https://arxiv.org/abs/2301.07093) [//arxiv.org/abs/2301.07093](https://arxiv.org/abs/2301.07093) . 

- [50] Guangcong Zheng, Xianpan Zhou, Xuewei Li, Zhongang Qi, Ying Shan, and Xi Li. LayoutDiffusion: Controllable diffusion model for layout-to-image generation. _arXiv preprint arXiv:2303.17189_ , 2023. URL `[https://arxiv.org/](https://arxiv.org/abs/2303.17189) [abs/2303.17189](https://arxiv.org/abs/2303.17189) . 

- [51] Jinheng Xie, Yuexiang Li, Yawen Huang, Haozhe Liu, Wentian Zhang, Yefeng Zheng, and Mike Zheng Shou. BoxDiff: Text-to-image synthesis with training-free box-constrained diffusion. _arXiv preprint arXiv:2307.10816_ , 2023. URL `https://arxiv.org/abs/2307.10816` . 

- [52] Eyal Gutflaish, Eliran Kachlon, Hezi Zisman, Tal Hacham, Nimrod Sarid, Alexander Visheratin, Saar Huberman, Gal Davidi, Guy Bukchin, Kfir Goldberg, et al. Generating an image from 1,000 words: Enhancing text-to-image with structured captions. _arXiv preprint arXiv:2511.06876_ , 2025. 

- [53] Yaru Hao, Zewen Chi, Li Dong, and Furu Wei. Optimizing prompts for text-to-image generation. _arXiv preprint arXiv:2212.09611_ , 2022. URL `https://arxiv.org/abs/2212.09611` . 

- [54] Dhruba Ghosh, Hanna Hajishirzi, and Ludwig Schmidt. GenEval: An object-focused framework for evaluating text-to-image alignment. _arXiv preprint arXiv:2310.11513_ , 2023. URL `https://arxiv.org/abs/2310.11513` . 

- [55] Kaiyi Huang, Kaiyue Sun, Enze Xie, Zhenguo Li, and Xihui Liu. T2I-CompBench: A comprehensive benchmark for open-world compositional text-to-image generation. _arXiv preprint arXiv:2307.06350_ , 2023. URL `[https:](https://arxiv.org/abs/2307.06350v1) [//arxiv.org/abs/2307.06350v1](https://arxiv.org/abs/2307.06350v1) . 

13 

## **Appendix** 

### **A Architecture and Training Configuration** 

#### **A.1 Model Configuration** 

Table 5 summarizes the diffusion generator and its frozen encoders. The 5B designation refers to the diffusion generator and excludes the frozen text encoder and VAE. 

**Table 5** Model configuration of **MOSS-Image** . 

|Component|Configuration|
|---|---|
|Diffusion generator|5B single-stream Transformer|
|Text encoder|Qwen3.5-9B (frozen)|
|Text features|Final-layer token hidden states, dimension 4096|
|Text adapter|Linear projection 4096→3072; two text-only Transformer blocks|
|Joint backbone depth|42 blocks, excluding the text adapter and encoder|
|Hidden size|3072|
|Attention|24 heads, 128 dimensions per head|
|FFN hidden size|8192|
|Position axes|(_𝑟, 𝑡, 𝑤, ℎ_): reference index, temporal position, width, height|
|RoPE configuration|Leading 32 of 128 head dimensions unrotated; remaining dimensions use<br>(_𝑡, 𝑤, ℎ_)|
|VAE|FLUX.2 VAE (frozen), loaded from FLUX.2-klein-4B|
|VAE latents|32 channels; spatial downsampling factor 8|
|Latent patch size|<br>2×2; 128 values per token before projection|
|<br>Effective image stride|<br>16 pixels; token grid(_𝐻_/16) × (_𝑊_/16)|
|Final-stage text limit|4096 tokens (Stage 3)|



_Latent patchification._ The FLUX.2 VAE downsamples each spatial dimension by a factor of 8. We group each 2 × 2 block of latent cells into one DiT input token, giving an effective image stride of 16 pixels. The number of image tokens is _𝑁_ img = ( _𝐻_ /16)( _𝑊_ /16): square images at 256<sup>2</sup> , 512<sup>2</sup> , and 1024<sup>2</sup> yield 256, 1024, and 4096 image tokens, respectively. 

_Positional coordinates._ The 4D coordinate system uses axes ( _𝑟, 𝑡, 𝑤, ℎ_ ) for reference index, sequence position, width, and height. Without reference inputs, all tokens use _𝑟_ = 0, so the leading quarter of each attention head assigned to the reference axis remains unrotated, yielding partial RoPE. The remaining dimensions encode ( _𝑡, 𝑤, ℎ_ ). Spatial coordinates are centered at zero, and the image sequence position follows the text positions. The coordinate _𝑡_ is a positional index rather than the diffusion timestep. 

_Sequence lengths and packing._ The text-length limits increase across training stages as shown in Table 1. In Stage 3, a 1024<sup>2</sup> image with a full-length text condition contains 4096 + 4096 = 8192 image and text tokens. The multi-sample packing budget is 8576 tokens per pack, with a static execution length of 8588. These batching settings are distinct from the per-sample text limit. 

#### **A.2 Training Configuration** 

Pretraining proceeds through three stages with increasing resolution and text length. The final Stage 3 checkpoint is taken at step 310,000, using exponential moving average (EMA) weights. We describe the loss, noise distribution, optimization, and batching settings below. 

14 

_Flow-matching loss._ For image _𝑖_ , let _𝑁𝑖_ be its number of image latent tokens and _𝐶_ the token channel dimension. For packed training in the final stage, the loss is 



<!-- Start of picture text -->
𝑁𝑖<br>1 1<br>ℒFM = 𝔼 ∑ 𝑖 𝑁𝑖 ∑︂ ∑︂ 𝐶 �� 𝑣𝜃 ( 𝑧𝜎𝑖 ,  1000 𝜎𝑖 , 𝑐𝑖 ) 𝑝 −( 𝜖𝑖 − 𝑧 0 ,𝑖 ) 𝑝 ��22 . (3)<br>⎡⎢⎢⎢⎢⎣ 𝑖 𝑝 =1 ⎤⎥⎥⎥⎥⎦<br><!-- End of picture text -->

Text tokens do not contribute to this prediction loss, and there is no additional _𝜎_ - or SNR-dependent weighting. Different-resolution images contribute in proportion to their valid image-token counts. Stage 2 transitions from per-sample to per-token normalization as the packed-training configuration is expanded. 

_Noise sampling._ Table 6 records the four sampling intervals in Stage 3. The scheduler uses _𝑇_ = 1000 time steps. For the final interval, define _𝑍_ ∼𝒩( _𝜇, 𝑠_<sup>2</sup> ), _𝑆_ = 1 − sigmoid( _𝑍_ ), and 



<!-- Start of picture text -->
𝐹 ( 𝑥 ) = Pr( 𝑆 ≤ 𝑥 ) = 1 − Φ ,<br>𝑠<br>(︃ log((1 − 𝑥 )/ 𝑥 ) − 𝜇 )︃<br><!-- End of picture text -->

where Φ is the standard normal CDF. With _𝜇_ = −1 _._ 09, _𝑠_ = 0 _._ 95, cutoff _𝑎_ = 0 _._ 95, and uniform-mixture weight _𝜌_ = 0 _._ 01, the final discrete distribution is 



<!-- Start of picture text -->
𝜎𝑗 = 𝑗 𝑝 𝑗 = (1 − 𝜌 ) 𝐹 ( 𝑎 𝑗 / 𝑇 ) − 𝐹 ( 𝑎 ( 𝑗 − 1)/ 𝑇 ) + 𝜌 𝑗 = 1 , . . . , 𝑇. (4)<br>𝑇 , 𝐹 ( 𝑎 ) 𝑇 ,<br><!-- End of picture text -->

The cutoff is applied before rescaling onto the full grid {0 _._ 001 _, . . . ,_ 1 _._ 000}. The final interval mixes truncated logit-normal sampling with 1% uniform sampling. The first two intervals additionally sample the full-noise endpoint with probability 0.01, as shown in Table 6. 

**Table 6** Stage 3 noise-sampling schedule. The final interval mixes in 1% discrete uniform sampling. The full-noise column gives the probability of separately selecting the full-noise endpoint. 

|Stage 3 steps|Shift|(_𝜇, 𝑠_)|Cutoff|Full-noise override|
|---|---|---|---|---|
|1–140,000|3|(0_,_1)|None|0.01|
|140,001–207,000|1|(−1_._45_,_1_._05)|None|0.01|
|207,001–274,000|1|(−1_._45_,_1_._05)|0.95|0|
|274,001–310,000|1|(−1_._09_,_0_._95)|0.95|0|



For untruncated sampling, _𝑢_ = sigmoid( _𝑍_ ) selects index _𝑘_ = min(⌊ _𝑇𝑢_ ⌋ _, 𝑇_ − 1) in a descending noise grid. The initial interval uses a grid with shift 3; subsequent intervals use shift 1 and the logit-normal parameters listed in Table 6. 

_Optimizer and numerical precision._ All three pretraining stages use a hybrid Muon–AdamW optimizer. In the final configuration, eligible two-dimensional matrices are updated with Muon; non-matrix, embedding-like, output-head, and explicitly excluded parameters use AdamW. Fused QKV and gated-FFN matrices are split for Muon updates. Table 7 gives the principal settings. Weight decay is disabled for bias, normalization, one-dimensional/scalar, and embedding parameter groups. A separate decay-to-one rule with coefficient 0.01 is applied to the q/k normalization weights in the final Transformer block. 

_Text formatting and packing._ Caption, structural, and metadata fields are combined before applying the Qwen chat template and tokenization. The final-stage limit of 4096 tokens applies to the complete formatted condition. We use right padding and truncate conditions to this limit; attention masks identify valid text tokens for variable-length packing. Each device processes up to 8576 image-and-text tokens per microbatch. With 512 devices and two gradient-accumulation steps, the nominal capacity is 8,781,824 tokens per update. 

15 

**Table 7** Optimizer hyperparameters settings. 

|Setting|Value|
|---|---|
|Learning Rate (AdamW)|5×10<sup>−5</sup><br>|
|Learning Rate (Muon)|5×10<sup>−5</sup>, RMS-matched<br>|
|AdamW|_𝛽_1 =0_._9,_𝛽_2 =0_._95,_𝜀_=10<sup>−8</sup>|
|Muon|_𝜇_=0_._95, 5 N–S steps|
|Weight Decay|0.01|
|Gradient Clipping|1.0|
|EMA|0.9999|
|Learning-rate Warmup|2000 steps|



Actual image and valid-token counts depend on packing, while the static execution length of 8588 includes padding. 

### **B Pretraining Dataset Details** 

We construct the pretraining corpus from multiple image–text sources and apply SSCD-based duplicate detection and an in-house AI-image detector during corpus preparation. Source-specific preprocessing, including the quality filters used by ReLAION, precedes this stage. We mix sources in their original proportions. Training captions are predominantly in English, without dedicated Chinese-caption annotation. 

#### **B.1 Data Sources and Preprocessing** 

Table 8 summarizes the input and selection counts for the listed sources. Inputs are records received by the data pipeline, rather than the sizes of the original website crawls. The table reports source-level records. 

**Table 8** Per-source record counts. The last column gives preprocessing output sizes. 

|Source|Input records|Retained records|
|---|---|---|
|ReLAION [15]|1_._95×10<sup>9</sup><br>|1_._19×10<sup>9</sup><br>|
|OmniCorpus [16]|3_._21×10<sup>9</sup><br>|1_._82×10<sup>9</sup><br>|
|datacomp [17]|2_._91×10<sup>8</sup><br>|1_._67×10<sup>8</sup><br>|
|medtrinity_25m [22]|1_._85×10<sup>7</sup>|1_._36×10<sup>7</sup>|
|optical-rs [23]|1_._32×10<sup>7</sup>|7_._35×10<sup>6</sup>|
|marqo [24]|9_._81×10<sup>6</sup>|4_._21×10<sup>6</sup>|
|git_10m [25]|9_._81×10<sup>6</sup>|9_._72×10<sup>6</sup>|
|megalith [26]|8_._56×10<sup>6</sup>|8_._15×10<sup>6</sup>|
|commoncatalog [27]|7_._89×10<sup>6</sup>|7_._78×10<sup>6</sup>|
|text_atlas [28]|5_._40×10<sup>6</sup>|2_._87×10<sup>6</sup>|
|humancaption [29]|4_._90×10<sup>6</sup>|1_._14×10<sup>6</sup>|
|textrecap [30]|2_._42×10<sup>6</sup>|1_._38×10<sup>6</sup>|
|google_landmarks [31]|1_._26×10<sup>6</sup>|1_._21×10<sup>6</sup>|
|wikiart [32]|8_._14×10<sup>4</sup>|7_._67×10<sup>4</sup>|
|place365 [33]|3_._65×10<sup>4</sup>|3_._46×10<sup>4</sup>|
|poster100k [34]|7_._09×10<sup>3</sup>|6_._37×10<sup>3</sup>|



The effect of additional heuristic filtering is studied separately in Appendix B.2. 

#### **B.2 Preliminary Filtering Experiments** 

_Experimental setup._ We conducted an early comparison between a deduplicated, recaptioned ReLAION baseline and an additionally filtered dataset produced by the `pretrain_v1` pipeline. Here, “unfiltered” denotes omission of this additional filter, rather than raw data without preprocessing. Both runs use the same 24-layer multi-stream diffusion transformer (hidden width 1280, feed-forward width 3072, and 20 attention 

16 

heads), Qwen3.5-0.8B text encoder, and ViViT2-REPAE autoencoder. Training uses 256 × 256 images, 32 GPUs, a global batch size of 1024, a learning rate of 10<sup>−4</sup> , and recaption probability 0.8. Each run reaches 1.6M steps, with 32 recorded checkpoints at 50K-step intervals. These experiments use an early model configuration rather than the final 5B backbone. 

_Filtering criteria and retained data._ The additional filter applies the criteria in Table 9 conjunctively. A NULL value passes only its corresponding field-level check; every other applicable condition must still be satisfied. Of 1,183,622,445 source records, the pipeline retains 513,110,382 (43.35%). 

**Table 9** Additional data-filtering criteria. All conditions must hold for non-NULL fields; NULL values pass the corresponding check. 

|Field|Retention condition|
|---|---|
|Width and height|Each≥192 pixels|
|Aspect ratio|≥0_._33 and_<_3|
|Entropy|≥4|
|Brightness|≥0_._1 and_<_0_._9|
|Saturation|_<_0_._8|
|Sum of watermark area ratios|_<_0_._1|
|Natural score|≥0_._2|



_Evaluation protocol._ We evaluate on DPG-Bench, GenEval, OneIG, and FDR6-LAION. FDR6-LAION measures distributional image quality using the six-representation normalized Fréchet metric FDr<sup>6</sup> [35]. For each feature space, Fréchet distance (FD) compares the means and covariances of generated-image features with real-image reference statistics. We aggregate six feature spaces: Inception-v3, CLIP, ConvNeXt-v2, DINOv2, MAE, and SigLIP2. The score is<sup><u>1</u></sup> 6 ∑︁6 _𝑖_ =1<sup>FD</sup><sup>_𝑖_/</sup><sup>_𝑐𝑖_, with fixed normalization constants</sup><sup>_𝑐𝑖_= (1</sup><sup>_._68</sup><sup>_,_5</sup><sup>_._60</sup><sup>_,_56</sup><sup>_._87</sup><sup>_,_14</sup><sup>_._19</sup><sup>_,_0</sup><sup>_._04</sup><sup>_,_0</sup><sup>_._60)</sup> in the same order. This normalization accounts for the different numerical scales of the feature spaces; lower scores indicate closer agreement with the reference distribution. Each reported checkpoint score is computed from 50,000 generated images. We sweep classifier-free guidance (CFG) scales {1 _,_ 1 _._ 25 _,_ 1 _._ 5 _,_ 1 _._ 75 _,_ 2 _,_ 3 _,_ 4 _,_ 5} and compute the six-space aggregate separately at each scale. For each run and checkpoint, we report the minimum aggregate score over this sweep. Both final checkpoints at 1.6M training steps attain their minimum at CFG 3. 

**Table 10** Results at 1.6M training steps. FDR6-LAION reports the minimum over the recorded CFG sweep. 

|Training data|DPG-Bench↑|GenEval↑|OneIG↑|FDR6-LAION↓|
|---|---|---|---|---|
|Baseline|82.420|0.6484|0.4363|2.4126|
|Additional filtering|82.411|0.6244|0.3482|3.2184|



_Results and implications._ Additional filtering degrades overall generation quality in this ablation. At 1.6M steps, the filtered model performs worse on GenEval, OneIG, and FDR6-LAION, while DPG-Bench remains nearly unchanged (Table 10). The filtered model also has a higher (worse) FDR6-LAION score at all 32 evaluated checkpoints (Figure 5)l. However, FDr<sup>6</sup> may not provide a fair comparison when training datasets differ, so these results should be interpreted only as indicative of trends. Text rendering is particularly affected: the final OneIG text score drops from 0.5243 to 0.1180 after filtering. We therefore retain broad training-data coverage and omit this additional heuristic filter. 

### **C Caption Construction and Examples** 

17 



**Figure 5 Early data-filtering comparison.** Curves show recorded checkpoint scores without smoothing. FDR6-LAION is the minimum over the recorded CFG sweep. Each curve represents one training run. 

#### **C.1 Caption Generation and Sampling** 

We generate short, medium, and long descriptions to provide multi-granularity textual supervision, and sample among the available captions during training. 

_Generation recipe._ We generate three complementary descriptions for each image: a short single-sentence summary, a medium paragraph condensed from the long description, and a detailed account of composition, subjects, actions, environment, and style. The three levels differ in semantic detail rather than fixed token or word counts. Caption generation is conditioned on the image, its original caption, and a descriptive perspective. Visible text is transcribed without translation or transliteration, preserving line breaks, reading order, location, alignment, font, color, and spacing. 

_Availability and observed lengths._ We characterize caption lengths using 5,792 images sampled across 94 data shards, with up to 64 uniformly spaced images per shard. Of these, 4,335 contain a complete short/medium/long triplet. Table 11 reports token-length statistics for these triplets using the Qwen3.5-9B tokenizer, excluding special tokens, training prefixes, and layout annotations, and without truncation. The longest sampled long caption contains 3,126 tokens. The statistics describe this annotation sample. 

**Table 11** Token lengths of 4,335 sampled short/medium/long caption triplets, measured with the Qwen3.5-9B tokenizer. 

|Variant|Mean|P10|Median|P90|
|---|---|---|---|---|
|Short|20.86|16|20|26|
|Medium|76.61|59|75|97|
|Long|235.12|153|193|293|



18 

_Conditional sampling._ When both an original caption and a generated caption are available, we select the generated caption with probability 0.8; otherwise, we use the available source. We then sample uniformly among its nonempty descriptions, assigning probability 1/3 to each length when all three are present. 

#### **C.2 Annotation Validation** 

Caption validation checks JSON syntax and the presence of three nonempty descriptions. Layout validation checks required fields, four-integer bounding boxes, coordinate ranges, positive box area, unique element identifiers, parent references, and color formats. The Gemma- and Qwen-based annotation generators allow up to three retries for invalid outputs. These checks enforce the annotation structure; the coordinate transformations and field selection used for textual conditioning are described in Appendix C.3. 

#### **C.3 Conditioning Schemas and Coordinate Conventions** 

The structured annotation pipeline supports two main schema families: scene/element and summary/items. Both combine global descriptions with localized content and bounding boxes. Figure 6 illustrates the two formats; a supplementary format appends item-level annotations to a natural-language caption. 

_Scene/element schema._ The scene/element format combines a scene category and global brief with composition metadata, localized elements, spatial anchors, and a palette. Object elements describe identity and appearance; text elements specify visible text, typography, and watermark status. The stored boxes use [ _𝑦_ 1 _, 𝑥_ 1 _, 𝑦_ 2 _, 𝑥_ 2] coordinates normalized to [0 _,_ 1000]. Training transforms boxes to match the image geometry and samples normalized, absolute-pixel, or center-relative pixel coordinates with probabilities 0 _._ 4/0 _._ 3/0 _._ 3 within this branch. The normalized cases are split equally between implicit and explicit coordinate-format markers. For a transformed image of height _𝐻_ and width _𝑊_ , center-relative pixel boxes are 

[ _𝑦_ 1 − _𝐻_ /2 _, 𝑥_ 1 − _𝑊_ /2 _, 𝑦_ 2 − _𝐻_ /2 _, 𝑥_ 2 − _𝑊_ /2] _,_ 

where ( _𝑥, 𝑦_ ) are pixel coordinates after geometric transformation. Optional fields are dropped and element order is randomized, while `gen_brief` and `elements` are retained (Table 12). 

_Summary/items schema._ The summary/items format contains a global `summary` and localized `items` , labeled as panels, objects, characters, text, or watermarks. We convert provider-specific box conventions to normalized [0 _,_ 1000] _𝑦𝑥𝑦𝑥_ coordinates and transform them consistently with image resizing, cropping, and flipping. Fully cropped or degenerate items are removed. Element identifiers and parent references are discarded, leaving the localized descriptions and spatial coordinates as the structural condition. Summary fields and item attributes undergo the stochastic transformations in Table 12. The serialized condition is processed by the shared text encoder. 

_Supplementary item-level conditions and sampling._ A supplementary condition appends item-level boxes, labels, tags, and captions to a base natural-language description, together with a coordinate-system marker. This branch samples normalized, absolute-pixel, and center-relative pixel coordinates with probabilities 0 _._ 2/0 _._ 4/0 _._ 4. The inference-time specifications produced by the prompt enhancer are described in Appendix F. 

19 

###### **(a) Scene/element** 

###### **(b) Summary/items** 

```
{                                                    {
  "scene_type": "poster",                              "summary": {
  "gen_brief":                                           "meta": ["poster"],
    "A red circle below SALE.",                          "canvas": "single",
  "layout": {                                            "caption":
    "formula": "centered",                                 "A red circle below SALE."
    "camera": "front"                                  },
  },                                                   "items": [
  "elements": [                                          {"bbox": [300, 250, 800, 750],
    {"type": "obj",                                       "label": "object",
     "salience": "primary",                               "caption":
     "identity": "circle",                                  "a solid red circle",
     "shape": "solid disk",                               "tags": ["circle"],
     "colors": [{"color": "red",                          "palette": ["#FF0000"]},
            "hex": "#FF0000"}],                          {"bbox": [80, 250, 200, 750],
     "bbox": [300, 250, 800, 750]},                       "label": "text",
    {"type": "text",                                      "text": "SALE",
     "text": "SALE",                                      "caption": "bold black type",
     "where": "upper",                                    "tags": ["title"]}
     "bbox": [80, 250, 200, 750],                      ]
     "shape": "bold black type",                     }
     "is_watermark": false}
  ],
  "anchors":
    ["Title above circle."],
  "palette": ["#FFFFFF", "#FF0000"]
}
```

**Figure 6** Illustrative scene/element and summary/items conditions in normalized _𝑦𝑥𝑦𝑥_ coordinates. The examples use schematic content and coordinates. Element identifiers and parent references are removed during preprocessing; optional attributes are subject to field dropout. 

**Table 12** Stochastic preprocessing of structured annotations. Probabilities are conditional on the corresponding schema branch and the availability of the relevant fields. 

|Schema|Operation|Policy|
|---|---|---|
|Scene/element<br>Scene/element|Field dropout<br>Ordering and aliases|Activate with_𝑝_=0_._5; conditional on activation, apply dropout<br>to each configured field group with_𝑝_=0_._5. Retain`gen_brief`<br>and`elements`.<br>Randomize element order. With_𝑝_=0_._5, use an alternative key<br>for the appearance description.|
|Summary/items|Structural fields|Remove`id`and`parent`with_𝑝_=1. Drop the entire`summary`<br>with_𝑝_=0_._1.|
|Summary/items|Summary attributes|Within a retained summary, drop `meta` with _𝑝_= 0_._1, and<br>`canvas`/`caption`with _𝑝_= 0_._5each. Replace a retained cap-<br>tion with the selected base prompt with_𝑝_=0_._5.<br>i|
|Summary/items|Item attributes|Apply _𝑝_= 0_._5 dropout to palettes and other optional fields.<br>Use three equal-weight modes for`tags`/`caption`: both, tags<br>only, or caption only.<br>fl|
|Summary/items|Element order|Shuffle items with_𝑝_=0_._5.|



20 

### **D RoPE Ablation and Reference-Axis Design** 

_Coordinate assignments._ We compare four positional-coordinate designs in preliminary 1B experiments: the baseline RoPE of the experimental backbone; modality separation along the sequence axis; modality separation along the _𝑟_ axis; and sequential text–image coordinates with _𝑟_ = 0. In the sequence-axis variant, text and image tokens occupy separate sequence-coordinate ranges while sharing _𝑟_ = 0. In the _𝑟_ -axis variant, text and image tokens use _𝑟_ = 0 and _𝑟_ = 1, respectively. The sequential variant keeps _𝑟_ = 0 for all tokens and places image sequence positions after the text positions, preserving the _𝑟_ axis for reference indexing. 

_Evaluation._ We evaluate DPG-Bench, GenEval, and OneIG; OneIG is the arithmetic mean of its alignment, text, reasoning, style, and diversity scores. Table 13 compares all four designs at 200K training steps and summarizes the longer comparison of the baseline and two modality-separation variants using ten checkpoints from 800K to 1.25M steps at 50K-step intervals. Each comparison uses the same generation scheduler. 

**Table 13** RoPE coordinate ablations. The upper block compares four designs at 200K steps; the lower block reports checkpoint means from 800K to 1.25M steps. Higher is better for all metrics. 

|Coordinate assignment<br>DP|G-Bench|GenEval|OneIG|
|---|---|---|---|
|_Four-way comparison at 200K steps_||||
|Baseline|81.94|0.6313|0.3483|
|Modality on sequence axis|81.41|0.6101|0.3588|
|Modality on_𝑟_axis|80.93|0.6280|0.3597|
|Sequential text–image,_𝑟_=0|81.89|0.6026|0.3605|
|_Mean over 800K–1.25M steps_||||
|Baseline|83.54|0.6941|0.4157|
|Modality on sequence axis|83.56|0.6867|0.4170|
|Modality on_𝑟_axis|82.77|0.6782|0.4255|



_Design choice._ The coordinate assignments yield similar overall image-generation performance with trade-offs across metrics. Sequential text–image coordinates retain nearly the same DPG-Bench score as the baseline at 200K steps, with higher OneIG and lower GenEval. The longer comparison likewise shows that using the _𝑟_ axis for modality separation improves OneIG while reducing DPG-Bench and GenEval. We retain a dedicated reference-index axis for extensibility. Without reference inputs, setting _𝑟_ = 0 makes the associated rotations identity transformations, leaving that feature subspace unrotated and yielding partial RoPE. Distinct reference indices can be introduced within the same coordinate structure when extending the model to reference-conditioned generation. Appendix A.1 specifies the configuration used by **MOSS-Image** . 

21 

### **E Optimizer Ablation: Training-Loss Convergence** 

_Setup._ We compare AdamW with hybrid Muon–AdamW in early ReLAION training of a 1.016B generator at 256 × 256, using a frozen Qwen3.5-0.8B-Base encoder. The primary pair uses logit-normal timestep sampling (mean 0, standard deviation 1) and 64 text tokens throughout. Both runs use BF16, 32 samples/device, gradient accumulation 1, learning rate 10<sup>−4</sup> , 2000 warmup steps, cosine decay, and weight decay 0.01. AdamW uses _𝛽_ = (0 _._ 9 _,_ 0 _._ 95); Muon uses momentum 0.95, Nesterov updates, five Newton–Schulz steps, and RMS matching, while a subset of parameters retains AdamW updates. 

_Loss measurement._ We measure convergence using training denoising mean-squared error. Loss values recorded every 10 steps are averaged in non-overlapping 10K-step bins with at least 90% coverage for Figure 7(b–d). A target-loss step is the first intersection of the resulting piecewise-linear curve with that target, obtained by interpolation between adjacent bin endpoints. Step counts are rounded to the nearest 1K for display; ratios use the unrounded values. Panel (a) reports AdamW loss minus Muon–AdamW loss over 500K–1.6M steps, using 10K-step moving means evaluated every 100 steps. 



<!-- Start of picture text -->
AdamW Muon + AdamW<br>(a) Late-training loss gap (b) Steps to the same loss<br>AdamW − (Muon + AdamW) 27K<br>1.8 0.43 20K<br>1.6 74K<br>0.42 55K<br>1.4 385K<br>0.41 257K<br>1.2<br>1317K<br>Final gap: 1.655 × 10 −3 0.403 939K<br>1.0<br>500 800 1200 1600 10 30 100 300 1000 2000<br>Optimizer steps (K, log scale) First-crossing step (K, log scale)<br>(c) Early convergence (0–500K) (d) Late convergence (500–1600K)<br>Muon: 1.50× step speedup Muon: 1.40× step speedup<br>0.408<br>(385K / 257K) (1317K / 939K)<br>0.43<br>0.406<br>0.42<br>0.404<br>Loss = 0.403 0.40247<br>Loss = 0.41<br>0.41 0.402 0.40082<br>257K 385K 939K 1317K<br>0.400<br>0 100 200 300 400 500 500 800 1100 1400 1600<br>Optimizer steps (K) Optimizer steps (K)<br>Loss target<br>−3×10Loss gap ()<br>Training denoising MSE Training denoising MSE<br><!-- End of picture text -->

**Figure 7 Muon–AdamW maintains a convergence advantage from early to late training.** Matched logit-normal runs: (a) the AdamW minus Muon–AdamW loss gap; (b) first-crossing steps at four loss targets; (c) early convergence through 500K steps; and (d) late convergence from 500K to 1.6M steps. Red lines and dots in (c,d) mark target losses and interpolated first crossings. Panels (a,b) use logarithmic step axes. Each curve represents one training run. 

_Training-step efficiency._ Muon–AdamW reaches loss 0.41 at 257K steps versus 385K for AdamW, requiring **33.2% fewer updates** with an AdamW/Muon step ratio of 1 _._ 50×. This advantage persists later: at loss 0.403, the corresponding steps are 939K and 1317K, giving **28.6% fewer updates** and a 1 _._ 40× step ratio. The loss gap remains positive throughout 500K–1.6M steps, ending at 1 _._ 655 × 10<sup>−3</sup> ; the final 10K-step mean losses are 

22 

0.40082 for Muon–AdamW and 0.40247 for AdamW. This sustained convergence advantage motivates our use of hybrid Muon–AdamW throughout pretraining. 

_Sensitivity._ Using 5K, 10K, or 20K bins, the first-crossing step ratios (AdamW/Muon) are 1.37, 1.50, and 1.47 at loss 0.41, and 1.35, 1.40, and 1.35 at loss 0.403, respectively. The convergence advantage therefore persists across aggregation widths in both early and late training. 

### **F Prompt Enhancer Implementation** 

#### **F.1 GPT-6 Planner and Task Guidance** 

We use GPT-6 as a planner with shared instructions for constraint extraction, text preservation, composition, readability, and structured output. Task-specific guidance covers posters, infographics, and user interfaces (Table 14). Routing prioritizes the medium explicitly requested by the user, followed by the inferred communication goal. For example, an educational poster follows the poster route unless an infographic is explicitly requested. User-specified content, literal strings, language, and canvas dimensions constrain the resulting plan. 

_Planner sessions._ The final Layout PE plans each task in an independent session. An earlier version planned all 61 **RLA** tasks within a single shared context. The main system uses the final version, while the prompt-strategy ablation and the shared-prompt generator comparison use the earlier version. 

**Table 14** Task-specific planning guidance for the prompt enhancer. Suggested reference counts are adapted to the request and the available material. 

|Route|Planning priorities|Reference guidance|
|---|---|---|
|Poster<br>Infographic|Information hierarchy, complete event or cam-<br>paign content, typography, and coherent visual<br>composition.<br>Develop factual explanations jointly with dia-<br>grams, labels, and reading order; preserve sub-<br>stantive content when grouping elements.|Search same-theme posters; typically inspect<br>3–5 distinct examples and compare content,<br>density, and typography/layout.<br>Inspect relevant visual references and consult<br>authoritative sources for unfamiliar or uncer-<br>tain facts.|
|User interface|Match the intended page, platform, viewport,<br>version, and populated interface state.|Collect roughly 3–6 candidates and normally<br>inspect at least 3 distinct screenshots; prefer<br>2 sources and 2 relevant page views when<br>available.|



The planner is instructed to retrieve relevant material through web and image search and visually inspect candidate references. The guidance recommends 1–3 focused queries and 2–4 useful images, with task-specific guidance as listed in Table 14. For user interfaces, the search can be refined to match the requested page, platform, and populated state. Retrieved designs inform composition and appearance, while unfamiliar factual content is checked against authoritative sources. 

For broad knowledge graphics, the infographic guidance suggests 6–9 substantive modules, 22–36 knowledge units, and approximately 300–500 visible English words on a 1024 × (1400–1600) canvas. The planner adjusts these targets to the requested scope, language, canvas, and readability. Related content is grouped into coherent visual units, with the number of elements determined by the design. 

#### **F.2 Structured Prompt Format** 

The planner returns one JSON object with eight root fields: `scene_type` , `gen_brief` , `aspect_ratio` , `layout` , `elements` , `anchors` , `must_not` , and `palette` . Compared with the representative scene/element training schema in Appendix C.3, the inference format additionally includes `aspect_ratio` and `must_not` . 

23 

The global brief uses 60–120 English words; `layout` specifies composition and viewpoint. Elements use `type=obj` or `type=text` ; object `salience` distinguishes primary and secondary roles. Type-specific fields encode appearance, literal copy, color, and placement. Every visible string is written literally in a text element, preserving the user’s original characters and intended line breaks. Descriptive fields are in English. Related strings and mixed typography may share a box when their internal organization remains explicit. Up to three anchors encode important spatial relationships, and up to three `must_not` entries describe concrete, request-specific visual exclusions. 

The planner emits integer boxes in normalized [0 _,_ 1000] coordinates with a top-left origin and order [ _𝑦_ min _, 𝑥_ min _, 𝑦_ max _, 𝑥_ max]. It requires positive box width and height and allows overlap when implied by the intended composition. For output dimensions _𝑊_ × _𝐻_ , the planner checks text fit using the physical box dimensions Δ _𝑥𝑊_ /1000 and Δ _𝑦𝐻_ /1000, literal line breaks, and typography hierarchy. Boxes describe coherent visual units, not mandatory visible panels. 

#### **F.3 Specification Validation** 

Before returning a specification, the planner is instructed to check JSON syntax, required fields, coordinate validity, literal text, and consistency between the global composition and localized elements. Task-specific checks cover content completeness and readability. Intended line breaks are represented as escaped newline characters in JSON. Reference information is incorporated into self-contained visual descriptions, while research notes and source URLs are kept outside the image-description fields. 

### **G Benchmark Construction and Evaluation** 

#### **G.1 LLTB** 

_Tasks and source texts._ The benchmark contains 240 tasks: 120 English and 120 Chinese, with 40 tasks per language in each of three text-length bins (Table 15). We select 80 source entries, with 20 in each language–style group (English/Chinese and classical/modern). Each entry supplies three prefix excerpts, allowing length conditions to share source material. The English entries come from 40 Project Gutenberg works. Chinese classical entries include 17 excerpts from _Mencius_ , two from _The Doctrine of the Mean_ , and one from _The Great Learning_ , collected through the Chinese-poetry collection. Chinese modern entries comprise 20 excerpts from seven Lu Xun works on Chinese Wikisource, including 12 from _The True Story of Ah Q_ . Titles, authors, and source URLs accompany each entry. 

**Table 15 LLTB** construction. Bin limits count body characters including retained whitespace and punctuation; observed ranges below exclude whitespace. Each bin has 40 tasks per language. 

|Bin|Construction interval|Observed EN range|Observed ZH range|
|---|---|---|---|
|Short|180–420|335–355|402–420|
|Medium|700–1,200|962–1,013|1,164–1,200|
|Long|1,600–2,800|2,238–2,334|1,657–1,788|



_Construction and formatting._ We clean source text, apply Unicode NFC normalization, remove control/format characters, and normalize whitespace. Chinese text is converted to simplified Chinese with OpenCC. Source passages are selected in a fixed order and truncated to prefixes; passages below the required minimum are rejected rather than repeated. Length bins are defined by character count, including whitespace and punctuation, with an additional lower bound on non-whitespace characters. Each input contains `A paper writes:` , title, author, and body. Automatic wrapping uses DejaVuSans font metrics for a 1024 × 1024 canvas with 88-pixel margins and searches body sizes from 32 down to 8 pixels, wrapping English by word and Chinese by character. These metrics construct the input line breaks without constraining the generator’s actual font. The construction intervals count body text only; full-target statistics below also include the title and author. 

24 

_Target-length statistics._ Table 2 reports the scale of the full target strings, separately from the body-only construction intervals above. **LLTB** contains 12 language–style–length slots with 20 tasks each, equivalently 40 tasks per language–length group. The complete targets contain 321,545 characters including whitespace, or 285,792 characters after removing whitespace. The full-target mean, median, and range are 1,339.8, 1,250, and 444–2,863 characters, respectively. These descriptive character counts are distinct from the normalized English-word and Chinese-character units used by the coverage metric. 

Within the short bin, mean target lengths are approximately 468 English characters and 458 Chinese characters (roughly 460 overall). The medium-bin mean is approximately 1,244 characters pooled across languages. In the long bin, the means are approximately 2,848 for English and 1,770 for Chinese; the language-specific settings use a lower character limit for Chinese. By comparison, LongTextBench contains 320 tasks and 38,489 target characters, averaging approximately 184 per English task and 56.5 per Chinese task. These statistics distinguish rendering relatively short text within a scene from sustaining dense text across a page. 

_OCR and matching._ We follow the X-Omni LongTextBench OCR and scoring procedure, using Qwen2.5-VL7B-Instruct with a 4096-token output limit. Images are resized to 1024 × 1024 with LANCZOS interpolation. Ground truth drops the instruction prefix and retains title, author, and body. English preprocessing removes characters outside the scorer’s whitelist, collapses whitespace, lowercases, and splits into words. Chinese preprocessing removes out-of-whitelist characters and whitespace and matches characters, without lowercasing embedded Latin letters. The whitelist covers basic Chinese characters, Latin letters, digits, and specified French accented characters; it excludes punctuation. 

For image _𝑖_ , let _𝐺𝑖_ and _𝑂𝑖_ be the ground-truth and OCR multisets of matching units. We compute 



<!-- Start of picture text -->
𝑚𝑖 = ∑︂ min{count 𝐺𝑖 ( 𝑢 ) ,  count 𝑂𝑖 ( 𝑢 )} , 𝑟𝑖 = 𝑚𝑖<br>𝑢 | 𝐺𝑖 | .<br><!-- End of picture text -->

For language _ℓ_ and length bin _𝑏_ , coverage and the overall score are 



<!-- Start of picture text -->
𝐶ℓ,𝑏 = ∑∑ 𝑖𝑖 ∈(∈( ℓ,𝑏ℓ,𝑏 )) | 𝑚𝐺𝑖𝑖 | , Mean-6 = 6 1 ∑︂ ℓ,𝑏 𝐶ℓ,𝑏 .<br><!-- End of picture text -->

Each generated image contributes once. Coverage is weighted by target-unit count within a group, followed by an equal-weight average over six groups. The metric does not check order or directly penalize extra OCR units; it is not edit distance or exact string accuracy. Pooling all matching units across languages yields a different micro-coverage score and mixes English words with Chinese characters. 

_Generation settings._ For every evaluated model, we generate four images per task and include all four samples in scoring, without best-of-four selection. OCR inputs are resized to 1024 × 1024, while native generation resolutions follow each model’s supported settings. Ideogram 4 safety-refusal images receive a score of zero. 

_Ideogram 4 refusals._ At CFG 4, Ideogram 4 produces 61 refusal images among 960 generation attempts, all in the EN-short group (61 of 160). These tasks feature relatively sparse text rendered in large type. No refusals occur in EN-medium, EN-long, or any of the 480 Chinese images. Table 4 counts each refusal as zero coverage: its matched-unit count is set to _𝑚𝑖_ = 0, while its target units remain in the denominator. We also evaluate a second convention that excludes refusal images from both the numerator and denominator. This leaves 99 scored images in EN-short and 160 in each of the other five groups, for 899 images in total. 

Table 16 compares the two conventions. Mean-3 averages the three length-bin scores within a language, while language coverage and total coverage pool matching and target units over the corresponding images. Mean-6 retains equal weighting across the six language–length groups under both conventions. Excluding refusals raises EN-short coverage from 44.93% to 72.41% and Mean-6 from 63.47% to 68.05%; Chinese scores are unchanged. 

25 

**Table 16 LLTB** coverage (%) of Ideogram 4 at CFG 4 under two refusal-handling conventions. 

|Refusal handling|EN-S↑|EN-M↑|EN-L↑|ZH-S↑|ZH-M↑|ZH-L↑|Mean-6↑|
|---|---|---|---|---|---|---|---|
|Scored as zero|44.9|97.9|97.5|48.8|59.9|31.8|63.5|
|Excluded|72.4|97.9|97.5|48.8|59.9|31.8|68.1|



With refusals scored as zero, EN Mean-3 and pooled coverage are 80.11% and 92.34%, respectively; excluding refusals raises them to 89.27% and 96.00%. ZH Mean-3 and pooled coverage remain 46.83% and 44.03% under both conventions. Total pooled coverage is 55.03% with refusals scored as zero and 55.51% with refusals excluded. 

#### **G.2 RLA** 

_Task construction._ We construct 61 tasks from manually screened design references: 20 posters, 20 infographics, and 21 user interfaces. Each task is expressed as a concise Chinese request; the reference images contain text in multiple languages. Short, detailed, and enhanced prompts are alternative descriptions of the same task, allowing prompt strategies to be compared on a shared task set. 

_Generation and fixed outputs._ A participant is a generator paired with a prompt strategy. Each participant generates a single image per task, using a fixed seed where the generator supports it, without re-sampling, manual filtering, or best-of- _𝑘_ selection, and this image is held fixed for all raters. Target canvases preserve the reference aspect ratio at approximately one megapixel, with dimensions divisible by 16. The 31 target sizes span 1,034,752–1,063,424 pixels. Generation sizes follow model-specific constraints: Krea 2 Raw limits the longest side to 1024 pixels; HiDream-O1 and SenseNova U1 may produce larger images; Nano Banana Pro and Hunyuan Image 3 use their supported size and aspect-ratio options. 

_Presentation and judging._ Raters compare two images for the same task while viewing its original short request. The interface hides model names and expanded prompts. Image pairs are fixed before voting, and left/right positions are randomized for each rater and pair. Pair selection uses participant- and comparison-group exposure weights, with a shuffled presentation order for each rater. The number of judgments can vary across pairs. 

The choices are A better, B better, tie, both bad, and skip. Instructions prioritize adherence to the short request, then rendering quality, and then spatial relationships when content and quality are comparable. Raters consider completeness, readable and intact text/elements, grouping, reading order, and visual hierarchy. Optional defect tags provide supporting annotations rather than separately scored dimensions. Skip is reserved for images that cannot be loaded or judged. 

_Votes and Bradley–Terry ratings._ Wins and losses count as one and zero; tie and both-bad votes split one win equally. We fit 



<!-- Start of picture text -->
𝑃 ( 𝑖 ≻ 𝑗 ) = exp( 𝜃𝑖 ) 𝐸𝑖 = 1500 + ln 10 400 𝜃𝑖 .<br>exp( 𝜃𝑖 ) + exp( 𝜃𝑗 ) ,<br><!-- End of picture text -->

Each participant receives 0.25 pseudo-wins and 0.25 pseudo-losses against a strength-one virtual anchor to keep estimates finite. Ratings are ordered by fitted _𝐸𝑖_ ; they are not sequential Elo updates. Preference score rate, when reported, is ( _𝑤_ + 0 _._ 5 _𝑡_ )/( _𝑤_ + _𝑙_ + _𝑡_ ), with both-bad included in _𝑡_ . Unequal opponent exposure makes this a different statistic from the fitted rating. Fitting aggregates votes without equal-task/category averaging or inverse-exposure weighting. 

_Confidence intervals._ Asymptotic 95% confidence intervals use the Fisher information of real comparisons, excluding pseudo-match curvature. Within each connected comparison component, we impose a zero-sum 

26 

parameter constraint and take a generalized inverse to obtain standard errors, reporting _𝐸𝑖_ ± 1 _._ 959964 SE( _𝐸𝑖_ ). These intervals quantify uncertainty in relative ratings under the comparison model and do not adjust for correlations between votes from the same task or rater. We fit each comparison group separately using votes between its participants. 

_Evaluation coverage._ Table 17 summarizes the complete comparison groups used to fit the ratings. Figure 4 presents nine end-to-end systems, five prompt strategies, and nine shared-prompt generators from these groups. Ratings use all valid within-group comparisons. Every model pair in each group receives at least one judgment. 

**Table 17** Human-evaluation coverage of the rating groups on the 61 **RLA** tasks. A task–pair is one task paired with an unordered pair of participants. Coverage counts task–pairs with at least one valid vote. 

|Group|Participants|Votes|Model pairs|Task–|pairs|Coverage|
|---|---|---|---|---|---|---|
|Main systems|11|1420|55/55|1045/|3355|31.1%|
|Prompt strategies|9|1533|36/36|848/|2196|38.6%|
|Shared natural prompts|10|576|45/45|539/|2745|19.6%|



Skip and rejected votes are excluded, and all remaining votes receive equal weight. In the main-system comparison, **MOSS-Image** with Layout PE receives 293 wins, 100 ties, and 64 losses across 457 votes, giving a preference score rate of 75.1%. In the shared-prompt comparison, **MOSS-Image** receives 98 wins, 18 ties, and 12 losses across 128 votes, giving a preference score rate of 83.6%. The Bradley–Terry ratings additionally account for opponent strength. 

#### **G.3 Baseline and Ablation Configurations** 

_End-to-end systems._ The main **MOSS-Image** system uses the final Layout PE, with one independent planner session per task (Appendix F). The eight baseline systems receive the original short request and use their respective prompt-processing pipelines. The Ideogram 4 baseline uses local Qwen3VL-8B prompt enhancement. The comparison evaluates the complete generation pipeline for each configuration. 

_Prompt configurations. Short_ uses the concise task request, _Detailed_ uses the benchmark’s detailed description, and _Direct expansion_ enriches the short request without agentic routing or reference retrieval. _JSON layout_ passes the Layout PE specification directly to the generator, including literal text, elements, bounding boxes, typography, and spatial relationships; _Natural_ rewrites that plan as prose. _JSON layout_ and _Natural_ use specifications from the earlier shared-context Layout PE (Appendix F). Human evaluation uses one fixed image per configuration and task. 

_Shared-prompt generators._ The generators receive the same enhanced natural-language description for each task, derived from the earlier shared-context Layout PE, without further prompt enhancement. The rewrite preserves requested literal text and expresses coordinates, pixel dimensions, aspect ratios, and colors in prose. Each generator follows its supported resolution and aspect-ratio settings, and one fixed image per task is used for pairwise evaluation. 

#### **G.4 LongTextBench and 7Bench** 

Baseline scores on LongTextBench are collected from publicly available reports. All 7Bench results reported here are obtained through our own evaluation, as are the results on **LLTB** and **RLA** . 

_LongTextBench results._ Table 18 reports the LongTextBench comparison, including the 97.63 overall score of **MOSS-Image** . The listed models score 96.05–98.85 overall, consistent with near-saturation under this coverage metric. We therefore treat LongTextBench as supplementary evidence and use the substantially longer targets of **LLTB** to probe sustained text rendering in the main evaluation. 

27 

**Table 18** Comparison on LongTextBench. 

|Model|EN↑|ZH↑|Overall↑|
|---|---|---|---|
|SenseNova-U1.5-8B-MoT|98.80|98.90|98.85|
|Seedream 4.5|98.90|98.70|98.80|
|HiDream-O1-Image-Pro|98.20|98.00|98.10|
|HiDream-O1-Image|97.90|97.80|97.85|
|**MOSS-Image**|**98.08**|**97.17**|**97.63**|
|ERNIE-Image + PE|98.00|96.60|97.30|
|Nano Banana 2.0|98.00|96.50|97.25|
|SenseNova-U1-8B-MoT|97.90|96.20|97.05|
|Qwen-Image-2512|95.60|96.50|96.05|
|GPT Image 2|96.00|96.10|96.05|



_7Bench tasks and inputs._ 7Bench [21] evaluates layout-guided image generation on 224 prompt–layout pairs, with 32 tasks in each of seven categories: object binding, small bounding boxes, overlapping bounding boxes, color binding, attribute binding, object relationships, and complex compositions. Each task contains a scene description and one to four objects with target bounding boxes. The released annotations specify boxes as ( _𝑥_ min _, 𝑦_ min _, 𝑥_ max _, 𝑦_ max). These annotations define the desired object positions and sizes for evaluating spatial control. 

_7Bench generation and scoring._ Each run contains one generated image per task, covering 224 images and 576 target-object instances. GPT Image 2, Nano Banana Pro (Gemini 3 Pro Image), Seedream 5.0 Pro, and Qwen Image 3.0 Pro receive the original vision JSON prompts and generate at 1024 × 1024. Ideogram 4 is evaluated with its publicly released FP8 checkpoint, the higher-precision of its two public quantized variants (FP8 and NF4), at CFG 4. Its prompts are converted from the 7Bench annotations into its JSON input schema using a fixed rule applied uniformly to all tasks, preserving the scene description, object phrases, and bounding boxes without manual editing. We use the Extended TIFA evaluation pipeline with OWL-ViT to localize target objects. For each target box, the scorer selects the same-category detection with the largest intersection-over-union (IoU); a missing detection receives zero. Let _𝑢𝑗_ denote the resulting IoU for target instance _𝑗_ , _𝑁_ = 576, and _𝐷_ = { _𝑗_ : _𝑢𝑗 >_ 0}. We report 



<!-- Start of picture text -->
𝑁<br>mIoU = 𝑁 1 ∑︂ 𝑢𝑗 , mIoUdet = | 𝐷 1 | ∑︂ 𝑢𝑗 , DetRate = | 𝑁 𝐷 | .<br>𝑗 =1 𝑗 ∈ 𝐷<br><!-- End of picture text -->

Thus, mIoUdet measures localization quality for objects with positive detected overlap, while mIoU includes all target instances. Layout AUC is the arithmetic mean of the evaluator’s threshold accuracies at IoU thresholds 0 _._ 1 _,_ 0 _._ 2 _, . . . ,_ 0 _._ 9: 



<!-- Start of picture text -->
9<br>LayoutAUC = 1 9 ∑︂ Acc@ 10 𝑘 .<br>𝑘 =1<br><!-- End of picture text -->

The threshold accuracies are reported in Table 20. 

_Filtered outputs and results._ GPT Image 2 has 22 safety-blocked requests out of 224; their white placeholder images are retained in evaluation and contribute zero IoU. Ideogram 4 also produces filtered outputs. Table 3 reports mIoUdet alongside Layout AUC, separating localization quality among detected objects from overall threshold accuracy. Table 19 additionally reports mIoU over all 576 target instances and the positive-overlap detection counts and rates. **MOSS-Image** achieves mIoUdet = 0 _._ 8786, Layout AUC = 0 _._ 7031, and mIoU = 0 _._ 6788, with positive overlap for 445 of 576 target instances. The Ideogram 4 report lists a 7Bench mIoU of about 0.69 [36], whereas we measure 0.2433 (0.4449 over detected instances). Our evaluation uses the public FP8 checkpoint, rule-converted prompts, and the Extended TIFA pipeline, with filtered outputs and missing 

28 

detections scored as zero. Differences in model variant, prompt format, and evaluation implementation may account for the gap. 

**Table 19** Detailed layout-control results on 7Bench. All runs contain 224 images and 576 target objects. Detected objects have IoU greater than zero. 

|Model|mIoU↑|mIoUdet ↑|Detected|Det. rate↑|Layout AUC↑|
|---|---|---|---|---|---|
|GPT Image 2|0.1431|0.3042|271|0.4705|0.1554|
|Nano Banana Pro|0.1493|0.3296|261|0.4531|0.1628|
|Qwen Image 3.0 Pro|0.1694|0.3148|310|0.5382|0.1758|
|Seedream 5.0 Pro|0.1670|0.3273|294|0.5104|0.1794|
|Ideogram 4.0|0.2433|0.4449|315|0.5469|0.2046|
|**MOSS-Image**|**0.6788**|**0.8786**|**445**|**0.7726**|**0.7031**|



**Table 20** 7Bench accuracy at IoU thresholds from 0.1 to 0.9. Layout AUC is the arithmetic mean of these nine scores. 

|Model|Acc@0.1|Acc@0.2|Acc@0.3|Acc@0.4|Acc@0.5|Acc@0.6|Acc@0.7|Acc@0.8|Acc@0.9|
|---|---|---|---|---|---|---|---|---|---|
|GPT Image 2|0.4055|0.3337|0.2608|0.1749|0.1194|0.0662|0.0290|0.0089|0.0000|
|Nano Banana Pro|0.4018|0.3441|0.2727|0.2046|0.1287|0.0748|0.0320|0.0067|0.0000|
|Qwen Image 3.0 Pro|0.4647|0.3925|0.2980|0.2083|0.1339|0.0614|0.0216|0.0015|0.0000|
|Seedream 5.0 Pro|0.4803|0.3973|0.3114|0.2087|0.1194|0.0714|0.0246|0.0011|0.0000|
|Ideogram 4.0|0.4301|0.3813|0.3311|0.2786|0.2161|0.1484|0.0487|0.0052|0.0015|
|**MOSS-Image**|**0.7556**|**0.7511**|**0.7481**|**0.7336**|**0.7295**|**0.7284**|**0.7221**|**0.6942**|**0.4650**|



29 

### **H Supplementary Rubric-Based Evaluation** 

We additionally evaluate the 61 **RLA** tasks with a task-specific GPT-6 scoring rubric. This evaluation provides dimension-level diagnostics alongside the human-preference results in the main paper. 

_Task-specific criteria._ The task set contains 20 posters, 20 infographics, and 21 user interfaces. Each rubric is derived from the original short request. All outputs, including those generated from detailed or enhanced prompts, are judged against the same request. Layout criteria reflect the requested genre or the typical organization of a named product. Unspecified copy, colors, and composition remain open to design choices; additional content or visual complexity is rewarded only when it serves the request. 

_Dimensions and aggregation._ The six dimensions are theme and explicit requirements (including obvious factual errors), layout and genre correctness, text readability, content coherence, aesthetics and visual hierarchy, and rendering integrity. Their weights are **w** = (30 _,_ 20 _,_ 15 _,_ 10 _,_ 20 _,_ 5). Each dimension is scored from 0 to 5: 0 denotes missing or unusable core requirements, 1 severe problems, 2 partial fulfillment, 3 the main requirements with visible problems, 4 minor local defects, and 5 clear and coordinated fulfillment. For model _𝑚_ on task _𝑖_ , we compute 



<!-- Start of picture text -->
6 61<br>𝑟𝑚,𝑖,𝑑<br>𝑠𝑚,𝑖 = ∑︂ 𝑤𝑑 5 , 𝑆𝑚 = 61 1 ∑︂ 𝑠𝑚,𝑖 .<br>𝑑 =1 𝑖 =1<br><!-- End of picture text -->

Thus _𝑆𝑚_ lies in [0 _,_ 100] and weights tasks equally; equal totals are tied. Failed, blank, garbled, or blocked outputs remain in the denominator, and a blank image without an identifiable design receives six zeros. Output-size compliance is recorded separately and does not enter the visual score. Checks within a dimension are considered jointly rather than weighted by their count, and defects are not indiscriminately penalized across multiple dimensions. 

_Judging procedure._ Each image receives one primary GPT-6 assessment using the anonymized image, the original short request, and its task-specific rubric. Model identities and human-preference rankings are hidden from the judge. Targeted visual spot checks identify scoring issues. Factual content is classified as showing no obvious error, containing a concrete error, or being unverifiable. Identified factual errors affect the theme-and-requirements score, without an additional penalty to the total. Plausible fictional details are permitted when appropriate to the task. 

_Configurations and results._ Table 21 reports separate GPT-6 rubric evaluations of end-to-end systems, prompt strategies, and generators under enhanced natural-language prompts. In the system comparison, **MOSSImage** obtains 94.93, compared with 97.72 for GPT Image 2. Under shared enhanced natural-language prompts, **MOSS-Image** obtains 87.62, followed by SenseNova U1 at 79.51. The same **MOSS-Image** natural-language outputs are used in both ablations. The **MOSS-Image** JSON-layout entries in panels (a) and (b) use the final and earlier Layout PE versions, respectively (Appendix F), and are therefore not directly comparable. 

_Interpretation._ The rubric provides dimension-level diagnostics but limited separation among the strongest configurations. In the prompt-enhancement ablation, enhancement without agentic planning, detailed prompts, and JSON layout score 95.59, 95.46, and 95.07, respectively, a spread of only 0.52 points. This requirement-focused scale is less sensitive to fine differences in complex content organization and visual design. We therefore use human preferences as the primary ranking evidence and the rubric as supplementary analysis. Because GPT-6 serves as both planner and automated judge, the human evaluation also provides an independent assessment of the resulting designs. 

30 

**Table 21** Supplementary GPT-6 rubric-based evaluation on the 61 **RLA** tasks. Each image is judged against the original short request and its task-specific rubric. Dimension means are on a 0–5 scale; Total is the weighted score on a 0–100 scale. Bold totals mark the best score within each panel. These automatic scores complement the human-preference results. 

###### **(a) End-to-end systems** 

|Model|Topic|Layout|Text|Coh.|Aesth.|Rend.|Total↑|
|---|---|---|---|---|---|---|---|
|GPT Image 2|4.77|4.92|4.95|4.79|5.00|5.00|**97.72**|
|**MOSS-Image + Layout PE**|4.72|4.80|4.62|4.66|4.84|4.87|94.93|
|Qwen Image 3.0 Pro + PE|4.48|4.82|4.61|4.59|4.89|4.97|93.64|
|Seedream 5.0 Pro|4.39|4.56|4.11|4.11|4.62|4.87|88.52|
|Nano Banana Pro|4.23|4.41|3.92|3.85|4.46|4.84|85.15|
|ERNIE Image + PE|3.52|3.80|4.56|3.90|4.10|4.92|79.15|
|Hunyuan Image 3 Instruct + PE|3.84|3.82|4.11|3.66|4.05|4.80|78.95|
|Boogu Image + PE|3.70|3.92|3.62|3.62|3.77|4.56|75.66|
|Ideogram 4 + local PE|2.43|2.25|1.90|2.16|2.13|3.46|45.56|



###### **(b) Prompt strategies on a fixed MOSS-Image checkpoint** 

|Prompt strategy|Topic|Layout|Text|Coh.|Aesth.|Rend.|Total↑|
|---|---|---|---|---|---|---|---|
|Enhanced without agentic|4.79|4.85|4.77|4.67|4.75|4.79|**95.59**|
|Detailed|4.84|4.87|4.72|4.61|4.70|4.77|95.46|
|Enhanced JSON layout|4.82|4.87|4.61|4.64|4.72|4.69|95.07|
|Enhanced natural|4.59|4.43|4.21|4.03|4.31|4.43|87.62|
|Short|2.33|2.67|1.30|1.64|2.74|3.95|46.72|



###### **(c) Generators under shared enhanced-natural prompts** 

|Model|Topic|Layout|Text|Coh.|Aesth.|Rend.|Total↑|
|---|---|---|---|---|---|---|---|
|**MOSS-Image**|4.59|4.43|4.21|4.03|4.31|4.43|**87.62**|
|SenseNova U1|4.20|4.16|3.49|3.51|3.97|4.31|79.51|
|ERNIE Image|3.77|3.26|3.02|2.72|3.46|4.16|68.16|
|Ideogram 4|3.70|3.11|2.95|2.79|2.74|3.80|63.87|
|Qwen Image 2512|2.80|2.89|1.67|1.97|3.46|4.16|55.31|
|Boogu Image|3.13|2.95|1.64|2.07|2.95|3.64|55.08|
|FLUX.2|2.07|2.59|0.89|1.51|3.18|3.95|45.10|
|Krea 2 Raw|2.39|2.66|0.97|1.70|2.46|3.31|44.44|
|Z-Image Base|2.49|2.33|1.16|1.56|2.30|2.74|42.79|
|Hunyuan Image 3 Instruct|2.05|2.26|1.13|1.57|2.39|3.28|40.74|
|LongCat Image|1.72|2.18|0.80|1.25|2.66|3.33|37.90|
|HiDream-O1 (dev-2604)|1.26|1.15|1.64|1.39|1.36|2.52|27.84|



Topic: theme and explicit requirements; Coh.: content coherence; Aesth.: aesthetics; Rend.: rendering integrity. Weights are 30%, 20%, 15%, 10%, 20%, and 5%, respectively. Local PE denotes a Qwen3VL-8B-based prompt rewriter. The same **MOSS-Image** enhanced-natural images and scores are used in panels (b) and (c). The **MOSS-Image** JSON-layout entries in panels (a) and (b) use different Layout PE versions (Appendix F). 

31 

### **I Layout-Guided Control: Case Studies** 

Figure 8 presents two qualitative editing cases: rearranging information blocks and replacing prominent text while retaining the overall design. 

_Reordering information blocks._ In the typhoon infographic, the second and third panels exchange positions: water-vapor ascent precedes convection development in the revised version. The associated headings, explanatory text, and illustrations follow the new order, while the seven-panel structure, blue palette, title banner, and bottom summary remain recognizable. The change therefore involves coordinating several related elements within a common layout. 

_Replacing prominent text._ In the city poster, the dominant three-line title changes from `KRASNOYARSK` to `CALIFORNIA` . The revised design retains the large photograph-filled letters, light background, red accents, and peripheral annotations. Letter shapes and interior imagery adapt to the new word while preserving the typographic composition. Smaller city labels remain from the original design. Together, the two cases demonstrate targeted changes to content and spatial arrangement while preserving the overall visual style. 



<!-- Start of picture text -->
(a) Reorder steps 2 and 3 (b) Replace the main title<br>Before After Before After<br><!-- End of picture text -->









**Figure 8 Qualitative editing cases under layout constraints.** (a) Reordering the second and third infographic steps together with their associated content. (b) Replacing `KRASNOYARSK` with `CALIFORNIA` while retaining the photographfilled lettering style and overall composition. Within each pair, left: before; right: after. Local visual details vary. 

32 

### **J Line-Break Alignment: Denoising Case Study** 

Figure 9 compares the denoising process with and without explicit line breaks in the prompt. The columns show outputs after sampling steps 1, 8, 16, 24, and 30. Both runs use 30 denoising updates with a timestep shift of _𝑠_ = 3. Starting from the uniform unshifted grid _𝑢𝑘_ = 1 − _𝑘_ /30, the shifted noise level is 



<!-- Start of picture text -->
𝑠𝑢𝑘 3 𝑢𝑘<br>𝜎𝑘 = = , 𝑘 = 0 , . . . ,  30 .<br>1 + ( 𝑠 − 1) 𝑢𝑘 1 + 2 𝑢𝑘<br><!-- End of picture text -->

The displayed snapshots are recorded after update _𝑘_ and are labeled with the corresponding _𝜎𝑘_ ; the final step has _𝜎_ 30 = 0. 

With explicit line breaks, the character content of many lines is already distinguishable at step 8 and becomes clearer as denoising proceeds. Without line breaks, several rows remain ambiguous at intermediate steps, and malformed characters persist in the final displayed step. This qualitative comparison illustrates how specifying line boundaries can help establish the content of each line earlier and improve the final text rendering. 



<!-- Start of picture text -->
With line breaks<br>Step 1 Step 8 Step 16 Step 24 Step 30<br>𝜎 = 0 . 9886 𝜎 = 0 . 8919 𝜎 = 0 . 7241 𝜎 = 0 . 4286 𝜎 = 0<br>Without line breaks<br>Step 1 Step 8 Step 16 Step 24 Step 30<br>𝜎 = 0 . 9886 𝜎 = 0 . 8919 𝜎 = 0 . 7241 𝜎 = 0 . 4286 𝜎 = 0<br><!-- End of picture text -->











**Figure 9 Line-break conditioning during denoising.** Top: prompt with explicit line breaks. Bottom: prompt without line breaks. Each column shows the same denoising step, progressing from left to right; labels give the step number and post-update noise level _𝜎_ . Explicit line breaks help the character content of each line become recognizable earlier, with clearer text in the final displayed step. 

33 

### **K Bounding-Box Coordinates: Generalization to Unseen Resolutions** 

Figure 10 compares a lower-resolution bee-anatomy infographic with two outputs generated at a higher resolution unseen during training, using different bounding-box coordinate representations. Zero-centered absolute coordinates follow the center-relative pixel convention described in Appendix C.3; relative coordinates are normalized to [0 _,_ 1000]. 

At the unseen resolution, normalized coordinates in panel (b) concentrate the infographic in a smaller central region, leaving wider margins. Center-relative pixel coordinates in panel (c) distribute the content across the canvas and more closely preserve the spatial scale of the lower-resolution design. This example shows how the coordinate representation affects layout transfer to a larger canvas. 



<!-- Start of picture text -->
(a) Lower resolution (b) Unseen resolution (c) Unseen resolution<br>Comparison Relative [0 ,  1000] Zero-centered absolute<br><!-- End of picture text -->







**Figure 10 Generalization to a resolution unseen during training.** (a) Lower-resolution comparison. (b) Relative coordinates normalized to [0 _,_ 1000] concentrate the content into a smaller central region at the unseen resolution. (c) Zero-centered absolute coordinates better preserve the overall spatial scale at the same unseen resolution. Images are displayed at a common height for visual comparison. 

### **L Related Work** 

_Foundation models and pretraining._ Latent diffusion [5] and diffusion transformers [37] underpin modern image generation. SDXL [6], Stable Diffusion 3 [38], FLUX [7], Qwen-Image [8], Z-Image [9], and ERNIEImage [10] advance general-purpose synthesis and instruction following. Qwen-Image-2.1 [39] further unifies image generation and editing with a compact 7B visual generator, improved typography, and native support for transparent images. SenseNova-U1.5 [40] pursues native unified visual understanding and generation through an encoder-free and VAE-free architecture, with advances in bilingual text rendering, infographic generation, and complex composition. Training recipes are also central: PixArt- _𝛼_ [41] emphasizes informative captions and staged training, while Z-Image combines data curation, multi-level captions, and progressive training. Building on this direction, **MOSS-Image** documents the corpus, multi-granularity and structure-aware supervision, and resolution schedule used to pretrain a 5B generator, with a focus on bilingual long-form text and complex graphics. 

_Visual text generation._ GlyphControl [42] and TextDiffuser [43] use glyph or character-level guidance to improve text rendering. AnyText [44] extends controlled rendering to multiple languages, and AnyText2 [45] adds customizable font and color attributes. TextDiffuser-2 [46] further uses language models for layout planning and line-level text-position encoding, while Qwen-Image [8] incorporates strong text rendering into a general-purpose model. These advances motivate our study of long passages within dense, multi-element graphics, where character fidelity and overall composition must be evaluated together. 

_Layout-conditioned generation._ ControlNet [47] and T2I-Adapter [48] introduce spatial control through auxiliary conditioning modules; GLIGEN [49], LayoutDiffusion [50], and BoxDiff [51] explore grounding, layout-aware modeling, and training-free box constraints, respectively. FIBO [52] improves compositional control through long structured captions with descriptive spatial fields, while **MOSS-Image** additionally 

34 

supports explicit bounding-box coordinates. Spatial alignment alone, however, does not establish accurate long-form text rendering. Closely related concurrent work, Ideogram 4 [36], trains on structured JSON captions with text and layout descriptions, supports bounding-box control and LLM-based prompt expansion, and reports text-rendering and layout results. Its public weight release is limited to FP8/NF4 quantized checkpoints, accompanied by inference code but not a complete pretraining recipe. Our work documents corpus construction, supervision design, and the training schedule for a 5B generator targeting bilingual long passages and dense graphic layouts. **LLTB** and **RLA** assess rendering under extended text lengths and complete-system performance, respectively. 

_Prompt enhancement and image agents._ Promptist [53] learns to adapt user inputs to model-preferred prompts, and Z-Image [9] incorporates reasoning-based prompt enhancement. Concurrent Qwen-Image-Agent [12] constructs generation context through planning, reasoning, search, memory, and feedback, including layoutaware content planning. Its training-free framework operates over existing image generators. **MOSS-Image** combines agent-produced layout specifications with a newly pretrained backbone that learns from textrich data and explicit text-and-structure supervision. Our distinction concerns training the renderer and connecting it to structured layout specifications; prompt-strategy and cross-backbone comparisons examine how these components affect the outputs. 

_Evaluation of text-rich graphics._ GenEval [54] and T2I-CompBench [55] assess compositional alignment. MARIO-Eval [43], AnyText-benchmark [44], and LongTextBench [20] target visual text, while 7Bench [21] evaluates layout-guided generation and IA-Bench [12] tests image-agent capabilities. Our **LLTB** extends bilingual text rendering to longer passages, and **RLA** evaluates content, layout, and text quality jointly for complete systems responding to realistic graphic-design requests. 

35
