[Original](https://arxiv.org/pdf/2611.26835v2)

# **Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers in Language Models** 

**Amit Dhurandhar Vijil Chenthamarakshan Karthikeyan Natesan Ramamurthy** IBM Research IBM Research IBM Research `adhuran@us.ibm.com ecvijil@us.ibm.com knatesa@us.ibm.com` **Dennis Wei Rahul Nair** IBM Research IBM Research `dwei@us.ibm.com rahul.nair@ie.ibm.com` 

## **Abstract** 

Recent work has shown that continued fraction inspired neural architectures (CoFrGeNets) can be highly parameter efficient yet performant for language modeling. In this work, we revisit continued fraction-based channel mixing with the goal of improving its performance and simplifying integration into standard pre-training protocols for language models. We achieve this by two simple yet critical contributions: i) we propose a novel non-expanding gated continued fraction inspired architectural component to replace feedforward layers in established language model architectures that may use vanilla multilayer perceptrons or gated linear units or (vanilla/gated) experts in mixture-of-experts (MoE) type architectures. ii) We propose a way to re-implement divisions – the non-linearity in these architectures – in terms of logarithms and exponentials. By experimenting on different language modeling architectures such as GPT-2, Llama-3, Mamba-2 and (nano) Llama-MoE we find that our proposed architecture performs similarly or significantly better than the continued fraction architecture proposed in prior work along with having higher throughput. In addition, our re-implementation of divisions makes training of deeper CoFrGeNets stable without the need for incremental training which was proposed in prior work as a means to stabilize training, but added notable complexity to existing large language model training implementations. Code is available at `https://github.com/IBM/CoFrNets` . 

## **1 Introduction** 

Large Language Models (LLMs) have taken the world by storm [38, 19] revolutionizing how tasks such as web search, writing, coding, planning and even research are being done. A few neural architectures seem to be lying at the core of these advancements. Transformers [46] are arguably the most leveraged architecture appearing in many popular models such as in Generative Pre-trained Transformers (GPTs) [37], Llama [18] and even in the mixture-of-experts type of architectures [9] which are in vogue currently. State space architectures such as Mamba [19] have gained popularity given that they are more efficient than Transformers especially over long sequences. Diffusion models [40] which leverage Transformers are also gaining traction given their ability to generate sequences in parallel as opposed to auto-regressively. A major and the most parameter heavy component of these architectures is the feedforward network (FFN) which consists of a 2-layer perceptron with the hidden state being expanded by a factor of two or more over the input or embedding dimension. Large number of parameters implies slow and expensive training and inference with a large carbon 

Preprint. 

footprint. Hence, having alternatives that are parameter efficient yet performant is a highly sought after goal [43]. 

Recently, a new architecture inspired by the mathematical concept of continued fractions CoFrGeNets [14] was proposed for language generation. The main contribution was proposing readily pluggable components for attention and FFNs in transformers that are parameter efficient. Replacing FFNs in dense Transformer models such as GPT2 and Llama led to models that were roughly<sup><u>2</u></sup> 3<sup>the size, while</sup> replacing both attention and FFNs led to roughly<sup><u>1</u></sup> 2<sup>the size with some degradation in performance.A</sup> <u>1</u> continued fraction can be written as _a_ 0 + _a_ 1+ _a_ 2+1 _···_ (ladder like structure) where, _ak_ s are complex numbers. In the recent CoFrGeNets and the original CoFrNets [36], which was introduced for supervised settings, the _ak_ s were replaced by linear functions of the input _x ∈_ R<sup>_p_</sup> by taking the inner product of _x_ with weight vector _wk ∈_ R<sup>_p_</sup> in each layer _k_ .<sup>1</sup> The reciprocal of the function thus far is applied as a nonlinearity in each layer leading to the following kind of form for a single ladder: 



<!-- Start of picture text -->
1<br>w 0 T x  + w 1 T x  + w 2 T x 1 + ··· (1)<br><!-- End of picture text -->

The _wk_ s are parameters that can be learned. Here, the input _x_ gets multiplied by the parameter vector in each layer with the non-linearity being a reciprocal. This simplistic architecture has nice properties including universal approximability when enough ladders are ensembled together [36]. 

In this work, inspired by CoFrGeNets and motivated by the need to have parameter efficient yet performant alternatives to FFNs which contributes the most to model size, we propose a novel nonexpanding, gated continued fraction inspired architectural component to replace FFNs. The resulting module can be used as a drop-in replacement for FFNs in standard MLP, GLU, and MoE settings, enabling direct integration into architectures such as GPT-2, Llama-style models, and state-space models. This new variant can have slightly more number of parameters than the component proposed in [14], due to the inclusion of the non-expanding gating, but having similar or significantly better performance across models. Additionally, our variant also has higher throughput, a consequence of improved arithmetic intensity. 

One challenge with training continued fraction architectures is that deep ladders can result in slow training and inference as well as training instabilities due to reciprocal calculations. To address the former, in [14] a ladder was cast in terms of _continuants_ –a mathematically equivalent formulation (see Section 3)– which reduced the number of divisions from _d_ to 1 for a _d_ depth ladder. However, training instabilities persisted for deep ladders (i.e. _d >_ 1) for which the authors introduced an incremental training protocol whereby training starts at a single depth and incrementally larger depths are trained following a dyadic schedule. This however, added non-trivial complexity to standard pre-training recipes for LLMs. To allow for a drop-in replacement that would require no change to standard pre-training recipes, in this work, we propose a simple reformulation that entirely avoids these stability issues. The reformulation involves transforming the division-based nonlinearities using logarithmic and exponential transformations. By avoiding explicit division, we improve gradient flow leading to improved stability. 

As such, our contributions in this work are threefold: 

- We propose a novel non-expanding gated continued fraction architecture to replace (gated and vanilla) feedforward layers in LLMs (see Figure 1), which offers performance and throughput improvements over previously proposed continued fraction architectures [14]. 

- We propose a simple reformulation of the division operation, which accounts for the nonlinearity in CoFrNets, in terms for logarithms and exponentials to make training stable for deeper ladders. This facilitates drop-in replacement with a broad class of language models without the need to modify pre-training strategies. 

- We replace experts in MoE architectures as well as gated FFNs in Mamba-2 with our novel continued fraction architectural component further distinguishing it from prior work. We showcase the broad efficacy of our architectural component by reporting promising results on diverse LLM architectures such as GPT-2, Llama-3, Mamba-2 and Llama-MoE. Notably, the parameter savings for dense models are close to 33% which is already considerable, but for MoEs it reaches even higher to about 50%. 

> 1Constant term is subsumed in _x_ . 

2 



<!-- Start of picture text -->
LLM<br>Feedforward<br>Architectures<br>Vanilla<br>Feedforward<br>e.g. GPT-2<br>Replace<br>Gated Linear Unit<br>e.g. Llama, Mamba<br>Expert Modules<br>e.g. Llama MoE,  swish<br>Deepseek, Mixtral<br><!-- End of picture text -->

