[Original](https://arxiv.org/pdf/2612.25465) · [PDF](neuro-code.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# From Code to Weights: LLM-Assisted Synthesis of Programmable Neural Circuits for Cloud Resource Management 

Moysis Symeonides<sup>a,∗</sup> 

_aDepartment of Computer Science, University of Cyprus, Nicosia, Cyprus_ 

## **Abstract** 

Recent advances in large language models (LLMs) and LLM agents raise the possibility of representing conventional algorithms as neural computations without training. In this paper, we investigate whether LLM agents can design neural architectures and program their numerical coefficients to reproduce deterministic cloud resource-management algorithms. Using three workload-placement algorithms of increasing complexity, we evaluate five LLM-assisted construction methods across two paradigms: Explicit Algorithmic Construction, which jointly constructs architectures and coefficients, and Weight-Space Synthesis, which separates architectural design from feedback-guided coefficient construction. Across 75 independent trials, Weight-Space Synthesis achieves higher success (45/45 versus 26/30) with lower agent execution time and output-token consumption. Another 45 numerical synthesis trials validate coefficient construction, while modifying only six coefficients adapts an existing circuit to additional placement constraints without architectural changes. The circuits reproduce reference algorithm execution across 900 scenarios and 88,500 state-transition checks. Profiling-guided architectural optimizations achieve median GPU-resident speedups of 1.71× and 1.54× for conflict- and capacity-constrained placement, respectively, and a 56.60× median reduction in peak incremental GPU memory under structured interference, compared with the original circuits. Although optimized conventional implementations remain competitive, neural circuits achieve end-to-end performance advantages in selected configurations. These findings demonstrate the potential of LLMs to encode, adapt, and optimize deterministic algorithms through fixed-weight neural architectures, opening opportunities to integrate conventional algorithms with learned capabilities within shared computational architectures. _Keywords:_ Cloud resource management, Weight-space synthesis, Neural circuit construction, Large language models **1. Introduction** efficient execution on accelerators [6, 7].fficient execution on accelerators [6, 7].cient execution on accelerators [6, 7].6, 7]., 7]. 7].]. Beyond conventional machine learning, neural architectures can also implement deCloud resource-management systems continuously make deterministic algorithms through fixed-weight neural computacisions about where workloads should run, which resources they tions, where numerical weights and biases are explicitly conshould receive, and which applications can safely share infrasstructed to encode algorithmic operations rather than learned tructure. These decisions must account for resource availability, from data [8, 9, 10, 11].8, 9, 10, 11]., 9, 10, 11]. 9, 10, 11]., 10, 11]. 10, 11]., 11]. 11].]. Representing conventional algorithms placement constraints, and heterogeneous performance characin this form offers opportunities beyond execution acceleration.ffers opportunities beyond execution acceleration.ers opportunities beyond execution acceleration. teristics. Large-scale cluster managers such as Borg demonAlgorithmic behavior can be encoded and adapted through strate the importance of efficient resource allocation under opnumerical coefficients, potentially enabling architectural reusefficients, potentially enabling architectural reusecients, potentially enabling architectural reuse erational constraints [1], while interference-aware scheduling across different algorithms and the deployment of algorithmicfferent algorithms and the deployment of algorithmicerent algorithms and the deployment of algorithmic and performance evaluation frameworks account for the perforvariants through weight updates rather than executable code mance implications of co-locating applications on heterogeneous modifications [9,9,, 12,, 13,, 14].]. More importantly, such represervers [2, 3, 4]. Although the quality of placement decisions sentations could facilitate the integration of deterministic comis fundamental to these systems, the computational cost of proputations into neural architectures and systems based on large ducing them also matters, particularly when resource managers language models (LLMs), combining learned capabilities with must evaluate multiple candidate configurations or independent explicitly programmed algorithmic behavior within shared comscheduling scenarios. Consequently, existing research has invesputational graphs [8, 15, 16].8, 15, 16]., 15, 16]. 15, 16]., 16]. 16].]. These opportunities raise a funtigated algorithmic and implementation optimizations to reduce damental question: _Can LLM agents construct and program_ the latency of centralized placement decisions [5]. _reusable fixed-weight neural architectures that reproduce exist-_ 

efficient execution on accelerators [6, 7].fficient execution on accelerators [6, 7].cient execution on accelerators [6, 7].6, 7]., 7]. 7].]. Beyond conventional machine learning, neural architectures can also implement deterministic algorithms through fixed-weight neural computations, where numerical weights and biases are explicitly constructed to encode algorithmic operations rather than learned from data [8, 9, 10, 11].8, 9, 10, 11]., 9, 10, 11]. 9, 10, 11]., 10, 11]. 10, 11]., 11]. 11].]. Representing conventional algorithms in this form offers opportunities beyond execution acceleration.ffers opportunities beyond execution acceleration.ers opportunities beyond execution acceleration. 

Algorithmic behavior can be encoded and adapted through numerical coefficients, potentially enabling architectural reusefficients, potentially enabling architectural reusecients, potentially enabling architectural reuse across different algorithms and the deployment of algorithmicfferent algorithms and the deployment of algorithmicerent algorithms and the deployment of algorithmic variants through weight updates rather than executable code modifications [9,9,, 12,, 13,, 14].]. More importantly, such representations could facilitate the integration of deterministic computations into neural architectures and systems based on large language models (LLMs), combining learned capabilities with explicitly programmed algorithmic behavior within shared computational graphs [8, 15, 16].8, 15, 16]., 15, 16]. 15, 16]., 16]. 16].]. These opportunities raise a fundamental question: _Can LLM agents construct and program reusable fixed-weight neural architectures that reproduce existing resource-management algorithms, preserve their execution semantics, and achieve competitive computational e_ ffi _ciency?_ 

Modern cloud infrastructures increasingly incorporate hardware accelerators designed for neural computation. Tensor-based execution frameworks provide mechanisms for parallel computation, batching, and computational graph compilation, enabling 

Existing research on neural algorithmic reasoning has primarily investigated learning computational procedures from examples and generalizing to unseen problem instances [15, 17]. In contrast, programmable neural architectures implement pre- 

> ∗Corresponding author _Email address:_ `msymeo03@ucy.ac.cy` (Moysis Symeonides) 

defined algorithms through explicitly constructed computational structures and numerical coefficients [9, 18]. Recent advances in weight-space programming further suggest that LLMs can automate aspects of this construction process [16, 12, 13, 19, 20]. However, the implications of different LLM-assisted construction strategies for algorithmic equivalence, coefficient-level programmability, and computational efficiency remain insufficiently understood, particularly for resource-management algorithms. 

Addressing this research gap involves several technical challenges arising from the nature of resource-management algorithms. Placement decisions are inherently stateful, as each assignment affects the feasibility and cost of subsequent decisions. Consequently, LLM agents must construct neural architectures and numerical weights that represent discrete comparisons, deterministic actions, conditional resource updates, and termination behavior. Moreover, constructions that are correct under exact arithmetic may fail under finite-precision execution or beyond their intended problem dimensions. Algorithmic correctness alone does not guarantee efficiency, as compact weight representations may require substantial tensor computations, while other overheads can offset hardware acceleration gains. 

In this work, we investigate five LLM-assisted methodologies for transforming deterministic cloud resource-management algorithms into fixed-weight neural circuits, organized into two paradigms: _Explicit Algorithmic Construction_ , which jointly constructs architectures and weights, and _Weight-Space Synthesis_ , which separates architectural construction from feedbackguided numerical synthesis. We further introduce profilingguided representation-aware architectural synthesis (S3-Opt) to reduce computational and memory overheads. As a case study, we consider three workload-placement algorithms of increasing complexity. All circuits are constructed without gradient-based training, evaluated against reference conventional implementations, and executed independently of the LLM agent at runtime. 

Our results show that separating architectural construction from feedback-guided weight synthesis improves reliability and reduces construction effort, succeeding in 45 of 45 trials versus 26 of 30 for Explicit Algorithmic Construction. Targeted coefficient modifications enable algorithmic adaptation without architectural changes, while independent correctness tests confirm equivalence with reference execution. Moreover, profilingguided architectural refinement achieves median speedups of 1.71× and 1.54× for conflict- and capacity-constrained placement, respectively, and reduces peak incremental GPU memory by a median factor of 56.60× under structured interference. These benefits depend on the input representation and execution platform. All artifacts are publicly available<sup>1</sup> . To this end, main contributions of this work are as follows: 

- We establish and systematically compare five LLMassisted methodologies for constructing fixed-weight neural circuits, organized into two paradigms: Explicit Algorithmic Construction and Weight-Space Synthesis. 

- We demonstrate feedback-guided synthesis and coefficient- 

> 1 `https://github.com/MosesSymeonidis/from-code-to-weights` 

level programmability, including the adaptation of algorithmic behavior without architectural modifications. 

- We provide an extensive empirical characterization of algorithmic equivalence, numerical robustness, and scalability through exact state-transition comparisons, synthetic and trace-driven scenarios, and targeted stress tests. 

- We introduce profiling-guided representation-aware architectural synthesis, demonstrating how architectural refinement can reduce computational and memory overheads and identifying the limitations of fixed-weight neural circuits relative to optimized conventional implementations. 

The remainder of this paper is organized as follows. Sec. 2 reviews related work, while Sec. 3 and 4 introduce the problem and placement algorithms. Sec. 5 presents our methodologies, followed by the experimental evaluation, discussion, and conclusions in Sec. 6, 7, and 8, respectively. 

## **2. Background and Related Work** 

This work combines cloud resource management, neural algorithmic reasoning, and LLM-assisted circuit synthesis, focusing on transforming algorithmic representations rather than improving scheduling policies. 

## _2.1. Resource Management and Learning-Based Scheduling_ 

Workload placement is fundamental to cloud resource management. For instance, Borg integrates admission control, scheduling, and resource management [1], while Firmament employs flow optimization and incremental computation to reduce scheduling latency [5]. Additionally, Paragon and Quasar account for hardware heterogeneity and workload interference [2, 3], while Gavel addresses workload-dependent performance across heterogeneous accelerators [21]. In parallel, machine learning has also been employed to construct scheduling policies. Decima uses reinforcement learning and neural representations of job dependency graphs to learn scheduling decisions [22]. Unlike learning-based scheduling approaches, _our work preserves existing placement policies and investigates alternative computational representations of their underlying algorithms._ 

## _2.2. Neural Reasoning_ & _Programmable Architectures_ 

Neural algorithmic reasoning investigates how neural architectures learn computational procedures and generalize to unseen inputs [15, 17]. However, learning from algorithmic traces does not guarantee exact equivalence, particularly for stateful algorithms requiring correct intermediate states and termination behavior. A complementary research direction investigates explicitly programmed neural computations. RASP expresses algorithms through transformer-oriented primitives [23], while Tracr compiles such programs into transformer parameters [8]. Giannou et al. demonstrate programmable looped transformers [9], while Back De Luca and Fountoulakis extend this direction to graph algorithms and numerical precision [18]. Beyond attention-based architectures, Liang et al. investigate looped 

2 

ReLU MLPs as programmable computers [11], while Hertrich and Sering demonstrate exact combinatorial computation using ReLU networks [10]. Building upon these directions, _we investigate LLM-assisted construction of fixed-weight attention-based, MLP-based, and domain-specific recurrent circuits, examining both their algorithmic equivalence and the computational implications of their underlying representations_ . 

## _3.1. Conventional and Neural Execution_ 

Let _x_ ∈X denote a problem instance and A the reference algorithm. For example, in workload placement, _x_ may describe a set of workloads, available hosts, resource requirements, and placement constraints. The execution of a deterministic algorithm can be expressed as a sequence of state transitions: 



<!-- Start of picture text -->
s 0 = I ( x ), st +1 = A( st ,  x ), (1)<br><!-- End of picture text -->

