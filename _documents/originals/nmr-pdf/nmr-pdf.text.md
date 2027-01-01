[Original](https://arxiv.org/abs/2612.28288) · [PDF](nmr-pdf.original.pdf) · Markdown version made with pymupdf4llm 2.3, links and ligatures repaired by a script. Page layout may be lost: check the PDF.

<!-- p. 1 -->

## Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data

**Hadi Tavassol, Wujing Xian, Eric First, Shashir Reddy, Vahab Mirrokni, MohammadHossein Bateni**

Google

#### Abstract

Large language models (LLMs) are becoming central tools in scientific discovery. We present a chemically grounded **agentic nuclear magnetic resonance (NMR) elucidation pipeline** that assigns molecular connectivity from a formula and experimental 1D data (<sup>1</sup> H,<sup>13</sup> C), reducing errors by verifying each candidate via forward simulation, which single-pass solvers lack and spectral libraries cannot offer for novel compounds. It pairs physics-guided simulation with a modular Gemini agent and simulated 2D correlations (COSY, HSQC, HMBC, NOESY) to aid structure elucidation and verification. Forward simulation achieves 0.101–0.168 ppm non-labile<sup>1</sup> H mean absolute error (MAE) across four datasets. On a 20-compound experimental inverse-problem benchmark designed to challenge the base agent, standalone models score 50.0%–80.0% exact match, reflecting frontier LLMs’ growing capability in chemistry. Without web or database access, the agentic pipeline (operated by an Agents Team with Gemini 4 Argon) reaches 95.0% (19/20) Top-1 and 100.0% (20/20) Top-3 exact match (mean Morgan Tanimoto 0.98), nearly saturating the benchmark and demonstrating capabilities for frontier structure elucidation. A 2 _×_ 2 ablation on Gemini 4 Argon suggests this lift requires both multi-agent reasoning and the NMR verifier (single agent with verifier 65.0%; Agents Team without verifier 35.0%). Deeper Search stress-tests ambiguous predictor-agent picks against 10.26 _×_ more close contenders on average without changing Top-1 accuracy, and localized parity analysis separates isomers whose global shift errors differ by only 0.045–0.069 ppm (<sup>1</sup> H) and 0.15–0.28 ppm (<sup>13</sup> C). We release the reference specification, benchmark dataset, and Antigravity Teamwork guides in the **Supplementary Information** to regenerate and adapt a variant of the pipeline.

## 1 Introduction

### 1.1 The Inverse NMR Problem in Chemical Science

Nuclear Magnetic Resonance (NMR) spectroscopy is the primary non-destructive analytical method for determining atomic connectivity, hybridization, tautomerism, conformational behavior, and stereochemistry in solution and the solid state. In routine elucidation workflows, an experimental dataset _S_ exp comprises a molecular formula, solvent, 1D<sup>1</sup> H multiplets, and 1D<sup>13</sup> C / multiplicityedited (DEPT) peak lists, with optional experimental 2D spectra when available. Translating _S_ exp into two-dimensional connectivity ( _G_ 2D, Level-1) and three-dimensional stereochemical configuration ( _G_ 3D, Level-2; Cahn–Ingold–Prelog _R_ / _S_ and _E_ / _Z_ descriptors) defines the **inverse NMR problem** ( _S_ exp _↦→_ ( _G_ 2D, _G_ 3D)).

Despite decades of instrumental and computational progress [1], solving the inverse NMR problem reliably remains difficult for a subset of chemical structures. Constitutional and stereoisomer space grows combinatorially with heavy-atom count and varies strongly with Index of Hydrogen Deficiency (IHD, the sum of rings and _π_ -bonds; Figure 1)—typically expanding at intermediate Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 2 -->

2

unsaturation rather than increasing monotonically with IHD. Homonuclear _J_ -coupling multiplets overlap in aliphatic and aromatic regions [2–4], labile exchangeable protons ( _−_ OH, _−_ NH, _−_ SH, _−_ CO2H) shift across hydrogen-bonding solvents or disappear via deuterium exchange [5], and conformational dynamics perturb local shielding [6–9]. Distinct regioisomers or diastereomers sharing 53–95% of a scaffold can differ by less than 0.2 ppm in mean<sup>1</sup> H shift (Section 3.4).

Accurate NMR structure determination is essential across many areas of chemistry, notably these important domains:

1. **Analytical Verification in Synthesis, Biosynthesis, and Materials:** NMR structure elucidation is critical for verifying different stages of reaction analysis and molecular design—for example, in single-atom skeletal editing [10], amine ring-remodeling [11], stereoselective macrocyclizations [12], multi-enzyme alkaloid and tryptamine biosyntheses [13, 14], supramolecular foldamer–protein assemblies [15], and Brønsted-acid site localization in catalytic molecular sieves [16]. Because these workflows often yield isomers or site-specific structural variants with identical elemental compositions that high-resolution mass spectrometry alone cannot distinguish, NMR confirms connectivity, reaction selectivity, and local structure, closing automated design–make–test–analyze cycles.

2. **Medicinal Chemistry and Therapeutics:** Inverting one chiral center or shifting a single bond can abolish biological activity or mask an active compound. As high-throughput synthetic platforms generate antiviral nucleoside libraries [17], accurate NMR confirmation is needed prior to screening. Two 2026 total-synthesis studies illustrate the cost of single-site errors: correcting **one inverted stereocenter** in **rhabdobranin** revealed potent antibiotic activity against drug-resistant Gram-negative bacteria absent in the nominal structure [18], whereas statistical probability workflows misassigned **1 of 35 stereocenters** in the antimalarial lead **Benthol A**, requiring multi-year total synthesis to uncover [19, 20].

3. **Recurring Structural Revisions in Natural Products:** Structural misassignments persist across NMR spectroscopy, from surveys by Nicolaou and Snyder [21], Maier [22], and Chhetri et al. [23] to 2026 total-synthesis revisions of (+)-callicladol [24], cladiellin diterpenoids [25], (+)-mangicol D [26], and hemsleyaconitine F [27].

### 1.2 Reasoning Without Database Lookup

Automated NMR elucidation methods fall into three broad categories: (i) **empirical spectral-library and fragment-matching systems** retrieving nearest neighbors from repositories such as nmrshiftdb2 [30], including large-scale spectral matching with physics-guided fragment optimization [31]; (ii) **learned spectrum-to-structure models**, including single-pass transformer, set-transformer, and diffusion decoders [32–36], multi-stage substructure prediction with Bayesian structure ranking [37], and contrastive models coupled to evolutionary search [38]; and (iii) **computer-assisted structure elucidation** frameworks pairing systematic isomer enumeration with forward shift ranking [1], including automated pipelines that run from raw spectra to probability-ranked structures [39]. Concurrent work also frames NMR elucidation as an LLM-agent or agentic search problem [40, 41]; these approaches are not evaluated head-to-head here (one reports 20% Top-1 on an AstraZeneca benchmark [40], underlining the difficulty of experimental inverse NMR). More broadly, agentic AI pipelines—multi-agent teams that couple frontier LLM reasoning with domain-specific executable tools and iterative verification—are becoming increasingly relevant across scientific discovery in chemistry and biology [42, 43]; here we apply this paradigm to inverse NMR, replacing database Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 3 -->

3

![Figure](../../../_media/nmr-pdf/p003-1.webp)

**Figure 1:** The inverse NMR problem, measured candidate pruning, and head-to-head elucidation on C16H23NO2 ( **Target 1**, CDCl3, molecular weight 261.36 Da, IHD = 6). **(a)** Experimental 1D NMR inputs: published 600 MHz<sup>1</sup> H (13 multiplets, 23 H) and 150 MHz<sup>13</sup> C (15 unique lines for 16 carbons) peak lists rendered as Lorentzian and stick spectra; all experimental inputs are 1D, whereas 2D correlations are simulated by our agentic NMR pipeline (Figure 2b). **(b)** Measured Target 1 search breadth: the adaptive Early Consensus path evaluates a 21-candidate Stage-1 pool (9 hard-gate survivors) to yield Rank #1 (+14.99-point margin), while the retrospective three-configuration stress-test union of 284 candidates (51 survivors) returns the same Rank #1; representative competitors include a constitutional isoxazolyl ketone (Tanimoto = 0.22, Normalized Levenshtein = 0.47), a bicyclo[3.2.1] ring-system isomer (0.50, 0.82), and the (1 _S_, 5 _S_, _E_ )-oxime stereoisomer (same Level-1 connectivity; exploratory Level-2 comparison). **(c)** Our agentic NMR pipeline recovers the bicyclo[3.1.1]heptene ( _Z_ ) _O_ -(cyclopentanecarbonyl) verbenone oxime—(1 _S_, 5 _S_, _Z_ ) under IUPAC 2013 CIP rules [28, 29] (mirror enantiomer (1 _R_, 5 _R_, _Z_ ); Level-1 SMILES `CC1=CC(=NOC(=O)C2CCCC2)C2CC1C2( C)C`, Tanimoto = 1.00, Normalized Levenshtein = 1.00)—outperforming the standalone baseline ( `Cc1cc(=O) nc(C2CC(C)(C)C3CCCCC23)o1`, 0/3 stereocenters assigned, Tanimoto = 0.18, Normalized Levenshtein = 0.38; metrics defined in Section 2.3; full evidence in Table 2 and the Supplementary Information).

<!-- p. 4 -->

Chemically Grounded Agentic NMR Structure Elucidation

4

retrieval with executable physical verifiers.

Our chemically grounded agentic NMR elucidation pipeline (hereafter, the agentic pipeline) uses a **chemical-reasoning-centered architecture without database lookup**: it operates solely from cheminformatics rules, physical-organic equations, and 3D forward simulation, and queries no external spectral libraries, chemical registries (PubChem, ChemSpider, NIST), or lookup tables. Two scientific realities motivate this constraint:

1. **Novel Synthetic Compounds and Uncharted Natural Products Are Absent from Databases:** Skeletal editing, medicinal chemistry libraries, and engineered biosynthesis (Section 1.1) produce new chemical matter whose NMR spectra have not been previously cataloged. Libraryretrieval methods suffer severe recall loss on novel structures, while single-pass sequence decoders degrade outside their training distribution—especially at high molecular weight and high IHD—because autoregressive decoding lacks physical verification [32, 33].

2. **Empirical Databases Propagate Historical Literature Misassignments:** Published literature and community repositories contain persistent constitutional, stereochemical, tautomeric, and peak-picking errors [21–23]. Retrieval systems treat stored entries as ground truth and repeat those errors with high similarity scores. Constructing hypotheses de novo and auditing candidates via **direct forward simulation at localized divergence sites** allows a chemicalreasoning-centered pipeline to critique erroneous assignments rather than repeating them.

Elucidation agents receive only the molecular formula, solvent, and experimental 1D<sup>1</sup> H/<sup>13</sup> C peak lists, without ground truth, web, or spectral-database access (Section 2.3).

### 1.3 Reducing Routine Reliance on Two-Dimensional NMR Acquisitions

Routine 1D<sup>1</sup> H NMR exploits the high gyromagnetic ratio and 99.98% natural abundance of<sup>1</sup> H to deliver high signal-to-noise spectra in seconds to minutes on sub-milligram samples. By contrast, heteronuclear 2D experiments (gHMBC, HSQC-TOCSY) are constrained by the 1.1% natural abundance of<sup>13</sup> C, indirect-dimension increments, and relaxation delays [44] (direct<sup>13</sup> C detection is further penalized by the low _γ_ 13C/ _γ_ 1H ratio), while homonuclear<sup>13</sup> C–<sup>13</sup> C experiments (1,1ADEQUATE, 2D INADEQUATE) require adjacent<sup>13</sup> C–<sup>13</sup> C pairs, present at a natural probability of only (0.011)<sup>2</sup> _≈_ 1.2 _×_ 10<sup>_−_4</sup>. Full 2D suites on low-mass or unstable intermediates can require hours of high-field spectrometer time, cryogenic probes [45], or non-uniform sampling [46], an analytical bottleneck in high-throughput synthesis [17].

The agentic pipeline therefore resolves regioisomers, heterocycles, and bridged cages (graded at Level-1) and proposes relative stereochemistry directly from routine 1D<sup>1</sup> H and<sup>13</sup> C/DEPT data, switching automatically to a<sup>1</sup> H-only mode when<sup>13</sup> C data are absent. When 1D data leave candidates tied—for example, mirror-image enantiomers in achiral solvents or heavily quaternary scaffolds with disconnected spin systems—the pipeline flags the residual ambiguity and computes differential predicted 2D correlations (gCOSY, edited HSQC, gHMBC, and NOESY within 4.0 Å) across top contenders to identify discriminating _⋆_ Unique cross-peaks for a focused 2D experiment (predicted; not evaluated against experimental 2D spectra in this work; Section 2.2 and the Supplementary Information).

<!-- p. 5 -->

Chemically Grounded Agentic NMR Structure Elucidation

5

### 1.4 Contributions and Organization of This Report

This work links **test-time agentic systems design** and **physical-organic NMR spectroscopy**. Section 2 presents the pipeline and its engines (Figure 2), Section 3 presents structure prediction and convergence across forward and inverse benchmarks, and Section 4 summarizes outlook and limitations; the Supplementary Information provides full technical details, extended benchmark tables, and Antigravity Teamwork guides for independent regeneration. The report makes four claims, each tied to its evidence:

1. **Forward simulation is accurate enough to act as a verifier (Section 3.1, Table 1):** the default 5-fold 3D neural/physics engine [47, 48] reaches 0.101–0.168 ppm non-labile<sup>1</sup> H MAE across four experimental datasets and 17 solvents (evaluated with optional post-processing calibration; Section 3.1).

2. **Tool-grounded orchestration lifts a weak base agent above every standalone model on this benchmark (point estimates, n = 20; Sections 3.2–3.3, Tables 3–4, Figure 4):** the agentic pipeline operated by Gemini 4 Argon reaches 95.0% (19/20) Level-1 Top-1 and 100.0% (20/20) Level-1 Top-3, against 50.0%–80.0% for five standalone frontier LLMs, and a 2 _×_ 2 ablation on Argon (65.0% single agent with verifier; 35.0% Agents Team without verifier) suggests that both orchestration and the verification tool contribute to the gain; Deeper Search stress-tests ambiguous picks against 10.26 _×_ more contenders.

3. **Localized divergence auditing separates near-tied isomers on four illustrative pairs (Section 3.4, Figure 5):** zero-offset diagonal parity focuses comparison on 1–4 diagnostic nuclei when global MAE gaps are only 0.045–0.28 ppm, and the interactive workbench exposes that evidence directly to chemists (Section 3.5, Figure 6).

4. **The system is specified for independent reconstruction of a pipeline variant (Supplementary Information, including documented differences from the evaluated scripts).**

## 2 Agentic Pipeline Architecture and Computational Engines

Reliable NMR elucidation separates hypothesis generation from critical testing—routine practice for spectroscopists, but absent in single-pass neural decoders. This section presents the two-layer agentic scheme (Section 2.1, Figure 2), its computational engines (Section 2.2), and the evaluation protocol (Section 2.3); full specifications are provided in the Supplementary Information.

### 2.1 Pipeline Scheme and Positioning

Scaling structured test-time compute with external verifiers can outperform large increases in static parameter count on complex reasoning tasks [49]. In single-pass autoregressive SMILES decoding, an early ring-closure or substituent mistake cascades into invalid valences or wrong scaffolds. Multi-branch search (Tree of Thoughts) [50], tool-interleaved reasoning (ReAct) [51], iterative critique and refinement (Self-Refine, Reflexion) [52, 53], and multi-agent debate [54] improve reasoning reliability.

Two findings from the verification literature directly shape this architecture. First, LLMs often fail to self-correct reliably—and can flip correct answers to wrong ones—without deterministic tool feedback, as shown in CRITIC [55] and consistent with our 2 _×_ 2 ablation (Table 3b). The pipeline replaces database retrieval with executable cheminformatics (RDKit) [56] and 3D forward physics as an objective verifier, building on tool-augmented chemical agents such as ChemCrow Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 6 -->

6

[57], Coscientist [58], and AI Co-Scientist [59]. Second, supervising localized reasoning steps outperforms coarse global scores [60]; in inverse NMR, Stage 4 isolates the Maximum Common Substructure (MCS) divergence locus and evaluates direct forward residuals on the differing atoms (Section 2.2; Section 3.4, Figure 5).

**Layer 1: Agents Team and the closed loop (Figure 2c).** Layer 1 nests a core four-stage closed loop (four five-agent specialist teams with orchestration leads) inside an extended seven-stage openworld engine. Stage 1 constitutional predictors propose Level-1 candidates under hard RDKit gates and vote (Gate 1, at least 4 of 5); Stage 2 reviewers enumerate and rank 3D stereoisomers before critique (Gate 2, at least 4 of 5); Stage 3 adversarial critics audit gate verdicts,<sup>1</sup> H/<sup>13</sup> C residuals, multiplicities, and rank order (Gate 3, unanimous); and Stage 4 chemical-reasoning judges apply Guardrails #1–#3 and the MCS divergence locus (Gate 4, unanimous).

Any flagged defect triggers a residual-to-graph repair operator that maps signed spectral residuals and symmetry deficits onto seven typed subgraph edits and re-enters Stage 1 or 2, within a bounded loop of at most four repair cycles governed by an 8-step anti-early-termination protocol (Supplementary Information). The agent layer is model-agnostic: Gemini 4 Argon operated it throughout this evaluation, and, by design, other capable LLMs can be substituted without changing gates, forward physics, or scoring.

**Deeper Search and stress-testing.** When the seeded and blind configurations confirm the Stage-1 consensus pick (retrospective routing defined in Section 2.3), the target is classified as Early Consensus; when either disagrees, Stages 5–7 (isomer iterators, 2D analysts, and Bayesian elucidators) run Deeper Search with four-family constitutional sweeps, five functional-group-protected shift minimizers, differential predicted 2D analysis, and open-world confidence tiers to stress-test the Stage-1 pick against close constitutional and stereoisomer alternatives and quantify residual ambiguity.

**Layer 2: the isolated verifier (Figure 2a, b, d).** All chemistry, physics, and scoring run in a local Python stack with no network clients and no LLM access, on CPU only (1.14 GB of model memory; under 1 ms per RDKit gate check and about 0.40 s mean per candidate for five-fold 3D simulation). Logged CPU profiling across routing regimes and full stage specifications are reported in the Supplementary Information.

### 2.2 Core Computational Engines and Spectroscopic Groundedness

**Figure 2a — Deterministic chemistry and gate engine.** Stoichiometric parsing separates counterions, computes the index of hydrogen deficiency (IHD) from the formula element counts, reconciles 1H integrals and labile protons, and decodes 19F/31P scalar multiplets. Empirical solvent heuristics— specified in the reference design as a 17-solvent parameter table (static dielectric constant, Kamlet– Taft _α_, _β_, _π_<sup>_∗_</sup> parameters [61, 62], and magnetic anisotropy) with a five-regime H/D exchange policy, and implemented in the evaluated script as fixed heuristics for CDCl3, DMSO- _d_ 6, CD3OD, and D2O—govern solvent-dependent shift adjustments and labile-proton behavior. Twenty-five hard RDKit gates [56]—19 constitutional (including valence, Bredt, and ring-strain checks) and 6 stereochemical (including complete CIP _R_ / _S_ and _E_ / _Z_ specification; labels in this report follow IUPAC 2013 rules [28, 29], alongside Karplus<sup>3</sup> _J_ HH and _γ_ -gauche checks)—together with bidirectional SMARTS veto gates 3A–3J reject chemically impossible candidates, and a guarded explicit-H topicity engine (Mislow–Raban isotopic probing with prochiral handedness invariance) perceives chemical equivalence (full gate and solvent specifications in the Supplementary Information).

**Figure 2b — Forward NMR and 2D simulation engine.** Explicit-H `ETKDGv3` / `MMFF94s` conformers [63, 64] are Boltzmann-weighted and symmetrized over 90<sup>_◦_</sup> aromatic rotors after minimization.

<!-- p. 7 -->

Chemically Grounded Agentic NMR Structure Elucidation

7

![Figure](../../../_media/nmr-pdf/p007-1.webp)

**Figure 2:** Architecture of the two-layer agentic pipeline. Experimental 1D NMR inputs (illustrated with Target 2, C13H12N2O4 in CDCl3; published peak lists rendered as Lorentzian and stick lines) enter under blind isolation (no database lookup or web access) into a closed loop: Layer 1 **(c)** —a model-agnostic LLM Agents Team (evaluated with Gemini 4 Argon)—proposes and repairs candidate SMILES across four gated stages (with retrospective escalation to Deeper Search, Stages 5–7), while Layer 2 evaluates every candidate on isolated local CPU engines: **(a)** deterministic chemistry, empirical solvent heuristics, and 25-gate RDKit verification; **(b)** 3D conformer generation and default `sota_5fold` forward NMR simulation (evaluated benchmark path), alongside prospective predicted 2D maps and optional swappable backends (not used in the benchmark); and **(d)** Hungarian peak alignment and the production ranker (evaluated), plus interactive workbench components built with Gemini (UI scorer, open-world Student- _t_ tiers, and diagonal parity auditing; the inset red dot labeled “Outlier _−_ 5.9 ppm” illustrates a competing isomer’s off-diagonal 13C residual). Full specifications and evaluated-script differences are documented in the Supplementary Information.

<!-- p. 8 -->

Chemically Grounded Agentic NMR Structure Elucidation

8

The default `sota_5fold` mode evaluates each conformer with the five<sup>1</sup> H cross-validation folds and the all-nucleus<sup>13</sup> C checkpoint of the unmodified public NMRNet release, built on the Uni-Mol 3D transformer [47, 48] and loaded through `ai2_kit` [65], with symmetry pooling. For inverse elucidation, the default forward path pairs these direct 3D neural shift predictions with fixed empirical solvent heuristics (the neural network itself is not solvent-conditioned; heuristics cover labile-proton hydrogen bonding, protic H/D exchange, and functional-group solvent offsets across four solvents, with one benchmark target in C5D5N outside that set) and applies no per-candidate fitting or empirical rescaling (Guardrail #1). An optional post-processing chemical-group calibration layer—Empirical-Bayes labile shrinkage, SMARTS functional-group offsets, and 3D physical descriptors (McConnell carbonyl anisotropy [66], Johnson–Bovey ring currents [67], Grant–Cheney _γ_ -gauche shielding [68], and Gasteiger charges [69])—is evaluated only in the standalone forward benchmarks of Table 1 (where it chiefly improves labile protons) and is not used for inverse ranking. Predicted 2D correlations (gCOSY, edited HSQC, gHMBC, and NOESY/ROESY within 4.0 Å) are anchored to the 1D equivalence groups, so their coordinates match the 1D shifts by construction, and `nmrsim` [70] renders Lorentzian multiplets. Optional swappable backends (a physics fallback, graph neural networks, and GIAO-DFT) were not used in the benchmark (forward-engine and backend details in the Supplementary Information).

**Figure 2d — Alignment, guardrails, production ranker, and open-world confidence** _(Layer 1, Figure 2c, is described in Section 2.1)._ Experimental peaks are assigned to predicted equivalence groups by minimum-cost bipartite matching (Hungarian algorithm [71, 72]) with stoichiometry-bounded slot expansion, so no two peaks claim one atom and no prediction is snapped to an experimental frequency; MAEs are computed after this assignment. Three spectroscopic groundedness guardrails govern Stage 4. Guardrail #1 evaluates direct forward residuals with zero per-candidate calibration degrees of freedom, extending raw-versus-scaled comparison practice [73]. Guardrail #2, building on pairwise two-isomer comparison (CP3) [74], isolates the locus of structural divergence (non-MCS atoms plus a one-bond shell, found with `rdFMCS` ) and measures how strongly a global average dilutes local error:

![Figure](../../../_media/nmr-pdf/p008-1.webp)

<!-- Start of picture text -->
η dil = MAEdiag<br>MAEglobal<br><!-- End of picture text -->

Guardrail #3 rejects naive peak-count heuristics by reconciling symmetry, accidental overlap, heteronuclear splitting, and exchange physics. A six-part expert spectroscopic judge records the rationale (divergence mapping, local electronic and steric trends, coupling topology, local forward residuals, fatal flaws, and verdict; Supplementary Information).

The **production ranker** that produces all benchmark results merges the Stage-1 consensus score _S_ P1 with the open-world objective Ψ:

<!-- Start of picture text -->
M 1 = 0.55 max( S P1, Ψ) + 0.25  S P1 + 0.20 Ψ, S cum = max (︁ S P1, M 1 seeded, M 1 blind )︁<br><!-- End of picture text -->

_S_ P1 maps each Stage-1 candidate’s<sup>13</sup> C and<sup>1</sup> H MAEs (using a single shared problem-level reference offset, with zero per-candidate degrees of freedom; Guardrail #1), hard-gate status, and Stage-1 consensus vote _v_ (5/5 for the Stage-1 consensus winner) onto a bounded score, and Ψ combines a degree-of-freedom-balanced shift loss, a six-axis spectroscopic pattern score, and soft-gate penalties for candidates in the seeded and blind pools. Ties are broken by the mean active score and then by lower<sup>13</sup> C and<sup>1</sup> H MAE. A separate five-tier 100-point workbench scorer serves interactive analysis only and was not used for benchmark results. In the interactive workbench, scientists Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 9 -->

9

can evaluate closely ranked candidates side by side while accessing Stage-1 predictor proposals and stage consensus logs, forward-predicted 1D spectra and predicted 2D correlations, and the six-part chemical-reasoning judge verdicts (Section 3.5, Figure 6). For open-world confidence, a compound-symmetric Student- _t_ likelihood with an unseen-isomer reserve hypothesis _H_ 0 maps each result onto high-confidence, ambiguous, or underdetermined tiers. Exact ranker equations, workbench scoring, confidence tiers, and differences between the reference specification and the evaluated scripts are documented in the Supplementary Information.

### 2.3 Evaluation Protocol, Metrics, and Statistical Analysis

**Protocol.** Elucidation agents received only the molecular formula, solvent, and experimental 1D<sup>1</sup> H/<sup>13</sup> C peak lists, with no ground-truth structures and no web or spectral-database access; all benchmark tests were run blind. All standalone single-agent baselines received the same formula, solvent, and peak lists in the standard RDKit-only single-agent environment, without the pipeline’s NMR forward-simulation and spectroscopic verification tools (Table 3). Because all 20 benchmark spectra originate from published open-access articles (NMRBank / PubMed Central), runtime isolation prevents lookup during inference but cannot exclude prior exposure during model pretraining. The released pipeline includes a file-access isolation hook and an anti-forbidden-imports check to help researchers isolate and run blind analyses (Supplementary Information).

**Grading and metrics.** Level-1 (IK14) grading compares the first 14 characters of the InChIKey (the connectivity block) and ignores stereochemistry; all accuracy statistics are Level-1. The pipeline also proposes a preferred 3D stereoisomer (Level-2) for researchers to compare; no Level-2 statistics are reported. Similarity is reported as Level-1 Morgan Tanimoto (radius 2, 2,048 bits) and Normalized Levenshtein (normalized inverse edit-distance similarity between canonical SMILES). Benchmark ranking and MAEs use the default forward path without per-candidate calibration (Section 2.2).

**Search configurations and routing.** _Stage-1 Flat_ is the Stage-1 Level-1 consensus pool under hard gates only; _Seeded Multi-Stage_ refines Level-1 and Level-2 candidates from seeded pools, isolated from blind runs; and _Blind Cold-Start Deep_ runs multi-stage elucidation _ab initio_ (Supplementary Information). The _uncapped union_ is the deduplicated set of candidates from all three configurations, and _hard-gate survivors_ (clean candidates) pass all 25 hard gates. In the benchmark study, all three configurations were executed per target; _Early Consensus_ (when both seeded and blind configurations confirm the Stage-1 Rank #1 connectivity) versus _Deeper Search_ (when either disagrees) is therefore a retrospective cohort classification (Section 3.3).

**Statistics.** Cohort comparisons use two-sided Mann–Whitney _U_ tests (SciPy [72] default: exact when there are no ties, asymptotic with continuity correction otherwise); ratios of routing-defined quantities are reported descriptively because the routing rule defines the cohorts. Binomial accuracies carry Wilson 95% intervals.

## 3 Structure Prediction and Convergence

When chemists determine a chemical structure from spectroscopic data such as NMR, heuristics for narrowing possible structures—relying on mechanistic expectations and familiar scaffolds—become strained as molecular weight, ring fusion, heteroatoms, and contiguous stereocenters generate dozens to hundreds of chemically valid look-alikes (Sections 3.3–3.4). We evaluate the agentic pipeline without database lookup across forward simulation accuracy (Section 3.1, Table 1), inverse elucidation on five illustrative targets and a six-system 20-compound benchmark (Section 3.2, Figure Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 10 -->

10

3, Tables 2–3), adaptive candidate search breadth (Section 3.3, Figure 4, Table 4), diagonal parity analysis (Section 3.4, Figure 5), and interactive disambiguation (Section 3.5, Figure 6). Extended benchmark tables are provided in the Supplementary Information.

### 3.1 Forward NMR Simulation Benchmarks, Data Provenance, and Invariant Certification

Because the agentic pipeline uses forward simulation as its physical verifier, forward accuracy on both non-labile C–H and solvent-sensitive labile (OH, NH, SH, CO2H) protons is critical. We evaluate four experimental datasets:

- **CHESHIRE-Probe** (25 molecules in CDCl3) [75–77]: Tantillo’s probe set of strained cages, cumulated bonds, and heterocycles, with AIST SDBS reference spectra; no Probe Set molecule is in the NMRNet training data, but some post-calibration<sup>1</sup> H SMARTS rules and<sup>13</sup> C cage offsets were refined on Probe Set and benchmark molecules, so the set is not fully zero-shot when the optional chemical-group post-calibration layer is enabled.

- **Curated Evaluation Set** (87 molecules in four solvents) [78]: assembled in this study from NMRBank open-access molecules, the 20 proteinogenic L-amino acids, solvent and reference standards, and literature synthetics.

- **nmrshiftdb2 2018 validation split** (1,401 molecules) [30, 47]: the NMRNet benchmark split, which also tuned the 5-fold<sup>1</sup> H convex fold weights, so its MAE is partly in-sample.

- **NMRGym stratified evaluation set** (6,000 molecules, 17 solvents, 60–1,200+ Da) [79, 80]: a stratified sample of a scaffold-split corpus aggregating NMRBank, nmrshiftdb2, HMDB, and SDBS (may include NMRNet training molecules).

Deterministic verification suites additionally certify 1D-to-2D alignment, stereochemical and heteronuclear edge cases, and solvent-exchange behavior; equivalent verification checks and solvent specifications are released in the Supplementary Information.

**Table 1:** Forward NMR Simulation Accuracy, Data Provenance, and Invariant Certification

|**Benchmark Dataset**|**Evaluated Bench-**<br>**mark Scope**|**Non-Labile** <sup>1</sup>**H**<br>**MAE**|**Median Ab-**<br>**solute Error /**<br>**RMSE**|_R_<sup>2</sup>|**Within**<br>_≤_0.20**ppm**|**Key Scientific &**<br>**Systems Highlights**|
|---|---|---|---|---|---|---|
|**CHESHIRE-Probe**[75–<br>77]|25 molecules (64 <sup>1</sup>H<br>groups inCDCl3,<br>80 <sup>13</sup>C groups)|**0.103 ppm**|0.052 /<br>0.159 ppm|**0.994**|**87.5%**|Strained cages &<br>heterocycles; explicit-<br>H graph retention|
|**Curated Evaluation Set**<br>[78]|87 molecules (404<br>1Hgroups: 374<br>C–H, 30 labile; 848<br>explicit H)|**0.122 ppm**|0.071 /<br>0.218 ppm|**0.992**|**84.5%**|**98.5%**exact topic-<br>ity;**100%**labile ID;<br>labile MAE 1.005_→_<br>0.568 ppm|
|**nmrshiftdb2 (2018**<br>**Validation Split)**[30,47]|1,401 molecules<br>(17,034 protons)|**0.101 ppm**|0.037 /<br>0.324 ppm|**0.985**|**91.2%**|Large-scale validation<br>(split also tuned 5-<br>fold weights)|
|**NMRGym Stratified**<br>**Evaluation Set**[30,77–<br>80]|6,000 molecules<br>(103,306 groups; 17<br>solvents; 60–1,200+<br>Da)|**0.168 ppm**|**0.088**/<br>0.334 ppm|**0.979**|**79.7%**|**100%**completion;<br>labile MAE_−_**28.1%**;<br>phenolic Ar–OH<br>_−_**78.3%**(3.214_→_<br>0.699 ppm)|
||||||_C_|_ontinued on next page_|

<!-- p. 11 -->

Chemically Grounded Agentic NMR Structure Elucidation

11

_Table 1 (continued)_

|**Benchmark Dataset**|**Evaluated Bench-**<br>**mark Scope**|**Non-Labile** <sup>1</sup>**H**<br>**MAE**|**Median Ab-**<br>**solute Error /**<br>**RMSE**|_R_<sup>2</sup>|**Within**<br>_≤_0.20**ppm**|**Key Scientific &**<br>**Systems Highlights**|
|---|---|---|---|---|---|---|
|**Verification & Multi-**<br>**Solvent Invariant Suites**|1D/2D, stereo-<br>chemical, het-<br>eronuclear, and<br>solvent-exchange<br>checks (equiva-<br>lents released in<br>the Supplementary<br>Information)|**100% PASS**|**100%**RDKit<br>[56] invariants|—|—|**0 ppm**1D-to-2D drift;<br>0 one-bond <sup>1</sup>_J_CH in<br>gHMBC; 0 quaternary<br>C in HSQC|

_Note:_ Forward NMR simulation accuracy across four experimental datasets (with optional post-processing calibration; inverse elucidation uses the default forward path, Section 2.2) and deterministic verification suites.

Table 1 shows that forward simulation is accurate and robust enough to act as a verifier: sub0.17 ppm non-labile<sup>1</sup> H MAE with 100% processing completion (0 failures) across 6,000 NMRGym molecules spanning 17 solvents and 60 to more than 1,200 Da; a 78.3% reduction in phenolic Ar–OH error (3.214 _→_ 0.699 ppm) from optional Empirical-Bayes labile-proton post-calibration (Stage A), addressing a major error source in automated<sup>1</sup> H prediction [5]; and coordinate-locked predicted 2D maps anchored to their parent 1D resonances (Section 2.2 and the Supplementary Information).

### 3.2 Inverse Elucidation and Cross-Model Comparison

All 20 targets of the inverse benchmark are experimental 1D<sup>1</sup> H and<sup>13</sup> C NMR spectra published in peer-reviewed open-access journals. The 20-compound experimental benchmark was designed to challenge the base agent: 10 compounds were selected from cases difficult for standalone Gemini 4 Argon, and 10 were sampled at random from the remaining pool (NMRBank / PubMed Central [78]; 18/20 in the scaffold-held-out NMRGym test split [79] and 2/20 NMRBank-only; 0/20 in NMRGym train/validation). On this benchmark, the agentic pipeline (operated by an Agents Team with Gemini 4 Argon) reaches 95.0% (19/20) Level-1 Top-1 against 50.0%–80.0% for five standalone frontier LLMs (Table 3). All systems are graded at Level-1 (IK14) on the same 20 targets, and the complete experimental set is provided in the Supplementary Information and `benchmark_20_experimental.json` (the two NMRBank-only compounds are Targets 14 and 15). The five head-to-head targets in Figures 1 and 3 and Table 2 are illustrative examples, not a random sample; they show how standalone Model Responses fail and how the agentic pipeline addresses each error mode.

**Table 2:** Quantitative Comparison of Agentic Pipeline and Standalone Outputs on Five Illustrative Targets

|**Target & Condi-**<br>**tions**|**Agentic Pipeline Elucidation**<br>**(Level-1 SMILES**_·_**14-character**<br>**InChIKey**_·_**Topology & Stereo)**|**Standalone Model Response**<br>**(Level-1 SMILES**_·_**14-character**<br>**InChIKey**_·_**Similarity)**|**Experimental NMR Evidence Against**<br>**the Standalone Output**|
|---|---|---|---|
|**Target 1**_·_<br>**C**16**H**23**NO**2 _(Fig-_<br>_ure 1)_<br>CDCl3 _·_261.36 Da<br>_·_IHD=6<br>15 <sup>13</sup>C, 13 <sup>1</sup>H<br>peaks|`CC1=CC(=NOC(=O)C2CCCC2)`<br>`C2CC1C2(C)C`<br>`LXTHXZKDALIAFJ`_·_**Tanimoto =**<br>**1.00, Normalized Levenshtein =**<br>**1.00**<br>3 rings (bicyclo[3.1.1]heptene +<br>cyclopentyl) acyl-oxime; 2 chiral +<br>1(_Z_)C=N (25/25 gates)|`Cc1cc(=O)nc(C2CC(C)(C)`<br>`C3CCCCC23)o1`<br>`SRWWAFLIQFZEAY`_·_**Tanimoto =**<br>**0.18, Normalized Levenshtein**<br>**= 0.38**<br>1,3-oxazin-4-one decoy (0/3<br>chiral assigned)|Global <sup>13</sup>CMAE (2.14 ppm) masks<br>a**1.48**_×_**larger diagnostic error**<br>(3.17 ppm; maximum 4.56 ppm at<br>_δC_49.7 _→_54.3ppm); predicts 16 car-<br>bon signals (15 observed; accidental<br>isochrony at_δC_25.9ppm) and a vinylic<br>quartet (_δH_5.59) instead of the observed<br>verbenone doublet (_δH_6.35;_−_0.76 ppm).<br>_Continued on next page_|

<!-- p. 12 -->

Chemically Grounded Agentic NMR Structure Elucidation

12

_Table 2 (continued)_

|**Target & Condi-**<br>**tions**|**Agentic Pipeline Elucidation**<br>**(Level-1 SMILES**_·_**14-character**<br>**InChIKey**_·_**Topology & Stereo)**|**Standalone Model Response**<br>**(Level-1 SMILES**_·_**14-character**<br>**InChIKey**_·_**Similarity)**|**Experimental NMR Evidence Against**<br>**the Standalone Output**|
|---|---|---|---|
|**Target 2**_·_<br>**C**13**H**12**N**2**O**4 _(Fig-_<br>_ure 3A & Figure_<br>_6)_<br>CDCl3 _·_260.25 Da<br>_·_IHD=9<br>13 <sup>13</sup>C, 8 <sup>1</sup>H peaks|`COC(=O)C=Cc1ccc2cncc(C(=O)`<br>`OC)n12`<br>`OXXJCTPGBYYUDW`_·_**Tanimoto =**<br>**1.00, Normalized Levenshtein =**<br>**1.00**<br>2 rings (pyrrolo[1,2-_a_]pyrazine)<br>(_E_)-acrylate diester; 1(_E_)C=C<br>(25/25 gates)|`COC(=O)C=Cc1cc(C(=O)OC)`<br>`n2cnccc12`<br>`RQOCIFQAECYTKH`_·_**Tanimoto =**<br>**0.43, Normalized Levenshtein**<br>**= 0.62**<br>Pyrrolo[1,2-_c_]pyrimidine core<br>isomer + unassigned C=C|Shared acrylate/ester arms (63.2% MCS)<br>dilute global <sup>13</sup>CMAE (2.44 ppm)<br>versus a**1.54**_×_**diagnostic MAE**<br>(3.77 ppm; maximum 6.93 ppm at<br>_δC_135.2_→_142.1ppm); predicts coupled<br>pyrimidineCH=CHdoublets instead<br>of the observed uncoupled pyrazine<br>singlets (_δH_8.93, 8.24).|
|**Target 3**_·_<br>**C**19**H**28**O**4 _(Fig-_<br>_ure 3B)_<br>CDCl3 _·_320.43 Da<br>_·_IHD=6<br>19 <sup>13</sup>C, 15 <sup>1</sup>H<br>peaks|`CC1(C(=O)O)CCCC2(C)`<br>`C3CCC4CC3(CCC12)CC(=O)O4`<br>`YOMYRDAAKWBDEC`_·_**Tanimoto =**<br>**1.00, Normalized Levenshtein =**<br>**1.00**<br>**Bridged tetracyclic**[6,6,6,6]_ent_-<br>kaurane-derived Baeyer–Villiger<br>lactone acid [81];**6/6 chiral cen-**<br>**ters specified**(25/25 gates)|`CC1(C(=O)O)CCCC2(C)`<br>`C3CCC4CC3(CCC12)CC(=O)`<br>`O4`<br>`YOMYRDAAKWBDEC`_·_**Level-1**<br>**Tanimoto = 1.00, Normalized**<br>**Levenshtein = 1.00**<br>Flat 2D output (0/6 chiral<br>centers specified)|Recovers the 2D skeleton but leaves all<br>**6 stereocenters undefined**(2<sup>6 </sup>= 64<br>configurations), failing`STEREO_GATE_1`;<br>the pipeline’s Rank #1 leads the closest<br>distinct constitution (`ORMPXOJZGMHTIN`)<br>by+7.60 points (production ranker),<br>and the C-4 carboxyl epimer requires 2D<br>NOESY.|
|**Target 4**_·_<br>**C**21**H**22**N**2**O**2<br>_(Figure 3C)_<br>CD3OD_·_<br>334.42 Da_·_<br>IHD=12<br>18 <sup>13</sup>C, 15 <sup>1</sup>H<br>peaks|`CN1CC2(C=CC(N)C2)c2ccc(C(=O)`<br>`OCc3ccccc3)cc21`<br>`VXZNWMWSNXKUGZ`_·_**Tanimoto =**<br>**1.00, Normalized Levenshtein =**<br>**1.00**<br>4 rings [5,5,6,6]<br>spiro[cyclopentene-1,3<sup>_′_</sup>-indoline]<br>benzyl ester;**2/2 chiral**(25/25<br>gates)|`CN1CC2(c3ccc(C(N)=O)c(`<br>`OCc4ccccc4)c3)C=CC1C2`<br>`QYAIRPMKRKAHGX`_·_**Tanimoto =**<br>**0.41, Normalized Levenshtein**<br>**= 0.42**<br>Bridged azanorbornene ben-<br>zamide +_ortho_-aryl ether (0/2<br>chiral)|A broad 2H exchangeable resonance<br>(_δH_8.56, br s) inCD3ODmisleads the<br>baseline into a primary benzamide and<br>_ortho_-benzyl aryl ether (32.0% MCS;<br>**largest** <sup>13</sup>**C outlier 8.84 ppm**at_δC_58.6_→_<br>67.4 ppm).|
|**Target 5**_·_<br>**C**31**H**27**N**3**O**6<br>_(Figure 3D)_<br>DMSO-_d_6 _·_<br>537.57 Da_·_<br>IHD=20<br>31 <sup>13</sup>C, 15 <sup>1</sup>H<br>peaks|`COc1cc(-c2cc(OC)`<br>`c3ccccc3c2OC)c(OC)cc1-c1ccc(`<br>`C=NNC(=O)c2ccccn2)o1`<br>`PHWZRUCYFLCHNL`_·_**Tanimoto =**<br>**1.00, Normalized Levenshtein =**<br>**1.00**<br>5 rings; tetramethoxy 2,5-furan<br>(_E_)-acylhydrazone (25/25 gates)|`COc1cc2c(ccc3cc(OC)c(`<br>`N(c4cc(O)c(OC)c(OC)c4)`<br>`c4nc5ccccc5[nH]4)cc32)cc1O`<br>`FFJDCLCJBYTWFY`_·_**Tanimoto =**<br>**0.18, Normalized Levenshtein**<br>**= 0.49**<br>Collapsed 6-ring phenanthrene-<br>benzimidazole|High-molecular-weight scaffold mis-<br>assignment (32.5% MCS): introduces<br>**3 labile OH/NH protons**(1 observed<br>CONHat_δH_12.25),**6 rings**(versus 5),<br>and**0 acyl carbonyls**, violating the acyl-<br>carbonyl veto (_δC_160.82ppm; maximum<br>∆_δC_ =10.99 ppm).|

_Note:_ Level-1 head-to-head comparison on five illustrative targets (Figures 1, 3, and 6); full per-target records are provided in the Supplementary Information.

Table 2 documents five failure modes resolved by the agentic pipeline: a heterocyclic oxazinone decoy (Target 1), MCS-diluted core regioisomerism (Target 2), missing stereochemical specification in a 64-isomer bridged tetracyclic scaffold (Target 3), protic labile-amine functional-group transposition (Target 4), and high-molecular-weight IHD = 20 scaffold collapse (Target 5). Per-target peak lists, verified structures, and competitor records are provided in the Supplementary Information.

#### Cross-Model Performance on the 20-Compound Experimental Benchmark

Benchmarking five standalone frontier LLMs alongside the **Agentic Pipeline (Agents Team, Gemini 4 Argon)** across all n = 20 spectra without database lookup ( **Table 3** ) is consistent with frontier LLMs emerging as capable analytical tools over experimental observables, and separates two contributions— **generational base-LLM scaling** and **tool-grounded agentic verification**. Under the production ranker (Ψ, _S_ P1, _M_ 1, _S_ cum; Section 2.2 and the Supplementary Information), the agentic pipeline (operated by an Agents Team with Gemini 4 Argon) reaches 95.0% (19/20) Level-1 Top-1, 100.0% (20/20) Level-1 Top-3, and a mean Level-1 Morgan Tanimoto of 0.98. Alternative Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 13 -->

13

![Figure](../../../_media/nmr-pdf/p013-1.webp)

**Figure 3:** Head-to-head comparison of structures elucidated by the **Agentic Pipeline** (left, emerald; Level-1 Tanimoto = 1.00, Normalized Levenshtein = 1.00) versus standalone **Model Responses** (right, crimson) across four illustrative targets: **(A)** C13H12N2O4 in CDCl3 (standalone: Tanimoto = 0.43, Normalized Levenshtein = 0.62); **(B)** bridged tetracyclic C19H28O4 in CDCl3 (Level-1 Tanimoto = 1.00, Normalized Levenshtein = 1.00 for both; the pipeline specifies all 6/6 chiral centers, whereas the standalone response is a flat 2D structure with 0/6 specified); **(C)** spirocyclic C21H22N2O2 in CD3OD (standalone: Tanimoto = 0.41, Normalized Levenshtein = 0.42); and **(D)** high-molecular-weight C31H27N3O6 in DMSO- _d_ 6 (standalone: Tanimoto = 0.18, Normalized Levenshtein = 0.49). Displayed metrics report Level-1 Morgan Tanimoto (radius 2) and Normalized Levenshtein (labeled "Levenshtein" in the figure); printed SMILES are Level-1 (connectivityonly), whereas drawn structures display RDKit stereodescriptors.

<!-- p. 14 -->

Chemically Grounded Agentic NMR Structure Elucidation

14

#### aggregation schemes exist; we report the production ranker.

**Table 3:** Cross-Model Performance and Within-Backbone 2 _×_ 2 Ablation on the 20-Compound Experimental Inverse NMR Benchmark (n = 20, Level-1)

**Table 3a — Cross-Model Comparison (Standalone Models versus Agentic Pipeline)**

|**Rank**|**Model / System**|**Level-1 Top-1**<br>**(95% CI)**|**Exact**<br>**(n = 20)**|**Mean**<br>**Tanimoto**|**Gain over Argon**<br>**(pp / Tanimoto)**|**Role**|
|---|---|---|---|---|---|---|
|**1**|**Agentic Pipeline (Agents**<br>**Team, Gemini 4 Argon)**|**95.0%**<br>(76.4–99.1%)|**19/20**|**0.98**|+**45.0 (1.90**_×_**) /**<br>+**0.29**|Base agent + NMR verifier<br>(100% Top-3; standalone<br>Top-3 unmeasured)|
|**2**|**Gemini 4 Neon**|**80.0%**<br>(58.4–91.9%)|**16/20**|**0.89**|+**30.0 (1.60**_×_**) /**<br>+**0.20**|Strongest standalone model|
|**3**|**Claude Opus 5.5 Max**|**75.0%**<br>(53.1–88.8%)|**15/20**|**0.86**|+25.0 (1.50_×_) /<br>+0.17|External standalone model|
|**4**|**Gemini 4 Carbon**|**75.0%**<br>(53.1–88.8%)|**15/20**|**0.83**|+25.0 (1.50_×_) /<br>+0.14|Mid-generation Gemini<br>standalone|
|**5**|**OpenAI GPT-6-Astra Max**|**55.0%**<br>(34.2–74.2%)|**11/20**|**0.73**|+5.0 (1.10_×_) /<br>+0.04|External standalone baseline|
|**6**|**Gemini 4 Argon**|**50.0%**<br>(29.9–70.1%)|**10/20**|**0.69**|Baseline (0.0 / 0.00)|Base agent (RDKit only)|

**Table 3b — Within-Backbone 2** _×_ **2 Factorial Ablation on Gemini 4 Argon (n = 20, Level-1 Top-1 Exact Match)**

|**Orchestration Regime (Gemini**|**RDKit Only (No NMR**|+**NMR Verification Tool (Forward**|**Tool Lift (pp)**|
|---|---|---|---|
|**4 Argon)**|**Verification Tool)**|**Simulator & Chemical Gates)**||
|**Single Agent**|**50.0%**(10/20; 95% CI 29.9–70.1%)|**65.0%**(13/20; 95% CI 43.3–81.9%)|+**15.0**|
|**Agents Team (Teamwork)**|**35.0%**(7/20; 95% CI 18.1–56.7%)|**95.0%**(19/20; 95% CI 76.4–99.1%)|+**60.0**|

_Note:_ Level-1 (IK14) exact-match comparison (Table 3a; parentheticals show Wilson 95% intervals) and frozen-model, inference-time 2 _×_ 2 ablation on Gemini 4 Argon (Table 3b; no RL or model training) across the 20 blind targets without database lookup (dataset in the Supplementary Information). All standalone baselines and “RDKit Only” cells ran in the standard RDKit-only environment without the NMR forward simulator or spectroscopic gates; contrasts are n = 20 point estimates (not tested statistically).

Three results follow from Table 3. First, standalone models span 50.0%–80.0% on this benchmark: within the Gemini 4 family, Level-1 Top-1 accuracy ranges from Gemini 4 Argon (50.0%, 10/20; Tanimoto 0.69) through Gemini 4 Carbon (75.0%, 15/20) to Gemini 4 Neon (80.0%, 16/20; 0.89), a +30.0-percentage-point gain that removes 60.0% of Argon’s failures, and Gemini 4 Neon leads Claude Opus 5.5 Max (75.0%) and OpenAI GPT-6-Astra Max (55.0%). Continued base-model advances may therefore expand both standalone problem-solving power and the reasoning ceiling available to verifier-grounded agent pipelines. Second, the primary controlled comparison is within-backbone test-time scaling on Gemini 4 Argon (Table 3b). Adding the NMR verification tool to a single Argon agent raises Level-1 exact match from 50.0% (10/20) to 65.0% (13/20; +15.0 percentage points), whereas running the Agents Team with RDKit only—without the forward NMR verification tool—lowers accuracy to 35.0% (7/20; _−_ 15.0 percentage points; overlapping Wilson 95% intervals at n = 20, point estimates not tested statistically). That regression is consistent with CRITIC [55], plausibly because strong adversarial critique without a discriminative spectroscopic oracle causes agents to second-guess valid candidates. Combining the Agents Team with the NMR verification tool reaches 95.0% (19/20; +45.0 percentage points over single-agent Argon, +30.0 percentage points over single-agent plus verifier, and +60.0 percentage points over Agents Team without verifier; mean Morgan Tanimoto 0.98, +42.3% relative). Stronger standalone models in Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 15 -->

15

Table 3a serve as capability reference points rather than compute-matched baselines (the pipeline uses multi-turn reasoning and 16–387 forward simulations, and at n = 20 the Wilson 95% intervals for the Argon-operated pipeline [76.4–99.1%] and standalone Gemini 4 Neon [58.4–91.9%] overlap); the same agentic harness can be paired with stronger models such as Neon on harder benchmarks. Third, the agentic pipeline is near the ceiling of this benchmark. Its single Top-1 miss is Target 20 (C32H32N4O4), where it selects `LYWHUTJBNBFHFZ` (Morgan Tanimoto 0.66 to the true structure) and ranks the true structure `YVALSJCUAUTMPT` #2, 0.35 points behind. Because the current set leaves limited headroom to separate Argon-operated pipeline runs from stronger-backbone configurations (such as pairing the pipeline with Gemini 4 Neon), more challenging, scientifically relevant problems (Section 4) are needed to differentiate stronger models and agentic workflows. The extended benchmark summary, 2 _×_ 2 ablation notes, verification summaries, and full dataset are provided in the Supplementary Information.

### 3.3 Candidate Search Breadth and Adaptive Depth

A central systems question is how many candidate structures must be generated and physically verified before an elucidation converges, and whether verification compute should be allocated uniformly or adaptively. We audited candidate-pool depth under the blind-test protocol across all 20 targets (222–880 Da, 16–63 heavy atoms, IHD = 5–22; CDCl3, DMSO- _d_ 6, CD3OD, C5D5N) and the three search configurations (Section 2.3).

**Early Consensus** (12/20 targets) evaluates 16–38 candidates at Stage 1 (mean 27.7, median 31.0, total 332), whereas **Deeper Search** (8/20) evaluates 198–387 candidates across the uncapped union (mean 284.0, median 276.5, total 2,272), a 10.26 _×_ mean (8.92 _×_ median) expansion reported descriptively because the routing rule defines the two cohorts. On this 20-compound set, Deeper Search changes no Level-1 Top-1 outcome: it retains the Stage-1 pick on 7 of these 8 targets (run alone, the seeded and blind configurations place a close contender at Rank #1 on most of them, and the production ranker’s aggregation preserves the Stage-1 pick), while the remaining target, Target 20 (344 gate-clean contenders), remains ranked #2 (Section 3.2). Its scientific role is adversarial stress-testing rather than Top-1 lift on this set: starting from Stage-1 seeds and cold starts, it surfaces close low-residual constitutional isomers and stereoisomers so that score margins and open-world confidence tiers reflect residual spectroscopic ambiguity and present near-tied alternatives for chemist review.

**Table 4:** Cohort Statistics: Early Consensus (n = 12) versus Deeper Search (n = 8) and Adaptive Compute Economy

|**Metric (Blind 20-Compound**<br>**Benchmark)**|**Early Consensus (n = 12,**<br>**60%)**|**Deeper Search (n = 8, 40%)**|**Contrast & Two-Sided**<br>**Mann–Whitney** _p_|
|---|---|---|---|
|**Adaptive Candidates Considered**<br>(mean_±_SD_·_median_·_IQR_·_<br>range_·_sum)|27.7_±_7.3_·_median 31.0<br>IQR 21.0–32.3_·_16–38_·_sum<br>**332**|284.0_±_63.3_·_median 276.5<br>IQR 237.3–324.8_·_198–387_·_sum<br>**2,272**|**10.26**_×_**mean**(8.92_×_me-<br>dian)<br>descriptive (by construc-<br>tion)|
|**Adaptive Unique Level-1 Consti-**<br>**tutions**(mean_·_median_·_sum)|27.7_·_median 31.0_·_sum 332|273.8_·_median 276.5_·_sum<br>2,190|**9.89**_×_**mean**(descriptive)|
|**Adaptive Hard-Gate Survivors**<br>(mean_·_median_·_range_·_sum)|22.6_·_median 24.0_·_9–38_·_sum<br>271|188.1_·_median 182.0_·_61–344_·_<br>sum 1,505|**8.33**_×_**mean**(descriptive)|
|**Same-Budget Blind Cold-Start**<br>**Deep Pool**(both cohorts un-<br>capped)|168.1_±_60.9_·_median 148.5<br>(71–277)|239.6_±_50.5_·_median 243.5<br>(174–310)|**1.43**_×_**mean**(1.64_×_median;<br>_n_1 =12,_n_2 =8, _p_=0.016)|

_Continued on next page_ Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 16 -->

16

_Table 4 (continued)_

|**Metric (Blind 20-Compound**<br>**Benchmark)**|**Early Consensus (n = 12,**<br>**60%)**|**Deeper Search (n = 8, 40%)**|**Contrast & Two-Sided**<br>**Mann–Whitney** _p_|
|---|---|---|---|
|**Same-Budget Uncapped Union**<br>**(Level-1 and Level-2)**(both co-<br>horts uncapped)|209.4_±_67.0_·_median 197.5<br>(105–332)|284.0_±_63.3_·_median 276.5<br>(198–387)|**1.36**_×_**mean**(1.40_×_median;<br>_n_1 =12,_n_2 =8, _p_=0.021)|
|**Margin, Rank #1 versus Best**<br>**Distinct Constitution**(mean_·_<br>median_·_range)|+**11.36 points**_·_median 9.38<br>(4.36–25.20; n = 10)|+**5.70 points**_·_median 5.91<br>(0.35–9.26; n = 8)|**2.0**_×_**tighter**in Deeper<br>Search (_U_ = 65,_n_1 = 10,<br>_n_2 =8, _p_=0.027)|
|**Molecular Complexity**(molecular<br>weight_·_heavy atoms_·_IHD_·_<br>rotatable bonds)|361.6 Da_·_26.7 heavy atoms_·_<br>12.8 IHD_·_3.7 rotatable bonds|540.1 Da_·_39.1 heavy atoms_·_<br>15.9 IHD_·_5.6 rotatable bonds|**1.49**_×_**molecular weight**<br>(_p_ = 0.020),**1.47**_×_**heavy**<br>**atoms**(_p_=0.028)|
|**Final Top-1 Shift Accuracy**(<sup>13</sup>C<br>MAE / <sup>1</sup>H MAE)|1.31 ppm / 0.155 ppm|1.46 ppm / 0.164 ppm|Not significant (_n_1 =<br>12,_n_2 = 8; _p_ = 0.56 /<br>_p_ = 0.73); all 20: 1.37 /<br>0.159 ppm|
|**20-Target Retrospective Compute**<br>**Comparison**(versus Blanket<br>Uncapped Deep Search)|**2,604**adaptive-cohort to-<br>tal (130.2/target: 332 Early<br>[12.7%] + 2,272 Deeper<br>[87.3%])|**4,785**blanket uncapped total<br>(239.3/target; 3,069 clean =<br>64.1%)|_−_**2,181 evaluations**<br>**(**_−_**45.6%, retrospective**<br>**cohort comparison)**; online<br>savings require a prospec-<br>tive trigger|

_Note:_ Early Consensus (n = 12) versus Deeper Search (n = 8) cohort statistics across the 20 blind targets. Cohort comparisons use two-sided Mann–Whitney _U_ tests (SciPy [72], exploratory, uncorrected); routing-defined ratios are descriptive, and the Deeper Search margin includes Target 20 (selected versus true structure).

Table 4 and Figure 4 support three conclusions. First, in retrospective cohort accounting, concentrating Deeper Search on the 8 ambiguous targets places 87.3% of adaptive-cohort evaluations (2,272 of 2,604) on those 8 compounds—a _−_ 45.6% reduction in candidate evaluations ( _−_ 2,181 versus 4,785 blanket deep search) and a _−_ 42.7% reduction in logged deterministic CPU wall-clock time (11.5 s per compound for Early Consensus versus 218.3 s for full Deeper Search escalation) without losing any early lock. Because all three search configurations were executed per target to define the two cohorts, these reductions are retrospective rather than realized online; capturing them online would require a prospective early-exit trigger, such as a Stage-1 score-margin threshold. Second, the cohorts differ beyond the routing rule: under the same uncapped budget, Deeper Search targets generate 1.43 _×_ larger blind cold-start pools ( _p_ = 0.016) and 2.0 _×_ narrower margins between Rank #1 and the best distinct constitution (+5.70 versus +11.36 points, _U_ = 65, _n_ 1 = 10, _n_ 2 = 8, _p_ = 0.027), and they are 1.49 _×_ heavier (540.1 versus 361.6 Da, _p_ = 0.020), with 8 of 9 compounds below 400 Da locking early. Third, final shift accuracy does not separate the cohorts (1.46 versus 1.31 ppm<sup>13</sup> C MAE, _p_ = 0.56; 0.164 versus 0.155 ppm<sup>1</sup> H MAE, _p_ = 0.73), yet surfacing a mean of 188.1 gate-clean look-alikes per Deeper Search target leaves closely related regioisomers with nearly tied global shift averages, which Section 3.4 addresses. Per-compound rows, CPU profiling, and exploratory ring-count and rotatable-bond correlations are reported in the Supplementary Information.

### 3.4 Diagonal Parity: Global Averages versus Local Errors

Once candidate search surfaces dozens or hundreds of gate-clean regioisomers sharing 53–95% of their heavy atoms (Section 3.3), both manual peak-table inspection and global-MAE scorers face the same **signal-dilution effect**: when most simulated resonances fall inside normal tolerances, a lone 4.5–5.9 ppm<sup>13</sup> C or 0.40–0.51 ppm<sup>1</sup> H error is easily overlooked [18–27]. The pipeline therefore pairs Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 17 -->

17

![Figure](../../../_media/nmr-pdf/p017-1.webp)

**Figure 4:** Adaptive candidate search breadth across all 20 benchmark compounds under the blind-test protocol. **Panel (a):** Per-compound adaptive candidates considered (outer tinted bars) and hard-gate-clean survivors (solid bars) for **Deeper Search** (n = 8, ocean blue, 387 _→_ 198) versus **Early Consensus** (n = 12, emerald, 38 _→_ 16); the label “truth #2” marks the single Level-1 Top-1 miss (C32H32N4O4). Insets show paired stage escalation (29.0 _→_ 69.4 _→_ 196.7 _→_ 239.3 mean candidates, 8.25 _×_ union) and retrospective cohort compute comparison (2,604 versus 4,785 blanket-deep evaluations, _−_ 45.6%, realizable online only with a prospective trigger). **Panel (b):** Cohort comparisons and molecular-weight scaling across Early Consensus and Deeper Search; exact cohort statistics and Mann–Whitney _p_ -values are reported in Table 4.

<!-- p. 18 -->

Chemically Grounded Agentic NMR Structure Elucidation

18

![Figure](../../../_media/nmr-pdf/p018-1.webp)

**Figure 5:** Four-panel Diagonal Parity Analysis ( _δ_ pred versus _δ_ exp around _y_ = _x_ ) from the zero-offset 3D SE(3) forward engine comparing **Candidate #1** (Rank #1 true structure, emerald circles) against **Candidate #2** (closest Rank #2 isomer, crimson diamonds) across four targets in the 20-molecule benchmark: **(a)** C13H12N2O4 in CDCl3 (<sup>13</sup> C, 68.4% MCS; **Target 2**, ( _E_ )-alkene), **(b)** C16H23NO2 in CDCl3 (<sup>1</sup> H, 52.6% MCS; **Target 1**, ( _Z_ )-oxime under IUPAC 2013 CIP rules), **(c)** C22H17N5 in CD3OD (<sup>1</sup> H, 81.5% MCS), and **(d)** highmolecular-weight 7-ring C32H24N2O3S in DMSO- _d_ 6 (<sup>13</sup> C, 94.7% MCS). Bulk peaks cluster along _y_ = _x_ for both candidates, while diagnostic zoom insets and highlighted RDKit 2D divergence loci isolate clear local outliers that identify Candidate #1.

1D mirror spectra with **Diagonal Parity Graphs** that plot _δ_ exp against zero-offset _δ_ pred around _y_ = _x_ with tolerance bands ( _±_ 3.0 ppm for<sup>13</sup> C; _±_ 0.25 ppm for<sup>1</sup> H). **Figure 5** shows four such comparisons from the 20-compound benchmark (260–517 Da, 2–7 rings; CDCl3, CD3OD, DMSO- _d_ 6), overlaying **Candidate #1** (Rank #1 true structure) against **Candidate #2** (closest Rank #2 constitutional isomer). The four pairs were selected to illustrate the effect and are not a random sample.

Two findings follow from Figure 5 (per-panel values in the Supplementary Information). First, whole-molecule residuals hide local regioisomerism and can invert: most non-divergent nuclei fall inside the tolerance band for both candidates, compressing global MAE gaps to 0.045–0.069 ppm (<sup>1</sup> H) and 0.15–0.28 ppm (<sup>13</sup> C)—within forward-predictor noise—and in three of the four cases the auxiliary nucleus’s global MAE favors the wrong isomer. Second, divergence-locus reasoning isolates the error: removing the conserved MCS core (Guardrail #2), in the spirit of pairwise isomer comparison in CP3 [74], implements a physical analogue of step-level verification [60] and focuses comparison on 1–4 diagnostic nuclei (1.82 _×_ –2.77 _×_ dilution amplification; up to 3.00 _×_ locus MAE Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 19 -->

19

on Candidate #2). Local errors reach _−_ 5.90 ppm<sup>13</sup> C at C-1 of the Target 2 competitor (panel a), _±_ 0.51 ppm<sup>1</sup> H at the bridgehead and vinylic protons of the Target 1 competitor (panel b), +0.40 ppm<sup>1</sup> H in the inverted fusion isomer (panel c), and +4.52 ppm<sup>13</sup> C at the junction methine, corroborated by a _−_ 1.07 ppm<sup>1</sup> H shift, in the reversed cycloadduct (panel d), turning near-tied peak tables into clear, locally attributable discrepancies.

### 3.5 Interactive Workbench Analysis (Built with Gemini)

On close constitutional isomers such as **Target 2** (C13H12N2O4, 260.25 Da, 19 heavy atoms, IHD = 9, CDCl3), global shift averages barely separate the true structure from its closest distinct constitution, the pyrrolo[1,2- _c_ ]pyrimidine `QGZJOOAAEQCXOR` (68.4% MCS). Because chemists require transparent justification rather than a single score, **the interactive web workbench** ( `app.py` FastAPI backend [82] plus a zero-dependency browser frontend in `static/`; Supplementary Information) was built end-to-end with **Gemini** as an integrated verification interface ( **Figure 6** ).

The workbench exposes the evidence behind each ranking through four capabilities backed by the live verification API. First, it ranks look-alike regioisomers beyond global shift averages (Figure 6a). Second, one-click overlay, mirror, and stacked Lorentzian spectra compare any pool neighbor or a pasted SMILES, InChI, or MolBlock hypothesis ( `POST /api/compare_isomers` ), and chemists can submit new wet-lab peak lists for isolated blind elucidation ( `POST /api/reverse_nmr/custom_ experiments` ). Third, bidirectional atom-to-peak cross-highlighting links equivalence groups, shift tables, spectra, and 2D structures; on Target 2, MCS alignment isolates the single azine-ring transposition (C–CH=N versus N–CH=N) that decides the assignment (Figure 6b). Fourth, the six-part expert spectroscopic judge rationale accompanies every comparison, letting the chemist sign off on a 1D elucidation or export predicted _⋆_ Unique 2D cross-peak targets for a focused confirmation scan; a known HMBC bond-count limitation of the evaluated script is documented in the Supplementary Information.

<!-- p. 20 -->

Chemically Grounded Agentic NMR Structure Elucidation

20

![Figure](../../../_media/nmr-pdf/p020-1.webp)

**Figure 6:** Interactive NMR elucidation workbench built with Gemini, shown on C13H12N2O4 in CDCl3 ( **Target 2** ). **Left rail:** Four-layer architecture exposing deterministic gates, empirical solvent heuristics and forward simulation, the chemical-reasoning judge, and the live interface, with no spectral-database lookup. **Panel (a):** Level-1 constitutional leaderboard under the production ranker (182 candidates evaluated; top five collapsed to constitutions): `OXXJCTPGBYYUDW` scores 95.81 versus 91.45 for the closest distinct constitution `QGZJOOAAEQCXOR` (+4.36 points) and 89.59 for `KZNNPMMWOAPNFA`. Both leading isomers fit 12/13<sup>13</sup> C lines within _±_ 3 ppm (global<sup>13</sup> C MAE 1.27 versus 1.55 ppm; 1.34 ppm for Rank #1 with the source article’s own assignments). Global<sup>1</sup> H MAE slightly favors the competitor (0.149 ppm for Rank #1 versus 0.116 ppm for the competitor, per resolved peak, n = 8; 7/8 within _±_ 0.25 ppm for both), so the decision rests on the<sup>13</sup> C C-1 line. **Panel (b):** Head-to-head comparison (stacked experimental versus predicted 1D<sup>13</sup> C and<sup>1</sup> H sticks from the default forward simulator) with MCS-aligned, atom-mapped 2D structures: at the assigned C-1 resonance ( _δC_ 147.9 ppm), Rank #1 predicts 146.4 ppm (∆ = _−_ 1.5), whereas the competitor, in which the corresponding CH sits between the bridgehead pyrrole-type nitrogen and the azine nitrogen (N–CH=N), is predicted at 142.0 ppm (∆ = _−_ 5.9; 4.0 _×_ larger error). Experimental shifts and the C-1 assignment come from the source article; no 2D-NMR data are shown, and the 2D correlations in the left rail are predicted (prospective).

<!-- p. 21 -->

Chemically Grounded Agentic NMR Structure Elucidation

21

## 4 Summary

Determining the connectivity and stereochemistry of an isolated compound is only the starting point for designing new medicines, catalysts, and functional materials; the broader frontier is resolving how purposefully designed molecules dock, interconvert, and interact with proteins, nucleic acids, and host frameworks in solution and the solid state. Because such systems exhibit conformational exchange and crowded, overlapping multiplets, progress benefits from tight integration between experimental NMR observables and physically verified agentic inference. By isolating localized divergence sites rather than averaging residuals across conserved cores, the agentic pipeline targets the class of single-site misassignments described in Section 1.1 [18–20] (these cases were not tested here). Beyond isolated small organics, three experimental extensions could expand day-to-day chemical utility. First, coupling the verifier directly to raw time-domain free-induction decays and deep-learning pure-shift 1D spectra [2–4], building on automated spectrometer-to-structure workflows such as DP4-AI [39], would reduce manual peak-picking artifacts. Second, extending topicity gates and physics-informed SE(3) shift predictors to dynamic (hetero)aryl macrocycles [8], supramolecular foldamer–protein assemblies [15], multinuclear heterocycles (<sup>15</sup> N,<sup>19</sup> F,<sup>31</sup> P), biomolecular conformational ensembles [6, 7, 9], and solid-state catalytic molecular-sieve Brønstedacid sites [16] would broaden chemical scope. Third, connecting open-world ambiguity tiers with automated spectrometers [58, 59] could trigger targeted band-selective gHMBC or selective 1D nuclear Overhauser effect scans only when 1D data remain ambiguous.

On the 20-compound benchmark (Table 3), base-model scaling raises standalone Level-1 Top-1 accuracy from 50.0% (Gemini 4 Argon) to 80.0% (Gemini 4 Neon), and embedding Gemini 4 Argon in the full agentic pipeline raises it to 95.0% Top-1 and 100.0% Top-3 (mean Morgan Tanimoto 0.98), with the within-backbone 2 _×_ 2 ablation (Table 3b) suggesting that both multi-agent reasoning and the NMR verification tool contribute to the gain (65.0% single agent with verifier; 35.0% Agents Team without verifier). Because the agent layer is model-agnostic by design, other capable LLMs can be substituted within the same verified pipeline, and near-ceiling performance on this 20-compound set underscores the need for more challenging, scientifically relevant problems— spanning molecular weights _>_ 800–1,500 Da, poly-stereogenic natural products, unseparated mixtures, dynamic macrocycles, and biomolecular systems—to differentiate stronger reasoning backbones such as Gemini 4 Neon inside verified agentic loops.

**Limitations.** Physical, computational, and evaluation boundaries define the pipeline’s current scope and guide laboratory deployment. First, mirror-image ( _R_ )/( _S_ ) enantiomers yield mathematically identical spectra (∆ _δ ≡_ 0.000 ppm) in achiral solvents; the pipeline therefore proposes relative stereochemistry ( `DIASTEREOMERIC_OR_EZ_GROUP` ) and flags `ENANTIOMERIC_PAIR` targets where chiral derivatization, circular dichroism, optical rotation, or anomalous-dispersion X-ray diffraction is required for absolute configuration. Second, information-theoretically underdetermined 1D regimes—such as extended quaternary-carbon islands or silent bridges—are flagged by the underdetermined confidence tier, and the predicted _⋆_ Unique 2D maps target, rather than replace, experimental gHMBC or NOESY follow-up (Section 1.3). Third, static three-conformer `MMFF94s` Boltzmann ensembles do not capture millisecond exchange broadening, slow aromatic ring flips, or concentration-dependent self-association [6–9], pointing toward enhanced-sampling molecular dynamics or learned Boltzmann generators for large flexible macrocycles and biomolecules. Fourth, deterministic CPU profiling and retrospective adaptive cohort comparisons ( _−_ 45.6% evaluations and _−_ 42.7% logged deterministic CPU wall-clock time; realizable online only with a prospective early-exit trigger) are documented in Section 3.3; interactive LLM token counts are not reported, whereas the number of candidate molecules surveyed for each target and CPU profiling are re- Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 22 -->

22

ported in full in the Supplementary Information. Fifth, the evaluated setting assumes a known molecular formula, a single pure compound, and pre-picked experimental peak lists; impurities, unseparated mixtures, and peak-picking errors lie outside the benchmarked scope. Sixth, the 20-compound benchmark was curated based on difficulty for the single base agent (10 targets selected from cases difficult for standalone Gemini 4 Argon and 10 randomly sampled from the remaining pool); at n = 20, Wilson 95% intervals overlap across several comparisons (including 76.4–99.1% for the Argon-operated pipeline versus 58.4–91.9% for standalone Gemini 4 Neon), between-system and ablation contrasts were not tested statistically, and standalone models are base-model reference points rather than compute-matched competitors. In addition, because all 20 spectra come from published open-access articles, runtime isolation prevents lookup during inference but cannot exclude prior exposure during model pretraining, and while Table 3b isolates multi-agent orchestration versus the NMR verification tool, finer gate-level and stage-level ablations remain future work. Seventh, all accuracy statistics are Level-1 (IK14); the pipeline proposes and ranks 3D stereoisomers based on chemical principles and deterministic gates, and the single Top-1 miss (Target 20, `LYWHUTJBNBFHFZ`, Morgan Tanimoto 0.66; true structure ranked #2) underscores that closely ranked regioisomers should be reviewed by researchers, as near-tied candidates can reflect literature misassignments, subtle conformational differences, or changes in solvent and measurement conditions. Eighth, there are unreleased components in the evaluated pipeline (the accompanying Supplementary Information provides the reference specification and reconstruction guide for building a variant of the pipeline).

More broadly, these four architectural primitives—symbolic physical-law gates, physics-grounded forward verifiers, localized divergence attribution with stress-tested search depth, and contractlocked multi-agent regeneration—may extend beyond NMR spectroscopy to tandem mass spectrometry, X-ray powder diffraction, infrared and Raman spectroscopy, cryo-electron microscopy map fitting, and materials characterization wherever a fast forward physical model exists. The Supplementary Information and Data and Code Availability statement below describe how to regenerate and adapt a variant of the pipeline.

### Data and Code Availability

The complete 20-compound experimental benchmark (molecular formulas, solvents, experimental 1D<sup>1</sup> H and<sup>13</sup> C peak lists, Level-1/Level-2 reference SMILES and InChIKeys, and source provenance) and the two-part Supplementary Information are provided as arXiv ancillary files ( `anc/benchmark_20_experimental.json` and `anc/AgenticNMR_Supplementary_Information.pdf` ). The forward-model weights are the public NMRNet `sota_5fold` checkpoints [47] (Zenodo, doi:10.5281/ zenodo.19142375). Part I of the Supplementary Information documents the agentic architecture, chemical-principle engines, forward simulation, production ranker, and extended benchmark tables; Part II provides the reference specification for regeneration (pinned package versions, open JSON/REST schemas, verification tests, and optional calibrator tables), an Antigravity Teamwork reconstruction guide, and documented differences between the reference specification and the evaluated scripts. Some components of the evaluated pipeline are not released.

### Acknowledgements

We would like to thank Jane Shapiro, Sarvesh Bhardwaj, Yajit Jain, Vincent Cohen-Addad, Lalit Jain, Ruijie (Kelly) Zhang, and Josh Abramson from Google for their key contributions, technical insights, and continuous support throughout this project.

<!-- p. 23 -->

Chemically Grounded Agentic NMR Structure Elucidation

23

### Competing Interests

The authors are affiliated with Google, which develops the Gemini models evaluated here.

<!-- p. 24 -->

Chemically Grounded Agentic NMR Structure Elucidation

24

### References

- [1] M. Elyashberg, A. J. Williams, and K. Blinov. Structural revisions of natural products by Computer-Assisted Structure Elucidation (CASE) systems. _Nat. Prod. Rep._, 27(9):1296–1328, 2010. DOI: `https://doi.org/10.1039/C002332A`.

- [2] A. Jahangiri, T. Agback, U. Brath, and V. Orekhov. Toward ultimate NMR resolution with deep learning. _Sci. Adv._, 12(13):eady7995, 2026. DOI: `https://doi.org/10.1126/sciadv.ady7995`.

- [3] W. Cai, Y. Li, X. Zheng, Z. Yang, R. W. Adams, Z. Chen, M. Nilsson, M. Liu, G. A. Morris, and Y. Lin. High-quality pure shift NMR spectra by deep learning using multi-spectral input and joint loss functions. _Nat. Commun._, 17:9330, 2026. DOI: `https://doi.org/10.1038/s41467026-76276-y`.

- [4] V. M. R. Kakita and D. F. Hansen. Deep Learning Assisted Proton Pure Shift NMR Spectroscopy. _J. Am. Chem. Soc._, 148(9):9226–9230, 2026. DOI: `https://doi.org/10.1021/jacs.5c22860`.

- [5] O. Socha, J. Pavlišová, D. Manna, and M. Draˇcínský. Quantitative Prediction of Exchangeable Proton Chemical Shifts. _Nat. Commun._, 17:8842, 2026. DOI: `https://doi.org/10.1038/ s41467-026-75743-w`.

- [6] H. K. Wayment-Steele, G. El Nesr, R. Hettiarachchi, A. M. Ojoawo, H. Kariyawasam, S. Ovchinnikov, and D. Kern. Learning millisecond protein dynamics from what is missing in NMR spectra. _Nature_, 658(8137):1077–1087, 2026. DOI: `https://doi.org/10.1038/s41586-02610989-4`.

- [7] L. M. Becker, H. Fu, B. P. Tatman, M. Dreydoppel, A. Kapitonova, D. Balazs, U. Weininger, S. Engilberge, C. Chipot, and P. Schanda. Aromatic ring flips reveal reshaping of protein dynamics in crystals and complexes. _Nat. Chem._, 18:1221–1230, 2026. DOI: `https://doi.org/ 10.1038/s41557-026-02155-0`.

- [8] A. F. Ketzel, M. Diamandas, X.-L. Li, Y. D. Ou, X. Lei, A. K. Yudin, and H. Sun. Dynamics of (Hetero)aryl Motifs: An Integrative Approach To Study the Conformational Landscape in Macrocycles. _J. Am. Chem. Soc._, 148(30):32582–32594, 2026. DOI: `https://doi.org/10.1021/ jacs.6c09765`.

- [9] H. Ghafouri, P. Kadeˇrávek, A. M. Melo, M. C. Aspromonte, P. Bernadó, J. Cortés, Z. Dosztányi, G. Erd˝os, M. Feig, G. Janson, et al. Toward a unified framework for determining conformational ensembles of disordered proteins. _Nat. Methods_, 23:705–719, 2026. DOI: `https://doi.org/10. 1038/s41592-026-03003-2`.

- [10] L. Zhang, Y. Lang, Z. Luo, X. Han, H. Zeng, and C.-J. Li. Precision indole skeletal editing for single-carbon replacement. _Science_, 392(6797):512–518, 2026. DOI: `https://doi.org/10. 1126/science.aec3587`.

- [11] L.-H. Li, S. Su, X. Zheng, and L. Zhang. Divergent and consecutive skeletal editing of saturated primary amines. _Science_, 392(6797):528–535, 2026. DOI: `https://doi.org/10.1126/science. aee5416`.

- [12] J. W. Rackl, L. B. Boll, and H. Wennemers. Organocatalyst-controlled stereoselective headto-tail macrocyclizations. _Science_, 391(6788):931–936, 2026. DOI: `https://doi.org/10.1126/ science.aec8992`.

<!-- p. 25 -->

Chemically Grounded Agentic NMR Structure Elucidation

25

- [13] D. Gao, S. G. A. Mann, B. Chen, Y. Gou, C. Chen, C. Qiao, J. J. O. Garza-Garcia, M. Shahsavarani, X. Jiang, H. C. Tran, et al. A cinnamyl alcohol dehydrogenase–like scaffold organizes monoterpenoid indole alkaloid biosynthesis. _Science_, 393(6813):788–794, 2026. DOI: `https://doi.org/10.1126/science.aeb0357`.

- [14] P. Berman, J. Höfer, H. Mehlman, E. Almekias-Siegl, O. Khersonsky, Y. Dong, U. Heinig, L. Sulimani, L. K. Hao, S. Cohen, et al. Complete biosynthesis of psychedelic tryptamines from three kingdoms in plants. _Sci. Adv._, 12(14):eaeb3034, 2026. DOI: `https://doi.org/10. 1126/sciadv.aeb3034`.

- [15] J. Sigl, V. Morozov, L. Wang, J. Sachs, E. Merlet, E. Largy, N. Geue, N. Österlund, S. Kwon, F. Sanchez, et al. A protein–foldamer supramolecular synthon for self-assembled hybrid architectures. _Nat. Chem._, 18:1819–1827, 2026. DOI: `https://doi.org/10.1038/s41557-02602222-6`.

- [16] C. Lou, P. Zhao, Y. Zhou, J. Niu, H. Chen, F. Ye, W. Zhang, Y. Wei, Z. Liu, and S. Xu. NMRSolved Proton Fine Locations Reveal the Dynamic Flexibility of Brønsted Acid Sites in the SAPO-34 Molecular Sieve. _J. Am. Chem. Soc._, 148(35):38519–38529, 2026. DOI: `https://doi. org/10.1021/jacs.6c15193`.

- [17] M. J. Anketell, E. Fung, W. Liu, M. Shinde, C. Q. He, K. W. C. Ng, S. M. Silverman, L.-C. Campeau, R. Pantophlet, and R. Britton. A unified platform for nucleoside analog synthesis. _Science_, 392(6799):eaed6880, 2026. DOI: `https://doi.org/10.1126/science.aed6880`.

- [18] W. S. Jo, Z. Attieh, J. J. Crames, C. L. Knopp, J. Connelly, Y.-M. Shi, C. S. Wilson, M. Dehghan, P. Grün, S. Chang, et al. Total Synthesis and Structural Revision of Rhabdobranin Reveals a Cryptic Gram-Negative Antibiotic. _J. Am. Chem. Soc._, 148(35):38069–38079, 2026. DOI: `https://doi.org/10.1021/jacs.6c09931`.

- [19] G. Huang, A. Tomio, T. Varlet, C. Wirtz, and A. Fürstner. Total Synthesis of Benthol A: Evidence for a Structure Revision. _J. Am. Chem. Soc._, 148(29):30717–30730, 2026. DOI: `https: //doi.org/10.1021/jacs.6c05580`.

- [20] G. Huang, A. Tomio, T. Varlet, C. Wirtz, and A. Fürstner. Total Synthesis of Benthol A: The Nominal and the Actual Natural Product. _J. Am. Chem. Soc._, 148(29):30731–30743, 2026. DOI: `https://doi.org/10.1021/jacs.6c05583`.

- [21] K. C. Nicolaou and S. A. Snyder. Chasing Molecules That Were Never There: Misassigned Natural Products and the Role of Chemical Synthesis in Modern Structure Elucidation. _Angew. Chem. Int. Ed._, 44(7):1012–1044, 2005. DOI: `https://doi.org/10.1002/anie.200460864`.

- [22] M. E. Maier. Structural revisions of natural products by total synthesis. _Nat. Prod. Rep._, 26(9):1105–1124, 2009. DOI: `https://doi.org/10.1039/b809658a`.

- [23] B. K. Chhetri, S. Lavoie, A. M. Sweeney-Jones, and J. Kubanek. Recent trends in the structural revision of natural products. _Nat. Prod. Rep._, 35(6):514–531, 2018. DOI: `https://doi.org/10. 1039/C8NP00011E`.

- [24] K. Nishikibe, M. Kumagai, K. Nishikawa, T. Tsuruta, T. Hiura, and Y. Morimoto. Total Synthesis and Complete Stereochemical Assignment of the Marine Bromotriterpenoid (+)Callicladol through a Combined Approach Using Model Syntheses and Nuclear Magnetic Resonance Calculations. _J. Am. Chem. Soc._, 148(7):7738–7750, 2026. DOI: `https://doi.org/10. 1021/jacs.5c22076`.

<!-- p. 26 -->

Chemically Grounded Agentic NMR Structure Elucidation

26

- [25] K. Oga, Y. Yamada, M. Nagatomo, H. Fujino, and M. Inoue. Collective Total Synthesis of 12 C4Oxygenated Cladiellins and Structure Elucidation of Cladieunicellin D and Cladielloides A/C. _J. Am. Chem. Soc._, 148(3):1812–1823, 2026. DOI: `https://doi.org/10.1021/jacs.5c19112`.

- [26] Y. Xie, Y. Wang, Z. Zhu, S. Ning, and T. J. Maimone. Asymmetric Total Synthesis and Structure Revision of (+)-Mangicol D. _J. Am. Chem. Soc._, 148(14):14721–14725, 2026. DOI: `https://doi.org/10.1021/jacs.6c01185`.

- [27] Y. Wu, C. Li, J. He, Y. Liu, N. Wang, W. Fang, L. Zhang, X.-Y. Liu, and Y. Qin. Asymmetric Total Synthesis of Vilmotenitine A and Structural Revision of Hemsleyaconitine F. _J. Am. Chem. Soc._, 148(2):2749–2757, 2026. DOI: `https://doi.org/10.1021/jacs.5c19459`.

- [28] Henri A. Favre and Warren H. Powell. _Nomenclature of Organic Chemistry: IUPAC Recommendations and Preferred Names 2013_. Royal Society of Chemistry, Cambridge, 2014.

- [29] Robert M. Hanson, Sophia Musacchio, John W. Mayfield, Mikko J. Vainio, Andrey Yerin, and Dmitry Redkin. Algorithmic analysis of Cahn–Ingold–Prelog rules of stereochemistry: Proposals for revised rules and a guide for machine implementation. _J. Chem. Inf. Model._, 58(9):1755–1765, 2018.

- [30] S. Kuhn and N. E. Schlörer. Facilitating quality control for spectra assignments of small organic molecules: nmrshiftdb2 – a free in-house NMR database with integrated LIMS for academic service laboratories. _Magn. Reson. Chem._, 53(8):582–589, 2015. DOI: `https://doi.org/10. 1002/mrc.4263`; open repository: `https://nmrshiftdb.nmr.uni-koeln.de`.

- [31] Y. Jin, J.-J. Wang, F. Xu, X. Ji, Z. Gao, L. Zhang, G. Ke, R. Zhu, and W. E. NMR-Solver: automated structure elucidation via large-scale spectral matching and physics-guided fragment optimization. _Nat. Commun._, 17:4740, 2026. DOI: `https://doi.org/10.1038/s41467-026-71315-0`.

- [32] M. Alberts, F. Zipoli, and A. C. Vaucher. Learning the Language of NMR: Structure Elucidation from NMR Spectra Using Transformer Models. ChemRxiv, 2023. DOI: `https://doi.org/10. 26434/chemrxiv-2023-8wxcz`.

- [33] Marvin Alberts, Oliver Schilter, Federico Zipoli, Nina Hartrampf, and Teodoro Laino. Unraveling molecular structure: A multimodal spectroscopic dataset for chemistry. In _Advances in Neural Information Processing Systems 37 (NeurIPS 2024), Datasets and Benchmarks Track_, pages 125780–125808, 2024.

- [34] Z. Xiong, Y. Zhang, F. Alauddin, C. X. Cheng, J. S. An, M. R. Seyedsayamdost, and E. D. Zhong. Atomic diffusion models for small molecule structure elucidation from NMR spectra. In _Advances in Neural Information Processing Systems 38 (NeurIPS 2025)_, 2025. arXiv:2512.03127; code: `https://github.com/ml-struct-bio/chefnmr`.

- [35] L. Yang, Z. Yang, J. Xie, Y. Wang, B. Gao, T. Fu, X. Wei, J. Sun, J. Wu, C. He, Y. Li, and Q. Gu. NMRTrans: Structure elucidation from experimental NMR spectra via set transformers. _arXiv preprint arXiv:2602.10158_, 2026.

- [36] X. Xue, H. Sun, J. Sun, L. Patiny, X. Liu, K. Chen, J. Yan, L. Li, X. Liu, S. Xu, D. Zhang, Y. Deng, Y. Zang, Y. Gong, J. Ma, and X. Wang. NMRMind: A transformer-based model enabling the elucidation from multidimensional NMR to structures. _Anal. Chem._, 97(41):22603–22614, 2025.

<!-- p. 27 -->

Chemically Grounded Agentic NMR Structure Elucidation

27

- [37] Z. Huang, M. S. Chen, C. P. Woroch, T. E. Markland, and M. W. Kanan. A framework for automated structure elucidation from routine NMR spectra. _Chem. Sci._, 12(46):15329–15338, 2021. DOI: `https://doi.org/10.1039/d1sc04105c`.

- [38] A. Mirza, L. Patiny, and K. M. Jablonka. End-to-end multimodal structure elucidation from raw spectra combining contrastive learning and evolutionary algorithms. _Nat. Commun._, 17:5013, 2026. DOI: `https://doi.org/10.1038/s41467-026-73846-y`.

- [39] Alexander Howarth, Kristaps Ermanis, and Jonathan M. Goodman. DP4-AI automated NMR data analysis: straight from spectrometer to structure. _Chem. Sci._, 11(17):4351–4359, 2020.

- [40] I. Espejo Morales, D. Hinz, M. Alberts, G. Krawezik, H. Jeong, and S. Ho. NMR elucidation as an agentic search problem, not a modeling problem. _arXiv preprint arXiv:2607.19406_, 2026.

- [41] Z. Fang, C. Yang, Y. Tan, Y. Zhao, F. Xu, H. Xiang, H. Sun, H. Gao, X. Wang, W. Du, Y. Li, and J. Xia. Towards generalizable and evidential nuclear magnetic resonance-based molecular structure elucidation via large language model agent. _arXiv preprint arXiv:2606.29776_, 2026.

- [42] H. Xin, J. R. Kitchin, and H. J. Kulik. Towards agentic science for advancing scientific discovery. _Nat. Mach. Intell._, 7(9):1373–1375, 2025. DOI: `https://doi.org/10.1038/s42256-025-01110x`.

- [43] K. Swanson, W. Wu, N. L. Bulaong, J. E. Pak, and J. Zou. The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies. _Nature_, 646(8085):716–723, 2025. DOI: `https://doi.org/10. 1038/s41586-025-09442-9`.

- [44] W. F. Reynolds and R. G. Enríquez. Choosing the Best Pulse Sequences, Acquisition Parameters, Postacquisition Processing Strategies, and Probes for Natural Product Structure Elucidation by NMR Spectroscopy. _J. Nat. Prod._, 65(2):221–244, 2002. DOI: `https://doi.org/10.1021/ np010444o`.

- [45] H. Kovacs, D. Moskau, and M. Spraul. Cryogenically cooled probes—a leap in NMR technology. _Prog. Nucl. Magn. Reson. Spectrosc._, 46(2–3):131–155, 2005. DOI: `https://doi.org/10. 1016/j.pnmrs.2005.03.001`.

- [46] M. Mobli and J. C. Hoch. Nonuniform sampling and non-Fourier signal processing methods in multidimensional NMR. _Prog. Nucl. Magn. Reson. Spectrosc._, 83:21–41, 2014. DOI: `https: //doi.org/10.1016/j.pnmrs.2014.09.002`.

- [47] F. Xu, W. Guo, F. Wang, L. Yao, H. Wang, F. Tang, Z. Gao, L. Zhang, W. E, Z.-Q. Tian, and J. Cheng. Toward a unified benchmark and framework for deep learning-based prediction of nuclear magnetic resonance chemical shifts. _Nat. Comput. Sci._, 5(4):292–300, 2025. DOI: `https: //doi.org/10.1038/s43588-025-00783-z`; preprint: `https://arxiv.org/abs/2408.15681`.

- [48] Gengmo Zhou, Zhifeng Gao, Qiankun Ding, Hang Zheng, Hongteng Xu, Zhewei Wei, Linfeng Zhang, and Guolin Ke. Uni-Mol: A universal 3D molecular representation learning framework. In _International Conference on Learning Representations (ICLR 2023)_, 2023. Preprint: ChemRxiv 2022, `https://doi.org/10.26434/chemrxiv-2022-jjm0j`; code: `https://github.com/ dptech-corp/Uni-Mol`; Uni-Core: `https://github.com/dptech-corp/Uni-Core`.

- [49] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute optimally can be more effective than scaling parameters for reasoning. In _International_ Chemically Grounded Agentic NMR Structure Elucidation

<!-- p. 28 -->

28

_Conference on Learning Representations (ICLR 2025), Oral_, 2025. Preprint: arXiv:2408.03314, `https://arxiv.org/abs/2408.03314`.

- [50] S. Yao, D. Yu, J. Zhao, I. Shafran, T. L. Griffiths, Y. Cao, and K. Narasimhan. Tree of Thoughts: Deliberate Problem Solving with Large Language Models. In _Advances in Neural Information Processing Systems 36 (NeurIPS 2023)_, pages 11809–11822, 2023. arXiv:2305.10601, `https: //arxiv.org/abs/2305.10601`.

- [51] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao. ReAct: Synergizing Reasoning and Acting in Language Models. In _International Conference on Learning Representations (ICLR 2023)_, 2023. arXiv:2210.03629, `https://arxiv.org/abs/2210.03629`.

- [52] A. Madaan, N. Tandon, P. Gupta, S. Hallinan, L. Gao, S. Wiegreffe, U. Alon, N. Dziri, S. Prabhumoye, Y. Yang, S. Gupta, B. P. Majumder, K. Hermann, S. Welleck, A. Yazdanbakhsh, and P. Clark. Self-Refine: Iterative Refinement with Self-Feedback. In _Advances in Neural Information Processing Systems 36 (NeurIPS 2023)_, pages 46534–46594, 2023. arXiv:2303.17651, `https://arxiv.org/abs/2303.17651`.

- [53] N. Shinn, F. Cassano, E. Berman, A. Gopinath, K. Narasimhan, and S. Yao. Reflexion: Language Agents with Verbal Reinforcement Learning. In _Advances in Neural Information Processing Systems 36 (NeurIPS 2023)_, pages 8634–8652, 2023. arXiv:2303.11366, `https://arxiv.org/ abs/2303.11366`.

- [54] Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch. Improving Factuality and Reasoning in Language Models through Multiagent Debate. In _Proceedings of the 41st International Conference on Machine Learning (ICML 2024)_, volume 235 of _Proceedings of Machine Learning Research_, pages 11733–11763, 2024. arXiv:2305.14325, `https://arxiv.org/abs/2305.14325`.

- [55] Z. Gou, Z. Shao, Y. Gong, Y. Shen, Y. Yang, N. Duan, and W. Chen. CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing. In _International Conference on Learning Representations (ICLR 2024)_, 2024. arXiv:2305.11738, `https://arxiv.org/abs/2305.11738`.

- [56] Greg Landrum. RDKit: Open-source cheminformatics software, release 2026.03.5. `https: //www.rdkit.org`, 2026. Accessed 2026; Zenodo Concept DOI: `https://doi.org/10.5281/ zenodo.591637`.

- [57] A. M. Bran, S. Cox, O. Schilter, C. Baldassari, A. D. White, and P. Schwaller. Augmenting large language models with chemistry tools. _Nat. Mach. Intell._, 6(5):525–535, 2024. DOI: `https://doi.org/10.1038/s42256-024-00832-8`.

- [58] D. A. Boiko, R. MacKnight, B. Kline, and G. Gomes. Autonomous chemical research with large language models. _Nature_, 624(7992):570–578, 2023. DOI: `https://doi.org/10.1038/s41586023-06792-0`.

- [59] J. Gottweis, W.-H. Weng, A. Daryin, T. Tu, A. Palepu, P. Sirkovic, A. Myaskovsky, F. Weissenberger, K. Rong, R. Tanno, et al. Towards an AI co-scientist. arXiv preprint, 2025. arXiv:2502.18864, `https://arxiv.org/abs/2502.18864`.

- [60] H. Lightman, V. Kosaraju, Y. Burda, H. Edwards, B. Baker, T. Lee, J. Leike, J. Schulman, I. Sutskever, and K. Cobbe. Let’s Verify Step by Step. In _International Conference on Learning Representations (ICLR 2024)_, 2024. arXiv:2305.20050, `https://arxiv.org/abs/2305.20050`.

<!-- p. 29 -->

Chemically Grounded Agentic NMR Structure Elucidation

29

- [61] M. J. Kamlet, J.-L. M. Abboud, M. H. Abraham, and R. W. Taft. Linear Solvation Energy Relationships. 23. A Comprehensive Collection of the Solvatochromic Parameters, _π_<sup>_∗_</sup>, _α_, and _β_, and Some Methods for Simplifying the Generalized Solvatochromic Equation. _J. Org. Chem._, 48(17):2877–2887, 1983. DOI: `https://doi.org/10.1021/jo00165a018`.

- [62] Yizhak Marcus. The properties of organic liquids that are relevant to their use as solvating solvents. _Chem. Soc. Rev._, 22(6):409–416, 1993.

- [63] S. Riniker and G. A. Landrum. Better Informed Distance Geometry: Using What We Know To Improve Conformation Generation. _J. Chem. Inf. Model._, 55(12):2562–2574, 2015. DOI: `https://doi.org/10.1021/acs.jcim.5b00654`.

- [64] T. A. Halgren. MMFF VI. MMFF94s Option for Energy Minimization Studies. _J. Comput. Chem._, 20(7):720–729, 1999. DOI: `https://doi.org/10.1002/(SICI)1096-987X(199905)20: 7<720::AID-JCC7>3.0.CO;2-X`.

- [65] S. Bi, W.-H. Xu, Y.-B. Zhuang, J.-X. Zhu, J.-P. Qiu, Y.-H. Tang, X.-L. Du, Q. You, Y.-P. Liu, F.-Q. Gong, et al. Ai2-Kit: Streamlining AI-Accelerated Ab Initio Workflows for Complex Chemical Systems. arXiv preprint, 2026. arXiv:2607.00613, `https://arxiv.org/abs/2607.00613`; code: `https://github.com/chenggroup/ai2-kit`.

- [66] H. M. McConnell. Theory of Nuclear Magnetic Shielding in Molecules. I. Long-Range Dipolar Shielding of Protons. _J. Chem. Phys._, 27(1):226–229, 1957. DOI: `https://doi.org/10.1063/1. 1743676`.

- [67] C. E. Johnson, Jr. and F. A. Bovey. Calculation of Nuclear Magnetic Resonance Spectra of Aromatic Hydrocarbons. _J. Chem. Phys._, 29(5):1012–1014, 1958. DOI: `https://doi.org/10. 1063/1.1744645`.

- [68] D. M. Grant and B. V. Cheney. Carbon-13 magnetic resonance. VII. Steric perturbation of the carbon-13 chemical shift. _J. Am. Chem. Soc._, 89(21):5315–5318, 1967. DOI: `https://doi.org/ 10.1021/ja00997a001`.

- [69] J. Gasteiger and M. Marsili. Iterative partial equalization of orbital electronegativity—a rapid access to atomic charges. _Tetrahedron_, 36(22):3219–3228, 1980. DOI: `https://doi.org/10. 1016/0040-4020(80)80168-2`.

- [70] G. M. Sametz. nmrsim: A python library for simulating solution-state NMR spectra, version 0.7.1. `https://pypi.org/project/nmrsim/`. Code: `https://github.com/sametz/nmrsim`.

- [71] H. W. Kuhn. The Hungarian method for the assignment problem. _Nav. Res. Logist. Q._, 2(1– 2):83–97, 1955. DOI: `https://doi.org/10.1002/nav.3800020109`.

- [72] P. Virtanen, R. Gommers, T. E. Oliphant, M. Haberland, T. Reddy, D. Cournapeau, et al. SciPy 1.0: fundamental algorithms for scientific computing in Python. _Nat. Methods_, 17(3):261–272, 2020. DOI: `https://doi.org/10.1038/s41592-019-0686-2`.

- [73] Patrick H. Willoughby, Matthew J. Jansma, and Thomas R. Hoye. A guide to small-molecule structure assignment through computation of (<sup>1</sup> H and<sup>13</sup> C) NMR chemical shifts. _Nat. Protoc._, 9(3):643–660, 2014.

- [74] Steven G. Smith and Jonathan M. Goodman. Assigning the stereochemistry of pairs of diastereoisomers using GIAO NMR shift calculation. _J. Org. Chem._, 74(12):4597–4607, 2009.

<!-- p. 30 -->

Chemically Grounded Agentic NMR Structure Elucidation

30

- [75] M. W. Lodewyk, M. R. Siebert, and D. J. Tantillo. Computational Prediction of<sup>1</sup> H and<sup>13</sup> C Chemical Shifts: A Useful Tool for Natural Product, Mechanistic, and Synthetic Organic Chemistry. _Chem. Rev._, 112(3):1839–1862, 2012. DOI: `https://doi.org/10.1021/cr200106v`; CHESHIRE Repository: `http://cheshirenmr.info`.

- [76] R. Jain, T. Bally, and P. R. Rablen. Calculating Accurate Proton Chemical Shifts of Organic Molecules with Density Functional Methods and Modest Basis Sets. _J. Org. Chem._, 74(11):4017– 4023, 2009. DOI: `https://doi.org/10.1021/jo900482q`.

- [77] National Institute of Advanced Industrial Science and Technology (AIST). Spectral database for organic compounds (SDBS). `https://sdbs.db.aist.go.jp`.

- [78] Q. Wang, W. Zhang, M. Chen, X. Li, Z. Xiong, J. Xiong, Z. Fu, and M. Zheng. NMRExtractor: leveraging large language models to construct an experimental NMR database from opensource scientific publications. _Chem. Sci._, 16(25):11548–11558, 2025. DOI: `https://doi.org/ 10.1039/D4SC08802F`.

- [79] Z. Fang, C. Yang, H.-T. Yu, H. Luo, H. He, J. Xie, Z. Yang, and J. Xia. NMRGym: A Comprehensive Benchmark for Nuclear Magnetic Resonance Based Molecular Structure Elucidation. arXiv preprint, 2026. arXiv:2601.15763, `https://arxiv.org/abs/2601.15763`.

- [80] D. S. Wishart, A.-C. Guo, E. Oler, F. Wang, A. Anjum, et al. HMDB 5.0: the Human Metabolome Database for 2022. _Nucleic Acids Res._, 50(D1):D622–D631, 2022. DOI: `https://doi.org/10. 1093/nar/gkab1062`.

- [81] P. M. Matos, B. Mahoney, Y. Chan, D. P. Day, M. M. W. Cabral, C. H. G. Martins, R. A. Santos, J. K. Bastos, P. C. B. Page, and V. C. G. Heleno. New non-toxic semi-synthetic derivatives from natural diterpenes displaying anti-tuberculosis activity. _Molecules_, 20(10):18264–18278, 2015.

- [82] Sebastián Ramírez. FastAPI: High-performance python web framework for building APIs, version 0.141.1. `https://fastapi.tiangolo.com`. Code: `https://github.com/fastapi/ fastapi`.