Figure 1: Above we see our continued fraction inspired architecture that can replace feedforward layers in dense as well as MoE architectures. Our architecture performs a _non-expansive_ gating of the input that then passes through an (ensemble of) continued fraction ladders. The fact that we do not expand the hidden representation and each layer of our ladders requires only a linear number of parameters we obtain significant parameter savings over typical (gated and vanilla) feedforward layers leading to dense models that are _≈_<sup><u>2</u></sup> 3<sup>the size and MoEs that are</sup><sup>_≈_</sup> 2<sup><u>1</u>the size.In our implementations</sup> we create a different class for CoFrGeNet that has the same api as the FFN class, that is, same parameters are passed and the same size output tensor (equal to embedding size) is returned. The depth and width parameters for CoFrGeNet could be additionally passed or just set in the CoFrGeNet class itself. Hence, no changes are made to the residual stream or other aspects of the original architecture. The input _x_ 1 _, ..., xp_ in the figure is thus simply the output of the attention or SSM layer where the residual stream is added and the representation normalized in the particular block. In other words, nothing else in the model architectures changes and the input and output tensors are both size embedding dimension. 

Overall, our contributions retain the lower parameter count and compactness of continued-fraction architectures, while simplifying (stable) training and improving performance in many cases with also improved throughput. 

## **2 Related Work** 

Modern large language models are predominantly built on the transformer backbone [46], in which each block alternates a self-attention sublayer with a position-wise feedforward network (FFN). The FFN is typically implemented as a multilayer perceptron with a pointwise nonlinearity, typically ReLU [34], GELU [21] or Swish/SiLU [39]. Recently, the gated linear unit family [13] was shown to outperform vanilla MLPs at matched parameter budgets [41] in several settings, motivating the adoption of SwiGLU in the Llama family of models [44, 45, 18]. A parallel line of work is mixture-ofexpert (MoE) models, where each token is routed to a small set of experts that themselves are MLPs or gated MLPs [42, 26, 15, 23, 9, 51]. Beyond attention-based models, state-space architectures such as Mamba [19] and Mamba-2 [11] replace quadratic attention with selective recurrences but still rely on MLP- or GLU-style channel mixers. Across all of these designs, the FFN sublayer dominates the parameter count, making it a natural target for architectural redesign. 

Because of this reason, few works have explored alternatives to dense MLPs. Kolmogorov–Arnold Networks (KANs) [28] replace fixed activations with learnable univariate functions and have shown promise on small-scale scientific tasks in terms of performance and interpretability, although their 

3 

scalability and training cost remain open questions. Many times KANs are 10x slower to train than MLPs of the same size. Structured-matrix approaches such as Monarch [10] factorize dense weights into block-diagonal components to reduce FLOPs and memory, and are not really a novel architecture but a strategy than can be applied across architectures. Polynomial networks [7] introduce multiplicative interactions between linear projections and have been shown effective in vision tasks. These alternatives however, have not been shown to match the empirical performance, scalability and stability of MLPs across varied large language model architectures. 

The closest work to ours is the recent work CoFrGeNets [14], which proposed continued fraction architectures for attention and FFNs in dense Transformers. The FFN replacements produced models that were<sup><u>2</u></sup> 3<sup>the size and with higher throughput.These replacements were however, not incorporated</sup> into other models such as Mamba and MoEs. In this work, we incorporate our component into these architectures as well and show that it should be the preferred alternative as we obtain similar level of parameter savings but much better performance in many cases and even higher throughput. 

## **3 Background and Methods** 

We first introduce some notation. We denote the input or embedding dimension by _p_ , the number of ladders in an ensemble by _L_ , the sequence length by _l_ and the depth of a ladder by _d_ . 

Next, we describe what a continued fraction is. The generalized form for a continued fraction is _<u>b</u>_ <u>1</u> _a_ 0 + _a_ 1+ _a_ 2+ _b_ <u>2</u> _···_ , where _ak_ s and _bk_ s can be complex numbers. If none of the _ak_ or _bk_ are zero _∀k ∈_ N, then using equivalence transformations [24], one can create simpler equivalent forms where either the _bk_ = 1 or the _ak_ = 1 _∀k ∈_ N, with _a_ 0 = 0 in the latter form. A more concise way to write these two forms is as follows: i) _a_ 0 + _a_ 1+ _a_ <u>12+1</u> _··· ≡ a_ 0 + _a_ 11+ _a_ 2+1 _···_<sup>and ii)</sup> 1+ _<u>b</u>_ 1+1 _b_ <u>2</u> _··· ≡_ 1+<sup>_<u>b</u>_</sup><sup><u>1</u></sup> 1+ _<u>b</u>_ <u>2</u> _···_<sup>.Form i) is</sup> known as the _canonical form_ . One of the nice properties of continued fractions is that they are the best possible rational approximation to real numbers [24, 33]. 

In this work, we consider continued fractions in canonical form, with partial numerators _bk_ = 1 for _k_ = 1 _, . . . , d_ and depth _d_ . We thus view continued fractions as functions _f_ of the partial denominators, where we separate _a_ 0 from the others and use _a_ := ( _a_ 1 _, . . . , ad_ ) as a shorthand. Hence, 



<!-- Start of picture text -->
1 1 1 1<br>f ( a 0 , a ) =  a 0 + =  a 0 + f ˜ ( a ) , (2)<br>a 1+ a 2+ · · · ad− 1+ ad<br><!-- End of picture text -->

where we also define _f_<sup>˜</sup> ( _a_ ) as the “fractional part” of _f_ ( _a_ 0 _, a_ ). Another way of representing a continued fraction is in terms of _continuants_ , which we describe next. The continued fraction in (2) can be expressed as the following ratio of polynomials _Kd_ +1 and _Kd_ , 



<!-- Start of picture text -->
f ( a 0 , a ) = Kd +1( a 0 , . . . , ad ) (3)<br>Kd ( a 1 , . . . , ad ) .<br><!-- End of picture text -->

Polynomials _Kd_ , _Kd_ +1 are part of a sequence of polynomials _Kk_ , _k_ = 0 _,_ 1 _, . . ._ , known as _continuants_ . They satisfy the recursion 



<!-- Start of picture text -->
K 0 = 1 , K 1( ad ) =  ad, (4)<br><!-- End of picture text -->



<!-- Start of picture text -->
Kk ( ad−k +1 , . . . , ad ) =  ad−k +1 Kk− 1( ad−k +2 , . . . , ad )<br>+  Kk− 2( ad−k +3 , . . . , ad ) . (5)<br><!-- End of picture text -->

Using (5), (3) can also be written as _f_ ( _a_ 0 _, a_ ) = _a_ 0 +<sup>_K_</sup> _K_<sup>_d−_</sup> _d_ (<sup>1</sup> _a_<sup><u>(</u></sup> 1<sup>_a_</sup> _,...,a_<sup>2</sup><sup>_<u>,...,</u>_</sup> _d_<sup>_a_</sup> )<sup>_d_</sup><sup><u>)</u></sup> and hence, 



<!-- Start of picture text -->
f ˜( a ) = Kd− 1( a 2 , . . . , ad ) (6)<br>Kd ( a 1 , . . . , ad ) .<br><!-- End of picture text -->

This formalism as shown in previous work [14] significantly enhances training and inference speed over standard layerwise forward and backward passes done in [36], since the number of divisions for a depth _d_ ladder reduces from _d_ to 1 and divisions are significantly more expensive than multiplications or additions on modern hardware. Nonetheless, it still causes some training instability especially for deep ladders (even _d ≥_ 2). This resulted in the proposal for incremental training requiring non-trivial 