## _2.3. LLM-Assisted Synthesis and Weight-Space Programming_ 

LLM-assisted software engineering increasingly employs external tools and iterative feedback. SWE-agent provides interfaces for code inspection, modification, and testing [24], while Self-Refine and execution-guided debugging demonstrate the benefits of iterative refinement [25, 26]. Similarly, our construction methodologies employ diagnostic feedback from deterministic reference algorithms. Recent preprints investigate the direct construction and modification of neural network parameters using LLMs without gradient-based training [27, 14, 19, 20]. Mehta et al. explore interpretable weight-space programming [16], while Hu et al. examine its capabilities, generalization, and limitations [12]. Ok and Lee investigate architectural alternatives to transformers and their computational implications for weight-space programming [13]. Structured guidance during synthesis is also related to program sketching [28] and syntaxguided synthesis [29]. Although our approach does not employ formal synthesis solvers, these techniques motivate reusable mathematical templates and architectural guidance. Complementing these studies, _we compare joint architectural and numerical construction with feedback-guided weight synthesis, examining construction e_ ff _ectiveness, coe_ ffi _cient-level programmability, exact execution semantics, and computational e_ ffi _ciency relative to optimized conventional implementations_ . 

## _2.4. Research Gap and Positioning_ 

Despite advances in programmable neural architectures and LLM-assisted weight construction, the relationship between construction strategies, algorithmic equivalence, coefficient-level programmability, and systems-level efficiency remains insufficiently understood. We address this gap through five LLMassisted construction methodologies evaluated on deterministic workload-placement algorithms. Through profiling-guided refinement and comparisons with optimized conventional implementations, we distinguish parameter, computational, and representation efficiency, revealing the potential and limitations of fixed-weight neural computations. 

where _I_ initializes the algorithmic state, A represents the single-step transition function, and _st_ denotes the state at execution step _t_ . In workload placement, the state can include current workload assignments, remaining host capacities, and execution status. For instance, assigning a workload requiring three CPU units to a host with eight available units updates its remaining capacity to five units and records the corresponding assignment. Thus, each subsequent decision is based on the updated state. Successful completion and failure are represented as absorbing terminal states, ensuring that no further state changes occur after termination through internal or external execution control. 

Building upon research on programmable recurrent neural architectures [9, 18], the corresponding neural implementation is formulated as a recurrent computation: ( _u_ , _z_ 0) = _E_ ( _x_ ) and _zt_ +1 = _F_ ϕ,θ( _zt_ , _u_ ), where _E_ encodes the problem instance into static input tensors _u_ and an initial neural state _z_ 0, ϕ specifies the neural architecture, and θ denotes its stored numerical coefficients. Depending on the architecture, execution-control information, such as the index of the workload being processed, may also be supplied by an external execution driver. For example, workload resource requirements and incompatibility constraints constitute static inputs, whereas workload assignments and remaining host capacities form part of the evolving neural state. 

Moreover, the architecture ϕ defines the computational operations and their connectivity, while the coefficients θ determine their numerical behavior. For instance, a conventional resourcefeasibility comparison can be expressed through a neural operation as follows: _d_ = ReLU( _w_ 1 _r_ + _w_ 2 _c_ ), where _r_ and _c_ denote the required and available resources, respectively. By setting _w_ 1 = 1 and _w_ 2 = −1, the operation produces a positive resource deficit when the available capacity is insufficient and zero otherwise. 

At each execution step, the same fixed-weight circuit transforms the current neural state into its successor. A decoder _Dx_ maps the neural state to its corresponding algorithmic representation, allowing recovery of placement assignments, remaining resources, and execution status. 

## _3.2. Neural Circuit Representation_ 

## **3. Problem Formulation** 

In this section, we formulate the problem of LLM-assisted construction of fixed-weight neural circuits that preserve the execution semantics of resource-management algorithms, focusing on computational properties rather than policy optimization. 

In this work, a neural circuit refers to a computational architecture composed of interconnected numerical operations whose algorithmic behavior is determined jointly by its computational structure and fixed numerical coefficients. The architecture defines the available computational primitives and their connectivity, while the coefficients configure their numerical behavior. Auxiliary operations, such as input encoding, tensor addressing, and execution control, may be implemented externally or incorporated into the architecture. Consequently, our objective is not necessarily to encode an entire algorithm exclusively in 

3 

its weights, but to investigate how deterministic algorithmic behavior can be represented and adapted through numerical programming within neural computational architectures. 

## _3.3. Construction Objective_ 

Given the algorithm A, the objective is to construct a neural architecture and coefficient configuration (ϕ, θ) that satisfies: 



<!-- Start of picture text -->
Dx ( zt ) = st , ∀ x  ∈Xadm, t  ≥ 0, (2)<br><!-- End of picture text -->

where Xadm ⊆X represents the intended input domain, subject to numerical and dimensional constraints. Equivalence is defined over the algorithmically relevant state, requiring agreement in intermediate decisions, state updates, final outputs, and termination behavior. For example, consider a host with eight available CPU units and two workloads requiring three and four units, respectively. If the reference algorithm assigns both workloads to this host, the remaining capacity evolves from eight to five and subsequently to one unit. The neural circuit must reproduce both the placement decisions and the corresponding resource updates at each execution step. A circuit that produces identical final assignments but incorrectly updates the remaining capacity violates Eq. (2). Similarly, any unintended modification of the algorithmic state after termination constitutes a violation of the equivalence condition. 

During our experiments, we assess this equivalence by comparing the intermediate states, final outputs, and termination behavior of the constructed circuits against their reference implementations across independent problem instances. 

## _3.4. LLM-Assisted Construction_ 

Within the broader context of weight-space programming, we investigate two LLM-assisted construction paradigms: _Explicit Algorithmic Construction_ and _Weight-Space Synthesis_ , which differ in how the neural architecture and its numerical coefficients are constructed. 

**Explicit Algorithmic Construction.** In this paradigm, the LLM agent constructs the neural architecture ϕ and its numerical coefficients θ through explicit mathematical reasoning. Building upon established mathematical constructions for programmable neural architectures [9, 18, 10], the construction process is abstracted as (ϕ, θ) = Gmath(A, K), where Gmath denotes the LLM agent performing joint architectural and numerical construction, A represents the reference algorithm and K encapsulates the provided mathematical and architectural guidance. For example, considering the resource-feasibility operation introduced in Sect. 3.1, the agent should derive that the resource deficit can be expressed as ReLU( _r_ − _c_ ) and accordingly construct an affine–ReLU operation with coefficients _w_ 1 = 1 and _w_ 2 = −1. 

**Weight-Space Synthesis.** Building upon recent advances in weight-space programming [30, 31, 16], this paradigm separates architectural construction from feedback-guided numerical synthesis. Initially, the LLM agent constructs a parameterized neural architecture ϕ based on the computational requirements of the reference algorithm. Then, the agent iteratively specifies and refines its numerical coefficients. Let θ _k_ denote the candidate coefficient configuration in synthesis iteration _k_ . We 

abstract the refinement process as θ _k_ +1 = Gweight(ϕ, θ _k_ , _fk_ , K), where Gweight denotes the LLM agent performing the numerical synthesis, and _fk_ represents diagnostic feedback obtained by comparing the current candidate with the reference algorithm. For example, for the same resource-feasibility case, suppose that the agent initially specifies _w_ 1 = 1 and _w_ 2 = 1 within the constructed architecture. For a workload that requires three CPU units and a host with eight available units, the neural operation incorrectly produces a resource deficit of eleven instead of zero. Based on this discrepancy and the algorithm specification, the agent can revise _w_ 2 to −1, thus correcting the operation without gradient-based optimization. 

Both paradigms employ experimental verification and iterative refinement. Specifically, Explicit Algorithmic Construction jointly derives architectures and coefficients, whereas WeightSpace Synthesis separates numerical synthesis from architectural construction, allowing structural revisions between synthesis runs. The resulting architectures and coefficients are frozen, evaluated on independent problem instances, and executed without LLM involvement at runtime. 

## _3.5. Execution Cost_ 

Beyond algorithmic equivalence, we investigate the computational efficiency of neural circuits for individual and batched problem instances. End-to-end execution cost is expressed as _T_ e2e = _T_ prep + _T_ exec + _T_ recover, where the terms denote input preparation, algorithm execution, and output recovery, respectively, including the necessary representation conversions and data transfers. We evaluate both prepared-input ( _T_ exec + _T_ recover) and end-to-end execution ( _T_ e2e) to determine whether computational acceleration translates into overall performance improvements despite representation overheads. 

## **4. Case Study: Cloud Workload Placement** 

To investigate the construction methodologies presented in Section 5, we consider three deterministic workload-placement algorithms of increasing computational complexity: _ConflictAware Placement_ (Algorithm A), _Capacity-Constrained Placement_ (Algorithm B), and _Interference-Aware Placement_ (Algorithm C). All three algorithms operate on a set of workloads W = { _w_ 1, . . . , _wN_ } and a set of hosts H = { _h_ 1, . . . , _hM_ }, progressively incorporating workload incompatibilities, resourcecapacity constraints, and interference-aware placement criteria. This incremental complexity allows us to investigate how additional algorithmic requirements are accommodated through neural architectural extensions or coefficient modifications. 

**Algorithm A** considers workload incompatibilities, represented through a symmetric binary matrix _G_ ∈{0, 1}<sup>_N_×</sup><sup>_N_</sup> , where _Gi j_ = 1 indicates that workloads _wi_ and _w j_ cannot be assigned to the same host. For each workload, the algorithm identifies hosts that do not accommodate incompatible workloads and selects the feasible host with the lowest identifier. This policy requires pairwise workload-relationship evaluation, deterministic host selection, and assignment updates. 

4 

**Algorithm B** extends Algorithm A by incorporating resource-capacity constraints. Each workload _wi_ is characterized by a resource-demand vector _di_ , while each host _h_ provides an initial resource-capacity vector _ch_ , comprising CPU and memory resources. A host is feasible if it accommodates no incompatible workloads and provides sufficient remaining capacity across both resource dimensions. As in Algorithm A, the feasible host with the lowest identifier is selected. Following a successful placement, the workload’s resource requirements are subtracted from the remaining capacity of the selected host. 

**Algorithm C** further extends Algorithm B by incorporating workload–host eligibility, directional interference, and host activation costs. An eligibility matrix _E_ ∈{0, 1}<sup>_N_×</sup><sup>_M_</sup> specifies workload–host compatibility, while host-specific directional costs γ _ijh_ represent the interference experienced by workload _wi_ due to workload _w j_ when both execute on host _h_ . Interference costs are not necessarily symmetric. A binary indicator _Ki jh_ distinguishes available interference observations from missing information. In addition to satisfying the constraints of Algorithm B, a feasible host must be eligible for the current workload and provide known interference observations in both directions for every resident workload. Rather than selecting the first feasible host, the algorithm computes the incremental placement cost for each feasible host by summing the interference costs between the current workload and all workloads already assigned to that host, considering both interference directions. An additional activation cost is incurred if the host is currently unused. The algorithm selects the feasible host with the lowest total cost, resolving ties using the lowest host identifier. Compared with Algorithms A and B, this policy introduces numerical cost aggregation and cost-based host ranking. 

All three algorithms follow a sequential greedy placement strategy, processing workloads according to a supplied ordering without reconsidering previous assignments. The placement state comprises an assignment matrix _A_<sup>(</sup><sup>_t_)</sup> ∈{0, 1}<sup>_N_×</sup><sup>_M_</sup> , execution progress, and termination status. For Algorithms B and C, the state additionally includes a remaining resource-capacity matrix _B_<sup>(</sup><sup>_t_)</sup> ∈ R<sup>_M_×2</sup> . Initially, all workloads are unassigned and host resource balances correspond to their initial capacities. If no feasible host exists, the algorithm terminates with a failure state without modifying existing assignments or resource balances. As greedy policies, these algorithms do not guarantee globally optimal placements or successful placement whenever a feasible global assignment exists. The primary input domain comprises up to 32 workloads and 32 hosts, with integer resource demands and capacities in [0, 16], directional interference costs in [0, 7], and host activation costs in [0, 16]. These bounds characterize the intended construction domain of the original neural circuits rather than inherent limitations of the reference algorithms. 

