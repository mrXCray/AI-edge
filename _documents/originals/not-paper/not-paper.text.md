[Original](https://arxiv.org/pdf/2512.04198) · [PDF](not-paper.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# **Network of Theseus (Like the ship)** 

**Vighnesh Subramaniam**<sup>**1**</sup><sup>_∗_</sup> **, Colin Conwell**<sup>**2**</sup> **, Boris Katz**<sup>**1**</sup> **, Andrei Barbu**<sup>1</sup> **, Brian Cheung**<sup>3</sup> 

1MIT CSAIL 2Department of Cognitive Science, Johns Hopkins University 3UCSF 

> 1 `{vsub851,boris,abarbu}@mit.edu` 

> 2 `cconwel2@jhu.edu` 

> 3 `bcheung@ucsf.edu` 

## **Abstract** 

A standard assumption in deep learning is that the inductive bias introduced by a neural network architecture must persist from training through inference. The architecture you train with is the architecture you deploy. This assumption constrains the community from selecting architectures that may have desirable efficiency or design properties due to difficulties with optimization. We challenge this assumption with the Network of Theseus (NoT), a method for progressively converting a trained, or even untrained, guide network architecture part-by-part into an entirely different target network architecture while preserving the performance of the guide network. At each stage, components in the guide network architecture are incrementally replaced with target architecture modules and aligned via representational similarity metrics. This procedure preserves most of the functionality of the guide network even under substantial architectural changes—for example, converting a convolutional network into a multilayer perceptron, or GPT-2 into a recurrent neural network. By decoupling optimization from deployment, NoT expands the space of viable inference-time architectures, opening opportunities for better accuracy–efficiency tradeoffs and enabling more directed exploration of the architectural design space. 

## **1 Introduction** 

In machine learning research, we tend to assume that training is coupled with inference. If a specific architecture is trained to solve a task with specific inductive biases and computational mechanisms, that same architecture should be used at test time. This assumption is embedded in common practice. Neural architecture search (NAS) discovers an efficient inference-time architecture that is then trained and deployed [62, 40, 29]. Compression pipelines prune and quantize a trained model to meet deployment budgets while preserving the trained structure [16, 24]. This assumption applies even in settings like distillation, where teacher networks train student networks designed explicitly for inference [20, 15, 41, 22]. A few lines of work partially relax this coupling by training a supernet and selecting subnets for deployment [6, 54], but the resulting inference models remain architectural subgraphs or variants of the original training network rather than cross-architectural conversions. 

We challenge this premise that the architecture used for training must be the architecture used for inference. Decoupling the architecture used for training from that used for inference would enable models to be trained with large, optimization friendly architectures and converted into lighter architectures for efficient inference on edge devices. This would also enable controlled exploration of inductive biases by comparing architectures without confounding optimization difficulty. 

> _∗_ Corresponding author. Code: `https://github.com/vsubramaniam851/net-convert` 

40th Conference on Neural Information Processing Systems (NeurIPS 2026). 

Large-scale analyses demonstrate that very different architectures (e.g. CNNs vs Transformers) converge toward similar internal representations as they scale [23, 17, 27, 9]. Furthermore, classic observations of representational alignment across independently trained networks [39, 26] suggest that sufficiently expressive, distinct architectures can implement the same input–output functions. This statement of universality is also supported by theoretical work that shows that functions that are Turing-computable can be approximated by any neural network [36]. However, the real challenge is not whether such functions exist, but how to reach them through optimization. This view implies that architectural priors are not constraints that must persist at inference, but are primarily training biases – scaffolds designed to guide and stabilize optimization. 

Motivated by these perspectives and potential benefits, we introduce _Network of Theseus_ (NoT), a part-by-part conversion procedure that starts from a given guide architecture and progressively replaces its components (e.g. layers) with target modules. Our name for this procedure is a reference to Plutarch’s Ship of Theseus paradox [35], which asks: once all the decaying planks of a ship are replaced (and none of the original remain), is it still the same ship? 

At each replacement stage, we instantiate a target module and optimize it to match the activations of the guide network using a representational distance function [26, 11, 10]. This optimization transfers priors between networks at a lower level, e.g. at the layer level rather than at the architectural level [45]. After the conversion is complete, the resultant target architecture is trained end-to-end on the downstream task. This staged alignment decouples training from deployment: we can train with one architecture and convert it into an entirely different one for test-time use, aiming to preserve the original performance as closely as possible. 

Using NoT, we show broad architectural conversions including convolutional (CNN) models to fully connected MLPs with low-rank linear layers, vision transformers with multihead attention to tokenwise MLPs, and transformer language models to Elman RNNs. Interestingly, we observe even untrained guide networks contain useful inductive biases; NoT transfers these effectively, yielding performance comparable to using trained guides. Furthermore, we find that NoT can convert from larger to smaller networks and that converting from a larger to a smaller architecture (e.g., a deeper ResNet to a shallower one) can at minimum preserve performance. We show our conversions using centered kernel alignment (CKA) and further validate our findings by introducing a new kernel-based similarity metric, differentiable mutual nearest neighbors (D-MNN). Designed from the metric introduced in Huh et al. [23], D-MNN exploits local geometric structure for comparing representations. 

NoT has both practical and theoretical implications for architectural transfer and design. With trained or untrained guides, we can convert to architectures that are more efficient or better aligned with deployment constraints or theoretical desiderata. Because NoT aims to preserve performance during conversion, it enables discovery of inference architectures with accuracy–efficiency tradeoffs not previously attained, including transfers from larger (even untrained) guides to smaller targets. NoT implies that designing and training an architecture with simple optimization dynamics is not necessary: we can now design and deploy neural networks where constraints matter, expanding architectural choice at inference time without resolving the full supervised learning problem from scratch for every candidate design. 

Our contributions are as follows: 

1. We introduce the Network of Theseus (NoT), a method to part-by-part convert from one architecture to another using representational alignment. 

2. We demonstrate NoT across a wide variety of architectural conversions such as converting convolutions in ResNet-18 to linear layers to create an MLP or converting attention in GPT2 to RNN layers to create a Deep RNN. We find that across all conversions, we preserve performance of the original architecture despite dramatic architectural shifts. 

3. Surprisingly, we find that we can perform the same conversion starting from an untrained network architecture, demonstrating that we can transfer inductive biases to our target networks. 

4. We validate our findings using representational similarity metrics like CKA and introduce a new metric based on a differentiable version of mutual nearest neighbors, D-MNN, to further validate our findings as general and invariant to metric. 

2 



Figure 1: **Network of Theseus** . A network can be converted to any desired target network by replacing each piece of the original network incrementally, part-by-part. Each original part is replaced by optimizing the representational alignment, _ℓSIM_ , of the target part to the original part. After all original parts are replaced, only the target network remains and can be trained on any downstream task (i.e. standard training). 

## **2 Related Work** 

**Architectural Transfer via Linearizing Transformers** : NoT is a general method that builds on work applying cross-architectural distillation for linearizing transformers [32, 57, 58, 4]. These works focus on specifically distilling multihead attention to either SSMs [52, 5] or linear attention. Most approaches involve training linear attention layers or SSMs to approximate softmax attention via MSE. Some show that linearizing can specifically scale to very large transformers [57] e.g. 7B - 72B LLMs without considerable effect on performance. 

These papers are significantly different from NoT, both in scope and approach. We greatly expand architectural transfer with linear attention or SSMs to transfers that are not dependent on having the same computations in order to use MSE. Our representational distance functions allow for any architectural pairing as well, making our conversions much richer. While previous work linearized with only linear attention, we can now focus on other layer replacements such as converting convolutional layers to linear layers, etc. NoT also makes methodological changes to how layer swaps are applied, considering changes that are staged and progressive rather than all-at-once. Our comparisons show that this progressive replacement is important, especially when architectures are different. 

**Model Distillation and Compression** : Distillation [20, 15, 43, 21, 46, 8, 28] transfers knowledge from a teacher model to a student model by introducing a new component to the loss function that forces the student model to behave like the teacher model [25, 61]. This usually consists of penalizing the KL-divergence between the logit predictions of the student and teacher model. Methods have been proposed that use CKA as an alignment approach between representations of two networks or with representations in the brain with notable improvement in network performance [42, 12]. 

Other works also transfer knowledge across models while compressing information. For example, BERT-of-Theseus [53] uses the "Ship-of-Theseus" framing to compress BERT into a smaller architecture using stochastic replacement schedule during supervised training. NoT significantly expands on BERT-of-Theseus to include multiple replacement schedules, a wider range of architectures, and untrained starting architectures. Similarly, other papers gradually convert layers to identity functions in order to shrink the given architecture [7], where adjacent convolutions are merged for inference. This uses a within-architecture training trick to prune non-linearities and fuse layers. 

We distinguish NoT from distillation and compression. NoT aligns computations and can transfer inductive biases from one architecture to another. Like prior work [45, 48, 60], this allows us to use completely untrained guide networks as part of our conversion, although our replacement strategy in 

3 

NoT is distinct from this previous work. Doing the same with distillation would lead to much worse results [45]. NoT is significantly different from previous work using feature kernels to convert across architectures [45, 18]. To our knowledge, the stage-wise replacement of NoT has not been proposed in previous work. These works do not use representational alignment as an initialization method as well. 

**Representational Convergence** : Our paper builds on prior investigations into representational alignment across different network architectures. Prior work has seen both behavioral and representational convergence across diverse neural network architectures. For example, prior work has found that networks trained with self-supervised and supervised have similar errors, indicating behavioral alignment [14]. Many other prior works have discovered similar representational alignment through different similarity metrics such as kernel alignment [23, 17] and model stitching [3]. These prior works have discovered representational convergence across different architectures, learning tasks, and even modalities. This representational convergence across architectures and learning tasks have been exploited in prior work to improve network performance. For example, representational alignment is used to fix architectures that are traditionally ill-suited for certain tasks due to optimization failures or diffusion models with inconsistent representations [55]. Similar to these, we use representational convergence in NoT to convert across architectures progressively. 

## **3 Methods: Network of Theseus (NoT)** 

**Network of Theseus (NoT)** provides a general procedure for replacing parts of a source (“guide”) network with parts of a target architecture while preserving internal representations. At any time, a subset of components is replaced; we then train the replaced subset to _match_ the guide’s activations, stage by stage, according to a **replacement schedule** . Figure 1 illustrates our default schedule, **progressive replacement** , which we find works best empirically. Figure 2 compares alternative schedules. NoT is task-agnostic. After the replacement completes, we finetune end-to-end for the downstream objective (e.g., image classification or language modeling). 

Let _f_<sup>_G_</sup> ( _·_ ) be a fixed guide network with _k_ layers and let _f_<sup>_T_</sup> ( _·_ ; _θ_ ) denote the under-construction target network obtained by replacing some of the guide’s layers with new modules (e.g., Conv2d _→_ Linear, attention variants, or block-level substitutions). We assume that both networks share input/output interfaces so that they can be run on the same inputs **_x_** _∈_ X . For a mini-batch from train, let **_A_**<sup>_G_</sup> _i_<sup>(</sup><sup>**_x_**)and</sup><sup>**_A_**</sup><sup>_T_</sup> _i_<sup>(</sup><sup>**_x_**;</sup><sup>_θ_)betheactivationsextractedatlayer</sup><sup>_i_from</sup><sup>_f G_and</sup><sup>_f T_,respectively.In</sup> practice, for similarity computation, we flatten spatial/token dimensions. 

We write _g_ ( _·, ·_ ) _∈_ [0 _,_ 1] for a representational similarity (e.g., linear CKA) and use its complement ∆( **_A_** _,_ **_B_** ) ≜ 1 _− g_ ( **_A_** _,_ **_B_** ) _∈_ [0 _,_ 1] as a **dissimilarity** to be minimized. 

### **3.1 Part-by-part matching objective** 

For illustrative purposes, we show how to apply NoT for a single layer _i_ . The matching loss is _Li_ ( **_θ_** _i_ ) = E **_x_** _∼D_ �∆� **_A_**<sup>_T_</sup> _i_<sup>(</sup><sup>**_x_**;</sup><sup>**_θ_**</sup><sup>_i_)</sup><sup>_,_</sup><sup>**_A_**</sup><sup>_G_</sup> _i_<sup>(</sup><sup>**_x_**)</sup> �� where _θi_ are the parameters introduced at location _i_ by the replacement. At a training _stage_ , we optimize a set _I ⊆{_ 1 _, · · · , k}_ of replaced layers jointly: 



<!-- Start of picture text -->
1<br>LI ( θ I ) = E x ∼D � ∆� A T i ( x ;  θ I ) ,  A G i ( x ) � . (1)<br>|I|<br>� i∈I �<br><!-- End of picture text -->

Layers not in _I_ are frozen to prevent drift in the guide pathway. 

**Replacement Modules** : NoT is agnostic to the specific replacement, requiring only shape compatibility. For Conv2d, we use an _equivalent low-rank linear layer_ that applies to a flattened input and reshapes back to the expected output. Because of a large parameter count for the target linear layer, we first apply a linear layer to project the input to a lower dimensionality and then use another linear layer to project the desired output dimensionality, both of which are tunable. For attention, we support replacements with basic tokenwise MLPs, without any token-mixing, or RNNs. The framework also accommodates block-level replacements e.g., ResNet-50 _→_ ResNet-18 basic blocks. 

4 



<!-- Start of picture text -->
Sequential Independent Joint<br>ℓ SIM<br>ℓ SIM<br>ℓ SIM ℓSIM ℓ SIM<br>ℓSIM ℓSIM ℓ SIM<br>X X X X X X X X<br>Patch 1 Patch 2 Patch 1 Patch 2<br><!-- End of picture text -->

Figure 2: **Alternative replacement schedules** : Sequential freezes earlier replacements. Independent fits each layer using guide inputs. Joint trains all target layers at once. 

### **3.2 Replacement Schedules** 

A **replacement schedule** is a sequence S = ( _I_ 1 _, · · · , IT_ ) of index sets indicating which layers are trainable at each stage. NoT supports several schedules; we adopt **progressive replacement** by default due to its favorable stability–accuracy tradeoff. 

**Progressive** : At stage _t_ , we replace the _t_ -th layer and set _It_ = _{_ 1 _, · · · t}_ jointly optimizing all previously replaced layers together with the new one. This minimizes error accumulation while x feature distributions calibrated across the replaced prefix (Figure 1). 

**Sequential** : Identical to progressive in the order of replacement, but we _freeze_ all previously replaced layers and optimize only the newest one, i.e., _It_ = _{t}_ with earlier replacements fixed. This can suffer from error accumulation because misalignment in earlier layers propagates forward (Figure 2). 

**Independent** : Each layer _i_ is optimized _in place_ using the guide’s input distribution at that layer, without coupling to other replacements. After fitting all layers independently, we assemble the full target. This avoids sequential error accumulation but introduces distribution shift once the independently trained layers are composed (Figure 2). 

**Joint** : Replace all _k_ layers at once and set _I_ 1 = _{_ 1 _, · · · , k}_ . This removes schedule bias but can be harder to optimize because later layers must adapt to rapidly changing early layers (Figure 2). This is closest to [45] although our application is closest to an initialization. 

**Group-wise variants** : Beyond scalar layer indices, _It_ can denote _groups_ (e.g., a ResNet group). Our approach supports progressive group introduction (e.g., ResNet-50 _→_ ResNet-18) as well as progressive _alignment_ where a smaller student unfreezes groups over time to match a fixed teacher. 

### **3.3 Similarity choices and Tasks** 

We instantiate _g_ with **linear CKA** or **differentiable mutual nearest neighbors (D-MNN)** , both of which are scale-invariant across rows (mini-batch samples). D-MNN is a representational similarity metric designed and introduced in this paper based on the nearest neighbor metric used in Huh et al. [23]. In this work, we were inspired by the locality property of the metric and aimed to make it differentiable in the hope that local structure in the representation space has structure that can be exploited and aligned. We refer to Section B.1 and Section B.2. 

## **4 Experiments** 

We apply NoT across a range of architectures and replacements to measure how well we can use our staged replacement across different replacement schedules. For all experiments, we compare using a trained and untrained guide network and separate training for representational similarity and task training into two stages. 

**Tasks** : We consider image classification and language modeling in this paper. For testing image classification, we use the ImageNet dataset [13], measuring Top-1 performance on the pre-defined 

5 

#### ResNet-50 → ResNet-18 



<!-- Start of picture text -->
Ste p  1: Pro g ressive La y er Re p lacement Ste p  2: Standard Trainin g<br>ℓSIM ℓTRAIN<br>y<br>ℓSIM<br>ℓSIM<br>ℓSIM<br>X X X X X X<br>Patch 1 Patch 2 Patch 3<br>ResNet-50 ResNet-18 ResNet-18<br><!-- End of picture text -->

Figure 3: **NoT makes any-to-any architecture conversion possible.** Without the requirement of functional intermediate models, the target network can be any architecture. For instance, we convert the deeper ResNet-50 to the shallower ResNet-18. Blue squares are a set of multiple ResNet-50 blocks. These are replaced with a single ResNet-18 block. ResNet-18 blocks are added until we have a full ResNet-18 network. 

validation set. For language modeling, we use the Wikitext-103 dataset [33] where models must predict the next token given some context. We use a sequence length of 128 for all models and use the training, validation and testing sets defined by the dataset. We tokenize the text using the GPT-2 [38] tokenizer. 

**Architectures and Replacements** : We study cross-family and within-family conversions spanning convolutions, attention, and recurrent computation. In all cases, layers are progressively replaced and optimized to match the guide’s intermediate activations via representational similarity. 

_ResNet-18→MLP_ : We convert ResNet-18 [19] to a fully-connected MLP by replacing each convolutional layer with a linear layer. This removes the spatial priors of convolutional layers such as receptive fields or translational equivariance. We use two low-rank linear layers (rank 256-1024) to keep the parameter size of the linear layers reasonable, as discussed in Section 3.1. Batch normalization recalibration details are in Section B. 

_DINOv2→Patch-MLP_ : We convert DINOv2 [34] to a patch-wise MLP by replacing each multihead attention with a token-wise MLP that applies feedforward layers independently to each visual token. This eliminates cross-token communication, increasing efficiency at the cost of token interaction. 

_GPT-2→RNN_ : We replace GPT-2 [38, 49] multihead attention layers with two Elman RNN layers per attention block. This tests whether sequential memory-based processing can substitute for parallel attention mechanisms. 

_ResNet-50→ResNet-18_ : We study architectural transfer rather than direct replacements that require matching input and output shapes. We map every four ResNet-50 blocks to one ResNet-18 block (blocks follow [19]), see Figure 3. We rebuild ResNet-18 block by block, independent of the guide architecture. At each stage the new block learns to match the representations of its four source blocks, testing whether NoT transfers depth based expressivity to a shallower model. This setting shows NoT can operate across any architectural conversion. See Section C.2 for details. 

_GPT-2 Large→GPT-2 Small_ : We conduct the same architectural transfer for language models. We map every three GPT-2 Large blocks to one GPT-2 Small block (blocks follow [38, 49] and correspond to transformer decoder layers). We rebuild GPT-2 block by block, independent of the guide architecture. At each stage, the new block learns to match the representations of its three blocks. 

**Training** : For each setting, we train NoT with a guide network and the target replacements. We include a baseline with _naive replacement_ where all guide network layers are replaced with the target modules from scratch for a fair comparison to understand what representational similarity provides to performance. The baseline is FLOP matched so this is trained with tasked training for the same number of optimization steps as progressive replacement, including alignment and standard training. All replacement schedules are also trained for the same total optimization steps as well, so they are 

6 



Figure 4: **Progressive layer replacement preserves performance.** Across patches, NoT aligns each replacement before finetuning the hybrid network, far exceeding naive replacement. Forward and reverse replacement perform similarly, and D-MNN is consistent with CKA in ResNet-18 _→_ MLP. 

|Original (Guide)_→_Target|Similarity Metric|Guide|NoT|Baseline|
|---|---|---|---|---|
||||**ImageNet Top-1 Accur**<br>|**acy**(_↑_)<br>|
|ResNet-18_→_MLP|CKA|69.66|62.12_±_0.42 (_↑_22.11)|40.01_±_1.44|
|ResNet-18_→_MLP|D-MNN|69.66|60.28_±_0.39 (_↑_20.27)|40.01_±_1.44|
|DINOv2_→_Patch-MLP|CKA|81.03|72.56_±_0.20 (_↑_3.84)|68.72_±_0.55|
|DINOv2_→_Patch-MLP|D-MNN|81.03|73.02_±_0.84 (_↑_4.30)|68.72_±_0.55|
|ResNet-50_→_ResNet-18|CKA|76.13|73.81_±_0.26 (_↑_4.91)|68.90_±_0.33|
|ResNet-50_→_ResNet-18|D-MNN|76.13|73.02_±_0.84 (_↑_4.12)|68.90_±_0.33|
||||<br>**Perplexity**(_↓_)||
|GPT-2_→_RNN|CKA|37.50|50.58_±_0.89 (_↓_68.86)|119.44_±_3.01|
|GPT-2_→_RNN|D-MNN|37.50|47.44_±_1.91 (_↓_70.00)|119.44_±_3.01|
|GPT-2 Large_→_GPT-2 Small|UCKA|22.05|24.98_±_1.52 (_↓_3.03)|28.01_±_1.02|
|GPT-2 Large_→_GPT-2 Small|D-MNN|22.05|26.02_±_1.22 (_↓_1.99)|28.01_±_1.02|



Table 1: **Network of Theseus vastly improves over naive replacement and preserves performance** . We compare NoT with a FLOP-matched standard training and the original guide network performance. We find that NoT vastly outperforms naive replacement, close to 25% on ImageNet and 70 points on Wikitext-103. 

FLOP-matched. During task training, all networks are trained with cross-entropy loss, without loss of generality. For all task training and representational similarity optimization, we use the AdamW [30] optimizer. When optimizing representational similarity, we also incorporate gradient clipping due to unstable training. We use CKA and D-MNN for all settings. 

We use batch size 256 throughout because representational similarity estimates improve with more samples. Alignment learning rates and epochs are tuned per stage (15–100 epochs), and imageclassification runs use warmup plus cosine scheduling [31]. Task training runs for 100 epochs with swept learning rates and 5–10 warmup epochs under the same scheduler; full hyperparameters are in Section C. After tuning, each setting is run with 5 seeds and we report standard errors. For Wikitext-103, test perplexity is taken from the epoch with the lowest seed-averaged validation loss. 

## **5 Results** 

**NoT significantly outperforms naive replacement** : We apply NoT to all of our previously described networks and summarize the results in Table 1. We find that across all settings, NoT improves performance over naive replacement by up to 22%. For example, we find that fully-connected MLPs can only be trained to achieve 40% accuracy. With NoT, we improve by 22% and identify a fully-connected MLP that is competitive with ResNet-18. Similarly, we are able to replace attention in vision transformers with Patch-MLPs while preserving accuracy, meaning that token communication is not necessary for downstream image classification, achieving competitive results on DINOv2. This holds for Elman RNNs, which become effective replacements for attention computations. Most excitingly, we find that NoT can be applied across similar architectures like ResNet-18. These results far exceed naive replacement and standard training. We also find consistent results with D-MNN as with CKA. 

Figure 4 tracks progressive replacement for ResNet-18 and DINOv2 against the guide and naive target. Forward and reverse schedules both outperform naive training. Reverse replacement is slightly 

7 

|Original_→_Target|Similarity Metric|Progressive|Joint|Independent|Sequential|
|---|---|---|---|---|---|
||||**ImageNet Top**|**-1 Accuracy**(_↑_)||
|ResNet-18_→_MLP|CKA|62.12_±_0.42|57.98_±_0.28|45.10_±_0.23|30.73_±_0.14|
|ResNet-18_→_MLP|D-MNN|60.28_±_0.39|57.66_±_0.22|45.81_±_0.06|31.90_±_0.33|
|DINOv2_→_Patch-MLP|CKA|72.56_±_0.20|70.42_±_0.33|66.02_±_0.47|47.15_±_0.32|
|DINOv2_→_Patch-MLP|D-MNN|73.02_±_0.84|71.69_±_0.94|69.88_±_0.13|51.94_±_1.55|
|ResNet-50_→_ResNet-18|CKA|73.81_±_0.26|70.38_±_0.35|61.51_±_0.46|61.08_±_0.15|
|ResNet-50_→_ResNet-18|D-MNN|73.02_±_0.84|69.12_±_1.10|60.87_±_0.11|62.04_±_0.92|
||||**Perple**|**xity**(_↓_)||
|GPT-2_→_RNN|CKA|50.58_±_0.89|57.69_±_0.58|100.94_±_1.15|121.36_±_2.23|
|GPT-2_→_RNN|D-MNN|47.44_±_1.91|56.66_±_1.55|115.96_±_1.65|136.98_±_0.54|
|GPT-2 Large_→_GPT-2|UCKA|24.98_±_1.52|25.04_±_1.33|33.66_±_0.94|29.62_±_2.36|
|GPT-2 Large_→_GPT-2|D-MNN|26.02_±_1.22|27.20_±_1.43|33.96_±_2.65|34.91_±_3.41|



Table 2: **Progressive replacement outperforms other replacement schedules** : We compare progressive replacement with previously discussed replacement schedules, finding that our staged, progressive schedule is extremely useful. All replacement schedules are trained for the same FLOP budget. Joint replacement is the closest but likely requires significantly longer training. 

|Original_→_Target<br>S|imilarity Metric|**Gu**|**ide**|Baseline|
|---|---|---|---|---|
|||Trained|Untrained||
|||**ImageN**|**et Top-1 Acc**|**uracy**(_↑_)|
|ResNet-18_→_MLP|CKA|62.12_±_0.42|60.85_±_0.48|40.01_±_1.44|
|ResNet-18_→_MLP|D-MNN|60.28_±_0.39|60.90_±_0.69|40.01_±_1.44|
|DINOv2_→_Patch-MLP|CKA|72.56_±_0.20|70.39_±_0.25|68.72_±_0.55|
|DINOv2_→_Patch-MLP|D-MNN|73.02_±_0.84|68.15_±_0.96|68.72_±_0.55|
|ResNet-50_→_ResNet-18|CKA|73.81_±_0.26|71.61_±_0.42|68.90_±_0.33|
|ResNet-50_→_ResNet-18|D-MNN|73.02_±_0.84|70.22_±_1.18|68.90_±_0.33|
|||**Wik**|**itext Perplexi**|**ty**(_↓_)|
|GPT-2_→_RNN|CKA|50.58_±_0.89|58.26_±_0.43|119.44_±_3.01|
|GPT-2_→_RNN|D-MNN|47.44_±_1.91|49.71_±_2.56|119.44_±_3.01|
|GPT-2 Large_→_GPT-2|UCKA|24.98_±_1.52|25.10_±_1.97|28.01_±_1.02|
|GPT-2 Large_→_GPT-2|D-MNN|26.02_±_1.22|26.15_±_2.43|28.01_±_1.02|



Table 3: **NoT with untrained guide networks improves over naive replacement** . Can we apply NoT with untrained guide networks to transfer inductive bias? We find that untrained guide networks contain useful inductive biases and can improve over naive replacement with no alignment, given by baseline. NoT with untrained guide networks is competitive with NoT with trained guide networks. 

weaker, likely from representational drift but still achieves strong performance. Drops at layers such as layer 13 of ResNet-18 indicate bottlenecks associated with downsampling layers. 

**NoT significantly outperforms training from scratch** : Training MLPs on ImageNet remains difficult: Bachmann et al. [2] report 51.5% with heavy training and test-time augmentation. NoT achieves higher accuracy without such augmentation, highlighting the gap between functions an MLP can represent and those reached by direct optimization. 

**Alignment becomes more challenging at the end** : Figure 5 shows CKA loss during ResNet18 _→_ MLP alignment. Bottleneck layers such as 8 and 13, associated with downsampling in ResNet18, are harder to align, and later layers are generally harder across reverse replacement, DINOv2, and GPT-2. Improved late-stage alignment is a clear target for future work. 

**CKA alignment predicts accuracy and improves with rank** : Using checkpoints from the final progressive stage, Figure 6 shows that higher average CKA predicts higher task accuracy. Larger low-rank linear layers reduce CKA loss and improve downstream accuracy, suggesting further capacity or optimization can improve NoT. 

8 



Figure 5: **Representational similarity across stages reveals difficult layers** : (left) We show CKA similarity losses (log-scaled) across all stages of progressive replacement. We see that CKA loss decreases across all stages for all layers. (right) We plot the final CKA loss for the last stage across all layers. We can identify bottleneck layers that are more difficult to align. Specifically, layers 6, 8, 13, and the final layers have higher loss. Layers 6, 8, and 13 are associated with downsampling in ResNet-18. 

Figure 6: **NoT performance improves with larger CKA and larger ranks** : We compare final task performance of the ResNet-18 _→_ MLP setting over different final CKA alignment scores (left) and linear layer ranks (right). We find that stronger average alignment for the final stage leads to better performance. Similarly, larger rank leads to better loss and stronger task performance. 

**Progressive replacement outperforms other schedules** : Table 2 compares progressive, joint, independent, and sequential schedules. Progressive is strongest across settings; joint is closest but likely needs more training, independent suffers composition-time distribution shift, and sequential accumulates error. 

**Untrained guide networks improve over naive replacements** : Table 3 shows that NoT transfers useful priors from untrained guides [45, 48, 60]. This distinguishes NoT from distillation, which is weak with untrained teachers. For example, untrained ResNet-50 _→_ ResNet-18 improves the target by 3%, suggesting depth and connectivity can be transferable even without learned weights. 

## **6 Conclusion** 

Training and inference are usually coupled, but Network of Theseus (NoT) breaks this coupling by progressively replacing a guide network with target modules while aligning intermediate representations; therefore, the trained function can be carried into a different inference architecture. Across ImageNet and Wikitext-103, this staged conversion preserves much of the guide’s performance for large cross-family changes, specifically ResNet-18 _→_ MLP, DINOv2 _→_ Patch-MLP, ResNet-50 _→_ ResNet18, GPT-2 _→_ RNN, whereas naive replacement collapses. Therefore, representational alignment is the key mechanism. 

Regardless of whether the guide architecture was trained for a downstream task or not, we find that such staged replacement allows for an inductive bias transfer, allowing us to discover target architectures that preserve performance in comparison to the guide architecture. Our results raise concrete scientific questions: What defines a “discoverable representation”, one that a different target architecture can reliably realize, and how can training objectives be designed to increase discoverability? Given that NoT decouples training from deployment, how should we jointly choose guide architectures (for favorable optimization geometry) and target architectures (for deployment desiderata such as latency, memory, and parallelism) to trace the optimal alignment–efficiency frontier? 

9 

We believe NoT reframes how we think about architectural design. If representational alignment can be used to carry performance across network architecture families, then the new goal of an architecture during training is to construct discoverable representations rather than dictating the deployed inference architecture. 

**Limitations** : We have not fully explored the space of architectures in our current work and, more importantly, have not reached the boundary of the performance of our alignment procedure for two reasons. First, we have not reached a point of overfitting in Figure 6 that increased target network capacity continues to improve performance, indicating that further training is necessary to see such convergence. Second, this lack of coverage is due to computational limitations as the progressive process requires more resources that simply fitting all layers at once. This gap between our performance and the possible best performance is driven by certain bottleneck layers, e.g. optimizing the last layers as shown in Figure 5. Further training methods can be explored to improve these results such as more data augmentation. 

In most cases, Network of Theseus does not drive target network to match or beat guide network performance. The remaining gap is likely driven by the capacity of the target network and what can learned. This gap is interesting because it is indicative of what is special about the current networks we are designing. Further research will be dedicated to tightening this gap. 

## **Acknowledgments** 

This work was supported by the DARPA Mathematics for the DIscovery of ALgorithms and Architectures (DIAL) program, the DARPA Knowledge Management at Scale and Speed (KMASS) program, the NSF award 2124052, the MIT-IBM Watson AI Lab, the Department of the Air Force Artificial Intelligence Accelerator under Cooperative Agreement Number FA8750-19-2-1000, and the Air Force Office of Scientific Research (AFOSR) under award number FA9550-21-1-0399. The views and conclusions contained in this document are those of the authors and should not be interpreted as representing the official policies, either expressed or implied, of the Department of the Air Force or the U.S. Government. The U.S. Government is authorized to reproduce and distribute reprints for Government purposes notwithstanding any copyright notation herein. 

We would like to thank Chris Wang, David Mayo, Phillip Isola and the rest of the Isola lab for their broad feedback on this work. 

## **References** 

- [1] Shaden Alshammari, John Hershey, Axel Feldmann, William T Freeman, and Mark Hamilton. I-con: A unifying framework for representation learning. _arXiv preprint arXiv:2504.16929_ , 2025. 

- [2] Gregor Bachmann, Sotiris Anagnostidis, and Thomas Hofmann. Scaling mlps: A tale of inductive bias. _Advances in Neural Information Processing Systems_ , 36:60821–60840, 2023. 

- [3] Yamini Bansal, Preetum Nakkiran, and Boaz Barak. Revisiting model stitching to compare neural representations. _Advances in neural information processing systems_ , 34:225–236, 2021. 

- [4] Aviv Bick, Kevin Li, Eric Xing, J Zico Kolter, and Albert Gu. Transformers to ssms: Distilling quadratic knowledge to subquadratic models. _Advances in Neural Information Processing Systems_ , 37:31788–31812, 2024. 

- [5] Aviv Bick, Tobias Katsch, Nimit Sohoni, Arjun Desai, and Albert Gu. Llamba: Scaling distilled recurrent models for efficient language processing. _arXiv preprint arXiv:2502.14458_ , 2025. 

- [6] Han Cai, Chuang Gan, Tianzhe Wang, Zhekai Zhang, and Song Han. Once-for-all: Train one network and specialize it for efficient deployment. _arXiv preprint arXiv:1908.09791_ , 2019. 

- [7] Hanting Chen, Yunhe Wang, Jianyuan Guo, and Dacheng Tao. Vanillanet: the power of minimalism in deep learning, 2023. URL `https://arxiv.org/abs/2305.12972` . 

- [8] Liqun Chen, Dong Wang, Zhe Gan, Jingjing Liu, Ricardo Henao, and Lawrence Carin. Wasserstein contrastive representation distillation. In _Proceedings of the IEEE/CVF conference on computer vision and pattern recognition_ , pages 16296–16305, 2021. 

10 

- [9] Colin Conwell, Jacob S Prince, Kendrick N Kay, George A Alvarez, and Talia Konkle. A large-scale examination of inductive biases shaping high-level visual representation in brains and machines. _Nature communications_ , 15(1):9383, 2024. 

- [10] Corinna Cortes, Mehryar Mohri, and Afshin Rostamizadeh. Algorithms for learning kernels based on centered alignment. _The Journal of Machine Learning Research_ , 13:795–828, 2012. 

- [11] Nello Cristianini, John Shawe-Taylor, Andre Elisseeff, and Jaz Kandola. On kernel-target alignment. _Advances in neural information processing systems_ , 14, 2001. 

- [12] Joel Dapello, Kohitij Kar, Martin Schrimpf, Robert Geary, Michael Ferguson, David D Cox, and James J DiCarlo. Aligning model and macaque inferior temporal cortex representations improves model-to-human behavioral alignment and adversarial robustness. _bioRxiv_ , pages 2022–07, 2022. 

- [13] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li Fei-Fei. Imagenet: A largescale hierarchical image database. In _2009 IEEE conference on computer vision and pattern recognition_ , pages 248–255. Ieee, 2009. 

- [14] Robert Geirhos, Kantharaju Narayanappa, Benjamin Mitzkus, Matthias Bethge, Felix A Wichmann, and Wieland Brendel. On the surprising similarities between supervised and selfsupervised models. _arXiv preprint arXiv:2010.08377_ , 2020. 

- [15] Jianping Gou, Baosheng Yu, Stephen J Maybank, and Dacheng Tao. Knowledge distillation: A survey. _International Journal of Computer Vision_ , 129(6):1789–1819, 2021. 

- [16] Song Han, Huizi Mao, and William J Dally. Deep compression: Compressing deep neural networks with pruning, trained quantization and huffman coding. _arXiv preprint arXiv:1510.00149_ , 2015. 

- [17] Yena Han, Tomaso A Poggio, and Brian Cheung. System identification of neural systems: If we got it right, would we know? In _International Conference on Machine Learning_ , pages 12430–12444. PMLR, 2023. 

- [18] Bobby He and Mete Ozay. Feature kernel distillation. In _International conference on learning representations_ , 2022. 

- [19] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In _Proceedings of the IEEE conference on computer vision and pattern recognition_ , pages 770–778, 2016. 

- [20] Geoffrey Hinton. Distilling the knowledge in a neural network. _arXiv preprint arXiv:1503.02531_ , 2015. 

- [21] Cheng-Yu Hsieh, Chun-Liang Li, Chih-Kuan Yeh, Hootan Nakhost, Yasuhisa Fujii, Alexander Ratner, Ranjay Krishna, Chen-Yu Lee, and Tomas Pfister. Distilling step-by-step! outperforming larger language models with less training data and smaller model sizes. _arXiv preprint arXiv:2305.02301_ , 2023. 

- [22] Tao Huang, Shan You, Fei Wang, Chen Qian, and Chang Xu. Knowledge distillation from a stronger teacher. _Advances in Neural Information Processing Systems_ , 35:33716–33727, 2022. 

- [23] Minyoung Huh, Brian Cheung, Tongzhou Wang, and Phillip Isola. The platonic representation hypothesis. _arXiv preprint arXiv:2405.07987_ , 2024. 

- [24] Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang, Andrew Howard, Hartwig Adam, and Dmitry Kalenichenko. Quantization and training of neural networks for efficient integer-arithmetic-only inference. In _Proceedings of the IEEE conference on computer vision and pattern recognition_ , pages 2704–2713, 2018. 

- [25] Taehyeon Kim, Jaehoon Oh, NakYil Kim, Sangwook Cho, and Se-Young Yun. Comparing kullback-leibler divergence and mean squared error loss in knowledge distillation. _arXiv preprint arXiv:2105.08919_ , 2021. 

- [26] Simon Kornblith, Mohammad Norouzi, Honglak Lee, and Geoffrey Hinton. Similarity of neural network representations revisited. In _International conference on machine learning_ , pages 3519–3529. PMLR, 2019. 

- [27] Yixuan Li, Jason Yosinski, Jeff Clune, Hod Lipson, and John Hopcroft. Convergent learning: Do different neural networks learn the same representations? _arXiv preprint arXiv:1511.07543_ , 2015. 

11 

- [28] Tao Lin, Lingjing Kong, Sebastian U Stich, and Martin Jaggi. Ensemble distillation for robust model fusion in federated learning. _Advances in neural information processing systems_ , 33: 2351–2363, 2020. 

- [29] Hanxiao Liu, Karen Simonyan, and Yiming Yang. Darts: Differentiable architecture search. _arXiv preprint arXiv:1806.09055_ , 2018. 

- [30] I Loshchilov. Decoupled weight decay regularization. _arXiv preprint arXiv:1711.05101_ , 2017. [31] Ilya Loshchilov and Frank Hutter. Sgdr: Stochastic gradient descent with warm restarts. _arXiv preprint arXiv:1608.03983_ , 2016. 

- [32] Jean Mercat, Igor Vasiljevic, Sedrick Keh, Kushal Arora, Achal Dave, Adrien Gaidon, and Thomas Kollar. Linearizing large language models. _arXiv preprint arXiv:2405.06640_ , 2024. 

- [33] Stephen Merity, Caiming Xiong, James Bradbury, and Richard Socher. Pointer sentinel mixture models. _arXiv preprint arXiv:1609.07843_ , 2016. 

- [34] Maxime Oquab, Timothée Darcet, Théo Moutakanni, Huy Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez, Daniel Haziza, Francisco Massa, Alaaeldin El-Nouby, et al. Dinov2: Learning robust visual features without supervision. _arXiv preprint arXiv:2304.07193_ , 2023. 

- [35] Plutarch. _Parallel Lives_ . 100–125. Composed ca. 100–125 CE. 

- [36] Tomaso Poggio and Maia Fraser. Compositional sparsity of learnable functions. _Bulletin of the American Mathematical Society_ , 2024. 

- [37] PyTorch Contributors. ReduceLROnPlateau — PyTorch 2.9 documentation. `[https:](https://docs.pytorch.org/docs/stable/generated/torch.optim.lr_scheduler.ReduceLROnPlateau.html) [//docs.pytorch.org/docs/stable/generated/torch.optim.lr_scheduler.](https://docs.pytorch.org/docs/stable/generated/torch.optim.lr_scheduler.ReduceLROnPlateau.html) `[ReduceLROnPlateau.html](https://docs.pytorch.org/docs/stable/generated/torch.optim.lr_scheduler.ReduceLROnPlateau.html)` , 2025. Accessed: 2025-11-28. 

- [38] Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. Language models are unsupervised multitask learners. _OpenAI blog_ , 1(8):9, 2019. 

- [39] Maithra Raghu, Justin Gilmer, Jason Yosinski, and Jascha Sohl-Dickstein. Svcca: Singular vector canonical correlation analysis for deep learning dynamics and interpretability. _Advances in neural information processing systems_ , 30, 2017. 

- [40] Esteban Real, Alok Aggarwal, Yanping Huang, and Quoc V Le. Regularized evolution for image classifier architecture search. In _Proceedings of the aaai conference on artificial intelligence_ , volume 33, pages 4780–4789, 2019. 

- [41] Adriana Romero, Nicolas Ballas, Samira Ebrahimi Kahou, Antoine Chassang, Carlo Gatta, and Yoshua Bengio. Fitnets: Hints for thin deep nets. _arXiv preprint arXiv:1412.6550_ , 2014. 

- [42] Aninda Saha, Alina Bialkowski, and Sara Khalifa. Distilling representational similarity using centered kernel alignment (cka). In _Proceedings of the the 33rd British Machine Vision Conference (BMVC 2022)_ . British Machine Vision Association, 2022. 

- [43] V Sanh. Distilbert, a distilled version of bert: Smaller, faster, cheaper and lighter. _arXiv preprint arXiv:1910.01108_ , 2019. 

- [44] Le Song, Alex Smola, Arthur Gretton, Karsten M Borgwardt, and Justin Bedo. Supervised feature selection via dependence estimation. In _Proceedings of the 24th international conference on Machine learning_ , pages 823–830, 2007. 

- [45] Vighnesh Subramaniam, David Mayo, Colin Conwell, Tomaso Poggio, Boris Katz, Brian Cheung, and Andrei Barbu. Training the Untrainable: Introducing Inductive Bias via Representational Alignment. In _Advances in Neural Information Processing Systems (NeurIPS)_ , 2025. 

- [46] Yonglong Tian, Dilip Krishnan, and Phillip Isola. Contrastive representation distillation. _arXiv preprint arXiv:1910.10699_ , 2019. 

- [47] Ilya O Tolstikhin, Neil Houlsby, Alexander Kolesnikov, Lucas Beyer, Xiaohua Zhai, Thomas Unterthiner, Jessica Yung, Andreas Steiner, Daniel Keysers, Jakob Uszkoreit, et al. Mlp-mixer: An all-mlp architecture for vision. _Advances in neural information processing systems_ , 34: 24261–24272, 2021. 

- [48] Dmitry Ulyanov, Andrea Vedaldi, and Victor Lempitsky. Deep image prior. In _Proceedings of the IEEE conference on computer vision and pattern recognition_ , pages 9446–9454, 2018. 

- [49] A Vaswani. Attention is all you need. _Advances in Neural Information Processing Systems_ , 2017. 

12 

- [50] Shashanka Venkataramanan, Amir Ghodrati, Yuki M Asano, Fatih Porikli, and Amirhossein Habibian. Skip-attention: Improving vision transformers by paying less attention. _arXiv preprint arXiv:2301.02240_ , 2023. 

- [51] Jiahao Wang, Songyang Zhang, Yong Liu, Taiqiang Wu, Yujiu Yang, Xihui Liu, Kai Chen, Ping Luo, and Dahua Lin. Riformer: Keep your vision backbone effective but removing token mixer. In _Proceedings of the IEEE/CVF conference on computer vision and pattern recognition_ , pages 14443–14452, 2023. 

- [52] Junxiong Wang, Daniele Paliotta, Avner May, Alexander Rush, and Tri Dao. The mamba in the llama: Distilling and accelerating hybrid models. _Advances in Neural Information Processing Systems_ , 37:62432–62457, 2024. 

- [53] Canwen Xu, Wangchunshu Zhou, Tao Ge, Furu Wei, and Ming Zhou. BERT-of-theseus: Compressing BERT by progressive module replacing. In _Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)_ , pages 7859–7869, Online, November 2020. Association for Computational Linguistics. URL `[https://www.aclweb.](https://www.aclweb.org/anthology/2020.emnlp-main.633) [org/anthology/2020.emnlp-main.633](https://www.aclweb.org/anthology/2020.emnlp-main.633) . 

- [54] Jiahui Yu, Linjie Yang, Ning Xu, Jianchao Yang, and Thomas Huang. Slimmable neural networks. _arXiv preprint arXiv:1812.08928_ , 2018. 

- [55] Sihyun Yu, Sangkyung Kwak, Huiwon Jang, Jongheon Jeong, Jonathan Huang, Jinwoo Shin, and Saining Xie. Representation alignment for generation: Training diffusion transformers is easier than you think. _arXiv preprint arXiv:2410.06940_ , 2024. 

- [56] Weihao Yu, Chenyang Si, Pan Zhou, Mi Luo, Yichen Zhou, Jiashi Feng, Shuicheng Yan, and Xinchao Wang. Metaformer baselines for vision. _IEEE Transactions on Pattern Analysis and Machine Intelligence_ , 46(2):896–912, 2023. 

- [57] Michael Zhang, Simran Arora, Rahul Chalamala, Alan Wu, Benjamin Spector, Aaryan Singhal, Krithik Ramesh, and Christopher Ré. Lolcats: On low-rank linearizing of large language models. _arXiv preprint arXiv:2410.10254_ , 2024. 

- [58] Michael Zhang, Kush Bhatia, Hermann Kumbong, and Christopher Ré. The hedgehog & the porcupine: Expressive linear attentions with softmax mimicry. _arXiv preprint arXiv:2402.04347_ , 2024. 

- [59] Shuoxi Zhang, Hanpeng Liu, Stephen Lin, and Kun He. You only need less attention at each stage in vision transformers. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_ , pages 6057–6066, 2024. 

- [60] Ziqian Zhong and Jacob Andreas. Algorithmic capabilities of random transformers. _Advances in Neural Information Processing Systems_ , 37:104357–104382, 2024. 

- [61] Wangchunshu Zhou, Canwen Xu, and Julian McAuley. Bert learns to teach: Knowledge distillation with meta learning. _arXiv preprint arXiv:2106.04570_ , 2021. 

- [62] Barret Zoph and Quoc V Le. Neural architecture search with reinforcement learning. _arXiv preprint arXiv:1611.01578_ , 2016. 

13 

## **A Appendix Overview** 

The ship wherein Theseus and the youth of Athens returned had thirty oars, and was preserved by the Athenians down even to the time of Demetrius Phalereus, for they took away the old planks as they decayed, putting in new and stronger timber in their place, insomuch that this ship became a standing example among the philosophers, for the logical question of things that grow; one side holding that the ship remained the same, and the other contending that it was not the same. –Plutarch 

We present additional details of NoT, experiments and analysis, as well as additional results. In Section B, we provide further details of NoT, providing an overview of the method and covering the similarity metrics applied in this paper, CKA and D-MNN in detail. In Section C, we provide additional details on our experiments, going into further detail on training and evaluation. We cover our batch normalization recalibration as well as general details on our ResNet-50 _→_ ResNet-18 result. In Section E, we recreate Figure 5 with D-MNN for further analysis with D-MNN. In Section I, we compare hidden-state adapters and logit distillation. In Section J, we report inference latency measurements. In Section K, we provide further analysis of DINOv2 to investigate why we can remove cross-token calculations. 

## **B Methods Overview** 

We give an overview of NoT in Algorithm 1 and cover more methodological details here. 

|**Alg**|**orithm 1 Network of Theseus (NoT):**staged representational alignment and conversion|
|---|---|
|**Req**<br>1:|**uire:** Guide _f _<sup>_G_</sup>(_·_;_θ_<sup>_G_</sup>) (frozen), target _f _<sup>_T_ </sup>(init as _f _<sup>_G_</sup>), replacement mapping _R_ (shape-compatible),<br>schedule_S_ = (_I_1_, . . . , IT_)(default progressive), unlabeled inputs_X_, labeled data_D_ =_{_(_x, y_)_}_, similar-<br>ity_g_(e.g., CKA); define∆(**_A_**_,_**_B_**) = 1_−g_(**_A_**_,_**_B_**)<br> **for**_t_= 1to_T_ **do**<br>_▷_Alignment stage_t_|
|2:|# Replace layer_t_, assume previous layers have been replaced|
|3:|_Jt ←It \ It−_1;**replace**_{i ∈Jt}_in_f _<sup>_T_ </sup>with_{R_(_i_)_}_(initialize)|
|4:|**freeze** _~~θ~~_<sup>_T_</sup><br>_It_<br>and**unfreeze**_θ_<sup>_T_</sup><br>_It_<br>_▷_no drift outside replaced set|
|5:<br>6:|**for**mini-batches_x ∼X_ **do**<br>For each_i ∈It_: **_A_**<sup>_G_</sup><br>_i _<sup>_←_activations of layer</sup><sup>_i_ in</sup><sup>_f G_(</sup><sup>_x_);</sup><sup>**_A_**</sup><sup>_T_</sup><br>_i _<sup>_←_activations of layer</sup><sup>_i_ in</sup><sup>_f T_ (</sup><sup>_x_)</sup>|
|7:|_L_align _←_∆(**_A_**<sup>_T_</sup><br>_i _<sup>_,_</sup><sup>**_A_**</sup><sup>_G_</sup><br>_i_ <sup>)</sup>|
|8:<br>9:|Update_θ_<sup>_T_</sup><br>_It_ <sup>to minimize</sup><sup>_L_align</sup><br>**end for**|
|10: <br>|**end for**<br>|
|11: <br>12:|**Fine-tune**: unfreeze all_θ_<sup>_T_ </sup>and minimize_L_task(_f _<sup>_T_ </sup>(_x_)_, y_)over(_x, y_)_∈D_<br> **return**converted target_f _<sup>_T_</sup>|



### **B.1 Centered Kernel Alignment** 

To compare representations, we use a representation similarity metric, _M_ , which corresponds to centered kernel alignment (CKA) [26, 10, 11] in our setting. We specifically consider linear CKA. 

CKA uses kernel functions on mean-centered representations to compute representational similarity matrices, which are then compared via the Hilbert-Schmidt Independence Criterion (HSIC). More specifically, suppose we have two sets of representations **_A_** _∈_ R<sup>_b×d_1</sup> and **_B_** _∈_ R<sup>_b×d_2</sup> . We first compute the Gram matrices for each set of representations 



<!-- Start of picture text -->
K =  AA T ,  L  =  B ′ B ′T (2)<br><!-- End of picture text -->



<!-- Start of picture text -->
We center the Gram matrices by introducing a matrix,  H , where  H =  I b − 1 b 11 T  .<br><!-- End of picture text -->



<!-- Start of picture text -->
K ˜ =  HKH , L ˜  =  HLH (3)<br><!-- End of picture text -->

14 

We compute the HSIC on the Gram matrices. 



<!-- Start of picture text -->
HSIC ( K ,  L ) = tr( K ˜ , L ˜ ) (4)<br><!-- End of picture text -->

Finally, we define our linear CKA metric as: 



<!-- Start of picture text -->
HSIC ( K ,  L )<br>g CKA( A ,  B ′ ) := CKA( K ,  L ) = (5)<br>� HSIC ( K ,  K )  ∗ HSIC ( L ,  L )<br><!-- End of picture text -->

In our setting, we consider representational _dissimilarity_ and aim to minimize the dissimilarity between representations from our target network and guide network. We define this as: 



<!-- Start of picture text -->
∆CKA( A ,  B ) = 1  − g ( A ,  B ) (6)<br><!-- End of picture text -->

Linear CKA ranges from 0 to 1 (very different representations). Because of this, we take the complement by subtracting the linear CKA from 1 to represent dissimilarity. Most importantly, before computing _g_ , rows of **_A_** and **_B_** are _ℓ_ 2-normalized. 

### **B.1.1 Unbiased CKA** 

We use an unbiased estimator for HSIC for our GPT-2 Large _→_ GPT-2 Small experiments, motivated by findings covered in Section D. We cover the unbiased HSIC here. 

We start with our Gram matrices, **_K_** _,_ **_L_** . An unbiased estimator for HSIC then involves forming zero-diagonal copies of both matrices. 



<!-- Start of picture text -->
K ˜ :=  K  − diag( K ) , L ˜ :=  L  − diag( L ) , (7)<br><!-- End of picture text -->

so that **_K_**<sup>˜</sup> _ii_ = **_L_**<sup>˜</sup> _ii_ = 0 and **_K_**<sup>˜</sup> _ij_ = **_K_** _ij_ , **_L_**<sup>˜</sup> _ij_ = _Lij_ for _i̸_ = _j_ . Let **1** _∈_ R<sup>_m_</sup> be the all-ones vector. The unbiased estimator of HSIC is 



<!-- Start of picture text -->
1 tr( K ˜ L ˜ ) 2<br>HSICU ( K, L ) = m ( m − 3) tr( K ˜ L ˜ ) + ( m − 1)( m − 2) − m − 2 tr( K ˜ L ˜ ) , (8)<br>� �<br><!-- End of picture text -->

which is well-defined for _m ≥_ 4. The last term corresponds to the unbiased correction. 

### **B.2 Differentiable Mutual Nearest Neighbors** 

For Differentiable MNN (D-MNN), we use Huh et al. [23] and Alshammari et al. [1] to reformulate nearest neighbors into a differentiable form. 

Let _b_ be the mini-batch size and anchors _i ∈{_ 1 _, . . . , b}_ . Two encoders _f_ 1 _, f_ 2 produce features _ϕi_ = _f_ 1( _xi_ ) _∈_ R<sup>_d_</sup> , _ψi_ = _f_ 2( _yi_ ) _∈_ R<sup>_d_</sup> . Define _Ji_ = _{_ 1 _, . . . , b} \ {i}_ . For _k ∈_ N, let _sf_ 1( _i_ ) _, sf_ 2( _i_ ) _⊂Ji_ be the index sets of the _k_ nearest neighbors of _i_ under _{ϕj}_ and, _{ψj}_ , respectively. 

**k-Nearest Neighbors** : As defined by Huh et al. [23], the overlap score for anchor _i_ is 



<!-- Start of picture text -->
gNN ( ϕi, ψi ) = |sf 1( i ) , sf 2( i ) | (9)<br>k<br><!-- End of picture text -->

and the batch score is the average over _i_ . 

**From overlap to probabilities** : We introduce hard conditional distributions uniform on the kNN sets: 



<!-- Start of picture text -->
pf 1( j | i ) = 1 {j ∈ sf 1( i ) } , qf 2( j | i ) = 1 {j ∈ sf 2( i ) } , j ∈Ji. (10)<br>k k<br><!-- End of picture text -->

Then 



<!-- Start of picture text -->
� pf 1( j | i )  qf 2( j | i ) = |sf 1( i )  ∩ k 2 sf 2( i ) | , ⇒ gNN ( ϕi, ψi ) =  k � pf 1( j | i )  qf 2( j | i ) .<br>j∈Ji j∈Ji<br>(11)<br><!-- End of picture text -->

15 

**Differentiable conditional neighborhoods** : Let _τ >_ 0 be a temperature. Define pairwise similarities either by 



<!-- Start of picture text -->
2 i ϕj<br>s f ij =  − ∥ϕi − τ ϕj∥ 2 or s f ij = ϕ⊤ τ , j ∈Ji, (12)<br><!-- End of picture text -->

and analogously _s_<sup>_g_</sup> _ij_<sup>from</sup><sup>_{ψj}_.Let</sup><sup>_T f_</sup> _k_<sup>(</sup><sup>_i_)</sup><sup>_⊂Ji_and</sup><sup>_T_</sup> _k_<sup>_g_(</sup><sup>_i_)</sup><sup>_⊂Ji_denotetop-</sup><sup>_k_indexselections</sup> under _s_<sup>_f_</sup> _ij_<sup>and</sup><sup>_sg_</sup> _ij_<sup>, respectively.We define masked, normalized conditionals over the top-</sup><sup>_k_:</sup> 



<!-- Start of picture text -->
exp( s f ij 1)  1 {j ∈ T f k 1( i ) } exp( s f ij 2)  1 {j ∈ T f k 2( i ) }<br>Pij ≡ pf 1( j | i ) = , Qij ≡ qf 2( j | i ) = .<br>� j ′ ∈Tk f 1 ( i ) exp( s ij f 1 ′ ) � j ′ ∈Tk f 2 ( i ) exp( s ij f 2 ′ )<br>(13)<br><!-- End of picture text -->

(Any differentiable soft-top- _k_ operator may be used; with an exact mask and _τ →_ 0, _Pij_ and _Qij_ converge to the hard uniforms.) 

**D-MNN alignment and limit** : We define the differentiable alignment for anchor _i_ as the inner product 



<!-- Start of picture text -->
b<br>g soft( ϕi, ψi ) = � Pij Qij, g ¯soft = 1 b � m soft( ϕi, ψi ) . (14)<br>j∈Ji i =1<br><!-- End of picture text -->

Under the exact top- _k_ mask and _τ →_ 0, _Pij, Qij → k_<sup><u>1</u></sup><sup>**1**</sup><sup>_{j∈sf_1(</sup><sup>_i_)</sup><sup>_},_</sup> _k_<sup><u>1</u></sup><sup>**1**</sup><sup>_{j∈sf_2(</sup><sup>_i_)</sup><sup>_}_,sothat</sup> _k g_ soft( _ϕi, ψi_ ) _→ gNN_ ( _ϕi, ψi_ ) by equation 11. **Training objective** : Excluding the anchor, we write _Pi\∗_ = _{Pij}j∈Ji_ and similarly for _Q_ . When _P_ (from _f_ ) guides _Q_ (from _g_ ), we minimize 



<!-- Start of picture text -->
b<br>∆D-MNN := LKL = 1 b � DKL � Pi\∗ ��� Qi\∗ � . (15)<br>i =1<br><!-- End of picture text -->

This KL aligns conditional neighborhood distributions. Most importantly, before computing _g_ , rows of **_A_** and **_B_** are _ℓ_ 2-normalized. For our setting in this paper, we have to tune the temperature for D-MNN. 

### **B.3 Methodology Limitations** 

NoT has a number of limitations as covered previously. We go deeper into methodological limitations here. NoT can be expensive memory-wise and runtime-wise. Each stage of NoT requires independent tuning. We also find that training can take a significant amount of time. For some conversions, we ran some conversions for up to 50 epochs of training for the best conversion. We believe these limitations may be overcome with further training optimizations and techniques such as more rich data augmentation and stronger label smoothing as used in previous papers [2]. 

## **C Experimental Details** 

All training experiments were done on 8 H100 GPUs over 2 months in total. GPU optimization techniques were taken such as gradient accumulation and gradient checkpointing and some experiments with converting ResNet-18 to an MLP used mixed-precision training. 

In Table 4, we show a table of learning rates used at each stage of training for our replacements. We also show our task training details in Table 5. 

### **C.1 Handling BatchNorm** 

A difficulty with NoT is handling networks which use batch normalization, a common design choice in convolutional networks. However, in NoT, we find that batch normalization requires additional design considerations to ensure proper architectural transfer. For example, batch-feature statistics may shift for the replaced layers, meaning that batch normalization may need changes. We find that recalibrating batch normalization during representational similarity optimization has adverse effects on downstream performance. 

16 

To mitigate this, we freeze batch normalization calculations in the guide network during replacement. This also makes the replacement more difficult for the target modules. After representational similarity optimization, we recalibrate the batch normalization layers in the resultant target architecture before task training. The recalibration only focuses on tuning the batch normalization layers before doing target training. We find that this separation is useful, changing performance by a significant amount. 

### **C.2 ResNet-50 Replacement** 

Beyond direct layer/block replacements, we generalize NoT across architectures to convert from one architecture to another more generally. To do this, we relax the constraint requiring replaced components of our guide network to functionally fit into the guide network i.e. the replaced target module must accept the correct input and return the correct output. Having this constraint was necessary for Figure 4 to train different hybrid networks as we replace layers in the guide network. 

See Figure 3. ResNet-50 blocks can be replaced with ResNet-18 blocks without incorporation into the full architecture. A full hybrid architecture with ResNet-18 and ResNet-50 blocks is unnecessary in this setting since the main goal is to reconstruct ResNet-18 while optimizing representational similarity with ResNet-50. Our findings shown in Table 1 and Table 3 are exciting because it demonstrates that we can make conversion across architectures general. For example, in Figure 3, ResNet-50 can be replaced with any architecture like GPT-2, and this can be converted to a smaller transformer or a smaller RNN. 

## **D Biased vs Unbiased CKA: GPT-2 Large→GPT-2 Small** 

In our GPT-2 Large _→_ GPT-2 Small setting, we found that using biased CKA as our alignment metric between GPT-2 Small transformer blocks and three GPT-2 Large transformer blocks did not have significant improvement. This is explained by inflated biased CKA values between GPT-2 Large blocks and GPT-2 Small blocks. We found that starting CKA values between randomly initialized GPT-2 Small blocks and trained GPT-2 Large blocks started at 0.98, leading to very small optimization gains from optimizing CKA and very small improvements on downstream performance with Wikitext-103. 

To better understand this trend, we plotted the distribution of values in our Gram matrices as a histogram in Figure 7. These plots correspond with visualizing the Gram matrices for 5 batches of 256 examples. The first two columns correspond to a Gram matrix as described by Equation (2) and the third columns corresponds to the product across the Gram matrices of the two models used by HSIC. We can see that the Gram matrices are heavily skewed with some values appearing to be much higher. These values correspond with the self-similarity in the networks, leading to inflated CKA scores. To mitigate this, we removed computing the HSIC with the diagonal using unbiased CKA [44], which we discussed in Section B.1.1. 

We applied UCKA in other experimental settings but found either degraded or comparable results to using CKA. 

## **E D-MNN Staged Alignment** 

We recreate Figure 5 for our new metric, D-MNN (Section B.2) to analyze loss dynamics. We show results in Figure 8. We find that the quantitative loss for D-MNN is much higher and farther from 0, indicating little saturation. This is likely because D-MNN prioritizes locality over global geometry when comparing representations. We believe this demonstrates the benefit of our method. 

## **F Reversing NoT Architecture Replacement** 

A potential concern is that representational alignment is harmful when the guide network is poorly chosen. In order to test target network sensitivity to a specific guide network, we add two additional experiments. In the first, we replace linear layers in an MLP with convolutional layers from ResNet-18, effectively reversing our ResNet-18 _→_ MLP experiment. In the second, we repeat this with ResNet-18 with ResNet-50, where we replace a ResNet-18 with several ResNet-50 block. Our 

17 



Figure 7: **Biased CKA inflated similarity scores between GPT-2 Small and GPT-2 Large.** When plotting values in the Gram matrices of a random pair of layers from GPT-2 Small and GPT-2 Large, we find that the Gram matrix values are very skewed. This is lead by inflated diagonal scores and skewed Gram matrix comparisons. We fix this using an unbiased HSIC estimator. 



Figure 8: **D-MNN finds similar layer bottlenecks as CKA.** We show the per-stage losses for D-MNN, as with CKA. We find that D-MNN is far from saturating unlike CKA, which had loss values closer to 0. We find that D-MNN is also more consistent across layers, indicating that further optimization can be pushed for better alignment in D-MNN. We believe this shows even better correlation between D-MNN and final task accuracy and optimizing D-MNN further may lead to a task accuracy closer to the guide network. 

18 

goal is to see whether this hurts performance of the resultant ResNet-18 or ResNet-50, specifically by changing geometric aspects of the architecture, leading us to believe that we are more sensitive to guide network architecture. 

We report results in Table 6. We find that when the guide network is ill-suited for the given task, this does not affect the performance of the target network on the same task, given that the target network is well-suited for the downstream task. This demonstrates that NoT is not overly sensitive to guide network choices and a given CKA target won’t derail downstream performance. 

## **G Comparison with Progressive Distillation** 

While in this work, we mainly use representational methods to align our converted target architecture to the guide architecture, another method to perform such alignment is knowledge distillation [20]. We introduce knowledge distillation as part of our progressive replacement schedule as a comparison to NoT, which we refer to as _progressive distillation_ . 

At each replacement stage, we convert a guide network layer to a target layer and perform knowledge distillation from the guide network to the newly converted architecture. We train the converted layers using the distillation. Due to needing to pass activations to the final logit layer, we only test settings where the activation shapes are the same across the converted layers in the guide network. 

We show results in Table 7. We find that progressive distillation performs competitively with NoT with CKA when the guide architecture is trained but performs worse than the target architecture baseline when the guide architecture is untrained. This is intuitive because distillation doesn’t provide access to the internal geometry of the architecture which we exploit with CKA. This further establishes that using representational similarity metrics explains our improvement with untrained architectures. 

One interesting finding we would like to highlight is that we find a significant improvement with NoT in our GPT-2 _→_ RNN setting than over distillation. This implies that NoT overcomes a training problem with RNNs that could not be overcome with distillation. Using the output of a teacher model was not sufficient to prevent stability problems in training an Elman RNN. However, using internal representations of a guide architecture could prevent said problems and achieve stronger results. We believe this has significant implications for RNN training and demonstrates that RNN training stability can be improved by using untrained architectures. 

## **H Automating NoT** 

One major component we aim to address is that NoT seems to rely on a hand-designed schedule where every layer has the learning rate and number of epochs of training tuned for optimal representational similarity. To overcome this limitation, we also discuss further methodology for automating the learning rate and number of epochs of training applied per stage of representational similarity optimization. 

Our automation applies an exponential moving average (EMA) over the representational similarity loss at every stage to measure the average change over a 500 step window. We then use this EMA as a learning rate condition and stopping condition. For our learning rate, we start with a consistent setting for all stages. We reduce the learning rate when our EMA plateaus over 4 epochs [37]. We then stop our optimization when we saturate the EMA of the representational similarity loss i.e. we reach a CKA loss of less than 0.01 or train for 100 epochs. We find that this threshold is sufficient to get a strong result. 

We apply this to our cross-network architecture conversions including ResNet _→_ MLP, DINOv2 _→_ Patch-MLP, and GPT-2 _→_ RNN in Table 8. We convert GPT-2 to an RNN with a starting learning rate of 1e-4 at every stage, allowing the scheduler to tune the learning rate, and using an EMA over 500 steps to measure when to apply the scheduler and when to stop the training. For each stage, we either train until the similarity loss for CKA is less than 0.01 or stop training after 100 epochs. We find that our automatic tuning leads to a slightly stronger result than what was reported for NoT. This reduces the expensive nature of NoT. 

19 



Figure 9: **DINOv2 has simple attention maps** : We visualize attention maps for DINOv2 over a set of ImageNet images to better understand how we are able to remove cross-token communication via NoT. We find attention is fairly sparse in DINOv2, when focusing on image classification. 

## **I Hidden-State Adapters** 

We evaluate two direct alternatives to NoT: hidden-state conversion with adapters and standard logit distillation. For hidden-state conversion, we insert a learned linear adapter that maps target-layer representations to the corresponding guide-layer representations, using either a trained (T) or untrained (U) guide. Due to memory constraints, we did not run the adapter baseline for the ResNet18 _→_ MLP setting. For logit distillation, we train the target with standard teacher-logit supervision from a trained guide. Results are shown in Table 9. Hidden-state adapters are competitive with NoT in the tested settings, which supports the broader motivation of NoT: representational alignment can transfer computations across architecture families. Unlike a fixed adapter baseline, NoT progressively replaces guide modules with target modules, leaving only the target architecture at inference. 

## **J Accuracy-Efficiency Tradeoff** 

We provide inference-time measurements for a representative NoT conversion in Table 10. The main paper already includes settings with concrete accuracy–efficiency tradeoffs, most notably ResNet50 _→_ ResNet-18 and GPT-2 Large _→_ GPT-2 Small, where the target is shallower while improving over the baseline target accuracy. We also measure wall-clock latency for the DINOv2 _→_ PatchMLP conversion. Using an H100 and an RTX-3090, we measure one forward pass over a single image and report the mean and standard deviation over ten runs. The Patch-MLP target is faster on both devices while preserving much of the guide accuracy reported in the main results. 

These measurements complement the accuracy results by showing that NoT-converted target architectures can yield practical inference-time gains. More broadly, NoT opens a space of architecturetransfer experiments in which targets can be selected for deployment constraints and initialized through representational alignment rather than trained from scratch. 

## **K Analyzing DINOv2** 

A surprising result we found was that we could replace attention in DINOv2 with a Patch-MLP. This Patch-MLP has no cross-token communication, with linear layers applying transformations 

20 



Figure 10: **Temperature Variations across D-MNN** : We analyze how D-MNN similarity loss varies across different temperature values from 0.5 to 10.0. We see that close temperature values like 0.5 to 2.0 have similarity loss. As we increase similarity we see worse similarity. 

per-token instead. We investigated why we could convert from attention to Patch-MLPs in DINOv2 without much loss in performance. First, we found that the first layer of DINOv2 is a convolution and the last layer aggregates over tokens for a label prediction, meaning that cross-token prediction is not entirely eliminated. 

In Figure 9, we show attention map visualizations for all layers in DINOv2 for a set of ImageNet images. We see that for most DINOv2 layers, attention is highly sparse. Image tokens only focus on tokens in a nearby neighborhood. Most of the other focus goes to the original token itself. Crosstoken communication is sparse. We believe this makes attention in DINOv2 much easier to replace with a Patch-MLP. 

This matches intuition in prior findings that attention matrices in ViTs are repetitive across layers [59, 50] when analyzing attention patterns when completing tasks like image classification. Intuitively, this makes sense. In image classification, there is a central image and cross-token communication may not be entirely necessary. We are not the first to propose removing cross-token computation in ViTs. Other works such as MetaFormer [56] or RIFormer [51] have proposed methods to replace cross-token mixing in ViTs or MLP-Mixers [47] due to sparse cross-token communication. 

We believe such findings demonstrate the benefits of NoT. We were able to match findings in prior work by directly training a replacement for attention with strong performance. This is indicative that image classification is sparse, requiring a network to focus on a specific token. However, we also believe that such findings may not transfer to other tasks. For example, if we were to focus on semantic segmentation, then we may find that we cannot use NoT for strong performance given the likelihood that semantic segmentation requires cross-token communication. 

## **L D-MNN Analysis** 

We analyze our new similarity metric, D-MNN in Figure 10, starting with analyzing how temperature in Equation (12) affects our final similarity loss for our ResNet-18 _→_ MLP conversion. We find that close temperature values have similar final similarity losses but as we make larger changes in temperature, we see lower D-MNN similarity between our original and converted network. This is intuitive due to our design of D-MNN, where larger temperatures flatten the probability distribution of the target and guide network representations. 

21 

|Model|Stage|Trained Learning Rate<br>|Untrained Learning Rate<br>|D-MNN Learning Rate<br>|Number of Epochs|
|---|---|---|---|---|---|
||1<br>|2_×_10<sup>_−_5</sup><br>  <sup>_−_5</sup>|2_×_10<sup>_−_5</sup><br>  <sup>_−_5</sup>|1_×_10<sup>_−_5</sup><br>  <sup>_−_5</sup>|10<br>|
||2|2_×_10<br>|2_×_10<br>|1_×_10<br>|65|
||3|2_×_10<sup>_−_5</sup>|2_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_6</sup>|45|
||4|1_._5_×_10<sup>_−_5</sup>|1_._5_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_6</sup>|45|
||5|1_._5_×_10<sup>_−_5</sup>|1_._5_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_6</sup>|45|
||6|1_×_10<sup>_−_5</sup><br>|1_×_10<sup>_−_5</sup><br>|7_._5_×_10<sup>_−_6</sup><br>|65|
||7<br>8|1_×_10<sup>_−_5</sup><br>1_×_10<sup>_−_5</sup><br>|1_×_10<sup>_−_5</sup><br>1_×_10<sup>_−_5</sup><br>|7_._5_×_10<sup>_−_6</sup><br>5_×_10<sup>_−_6</sup><br>|45<br>45|
||9|1_×_10<sup>_−_5</sup>|1_×_10<sup>_−_5</sup>|5_×_10<sup>_−_6</sup>|50|
|ResNet-18_→_MLP|10|7_._5_×_10<sup>_−_6</sup><br>|7_._5_×_10<sup>_−_6</sup><br>|5_×_10<sup>_−_6</sup><br>|50|
||11<br>12|7_._5_×_10<sup>_−_6</sup><br>75 10<sup>_−_6</sup>|7_._5_×_10<sup>_−_6</sup><br>75 10<sup>_−_6</sup>|5_×_10<sup>_−_6</sup><br>5 10<sup>_−_6</sup>|50<br>50|
||13|_. ×_ <br>7_._5_×_10<sup>_−_6</sup>|_. ×_ <br>7_._5_×_10<sup>_−_6</sup>|_×_ <br>5_×_10<sup>_−_6</sup>|65|
||14|7_._5_×_10<sup>_−_6</sup><br>|7_._5_×_10<sup>_−_6</sup><br>|1_×_10<sup>_−_6</sup><br>|50|
||15|5_×_10<sup>_−_6</sup>|5_×_10<sup>_−_6</sup>|1_×_10<sup>_−_6</sup>|50|
||16<br>|5_×_10<sup>_−_6</sup><br>|5_×_10<sup>_−_6</sup><br>|1_×_10<sup>_−_6</sup><br>|50<br>|
||17|2_._5_×_10<sup>_−_6</sup>|2_._5_×_10<sup>_−_6</sup>|1_×_10<sup>_−_6</sup>|75|
||18<br>|2_._5_×_10<sup>_−_6</sup><br> <sup>6</sup>|2_._5_×_10<sup>_−_6</sup><br> <sup>6</sup>|1_×_10<sup>_−_6</sup><br> <sup>6</sup>|75<br>|
||19|1_×_10<sup>_−_</sup>|1_×_10<sup>_−_</sup>|1_×_10<sup>_−_</sup>|75|
||20|1_×_10<sup>_−_6</sup>|1_×_10<sup>_−_6</sup>|1_×_10<sup>_−_6</sup>|100|
||1|1_×_10<sup>_−_4</sup><br>|1_×_10<sup>_−_4</sup><br>|1_×_10<sup>_−_4</sup><br>|10|
||2|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|35|
||3<br>4|1_×_10<sup>_−_4</sup><br>1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup><br>1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup><br>7_._5_×_10<sup>_−_5</sup>|35<br>35|
||5<br>|1_×_10<sup>_−_4</sup><br>|1_×_10<sup>_−_4</sup><br>|7_._5_×_10<sup>_−_5</sup><br>|50<br>|
|DINOv2_→_Patch-MLP|6|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|7_._5_×_10<sup>_−_5</sup>|50|
||7|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|5_×_10<sup>_−_5</sup>|50|
||8|<br>1_×_10<sup>_−_4</sup>|<br>1_×_10<sup>_−_4</sup>|<br>5_×_10<sup>_−_5</sup>|50|
||9<br>10|7_._5_×_10<sup>_−_5</sup><br>7_._5_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_5</sup><br>7_._5_×_10<sup>_−_5</sup>|5_×_10<sup>_−_5</sup><br>5_×_10<sup>_−_5</sup>|60<br>75|
||11|75_×_10<sup>_−_5</sup>|75_×_10<sup>_−_5</sup>|1_×_10<sup>_−_5</sup>|75|
||12|_. _ <br>7_._5_×_10<sup>_−_5</sup>|_. _ <br>7_._5_×_10<sup>_−_5</sup>|<br>1_×_10<sup>_−_5</sup>|100|
||1|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|10|
||2<br>3|1_×_10<sup>_−_4</sup><br>1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup><br>1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup><br>1_×_10<sup>_−_4</sup>|35<br>35|
||4|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|50|
||5|<br>1_×_10<sup>_−_4</sup>|<br>1_×_10<sup>_−_4</sup>|<br>1_×_10<sup>_−_4</sup>|50|
|GPT-2_→_RNN|6<br>|1_×_10<sup>_−_4</sup><br>|1_×_10<sup>_−_4</sup><br>|1_×_10<sup>_−_4</sup><br>|50<br>|
||7|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|50|
||8<br>|1_×_10<sup>_−_4</sup><br> <sup>4</sup>|1_×_10<sup>_−_4</sup><br> <sup>4</sup>|1_×_10<sup>_−_4</sup><br> <sup>4</sup>|50<br>|
||9|1_×_10<sup>_−_</sup>|1_×_10<sup>_−_</sup>|1_×_10<sup>_−_</sup>|50|
||10<br>|1_×_10<sup>_−_4</sup><br> <sup>_−_4</sup>|1_×_10<sup>_−_4</sup><br> <sup>_−_4</sup>|1_×_10<sup>_−_4</sup><br> <sup>_−_4</sup>|50<br>|
||11|1_×_10<br>|1_×_10<br>|1_×_10<br>|50|
||12|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|1_×_10<sup>_−_4</sup>|50|
||1<br>|1_×_10<sup>_−_3</sup><br>|1_×_10<sup>_−_3</sup><br>|1_×_10<sup>_−_3</sup><br>|5<br>|
||2|1_×_10<sup>_−_3</sup>|1_×_10<sup>_−_3</sup>|1_×_10<sup>_−_3</sup>|15|
||3<br>|1_×_10<sup>_−_3</sup><br> <sup>3</sup>|1_×_10<sup>_−_3</sup><br> <sup>3</sup>|1_×_10<sup>_−_3</sup><br> <sup>3</sup>|25<br>|
|ResNet-50_→_ResNet-18|4<br>5|1_×_10<sup>_−_</sup><br>1_×_10<sup>_−_3</sup>|1_×_10<sup>_−_</sup><br>1_×_10<sup>_−_3</sup>|1_×_10<sup>_−_</sup><br>1_×_10<sup>_−_3</sup>|35<br>35|
||6|<br>1_×_10<sup>_−_3</sup>|<br>1_×_10<sup>_−_3</sup>|<br>1_×_10<sup>_−_3</sup>|35|
||7|1_×_10<sup>_−_3</sup>|1_×_10<sup>_−_3</sup>|1_×_10<sup>_−_3</sup>|75|
||8|<br>1_×_10<sup>_−_3</sup>|<br>1_×_10<sup>_−_3</sup>|<br>1_×_10<sup>_−_3</sup>|100|
||1|7_._5_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_5</sup>|1_×_10<sup>_−_5</sup>|15|
||2<br>|7_._5_×_10<sup>_−_5</sup><br>|7_._5_×_10<sup>_−_5</sup><br>|1_×_10<sup>_−_5</sup><br>|15<br>|
||3<br>4|7_._5_×_10<sup>_−_5</sup><br>75_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_5</sup><br>75_×_10<sup>_−_5</sup>|1_×_10<sup>_−_5</sup><br>1_×_10<sup>_−_5</sup>|15<br>15|
||5|_. _ <br>7_._5_×_10<sup>_−_5</sup>|_. _ <br>7_._5_×_10<sup>_−_5</sup>|<br>1_×_10<sup>_−_5</sup>|15|
|GPT-2 Large_→_GPT-2 Small|6<br>|7_._5_×_10<sup>_−_5</sup><br> <sup>_−_5</sup>|7_._5_×_10<sup>_−_5</sup><br> <sup>_−_5</sup>|1_×_10<sup>_−_5</sup><br> <sup>_−_5</sup>|15<br>|
||7<br>8|7_._5_×_10<br>75_×_10<sup>_−_5</sup>|7_._5_×_10<br>75_×_10<sup>_−_5</sup>|1_×_10<br>1_×_10<sup>_−_5</sup>|15<br>15|
||9|_. _ <br>7_._5_×_10<sup>_−_5</sup>|_. _ <br>7_._5_×_10<sup>_−_5</sup>|<br>1_×_10<sup>_−_5</sup>|15|
||10<br>|7_._5_×_10<sup>_−_5</sup><br>  <sup>_−_5</sup>|7_._5_×_10<sup>_−_5</sup><br>  <sup>_−_5</sup>|1_×_10<sup>_−_5</sup><br>  <sup>_−_5</sup>|15<br>|
||11|7_._5_×_10|7_._5_×_10|1_×_10|15|
||12|7_._5_×_10<sup>_−_5</sup>|7_._5_×_10<sup>_−_5</sup>|1_×_10<sup>_−_5</sup>|15|



Table 4: **Learning rates and epochs of training across NoT representational similarity optimization** : We report learning rates and number of epochs of training used for training our model replacements for NoT representational similarity matching. We find that different stages can have significantly different learning rate requirements. 

22 

|Model|LearningRate|Epochs|Warm-up|Scheduler|Notes|
|---|---|---|---|---|---|
|ResNet-18_→_MLP|5_×_10<sup>_−_4</sup><br>|100|10|Linear+Cosine|Gradient Clipping to 1.0|
|DINOv2_→_Patch-MLP|1_×_10<sup>_−_4</sup><br>|100|5|Linear+Cosine|N/A|
|ResNet-50_→_ResNet-18|1_×_10<sup>_−_3</sup><br>|100|0|None|N/A|
|GPT-2_→_RNN|1_×_10<sup>_−_4</sup>|100|5|Linear+Cosine|Gradient Clipping to 1.0|



Table 5: **Learning rates, epochs, and scheduler settings for NoT task training.** We report learning rates, number of epochs of training, number of warmup epochs, and scheduler details for our settings along with miscellaneous details like using gradient clipping. 

|Original (Guide)_→_Target<br>S|imilarity Metric|Guide|NoT|Baseline|
|---|---|---|---|---|
|||**ImageN**|**et Top-1**|**Accuracy**(_↑_)|
|MLP (Untrained)_→_ResNet-18|CKA|0.0911|68.06|68.90|
|MLP (Trained)_→_ResNet-18|CKA|32.18|67.54|68.90|
|RNN (Untrained)_→_ResNet-18|CKA|0.1134|67.22|68.90|
|ResNet-18_→_ResNet-50|CKA|69.66|76.54|76.12|



Table 6: **Network of Theseus is robust to reverse replacement** . We can reverse replacement in NoT by converting from an MLP to ResNet-18, converting from an RNN designed for image classification to ResNet18, or converting from ResNet-18 to ResNet-50. We find that this has little effect on results, indicating that NoT is robust. We emphasize the impact of this finding: we do not find impact on network performance when the original guide network is poorly designed. 

|Setting|Guide|NoT Target|Distillation Target|Original|
|---|---|---|---|---|
|ResNet-18_→_MLP|69.16|62.55|59.13|40.01|
|Untrained ResNet-18_→_MLP|0.10|60.28|31.11|40.01|
|GPT-2_→_RNN (_↓_)|37.50|50.58|75.49|119.44|
|Untrained GPT-2_→_RNN (_↓_)|51948.4|58.26|135.55|119.44|



Table 7: **Progressive distillation** : We include a comparison to knowledge distillation as a method for aligning our converted architectures to our original architectures. We progressively convert and distill ResNet-18 into our MLP and GPT-2 into our RNN. We only apply this method for conversion where the guide and target have the same layer shapes to allow propagation to the final logits. We find competitive results with NoT when the guide is trained and much worse results when the guide is untrained. This emphasizes that NoT can exploit untrained networks. 

||Original|NoT (Trained-EMA)|NoT (Trained-Original)|
|---|---|---|---|
|ResNet-18_→_MLP|69.66|60.96|62.12|
|DINOv2_→_Patch-MLP|81.03|71.45|72.56|
|GPT-2_→_RNN|37.50|48.60|50.58|



Table 8: **Automating NoT with EMA and new learning rate schedulers** : We automate NoT by tuning the learning rate and stopping criterion with an EMA-based scheduler. 

|Task|NoT (T/U)|Adapter (T/U)|Logit-T|
|---|---|---|---|
|ResNet_→_MLP (IN-1K)|_×_/_×_|_×_/_×_|46.11|
|DINOv2_→_Patch-MLP (IN-1K)|71.45 / 72.56|69.11 / 67.91|69.47|
|GPT-2_→_RNN (WT)|48.60 / 50.58|45.18 / 44.45|58.19|



Table 9: **Hidden-state adapters and logit distillation.** We compare NoT with a linear hidden-state adapter and standard logit distillation from a trained guide. T/U denotes trained/untrained guide results. IN-1K reports ImageNet Top-1 accuracy (higher is better), and WT reports Wikitext perplexity (lower is better). 

|Setting|Guide Time (H100)|Target Time (H100)|Guide Time (RTX-3090)|Target Time (RTX-3090)|
|---|---|---|---|---|
|DINOv2_→_Patch-MLP|0.69 ms/image (0.05)|0.61 ms/image (0.03)|1.03 ms/image (0.055)|0.87 ms/image (0.031)|



Table 10: **Inference latency for DINOv2** _→_ **Patch-MLP.** We report mean wall-clock latency for one forward pass, with standard deviation in parentheses, over ten runs on each GPU. 

23