4 

modifications to language model pre-training procedures. Below we propose a simple alternative that stabilizes training and absolves the need for these training modifications. 

We design neural networks inspired by continued fractions by letting the partial denominators _ak_ be affine functions of an input _x_ , _ak_ = _wkx_ , where _wk_ is a row vector and a 1 is prepended to the elements of _x_ so that the corresponding coefficient _wk_ 0 is the intercept or _bias_ term. We will often refer to a continued fraction with _ak_ = _wkx_ as a (CoFrNet) _ladder_ , and we will also construct ensembles of such ladders. 

### **3.1 Continued Fraction Architecture for FFNs** 

In Figure 1 we observe our continued fraction architecture for FFNs. We pass the _p_ -variate input to two linear layers where the output of one of them (bottom right portion in the figure) is gated by a Swish non-linearity. Then the outputs of the two layers are element-wise multiplied producing a (potentially) sparse representation ( _z_ 1 _, ..., zp_ ). This representation is then input to _L_ continued fraction ladders that produce an _L_ -variate output. Note that one could have an arbitrary number of ladders in the ensemble and one projects to _p_ dimensions using the linear layer. The input to the ladders is a gated non-expanded (i.e. the expansion factor _α_ = 1) representation. The purpose of expansion and sparsification is typically understood to unpack information in a representation [12]. CoFrNets being a compact yet expressive function class are able to extract information with just partial unpacking, where they benefit from sparsification but do not necessarily need the expansion. Not performing expansion produces significant parameter savings as seen in the experiments. In particular, the number of parameters is _Lp_ ( _d_ + 1) + 2 _p_<sup>2</sup> as opposed to the typical 2 _αp_<sup>2</sup> for vanilla FFNs and 3 _αp_<sup>2</sup> for gated FFNs, where _α ≥_ 2. 

The continued fraction architecture suggested in [14] and depicted in Figure 3 in the appendix consists of two continued fraction ladder ensembles, which directly ingest the input. The output of the ladders is element-wise multiplied for better representation power. Thus no gating of the input was performed and two rather than one ensemble of continued fraction ladders was leveraged. The number of parameters for this variant was 2 _Lp_ ( _d_ + 1). 

Although our new architecture has a quadratic dependence on _p_ , the non-expansion of the intermediate (hidden) FFN layer leads to significant parameter savings in practice as seen for the different models in the experiments. Additionally, as seen in these experiments the number of parameters is only slightly more or similar to the previous continued fraction architecture. More interestingly, even though our architecture may sometimes have more parameters than the previous one, since we have only one ensemble rather than two the _arithmetic intensity is higher_ for our model as the input does not have to be read twice and processed separately by two ensembles. The gating is implemented so that the input is projected by a linear map to a representation twice its size and then Swish is applied to the latter half of this representation followed by elementwise multiplication with the prior half needing the input to be read just once. This leads to higher throughput as seen in the experiments, thus mitigating the adverse effects of (the slightly) increased parameter count. 

### **3.2 Replacing Divisions** 

The continuant formulation described in the previous section does reduce the number of divisions significantly as a _d_ -depth ladder which would normally require _d_ divisions now requires only one. Nonetheless, the number of divisions scale with the size of the ensemble requiring _L_ -divisions for _L_ ladders. More importantly though even a single division can cause poles or abrupt discontinuities that can hurt gradient based optimization. This was observed in [14] and hence for higher depths incremental training was introduced where one would freeze deeper layers and start training them only after the shallower layers were trained reasonably well for the training to be stable. 

We propose here a pytorch favorable replacement for the division operation which is performed in CoFrGeNets. In particular, the non-linearity in CoFrGeNets is division which is the ratio of two continuants<sup>_Kd−_1(</sup><sup>_w_2</sup><sup>_x,...,wdx_</sup><sup><u>)</u></sup> for a _d_ depth ladder. To avoid poles the denominator was capped from _Kd_ ( _w_ 1 _x,...,wdx_ ) below to a small _ϵ >_ 0 producing the following non-linearity: 



<!-- Start of picture text -->
Kd− 1( w 2 x, . . . , wdx )<br>sgn ( Kd ( w 1 x, . . . , wdx )) (7)<br>max( |Kd ( w 1 x, . . . , wdx ) |, ϵ )<br><!-- End of picture text -->

5 

where _|.|_ denotes absolute value and sgn( _._ ) the sign function which returns a value of +1 or _−_ 1. We rewrite (7) as follows: 



<!-- Start of picture text -->
sgn( Kd− 1( w 2 x, . . . , wdx )) sgn ( Kd ( w 1 x, . . . , wdx ))  ·<br>exp(log( |Kd− 1( w 2 x, . . . , wdx ) | )  − log(max( |Kd ( w 1 x, . . . , wdx ) |, ϵ )) (8)<br><!-- End of picture text -->

This simple re-implementation absolves the need for incremental training. The logarithms and exponential smoothen out the division operation as logarithms compress the dynamic range of values, which reduces the skew in gradients and helps the optimizer move more smoothly towards a minima. This is confirmed in our experiments where CoFrGeNet-FNG is effectively optimized by optimizers such as AdamW for larger ( _>_ 1) depth _d_ and width _L_ of the continued fraction ensemble. 

## **4 Experiments** 

### **4.1 Setup** 

**Pre-Training Datasets and Models:** We pre-train GPT2-xl and its variants on OpenWebText (OWT) [17] and the GneissWeb 35B (GW) [16] datasets. The remaining architectures, that is, Llama3, Mamba-2 and Llama-MoE (4 experts, 1 activated) are pre-trained on the 2T data mix used to train Docling [2] models. This data mix contains web (DCLM2, DCLM3Plus [27]), multilingual (FineWeb-2-edu [29]), code (Starcoder, stack-edu [1]), math (Finemath [1], Infiwebmath [20], opcfineweb-math-corpus [22]) and synthetic data (Cosmopedia [3]), which are heavily used to train models for diverse document understanding. The mixture proportions for the different datasets are as follows: `dclm3plus` _→_ 0.5, `dclm2` _→_ 0.24, `cosmopedia_v2` _→_ 0.06, `fineweb_math_corpus` _→_ 0.01, `finemath-4plus` _→_ 0.015, `infiwebmath-4plus` _→_ 0.01, `finemath-3plus` _→_ 0.015, `infiwebmath-3plus` _→_ 0.005, `starcoder` _→_ 0.01, `stack-edu` _→_ 0.17 and `fineweb-2-edu` _→_ 0.01. 

**Baselines:** We compare our non-expansive gated architecture CoFrGeNet-FNG with i) the original models with the existing FFNs, ii) CoFrGeNet-F which corresponds to replacing FFNs with the architecture proposed in [14] and depicted in Figure 3 and iii) the original models where nonexpansive gating (NG) is applied for the up projection in the FFNs, but where the down projection is a typical (although non-expanded) linear layer (no CoFrNet) seen in the original models. This baseline checks the value of having our continued fraction architecture in the down projection. 