## **5. Neural Circuit Construction and Optimization** 

Building on Sections 3 and 4, we investigate five LLMassisted methodologies differing in architectural design, coefficient synthesis, and supplied guidance. We further extend architecture-assisted synthesis with representation-aware optimization to reduce computational and memory overheads. 



<!-- Start of picture text -->
Reference algorithm and implementation<br>Specification • numerical domain • construction guidance<br>Explicit Algorithmic Construction Weight-Space Synthesis<br>LLM-assisted joint construction LLM-assisted staged construction<br>PA PM<br>Attention Affine–ReLU Construct parameterized architecture<br>constructions constructions<br>S1 S2 S3<br>Joint mathematical derivation Direct Numerical Architectural<br>Architecture + numerical specification templates alternatives<br>coefficients<br>Verify against reference Propose numerical coefficients<br>Debug architecture and<br>coefficients Evaluate candidate<br>Dashed: refinement Diagnostic feedback and selection<br>Freeze selected architecture and coefficients<br>Independent evaluation • no LLM at runtime<br><!-- End of picture text -->

Figure 1: LLM-assisted circuit construction via Explicit Algorithmic Construction (PA and PM) and Weight-Space Synthesis (S1–S3), yielding fixed-weight, independently executable neural circuits. 

## _5.1. Construction Workflow_ 

Figure 1 illustrates the overall construction workflow and the differences between the two investigated construction paradigms. The workflow begins with the specification of the reference algorithm, including its inputs, state representation, decision-making operations, state updates, and termination conditions. These specifications, together with the corresponding reference implementation, numerical constraints, and methodology-specific guidance, are provided to the LLM agent. Specifically, we employ OpenAI Codex with GPT-6.2 Sol and low reasoning effort as our LLM-based coding agent for implementing the five construction methodologies, organized into two paradigms: _Explicit Algorithmic Construction_ and _Weight-Space Synthesis_ . 

Under _Explicit Algorithmic Construction_ , the agent jointly derives the computational architecture and its numerical coefficients, guided by established mathematical constructions. We investigate two approaches: _Programmed Attention (PA)_ and _Programmed MLP (PM)_ . PA builds upon mathematical constructions for programmable looped transformers and neural representations of graph algorithms [9, 18], guiding the agent toward recurrent attention-based architectures. In contrast, PM builds upon established results concerning exact algorithmic computation through ReLU networks [10], guiding the agent toward architectures composed of interconnected affine transformations and ReLU activations. For example, the maximum of two numerical values can be expressed as max( _a_ , _b_ ) = _b_ + ReLU( _a_ − _b_ ). Similar constructions enable numerical comparisons, thresholdbased decisions, and conditional state updates. 

Under _Weight-Space Synthesis_ , architectural construction precedes a separate numerical synthesis process. Initially, the agent constructs a parameterized recurrent neural architecture according to the computational requirements of the reference algorithm, without reusing the numerical coefficients of PA or PM. The resulting architecture defines the input and state representations, computational primitives, their connectivity, and configurable numerical coefficient slots. For example, a computational block may combine affine transformations, activation 

5 

functions, pairwise comparisons, and tensor reductions, while its numerical coefficients determine the contribution of individual inputs and enable or suppress specific computational mechanisms. Following architectural construction, the computational graph is supplied to the agent for numerical synthesis. We investigate three approaches that differ in the guidance provided to the agent: _Direct Weight Synthesis (S1)_ , _Template-Assisted Synthesis (S2)_ , and _Architecture-Assisted Synthesis (S3)_ . S1 relies on direct numerical specification, S2 introduces reusable mathematical templates within the same architecture, and S3 introduces alternative computational structures to facilitate numerical synthesis. Across all three approaches, diagnostic feedback guides numerical proposals, coefficient refinement, and candidate selection, following a process conceptually related to LLM-assisted software debugging [26]. The architecture remains fixed within each numerical synthesis run, although identified structural limitations may motivate architectural revisions between runs. 

Both construction paradigms employ experimental verification against the reference implementation, allowing the agent to identify and address discrepancies in algorithmic behavior. Once construction is completed, the selected architectures and numerical coefficients are frozen and evaluated on independent problem instances. Beyond initial circuit construction, we investigate whether profiling information can guide further architectural refinement. In this extension of S3, the agent receives an existing circuit, its numerical coefficients, and identifies computational bottlenecks. Architectural refinement and numerical synthesis are again performed separately, producing an alternative circuit intended to preserve the original algorithmic semantics while reducing execution and representation overheads. 

## _5.2. Generated Circuit Architectures_ 

## _5.2.1. Programmed Attention (PA)_ 

The resulting PA architecture represents workloads, workload pairs, hosts, and an execution controller as four types of computational tokens. Each token contains ten numerical features, resulting in token arrays of dimensions _N_ × 10, _N_<sup>2</sup> × 10, _M_ × 10, and 1 × 10, respectively. Workload tokens store identifiers, resource requirements, execution order, and current assignments, while workload-pair tokens represent workload incompatibilities. Host tokens maintain identifiers and remaining resource capacities, whereas the controller token tracks execution progress and termination status. For Algorithm C, additional tensors represent directional interference costs, their availability, and workload–host eligibility. The architecture employs hard attention for information retrieval, relationship evaluation, and candidate selection. For example, to retrieve information associated with workload _i_ , the query and key transformations are constructed so that the attention score is maximized when the workload identifier matches _i_ . Unlike conventional soft attention, this mechanism retrieves information from a specific token rather than combining information from multiple tokens. For Algorithm A, attention mechanisms retrieve existing assignments, identify conflicts, and select the first feasible host. Algorithm B introduces resource-feasibility evaluation and capacity updates, while Algorithm C additionally incorporates workload–host eligibility, interference and activation costs, and cost-based host 

selection. At each recurrent execution step, the architecture processes a workload and updates the placement state, while the controller determines execution progress and termination. The resulting architectures comprise 314, 433, and 622 stored numerical coefficients for Algorithms A, B, and C, respectively. 

## _5.2.2. Programmed MLP (PM)_ 

The PM architecture comprises nine sequential ReLU stages along its longest computational path. During input preparation, workloads are arranged according to their placement order, and both workload and host dimensions are padded to 32 elements. The recurrent state maintains workload assignments, remaining host capacities, the current workload index, and termination status. The architecture employs threshold operations that convert numerical comparisons into binary indicators and conditional gates that control state updates, such as subtracting resource requirements only from the selected host. Host selection is performed through pairwise comparisons, explicitly excluding infeasible hosts. For Algorithm A, these mechanisms identify workload conflicts and select the first feasible host, while Algorithm B introduces resource-feasibility evaluation and capacity updates. Lastly, Algorithm C additionally incorporates workload–host eligibility, interference and activation costs, and cost-based host ranking. Unlike PA, which employs different computational structures and coefficient configurations for each algorithm, PM shares a common set of 1,107 stored coefficients across all three algorithms, activating the computational branches required by each placement policy. 

## _5.2.3. Pairwise Architecture (S1 and S2)_ 

For S1 and S2, the LLM agent constructs a common parameterized recurrent neural architecture, hereafter referred to as the _Pairwise Architecture_ . The input representation includes workload incompatibilities, resource requirements, workload– host eligibility, directional interference costs, their availability, host activation costs, and host ordering. Interference costs and their availability are represented through tensors of dimensions _M_ × _N_ × _N_ × 2, where the final dimension represents the two directions of interference. The recurrent state maintains workload assignments, remaining host capacities, and failure status. Unlike PA and PM, the current workload index is supplied by an external execution driver, while execution progress and completion are determined from the assigned workloads. 

The architecture comprises 15 parameter groups containing 42 shared numerical coefficients. Its computational blocks employ affine transformations, ReLU activations, pairwise comparisons, and tensor reductions for constraint evaluation, cost computation, host selection, and state updates. For example, the conflict detection block uses three coefficients to combine existing workload assignments with incompatibility information. Setting these coefficients to (1, 1, −1) enables the block to count incompatible workloads residing on each host. Similarly, setting the resource-deficit coefficients to (1, −1, 0) enables resource-deficit computation, whereas setting them to zero disables this functionality. Constraint-evaluation blocks determine host feasibility, while separate blocks calculate interference and 

6 

activation costs. Lastly, host ranking assigns a numerical penalty to infeasible hosts and resolves ties according to host identifiers. 

Although S1 and S2 employ the same architecture, they differ in the guidance provided during numerical synthesis. Under S1, the agent directly specifies numerical coefficients based on the algorithmic requirements and available computational blocks. In contrast, S2 provides reusable mathematical templates for comparisons, threshold-based decisions, and conditional updates. This approach is conceptually related to program sketching and syntax-guided synthesis [28, 29], although the supplied templates guide numerical specification rather than impose formal constraints through a synthesis solver. For example, the conditional subtraction of a nonnegative quantity _r_ from a numerical state _c_ , controlled by a binary variable _g_ ∈{0, 1}, can be expressed as _c_<sup>′</sup> = _c_ − ReLU( _r_ − _B_ (1 − _g_ )), assuming 0 ≤ _r_ ≤ _B_ . When _g_ = 1, the operation subtracts _r_ from _c_ , whereas when _g_ = 0, the state remains unchanged. The agent determines which templates are appropriate and configures their parameters within the existing computational blocks. 

For Algorithm A, the agent configures the numerical coefficients to suppress resource-related and interference-related functionality. Algorithm B activates resource-feasibility evaluation and capacity updates, while Algorithm C additionally activates workload–host eligibility, interference and activation costs, and cost-based host ranking. Consequently, all three algorithms are implemented via different configurations of the same 42 coefficients without modifying the underlying network. 

## _5.2.4. Architectural Alternatives (S3)_ 

The suitability of a neural architecture for weight-space programming depends on its underlying computational structure [13]. Within S3, we investigate two architectural alternatives that modify the host-selection mechanism of the Pairwise Architecture while retaining the computational blocks responsible for constraint evaluation and state updates. These alternatives introduce computational structures better suited to the requirements of each placement algorithm. 

**Prefix-Based Architecture.** Since Algorithms A and B select the first feasible host, pairwise score comparisons are unnecessary. Instead, the architecture determines whether a feasible host is preceded by another feasible host in the predefined host ordering. Given a binary feasibility indicator _mi_ ∈{0, 1} for host _i_ , the selection operation can be expressed as _qi_ = ReLU( _mi_ −<sup>∑︁</sup> _j_ < _i_<sup>_m_</sup> _j_<sup>), producing a unit selection indicator for the</sup> first feasible host and zero for all remaining hosts. This modification uses a fixed precedence matrix to simplify deterministic host selection and removes the four numerical coefficients associated with pairwise ranking, reducing the total number of stored coefficients from 42 to 38. For Algorithm A, we further specialize the Prefix-Based Architecture by removing computational blocks associated with unused placement constraints. The resulting architecture ( _S3-Pruned (A)_ ) retains only 18 of the original 38 coefficients without requiring additional synthesis. 

**Masked-Ranking Architecture.** Unlike Algorithms A and B, Algorithm C requires host selection based on placement costs. The Pairwise Architecture assigns a numerical penalty to infeasible hosts, which must be sufficiently large relative to the range of 

legitimate placement costs. The Masked-Ranking Architecture addresses this limitation by explicitly excluding infeasible hosts from ranking. For each host, the ranking mechanism counts feasible candidates with a lower placement cost or, in case of equal costs, a lower host identifier. The feasible host with no higher-ranked candidates is subsequently selected. This modification eliminates the numerical rejection penalty while retaining 42 stored numerical coefficients. 

