[Original](https://arxiv.org/pdf/2612.06529) · [PDF](mutuna.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# **Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors** 

[LUKA LAMBRECHT](HTTPS://ORCID.ORG/0000-0001-9108-1560)<sup>∗</sup> , Brown University, USA [SHIXIN JI](HTTPS://ORCID.ORG/0009-0003-3429-4692)<sup>∗</sup> , Brown University, USA [LAZAR NOVAKOVIC](HTTPS://ORCID.ORG/0000-0002-4383-529X)<sup>∗</sup> , Brown University, USA [SHAWN DUBEY, Brown University, USA](HTTPS://ORCID.ORG/0000-0002-1345-0970) [GEORGE CHEMMALA, Brown University, USA](HTTPS://ORCID.ORG/0009-0004-7682-8215) [XINGZHEN CHEN, Brown University, USA](HTTPS://ORCID.ORG/0000-0003-4865-3708) [JAN T. OFFERMANN, Brown University, USA](HTTPS://ORCID.ORG/0000-0002-6468-518X) [JINMING ZHUANG, Rochester Institute of Technology, USA](HTTPS://ORCID.ORG/0000-0003-3659-339X) [STEPHEN H. BACH](HTTPS://ORCID.ORG/0000-0003-3857-3560)<sup>†</sup> , Brown University, USA [GREG LANDSBERG](HTTPS://ORCID.ORG/0000-0002-4184-9380)<sup>†</sup> , Brown University, USA [LOUKAS GOUSKOS](HTTPS://ORCID.ORG/0000-0002-9547-7471)<sup>†</sup> , Brown University, USA [PEIPEI ZHOU](HTTPS://ORCID.ORG/0000-0002-0493-1844)<sup>†</sup> , Brown University, USA 

Heterogeneous reconfigurable platforms with AI engines (AIEs), such as the AMD Versal ACAP, are increasingly being adopted for deep neural network (DNN) inference. However, applying them for microsecond (µs)-scale inference remains challenging because of inefficient on-chip communication and large inter-layer latency. To address these problems, we propose “µ-TUNA", a framework for ultra-low-latency model inference on AIEs. µ-TUNA enables direct inter-layer communication between DNN layers on the AIE array using high bandwidth cascade connections. µ-TUNA also provides an accurate overhead-aware performance model that conducts the design space exploration to optimize end-to-end latency. Currently, MLP and DeepSets models are supported, including non-matrix-multiplication kernels. 

We apply this framework to the problem of fast jet tagging in the hardware-based trigger systems of particle detectors at the LHC. Using µ-TUNA, we demonstrate an algorithm-hardware co-design procedure in which data type, input size, network architecture and training strategy are optimized jointly with the hardware mapping, together constituting an extensive latency-performance tradeoff exploration. The result is the first end-to-end deployment of a jet tagger on an AIE array. 

Experimental results show that µ-TUNA achieves an average latency reduction of _>_ 1 _._ 8× compared with state-of-the-art ACAP frameworks. The final co-designed model, a 5-layer DeepSets implemented on the AMD Versal ACAP VEK280 platform, achieves a latency of 840 ns, about 15× lower than the unoptimized baseline 

L.L., L.N., J.O., G.L., and L.G. are supported by the DOE, Office of Science, Office of High Energy Physics, under Award No. DE-SC0010010 and support from the Brown University Division of Research through seed grant GR300407. L.L., L.N., and L.G. are also supported by the Early Career Research program under Award No. DE-SC0026288. S. J., X. C., J. Z., and P.Z. are supported by the Brown University New Faculty Start-up Grant, DOE award DE-SC0026344, and the NSF awards #2348306, #2518375, #2536952, and the Faculty Early Career Development Program under Award #2544032. Disclosure: We thank AMD for the hardware and software donations. P. Zhou has a financial interest in Shanghai Suikun. Stephen Bach is an advisor to Snorkel AI, a company that provides software and services for data-centric artificial intelligence. ∗Luka Lambrecht, Shixin Ji, and Lazar Novakovic contributed equally to this research. †Drs. Bach, Landsberg, Gouskos, and Zhou are co-corresponding authors. 

[Authors’ addresses: Luka Lambrecht, Brown University, USA, luka_lambrecht@brown.edu; Shixin Ji, Brown University,](https://orcid.org/0000-0001-9108-1560) [USA, shixin_ji@brown.edu; Lazar Novakovic, Brown University, USA, lazar_novakovic@brown.edu; Shawn Dubey, Brown](https://orcid.org/0000-0002-4383-529X) [University, USA, shawn_dubey@brown.edu; George Chemmala, Brown University, USA, ; Xingzhen Chen, Brown University,](https://orcid.org/0009-0004-7682-8215) [USA, xingzhen_chen@brown.edu; Jan T. Offermann, Brown University, USA, jan_offermann@brown.edu; Jinming Zhuang,](https://orcid.org/0000-0002-6468-518X) [Rochester Institute of Technology, USA, jxzeec@rit.edu; Stephen H. Bach, Brown University, USA, stephen_bach@brown.edu;](https://orcid.org/0000-0003-3857-3560) [Greg Landsberg, Brown University, USA, greg_landsberg@brown.edu; Loukas Gouskos, Brown University, Brown Center](https://orcid.org/0000-0002-4184-9380) for Theoretical Physics and Innovation (BCTPI), Center for Future Computing Systems, USA, loukas_gouskos@brown.edu; [Peipei Zhou, Brown University, USA, peipei_zhou@brown.edu.](https://orcid.org/0000-0002-0493-1844) 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

2 

at unchanged classification performance. Its background rejection at 50% signal efficiency is within a factor of 4-6 from that of much larger offline transformer models with no latency constraint. 

## **1 INTRODUCTION** 

Deep neural networks (DNNs) find application in many areas of science, and ultra-low latency inference is becoming an increasingly important aspect of several of these applications. Ultra-low latency DNNs are particularly important in collider physics, where DNNs assist in real-time filtering of massive data streams produced by particle colliders such as the Large Hadron Collider (LHC) [23]. The LHC collides bunches of protons at 40 MHz, producing hundreds of terabytes of data per second. Experiments at the LHC, such as the ATLAS [7] and CMS [12] experiments, utilize “trigger" systems for data acquisition. These trigger systems are implemented in both custom hardware and software, and are used to quickly process the incoming data and to decide which collisions’ data to retain in real time within a fixed latency budget. The goal is to select data relevant for the physics program of the experiments, e.g. precision measurements of the Standard Model of particle physics, and searches for as-yet-unknown physical phenomena – all while keeping the total data rate within manageable limits. Since the data of the collisions (or _events_ ) not selected by the trigger system are permanently discarded, the system’s accuracy is of vital importance for these experiments. 

Proton-proton collisions at the LHC produce copious amounts of _jets_ , collimated sprays of particles.<sup>1</sup> In determining whether or not to keep the data from a particular event, the trigger system will perform _jet tagging_ – the process of identifying what type of particle initiated a jet – as a part of its decision algorithm. Increasingly larger DNNs, including graph-based and transformerbased architectures, have been shown to significantly improve the jet tagging performance [17, 29, 32, 33, 36, 38] in the post-processing of already-collected and stored data, where inference time is less of a concern (“offline” applications). However, the trigger systems’ extremely stringent latency requirements present practical challenges for deploying these algorithms “online”, i.e. in the trigger decision logic. Making (machine-learning based) jet tagging available in the highest-rate trigger systems would allow for a more accurate selection of events of interest, and, under the same data rate constraints, to loosen the thresholds on other properties of these events, hence expanding the reach and sensitivity of the physics program of the LHC experiments. Achieving this goal requires a careful co-design of the trigger hardware systems and the event selection algorithms (including jet tagging) running on them. 

General-purpose AI accelerators such as GPUs are not well suited for ultra-low-latency inference due to their architecture; these platforms perform I/O operations for each network layer through their main memory, with a single memory load operation requiring around 200 ns [1]. Such overhead accumulates across layers and becomes significant under µs-level latency constraints. By contrast, FPGA accelerators are effective tools for ultra-low-latency inference, using lookup tables (LUT) as multipliers, fully unrolling computations to exploit massive parallelism, and keeping all intermediate data on-chip to eliminate off-chip memory latency. However, they are limited by the on-chip resources, which places restrictions on the size of any machine learning (ML) model deployed on them and requires applying very high sparsity and low-bit quantization to fit the model on chip – possibly leading to compromises in model performance. 

Exploratory sub-microsecond jet taggers deployed on FPGAs [30, 34, 43] therefore rely on aggressive pruning, 4-bit or lower precision, and small inputs of 16–32 particles per jet, at a cost in classification performance. Closing the gap to offline performance within the latency budget 

> 1Jets are produced by the _showering_ and _hadronization_ of quarks and gluons (elementary particles) ejected from protonproton collisions. Thus, the presence of a jet in a collision is evidence that a quark or gluon was emitted from the collision; the quark or gluon are not observable directly. For an overview of jets in particle physics, see Ref. [41]. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

3 

therefore requires co-design: a platform with enough dense arithmetic, a framework that exposes its latency accurately, and a model optimized against that latency model. 

Heterogeneous reconfigurable platforms with tensor cores, such as AMD ACAP accelerators, are promising candidates for ultra-low-latency neural network inference due to their high computation capability and flexibility. However, existing ACAP accelerator frameworks primarily target largescale models and optimize for throughput, while their ability to support µs-scale inference latency remains limited. 

First, the on-chip communication of inter-layer intermediate data becomes the bottleneck. Most existing frameworks [21, 50–54] adopt a layer-wise execution model that uses the AI-engine (AIE) array for computation while exploiting on-chip data reuse opportunities through the FPGA fabric. Under this model, the input of each layer must be transferred from the FPGA fabric to the AIE array, and the output must be written back after computation. These transfers rely on direct memory access (DMA) communication with only a 32-bit/cycle DMA transfer. As a result, for tiny models used for ultra-low latency inference, the communication overhead between layers dominates the end-to-end latency, preventing existing architectures from operating efficiently at the µs scale. 

In addition, existing design space exploration methods are insufficient for µs-scale optimization because hardware overhead is not sufficiently accurately estimated. To achieve an overall latency of 1 µs, the latency budget per layer is not the only engineering consideration, as it only contributes approximately 100 ns. Control logic, synchronization mechanisms, and VLIW processor prologue before computation can introduce tens to hundreds of ns of overhead and can significantly impact the end-to-end latency. Without accurately quantifying these hardware costs, the design space for microsecond-scale inference cannot be explored effectively. 

To resolve these issues, we introduce µ-TUNA, a customized heterogeneous accelerator framework designed for ultra-low-latency model inference. Within µ-TUNA, all DNN layers are implemented on the AIE array, allowing consecutive layers to communicate directly without relying on the FPGA fabric or shared memory tiles. In addition, µ-TUNA uses the 512-bit cascade connection for inter-layer data transfer, substantially decreasing on-chip communication latency between layers. µ-TUNA also quantitatively characterizes hardware operations and introduces a fine-grained, overhead-aware performance model. Latency is then optimized automatically through design space exploration (DSE). At the time of writing, µ-TUNA supports MLP and DeepSets models, which are widely used in fast jet-tagging applications. In addition to matrix-multiplication (MM) layers, high-performance implementations of non-MM layers, including global aggregation in DeepSets, bias addition, and ReLU, are designed and implemented on AIEs. 

However, the hardware framework alone does not determine whether a model fits in the budget. We therefore couple µ-TUNA with an algorithm–hardware co-design procedure for jet tagging in the CMS trigger hardware, in which data type, input size, network architecture and training strategy are optimized jointly with the hardware mapping, using the latency model to steer the search. This results in the first end-to-end deployment of a jet tagger on an AIE array. Compared with a naive DeepSets baseline on the same platform, the co-designed model reduces latency by about 15×, from 12 µs to 840 ns, at unchanged classification performance, while retaining dense INT8 arithmetic on 64 particles per jet; its background rejection at 50% signal efficiency is within a factor of 4–6 from that of offline transformer models that are at least two orders of magnitude larger and have essentially no latency constraint. 

Our evaluation of µ-TUNA covers a range of scales and workloads. Experimental results show that µ-TUNA, when compared to other state-of-the-art ACAP frameworks, achieves more than 1.70× and 1.83× latency reduction for synthetic MLP and realistic workloads, respectively. Also, the global aggregation layer reaches _>_ 2 _._ 8× reduction over the baselines. Furthermore, µ-TUNA ’s 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

4 

Table 1. Architecture features of µ-TUNA and comparisons with prior works of AIE-based frameworks. 

|**Framework**|**IC**|**CIC**|**OPM**|**GA**|**BRA**|**PO**|
|---|---|---|---|---|---|---|
|CHARM[50], autoMM[54,55], CHARM2.0[51]|DDR|✗|✗|✗|✗|✓|
|MAXEVA[46], AMA[20], GAMA[31]|-|✗|✗|✗|✗|✗|
|SSR[53], EQ-ViT[21]|PL|✗|✗|✗|✗|✓|
|ARIES[52]|PL|✗|✗|✗|✗|✓|
|AIE4ML[18]|shared mem tile|✗|✗|✗|✓|✓|
|IRON[27]|-|✗|✗|✗|✓|✗|
|µ-TUNA(ours)|direct|✓|✓|✓|✓|✓|



**IC** : Inter-layer Communication pattern. **CIC** : Cascade-enabled Inter-layer Communication. **OPM** : Overhead-aware Performance Model. **GA** : Global Aggregation layer. **BRA** : Bias and ReLU on AIE. **PO** : Automatic Performance optimization. 

performance model shows an average estimation error of 1.1% on single AIE and 15.6% on the end-to-end models, whereas baseline performance models [31, 53] exhibit _>_ 25.5% on single AIE. 

## **2 RELATED WORK** 

## **2.1 Ultra-low Latency Inference Framework** 

A variety of approaches have been proposed to improve the latency and throughput of DNN inference workloads on the AMD ACAP architecture. Their key features are summarized in Table 1. The abbreviations of the parameters are explained in the note below the table. The MAXEVA [46], AMA [20], and GAMA [31] frameworks focus on implementing high-performance MM AIE kernels; inter-layer communication and non-linear layers are not discussed. The CHARM [50], autoMM [54], and CHARM 2.0 [51] frameworks employ heterogeneous accelerators to handle varying layer shapes within a DNN model. In their architectures, each layer loads data from and stores data to DDR. The programmable logic (PL) is configured as an on-chip buffer to enhance data reuse and to implement bias and non-linear kernels. SSR [53] and EQ-ViT [21] forward inter-layer intermediate data on-chip and buffer all data and weights in the PL. However, for each layer, the data must still be transferred from the PL to the AIE array via PLIO. AIE4ML [18] stores inter-layer intermediate data in the global shared memory tiles of the AIE-ML architecture and preloads weights into local memory tiles. For all the frameworks above, a 32-bit/cycle DMA connection is used to load input from PLIO or shared memory tiles through the network-on-chip (NoC). This bandwidth is limited, and the synchronization overhead is high, preventing these approaches from meeting a 1 _𝜇_ s latency budget for a full model. In contrast, µ-TUNA enables a 512-bit/cycle cascade connection for inter-layer intermediate data. Only the input of the first layer and the output of the last layer require the DMA connection, which significantly reduces communication latency. 

Several works focus on programming abstractions for ACAP-based systems. ARIES [52] proposes an MLIR-based programming framework that automatically optimizes performance; however, its underlying hardware architecture relies on the PL for inter-layer communication. AMD IRON [27] provides a Python API for NPUs with a set of predefined kernels, requiring designers to compose them manually. The MM kernels in IRON do not support cascading for inter-layer data transfer. CHARM [50], SSR [53], AMA [20], and GAMA [31] build analytical models for MM kernels. However, hardware overhead such as the VLIW processor prologue and DMA communication are not quantified. As a result, these models can incur large errors when the workload size is small, whereas µ-TUNA maintains high accuracy across a wider range of model sizes. Furthermore, existing work does not support implementing the global aggregation layer directly on AIEs. In contrast, µ-TUNA provides a high-performance design and implementation for this layer. 

Alternatively, a series of FPGA-based ultra-low-latency frameworks has been proposed. These frameworks typically use LUTs or DSPs to implement multipliers, and the models are usually 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

5 

highly sparse and low-bit quantized. In contrast, µ-TUNA primarily supports dense INT8 models. Frameworks such as LUTNet [49], LogicNets [47], and PolyLUT [6] do not support INT8 precision. The hls4ml [42] and da4ml [45] frameworks do support INT8; however, resource limitations on FPGA platforms constrain their achievable performance. For example, implementing a 1 × 64 × 64 INT8 dense MM accelerator in hls4ml with an initiation interval of 1, requires more than 180,000 LUTs, which corresponds to 35% of the LUT resources on the VEK280 platform. This design requires 64 cycles (256 ns at 250 MHz) to compute a 64 × 64 × 64 kernel. In comparison, the same MM kernel in µ-TUNA uses only 16 out of 308 (5%) AIEs and achieves a computation latency of 123 ns. Quantization frameworks tailored to FPGA architecture, including DWN [11] and HGQ [44], optimize per-weight bit widths for LUT- or DSP-based multipliers and do not target the fixed-width INT8 vector datapath of the AIE. 

## **2.2 Algorithm-side Optimization for Real-time Jet Tagging** 

Fast ML for science has motivated a broad set of model-compression and co-design techniques [19, 22]. In jet tagging, the best offline performance, when there is essentially no latency constraint, is obtained with large set-, graph- and transformer-based models [17, 29, 32, 33, 36, 38], with millions of parameters and millisecond-scale inference. 

For online applications at the trigger level, a variety of jet tagging algorithms have been developed during the lifetime of the LHC experiments, ranging from (non-ML) multivariate classifiers [13, 48], over boosted decision trees [9], to neural networks [9, 10, 15, 25]. They have so far been deployed at the LHC only in the software trigger, running on CPUS and GPUs with more relaxed latency constraints. In contrast, the ML algorithms deployed in the custom hardware trigger system perform tau identification [35] and anomaly detection [16, 24], but not yet explicit jet tagging. Bridging this gap relies on techniques for compressing a model under a latency constraint, for example through quantization-aware training [28], pruning, and knowledge distillation from a larger teacher model [26]. 

Sub-microsecond jet taggers deployed on FPGAs have been explored [30, 34, 43]; they typically rely on aggressive pruning, 4-bit or lower precision, and small inputs of 16–32 particles per jet, at a significant cost in classification performance. Architecture scans with a latency target on FPGAs have also been performed for DeepSets [34], graph networks [39, 40], MLP-Mixers [43] and transformers [30]. These use the smaller hls4ml jet dataset [22], and the architecture scans are done with a coarse granularity. In this work, the full-scale JetClass dataset [37] and the ParT benchmark [38] serve as the reference, and quantization, input size, architecture and distillation are optimized jointly against the latency model of µ-TUNA. 

## **3 BACKGROUND AND MOTIVATION** 

## **3.1 Improving Jet Tagging at the Trigger Level** 

Because data from particle collision events not selected by a detector’s trigger system are irretrievably discarded, the accuracy of the trigger system is essential to the experiment’s research program. This program includes studies of rare particle interactions, such as processes involving the Higgs boson ( _𝐻_ ), a crucial particle in the mechanism that gives mass to the other elementary particles and an active subject of study, as well as direct searches for new particles and interactions. 

We focus in particular on the task of “jet tagging". A jet is a collimated spray of particles, and tagging denotes the classification task of identifying a jet according to the particle that initiated it, exploiting the different substructure and other properties of jets initiated by different particles. Specifically, we are interested in tagging jets initiated by processes involving the _𝐻_ , e.g. _𝐻_ → _𝑐𝑐_ ¯ 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

6 

and _𝐻_ → _𝑏𝑏_<sup>¯</sup> , where _𝑐_ and _𝑏_ are “charm" and “beauty" quarks, respectively. Quarks are elementary particles that constitute the building blocks of matter. 

Processes producing _𝐻_ → _𝑐𝑐_ and _𝐻_ → _𝑏𝑏_ jets have probabilities many orders of magnitude smaller than those of the abundant quantum chromodynamics (QCD) “multijet" processes<sup>2</sup> . These QCD jets may include _𝑐_ and _𝑏_ quarks that do not originate from the decay of a heavy particle such as the Higgs boson, or they may contain only other types of quarks lighter than the _𝑐_ and the _𝑏_ quark. In many jet tagging studies, multijet production represents an unwanted background or noise. The QCD multijet event rate is much larger than the rate of the rare processes of interest; together with the requirement to maintain a manageable total data processing and storage rate, this disparity makes triggering the events of interest very challenging. 

Jet substructure supplies important features for distinguishing potentially interesting collision events from most QCD multijet events. In particular, jets initiated by more massive quarks ( _𝑡_ - / _𝑏_ -/ _𝑐_ -quarks) and/or displaying substructure consistent with a decaying resonance (e.g. _𝐻_ → _𝑏𝑏_ or _𝐻_ → _𝑐𝑐_ <u>) can be distinguished from the far more abundant light (</u> _𝑢_ -/ _𝑑_ -/ _𝑠_ -quark or gluon) jets without such a substructure that dominate QCD multijet events. 

Jet tagging is essential both for “offline" analysis of previously collected data and for “online" (i.e. real-time) deployment in the trigger system of a collider experiment. In particular, ATLAS and CMS employ _tiered_ trigger systems: the low-level, “Level-1" trigger (L1T) system processes the full collision rate of O(40 MHz) using specialized ASICs and/or FPGAs, whereas a “high-level trigger" (HLT) runs on CPUs and GPUs at a reduced rate of O(100 kHz) to process events accepted by the lower tier [8, 25]. The online jet tagging algorithms currently deployed in CMS (as discussed in Sec. 2.2) run as part of the HLT on CPUs and GPUs, where they benefit from richer data readouts and less stringent latency requirements than at the L1T. 

In contrast, this work introduces a jet tagging algorithm tailored to the latency and resource constraints of an L1T system. The total latency constraint is approximately 4 µs in the current CMS system [14] and 12 _._ 5 µs for the hardware trigger under construction for the High-Luminosity LHC (HL-LHC) upgrade [2], imposing stringent limits on the maximum inference time of algorithms operating in this environment<sup>3</sup> . Although exploratory models for jet tagging at the CMS and ATLAS L1T exist (as discussed in Sec. 2.2), currently deployed algorithms address other tasks, including tau lepton identification [35] and anomaly detection [24], and do not yet perform explicit jet tagging. This task must instead be deferred to the HLT. Providing jet tagging at the L1T would enable more accurate triggering on the signatures of interest. This capability would, in turn, allow the experiments to collect more signal events, for example by lowering the momentum threshold in the trigger decision for tagged jets. 

## **3.2 Advancing On-chip Communication Latency on ACAP** 

Figure 1 illustrates three methods for moving data among tiles within the AIE array. The first method is **DMA communication** (Figure 1(a)), which transfers data through the network-on-chip (NoC) within the AIE array. Using DMA, an AIE tile can transmit data to any other tile and can support multicasting (one source, multiple destinations). However, DMA bandwidth is limited to 32 bits/cycle. Adjacent AIEs can also communicate through their **shared local memory** (Figure 1(b)), which provides 256 bits/cycle bandwidth. Both DMA and shared local memory connection rely on the IO_buffer API [5]. The buffers require lock-based synchronization, and the destination AIE cannot access the data until the buffer is fulfilled, thereby introducing hardware overhead into 

> 2QCD is the theoretical model of the strong nuclear force. 

> 3These values specify the total time available for the trigger decision; jet tagging can therefore use only a fraction of that time, depending on the remaining decision logic. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

7 

communication. The third method, **cascade communication** (Figure 1(c)), provides 512 bits/cycle bandwidth. In the AIE-ML architecture, an AIE can cascade only to its east or south neighbor. The cascade is realized as a FIFO in hardware, requires almost no synchronization, and incurs trivial overhead. 



<!-- Start of picture text -->
Switch AIE Local Buffer AIE Tile Data Transfer<br>32b<br>256b<br>512b<br>(a)DMA Connection (b)Shared Local Memory (c)Cascade<br><!-- End of picture text -->

Fig. 1. Methods for moving data among AIE tiles, ranging from the maximum flexibility of DMA connections (a) to the maximum speed of direct cascade connections (c). 

As illustrated in Figure 2, four kinds of data are transferred among the AIEs: input, weight, the output of the layer, and partial results that must be accumulated along the reduced dimension. The baseline communication patterns in Figure 2(a) employ DMA communication to load the input and weights from the FPGA fabric through the PLIO interface or from the global shared memory tile. Parallelism along the reduced dimension is enabled by transferring the partial results through the cascade [18, 21, 31, 50, 51, 53, 54] or shared local memory connection [46]. Consequently, low-bandwidth DMA communication can bound the kernel latency. Using an MM layer as an example, we illustrate opportunities for optimizing on-chip data movement that prior work has not yet extensively studied. 



<!-- Start of picture text -->
Input Weight Output Partial Results<br>DMA Cascade Parameter (pre-loaded)<br>From To<br>Last  Next<br>Layer Layer<br>From/to PLIO/Shared Memory Tile<br>(a)Baseline DMA-based  (b)Cascade-enabled<br>Data Movement Data Movement<br><!-- End of picture text -->

Fig. 2. Data movement patterns for MM kernels. 

Consider, for example, a 32 × 32 × 32 INT8 MM kernel on four AIE-ML tiles, with the M and K dimensions spatially unrolled by two. In the ideal case, computation requires only 32 cycles at 256 MAC/cycle per AIE, whereas loading the input and weight matrices requires 64 and 128 cycles, respectively, and storing the output requires 128 cycles. The layer latency is therefore at least 288 cycles. µ-TUNA addresses this bottleneck by enabling direct communication between layers implemented as AIE arrays and employing cascade communication for inter-layer intermediate data. As illustrated in Figure 2(b), the input is cascaded from the preceding layer, the output is cascaded directly to the next layer, and the weight is preloaded into local memory as runtime parameters. For this example, loading the input requires only 8 cycles, storing the output requires only 8 cycles, and the resulting layer latency is only 48 cycles, ideally achieving a 6x reduction. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

8 

## **3.3 Communication-computation tradeoff** 

The direct cascade connection provided by µ-TUNA introduces new challenges for design space exploration. When selecting the spatial parallelism of consecutive layers, this parallelism affects both computation latency and communication latency because the communication volume and pattern vary with the selected parallelism. Furthermore, because of the topology constraint, highbandwidth cascade communication can be enabled only for certain spatial partitions, as discussed in detail in Sec. 4.2. We illustrate this communication-computation tradeoff using two consecutive MM layers with shapes of 8 × 64 × 64 and 8 × 64 × 32. We denote a complete MM workload as _𝑀_ × _𝐾_ × _𝑁_ , corresponding to multiplication of an ( _𝑀, 𝐾_ ) input matrix by a ( _𝐾, 𝑁_ ) weight matrix to produce an ( _𝑀, 𝑁_ ) output matrix, where M, K, and N are the batch size, input feature size, and output feature size, respectively. To map the MM workload spatially across multiple AIEs, we partition the _𝑀_ × _𝐾_ × _𝑁_ shape over _𝐴_ × _𝐵_ × _𝐶_ AIEs, so that each AIE tile computes a smaller<sup>_<u>𝑀</u>_</sup> _𝐴_<sup>×</sup><sup>_<u>𝐾</u>_</sup> _𝐵_<sup>×</sup><sup>_<u>𝑁</u>_</sup> _𝐶_<sup>MM.</sup> When DMA transfers the input, weight, and output to or from the PLIO, multicasting is available. For example, when _𝐶 >_ 1, each of the _𝐴_ × _𝐵_ input slices is multicast to _𝐶_ AIE tiles that receive the same input but use different weights. Figure 3(a) presents a design point optimized solely for computation time, with 8 and 4 AIEs assigned to layers 1 and 2, respectively. Because the two layers have different row counts under this mapping, direct cascade communication cannot deliver all output slices from layer 1 to their corresponding destinations in layer 2. Consequently, direct cascade communication is unavailable for this mapping, and only DMA can be used; the overall latency of the configuration is 296 cycles. In Figure 3(b), the parallelism of layer 1 is reduced to 4 AIEs, increasing the layer 1 computation time to 145 cycles. Conversely, the rows of layers 1 and 2 now match, enabling the cascade connection and reducing communication latency from 74 to 7 cycles. The substantial communication-latency reduction enabled by cascade lowers the overall latency from 296 cycles to 263 cycles. 



<!-- Start of picture text -->
Layer 1:   Layer 2:   Layer 1: Layer 2:<br>A,B,C=2,2,2 A,B,C=2,2,1 A,B,C=2,2,1  A,B,C=2,2,1<br>DMA<br>Cascade<br>AIE tile<br>layer<br>boundary<br>111 cycle 74 cycle 111 cycle 145 cycle 7 cycle 111 cycle<br>t t<br>Layer 1 Comm. Layer 2 Layer 1 Comm. Layer 2<br>(a) Inconsistent spatial parallelism (b) consistent parallelism & placement<br><!-- End of picture text -->

Fig. 3. Two design points for consecutive MM layers whose partitions are inconsistent (left) or consistent (right) for inter-layer communication through cascade connections. In each layer, the workload is spatially partitioned by A, B, and C along the M, K, and N dimensions, respectively. In (b), reduced parallelism increases the computation time of the first layer, but the substantial decrease in communication time yields a lower total latency. 

## **4 HARDWARE ARCHITECTURE** 

This section presents the architecture and design parameters of µ-TUNA at the level of a single AIE layer, followed by the methodology for transferring intermediate data across layers and the optimization techniques specialized for the DeepSets model architecture. 

## **4.1 Single AIE and Layer design** 

We build the AIE kernel function using the AIE-ML API [3] and intrinsics [4]. An AIE kernel in µ-TUNA can load one source operand through cascade or DMA, while the other is supplied 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

9 



<!-- Start of picture text -->
N<br>K R0 R1 N<br>L0 L1 R2 R3 O0 O1<br>B L0 L1 R1 R0 R3 R2 Cascade<br>O0<br>O1<br>(a) Single AIE array design (b) Data movement of  (c) Data movement of  (d) Data movement<br>for layer1, A,B,C=(1,2,2) input activation  weights (pre-loaded) of output<br>K<br>M M<br>C<br>A*C<br><!-- End of picture text -->

Fig. 4. Data movement in an example MM layer implemented as an AIE array. The operation is _𝐿_ × _𝑅_ = _𝑂_ , where _𝐿_ denotes the inputs, _𝑅_ the weights, and _𝑂_ the outputs. The matrices are partitioned across the 2 × 2 AIE grid to execute the MM in a blocked manner. The cascade connections transfer intermediate results horizontally. 

through DMA or pre-loaded into AIE local memory as runtime parameters. Partial or full results can be transmitted through cascade or DMA. 

At the single-AIE-kernel level, the operation proceeds through communication and computation phases. When cascade communication is employed, a layer must route its output to non-neighboring AIE tiles through the intervening tiles; accordingly, each AIE loads data from its upstream kernel, retains its own portion, and forwards the data to the downstream kernel. Section 4.2 describes this data movement pattern in detail. With DMA, data can be multi-cast directly to the destination, while the communication phase is omitted. 

The computation phase uses the output-stationary loop permutation, placing the reduced dimension in the innermost loop. The AIE vector processor executes MM in a blocked manner, processing a small MM with one instruction in each cycle. The AIE performs this operation with the VMAC instruction, which accepts two vector registers as inputs and sends its output to an accumulator register. Within the input and output registers, the 2-D matrix data follows a row-major layout. We refer to the loops over the _𝑀_ , _𝐾_ , and _𝑁_ dimensions as the i, k, and j loops, respectively. To improve data reuse in local memory, the i and j loops are unrolled by two when necessary. 

The AIE architecture and the requested kernel data type fully determine the shape of an elementary block, denoted as _𝐵𝑀_ × _𝐵𝐾_ × _𝐵𝑁_ (e.g. 4 × 8 × 8 in AIE-ML for INT8). We denote the total MM shape assigned to one AIE kernel as _𝑃𝑀_ × _𝑃𝐾_ × _𝑃𝑁_ =<sup>_<u>𝑀</u>_</sup> _𝐴_<sup>×</sup><sup>_<u>𝐾</u>_</sup> _𝐵_<sup>×</sup><sup>_<u>𝑁</u>_</sup> _𝐶_<sup>which is determined by the total</sup> MM shape of the layer and the optimized data partitioning described below. 

At the layer level, each neural network layer is implemented as a 2-D AIE array. An _𝑀_ × _𝐾_ × _𝑁_ MM layer is spatially divided _𝐴_ × _𝐵_ × _𝐶_ times along the M, K, and N dimensions, respectively. The resulting layer has a rectangular layout with _𝐴_ · _𝐶_ rows and _𝐵_ columns, as depicted in Figure 4(a). Each tile receives a partitioned piece of the input (Figure 4(b)) and weight (Figure 4(c)) and produces a piece of the partial results. The partial results then travel through cascade along each row (i.e., the K dimension) and are accumulated as shown in Figure 4(d). After accumulation, all full results are distributed across the rightmost column of the AIE array. When cascade communication between layers is enabled, the input activation first enters the leftmost column and is subsequently cascaded to the remaining columns during the communication phase. With DMA communication, each kernel receives its input or sends its output directly to the destination through DMA. 

## **4.2 Inter-layer Communication** 

_4.2.1 Pattern of Direct Communication between Layers._ When direct communication is enabled for intermediate data, the traffic pattern between two consecutive layers depends on their spatial 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

10 



<!-- Start of picture text -->
duplication partition O0 output traffic O1 output traffic<br>A0<br>A0<br>A0  A1  A0<br>A1<br>A0  A1  A2<br>A1<br>A0  A1<br>O0 O1 A0 A1 O0 O1  O A2  A3<br>A0<br>O0 O1<br>(a) Layer 1 A,B,C=(1,2,2)  (b) Layer 1 A,B,C=(1,2,2)  (c) Layer 1 A,B,C=(1,2,2)<br>→ Layer 2 A,B,C=(1,2,2) → Layer 2 A,B,C=(2,2,1) → Layer 2 A,B,C=(2,1,2)<br><!-- End of picture text -->

Fig. 5. Representative communication patterns for transferring intermediate data between two layers. (a): a transition between layers partitioned in the same way, i.e. ( _𝐴, 𝐵,𝐶_ ) = ( _𝐴_<sup>′</sup> _, 𝐵_<sup>′</sup> _,𝐶_<sup>′</sup> ), using data duplication; (b): a transition from column-partitioned output to doubly partitioned input using data partitioning; (c): a transition from column-partitioned output to row-partitioned input combining duplication and partitioning. 

parallelism, as illustrated in Figure 5. Let the first layer be partitioned by _𝐴, 𝐵,𝐶_ and the second by _𝐴_<sup>′</sup> _, 𝐵_<sup>′</sup> _,𝐶_<sup>′</sup> . In Figure 5(a), _𝐶_<sup>′</sup> _>_ 1 causes multiple AIE tiles in layer 2 to consume the same input; consequently, output piece _𝑂_ 0 is **duplicated** to two AIEs with identical _𝐴_ and _𝐵_ indices but different _𝐶_ indices. Thus, every destination in this pattern receives the same data. Beyond duplication, when _𝐴_<sup>′</sup> _> 𝐴_ or _𝐵_<sup>′</sup> _> 𝐶_ , the output data must be **partitioned** , with the resulting pieces sent to different AIEs. Figure 5(b) illustrates this case, in which output _𝑂_ 0 is divided into two pieces along the _𝑀_ dimension. Conversely, when _𝐴_<sup>′</sup> _< 𝐴_ or _𝐵_<sup>′</sup> _< 𝐶_ , one output kernel receives different data from multiple sources, requiring the pieces to be concatenated through data layout conversion operations. Different traffic patterns may also be combined, as in Figure 5(c), where _𝐴 < 𝐴_<sup>′</sup> and _𝐶_<sup>′</sup> _>_ 1: one output is first partitioned along the M dimension, and each piece is then duplicated to two destinations. 

_4.2.2 Direct DMA Connection._ µ-TUNA can connect two consecutive layers directly through DMA using the IO buffer APIs. Multicasting transfers duplicated data through one IO buffer by connecting the same source output buffer to multiple destination input buffers. Partitioned data require a separate IO buffer for each piece. The kernel’s _𝑖, 𝑗,𝑘_ loops (i.e. the loops along the _𝑀_ , _𝑁_ , and _𝐾_ dimensions, respectively) are then divided into smaller blocks, each reading from or writing to the same buffer. Because the AIE locations impose no constraints, DMA connections can directly link the source AIE to the destination. 

_4.2.3 Cascade Connection._ An AIE tile can cascade only to its south or east neighbor, and the AIE API permits each AIE to have at most one input and one output cascade port. These restrictions constrain the use of cascade connection for inter-layer intermediate data. To enable cascade connection for inter-layer intermediate data, µ-TUNA requires two consecutive layers to satisfy _𝐴_ = _𝐴_<sup>′</sup> and _𝐶_ = _𝐶_<sup>′</sup> = 1. Under these conditions, inter-layer data needs to travel only horizontally, as illustrated in Figure 6. In addition, the second layer should be positioned immediately east of the first layer. 

Hardware implements the cascade as a 512-bit-wide FIFO with depth = 4. Figure 6(b) illustrates data generation on the sender side, where AIE1 produces a piece of the output matrix with shape _𝑃𝑀_ × _𝑃𝑁_ . Each block in the figure corresponds to a VMAC output and has size _𝐵𝑀_ × _𝐵𝑁_ . Because the i and j loops are unrolled by 2 in one AIE kernel, each j loop produces 4 blocks. Next, µ- TUNA invokes put_mcd() to transmit the data through cascade. The blocks enter the cascade 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

11 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 



<!-- Start of picture text -->
AIE1 AIE2 𝑃𝑁<br>O0  A0  A1<br>O1  A2  A3  BN<br>…<br>O0 O1  A0 A2  A1 A3  4⋅𝑃𝐵𝐾𝐾 ×𝑉𝑀𝐴𝐶 4×𝑝𝑢𝑡_𝑚𝑐𝑑()<br>…  …<br>(a) inter-layer data movement<br>(b) Data generation and cascade<br>Layer 1 A,B,C=(2,2,1) → Layer 2  (c) Communication phase of AIE2<br>sequence of AIE1<br>A,B,C=(2,2,1)<br>𝑃𝑀<br>BM<br><!-- End of picture text -->

Fig. 6. Cascade connection for moving inter-layer intermediate data. The partitioning requires only horizontal transfers between layers, indicated by the red dashed arrows, and therefore supports cascade connection rather than the diagonal transfers produced by duplication and/or partitioning in Fig. 5. 

sequentially and require a data layout change; for example, an INT8 output block is 256 bits wide, so 2 blocks are concatenated to match the 512-bit cascade width. 

On the receiver side, _𝐵_<sup>′</sup> _>_ 1 causes the intermediate data to be partitioned among different AIEs within a row. As illustrated in Figure 6(c), every AIE in layer 2 receives a complete output piece from upstream (lines 1–6) and forwards the same complete piece downstream (lines 6–7). An individual AIE retains only the data associated with its position along the layer’s _𝐵_ dimension (lines 3 and 9). Once all data has been stored and forwarded downstream, an AIE kernel can load its local data, compute, and store the result. 

Unlike DMA or shared local memory communication, the cascade connection does not require layer 1 to complete before the layer 2 kernels are launched. Instead, the computation phase of AIE1 can overlap the communication phase of AIE2 because most inter-layer data is generated and processed while AIE1 continues computing. Consequently, µ-TUNA eliminates nearly all communication latency apart from that associated with the final j loop. 

## **4.3 Non-MM Kernels Design and Implementation** 

_4.3.1 Global aggregation layers design and optimization:_ µ-TUNA supports global aggregation layers, allowing DeepSets models to remain entirely within the AIE array instead of sending intermediate data to the FPGA fabric for this non-linear layer. This approach reduces the resulting communication overhead. For a DeepSets model, we assume that the input object is a permutationinvariant set of elements represented by a matrix, with each row corresponding to one element. The input matrix first passes through a set of MLP layers, typically called _𝜙_ . The per-element outputs are then aggregated into a single row vector. Finally, the aggregated vector passes through a second set of MLP layers, typically called _𝜌_ , to generate the final scalar output. For aggregation between the _𝜙_ and _𝜌_ layers, µ-TUNA supports both mean and sum reduction. 

Designing high-performance global aggregation layers involves two main challenges. First, within a single AIE tile, the output of the linear layers uses a blocked layout in which each block contains _𝐵𝑀_ matrix rows and occupies one vector register. However, an AIE tile cannot directly reduce data within one register, and moving the data among registers before reduction introduces numerous VMOV and VADD instructions into the critical path, thereby slowing execution. Second, because the output of the _𝜙_ layers is distributed across multiple AIEs, the overhead from inter-AIE communication must be considered. 

Figure 7 illustrates the solution implemented by µ-TUNA. At the single-kernel level, µ-TUNA performs reduction along the M dimension with VMAC. The aggregation-layer input serves as the RHS, while the LHS is a fixed matrix whose first row alone contains all 1s. The MAC operation produces 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

12 



<!-- Start of picture text -->
BN(8)<br>𝐴00 ⋯ 𝐴07 …  Shared<br>local mem<br>⋮ ⋱ ⋮<br>BK(8) 𝐴30 ⋯ 𝐴37 …  Cascade<br>…  …<br>1 1 ⋯ 1 𝐴′00 ⋯ 𝐴′07<br>⋮ ⋱ ⋮ ⋮ ⋱ ⋮ …  …<br>0  0 ⋯ 0 𝐴′30 ⋯ 𝐴′37 𝑝ℎ𝑖  layers Global  𝑟ℎ𝑜  layers<br>aggregation<br>(a) INT8 example Data Layout for conducting  (b) AIE graph layout for the global<br>M-dimension reduction using VMAC aggregation layer<br>()8BK<br>BM(4)<br><!-- End of picture text -->

Fig. 7. Design of the global aggregation layer. 

a _𝐵𝑀_ × _𝐵𝑁_ matrix that remains in an accumulator register, with its first row containing the reduced vector. Likewise, a larger _𝑀_ × _𝑁_ matrix can be reduced using a _𝐵𝑀_ × _𝑀_ × _𝑁_ MM kernel. Some cases require a data layout change. For example, under INT8 precision, _𝐵𝐾_ = 2 · _𝐵𝑀_ , allowing output blocks _𝐴_ and _𝐴_<sup>′</sup> to be concatenated and reduced with one instruction, as depicted in Figure 7(a). 

At the AIE-array level, we assume _𝐶_ = 1 for the final _𝜙_ layer in order to avoid the DMA connection. Figure 7(b) places a total of _𝐴_ AIEs adjacent to the _𝜙_ layers to perform aggregation. The shared local memory connection transfers inter-layer data to the aggregation layer. Each AIE in the aggregation layer first reduces the _𝑃𝑀_ × _𝑃𝑁_ matrix received from the preceding layer and then sends the accumulated results after reducing every column. The final aggregated results can travel directly through cascade to the _𝜌_ layers; when mean reduction is used, only the last AIE computes the division. 

_4.3.2 Bias, ReLU, and Quantization Scheme._ µ-TUNA supports Bias and ReLU layers following each MM layer. Both layers operate in the last (i.e., rightmost) column of an AIE array and are incorporated into the MM epilogue. The bias of every dense layer is preloaded into each AIE’s local memory as runtime parameters. To apply bias to a _𝐵𝑀_ × _𝐵𝑁_ block, we first load 1 × _𝐵𝑁_ bias data from local memory and then duplicate it to _𝐵𝑀_ × _𝐵𝑁_ by using concat with itself. The duplicated bias is subsequently added to the MM results. µ-TUNA additionally supports symmetric INT8 quantization of input activations and weights with INT32 accumulation. The scaling factor for requantizing INT32 accumulator results to INT8 is restricted to powers of two, enabling efficient requantization through bit shifts rather than general multiplication. 

## **5 LATENCY ESTIMATION MODEL AND DESIGN SPACE EXPLORATION** 

This section first presents the overhead-aware performance model of µ-TUNA and then describes the design space exploration. 

## **5.1 Overhead-aware Latency Estimation Model** 

We decompose the performance model of µ-TUNA into two components: the computation latency _𝐿𝑐𝑜𝑚𝑝_ of each layer and the inter-layer communication latency _𝐿𝑐𝑜𝑚𝑚_ . The overall model latency is obtained by summing these components. 

_5.1.1 Single AIE computation latency._ When compiling an AIE kernel, the aiecompiler attempts to pipeline the load, compute, and store instructions. However, the prologue that starts the pipeline and the epilogue that processes the output results increase the latency. 

µ-TUNA expresses the latency _𝐿𝐴𝐼𝐸_ of a single AIE kernel as: 



<!-- Start of picture text -->
𝑃𝑀 ·  𝑃𝑁<br>𝐿𝐴𝐼𝐸 = 𝐿𝑗 +  𝐿𝑜 (1)<br>4 ·  𝐵𝑀 ·  𝐵𝑁<br><!-- End of picture text -->

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

13 

Here, _𝐿𝑗_ denotes the latency of each j loop, _𝑃𝑀, 𝑃𝑁_ are the loop boundaries for i and j, and _𝐵𝑀, 𝐵𝑁_ are the corresponding elementary block sizes along those dimensions. Each j loop contains the VMAC instructions, which can typically be pipelined with a single-cycle initiation interval in the load-compute pipeline, followed by an epilogue that requires additional cycles: 



<!-- Start of picture text -->
𝐿𝑗 = 4 𝑃𝐾 𝐿𝐵 +  𝐿𝑒𝑝𝑖 (2)<br>𝐵𝐾<br><!-- End of picture text -->

Here, _𝑃𝐾_ is the loop boundary of the k loop, _𝐵𝐾_ is the corresponding elementary block size along that dimension, and _𝐿𝐵_ is the initiation interval of one elementary block MM. For most data types, _𝐿𝐵_ is one cycle; for INT32 and FP32, which are emulated by multiple INT16 and BF16 instructions, _𝐿𝐵_ spans multiple cycles. Because both the i and j loops are unrolled by 2, four block MMs accumulate concurrently along the k loop to improve data reuse and instruction pipelining. After all 4 accumulators complete one k loop, their outputs are stored in local memory or cascaded to downstream AIEs, and this operation is represented by _𝐿𝑒𝑝𝑖_ . _𝐿𝑜_ denotes the overhead that cannot be pipelined and comprises the latency of load/compute/store instructions, synchronization overhead, and the overhead caused by imperfect pipelining of the first and last iterations. The value of _𝐿𝑜_ varies across implementations of the communication pattern. For example, with cascade communication, results do not require temporary storage in local memory, thereby avoiding the latency of store instructions. For a fixed design, _𝐿𝑜_ and _𝐿𝑒𝑝𝑖_ are constants that can be determined by inspecting compiled instructions or profiling the kernels. 

_5.1.2 AIE array computation latency._ AIEs within one AIE array compute the same MM shape but execute different epilogue operations. Furthermore, AIEs cascaded for partial results interact through empty stall or back pressure. We extend equation 2 to model the _𝑎_ -th AIE along the _𝐾_ dimension as follows: 



<!-- Start of picture text -->
𝐿 𝑎 𝑗 = 4 𝑃𝐾 𝐿𝐵 +  𝐿𝑒𝑝𝑖 +  𝐿𝑐𝑎𝑠 (3)<br>𝐵𝐾<br><!-- End of picture text -->

where _𝐿𝑐𝑎𝑠_ denotes the latency introduced by cascade communication. During each j loop, an AIE waits for the upstream tile to provide the partial results, performs its computation, and then forwards the accumulated results to the downstream tile. Consequently, the longest latency among the cascaded AIEs bounds the j loop latency, and the total number of j loops is 4 _𝑃_ · _𝐵𝑀𝑀_ · _𝑃_ · _𝐵𝑁𝑁_ + _𝐵_ − 1: 



<!-- Start of picture text -->
𝑃𝑀 ·  𝑃𝑁<br>𝐿𝑐𝑜𝑚𝑝 = ( 4 ·  𝐵𝑀 ·  𝐵𝑁 +  𝐵 − 1) max 𝑎 ( 𝐿 𝑎 𝑗 ) +  𝐿𝑜 (4)<br><!-- End of picture text -->

_5.1.3 Inter-layer communication latency._ The selected communication method determines the communication latency between layers. With a DMA connection, communication proceeds sequentially with computation. Specifically, DMA communication can begin only after the producer kernel releases its output buffer, which typically occurs when the kernel finishes. The producer kernel cannot be launched again until DMA completes. Although DMA uses a double buffer, this mechanism overlaps the processing of different input instances and does not reduce latency for a single input instance. DMA latency consists of three components: the initial latency _𝐿𝑖𝑛𝑖𝑡_ for initialization and synchronization, data transfer latency at 32 bits/cycle throughput, and 4 · _𝐷_ cycles for routing data from source to destination, where _𝐷_ is the Manhattan distance: 



<!-- Start of picture text -->
𝐿𝑐𝑜𝑚𝑚 𝐷𝑀𝐴 =  𝐿𝑖𝑛𝑖𝑡 + 𝐷𝐴𝑇𝐴 _ 𝑆𝐼𝑍𝐸 + 4 ·  𝐷 (5)<br>32<br><!-- End of picture text -->

When two multi-AIE layers communicate through DMA, our estimation uses the longest DMA distance. 

By comparison, cascade connections overlap most communication latency, as described in Section 4.2.3. In this case, the gap between the computation phases of two consecutive AIEs in a 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

14 



<!-- Start of picture text -->
DMA Cascade<br>𝐵𝑖<br>platform resource NN model 𝐿𝑐𝑜𝑚𝑚<br>AIE ×(𝑇𝑚, 𝑇𝑛) DMA 𝐿1 𝐿2 𝐿3<br>PLIO ×𝑃 (𝑀𝑖, 𝐾𝑖, 𝑁𝑖) Optional GA Final<br>𝐿𝑐𝑜𝑚𝑝 latency<br>(a) Inputs (b) mapping (c) placement<br>𝐴, 𝐶𝑖<br><!-- End of picture text -->

Fig. 8. µ-TUNA design space exploration. Platform resources (a, upper) are described by _𝑇𝑚_ and _𝑇𝑛_ , which give the numbers of AIE-array rows and columns, and by _𝑃_ , which is 8 and 38 on AMD VEK280 platforms. The NN model placed on the AIE array (a, lower) is represented by a layer list in which each layer _𝑖_ has size ( _𝑀𝑖_ , _𝐾𝑖_ , _𝑁𝑖_ ). A DeepSets architecture additionally contains a global aggregation ( _GA_ ) layer. During mapping (b), every network layer _𝑖_ is assigned partitioning factors _𝐴𝑖_ , _𝐵𝑖_ , and _𝐶𝑖_ along the _𝑀𝑖_ , _𝐾𝑖_ , and _𝑁𝑖_ dimensions, respectively. During placement (c), the layers are arranged from left to right on the AIE array, and the appropriate inter-layer communication pattern is selected according to whether the layer dimensions match. 

chain is the constant _𝐿𝑐𝑜𝑚𝑚_<sup>_𝑐𝑎𝑠_, which includes the upstream AIE forwarding the final data blocks and</sup> the downstream AIE storing them in local memory. 

For a given model architecture, the total latency is estimated by summing the computation latency _𝐿𝑐𝑜𝑚𝑝_ of all layers and the communication latency _𝐿𝑐𝑜𝑚𝑚_<sup>_𝐷𝑀𝐴_or</sup><sup>_𝐿_</sup> _𝑐𝑜𝑚𝑚_<sup>_𝑐𝑎𝑠_between every pair of</sup> consecutive layers, as well as before the first layer and after the last layer. Sec. 6 evaluates the accuracy of this latency estimation model by comparing its predictions with measured VEK280 latencies for workflows of various sizes. 

## **5.2 DSE for Mapping and Placement** 

µ-TUNA’s design space exploration covers both mapping, which determines how many AIE kernels are used along each dimension of every layer, and placement, which determines where these kernels are deployed within the AIE array. Both mapping and placement determine whether the cascade connection is applicable between two layers: it can be enabled only when (1) the layers are mapped with _𝐴_ = _𝐴_<sup>′</sup> and _𝐶_ = _𝐶_<sup>′</sup> = 1, and (2) the second layer is placed immediately to the right of the first. 

Figure 8 depicts the workflow of µ-TUNA design space exploration. Its inputs comprise platform resources, including the two AIE-array dimensions and the PLIO number, together with NN model specifications such as the shape of each layer. µ-TUNA supports MLP- and DeepSets-based model architectures. More generally, the model layers are assumed to form a sequence containing at most one global aggregation layer. 

µ-TUNA first searches the mappings of all layers, as illustrated in Figure 8(b). For each layer, we perform a brute-force search over spatial parallelism _𝐴𝑖, 𝐵𝑖,𝐶𝑖_ , subject to the constraint that the required tile count cannot exceed the available count: Σ _𝐴𝑖_ · _𝐵𝑖_ · _𝐶𝑖_ ≤ _𝑇𝑚_ · _𝑇𝑛_ (where _𝑇𝑚_ and _𝑇𝑛_ are the numbers of AIE-array rows and columns). Through the DMA protocol, the PLIO transfers input data from the FPGA fabric to the first layer and returns the last layer’s output to the FPGA fabric. This produces the additional constraint _𝐴_ 1 · _𝐵_ 1 + _𝐴𝑛_ · _𝐶𝑛_ ≤ _𝑃_ , where _𝐴𝑛,𝐶𝑛_ belong to the last layer and _𝑃_ denotes the number of available PLIO connections. The per-AIE MM shape _𝑃𝑀, 𝑃𝐾, 𝑃𝑁_ becomes fixed once _𝑀, 𝐾, 𝑁_ and _𝐴, 𝐵,𝐶_ are determined. We require _𝑃𝑀 >_ 2 · _𝐵𝑀_ , _𝑃𝐾 > 𝐵𝐾_ , and _𝑃𝑁 >_ 2 · _𝐵𝑁_ to make enough data available for execution on a single AIE (where the factors of 2 enter because of the loop unrolling). In addition, _𝐴, 𝐵,𝐶_ are restricted to powers of 2. The computation latency can be obtained after this mapping step. 

µ-TUNA then places the layers on the AIE array. As depicted in Fig. 8(c), each layer occupies a rectangular region with ( _𝐴_ × _𝐶_ ) rows and _𝐵_ columns. Placement proceeds sequentially from 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

15 

Table 2. Single AIE computation time among different MM shapes without and with bias and ReLU. For both µ-TUNA flavours, the hardware utilization efficiency (in %) is also shown. 

|Layer Shape|GAMA|AIE4ML(+BR)|µ-TUNA|µ-TUNA(+BR)|
|---|---|---|---|---|
|16×16×16|32|34.4|31.2 (41.0%)|34.4 (37.2%)|
|32×32×32|184|194.4|129.6 (79.0%)|184 (55.7%)|
|64×64×64|897.6|1109.6|868 (94.4%)|967.2 (84.7%)|
|8×32×32|63.2|82.4|45.6 (56.1%)|56 (45.7%)|
|8×64×64|124.8|167.2|123.2 (83.1%)|136 (75.3%)|
|8×128×128|438.4|525.6|438.4 (93.4%)|525.6 (77.9%)|



left to right and bottom to top. For every layer, the placement position is selected as the bottomleft tile with the minimum row index and, among those candidates, the minimum column index. Consequently, two consecutive layers with consistent mappings can be placed next to one another and connected through cascade (e.g. _𝐿_ 2 and _𝐿_ 3). When their mappings are inconsistent, a direct DMA connection is used instead (e.g. _𝐿_ 1 and _𝐿_ 2). After placement, the communication latency can be calculated and the overall latency can then be characterized. 

For a global aggregation layer, the preceding linear layer is constrained to have _𝐶_ = 1. During mapping, the aggregation layer is always positioned next to that linear layer, which is equivalent to extending the linear layer’s _𝐵_ dimension by 1. 

## **6 EVALUATION ON PROPOSED HARDWARE ARCHITECTURE** 

## **6.1 Inference Framework Setup** 

We prototype µ-TUNA on the AMD Versal VEK280 evaluation board with the AIE-ML architecture, which contains 304 (8 rows, 38 columns) AIE tiles. The Vitis and Vivado 2024.1 toolchain is used for compilation. The AIE and PL frequencies are set to 1.25 GHz and 330 MHz, respectively. We first report the single-AIE-kernel performance to show µ-TUNA’s implementation is comparable to the state-of-the-art works and the effectiveness of µ-TUNA’s overhead-aware performance model. We then evaluate µ-TUNA on different synthetic and realistic MLP- and DeepSets-based workloads, and compare with the state-of-the-art AIE-based and FPGA-based frameworks, i.e., SSR, AIE4ML, and HLS4ML. The PL frequencies for SSR and HLS4ML baseline are set to 230MHz and 200MHz following their default setup. For AIE4ML, Vitis 2025.1 is used for compilation. 

## **6.2 Single AIE Performance** 

µ-TUNA’s main contribution is advancing the communication between layers. Here, we report the single AIE kernel performance to show that our implementation is comparable to state-of-the-art works. Table 2 demonstrates the single AIE performance in nanoseconds and the corresponding hardware utilization efficiency. We choose GAMA (without Bias and ReLU) and AIE4ML (with Bias and ReLU), the state-of-the-art frameworks targeting AIE-ML architecture for comparison. The computation time in ns is reported, whereas the DMA latency for load and store is omitted. The designs integrated with bias and ReLU are tagged with (+BR). As shown in Table 2, µ-TUNA reaches comparable performance to state-of-the-art works. When the workload size is small, the hardware utilization efficiencies of all implementations are low, as the hardware overhead dominates the latency. The utilization efficiency increases as the workload grows, and µ-TUNA reaches _>_ 90% utilization for 64 × 64 × 64 and 8 × 128 × 128 workloads. 

## **6.3 Latency on Synthetic MLPs** 

We evaluate µ-TUNA on different synthetic MLP workloads. We choose three representative frameworks to serve as the baseline, namely: HLS4ML (PL compute + PL inter-layer communication), 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

16 



<!-- Start of picture text -->
FPGA-only (HLS4ML) SSR SSR (µ-TUNA mapping) AIE4ML AIE4ML (µ-TUNA mapping) µ-TUNA DMA  (ours) µ-TUNA Cascade  (ours)<br>7.4<br>7.1 9.4 30.9 41 107<br>5.6 7.5 5.1 10.3 20.6 5.8 7.7 5.9 26 53 5.8 8.6<br><!-- End of picture text -->

Fig. 9. Latency comparison of synthetic MLP workloads with various layer shapes and number of layers. 

SSR (AIE compute + PL inter-layer communication), AIE4ML (AIE compute + shared memory tile inter-layer communication). To demonstrate the effectiveness of the proposed inter-layer cascade communication, an additional group of experiments is conducted for the SSR and AIE4ML frameworks using the same mapping and placement as µ-TUNA Cascade. As an ablation study, we also add µ-TUNA-DMA, which uses the AIE-array for computations, and the intermediate data is passed directly between layers without entering the memory tile<sup>4</sup> . Synthetic MLPs composed of square MMs with different numbers of MLP layers and matrix sizes are used. The end-to-end latency is profiled, and is measured as the gap between the first input element entering the PLIO and the last element leaving the PLIO. 

Figure 9 shows the latency comparison across different frameworks. In this figure, each cluster denoted as _𝑠_<sup>3</sup> _𝐿𝑦_ shows the latency of an MLP with _𝑦_ layers, with each layer being an _𝑠_ × _𝑠_ × _𝑠_ MM kernel. The improvement of µ-TUNA over the baselines is significant, with µ-TUNA Cascade connection reaching a latency reduction of 1.7×, 3.9×, 7.6×, 1.4×, averaged over the feasible designs, with respect to HLS4ML, SSR, AIE4ML, and µ-TUNA DMA, respectively. Moreover, it reaches 1 _._ 91× and 1 _._ 95× reduction compared to SSR and AIE4ML using µ-TUNA mapping. 

For the HLS4ML group, a reuse factor is used to balance the latency and utilization. When the workload is tiny (e.g. two to four layers with size 32), HLS4ML is able to handle all computations on chip, and can reach a slightly better latency than µ-TUNA. However, as the input size increases, the resource usage quickly saturates. As a result, a high reuse factor needs to be used, leading to much higher latency (e.g. for 64<sup>3</sup> _𝐿_ 4), or the compilation can not be performed as the utilization is still > 1 with a reuse factor of 32 (e.g. for 64<sup>3</sup> _𝐿_ 8 and above). 

For the SSR group, when the number of layers is small, the implementation using our mapping has a lower latency compared to the default SSR mapping, as more AIE kernels per layer are used for each mapping. However, as the number of layers increases, it fails to compile due to insufficient PLIO ports, as µ-TUNA spatially maps all layers to different sets of AIEs. On the other hand, as the default version of SSR supports mapping various layers to the same AIE, more layers can be supported<sup>5</sup> . For the 128<sup>3</sup> _𝐿_ 2 scenario, SSR performs better than µ-TUNA, as the former deploys 64 AIE kernels as a _𝐴_ × _𝐵_ × _𝐶_ = 4 × 4 × 4 array, while the latter, being bounded by the _𝐶_ = 1 constraint from cascade communication, can only deploy 32 AIE kernels (in an 8 × 4 × 1 array). As the number of layers goes up, more AIEs can be used by µ-TUNA and it outperforms SSR again. 

> 4Most existing works use the DMA connection to transfer data between the PLIO or the shared memory tiles of the AIEs; in µ-TUNA-DMA, we use the DMA connection protocol to transfer data between AIEs directly. 

> 5Since µ-TUNA currently maps each layer to a different set of AIE tiles, and since different layers are positioned next to each other, the theoretical maximum number of supported layers is equal to _𝑇𝑛_ , the number of columns in the AIE array on a given ACAP board, and this only for _𝐵_ = 1. In contrast, frameworks that support the mapping of various layers to the same accelerators have no such theoretical maximum. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

17 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

Table 3. Realistic MLP and Deepsets workloads used. 

|Model|Input|# Nodes per Layer|
|---|---|---|
|JSC-M|64×16|[64, 32, 32, 32, 5]|
|JSC-XL|64×16|[128, 64, 64, 64, 5]|
|JSC-XL-d|64×16|[128, 128, 64, 64, 64, 64, 64, 5]|
|Deepsets-32|32×21|phi:[32, 32, 32], rho:[32, 10]|
|Deepsets-64|64×21|phi:[64, 64, 64], rho:[64, 10]|
|Deepsets-32-d|32×21|phi:[32, 32, 32, 32, 32], rho:[32, 10]|
|Deepsets-64-d|64×21|phi:[64, 64, 64, 64, 64], rho:[64, 10]|
|FPGA-only (HLS4ML)|SSR|SSR (µ-TUNA mapping)<br>AIE4ML|
|AIE4ML (µ-TUNA mapping)<br>6.2<br>13|25|µ-TUNA DMA**(ours)**<br>µ-TUNA Cascade**(ours)**|
|Fig. 10. Late|ncy com|parison on realistic workloads|



For the AIE4ML group, by default AIE4ML always assigns one AIE for each layer; hence the latency is generally speaking long. When AIE4ML is used with µ-TUNA mapping (with more AIEs assigned per layer), the performance improves, but still the latency is longer than that for µ- TUNA due to the inefficient inter-layer communication. 

When considering a 1- _𝜇_ s latency budget, µ-TUNA supports _>_ 12 layers of size 32 MMs, or _>_ 4 layers of size 64 MMs. One major contributor to the total latency for µ-TUNA is the DMA communication before the first layer and after the last layer. For example, in the 64<sup>3</sup> _𝐿_ 8 scenario, the total latency is 1.21 _𝜇_ s, of which the DMA takes 0.3 _𝜇_ s, or roughly 25% of the end-to-end latency. On the other hand, the baselines can support only up to eight layers of size 32 MMs, and two layers of size 64 MMs. 

## **6.4 Comparison on Realistic Workloads** 

We also evaluate µ-TUNA on realistic MLP- and DeepSets-based models and compare with existing works. The model details are as shown in Table 3. As AIE-ML does not support global aggregation, the corresponding DeepSets performance is omitted. µ-TUNA reaches 1.83×, 3.75×, 18.33×, and 2.09× latency reduction over the HLS4ML, SSR, AIE4ML, and µ-TUNA DMA designs, and 2.42×, 2.47× over SSR and AIE4ML with µ-TUNA mapping. The higher gain on realistic over synthetic MLP workloads is because (1) the realistic MLPs usually have more layers, (2) the realistic MLPs typically have a smaller number of nodes in the last layer, which decreases the output DMA latency. Among all 7 realistic workloads, µ-TUNA reaches the 1 _𝜇_ s latency for 6 of them, with the DeepSets-64-d taking 1.1 _𝜇_ s. HLS4ML can achieve this latency budget in the smallest 3 workloads, µ-TUNA DMA achieves in 2 of them, and SSR and AIE4ML cannot reach this target. 

## **6.5 Global Aggregation Latency** 

The latency of the global aggregation layer with different shapes and AIE numbers is shown in Table 4. As there is no implementation for the global aggregation layer in existing frameworks, an 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

18 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

Table 4. Latency of different global aggregation layers. 

|Input|#AIE|Baseline|Ours|Speedup|
|---|---|---|---|---|
|32×32|4|373|66|5.65×|
|32×64|4|760|72|10.56×|
|64×32|8|397|139|2.86×|
|64×64|8|834|145|5.75×|
|measured|GAMA|SSR<br>Esti.|Esti.|µ-TUNA Esti.**(ours)**|
||Measur|ed (+BR)|µ-TUNA Es|ti. (+BR)**(ours)**|



Fig. 11. Single AIE measured latency and estimated latency from different performance models. The models indicated with +BR add a bias term and a ReLU activation to the baseline MM. The latency is normalized to the measured value, separately for the workflows with and without bias and ReLU. 

in-house baseline is provided. In this baseline, the inter-kernel connection is the same as our MACbased implementation; within each AIE kernel, to compute the reduction, we use the extract() API to get each row in the output block, then use aie::add to reduce different rows, and the result is placed in an accumulator register using insert(), which is then sent to the downstream AIEs. This baseline implementation will incur a large amount of vector movement operations in the compiled instruction sequence, which cannot be executed asynchronously. As a result, the single-kernel operation takes dominance, and the latency increases strongly with larger matrices per AIE tile, and increases slightly with more AIE tiles being used. Compared with the baseline, µ-TUNA’s MAC-based approach uses only one MAC operation for computation, reaching a speedup factor of at least 2.8× compared to the baseline. The main latency comes from the memory and cascade overhead, and hence increases with more AIEs used. 

## **6.6 Latency Estimation Model Effectiveness** 

Figure 11 shows the normalized measured and estimated latency for different single AIE workloads. Two subclusters under the same shape represent the latency without and with bias and ReLU, respectively. We choose the performance model from state-of-the-art accelerators, i.e., GAMA and SSR, as the baselines. As shown in the figure, GAMA uses the theoretical cycle number and is thus over-optimistic; SSR uses profile-based parameters to quantify the latency, which work well in larger workloads and within an AIE array, but is over-pessimistic for small workloads. For single AIE workloads, µ-TUNA achieves 1.1% average error for workloads without bias+ReLU and 4.6% for all workloads. In contrast, the GAMA and SSR achieve 25.5% and 72.3%, respectively<sup>6</sup> . 

Specifically, to enable agile exploration in the hardware-software co-design process, we illustrate the effectiveness of the performance model in the DeepSets model we target, as shown in Figure 12. In total 153 different DeepSets design points are tested, differing from each other in the number of nodes per layer and the data type. In addition, for the INT8 model we also vary the number of layers to create more design points. The performance model shows a high accuracy over a large latency range, with 2.94% mean absolute percentage error (MAPE). The MAPE for INT4, INT8, 

> 6Since these comparisons are performed for single AIE workloads, they are independent of the mapping strategy of the different frameworks and are performed with respect to the same measured value. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

19 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 



<!-- Start of picture text -->
2.5 INT4 (n=23)<br>INT8 (n=87)<br>INT16 (n=14)<br>BF16 (n=17)<br>2 FP32 (n=12)<br>Ideal: y = x<br>1.5<br>Measured > 2.5 μs  (n=10)<br>10<br>1<br>7.5<br>0.5 5<br>2.5<br>2.5 5 7.5 10<br>Measured latency (μs)<br>0<br>0 0.5 1 1.5 2 2.5<br>Measured latency (μs)<br>Estimated latency (μs)<br>Estimated (μs)<br><!-- End of picture text -->

Fig. 12. Measured latency vs. estimated latency for different DeepSets model variants. 

INT16, BF16 and FP32 are 5.73%, 2.68%, 2.94%, 1.82% and 1.16%, respectively. Moreover, the overall maximum relative error is 23.3%. This demonstrates the accuracy of the performance model across different model shapes and data types, and validates the usage of the performance model for large search spaces in the software-side optimization (as discussed in Sec. 7), followed by the compilation and latency measurement (for verification) of a relatively small number of best design points. This speeds up and simplifies the design space exploration on the software side significantly. 

## **7 HARDWARE-SOFTWARE CO-DESIGN** 

In this section, we discuss the latency-performance tradeoffs and optimizations from the side of the software design of the neural network for jet tagging, performed in symbiosis with the hardware innovations discussed in the previous sections. 

## **7.1 Benchmark and baseline** 

As a benchmark jet tagging algorithm to compare our results against, we use ParT (or ParticleTransformer in full) [38]. This is a transformer-based architecture, and is the current state-of-theart jet tagger in CMS for offline applications, where maximum classification performance is the goal and latency is less of a concern. For training and evaluation, we use the JetClass dataset [37]. This dataset consists of 125M simulated jets, equally divided over 10 classes. We mostly focus on three of those classes, namely Hbb (i.e. _𝐻_ → _𝑏𝑏_<sup>¯</sup> ), Hcc (i.e. _𝐻_ → _𝑐𝑐_ ¯) and QCD, and in particular the classification performance for Hbb versus QCD and Hcc versus QCD (as outlined in more detail in Sec. 3.1). 

As the ParT model contains operations for which there is currently no implementation on AIEs, it cannot be evaluated on the ACAP directly. Hence, we design a minimal baseline model that is executable on the AMD Versal VEK280 used in this work, to compare our improvements against. The baseline model consists of a DeepSets architecture of 3 _𝜙_ layers of size 64, 2 _𝜌_ layers of size 32, and an output layer of size 10. This specific architecture was chosen because it nearly saturates the ACAP, and gives a good performance-vs-size tradeoff, as shown in Sec. 7.4. The model is trained and evaluated on the same datasets (and using the same set of input features and output classes) as the ParT model. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

20 



<!-- Start of picture text -->
10 7<br>Hbb vs QCD<br>Hcc vs QCD ParT 10 6<br>10 4<br>10 5<br>10 4<br>Baseline 10 3<br>DeepSets<br>Target<br>10 2<br>10 1 12.5 µs<br>CPU: AMD EPYC 9684X<br>10 3 10 0 GPU: NVIDIA A40<br>ACAP: AMD Versal ACAP VEK280<br>1 10 100 1000<br>Batch size<br>500 1000 2000 5000 10000 20000 NA ParTCPU, 1 core, PyTorch Baseline DeepSetsCPU, 1 core, ONNX Runtime<br>Latency [ns] GPU, TensorRT GPU, TensorRT<br>ACAP<br>Latency per batch [µs]<br>Background rejection at 50% signal efficiency<br><!-- End of picture text -->

Fig. 13. Comparison between the ParT benchmark and the baseline DeepSets model. Left: classification performance for Hbb vs. QCD (circles) and Hcc vs. QCD (squares) versus inference latency on the ACAP. The latter quantity cannot currently be evaluated for the ParT model as the required operations are not implemented, and hence is set apart as NA. The tentative target of 1 µs is also indicated in the figure. Right: inference latency on various hardware platforms (CPU, GPU and the ACAP) as a function of batch size. The error bands range from the minimum to the 99-percentile value for each measurement point. 

A comparison between the benchmark ParT model and the baseline DeepSets model in terms of both latency and classification performance is shown in Fig. 13. As expected, the much smaller DeepSets baseline model has a shorter inference time on CPU or GPU compared to ParT. This comes however at the cost of a degraded classification performance, while at the same time the latency, even on the ACAP, is still large compared to the target of around 1 microsecond. In the following paragraphs, we explore various techniques to improve the latency-classification tradeoff. We maximize the classification performance under the constraints of having a model that is executable on the AMD Versal VEK280 with a total latency<sup>7</sup> under 1 µs. We express the classification performance in terms of QCD background rejection rate at 50% Hbb and Hcc signal efficiency, as this metric translates directly to the trigger rate which needs to be kept within reasonable limits. 

## **7.2 Quantization** 

A first aspect to optimize is the data type, and level of precision in the computations. Smaller data types allow faster VMAC operations (or alternatively, allow more VMAC operations to be performed in the same time), but, on the other hand, might degrade the classification performance by reducing the effective resolution and dynamic range of the input features and intermediate operations. Several data quantization schemes are considered. Figure 14 shows the classification performance and latency of a set of models trained and evaluated with different levels of data quantization. The data type INT8 is found to reduce the classification performance of the network only mildly (as compared to the default FP32) while providing a significant speedup, and is chosen as the best compromise. 

> 7In this entire section, unless mentioned otherwise, the latency of the models on the ACAP is calculated using the latency estimation method discussed in Sec. 5.1. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

21 



<!-- Start of picture text -->
1.0<br>10 0 Hbb vs QCD<br>10 0.81<br>10 2<br>10 0.63 1.0 INT8 BF16 INT16 FP32FP32<br>100.4 0 Hcc vs QCD INT8 BF16 INT16<br>0.8<br>10 1<br>0.2<br>10 2 0.6<br>0.0 0.0 0.2 0.4 0.6 0.8 1.0<br>10 4 0.4<br>0.2<br>10 3 INT4 Hbb vs QCD<br>INT4 Hcc vs QCD<br>NA<br>10 3 10 4<br>FP32 BF16 INT16 INT8 INT4 INT2 Latency (ns)<br>0.94 0.92 0.9<br>0.08<br>0.001<br>1 0.99 0.95<br>0.05<br>0.003<br>9012<br>1824<br>1381<br>822 773<br>(relative to FP32)<br>Background rejection at 50% signal efficiency<br>(relative to FP32)<br>Latency (ns)<br>Background rejection at 50% signal efficiency<br><!-- End of picture text -->

Fig. 14. Classification performance (in terms of background rejection at a fixed signal efficiency working point) and latency of a set of DeepSets algorithms trained and evaluated with different data quantization levels. Left, upper panel: Hbb (signal) vs QCD (background); left, middle panel: Hcc (signal) vs QCD (background); left, lower panel: latency. Right: the same information, displayed in the form of classification-vs-latency tradeoff curves. The INT2 data type is currently not supported, so its latency cannot be estimated; in any case, its classification performance is too low to be a viable candidate. The INT8 data type is seen to show a large speedup at the cost of only a mild reduction in classification performance (with respect to the FP32 baseline), and is used in the remainder of this work. 

## **7.3 Input features and model dimension** 

Each training or evaluation instance is a matrix of size _𝑁_ part × _𝑁_ feat, where _𝑁_ feat is the number of features per particle and _𝑁_ part is the number of particles per jet. The benchmark ParT model is trained with up to 128 particles per jet<sup>8</sup> , but most jets contain fewer than 128 particles. Hence, we explore if this number can be re-optimized for our purpose to significantly reduce the latency while not degrading the classification performance too much. The number of features per particle was not re-optimized in this work, as it is already much smaller than the number of particles per jet and the model dimensions. 

Figure 15 (left) shows the classification performance and latency of a set of models trained and evaluated with different maximum numbers of particles per jet (and for different quantization levels). We find that using up to 64 particles per jet (instead of 128) does not significantly reduce the classification performance of the network, while providing a modest gain in inference time. Reducing the number of particles further does not give further speedups, until the threshold of 32 particles per jet is reached. However, for that value, the classification performance starts to reduce with respect to the model with 128 or 64 particles per jet. Hence we keep 64 particles per jet as optimal compromise. 

The latency thresholds as a function of the number of particles per jet can be understood in terms of the AIE array architecture. As all elementary blocks have a _𝐵𝑀_ dimension of four, and the i loop (i.e. the loop over the _𝑀_ dimension, the number of particles per jet) is unrolled by two, each row of AIEs can handle eight particles in one iteration based on the mapping described in Section 4. 

> 8Meaning in practice that the collection is clipped to 128 if there are more particles in the jet, and zero-padded (and masked) to 128 if there are fewer. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

22 

Since the VEK280 platform used in this work has eight rows of AIEs, this configuration can be supported up to 64 particles per jet in one iteration. When the number of particles is higher, at least one row of AIEs will be assigned a block of _𝑀 >_ 8 and thus needs to iterate more, increasing the overall latency. When the number of particles is smaller, some AIE rows may remain idle without affecting the latency, until the threshold of 32 is reached, where assigning blocks of _𝑀_ = 4 instead of _𝑀_ = 8 to each AIE tile provides a further speedup. 

In a similar way, we tune the model dimension, defined here as the number of nodes per _𝜙_ and _𝜌_ layer (where this number is kept to be the same for all layers). The result is shown in Fig. 15 (right). We find that both the classification performance and latency depend on the model dimension in a very similar way as on the number of particles per jet, and the value of 64 gives the best compromise for the same reasons. However, this latter result is not used as the final model architecture, as we perform a more general and extensive architecture scan in the next paragraph. 

## **7.4 Model architecture** 

In extension of tuning the model dimension size as in the previous paragraph, we investigate different DeepSets architectures, varying in the size and the number of the _𝜙_ - and _𝜌_ -layers. The result is shown in Figure 16 in terms of classification performance, latency, and total number of model parameters. This systematic scan over network architectures reveals the space of optimal solutions to the classification performance versus latency tradeoff, in the form of the contour enveloping the point cloud on the highest-performance-at-fixed-latency side (or equivalently on the lowest-latency-at-fixed-performance side). Depending on the specific application, e.g. required background suppression or fixed latency constraints, a specific point on this contour can be chosen. All models in this scan are trained with INT8 quantization. 

For our purposes, the architecture giving the best balance between latency and classification performance (indicated with a red circle in Fig. 16) is a five-layer DeepSets model with 3 _𝜙_ layers of size 64, 2 _𝜌_ layers of size 32 and one (fixed) output layer of size 10. 

We observe that the total number of parameters in the model, while correlated with the classification performance, is not a sufficiently accurate proxy for it. There are numerous examples of models with relatively high parameter count that perform significantly worse than their counterparts with fewer total parameters. The details of the shape of these (comparatively small) networks have a strong impact on their classification performance in non-trivial ways. The same holds for the latency, where we find examples of smaller networks with longer inference times than their larger counterparts, depending on how efficiently the data flow can be mapped to the AIE array. Hence, an accurate latency estimation procedure, such as the one outlined in Sec. 5.1 is of vital importance for these studies. 

## **7.5 Knowledge distillation** 

We employ knowledge distillation (KD) [26] as a technique to boost the classification performance of the network, while not impacting the inference latency. The student model consists of the optimal DeepSets architecture found in Sec. 7.4; as the teacher model we use the ParT benchmark. The results are shown in Fig. 17 

To combine the knowledge distillation procedure, which inherently uses the benchmark ParT model in FP32 precision as the teacher model, with the requirement of having the the final model employing the INT8 data type (as follows from Sec. 7.2), a two-stage procedure is used where the model is first pretrained to convergence in FP32 precision with knowledge distillation. This model is then finetuned (with a 10x lower learning rate) with quantization-aware training (QAT) to INT8 precision [28]. This procedure outperformed QAT with no knowledge distillation in pretraining and is within 5% of the corresponding FP32 precision model performance, as seen in Figure 17. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

23 



<!-- Start of picture text -->
Background rejection and inference time versus input size Background rejection and inference time versus model dimension<br>Used in this work 1<br>1 0.7<br>0.5<br>0.7<br>0.3<br>0.5<br>0.2<br>Hbb / Hcc vs QCD (FP32) Hbb / Hcc vs QCD (FP32)<br>0.3 Hbb / Hcc vs QCD (BF16 QAT) Hbb / Hcc vs QCD (INT16 QAT) 0.1 Hbb / Hcc vs  Hbb / Hcc vs QCD (INT16 QAT) QCD (BF16 QAT)<br>0.2 Hbb / Hcc vs QCD (INT8 QAT) 0.07 Hbb / Hcc vs QCD (INT8 QAT)<br>Hbb / Hcc vs QCD (INT4 QAT) 0.05 Hbb / Hcc vs QCD (INT4 QAT)<br>10000<br>10000 7000<br>7000 5000<br>5000 3000<br>3000 2000<br>2000 1000<br>1000700 700500<br>8 16 24 32 40 48 56 64 72 80 88 96 104 112 120 128 8 1624324048566472808896104112120128 144 160 176 192 208 224 240 256<br>Number of particles per jet Model dimension dmodel<br>Background rejection versus inference time across input size Background rejection versus inference time across model dimension<br>Used in this work 1<br>0.7<br>1<br>0.5<br>0.7<br>0.3<br>0.5<br>0.2<br>0.3<br>0.1<br>Hbb / Hcc vs QCD (FP32) Hbb / Hcc vs QCD (FP32)<br>Hbb / Hcc vs QCD (BF16 QAT) 0.07 Hbb / Hcc vs QCD (BF16 QAT)<br>0.2 Hbb / Hcc vs QCD (INT16 QAT) Hbb / Hcc vs QCD (INT16 QAT)<br>Hbb / Hcc vs QCD (INT8 QAT)Hbb / Hcc vs QCD (INT4 QAT) 0.05 Hbb / Hcc vs Hbb / Hcc vs QCD (INT4 QAT)QCD (INT8 QAT)<br>800 1000 2000 3000 5000 7000 10000 500 700 1000 2000 3000 5000 7000 NA<br>Latency [ns] Latency [ns]<br>(relative to largest FP32 model) (relative to largest FP32 model)<br>Background rejection at 50% signal efficiency Background rejection at 50% signal efficiency<br>Latency [ns] Latency [ns]<br>(relative to largest FP32 model) (relative to largest FP32 model)<br>Background rejection at 50% signal efficiency Background rejection at 50% signal efficiency<br><!-- End of picture text -->

Fig. 15. Classification performance of a set of DeepSets jet tagging algorithms trained and evaluated with different numbers of particles per jet (left) and with a different model dimension (right). The model dimension is defined as the number of nodes in each layer of the network (restricted to be the same in every layer for this scan). The upper row shows how the classification performance and latency vary as a function of the variable being scanned over; the lower row shows the optimal-compromise contours, defined as the collection of points with the best classification performance for each latency value. In each case, different quantization levels are studied. The background rejection for both Hbb vs QCD and Hcc vs QCD are reported relative to the ones for the largest model (i.e. the model with the largest number of particles per jet, and with the largest model dimension respectively) with full precision (FP32). For the number of particles per jet, the optimal compromise used in this work in indicated by the vertical dashed line. Models for which no latency is displayed are those too big to fit on the ACAP. 

## **7.6 Results** 

To conclude the hardware-software co-design, we summarize the results of the preceding paragraphs in Fig. 18. In this figure, we compare the ParT benchmark model and the baseline DeepSets architecture (both of which were introduced in Sec. 7.1) to the optimized model using the techniques in the preceding paragraphs. In particular, this model uses an optimized data type (INT8, input dimension (64 particles per jet, Sec. 7.3), architecture (Sec. 7.4) and knowledge distillation using ParT as the teacher model (Sec. 7.5). 

The optimized model achieves the same (or even slightly improved) classification performance as the baseline model, while the latency is reduced by a factor of about 15 and meets the 1 µs target. At the same time, more work is needed to bring the classification performance at the level of the 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

24 

## Background rejection versus inference time across architectures 



<!-- Start of picture text -->
2 Hbb vs QCD 200k<br>1<br>0.5 100k<br>0.2<br>50k<br>0.1<br>0.05<br>20k<br>2 Hcc vs QCD<br>10k<br>1<br>0.5<br>5k<br>0.2<br>0.1<br>2k<br>0.05<br>400 800 1200 1600 2000 NA<br>Latency [ns]<br>16. Classification performance versus inference time for a set of DeepSets architectures. Each<br>represents a distinct DeepSets architecture, differing from the others in the number and size of the  𝜙 and<br>layers. The color scale represents the total number of parameters in each of the models. The red dashed line<br>forms the space of optimal solutions in this multi-objective optimization problem, indicating the classification<br>performance versus latency tradeoff. The optimal architecture for this work is indicated with a red contour,<br>providing maximum classification performance while staying below the target latency of 1 microsecond.<br>Hbb vs QCD Hcc vs QCD<br>No KD (FP32)<br>No KD (INT8)  0.95  0.95<br>With KD (FP32)  1.04  1.03<br>With KD (INT8)  1.01  0.98<br>0.0 0.2 0.4 0.6 0.8 1.0 1.2 0.0 0.2 0.4 0.6 0.8 1.0 1.2<br>Background rejection at 50% signal efficiency<br>(relative to no KD FP32)<br>(relative to optimal compromise) Number of model parameters<br>Background rejection at 50% signal efficiency<br><!-- End of picture text -->

Fig. 16. Classification performance versus inference time for a set of DeepSets architectures. Each dot represents a distinct DeepSets architecture, differing from the others in the number and size of the _𝜙_ and _𝜌_ layers. The color scale represents the total number of parameters in each of the models. The red dashed line forms the space of optimal solutions in this multi-objective optimization problem, indicating the classification performance versus latency tradeoff. The optimal architecture for this work is indicated with a red contour, providing maximum classification performance while staying below the target latency of 1 microsecond. 

Fig. 17. Effect of knowledge distillation (KD) on the model performance for Hbb vs QCD (left) and Hcc vs QCD (right). The following models are compared (from top to bottom): no KD in FP32 precision (used as a reference), no KD with QAT to INT8 precision, with KD in FP32 precision, with KD and QAT to INT8 precision. 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

25 



<!-- Start of picture text -->
10 7<br>Hbb vs QCD<br>Hcc vs QCD ParT 10 6<br>10 4<br>10 5<br>10 4<br>Optimized Baseline 10 3<br>DeepSets DeepSets<br>10 2<br>10 1 12.5 µs<br>CPU: AMD EPYC 9684X<br>10 3 10 0 GPU: NVIDIA A40<br>0.84 µs ACAP: AMD Versal ACAP VEK280<br>1 10 100 1000<br>Batch size<br>500 1000 2000 5000 10000 20000 NA ParTCPU, 1 core, PyTorch Baseline DeepSetsCPU, 1 core, ONNX Runtime Optimized DeepSetsCPU, 1 core, ONNX Runtime<br>Latency [ns] GPU, TensorRT GPU, TensorRT GPU, TensorRT<br>ACAP ACAP<br>Latency per batch [µs]<br>Background rejection at 50% signal efficiency<br><!-- End of picture text -->

Fig. 18. Summary of the hardware-software co-design studies. Left: classification performance for Hbb vs. QCD (circles) and Hcc vs. QCD (squares) versus inference latency on the ACAP. The ParT benchmark and the baseline DeepSets model were introduced in Sec. 7.1. The optimized model was developed in Sec. 7.2– 7.5. The inference latency of the ParT model cannot currently be evaluated on the ACAP as the required operations are not implemented, and hence is set apart as NA. The studies in this section show that the classification performance achieved by the baseline model can be maintained while greatly improving the inference time, by means of careful choices of model architecture, data type, and training strategy. Right: latency of the different models on various hardware platforms (CPU, GPU and the ACAP) as a function of batch size. The error bands range from the minimum to the 99-percentile value for each measurement point. 

benchmark ParT model within tight latency constraints. In Fig.18 (right), the inference time on different hardware platforms (CPU, GPU, and ACAP) is shown as a function of the batch size. On single-instance batches (the use case considered throughout this work), the ACAP implementation shows by far the lowest latency. Furthermore, it benefits the most from the optimization procedure. The massive parallelism of GPUs only competes at large batch sizes, making them unsuitable for ultra-fast single-instance (or small-batch) inference. 

In general, these studies show the importance of a strongly symbiotic hardware-software codesign approach, and the fruitful complementarity between domain-specific knowledge and finegrained hardware optimization. The knowledge of and experience with deep learning models for a specific task in high energy physics, namely jet flavor tagging, bring out potential avenues of improvements from the software side (data type, input features, architecture, training optimization, etc.); but only by incorporating considerations of the implementation on the hardware device can the impact of these design choices be fully investigated. Conversely, the specific requirements and deliverables from the software side drive the development of new hardware implementations. 

## **8 DISCUSSION AND CONCLUSION** 

This paper explores the usage of reconfigurable platforms with tensor cores, such as the AMD ACAP, for machine learning applications with ultra-fast, microsecond-scale, inference time requirements. We introduce a new framework, µ-TUNA, for implementing neural network inference on heterogeneous accelerators. µ-TUNA enables direct inter-layer communication between DNN layers on the AIE array, employs a 512-bit/cycle cascade connection, provides an overhead-aware performance model that adapts to different neural network layer sizes, and conducts a design space exploration to optimize end-to-end latency. At the time of writing, µ-TUNA supports MLP 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

26 

and DeepSets models with non-matrix-multiplication kernels, including bias, ReLU, and global aggregation on AIE. 

Evaluated on the AMD Versal VEK280, µ-TUNA achieves average latency reductions of 1.70×, 3.90×, and 7.60× over HLS4ML, SSR, and AIE4ML on feasible synthetic MLP designs. The corresponding speedups on realistic workloads are 1.83×, 3.75×, and 18.33×. Furthermore, the overhead-aware performance model achieves a mean absolute percentage error of 2.94% across 153 DeepSets designs, supporting systematic algorithm-hardware co-design procedures under stringent latency constraints. 

An example of such a co-design study is presented, where the improvements in ACAP utilization are applied to the problem of ultra-fast jet tagging in the trigger systems of high energy physics experiments. In symbiosis with the improvements on the hardware side, the balance between latency and classification performance is investigated in terms of data quantization type, input size, model architecture, and knowledge distillation. 

In this case study, we find that the optimized model achieves a factor of about 15 latency reduction, down to 840 ns, with no performance loss compared to a naive baseline implementation. At the same time, the stringent latency constraints, as well as the computation types currently supported on the AIEs, limit the size and the type of machine learning models that can be deployed effectively on the ACAP. Our best performing ultra-fast models show background rejection rates that are a factor of 4-6 lower than the much bigger transformer-based models used in settings with essentially no latency constraints, and more work is needed to bridge that gap. 

The techniques studied in this paper are applicable more widely. They show how µ-TUNA’s accurate and flexible modeling of the latency on the ACAP enables a systematic exploration of the network design space. Depending on the specific application and its constraints (e.g. inference latency _<_ 1 µs), the best model can be selected from this systematic search. 

## **REFERENCES** 

- [1] Hamdy Abdelkhalik, Yehia Arafa, Nandakishore Santhi, and Abdel-Hameed A. Badawy. 2022. Demystifying the Nvidia Ampere Architecture through Microbenchmarking and Instruction-level Analysis. In _2022 IEEE High Performance Extreme Computing Conference (HPEC)_ . 1–8. https://doi.org/10.1109/HPEC55821.2022.9926299 

- [2] O. Aberle, I. Béjar Alonso, O. Brüning, P. Fessia, L. Rossi, L. Tavian, and M. Zerlauth (Eds.). 2020. _High-Luminosity Large Hadron Collider (HL-LHC): Technical design report_ . CERN Yellow Reports: Monographs, Vol. 10/2020. CERN, Geneva. https://doi.org/10.23731/CYRM-2020-0010 

- [3] AMD. 2025. AI Engine API User Guide. [https://download.amd.com/docnav/aiengine/xilinx2024_1/aiengine_api/aie_](https://download.amd.com/docnav/aiengine/xilinx2024_1/aiengine_api/aie_api/doc/index.html) [api/doc/index.html.](https://download.amd.com/docnav/aiengine/xilinx2024_1/aiengine_api/aie_api/doc/index.html) Last accessed January 10, 2026. 

- [4] AMD. 2025. AI Engine-ML Intrinsics User Guide. [https://download.amd.com/docnav/aiengine/xilinx2024_1/aiengine_](https://download.amd.com/docnav/aiengine/xilinx2024_1/aiengine_ml_intrinsics/intrinsics/index.html) [ml_intrinsics/intrinsics/index.html.](https://download.amd.com/docnav/aiengine/xilinx2024_1/aiengine_ml_intrinsics/intrinsics/index.html) Last accessed January 10, 2026. 

- [5] AMD. 2026. Input and Output Buffers. [https://docs.amd.com/r/en-US/ug1079-ai-engine-kernel-coding/Input-and-](https://docs.amd.com/r/en-US/ug1079-ai-engine-kernel-coding/Input-and-Output-Buffers) [Output-Buffers.](https://docs.amd.com/r/en-US/ug1079-ai-engine-kernel-coding/Input-and-Output-Buffers) Last accessed October 10, 2026. 

- [6] Marta Andronic and George A. Constantinides. 2023. PolyLUT: Learning Piecewise Polynomials for Ultra-Low Latency FPGA LUT-based Inference. In _2023 International Conference on Field Programmable Technology (ICFPT)_ . 60–68. https://doi.org/10.1109/ICFPT59805.2023.00012 

- [7] ATLAS Collaboration. 2008. The ATLAS Experiment at the CERN Large Hadron Collider. _JINST_ 3, 08 (8 2008), S08003. https://doi.org/10.1088/1748-0221/3/08/S08003 

- [8] ATLAS Collaboration. 2020. Operation of the ATLAS trigger system in Run 2. _JINST_ 15, 10 (2020), P10004. [https:](https://doi.org/10.1088/1748-0221/15/10/P10004) [//doi.org/10.1088/1748-0221/15/10/P10004 arXiv:2007.12539 [physics.ins-det]](https://doi.org/10.1088/1748-0221/15/10/P10004) 

- [9] ATLAS Collaboration. 2021. Configuration and performance of the ATLAS _𝑏_ -jet triggers in Run 2. _Eur. Phys. J. C_ 81, 12 (2021), 1087. [https://doi.org/10.1140/epjc/s10052-021-09775-5 arXiv:2106.03584 [hep-ex]](https://doi.org/10.1140/epjc/s10052-021-09775-5) 

- [10] ATLAS Collaboration. 2023. Fast b-tagging at the high-level trigger of the ATLAS experiment in LHC Run 3. _JINST_ 18, 11 (2023), P11006. [https://doi.org/10.1088/1748-0221/18/11/P11006 arXiv:2306.09738 [hep-ex]](https://doi.org/10.1088/1748-0221/18/11/P11006) 

- [11] Alan Tendler Leibel Bacellar, Zachary Susskind, Mauricio Breternitz Jr, Eugene John, Lizy Kurian John, Priscila Machado Vieira Lima, and Felipe M.G. França. 2024. Differentiable Weightless Neural Networks. In _Proceedings of the 41st International Conference on Machine Learning (Proceedings of Machine Learning Research, Vol. 235)_ , Ruslan 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

27 

   - Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp (Eds.). PMLR, 2277–2295. https://proceedings.mlr.press/v235/bacellar24a.html 

- [12] CMS Collaboration. 2008. The CMS experiment at the CERN LHC. _JINST_ 3, 08 (8 2008), S08004. [https://doi.org/10.](https://doi.org/10.1088/1748-0221/3/08/S08004) [1088/1748-0221/3/08/S08004](https://doi.org/10.1088/1748-0221/3/08/S08004) 

- [13] CMS Collaboration. 2017. The CMS trigger system. _JINST_ 12, 01 (2017), P01020. [https://doi.org/10.1088/1748-](https://doi.org/10.1088/1748-0221/12/01/P01020) [0221/12/01/P01020 arXiv:1609.02366 [physics.ins-det]](https://doi.org/10.1088/1748-0221/12/01/P01020) 

- [14] CMS Collaboration. 2020. Performance of the CMS Level-1 trigger in proton-proton collisions at<sup>~~√~~</sup> _<u>𝑠</u>_ = 13 TeV. _JINST_ 15, 10 (2020), P10017. [https://doi.org/10.1088/1748-0221/15/10/P10017 arXiv:2006.10165 [hep-ex]](https://doi.org/10.1088/1748-0221/15/10/P10017) 

- [15] CMS Collaboration. 2023. Efficiency of the ParticleNet b-tagging algorithm used in the CMS High-Level Trigger in 2022 and 2023. https://cds.cern.ch/record/2881092 

- [16] CMS Collaboration. 2024. 2024 Data Collected with AXOL1TL Anomaly Detection at the CMS Level-1 Trigger. https://cds.cern.ch/record/2904695 

- [17] CMS Collaboration. 2024. A unified approach for jet tagging in Run 3 at<sup>~~√~~</sup> _<u>𝑠</u>_ <u>=13.6 TeV in CMS.</u> [https://cds.cern.ch/](https://cds.cern.ch/record/2904702) [record/2904702](https://cds.cern.ch/record/2904702) 

- [18] Dimitrios Danopoulos, Enrico Lupi, Chang Sun, Sebastian Dittmeier, Michael Kagan, Vladimir Loncar, and Maurizio Pierini. 2026. AIE4ML: An End-to-End Framework for Compiling Neural Networks for the Next Generation of AMD AI Engines. [arXiv:2512.15946 [cs.LG]](https://arxiv.org/abs/2512.15946) https://arxiv.org/abs/2512.15946 

- [19] Allison McCarn Deiana, Nhan Tran, Joshua Agar, Michaela Blott, Giuseppe Di Guglielmo, Javier Duarte, Philip Harris, Scott Hauck, Mia Liu, Mark S. Neubauer, Jennifer Ngadiuba, Seda Ogrenci-Memik, Maurizio Pierini, Thea Aarrestad, Steffen Bähr, Jürgen Becker, Anne-Sophie Berthold, Richard J. Bonventre, Tomás E. Müller Bravo, Markus Diefenthaler, Zhen Dong, Nick Fritzsche, Amir Gholami, Ekaterina Govorkova, Dongning Guo, Kyle J. Hazelwood, Christian Herwig, Babar Khan, Sehoon Kim, Thomas Klijnsma, Yaling Liu, Kin Ho Lo, Tri Nguyen, Gianantonio Pezzullo, Seyedramin Rasoulinezhad, Ryan A. Rivera, Kate Scholberg, Justin Selig, Sougata Sen, Dmitri Strukov, William Tang, Savannah Thais, Kai Lukas Unger, Ricardo Vilalta, Belina von Krosigk, Shen Wang, and Thomas K. Warburton. 2022. Applications and Techniques for Fast Machine Learning in Science. _Frontiers in Big Data_ Volume 5 - 2022 (2022). https://doi.org/10.3389/fdata.2022.787421 

- [20] Xiaodong Deng, Shijie Wang, Tianyi Gao, Jing Liu, Longjun Liu, and Nanning Zheng. 2024. Ama: An analytical approach to maximizing the efficiency of deep learning on versal ai engine. In _2024 34th International Conference on Field-Programmable Logic and Applications (FPL)_ . IEEE, 227–235. 

- [21] Peiyan Dong, Jinming Zhuang, Zhuoping Yang, Shixin Ji, Yanyu Li, Dongkuan Xu, Heng Huang, Jingtong Hu, Alex K Jones, Yiyu Shi, et al. 2024. EQ-ViT: Algorithm-hardware co-design for end-to-end acceleration of real-time vision transformer inference on Versal ACAP architecture. _IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems_ 43, 11 (2024), 3949–3960. 

- [22] Javier Duarte, Nhan Tran, Ben Hawks, Christian Herwig, Jules Muhizi, Shvetank Prakash, and Vijay Janapa Reddi. 2022. FastML Science Benchmarks: Accelerating Real-Time Scientific Edge Machine Learning. In _5th Conference on Machine Learning and Systems_ . [arXiv:2207.07958 [cs.LG]](https://arxiv.org/abs/2207.07958) 

- [23] Lyndon Evans and Philip Bryant. 2008. LHC Machine. _JINST_ 3, 08 (8 2008), S08001. [https://doi.org/10.1088/1748-](https://doi.org/10.1088/1748-0221/3/08/S08001) [0221/3/08/S08001](https://doi.org/10.1088/1748-0221/3/08/S08001) 

- [24] Abhijith Gandrakota. 2025. Realtime Anomaly Detection at the L1 Trigger of CMS Experiment. _PoS_ ICHEP2024 (2025), 1025. [https://doi.org/10.22323/1.476.1025 arXiv:2411.19506 [hep-ex]](https://doi.org/10.22323/1.476.1025) 

- [25] A. Hayrapetyan et al. 2024. Performance of the CMS high-level trigger during LHC Run 2. _JINST_ 19, 11 (2024), P11021. [https://doi.org/10.1088/1748-0221/19/11/P11021 arXiv:2410.17038 [physics.ins-det]](https://doi.org/10.1088/1748-0221/19/11/P11021) 

- [26] Geoffrey Hinton, Oriol Vinyals, and Jeff Dean. 2015. Distilling the Knowledge in a Neural Network. [arXiv:1503.02531 [stat.ML]](https://arxiv.org/abs/1503.02531) https://arxiv.org/abs/1503.02531 

- [27] Erika Hunhoff, Joseph Melber, Kristof Denolf, Andra Bisca, Samuel Bayliss, Stephen Neuendorffer, Jeff Fifield, Jack Lo, Pranathi Vasireddy, Phil James-Roxby, and Eric Keller. 2025. Efficiency, Expressivity, and Extensibility in a Close-toMetal NPU Programming Interface. In _2025 IEEE 33rd Annual International Symposium on Field-Programmable Custom Computing Machines (FCCM)_ . 85–94. https://doi.org/10.1109/FCCM62733.2025.00043 

- [28] Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang, Andrew Howard, Hartwig Adam, and Dmitry Kalenichenko. 2018. Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference. In _Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)_ . 2704–2713. [arXiv:1712.05877 [cs.LG]](https://arxiv.org/abs/1712.05877) 

- [29] Patrick T. Komiske, Eric M. Metodiev, and Jesse Thaler. 2019. Energy Flow Networks: Deep Sets for Particle Jets. _JHEP_ 01 (2019), 121. [https://doi.org/10.1007/JHEP01(2019)121 arXiv:1810.05165 [hep-ph]](https://doi.org/10.1007/JHEP01%282019%29121) 

- [30] Lauri Laatu, Chang Sun, Arianna Cox, Abhijith Gandrakota, Benedikt Maier, Jennifer Ngadiuba, Zhiqiang Que, Wayne Luk, Maria Spiropulu, and Alexander Tapper. 2025. Sub-microsecond Transformers for Jet Tagging on FPGAs. (10 2025). [arXiv:2510.24784 [physics.ins-det]](https://arxiv.org/abs/2510.24784) 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

28 

- [31] Kaustubh Manohar Mhatre, Endri Taka, and Aman Arora. 2025. GAMA: High-Performance GEMM Acceleration on AMD Versal ML-Optimized AI Engines. In _2025 35th International Conference on Field-Programmable Logic and Applications (FPL)_ . IEEE, 323–331. [arXiv:2504.09688 [cs.AR]](https://arxiv.org/abs/2504.09688) 

- [32] Eric A. Moreno, Olmo Cerri, Javier M. Duarte, Harvey B. Newman, Thong Q. Nguyen, Avikar Periwal, Maurizio Pierini, Aidana Serikova, Maria Spiropulu, and Jean-Roch Vlimant. 2020. JEDI-net: a jet identification algorithm based on interaction networks. _Eur. Phys. J. C_ 80 (2020), 58. [https://doi.org/10.1140/epjc/s10052-020-7608-4 arXiv:1908.05318 [hep-ex]](https://doi.org/10.1140/epjc/s10052-020-7608-4) 

- [33] Eric A. Moreno, Thong Q. Nguyen, Jean-Roch Vlimant, Olmo Cerri, Harvey B. Newman, Avikar Periwal, Maria Spiropulu, Javier M. Duarte, and Maurizio Pierini. 2020. Interaction networks for the identification of boosted _𝐻_ → _𝑏𝑏_<sup>¯</sup> decays. _Phys. Rev. D_ 102 (2020), 012010. [https://doi.org/10.1103/PhysRevD.102.012010 arXiv:1909.12285 [hep-ex]](https://doi.org/10.1103/PhysRevD.102.012010) 

- [34] Patrick Odagiu, Zhiqiang Que, Javier Duarte, Johannes Haller, Gregor Kasieczka, Artur Lobanov, Vladimir Loncar, Wayne Luk, Jennifer Ngadiuba, Maurizio Pierini, et al. 2024. Ultrafast jet classification at the HL-LHC. _Mach. Learn.: Sci. Technol._ 5, 3 (2024), 035017. 

- [35] Ondrej Penc and the ATLAS Collaboration. 2024. _Phase-1 ATLAS Level-1 Trigger in Run-3_ . Technical Report. CERN, Geneva. https://doi.org/10.22323/1.476.0882 

- [36] Huilin Qu and Loukas Gouskos. 2020. Jet tagging via particle clouds. _Physical Review D_ 101, 5 (March 2020). https://doi.org/10.1103/physrevd.101.056019 

- [37] Huilin Qu, Congqiao Li, and Sitian Qian. 2022. _JetClass: A Large-Scale Dataset for Deep Learning in Jet Physics_ . https://doi.org/10.5281/zenodo.6619768 

- [38] Huilin Qu, Congqiao Li, and Sitian Qian. 2024. Particle Transformer for Jet Tagging. [arXiv:2202.03772 [hep-ph]](https://arxiv.org/abs/2202.03772) https://arxiv.org/abs/2202.03772 

- [39] Zhiqiang Que, Hongxiang Fan, Marcus Loo, He Li, Michaela Blott, Maurizio Pierini, Alexander Tapper, and Wayne Luk. 2024. LL-GNN: Low Latency Graph Neural Networks on FPGAs for High Energy Physics. _ACM Trans. Embed. Comput. Syst._ 23, 2, Article 28 (2024). [https://doi.org/10.1145/3640464 arXiv:2209.14065 [cs.LG]](https://doi.org/10.1145/3640464) 

- [40] Zhiqiang Que, Marcus Loo, Hongxiang Fan, Maurizio Pierini, Alexander Tapper, and Wayne Luk. 2022. Optimizing Graph Neural Networks for Jet Tagging in Particle Physics on FPGAs. In _2022 32nd International Conference on Field-Programmable Logic and Applications (FPL)_ . IEEE, 327–333. https://doi.org/10.1109/FPL57034.2022.00057 

- [41] Gavin P. Salam. 2010. Towards Jetography. _Eur. Phys. J. C_ 67 (2010), 637–686. [https://doi.org/10.1140/epjc/s10052-010-](https://doi.org/10.1140/epjc/s10052-010-1314-6) [1314-6 arXiv:0906.1833 [hep-ph]](https://doi.org/10.1140/epjc/s10052-010-1314-6) 

- [42] Jan-Frederik Schulte, Benjamin Ramhorst, Chang Sun, Jovan Mitrevski, Nicolò Ghielmetti, Enrico Lupi, Dimitrios Danopoulos, Vladimir Loncar, Javier Duarte, David Burnette, et al. 2025. hls4ml: A Flexible, Open-Source Platform for Deep Learning Acceleration on Reconfigurable Hardware. (12 2025). [arXiv:2512.01463 [cs.AR]](https://arxiv.org/abs/2512.01463) 

- [43] Chang Sun, Jennifer Ngadiuba, Maurizio Pierini, and Maria Spiropulu. 2025. Fast jet tagging with MLP-Mixers on FPGAs. _Mach. Learn.: Sci. Technol._ 6, 3 (8 2025), 035025. https://doi.org/10.1088/2632-2153/adf596 

- [44] Chang Sun, Zhiqiang Que, Thea Årrestad, Vladimir Loncar, Jennifer Ngadiuba, Wayne Luk, and Maria Spiropulu. 2024. HGQ: High Granularity Quantization for Real-time Neural Networks on FPGAs. In _The 2026 ACM/SIGDA International Symposium on Field Programmable Gate Arrays_ . [https://doi.org/10.1145/3748173.3779200 arXiv:2405.00645 [cs.LG]](https://doi.org/10.1145/3748173.3779200) 

- [45] Chang Sun, Zhiqiang Que, Vladimir Loncar, Wayne Luk, and Maria Spiropulu. 2026. da4ml: Distributed Arithmetic for Real-time Neural Networks on FPGAs. _ACM Trans. Reconfigurable Technol. Syst._ 19, 1, Article 13 (March 2026), 27 pages. https://doi.org/10.1145/3777387 

- [46] Endri Taka, Aman Arora, Kai-Chiang Wu, and Diana Marculescu. 2023. MaxEVA: Maximizing the Efficiency of Matrix Multiplication on Versal AI Engine. In _2023 International Conference on Field Programmable Technology (ICFPT)_ . 96–105. https://doi.org/10.1109/ICFPT59805.2023.00016 

- [47] Yaman Umuroglu, Yash Akhauri, Nicholas James Fraser, and Michaela Blott. 2020. LogicNets: Co-Designed Neural Networks and Circuits for Extreme-Throughput Applications. In _2020 30th International Conference on Field-Programmable Logic and Applications (FPL)_ . 291–297. https://doi.org/10.1109/FPL50879.2020.00055 

- [48] Carlo Varni. 2020. _Real-time flavour tagging selection in ATLAS_ . Technical Report. CERN, Geneva. [https://cds.cern.ch/](https://cds.cern.ch/record/2742657) [record/2742657](https://cds.cern.ch/record/2742657) 

- [49] Erwei Wang, James J. Davis, Peter Y. K. Cheung, and George A. Constantinides. 2019. LUTNet: Rethinking Inference in FPGA Soft Logic . In _2019 IEEE 27th Annual International Symposium on Field-Programmable Custom Computing Machines (FCCM)_ . IEEE Computer Society, Los Alamitos, CA, USA, 26–34. https://doi.org/10.1109/FCCM.2019.00014 

- [50] Jinming Zhuang, Jason Lau, Hanchen Ye, Zhuoping Yang, Yubo Du, Jack Lo, Kristof Denolf, Stephen Neuendorffer, Alex Jones, Jingtong Hu, Deming Chen, Jason Cong, and Peipei Zhou. 2023. CHARM: Composing Heterogeneous AcceleRators for Matrix Multiply on Versal ACAP Architecture. In _Proceedings of the 2023 ACM/SIGDA International Symposium on Field Programmable Gate Arrays_ (Monterey, CA, USA) _(FPGA ’23)_ . Association for Computing Machinery, New York, NY, USA, 153–164. 

- [51] Jinming Zhuang, Jason Lau, Hanchen Ye, Zhuoping Yang, Shixin Ji, Jack Lo, Kristof Denolf, Stephen Neuendorffer, Alex Jones, Jingtong Hu, Yiyu Shi, Deming Chen, Jason Cong, and Peipei Zhou. 2024. CHARM 2.0: Composing 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026. 

Algorithm-Hardware Co-Design on AMD ACAP for Ultrafast AI Inference for Particle Detectors 

29 

   - Heterogeneous Accelerators for Deep Learning on Versal ACAP Architecture. _ACM Trans. Reconfigurable Technol. Syst._ 17, 3, Article 51 (Sept. 2024), 31 pages. https://doi.org/10.1145/3686163 

- [52] Jinming Zhuang, Shaojie Xiang, Hongzheng Chen, Niansong Zhang, Zhuoping Yang, Tony Mao, Zhiru Zhang, and Peipei Zhou. 2024. ARIES: An Agile MLIR-Based Compilation Flow for Reconfigurable Devices with AI Engines. In _Proceedings of the 2025 ACM/SIGDA International Symposium on Field Programmable Gate Arrays (FPGA ’25)_ . 

- [53] Jinming Zhuang, Zhuoping Yang, Shixin Ji, Heng Huang, Alex K. Jones, Jingtong Hu, Yiyu Shi, and Peipei Zhou. 2024. SSR: Spatial Sequential Hybrid Architecture for Latency Throughput Tradeoff in Transformer Acceleration. In _Proceedings of the 2024 ACM/SIGDA International Symposium on Field Programmable Gate Arrays_ (Monterey, CA, USA) _(FPGA ’24)_ . Association for Computing Machinery, New York, NY, USA, 55–66. https://doi.org/10.1145/3626202.3637569 

- [54] Jinming Zhuang, Zhuoping Yang, and Peipei Zhou. 2023. Automm: Energy-efficient multi-data-type matrix multiply design on heterogeneous programmable system-on-chip. _arXiv preprint arXiv:2305.18698_ (2023). 

- [55] Jinming Zhuang, Zhuoping Yang, and Peipei Zhou. 2023. High Performance, Low Power Matrix Multiply Design on ACAP: from Architecture, Design Challenges and DSE Perspectives. In _2023 60th ACM/IEEE Design Automation Conference (DAC)_ . 1–6. https://doi.org/10.1109/DAC56929.2023.10247981 

ACM Trans. Des. Autom. Electron. Syst., Vol. 1, No. 1, Article . Publication date: December 2026.