**Evaluations:** For GPT2-xl and its variants we report perplexity on Penn Tree Bank (PTB) [30], Wikitext2 [31], Wikitext103 [31], Lambada [35], AgNews [50] and One Billion Words (LM1B) [5] datasets. We use a stride of 512 for wikitext2, wikitext103 as recommended in these works. For all the other datasets, we use a stride of 256. We then fine tune our models on GLUE [47] (classification) tasks and compare accuracies as done in previous works [40, 14]. We average results over five runs. The other models and their variants we evaluate on openbookqa [32], piqa [4], arc-easy [8], winogrande [25], hellaswag [49], lambada open AI [37], boolq [6] and sciq [48] which cover open domain Q&A, reasoning and text understanding tasks. For all the models we also report throughput, train time and floating point operations (FLOPS). For the Llama model we also report NF4 post training quantization (PTQ) results using bitsandbytes ( `https://huggingface.co/docs/bitsandbytes/en/index` ). 

We also compare the effect of our division replacement with the previous implementation that performs divisions with and without incremental training. This experiment we report on GPT2-xl as the results are representative for other models which for all the reported experiments leveraged our division re-implementation from section 3.2. We employ a dyadic training schedule for incremental training as recommended in [14]. 

**Parameter Settings:** We use the recommended settings for pre-training GPT2-xl in `[https://](https://github.com/karpathy/nanoGPT) [github.com/karpathy/nanoGPT](https://github.com/karpathy/nanoGPT) where, the learning rate is 6 _×_ 10<sup>_−_4</sup> , weight decay is 0 _._ 1, there is no dropout and the maximum iterations is 600 _K_ . 

For fine tuning the GPT2-xl model the learning rate is 0 _._ 25 _×_ 10<sup>_−_4</sup> , batch size is 64 and there is no dropout. This is the same for all the baselines. For our models the learning rate was 0 _._ 125 _×_ 10<sup>_−_4</sup> with other parameters being the same. These learning rates produced the best results for the respective models. 

6 

We pre-train the other models for about 2M iterations. The initial learning rate is 3 _×_ 10<sup>_−_4</sup> and follows an annealing schedule with no dropout. 

Table 1: Below we see architectural details such as number of parameters, number of layers, embedding dimension ( _p_ ) and expansion factor ( _α_ ) of the different (original) models. 

For the continued fraction architectures we set _ϵ_ = 0 _._ 1. We experiment with _d_ equal to 1 _,_ 2 _,_ 5 _,_ 8 with the widths (i.e. number of ladders in each ensemble) taking the same values as well when replacing FFNs. 

All experiments were performed with a batch size of 16 using the AdamW optimizer ( _β_ 1 = 0 _._ 9 _, β_ 2 = 0 _._ 95) and a weight decay of 0.1. More details of each architecture are given in Table 1. 

|**Model**|**Size**|**Layers**|_p_|_α_|
|---|---|---|---|---|
|GPT2-xl|1_._5B|48|1600|4|
|Llama|3_._2B|24|3072|2_._67|
|Mamba-2|3_._2B|9|4096|3_._5|
|Llama-MoE|403M|30|576|2_._67|



Table 2: Downstream task accuracies (best results bolded) for GPT2-xl and its variants on GLUE benchmark after finetuning. The first column is the pre-training dataset. Standard deviations are reported in Table 10 in the appendix. The CoFrGeNet variants perform similarly (best) in this case. 



<!-- Start of picture text -->
Data Model MNLI QQP QNLI SST2 COLA MRPC RTE WNLI<br>GPT2-xl (1.5B) 86 . 89 88 . 93 91 . 35 93 . 56 81 . 78 79 . 83 60 . 27 58 . 28<br>CoFrGeNet-F (972M) 87 . 24 89 . 95 91 . 87 94 . 12 82 . 57 80 . 17 61 . 36 58 . 30<br>OWT<br>CoFrGeNet-FNG (985M) 87 . 26 89 . 95 91 . 89 94 . 16 82 . 59 80 . 21 61 . 35 58 . 30<br>GPT2-xl-NG (985M) 81 . 17 81 . 35 83 . 94 87 . 22 75 . 99 74 . 37 56 . 42 58 . 28<br>GPT2-xl (1.5B) 78 . 28 86 . 83 82 . 93 91 . 82 74 . 18 77 . 72 60 . 19 58 . 33<br>CoFrGeNet-F (972M) 79 . 23 87 . 24 82 . 69 92 . 38 74 . 79 78 . 04 61 . 37 58 . 33<br>GW<br>CoFrGeNet-FNG (985M) 79 . 62 87 . 26 82 . 73 92 . 36 74 . 83 78 . 01 61 . 35 58 . 33<br>GPT2-xl-NG (985M) 74 . 83 84 . 74 77 . 82 83 . 94 68 . 93 71 . 83 57 . 85 58 . 33<br><!-- End of picture text -->

Table 3: Perplexities of GPT2-xl and its variants with best results bolded. 

|**Data**|**Model**|**PTB**|**Wikitxt2**|**Lbda**|**AgNews**|**Lm1b**|**Wikitxt103**|
|---|---|---|---|---|---|---|---|
||GPT2-xl(1.5B)|30_._12|18_._30|8_._66|37_._13|41_._20|17_._50|
|OWT|CoFrGeNet-F(972M)|29_._94|**17**_._**09**|8_._15|35_._72|**40**_._**11**|16_._17|
||CoFrGeNet-FNG(985M)|**29**_._**87**|17_._14|**8**_._**11**|**35**_._**69**|40_._17|**16**_._**13**|
||GPT2-xl-NG(985M)|35_._98|27_._74|16_._35|50_._75|51_._95|29_._29|
||GPT2-xl(1.5B)|**29**_._**07**|19_._12|31_._78|45_._62|52_._36|18_._93|
|GW|CoFrGeNet-F(972M)|29_._83|**18**_._**08**|**30**_._**55**|41_._77|**46**_._**59**|18_._11|
||CoFrGeNet-FNG(985M)|29_._68|18_._10|**30**_._**55**|**41**_._**65**|46_._86|**18**_._**06**|
||GPT2-xl-NG(985M)|34_._26|27_._38|39_._44|61_._81|58_._64|29_._02|



**Hardware:** The GPT2 models were pre-trained on 16 H100 GPUs leveraging just distributed data parallel (ddp) training as done previously. Fine tuning was done using a single A100 GPU for each model. The Llama-3 and Mamba-2 models were pre-trained using 128 H100 GPUs with fully sharded distributed data parallel (fsdp) training. The Llama-MoE models were pre-trained using 64 H100 GPUs with fsdp. 

Table 4: Zero-shot accuracies on open domain Q&A, reasoning and text understanding tasks for Llama and its variants. As can be seen CoFrGeNet-FNG is much better than CoFrGeNet-F and Llama-NG in most cases and much closer to the original model Llama being roughly<sup><u>2</u></sup> 3<sup>the latters</sup> size. The docling data mix of 2 trillion tokens was used for pre-training. 



<!-- Start of picture text -->
Model openqa piqa arc wino hswag lambada boolq sciq<br>Llama (3.2B) . 282 . 76 . 77 . 654 . 503 . 581 . 691 . 941<br>CoFrGeNet-F (1.9B) . 292 . 764 . 765 . 643 . 482 . 581 . 659 . 941<br>CoFrGeNet-FNG (2.1B) . 294 . 764 . 778 . 649 . 491 . 583 . 668 . 944<br>Llama-NG (2.1B) . 277 . 755 . 762 . 639 . 477 . 576 . 660 . 938<br><!-- End of picture text -->

### **4.2 Observations** 

**Performance:** From Tables 2 and 3 we see that our CoFrGeNet-FNG architecture performs best or close to it on different benchmarks for GPT2-xl. It has slightly more parameters than the previously suggested CoFrNet architecture CoFrGeNet-F. Since, GPT2-xl employs a vanilla FFN it seems the gating in our architecture is not as needed, although it does not harm the performance either. Not using a CoFrNet and doing non-expansive gating however, hurts performance. 

Looking at Tables 4 and 5 we see the advantage of our architecture where it is closer to the original Llama and Mamba-2 models than the CoFrGeNet-F. It is in fact significantly better than CoFrGeNet-F on many benchmarks and where it is not worse than it 

7 

Table 5: Zero-shot accuracies on open domain Q&A, reasoning and text understanding tasks for Mamba-2 and its variants. Here too CoFrGeNet-FNG is much better than CoFrGeNet-F and Mamba2NG in most cases and closer to the original model Mamba-2 being roughly<sup><u>2</u></sup> 3<sup>the latters size.The</sup> docling data mix of 2 trillion tokens was used for pre-training. 

|**Model**|**openqa**|**piqa**|**arc**|**wino**|**hswag**|**lambada**|**boolq**|**sciq**|
|---|---|---|---|---|---|---|---|---|
|Mamba-2(3.2B)|_._**324**|_._761|_._768|_._615|_._**486**|_._**548**|_._**655**|_._919|
|CoFrGeNet-F(1.9B)|_._302|_._751|_._765|_._613|_._482|_._541|_._651|_._913|
|CoFrGeNet-FNG(2.1B)|_._322|_._**763**|_._**773**|_._**619**|_._484|_._543|_._651|_._**924**|
|Mamba-2-NG(2.1B)|_._297|_._757|_._762|_._609|_._478|_._539|_._646|_._918|



Table 6: Zero-shot accuracies on open domain Q&A, reasoning and text understanding tasks for Llama-MoE and its variants. In this case, CoFrGeNet-FNG is much better than CoFrGeNet-F, LlamaMoE-NG and even the original model Llama-MoE in most cases being roughly half the latters size. The docling data mix of 2 trillion tokens was used for pre-training. 

|**Model**|**openqa**|**piqa**|**arc**|**wino**|**hswag**|**lambada**|**boolq**|**sciq**|
|---|---|---|---|---|---|---|---|---|
|Llama-MoE(403M)|_._142|_._6|_._472|_._**501**|_._275|_._178|_._**608**|_._726|
|CoFrGeNet-F(204M)|_._148|_._609|_._**511**|_._499|_._280|_._196|_._414|_._761|
|CoFrGeNet-FNG(204M)|_._**152**|_._**610**|_._**511**|_._498|_._**281**|_._**212**|_._532|_._**776**|
|Llama-MoE-NG(204M)|_._142|_._576|_._417|_._499|_._267|_._157|_._607|_._681|



even in a single instance. The non-expansive gated version without CoFrNet is again worse. This shows our architecture is particularly useful for models that use gated FFNs. 

For the MoE case, we observe in Table 6 that the non-expansive versions are roughly half the size of the original MoE, and our model outperforms even the original model in most cases. Here the size becomes roughly half because more Figure 2: Validation loss for Llama-MoE and CoFrGeNet-FNG as a function (4 in this case) of the number of training tokens. As can be seen the loss for CoFrGeNet-FNG FFNs (a.k.a. converges faster and to a lower value (2 _._ 92 vs 3 _._ 01) than the original model experts) are qualitatively consistent with the benchmark results in Table 6. replaced by our non-expansive 

gated architecture. As the number of experts increase, our parameter savings should approach the expansion factor in these models as a larger fraction of the model would be our continued fraction architecture. For Llama-MoE the expansion factor was 2.67 and so we start coming close to it in terms of scale of parameter savings as we move from dense models to MoEs. Hence, with more experts the percentage savings in parameters will be even higher. Interestingly here, the new architecture has the same size as CoFrGeNet-F. Also observing the validation loss during pre-training in Figure 2, we see faster convergence and better loss when compared to the original Llama-MoE. 

**Efficiency:** In Table 7 we observe the throughput, train times and FLOPS for the different models. Our variant, CoFrGeNet-FNG, is much faster than the original models and requires much fewer FLOPS. While CoFrGeNet-FNG although is slightly larger than the previously proposed CoFrGeNetF variant, in most cases it has higher throughput and lower training time. This is because the (gated) input has to pass only through a single ensemble of ladders as opposed to two distinct ones and hence has to be read only once leading to higher arithmetic intensity for the new architecture. This improves training efficiency albeit with slightly more parameters and FLOPS/token. 

8 

**Post Training Quantization:** We see in Table 8 that the accuracy drop after performing 4-bit PTQ on the CoFrGeNet-FNG variant of Llama is minimal for all benchmarks. This implies that our variants are robust to quantization. The peak memory usage dropped from 8 _._ 3548 GB to 2 _._ 3564 GB for the quantized variant. 

**Replacing Divisions:** 

Note that all models were trained using equation 8 as a replacement for divisions. We see from the results we discussed before that the performance for CoFrGeNet-F matches that of those reported in [14], which did not use this replacement, but used incremental training, thus showing the efficacy of our no division replacement. Moreover, the results for our variant CoFrGeNet-FNG 

Table 7: Throughput, training time and the number of (training) floating point operations (FLOPS) for the different models and our variants of them. For GPT2-xl the train time is for OWT, GW respectively, while for others its on the docling data mix. 

|**Model**|**Tokens/day**|**Train Time(days)**|**FLOPS/token(GF)**|
|---|---|---|---|
|GPT2-xl(1.5B)|1_._15B|7_._9,17_._2|9_._1|
|CoFrGeNet-F(972M)|1_._17B|7_._8,16_._9|5_._9|
|CoFrGeNet-FNG(985M)|1_._20B|7_._6,16_._2|6_._1|
|GPT2-xl-NG(985M)|1_._21B|7_._6,16_._1|6_._1|
|Llama(3.2B)|235B|8_._5|19_._3|
|CoFrGeNet-F(1.9B)|288B|7|11_._7|
|CoFrGeNet-FNG(2.1B)|306B|6_._5|12_._5|
|Llama-NG(2.1B)|306B|6_._5|12_._5|
|Mamba-2(3.2B)|475B|4_._2|19_._1|
|CoFrGeNet-F(1.9B)|478B|4_._2|11_._5|
|CoFrGeNet-FNG(2.1B)|486B|4_._1|12_._2|
|Mamba2-NG(2.1B)|491B|4|12_._1|
|Llama-MoE(403M)|299B|6_._7|1_._1|
|CoFrGeNet-F(204M)|301B|6_._6|0_._70|
|CoFrGeNet-FNG(204M)|309B|6_._4|0_._71|
|Llama-MoE-NG(204M)|310B|6_._3|0_._70|



is competitive or better than the original models in several cases further strengthening our claim. 

Table 8: Zero-shot accuracy difference between (bf16) CoFrGeNet-FNG for Llama and its post training quantized NF4 variant. As can be seen the difference in accuracies is minimal on open domain Q&A, reasoning and text understanding tasks. The docling data mix of 2 trillion tokens was used for pre-training. 

|**Model**|**openqa**|**piqa**|**arc**|**wino**|**hswag**|**lambada**|**boolq**|**sciq**|
|---|---|---|---|---|---|---|---|---|
|CoFrGeNet-FNG(2.1B)|_._0120|_._0141|_._0126|_._0032|_._0120|_._0136|_._0141|_−._0070|



In Table 9, we see Table 9: Perplexities of CoFrGeNet-FNG (GPT2-xl) with no incremental a comparison of the training (NIT), with incremental training (IT) and with no incremental three approaches –no training and using no divisions log/exp trick (NIT-ND). NIT-ND performs incremental training similar to IT absolving the need for complicating the standard training (NIT) using diviprocedure of language models. Best results bolded. sions, incremental training (IT) using **Data Model PTB Wikitxt2 Lbda AgNews Lm1b Wikitxt103** divisions, and no OWT NITIT 3329 _.._ 7289 **17** 26 _.._ **12** 71 128 _.._ 1256 4235 _.._ 1872 **40** 47 _.._ **14** 28 2216 _.._ 6514 incremental training NIT-ND **29** _._ **87** 17 _._ 14 **8** _._ **11 35** _._ **69** 40 _._ 17 **16** _._ **13** and no divisions NIT 35 _._ 88 25 _._ 55 37 _._ 33 45 _._ 46 49 _._ 53 20 _._ 44 GW IT 29 _._ 72 18 _._ 13 **30** _._ **52 41** _._ **63 46** _._ **83** 18 _._ 11 (NIT-ND)– for depth NIT-ND **29** _._ **68 18** _._ **10** 30 _._ 55 41 _._ 65 46 _._ 86 **18** _._ **06** 5 CoFrGeNet-FNG networks replacing FFNs in GPT2-xl. As can be seen the perplexities are quite similar for IT and NIT-ND with NIT being much worse. This apples-to-apples comparison clearly shows that our reformulation is effective in stabilizing the training of these networks foregoing the need for incremental training. 

## **5 Discussion** 

In this work we have proposed a novel continued fraction architecture to replace FFNs that performs similarly or significantly better than prior work, while still being parameter efficient and having higher throughput. We have evaluated this across different models such as GPT2, Llama-3, Mamba-2 and Llama-MoE, where the latter two replacements were not performed in prior work. We also proposed a simple way to re-implement divisions in these architectures in terms of logarithms and exponentials making training stable and accurate precluding the need for incorporating complex incremental training procedures. 

9 

Even though our work significantly enhances the efficacy and applicability of continued fraction architectures for language modeling it has certain _limitations_ . Our networks are still susceptible to prompt injection attacks, hallucinations and other kinds of output manipulation that other architectures are. A memory efficient implementation possibly leveraging Triton kernels is something missing in our implementations, which would possibly further speed up models. We would also like to test our contributions on larger MoE models, although that is constrained by the amount of compute we have available. 

We believe, our work makes an important contribution to the field of efficient architectures which can have _significant societal implications_ . Having to train more compact models can lead to savings in time, cost and a reduced carbon footprint. They could be easier to audit, maintain and track. The favorable post training quantization results further support that compact CoFrGeNet models can be performant. Moreover, given that our proposed component has favorable interpretability properties [36] may open new avenues to appropriate trust in these models rather than relying solely on post-hoc (mechanistic) interpretability methods, which could have varying degrees of faithfulness. 

In the future, it would be exciting to understand if there are ways to guide this unique architecture, which has multiple intervention points as it accepts an input at every layer, to inherently become more robust or safe without simply doing the standard data augmented training. Foraying into such and other trust and efficiency related directions would be, in our opinion, a worthwhile endeavor. 

## **References** 

- [1] L. B. Allal, A. Lozhkov, E. Bakouch, G. M. Blázquez, G. Penedo, L. Tunstall, A. Marafioti, H. Kydlíˇcek, A. P. Lajarín, V. Srivastav, J. Lochner, C. Fahlgren, X.-S. Nguyen, C. Fourrier, B. Burtenshaw, H. Larcher, H. Zhao, C. Zakka, M. Morlon, C. Raffel, L. von Werra, and T. Wolf. Smollm2: When smol goes big – data-centric training of a small language model, 2025. 

- [2] C. Auer, M. Lysak, A. Nassar, M. Dolfi, N. Livathinos, P. Vagenas, C. B. Ramis, M. Omenetti, F. Lindlbauer, K. Dinkla, L. Mishra, Y. Kim, S. Gupta, R. T. de Lima, V. Weber, L. Morin, I. Meijer, V. Kuropiatnyk, and P. W. J. Staar. Docling technical report. Technical report, 8 2024. 

- [3] L. Ben Allal, A. Lozhkov, G. Penedo, T. Wolf, and L. von Werra. Cosmopedia, 2024. 

- [4] Y. Bisk, R. Zellers, R. L. Bras, J. Gao, and Y. Choi. Piqa: Reasoning about physical commonsense in natural language. In _Thirty-Fourth AAAI Conference on Artificial Intelligence_ , 2020. 

- [5] C. Chelba, T. Mikolov, M. Schuster, Q. Ge, T. Brants, P. Koehn, and T. Robinson. One billion word benchmark for measuring progress in statistical language modeling. In H. Li, H. M. Meng, B. Ma, E. Chng, and L. Xie, editors, _15th Annual Conference of the International Speech Communication Association, INTERSPEECH 2014, Singapore, September 14-18, 2014_ , pages 2635–2639. ISCA, 2014. 

- [6] C. Christopher, L. Kenton, C. Ming-Wei, K. Tom, C. Michael, and T. Kristina. Boolq: Exploring the surprising difficulty of natural yes/no questions. In _NAACL_ , 2019. 

- [7] G. G. Chrysos, S. Moschoglou, G. Bouritsas, Y. Panagakis, J. Deng, and S. Zafeiriou. _π_ -nets: Deep polynomial neural networks. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_ , pages 7325–7335, 2020. 

- [8] P. Clark, I. Cowhey, O. Etzioni, T. Khot, A. Sabharwal, C. Schoenick, and O. Tafjord. Think you have solved question answering? try arc, the ai2 reasoning challenge. _arXiv:1803.05457v1_ , 2018. 

- [9] D. Dai, C. Deng, C. Zhao, R. X. Xu, H. Gao, D. Chen, J. Li, W. Zeng, X. Yu, Y. Wu, Z. Xie, Y. K. Li, P. Huang, F. Luo, C. Ruan, Z. Sui, and W. Liang. DeepSeekMoE: Towards ultimate expert specialization in mixture-of-experts language models. In _Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL)_ , 2024. 

- [10] T. Dao, B. Chen, N. S. Sohoni, A. Desai, M. Poli, J. Grogan, A. Liu, A. Rao, A. Rudra, and C. Ré. Monarch: Expressive structured matrices for efficient and accurate training. In _International Conference on Machine Learning (ICML)_ , pages 4690–4721. PMLR, 2022. 

10 

- [11] T. Dao and A. Gu. Transformers are SSMs: Generalized models and efficient algorithms through structured state space duality. In _International Conference on Machine Learning (ICML)_ , 2024. 

- [12] S. Dasgupta and C. Tosh. Expressivity of expand-and-sparsify representations. Technical report, 6 2020. 

- [13] Y. N. Dauphin, A. Fan, M. Auli, and D. Grangier. Language modeling with gated convolutional networks. In _International Conference on Machine Learning (ICML)_ , 2017. 

- [14] A. Dhurandhar, V. Chenthamarakshan, D. Wei, T. Pedapati, K. N. Ramamurthy, and R. Nair. Cofrgenet: Continued fraction architectures for language generation. In _Proceedings of the 43rd International Conference on Machine Learning_ , ICML’26. JMLR.org, 2026. 

- [15] W. Fedus, B. Zoph, and N. Shazeer. Switch transformers: Scaling to trillion parameter models with simple and efficient sparsity. _Journal of Machine Learning Research_ , 23(120):1–39, 2022. 

- [16] H. E. Gohari, S. R. Kadhe, S. Y. S. C. Adam, A. Adebayo, P. Adusumilli, F. Ahmed, N. B. Angel, S. Borse, Y.-C. Chang, X.-H. Dang, N. Desai, R. Eres, R. Iwamoto, A. Karve, Y. Koyfman, W.-H. Lee, C. Liu, B. Lublinsky, T. Ohko, P. Pesce, M. Touma, S. Wang, S. Witherspoon, H. Woisetschlager, D. Wood, K.-L. Wu, I. Yoshida, S. Zawad, P. Zerfos, Y. Zhou, and B. Bhattacharjee. Gneissweb: Preparing high quality data for llms at scale, 2025. 

- [17] A. Gokaslan, V. Cohen, E. Pavlick, and S. Tellex. Openwebtext corpus. `[http://Skylion007.](http://Skylion007.github.io/OpenWebTextCorpus) [github.io/OpenWebTextCorpus](http://Skylion007.github.io/OpenWebTextCorpus) , 2019. 

- [18] A. Grattafiori, A. Dubey, A. Jauhri, A. Pandey, A. Kadian, A. Al-Dahle, A. Letman, A. Mathur, A. Schelten, A. Vaughan, et al. The llama 3 herd of models. _arXiv preprint arXiv:2407.21783_ , 2024. 

- [19] A. Gu and T. Dao. Mamba: Linear-time sequence modeling with selective state spaces. In _First Conference on Language Modeling_ , 2024. 

- [20] X. Han, Y. Jian, X. Hu, H. Liu, Y. Wang, Q. Fan, Y. Ai, H. Huang, R. He, Z. Yang, and Q. You. Infimm-webmath-40b: Advancing multimodal pre-training for enhanced mathematical reasoning, 2024. 

- [21] D. Hendrycks and K. Gimpel. Gaussian error linear units (GELUs). _arXiv preprint arXiv:1606.08415_ , 2016. 

- [22] S. Huang, T. Cheng, J. K. Liu, J. Hao, L. Song, Y. Xu, J. Yang, J. H. Liu, C. Zhang, L. Chai, R. Yuan, Z. Zhang, J. Fu, Q. Liu, G. Zhang, Z. Wang, Y. Qi, Y. Xu, and W. Chu. Opencoder: The open cookbook for top-tier code large language models. 2024. 

- [23] A. Q. Jiang, A. Sablayrolles, A. Roux, A. Mensch, B. Savary, C. Bamford, D. S. Chaplot, D. de las Casas, E. B. Hanna, F. Bressand, et al. Mixtral of experts. _arXiv preprint arXiv:2401.04088_ , 2024. 

- [24] W. B. Jones and W. Thron. _Continued fractions. Analytic theory and applications_ . Encyclopedia of Mathematics and its Applications. Addison-Wesley, 1980. 

- [25] S. Keisuke, L. B. Ronan, B. Chandra, and C. Yejin. Winogrande: An adversarial winograd schema challenge at scale. 2019. 

- [26] D. Lepikhin, H. Lee, Y. Xu, D. Chen, O. Firat, Y. Huang, M. Krikun, N. Shazeer, and Z. Chen. GShard: Scaling giant models with conditional computation and automatic sharding. In _International Conference on Learning Representations (ICLR)_ , 2021. 

- [27] J. Li, A. Fang, G. Smyrnis, M. Ivgi, M. Jordan, S. Gadre, H. Bansal, E. Guha, S. Keh, K. Arora, S. Garg, R. Xin, N. Muennighoff, R. Heckel, J. Mercat, M. Chen, S. Gururangan, M. Wortsman, A. Albalak, Y. Bitton, M. Nezhurina, A. Abbas, C.-Y. Hsieh, D. Ghosh, J. Gardner, M. Kilian, H. Zhang, R. Shao, S. Pratt, S. Sanyal, G. Ilharco, G. Daras, K. Marathe, A. Gokaslan, J. Zhang, K. Chandu, T. Nguyen, I. Vasiljevic, S. Kakade, S. Song, S. Sanghavi, F. Faghri, S. Oh, L. Zettlemoyer, K. Lo, A. El-Nouby, H. Pouransari, A. Toshev, S. Wang, D. Groeneveld, L. Soldaini, P. W. Koh, J. Jitsev, T. Kollar, A. G. Dimakis, Y. Carmon, A. Dave, L. Schmidt, and V. Shankar. Datacomp-lm: In search of the next generation of training sets for language models. _arXiv preprint arXiv:2406.11794_ , 2024. 

11 

- [28] Z. Liu, Y. Wang, S. Vaidya, F. Ruehle, J. Halverson, M. Soljaˇci´c, T. Y. Hou, and M. Tegmark. KAN: Kolmogorov-Arnold networks. _arXiv preprint arXiv:2404.19756_ , 2024. 

- [29] A. Lozhkov, L. Ben Allal, L. von Werra, and T. Wolf. Fineweb-edu, May 2024. 

- [30] M. P. Marcus, B. Santorini, and M. A. Marcinkiewicz. Building a large annotated corpus of english: The penn treebank. _Comput. Linguistics_ , 19(2):313–330, 1993. 

- [31] S. Merity, C. Xiong, J. Bradbury, and R. Socher. Pointer sentinel mixture models. In _5th International Conference on Learning Representations, ICLR 2017, Toulon, France, April 24-26, 2017, Conference Track Proceedings_ . OpenReview.net, 2017. 

- [32] T. Mihaylov, P. Clark, T. Khot, and A. Sabharwal. Can a suit of armor conduct electricity? a new dataset for open book question answering. In _EMNLP_ , 2018. 

- [33] K. Milton. Summation techniques, Padé approximants, and continued fractions. 2011. `[http:](http://www.nhn.ou.edu/~milton/p5013/chap8.pdf) [//www.nhn.ou.edu/~milton/p5013/chap8.pdf](http://www.nhn.ou.edu/~milton/p5013/chap8.pdf) . 

- [34] V. Nair and G. E. Hinton. Rectified linear units improve restricted boltzmann machines. In _Proceedings of the 27th International Conference on Machine Learning (ICML)_ , pages 807–814. Omnipress, 2010. 

- [35] D. Paperno, G. Kruszewski, A. Lazaridou, Q. N. Pham, R. Bernardi, S. Pezzelle, M. Baroni, G. Boleda, and R. Fernández. The LAMBADA dataset: Word prediction requiring a broad discourse context. In _Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics, ACL 2016, August 7-12, 2016, Berlin, Germany, Volume 1: Long Papers_ . The Association for Computer Linguistics, 2016. 

- [36] I. Puri, A. Dhurandhar, T. Pedapati, K. Shanmugam, D. Wei, and K. R. Varshney. Cofrnets: Interpretable neural architecture inspired by continued fractions. In M. Ranzato, A. Beygelzimer, Y. Dauphin, P. Liang, and J. W. Vaughan, editors, _Advances in Neural Information Processing Systems_ , volume 34, pages 21668–21680. Curran Associates, Inc., 2021. 

- [37] A. Radford, K. Narasimhan, T. Salimans, and I. Sutskever. Improving language understanding by generative pre-training. 2018. 

- [38] A. Radford, J. Wu, R. Child, D. Luan, D. Amodei, I. Sutskever, et al. Language models are unsupervised multitask learners. _OpenAI blog_ , 1(8):9, 2019. 

- [39] P. Ramachandran, B. Zoph, and Q. V. Le. Searching for activation functions. _arXiv preprint arXiv:1710.05941_ , 2017. 

- [40] S. S. Sahoo, M. Arriola, Y. Schiff, A. Gokaslan, E. Marroquin, J. T. Chiu, A. Rush, and V. Kuleshov. Simple and effective masked diffusion language models, 2024. 

- [41] N. Shazeer. GLU variants improve transformer. _arXiv preprint arXiv:2002.05202_ , 2020. 

- [42] N. Shazeer, A. Mirhoseini, K. Maziarz, A. Davis, Q. Le, G. Hinton, and J. Dean. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. In _International Conference on Learning Representations (ICLR)_ , 2017. 

- [43] W. Sun, J. Hu, Y. Zhou, J. Du, D. Lan, K. Wang, T. Zhu, X. Qu, Y. Zhang, X. Mo, D. Liu, Y. Liang, W. Chen, G. Li, and Y. Cheng. Speed always wins: A survey on efficient architectures for large language models. Technical report, 8 2025. 

- [44] H. Touvron, T. Lavril, G. Izacard, X. Martinet, M.-A. Lachaux, T. Lacroix, B. Rozière, N. Goyal, E. Hambro, F. Azhar, A. Rodriguez, A. Joulin, E. Grave, and G. Lample. LLaMA: Open and efficient foundation language models. _arXiv preprint arXiv:2302.13971_ , 2023. 

- [45] H. Touvron, L. Martin, K. Stone, P. Albert, A. Almahairi, Y. Babaei, N. Bashlykov, S. Batra, P. Bhargava, S. Bhosale, et al. Llama 2: Open foundation and fine-tuned chat models. _arXiv preprint arXiv:2307.09288_ , 2023. 

12 

- [46] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. u. Kaiser, and I. Polosukhin. Attention is all you need. In _Advances in Neural Information Processing Systems_ , 2017. 

- [47] A. Wang, A. Singh, J. Michael, F. Hill, O. Levy, and S. R. Bowman. Glue: A multi-task benchmark and analysis platform for natural language understanding. In _Proceedings of the 24th International Conference on Learning Representations_ , 2019. 

- [48] J. Welbl, N. F. Liu, and M. Gardner. Crowdsourcing multiple choice science questions. 2017. 

- [49] R. Zellers, A. Holtzman, Y. Bisk, A. Farhadi, and Y. Choi. Hellaswag: Can a machine really finish your sentence? In _Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics_ , 2019. 

- [50] X. Zhang, J. Zhao, and Y. LeCun. Character-level convolutional networks for text classification. In _Proceedings of the 28th International Conference on Neural Information Processing Systems - Volume 1_ , NIPS’15, page 649–657, Cambridge, MA, USA, 2015. MIT Press. 

- [51] T. Zhu, X. Qu, D. Dong, J. Ruan, J. Tong, C. He, and Y. Cheng. LLaMA-MoE: Building mixture-of-experts from LLaMA with continual pre-training. In _Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP)_ , 2024. 

## **A Appendix** 

Table 10: Downstream task accuracies _with standard deviations_ (best results bolded) for GPT2-xl and its variants on GLUE benchmark after finetuning. The first column is the pre-training dataset. 

|**Data**|**Model**|**MNLI**|**QQP**|**QNLI**|**SST2**|**COLA**|**MRPC**|**RTE**|**WNLI**|
|---|---|---|---|---|---|---|---|---|---|
|OWT|GPT2-xl(1.5B)<br>CoFrGeNet-F(972M)<br>CoFrGeNet-FNG(985M)<br>GPT2-xl-NG(985M)|86_._89_±._15<br>**87**_._**24**_±._14<br>**87**_._**26**_±._18<br>81_._17_±._23|88_._93_±._67<br>**89**_._**95**_±._17<br>**89**_._**95**_±._12<br>81_._35_±._35|91_._35_±._34<br>**91**_._**87**_±._22<br>**91**_._**89**_±._34<br>83_._94_±._21|93_._56_±._24<br>**94**_._**12**_±._11<br>**94**_._**16**_±._29<br>87_._22_±._31|81_._78_±._38<br>**82**_._**57**_±._28<br>**82**_._**59**_±._23<br>75_._99_±._42|79_._83_±._26<br>**80**_._**17**_±._33<br>**80**_._**21**_±._19<br>74_._37_±._27|60_._27_±._22<br>**61**_._**36**<br>**61**_._**35**_±._32<br>56_._42_±._08|58_._28_±._28<br>**58**_._**30**_±._09<br>**58**_._**30**_±._16<br>58_._30_±._19|
|GW|GPT2-xl(1.5B)<br>CoFrGeNet-F(972M)<br>CoFrGeNet-FNG(985M)|78_._28_±._82<br>**79**_._**23**_±._54<br>**79**_._**62**_±._63|86_._83_±._17<br>**87**_._**24**_±._35<br>**87**_._**26**_±._25|**82**_._**93**_±._37<br>82_._69_±._61<br>82_._73_±._53|91_._82_±._22<br>**92**_._**38**_±._32<br>**92**_._**36**_±._45|74_._18_±._82<br>**74**_._**79**_±._25<br>**74**_._**83**_±._56|77_._72_±._93<br>**78**_._**04**_±._21<br>**78**_._**01**_±._34|60_._19_±._01<br>**61**_._**37**_±._51<br>**61**_._**35**_±._08|**58**_._**33**_±._07<br>**58**_._**33**_±._44<br>**58**_._**33**_±._04|
||GPT2-xl-NG(985M)|74_._83_±._66|84_._74_±._37|77_._82_±._49|83_._94_±._42|68_._93_±._29|71_._83_±._38|57_._85_±._41|**58**_._**33**_±._18|





Figure 3: CoFrNet architecture from [14] to simulate FFNs. Two ensembles are used each consisting of specified number of _p_ -variate ladders. Element wise multiplication is done between the representations coming out of the linear layer of each ensemble for higher expressivity. 

13