Both architectural alternatives are constructed before their corresponding weight synthesis runs. Rather than performing unrestricted neural architecture search, S3 enables the agent to synthesize numerical coefficients within alternative computational structures. These architectures demonstrate how structural modifications can simplify operations and relax numerical constraints without altering the intended algorithms’ semantics. 

## _5.3. Representation-Aware Architectural Synthesis_ 

Although weight-space synthesis enables compact numerical coefficient configurations, parameter efficiency does not necessarily translate into computational or representation efficiency. For example, pairwise ranking materializes an _M_ × _M_ intermediate tensor despite employing only four configurable coefficients. Similarly, the common parameterized architecture retains interference-related tensors even when their corresponding functionality is disabled. 

To investigate these limitations, we introduce _RepresentationAware Architectural Synthesis (S3-Opt)_ as an extension for optimization of S3. Rather than constructing a circuit from scratch, the LLM agent receives an existing neural architecture, its numerical coefficients, the reference algorithm, profiling information, and algorithm-specific optimization guidance. The agent is instructed to reduce redundant computations, input and intermediate tensor sizes, and recurrent state-management overheads while preserving algorithmic behavior. 

Architectural construction and numerical coefficient synthesis are performed in separate fresh LLM contexts. Initially, the agent specifies the revised computational structure, input representation, recurrent state, and configurable numerical operations. Then, the coefficients are synthesized and refined using diagnostic feedback from development scenarios. Resulting architectures and coefficients are frozen before further evaluation. 

This exploratory construction process produces one representation-aware circuit for each placement algorithm (Figure 2). The proposed arithmetic operations are distinguished from fixed representation, addressing, and routing mechanisms, such as tensor gathering, prefix scans, and indexed state updates. These mechanisms form part of the execution infrastructure rather than additional synthesized numerical coefficients. **Incremental Conflict-Aware Architecture (S3-Opt-A):** replaces recurrent conflict evaluation with incremental conflict tracking. Workload incompatibilities are represented through sparse adjacency lists, while the placement state maintains host identifiers rather than one-hot assignments. A conflict-counter matrix _K_ ∈ N<sup>_N_×</sup><sup>_M_</sup> records the incompatibilities between unprocessed workloads and existing host assignments. At each recurrent step, the architecture identifies conflict-free hosts and 

7 

<u>Table 1: Architectural characteristics of the constructed neural circuits.</u> 

|**Method**|**Architecture**|**Selection**|**Addressing**|**Coe**ffi**cients**|
|---|---|---|---|---|
|PA (A/B/C)|Recurrent attention|Hard attention|Internal controller|314/433/622|
|PM|Structured affine–ReLU|Masked ranking|Internal pointer|1,107|
|S1/S2|Pairwise recurrent|Penalty ranking|External driver|42|
|S3 (A/B)|Prefix-based recurrent|Prefix selection|External driver|38|
|S3 (C)|Masked-ranking recurrent|Masked ranking|External driver|42|
|S3-Pruned(A)|Specializedprefix-based recurrent|Prefix selection|External driver|18|
|S3-Opt (A)|Incremental conflict-aware|Prefix selection|External driver|15|
|S3-Opt (B)|Incremental resource-aware|Prefix selection|External driver|40|
|S3-Opt(C)|Representation-aware interference|Masked ranking|External driver|47|





<!-- Start of picture text -->
Existing frozen S3 circuit<br>Architecture, coefficients, reference algorithm<br>Execution and representation profiling<br>Identify computational and memory bottlenecks<br>Representation-aware synthesis (S3-Opt)<br>LLM-assisted architectural refinement<br>Input representation, operations, recurrent state<br>Numerical coefficient synthesis<br>Separate fresh LLM context<br>Refine<br>weights<br>Verify against reference implementation<br>Development scenarios and diagnostic feedback<br>Freeze optimized architecture<br>and numerical coefficients<br>Independent evaluation (no LLM at runtime)<br><!-- End of picture text -->

Figure 2: Representation-aware architectural synthesis (S3-Opt). 

selects the first feasible candidate through prefix-based selection using a cumulative sum. Following placement, only the conflict information of affected workloads is logically updated using externally supplied neighbor indices. The sparse adjacency representation requires _O_ ( _N_ + | _E_ |) storage, while conflict tracking requires _O_ ( _NM_ ) storage. The physical storage of batched adjacency lists depends on padding. The external execution driver supplies workload indices and prevents further state transitions upon termination. 

**Incremental Resource-Aware Architecture (S3-Opt-B):** extends incremental conflict tracking with resource-feasibility evaluation. The architecture maintains a binary conflict matrix _K_ ∈{0, 1}<sup>_N_×</sup><sup>_M_</sup> and residual host capacities. Host feasibility is determined by combining conflict and resource constraints through affine–ReLU operations, followed by prefix-based selection. After each placement, the architecture updates the residual capacities and conflict state of the selected host. Although these updates are logically localized, the tensor implementation may materialize intermediate matrix-wide operations. 

**Representation-Aware Interference Architecture (S3-OptC):** reduces the overhead of representing directional interference costs by supporting two alternative representations: _(i) Structured representation._ When interference costs follow a factorized model, γ _ijh_ = (τ _ih_ + ρ _jh_ ) mod 8, the architecture maintains host-level histograms of workload factors. Bidirectional interference costs are computed directly from these histograms, which 

are incrementally updated following each placement. This reduces interference-related storage from _O_ ( _bMN_<sup>2</sup> ) to _O_ ( _bMN_ ) for a batch of _b_ scenarios, assuming complete observations and exact factorization; and _(ii) Arbitrary representation._ For nonstructured interference models, available observations are stored as workload-indexed records. The architecture aggregates relevant interference costs and tracks missing observations during execution. Storage requirements depend on observation density and batch padding, without guaranteed asymptotic reductions. 

Both representations share feasibility and cost-ranking operations, accounting for resource constraints, incompatibilities, host eligibility, observation availability, interference, and activation costs. Masked pairwise ranking ensures deterministic host selection at _O_ ( _M_<sup>2</sup> ) complexity per recurrent step. 

## _5.4. Methodological and Architectural Comparison_ 

Table 1 summarizes the constructed neural circuits. While PA and PM jointly derive architectures and numerical coefficients, S1–S3 separate architectural construction from feedbackguided numerical synthesis. Their comparison therefore assesses the resulting implementations rather than isolating individual forms of construction guidance. S3-Opt extends architectureassisted synthesis with profiling-guided, representation-aware optimization, refining existing circuits to address execution bottlenecks. These implementations are evaluated separately from the original methodologies. Coefficient counts include weights, biases, reusable gates, and numerical corrections in the original architectural configurations, excluding fixed addressing, routing, and representation-specific operations. During model export, unused coefficients may be omitted, while others may be embedded directly into arithmetic operations. Consequently, they do not directly reflect computational or memory costs. Moreover, the constructed circuits illustrate a trade-off between architectural reuse and computational specialization. While S1 and S2 support multiple placement algorithms through coefficient-level reconfiguration, S3, S3-Pruned, and S3-Opt introduce increasingly specialized computational structures and representations to reduce execution overheads. Such specialization may improve efficiency at the expense of architectural generality and coefficient-level adaptability. These considerations highlight the distinction between architectural reuse, parameter efficiency, computational efficiency, and representation efficiency, motivating their subsequent experimental evaluation. 

8 

## **6. Experimental Evaluation** 

During our evaluation, we tested the effectiveness of construction and numerical synthesis, coefficient-level programming, algorithmic equivalence, dimensional scalability, and execution efficiency, followed by profiling-guided representationaware optimization. 

## _6.1. Experimental Setup_ 

Experiments employ a server with Intel Xeon Gold 6230 processors and an NVIDIA Tesla T4 GPU (16 GB), using NumPy CPU, PyTorch CPU, eager CUDA, and compiled CUDA ( `torch.compile` ), while representation-aware experiments additionally employ an Intel Core i7-8665U CPU with singlethreaded PyTorch execution. Moreover, compiled implementations employ PyTorch Inductor to compile individual recurrent transitions, and, lastly, conventional baselines comprise sequential Python, optimized C, and direct batched PyTorch. For Algorithm C, we consider both dense and compact PyTorch implementations. The former explicitly stores host-specific pairwise interference costs, whereas the latter exploits their exact factorization, deriving interference costs from workload–host factors without materializing the full interference tensor. We compare these against the original PA, PM, and S1–S3 circuits and the S3-Opt variants. 

We also capture performance measurements synchronized GPU execution. Specifically, End-to-end latency metric measures execution duration on native inputs additionally accounting for method-specific input preparation, encoding, transfers, and output recovery. Measurements exclude workload generation, file I/O, initialization, warm-up, compilation, correctness verification and batch formation delays. Moreover, we report median latency, throughput (batch size divided by median batch latency), and speedups computed from matched latency ratios, using medians of group-level median ratios where applicable. Pointwise 95% confidence intervals (CIs) use 10,000 bootstrap resamples, employing group-level resampling for the original synthetic experiments and nested group-and-round resampling for the trace-driven and S3-Opt evaluations. Lastly, there are many sparsely repeated measurements, which are descriptive, and experiments with different measurement boundaries or execution environments are analyzed separately. 

Problem dimensions ( _N_ × _M_ ) denote the number of workloads and hosts within an individual placement scenario, while batch size denotes the number of independent scenarios processed together. Experimental configurations vary according to the objective of each experiment, distinguishing single-instance execution, batch scalability, dimensional scalability, and execution profiling. Performance comparisons are conducted between implementations under matched experimental configurations, while measurements obtained under different experimental protocols are analyzed separately. 

## _6.2. Synthetic Workload Evaluation_ 

## _6.2.1. Construction E_ ff _ectiveness_ 

We conduct 75 trials, five per algorithm–methodology combination, using GPT-6.2 Sol with low reasoning effort, identical 

Table 2: Construction trials and median agent execution time and output tokens across 15 trials per methodology. 

||Metho|d<br>A|B|C|Total|Time(s)|Tokens||
|---|---|---|---|---|---|---|---|---|
||PA|5/5|4/5|5/5|14/15|85.24|3,478||
||PM|4/5|4/5|4/5|12/15|89.82|3,849||
||S1|5/5|5/5|5/5|15/15|51.12|1,859||
||S2|5/5|5/5|5/5|15/15|47.82|1,615||
||S3|5/5|5/5|5/5|15/15|56.51|2,127||
|||Alg|orithm A||Algorithm|B<br>Algor|ithm C||
|0<br>20<br>40<br>60<br>80<br>100<br>120<br>140<br>Agent execution time (s)|PA|P|M||S1|S2||S3|



Figure 3: Agent execution time across five independent construction trials per algorithm and methodology. Points represent individual trials; horizontal lines denote medians. 

computational budgets and algorithm-specific development scenarios, and methodology-specific guidance. Each trial comprises an architecture review and two circuit submissions, each with a budget of 125 seconds, 48,000 input tokens, and 6,000 output tokens. A shared implementation provides input encoding, state initialization, primitives, and verification without prescribing architectures or coefficients. Time limits are enforced during execution and token limits after each response. 

Submitted architectures are validated against structural, dimensional, and methodology-specific requirements. S1 and S2 freeze the first valid complete architecture, while PA, PM, and S3 permit architectural refinement. Each valid circuit is evaluated on 32 development scenarios, with diagnostic feedback guiding the second submission. We select the circuit solving the most scenarios correctly, breaking ties by correct state transitions and then earlier submission. Each algorithm has 160 independent test scenarios (40 per configuration: 8 × 8, 16 × 16, 32 × 32, and 16 × 4) and 12 targeted stress scenarios covering algorithmspecific edge cases, including placement failures, resource exhaustion, missing interference observations, and deterministic tie-breaking. All scenarios are withheld during construction. So, success requires exact reproduction of all test trajectories and termination behavior in NumPy float32 and float64; stress tests are reported separately. Agent time, total construction time (including local validation but excluding test verification), token consumption, and refinement effort include unsuccessful trials. 

Table 2 summarizes the results with all trials producing runnable circuits within budget. Weight-Space Synthesis succeeds in 45/45 trials, compared with 26/30 for Explicit Algorithmic Construction. Across both numerical precisions, the circuits reproduce 11,585/12,000 test cases (96.5%) and 879/900 stress tests (97.7%) per precision, with identical outcomes. Three unsuccessful PM circuits advance the workload cursor incorrectly at termination, reproducing 62, 80, and 80 test cases, respectively. The unsuccessful PA circuit for B incorrectly incorporates Algorithm C constraints and reproduces only three cases; its first 

9 



<!-- Start of picture text -->
Algorithm A Algorithm B Algorithm C<br>6<br>5<br>4<br>3<br>2<br>1<br>0<br>PA PM S1 S2 S3<br>Output tokens (thousands)<br><!-- End of picture text -->

Figure 4: LLM output tokens across the construction trials. Points represent individual trials; horizontal lines denote medians. 



<!-- Start of picture text -->
Joint Architecture Numerical<br>80<br>60<br>40<br>20<br>0<br>PA PM S1 S2 S3<br>Mean agent time (s)<br><!-- End of picture text -->

Figure 5: Mean agent execution time by construction phase. Mixed architecture and coefficient rounds are classified as joint; values exclude local verification. 

submission is invalid. These failures illustrate the importance of verifying full execution semantics. 

Figure 3 shows that S1–S3 require 47.82–56.51s median agent time, compared with 85.24s for PA and 89.82s for PM. S2 requires 46.8% less agent time than PM. Total construction time follows the same trend (55.15–59.78s versus 96.69–97.64s), particularly for Algorithm C. Moreover, Figure 4 highlights that PA and PM exhibit higher token consumption and variability, particularly for more complex algorithms. In contrast, S1 and S2 achieve lower median token requirements, while S3 maintains approximately constant median consumption across algorithms. 

Architectural construction dominates S1–S3 agent time (Figure 5). PA and PM require over 80 seconds of mean agent execution time, whereas S1–S3 reduce this overhead by approximately 27–44%, with S3 incurring additional numerical synthesis overhead. Across all methodologies, 147/150 completecandidate opportunities yield valid development evaluations, 72 trials receive feedback before the second submission, and only 18 second submissions modify the graph or coefficients. Overall, _Weight-Space Synthesis achieves higher observed success with lower agent time and output-token consumption, although the comparison does not isolate the causal e_ ff _ect of staging._ 

## _6.2.2. Synthesis and Coe_ ffi _cient-Level Programmability_ 

In this section, we evaluate numerical synthesis within supplied S1–S3 architectures. Initial experiments use zero or previously synthesized coefficients across 35 development and 42 validation scenarios. Subsequently, 45 independent trials (five per algorithm–methodology combination) initialize coefficients from {−1, 0, 1} using predefined random seeds. The agent proposes up to three configurations, guided by diagnostic feedback 



<!-- Start of picture text -->
30<br>25<br>20<br>15<br>S1 S2 S3 S1 S2 S3 S1 S2 S3<br>Algorithm A Algorithm B Algorithm C<br>Individual trial Median<br>Modified coefficient slots<br><!-- End of picture text -->

Figure 6: Number of modified coefficients relative to initialization across placement algorithms and synthesis methodologies. 

on 35 development scenarios. Selected configurations are evaluated on 160 independent test scenarios (40 per configuration: 4 × 4, 8 × 4, 8 × 8, and 16 × 8), shared across methodologies. 

All 45 trials succeed, reproducing all 7,200 test executions. Forty-two require one proposal and three require two, specifically, two S1 trials and one S2 trial for Algorithm C. Figure 6 compares coefficient modifications. For A and B, S3 modifies a median of 24 and 28 coefficients, versus 29 and 32 for S1 and 28 and 29 for S2, partly reflecting the smaller Prefix-Based Architecture. For C, where each architecture contains 42 slots, the corresponding medians for S1–S3 are 28, 28, and 27. 

Beyond numerical synthesis from randomized initializations, we investigate whether existing neural circuits can accommodate additional algorithmic requirements through coefficient-level modifications. Specifically, we adapt a conflict-aware circuit to capacity-constrained placement using S2. Transferred coefficients initially reproduce 48/82 decisions and 0/105 transitions. Modifying only six of the 42 coefficients yields exact agreement across all decisions, transitions, and 35 final states, eliminating 57 constraint violations without architectural modifications. 

These results demonstrate _the potential of weight-space programming to accommodate algorithmic changes within reusable neural architectures. Rather than reconstructing the computational graph, the LLM agent adapts its numerical behavior through targeted coe_ ffi _cient modifications._ 

## _6.2.3. Algorithmic Equivalence and Numerical Precision_ 

In this experiment, we test 15 previously constructed, frozen algorithm–method configurations, distinct from the 75 complete construction trials. For A, S3 uses the Prefix-Based Architecture, and S1 and S2 share identical implementations. For B, S1 and S3 are taken from the first numbered, previously selected numerical synthesis trials, and no additional synthesis is performed. 

An independent, balanced dataset comprises 900 synthetic scenarios (100 per algorithm and configuration: 8 × 8, 16 × 16, and 32×32). Workload order and conflict graphs are randomized, with edge probabilities sampled from [0.12, 0.52]. B and C use integer demands and capacities from [1, 4] and [3, 14], respectively. C additionally uses directional interference costs from [0, 7]. Dataset uniqueness and absence of matching inputs are verified against the earlier inputs. We assess decision accuracy, exact intermediate-state and final-state accuracy, and terminalstate preservation against Python implementation. Reproducing 

10 

reference placement failures is considered correct. 

All five construction methodologies achieve exact algorithmic equivalence across algorithms A–C on both NumPy and compiled CUDA for the evaluated scenarios. Specifically, the constructed circuits reproduce all final placement decisions and algorithmically relevant intermediate states, achieving 100% agreement across 4,500 circuit–scenario evaluations and 88,500 state-transition checks per backend. Equivalence is preserved under resource conflicts, capacity constraints, missing observations, and tie-breaking, including 3,650 minimum-cost ties for Algorithm C. Furthermore, PA, PM, and S3 for Algorithm A reproduce all 120 rectangular scenarios (8×3 and 16×4), including 80 cases where the reference greedy algorithm fails to find a placement. The only implementation-level discrepancy concerns PA for Algorithm C, which exhibits a minor implementation inefficiency in CUDA, recomputing auxiliary diagnostics after termination without affecting algorithmic equivalence. Finally, we investigate whether the constructed neural circuits preserve algorithmic equivalence under different arithmetic precisions (float16, float32, and float64). Under float16, PA for Algorithm C produces an incorrect host selection because two distinct ranking scores, −2113 and −2111, both round to −2112, introducing an artificial tie. This limitation disappears under float32 and float64. In contrast, PM and the evaluated synthesized circuits preserve algorithmic equivalence under all three precision levels for this scenario. 

These results highlight that _architectural design and numerical representation can a_ ff _ect the correctness of fixed-weight neural circuits under reduced arithmetic precision._ 

## _6.2.4. Execution Performance and Batch Scalability_ 

To assess architectural efficiency independently of GPU acceleration, we compare selected synthesized circuits against PA and PM using NumPy at 32 × 32. As shown in Figure 7, the synthesized circuits achieve median speedups of 1.49×, 2.04×, and 7.18× over PA, and 1.24×, 1.31×, and 3.07× over PM, for Algorithms A, B, and C, respectively. However, single-instance experiments for Algorithm C across three problem dimensions (8 × 8, 16 × 16, and 32 × 32), with two paired rounds per dimension using the same set of instances, reveal that these improvements do not extend to conventional Python execution. Specifically, at 32 × 32, Python requires 16.64ms, compared with 18.62–18.82ms for S1–S3, 144.29ms for PA, and 27.57ms for PM. These results highlight _the architectural advantages of synthesized circuits over PA and PM, while Python remains more e_ ffi _cient for single-instance execution of Algorithm C._ 

In cloud environments, placement decisions may occur repeatedly, providing opportunities for batched execution. We therefore also investigate the batch scalability of the constructed neural circuits by comparing compiled CUDA implementations against sequential Python execution for A (16 × 16, batch sizes 1, 8, 32, 128, and 512; ten independent scenario groups) and C (32 × 32, batch sizes 1, 4, 8, 16, 32, 64, 128, 256, and 512; five independent scenario groups). For A, the S3 circuit remains slower than Python across all batch sizes, achieving a speedup of 0.85× at batch size 512 (95% CI: [0.84, 0.86]). In contrast, for C, S3 achieves a speedup of 3.26× (95% CI: [3.07, 3.27]) at 



<!-- Start of picture text -->
PA PM Median<br>10<br>8<br>6<br>4<br>2<br>0<br>A B C<br>Algorithm<br>Baseline / synthesized latency<br><!-- End of picture text -->

Figure 7: Speedup of selected synthesized circuits over PA and PM in 32 × 32 NumPy execution. Points represent ratios of case-level median active-prefix trace times; horizontal lines denote medians. 

batch size 512, outperforming both PA (2.32×) and PM (3.14×). _These algorithm-specific experiments demonstrate that batched neural execution can outperform conventional implementations, at least in selected configurations._ 

## _6.2.5. Execution and Representation Overheads_ 

We further investigate the execution efficiency of neural circuits on GPUs by examining the benefits of compilation and architectural specialization. Specifically, we compare eager and compiled CUDA execution across 80 configurations. Compilation reduces latency in all cases, achieving a median speedup of 4.33× (range: 1.81–7.40×). Architectural specialization further reduces computational and memory overheads. By eliminating unnecessary computational blocks from the conflict-aware circuit, we construct the specialized S3-Pruned (A) variant, reducing the number of stored coefficients from 38 to 18 without additional synthesis. At 16×16, multiplications per step decrease from 2,602 to 869, while the materialized input size decreases from 137,472 to 6,144 bytes. However, input preparation can dominate end-to-end execution costs. Similar observations have been reported in empirical studies of DL model scaling, where inference latency is influenced by data preprocessing and memory access patterns [32]. For example, S3 requires approximately 5.15s for input encoding but only 10.12ms for computation, while Python spends 14.97s constructing its interference mapping for Algorithm C at batch size 512. Consequently, the prepared-input speedup of 254.6× decreases to 3.26× end-toend. Vectorizing input preparation at 32 × 32 with a batch size of eight reduces latency from 156.89 to 80.49ms without architectural modifications. These findings highlight _the importance of representation e_ ffi _ciency alongside computational e_ ffi _ciency, particularly as problem dimensions increase._ 

## _6.3. Trace-Driven Evaluation and Dimensional Scalability_ 

Having evaluated correctness and computational efficiency on synthetic data, we extend our evaluation to the Microsoft Azure Packing 2020 trace [33, 34], extracting 163,840 unique VM arrivals across five temporal strata and 488 VM flavors. Resource requests, arrival order, and (for C) VM–machine generation compatibility are trace-derived, while host composition, capacities, conflicts, interference, and activation costs are synthetic. 

11 

Host-independent demands use per-flavor median resource fractions, scaled and quantized to sixteenth-host increments to construct headroom, pressure, and forced-failure scenarios. 

To assess generalization without further synthesis, we compare frozen S2 and S3 circuits for Algorithms B and C against Python, an optimized C implementation, and compiled PyTorch across eight workload–host configurations (16 × 16, 32 × 32, 64×32, 64×64, 128×64, 128×128, 256×128, and 256×256) and three batch sizes (1, 32, and 128). Each configuration uses five disjoint temporal scenario groups and five randomized paired rounds. Conventional implementations exploit compact interference factors, whereas the original circuits retain dense representations. End-to-end latency starts from encoded host inputs, excluding initial dense interference expansion, and peak memory captures total PyTorch allocator memory. We report pooled medians and independently verify correctness, including termination semantics, for each scenario group. 

## _6.3.1. Execution Performance and Representation Overheads_ 

Both frozen circuit variants reproduce the reference algorithms across all 1,180 admitted correctness checks, scaling up to 256×256, with 20 checks excluded due to memory constraints. Resource-demand quantization introduces a mean absolute error of 3.51% (maximum 6.24%) relative to host capacity. At batch size 128, S3 achieves speedups over Python of up to 3.88× and 13.89× for Algorithms B and C, respectively. Nevertheless, optimized C achieves the lowest median latency across all 48 configurations, while compiled PyTorch consistently outperforms both frozen circuits wherever comparable. For Algorithm C at 256 × 256 and batch size 32, S3 requires 971.33ms and 4,136.8 MiB of peak allocator memory, compared with 89.15ms and 36.2 MiB for compact PyTorch. 

To distinguish representation overhead from computational cost, we compare dense and compact PyTorch implementations across 22 configurations of Algorithm C. Both achieve similar resident computation times, but the dense implementation requires 1.46× higher end-to-end latency and 28.30× more memory. Compared with dense PyTorch, S2 and S3 introduce 21% and 22% computational overhead, respectively, and about 13% end-to-end overhead. At 256 × 256 and batch size 32, input packing and transfer account for 879.50 of 949.59ms. The results point _input representation as the main bottleneck, although neural circuits may introduce additional computational overhead._ 

## _6.4. Representation-Aware Neural Circuit Optimization_ 

In this subsection, we investigate profiling-guided optimizations, where runtime measurements and resource utilization analysis are used to identify computational bottlenecks and memoryintensive operations, guiding targeted modifications that reduce computational and memory overheads while preserving algorithmic correctness. Specifically, we evaluate S3-Opt against the original S3 circuits and conventional baselines, retaining the specialized circuit for A as an additional control and distinguishing dense and compact tensor implementations for C. Unlike the controlled construction and numerical synthesis trials, S3-Opt employs exploratory profiling-guided architectural refinement 

and numerical synthesis in fresh Codex contexts, with architectures and coefficients frozen after development verification. As the original circuits use floating-point arithmetic, whereas S3-Opt and direct tensor implementations employ integer-valued arithmetic, comparisons assess complete implementations rather than isolated architectural effects. 

We reuse historical synthetic scenarios and extend the Azure evaluation to all three algorithms, using the dimensions and batch sizes of Section 6.3. For the standardized synthetic batch experiment, each algorithm uses five disjoint groups of distinct scenarios at 32×32, with smaller batches taking ordered prefixes. Structured and arbitrary interference inputs for Algorithm C are analyzed separately. Following exact trajectory verification, each implementation undergoes three warm-up runs and five randomized measurement rounds per scenario group. 

In these experiments, end-to-end measurements include method-specific input construction (including dense expansion or sparse packing), transfer, computation, and synchronized output readout, while the resident computation is measured independently. Peak incremental GPU allocator memory denotes the peak above live allocations at the start of the end-to-end interval. We compute medians of scenario-group medians and paired ratios within the same group, session, and timing round. Pointwise 95% CIs use 10,000 nested group-and-round bootstrap resamples; single-group intervals reflect timing variability only. Overall statistics weight each configuration equally and are descriptive because workloads and groups may overlap. We validate the optimized neural circuits on CPU and CUDA using 150 new scenarios (50 per algorithm) and replay 1,000 historical scenarios. Our experiments produce 55,430 timing records and 11,089 correctness checks. We retain one session per experimental configuration, prioritizing revised experiments over earlier ones. Comparisons include only methods that pass correctness checks and complete five rounds within the same session. All measurements and isolated results are available in our repository. 

_6.4.1. Overall E_ ffi _ciency Against Conventional Implementations_ 

To assess the overall effectiveness of representation-aware synthesis, we aggregate performance measurements across all comparable configurations and examine whether the resulting improvements enable neural circuits to compete with optimized conventional implementations. Figure 8 presents the distribution of end-to-end speedups over the original S3 circuits. On the T4 GPU, S3-Opt reduces computation latency in all configurations of Algorithm A and Algorithm B, achieving median speedups of 1.71× and 1.54×, respectively. These computational improvements translate into median end-to-end speedups of 1.19× and 1.50×, with B exhibiting improvements across all comparable configurations. Even against the pruned circuit for A, S3-Opt achieves median end-to-end and resident computation speedups of 1.09× and 1.46×, respectively. These results demonstrate that representation-aware synthesis provides benefits beyond reducing the number of stored coefficients. 

Algorithm C exhibits substantially different performance depending on the structure of its interference representation. While the overall median end-to-end speedup is 0.75×, S3-Opt 

12 

Table 3: Matched trace-driven performance at 64 × 64 with batch size 32. Values are medians of five scenario-group medians (five rounds per group). Memory denotes peak incremental GPU allocator memory. Paired end-to-end speedup divides method latency by S3-Opt latency; intervals use nested group-and-round resampling. 

|Algorithm|Method|E2E (ms)|Resident (ms)|MiB|E2E speedup [95% CI]|
|---|---|---|---|---|---|
|A|Python|12.45|10.47|—|0.35×[0.35, 0.37]|
|A|Optimized C|37.63|2.33|—|1.08×[1.03, 1.13]|
|A|Direct|26.38|7.92|0.22|0.76×[0.74, 0.77]|
|A|S3|39.58|16.62|5.59|1.13×[1.10, 1.16]|
|A|S3-Opt|35.43|9.28|1.70|—|
|B|Python|23.54|11.15|—|1.11×[1.01, 1.30]|
|B|Optimized C|20.37|0.34|—|0.990×[0.890, 1.004]|
|B|Direct|28.13|9.37|0.26|1.35×[1.30, 1.36]|
|B|S3|39.66|16.49|5.59|1.88×[1.83, 2.12]|
|B|S3-Opt|20.61|10.17|0.63|—|
|C|Python|225.74|213.30|—|4.51×[3.89, 4.86]|
|C|Optimized C|21.63|0.81|—|0.42×[0.40, 0.43]|
|C|Direct compact|47.76|10.50|2.38|0.91×[0.90, 0.95]|
|C|Direct dense|138.09|10.12|32.38|2.65×[2.37, 2.90]|
|C|S3|244.54|14.07|131.59|4.73×[4.45, 4.89]|
|C|S3-Opt|51.25|14.85|2.13|—|





<!-- Start of picture text -->
8<br>4<br>2<br>1<br>0.5<br>A B C C<br>Structured Arbitrary<br>End-to-end speedup over S3<br><!-- End of picture text -->

Figure 8: Distribution of paired end-to-end speedups of compiled S3-Opt over S3 on the T4 host. Algorithm C is separated by interference representation. 

achieves a median speedup of 1.89× under structured interference, compared with 0.74× under arbitrary interference. This distinction is even more pronounced in memory efficiency: S3Opt reduces incremental GPU memory consumption by a median factor of 56.60× under structured interference but requires approximately 4.20× as much memory under arbitrary interference. These findings highlight the dependence of representation-aware optimization on the underlying structure of the input data. 

Beyond improvements over the original circuits, we investigate whether representation-aware synthesis enables competitive execution against conventional implementations. In the trace-driven evaluation, S3-Opt-B outperforms direct PyTorch in 73.7% of comparable configurations and optimized C code in 33.3%. At 64 × 64 and batch 32 (Table 3), S3-Opt improves endto-end latency over S3 for all three algorithms. For B, the paired speedup over direct PyTorch is 1.35× (95% CI: [1.30, 1.36]), while the interval against optimized C includes parity. In the separate batch-128 configuration, S3-Opt-B achieves speedups of 1.57× over optimized C and 1.60× over direct PyTorch, primarily through reduced input packing overhead. 

For structured C, at the common batch-32 configuration, S3-Opt achieves end-to-end speedups of 4.73× over S3 (95% CI: [4.45, 4.89]) and 2.65× over dense PyTorch (95% CI: [2.37, 2.90]). By exploiting the structure of interference obser- 

vations, S3-Opt approaches the end-to-end latency and memory efficiency of compact PyTorch, although optimized C code remains considerably faster. 

Across comparable T4 configurations, S3-Opt outperforms optimized C code in 15.5% and 23.3% of comparisons for A and B, respectively, but achieves no improvements for C. Compared with direct PyTorch, S3-Opt achieves lower end-to-end latency in 1.5% and 50.9% of configurations for A and B, respectively, and in 17.9% of configurations against dense PyTorch for C, with no improvements against compact PyTorch for C. Each comparator uses its own matched denominator. S3-Opt outperforms direct PyTorch in resident computation in only two of 210 variant–configuration comparisons, both against dense C at large dimensions. Thus, competitive end-to-end execution primarily arises from differences in input preparation and representation rather than superior computational efficiency; equivalent input adapters and incremental computation strategies could also benefit conventional implementations. 

The effectiveness of representation-aware synthesis also varies across execution platforms. On the separate CPU platform, S3-Opt achieves median end-to-end speedups over S3 of 0.93×, 0.84×, and 0.77× for A, B, and C, respectively, and does not outperform optimized C code in any comparable configuration. Restricting the analysis to common trace-driven configurations, comprising 20 configurations each for A and B and 13 for structured C, yields median CPU speedups of 1.03×, 0.46×, and 1.14×, compared with 1.29×, 1.64×, and 1.56× on the T4 host. These differences highlight the platform-dependent effectiveness of the optimized architectures, although differences in hardware and software environments prevent attributing the observed behavior exclusively to device type. 

Overall, _representation-aware synthesis improves GPUresident computation for Algorithms A and B and substantially reduces memory requirements for Algorithm C under structured interference. The results highlight the importance of jointly optimizing computational structure, input representation, and execution overhead._ 

13 



<!-- Start of picture text -->
Python Direct PyTorch S3-Opt<br>Optimized C S3<br>10 1<br>Algorithm A<br>10 0<br>10 −1<br>10 1 Algorithm B<br>10 0<br>10 −1<br>Algorithm C<br>10 1<br>10 0<br>8×8 16×16 32×32<br>Workloads × hosts<br>End-to-end latency (ms)<br><!-- End of picture text -->

Figure 9: Single-instance end-to-end latency on the T4. Python and C execute on the host CPU. 

## _6.4.2. Single-Instance and Batch Execution_ 

Having examined the overall executed results, next we focus on single and batch execution performance differences. Figure 9 illustrates single-instance execution in the original synthetic profiling experiment, which is distinct from the standardized batch experiment. At 32 × 32, S3-Opt reduces end-to-end latency from 10.97 to 6.66ms for A and from 11.30 to 7.68ms for B, corresponding to reductions of 39.3% and 32.0%, respectively. In contrast, the latency increases from 33.04 to 42.44ms for C, indicating that representation-aware refinement does not uniformly improve execution efficiency. Python remains faster than both circuit variants across all three algorithms. Batch execution reveals further differences among the three algorithms (Figure 10). For A, input preparation offsets the computational benefits of S3-Opt, increasing end-to-end latency at batch 512 to 204.79 ms, compared with 114.20 ms for S3 and 67.69 ms for Python. In contrast, B benefits substantially from architectural refinement, achieving a latency of 74.30 ms compared with 119.96 ms for S3, 102.38 ms for direct PyTorch, and 96.70 ms for optimized C. The corresponding paired speedups are 1.64× (95% CI: [1.59, 1.73]), 1.49× ([1.45, 1.53]), and 1.33× ([1.27, 1.37]), respectively. For C, the overhead of packing and processing arbitrary interference observations makes S3-Opt slower than S3 and dense PyTorch across all seven batch sizes. 

Compilation reduces the resident computation latency of S3Opt by median factors of 3.12×, 5.87×, and 5.28× for A, B, and C, respectively, across the matched eager and compiled configurations. Figure 11 illustrates the kernel-launch reductions for the original 32 × 32, batch-eight profiles. However, computational efficiency alone does not determine end-to-end performance. Figure 12 illustrates the impact of input representation on execution stages using the same trace-driven configuration (64 × 64, batch 32) for all algorithms. For A, packing overhead offsets part of the resident computation improvement. For B, S3-Opt 



<!-- Start of picture text -->
Python Direct PyTorch S3<br>Optimized C Direct dense S3-Opt<br>10 2 Algorithm A<br>10 1<br>10 0<br>10 −1<br>10 2 Algorithm B<br>10 1<br>10 0<br>10 4 Algorithm C<br>10 3<br>10 2<br>10 1<br>1 8 32 64 128 256 512<br>Batch size<br>End-to-end batch latency (ms)<br><!-- End of picture text -->

Figure 10: Matched synthetic end-to-end batch latency on the T4 host at 32 × 32, with five distinct scenario groups and five randomized rounds per group. Smaller batches use ordered prefixes. Algorithm C uses arbitrary interference and dense direct PyTorch. Batch axes are categorical. 



<!-- Start of picture text -->
S3 eager S3-Opt eager<br>S3 compiled S3-Opt compiled<br>3,000<br>1,000<br>300<br>100<br>A B C<br>GPU kernel launches<br><!-- End of picture text -->

Figure 11: GPU kernel launches for original and representation-aware S3 circuits under eager and compiled execution (32 × 32, batch eight, one matched profile per method; C uses arbitrary interference). 

achieves an end-to-end speedup of 1.35× over direct PyTorch despite slightly higher resident latency (10.17 versus 9.37 ms). For C under structured interference, S3-Opt reduces packing latency by a factor of 5.62 compared with S3, despite a marginal increase in resident computation latency. These findings demonstrate that representation-aware synthesis can improve end-toend efficiency independently of computational efficiency. 

Overall, these results demonstrate that _representation-aware optimization can improve neural circuit execution and outperform optimized conventional implementations in selected configurations, as observed for B. However, its e_ ff _ectiveness depends on the underlying algorithm, input representation, and preparation overhead. Consequently, reducing architectural complexity alone does not guarantee lower end-to-end execution latency._ 

## _6.4.3. Trace-Driven Latency and Memory Scalability_ 

To assess the effectiveness of representation-aware optimization under trace-driven workloads and increasing problem di- 

14 



<!-- Start of picture text -->
Python Dir ect compact S3<br>Optimized C Dir ect dense S3 -Opt<br>Direct PyTorch<br>Algorithm A<br>10 1<br>10 0<br>10 −1<br>Algorithm B<br>10 1<br>10 0<br>10 −1<br>10 2 Algorithm C<br>10 1<br>10 0<br>10 −1<br>Pack Transfer Compute Readout<br>Stage latency (ms)<br><!-- End of picture text -->

Figure 12: Matched execution-stage latency for A, B and C at 64 × 64 and batch 32, with five Azure groups and five rounds per group. The compute stage is part of end-to-end execution; resident computation is measured independently. CPU methods have no GPU transfer stage. 

mensions, we examine the end-to-end latency and GPU memory requirements of the optimized neural circuits using the Azure trace. In this experiment, we fix the batch size to 32 to investigate dimensional scalability while maintaining moderate memory requirements. Figures 13 and 14 present the corresponding results across matched workload–host configurations. Unlike Algorithms A and B, Algorithm C includes both dense and compact direct PyTorch implementations. The former explicitly stores host-specific pairwise interference costs, whereas the latter derives these costs from workload–host factors without materializing the full interference tensor. This distinction allows us to separate the impact of interference representation from that of neural circuit optimization. 

In terms of execution efficiency, S3-Opt achieves median paired end-to-end speedups over the original S3 circuits of 1.38×, 1.64×, and 1.89× for A, B, and structured C, respectively. Relative to S3, S3-Opt achieves median reductions in peak incremental GPU allocator memory of 3.29×, 9.25×, and 56.60× for A, B, and C, respectively. For structured C, the reduction reaches 269.46× in one configuration. These improvements highlight the importance of exploiting structural properties of the input data rather than relying on dense representations. 

All methods except dense S3-C qualify through 256 × 256 in the matched panel. S3-C completes all rounds at 128 × 128, but measurements at larger scales are omitted because memory requirements exceed the configured limit. Overall, the trace-driven evaluation demonstrates that _representation-aware synthesis improves scalability primarily through substantial reductions in memory requirements, accompanied by more moderate improvements in end-to-end latency. The disparity between memory and latency improvements further emphasizes that representation e_ ffi _ciency does not necessarily translate into proportional_ 



<!-- Start of picture text -->
Python Direct compact S3<br>Optimized C Direct dense S3-Opt<br>Direct PyTorch<br>10 3<br>Algorithm A<br>10 1<br>Algorithm B<br>10 2<br>10 1<br>10 4 Algorithm C<br>10 2<br>Workloads × hosts<br>16×16 32×32 64×32 64×64128×64128×128256×128256×256<br>End-to-end latency (ms)<br><!-- End of picture text -->

Figure 13: Matched trace-driven end-to-end latency at batch 32. Each plotted point uses five groups and five rounds; C uses structured synthetic interference. S3-C at 256 × 128 and 256 × 256 is excluded by memory admission in the matched panel. 

_computational gains. Finally, di_ ff _erences in admission criteria and latency and memory measurement boundaries prevent direct aggregation of these results with the original Azure evaluation._ 

## **7. Discussion and Limitations** 

_Construction e_ ff _ectiveness and programmability._ Our results demonstrate the feasibility of LLM-assisted construction of fixed-weight neural representations of deterministic algorithms. Separating architectural construction from numerical synthesis is associated with higher construction success and lower agent effort. However, the investigated methodologies also differ in computational structure and guidance, preventing isolation of the causal effect of staging. Beyond construction effectiveness, the reuse of computational architectures across placement algorithms and the adaptation of an existing circuit through targeted coefficient modifications demonstrate the potential of weightspace programming to accommodate algorithmic changes without restructuring the underlying architecture. 

_Beyond execution acceleration._ The utility of fixed-weight neural representations extends beyond computational efficiency. Encoding deterministic algorithmic behavior through numerical coefficients could enable the deployment of algorithmic variants through weight updates rather than executable code modifications. Moreover, such representations could facilitate the integration of deterministic computational components into neural architectures and LLM-based systems, combining learned capabilities with explicitly programmed algorithmic behavior within shared computational graphs. For example, learned components could estimate workload characteristics, while fixed-weight circuits implement predefined resource-allocation decisions or 

15 



<!-- Start of picture text -->
Direct PyTorch Direct dense S3-Opt<br>Direct compact S3<br>10 2 Algorithm A<br>10 0<br>10 2 Algorithm B<br>10 0<br>10 3 Algorithm C<br>10 1<br>Workloads × hosts<br>16×16 32×32 64×32 64×64128×64128×128256×128256×256<br>Peak incremental GPU memory (MiB)<br><!-- End of picture text -->

Figure 14: Peak incremental GPU allocator memory at batch 32, using the same qualified configurations as Figure 13. Missing S3-C points indicate memoryadmission exclusions, not observed out-of-memory failures. 

constraint-verification procedures. Although conventional parameterized implementations provide similar configurability, weight-space programming offers an alternative representation of deterministic computations within neural execution environments. Furthermore, the practical benefits of such integration, including computational graph reuse and deployment overheads, remain to be investigated. 

_Computational and representation e_ ffi _ciency._ Stored coefficient counts are insufficient to characterize execution costs, as compact coefficient banks may induce large intermediate tensors and expensive input preparation. Representation-aware synthesis reduces GPU-resident computation for Algorithms A and B and substantially reduces memory requirements for structured interference in Algorithm C. Nevertheless, S3-Opt outperforms direct PyTorch in resident computation in only two of more than 200 variant–configuration comparisons, both against the dense structured-interference implementation. Its selected end-to-end advantages primarily originate from reduced representation and preparation overheads. Additionally, conventional implementations could also benefit from equivalent incremental computation, compact representations, and input optimization. Consequently, our results characterize implementation-level trade-offs rather than establish an intrinsic computational advantage of neural execution. Furthermore, differences between the CPU and GPU experimental environments prevent attributing platformdependent behavior exclusively to device type. 

_Correctness and supported domains._ Our correctness evaluation establishes empirical equivalence on tested inputs, rather than formal guarantees across all admissible instances. Numerical precision and compiler-related discrepancies highlight the importance of verifying intermediate states and termination behavior. 

Moreover, coefficient-level programmability is constrained by architectural expressiveness, while computational efficiency depends on the structure of the problem. For instance, the compact interference representation exploits an exact factorization that is not generally applicable to arbitrary directional observations. Azure scenarios combine trace-derived workload arrivals and resource requests with synthetic infrastructure and interference, rather than reproducing a production scheduler or measured application interference. We therefore evaluate algorithmic representations rather than the quality of placement policies. 

_Experimental scope and reproducibility._ Our evaluation focuses on three related greedy placement algorithms and a single LLM configuration. Performance comparisons include only methods that satisfy correctness and memory requirements, while compilation failures, execution discrepancies, and incomplete experiments limit the evaluation scope. Moreover, we acknowledge that overlapping workloads, correlated configurations, limited LLM testing and placement algorithms limit the generalizability of our findings. Moreover, confidence intervals derived from single scenario groups characterize timing variability only, while overlapping workloads and correlated configurations limit broader statistical inference. All algorithm specifications, coefficients, scenarios, execution scripts, and trial records are included in our repository. 

## **8. Conclusion** 

In this work, we investigated five LLM-assisted methodologies for transforming deterministic cloud resource-management algorithms into fixed-weight recurrent neural circuits without gradient-based training. Across three placement algorithms, Weight-Space Synthesis achieved higher observed construction success and lower agent execution time and token consumption than Explicit Algorithmic Construction. Moreover, architectural reuse and targeted coefficient modifications demonstrated the potential of weight-space programming to accommodate algorithmic changes without restructuring the underlying computational architecture. Independently evaluated frozen circuits reproduced reference placement decisions, intermediate states, and termination behavior on the tested scenarios. Numerical stress tests further highlight the importance of architectural design and arithmetic precision in algorithmic equivalence. 

From a systems perspective, our results demonstrate that parameter efficiency does not necessarily translate into computational or representation efficiency. Profiling-guided representation-aware synthesis improved GPU-resident computation for conflict- and capacity-constrained placement and substantially reduced memory requirements under structured interference. Although the resulting circuits achieved competitive end-to-end performance against optimized conventional implementations in selected configurations, direct tensor implementations generally remained faster on resident inputs. Furthermore, arbitrary interference and CPU execution revealed important limitations. Beyond execution acceleration, fixedweight neural representations offer an alternative programming paradigm in which deterministic algorithmic behavior can be 

16 

encoded and adapted through numerical coefficients within reusable computational architectures. This opens opportunities for integrating explicitly programmed algorithmic components with learned capabilities within neural architectures and LLMbased systems. Future work will investigate broader algorithmic domains, formal equivalence verification, coefficient-based deployment, and the integration of deterministic and learned computations within shared computational graphs. 

## **Acknowledgements** 

The author acknowledges the use of ChatGPT (OpenAI) during the preparation of this manuscript for language refinement, manuscript organization, clarification of technical descriptions, and critical review. The author reviewed and revised all AI-generated content and takes full responsibility for the scientific accuracy, originality, integrity, and final content of the manuscript. 

## **References** 

- [1] A. Verma, L. Pedrosa, M. R. Korupolu, D. Oppenheimer, E. Tune, J. Wilkes, Large-scale cluster management at Google with Borg, in: Proceedings of the Tenth European Conference on Computer Systems, ACM, 2015, pp. 18:1–18:17. `[doi:10.1145/2741948.](https://doi.org/10.1145/2741948.2741964) [2741964](https://doi.org/10.1145/2741948.2741964) . 

- [2] C. Delimitrou, C. Kozyrakis, Paragon: QoS-aware scheduling for heterogeneous datacenters, in: Proceedings of the Eighteenth International Conference on Architectural Support for Programming Languages and Operating Systems, ACM, 2013, pp. 77–88. `[doi:10.1145/2451116.2451125](https://doi.org/10.1145/2451116.2451125)` . 

- [3] C. Delimitrou, C. Kozyrakis, Quasar: resource-efficient and QoSaware cluster management, in: Proceedings of the Nineteenth International Conference on Architectural Support for Programming Languages and Operating Systems, ACM, 2014, pp. 127– 144. `[doi:10.1145/2541940.2541941](https://doi.org/10.1145/2541940.2541941)` . 

- [4] J. Georgiou, M. Symeonides, G. Pallis, M. D. Dikaiakos, Automating multi-tenancy performance evaluation on edge compute nodes, in: IEEE International Conference on Edge Computing and Communications (EDGE), IEEE, 2025, pp. 103–114. `[doi:10.1109/EDGE67623.2025.00021](https://doi.org/10.1109/EDGE67623.2025.00021)` . 

- [5] I. Gog, M. Schwarzkopf, A. Gleave, R. N. M. Watson, S. Hand, Firmament: Fast, centralized cluster scheduling at scale, in: 12th USENIX Symposium on Operating Systems Design and Implementation (OSDI), USENIX Association, 2016, pp. 99–115. 

- [6] T. Chen, T. Moreau, Z. Jiang, L. Zheng, E. Yan, H. Shen, M. Cowan, L. Wang, Y. Hu, L. Ceze, C. Guestrin, A. Krishnamurthy, TVM: An automated end-to-end optimizing compiler for deep learning, in: 13th USENIX Symposium on Operating Systems Design and Implementation (OSDI), USENIX Association, 2018, pp. 578–594. 

- [7] J. Ansel, E. Yang, H. He, N. Gimelshein, A. Jain, M. Voznesensky, B. Bao, P. Bell, D. Berard, E. Burovski, G. Chauhan, A. Chourdia, W. Constable, A. Desmaison, Z. DeVito, E. Ellison, W. Feng, J. Gong, M. Gschwind, B. Hirsh, S. Huang, K. Kalambarkar, L. Kirsch, M. Lazos, M. Lezcano, Y. Liang, J. Liang, Y. Lu, C. Luk, B. Maher, Y. Pan, C. Puhrsch, M. Reso, M. Saroufim, 

   - M. Y. Siraichi, H. Suk, M. Suo, P. Tillet, E. Wang, X. Wang, W. Wen, S. Zhang, X. Zhao, K. Zhou, R. Zou, A. Mathews, G. Chanan, P. Wu, S. Chintala, PyTorch 2: Faster machine learning through dynamic Python bytecode transformation and graph compilation, in: Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2, ACM, 2024, pp. 929–947. `[doi:10.1145/3620665.3640366](https://doi.org/10.1145/3620665.3640366)` . 

- [8] D. Lindner, J. Kramár, S. Farquhar, M. Rahtz, T. McGrath, V. Mikulik, Tracr: Compiled transformers as a laboratory for interpretability, in: Advances in Neural Information Processing Systems, Vol. 36, 2023, pp. 37876–37899. 

- [9] A. Giannou, S. Rajput, J.-Y. Sohn, K. Lee, J. D. Lee, D. Papailiopoulos, Looped transformers as programmable computers, in: Proceedings of the 40th International Conference on Machine Learning, Vol. 202 of Proceedings of Machine Learning Research, PMLR, 2023, pp. 11398–11442. 

- [10] C. Hertrich, L. Sering, ReLU neural networks of polynomial size for exact maximum flow computation, Mathematical Programming 210 (2025) 377–406. `[doi:10.1007/s10107-024-02096](https://doi.org/10.1007/s10107-024-02096-x)` 

- `[-x](https://doi.org/10.1007/s10107-024-02096-x)` . 

- [11] Y. Liang, Z. Sha, Z. Shi, Z. Song, Y. Zhou, Looped ReLU MLPs may be all you need as practical programmable computers, in: Proceedings of the 28th International Conference on Artificial Intelligence and Statistics, Vol. 258 of Proceedings of Machine Learning Research, PMLR, 2025, pp. 2647–2655. 

- [12] J. Hu, C. Tang, W. Li, H. Zhu, C.-M. Feng, Q. Zhang, Y. Chen, M. Hu, Exploring weight-space programming: Capabilities, generalization, and limitations, arXiv preprint arXiv:2611.09382 (2026). 

- [13] H. Ok, J. Lee, Weight-space programming doesn’t need transformers, arXiv preprint arXiv:2611.22055 (2026). 

- [14] B. Li, T. Cui, B. Zhang, M. Li, C. Zhang, Y. Zhang, P. A. Heng, W. Ouyang, P. Li, L. Zhang, Z. Yin, Y. Wu, L. Yang, WeightCode: Installing new capabilities into neural networks via weight-space programming, arXiv preprint arXiv:2611.25476 (2026). 

- [15] P. Veliˇckovi´c, C. Blundell, Neural algorithmic reasoning, Patterns 2 (7) (2021) 100273. `[doi:10.1016/j.patter.2021.100273](https://doi.org/10.1016/j.patter.2021.100273)` . 

- [16] Y. Mehta, C. Singh, W. Xu, R. J. Antonello, A. Flinker, N. Mesgarani, M. F. Bonner, N. Jojic, J. Gao, Interpretable weight-space programming builds transparent transformers and brain encoding models, arXiv preprint arXiv:2611.18114 (2026). 

- [17] P. Veliˇckovi´c, A. Puigdomènech Badia, D. Budden, R. Pascanu, A. Banino, M. Dashevskiy, R. Hadsell, C. Blundell, The CLRS algorithmic reasoning benchmark, in: Proceedings of the 39th International Conference on Machine Learning, Vol. 162 of Proceedings of Machine Learning Research, PMLR, 2022, pp. 22084– 22102. 

- [18] A. Back De Luca, K. Fountoulakis, Simulation of graph algorithms with looped transformers, in: Proceedings of the 41st International Conference on Machine Learning, Vol. 235 of Proceedings of Machine Learning Research, PMLR, 2024, pp. 2319– 2363. 

17 

- [19] J. Lehmann, Compiling known rules into compact neural agents: Weight-space programming on unseen games, arXiv preprint arXiv:2611.16981 (2026). 

- [20] R. Goworek, A. Hickey, F. Nanni, M. O’Reilly, Replicating and extending weight-space programming: Frontier LLMs compile programs into weights and read input layers, arXiv preprint arXiv:2611.21449 (2026). 

- [21] D. Narayanan, K. Santhanam, F. Kazhamiaka, A. Phanishayee, M. Zaharia, Heterogeneity-aware cluster scheduling policies for deep learning workloads, in: 14th USENIX Symposium on Operating Systems Design and Implementation (OSDI), USENIX Association, 2020, pp. 481–498. 

- [22] H. Mao, M. Schwarzkopf, S. B. Venkatakrishnan, Z. Meng, M. Alizadeh, Learning scheduling algorithms for data processing clusters, in: Proceedings of the ACM Special Interest Group on Data Communication (SIGCOMM), ACM, 2019, pp. 270–288. `[doi:10.1145/3341302.3342080](https://doi.org/10.1145/3341302.3342080)` . 

   - [31] A. Elsayed, et al., Looped weight-space programming: LLMwritten transformers for [long](https://mbzuai-oryx.github.io/LoopedWSP/) algorithmic reasoning, Research blog post (Nov. 2026). URL `https://mbzuai-oryx.github.io/LoopedWSP/` 

   - [32] D. Trihinas, P. Michael, M. Symeonides, Evaluating DL model scaling trade-offs during inference via an empirical benchmark analysis, Future Internet 16 (12) (2024) 468. `[doi:10.3390/fi](https://doi.org/10.3390/fi16120468) [16120468](https://doi.org/10.3390/fi16120468) . 

   - [33] [Microsoft Azure, Azure trace for packing 2020, revision 1, Azure](https://github.com/Azure/AzurePublicDataset/blob/master/AzureTracesForPacking2020.md) Public Dataset (2020). URL `[https://github.com/Azure/AzurePublicDataset/](https://github.com/Azure/AzurePublicDataset/blob/master/AzureTracesForPacking2020.md) [blob/master/AzureTracesForPacking2020.md](https://github.com/Azure/AzurePublicDataset/blob/master/AzureTracesForPacking2020.md)` 

   - [34] O. Hadary, L. Marshall, I. Menache, A. Pan, E. E. Greeff, D. Dion, S. Dorminey, S. Joshi, Y. Chen, M. Russinovich, T. Moscibroda, Protean: VM allocation service at scale, in: 14th USENIX Symposium on Operating Systems Design and Implementation (OSDI 20), USENIX Association, 2020, pp. 845–861. 

- [23] G. Weiss, Y. Goldberg, E. Yahav, Thinking like transformers, in: Proceedings of the 38th International Conference on Machine Learning, Vol. 139 of Proceedings of Machine Learning Research, PMLR, 2021, pp. 11080–11090. 

- [24] J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, O. Press, SWE-agent: Agent-computer interfaces enable automated software engineering, in: Advances in Neural Information Processing Systems, Vol. 37, 2024, pp. 50528–50652. 

- [25] A. Madaan, N. Tandon, P. Gupta, S. Hallinan, L. Gao, S. Wiegreffe, U. Alon, N. Dziri, S. Prabhumoye, Y. Yang, S. Gupta, B. P. Majumder, K. Hermann, S. Welleck, A. Yazdanbakhsh, P. Clark, Self-refine: Iterative refinement with self-feedback, in: Advances in Neural Information Processing Systems, Vol. 36, 2023, pp. 46534–46594. 

- [26] X. Chen, M. Lin, N. Schärli, D. Zhou, Teaching large language models to self-debug, in: International Conference on Learning Representations (ICLR), 2024. 

- [27] A. Marasini, B. Khadka, N. Rahimi, WeightBench: Evaluating language models as weight-space programmers, arXiv preprint arXiv:2611.18553 (2026). 

- [28] A. Solar-Lezama, L. Tancau, R. Bodík, S. A. Seshia, V. A. Saraswat, Combinatorial sketching for finite programs, in: Proceedings of the 12th International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS), 2006, pp. 404–415. `[doi:10.1145/1168857.1168907](https://doi.org/10.1145/1168857.1168907)` . 

- [29] R. Alur, R. Bodik, G. Juniwal, M. M. K. Martin, M. Raghothaman, S. A. Seshia, R. Singh, A. Solar-Lezama, E. Torlak, A. Udupa, Syntax-guided synthesis, in: 2013 Formal Methods in ComputerAided Design (FMCAD), 2013, pp. 1–8. `[doi:10.1109/FMCAD.](https://doi.org/10.1109/FMCAD.2013.6679385) [2013.6679385](https://doi.org/10.1109/FMCAD.2013.6679385) . 

- [30] [R. Takehi, J. Teoh, A. Zhang, O. Khattab, Sparks of weight-space](https://rikiyat.github.io/blog/weight-space-programming/) programming: [LLMs can natively read & write neural network](https://rikiyat.github.io/blog/weight-space-programming/) [weights, Research blog post (Nov. 2026).](https://rikiyat.github.io/blog/weight-space-programming/) URL `[https://rikiyat.github.io/blog/weight-space](https://rikiyat.github.io/blog/weight-space-programming/)` 

- `[-programming/](https://rikiyat.github.io/blog/weight-space-programming/)` 

18
