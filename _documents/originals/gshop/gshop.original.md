![Three-stage pipeline showing raw documents/queries passing through Abstraction, Synthesis, and Assignment stages to recursively partition topics into subcategories (L1 → L2 → L3)](../../../_media/gshop/fig01.webp)

# Embedding-free topic discovery in Google Shopping

December 22, 2026

Alexander Knop, Staff Research Scientist, Google Research, and Aymane Lotfi, Software Engineer, Google Shopping

Conversational Architecture for LLM-Led Iterative Organization and Partitioning Engine is an embedding-free topic discovery framework that operates entirely within the discrete text domain using LLMs. Here, we share how it powers privacy-preserving shopper intent intelligence across millions of queries in Google Shopping.

## Quick links

- [2026 Paper](https://arxiv.org/abs/2610.28797)
- [2025 Paper](https://arxiv.org/abs/2506.04681)
- [Google Merchant Center](https://www.google.com/retail/solutions/merchant-center/)
- - ×

People shop on Google more than a billion times every day, looking for products that solve real problems in their daily lives. For retailers and merchants, understanding aggregate search and query trends is essential. Understanding the context of what consumers search—whether they are "preparing for a marathon," "furnishing a small apartment," or "shopping for a summer wedding"—enables businesses of all sizes to anticipate demand, design better catalogs, and serve customer needs effectively.

While AI shopping experiences are helping shoppers find the perfect thing, the added context they're sharing means it’s never been more important that we safeguard user privacy. Historically, analytics systems relied on strict k-anonymity frequency thresholds over raw query strings to prevent leakage. While effective for shorter keyword searches, raw frequency thresholds filtered out a large fraction of search volume because fewer long queries repeat verbatim. Furthermore, raw keyword reports fail to group semantically related queries into actionable, high-level intent categories.

To address this, our research and shopping teams developed [*Conversational Architecture for LLM-Led Iterative Organization and Partitioning Engine*](https://arxiv.org/abs/2610.28797). This algorithm represents a paradigm shift in unsupervised topic modeling and intent discovery: rather than relying on geometric clustering over dense vector embeddings, it operates entirely within the discrete text domain using large language models (LLMs), coupled with formal differential privacy (DP) guarantees. In this post, we explore the architectural insights behind the new framework, contrast it with conventional embedding-based approaches, and detail how we deployed it to power the "[AI insights](https://support.google.com/merchants/answer/17200695)" feature in [Google Merchant Center](https://business.google.com/us/merchant-center/) across hundreds of retail categories and millions of commercial queries.

## The limits of vector embeddings: The "lossy detour"

For decades, unsupervised topic discovery in text corpora has followed a standard playbook:

1. Map documents to continuous vector embeddings using methods ranging from [TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) and [Word2Vec](https://en.wikipedia.org/wiki/Word2Vec) to modern Transformer encoders.
2. Perform geometric clustering in vector space using algorithms such as [k-means](https://en.wikipedia.org/wiki/K-means_clustering), [Gaussian Mixture Models](https://scikit-learn.org/stable/modules/mixture.html), or [(H)DBSCAN](https://en.wikipedia.org/wiki/DBSCAN).
3. Generate human-readable labels for the resulting vector centroids, often using an LLM in recent hybrid architectures.

While recent systems like our early [Urania](https://research.google/blog/a-differentially-private-framework-for-gaining-insights-into-ai-chatbot-use/) prototypes use LLMs to extract facets or steer embeddings, they remain fundamentally tethered to geometric vector clustering. We found that this "geometric detour" introduces three critical bottlenecks:

1. **Loss of fine-grained semantic nuance:** Compressing rich, multifaceted text into a single point in vector space inherently discards relational subtleties. Worse, "inverting" a geometric centroid back into a coherent textual description is noisy and often yields vague or unnatural labels.
2. **Blindness to emergent topics:** Fixed embedding models rely on representations learned during offline pretraining. When novel products, viral trends, new software libraries, or sudden seasonal demands emerge, static embedding distances fail to cluster them cleanly, grouping them into unrelated catch-all buckets.
3. **The differential privacy "utility cliff":** Implementing formal differential privacy in geometric clustering (for example, [DP k-means](https://research.google/blog/practical-differentially-private-clustering/)) requires perturbing vector centroids with continuous noise. As privacy budgets tighten (corresponding to lower values of ε), geometric cluster centers rapidly degrade, causing cluster boundaries to collapse into incoherence.

## Enter discrete, LLM-led topic discovery

Inspired by other attempts to use LLMs directly, such as [TopicGPT](https://arxiv.org/abs/2311.01449), our algorithm bypasses continuous vector space entirely. Instead of projecting text into geometric points, it conducts the entire hierarchy discovery process through recursive discrete LLM operations:

![Three-stage pipeline showing raw documents/queries passing through Abstraction, Synthesis, and Assignment stages to recursively partition topics into subcategories (L1 → L2 → L3)](../../../_media/gshop/fig02.webp)

*Overview of our framework topic discovery pipeline. Abstraction compresses raw documents or queries into semantic units (keywords, moments, and requirements), Synthesis aggregates those units with an LLM to propose a candidate taxonomy schema, and Assignment classifies the full corpus into that schema to recursively partition topics into subcategories (L1 → L2 → L3).*

The pipeline is built on three atomic primitives:

- **Abstraction (dimensionality reduction):** Maps each input document or query to a compressed semantic representation, such as core keywords, physical product requirements, or situational cues.
- **Synthesis (schema proposal):** Takes an aggregated collection of abstractions and prompts an LLM to synthesize a candidate topic taxonomy *T*.
- **Assignment (discriminative classification):** Uses an LLM to classify each item into the synthesized candidate schema. Items that do not fit are routed to the fallback "Uncovered" bucket.

By applying these three primitives recursively, our algorithm builds an interpretable, top-down topic tree without ever computing a vector distance (for example, Category → Subcategory → Specific Intent).

## Differential privacy without the utility cliff

A foundational requirement for Google Shopping was ensuring that published merchant insights provide rigorous mathematical privacy guarantees. We achieve this by integrating DP directly into discrete synthesis stage:

### 1. Private partition selection via the discrete Gaussian

The algorithm aggregates extracted semantic keywords into a discrete frequency histogram. Rather than publishing all keywords, it applies private partition selection:

- Discrete noise drawn from a discrete Gaussian distribution *NZ(0, σ²)* is added to each keyword frequency count.
- A privacy-safe threshold *τ* is applied: only keywords whose noisy count exceeds *τ* are retained.
- Rare, sensitive, or uniquely identifying keywords are suppressed with provable mathematical guarantees.

![Three-stage workflow where discrete Gaussian noise is added to raw keyword counts before a threshold test retains high-frequency terms in the safe keyword set while suppressing rare terms](../../../_media/gshop/fig03.webp)

*Illustrative example of private partition selection on extracted query keywords. Discrete Gaussian noise is added to raw keyword counts before a threshold test (> τ) retains high-frequency terms ("running" and "arch support") in the safe keyword set while suppressing rare, potentially identifying terms ("rare_user_detail") prior to taxonomy synthesis.*

### 2. Provably private guarantee via post-processing

Under DP, any computation performed purely on the output of a DP mechanism is automatically private at no additional cost. This is known as the *post-processing property*.

Because the synthesized topic taxonomy *T* is generated exclusively from the privacy-safe keyword set, the taxonomy schema itself is provably differentially private. Consequently, the subsequent assignment step—classifying millions of user queries into this public, safe schema—consumes zero additional privacy budget due to the preprocessing property of DP.

### 3. Graceful degradation

Unlike private geometric clustering, which suffers from severe utility cliffs when noise is added to centroids, the new algorithm degrades gracefully. Under tighter privacy parameters (higher noise *σ*), the thresholding mechanism simply yields a smaller set of high-confidence keywords. The LLM then synthesizes a slightly coarser, higher-level taxonomy of well-supported topics, maintaining 100% semantic coherence.

## Scaling to production: Google Shopping launch

Deploying our framework to power [AI performance insights](https://support.google.com/merchants/answer/17200695) in Google Merchant Center required solving significant systems and machine learning challenges across over a hundred product categories.

### 1. Autonomous, high-quality taxonomy synthesis

To ensure taxonomies were actionable for merchants, we designed prompt instructions emulating a Senior Taxonomy and Consumer Strategy specialist:

- **The "why" over the "what":** Categories must describe situational needs or life events (e.g., "Dressing for a Wedding" or "Starting a Fitness Routine") rather than product nouns ("Sneakers," "Boots") or search journey stages ("Comparing Prices").
- **Consistent grammatical parallelism:** Prompts enforce parallel gerund phrases across sibling categories (e.g. “Planning Competitive Events & Tournaments” or “Outfitting a home gym”).
- **Deterministic fallbacks:** Mandatory "Unknown" (for pure product terms lacking situational context) and "Other" buckets ensure mutual exclusivity and collective exhaustivity without forcing hallucinations.

### 2. Automated trust and safety policy auditing

Before AI-generated taxonomies can be exposed to merchants, they must pass [rigorous brand safety, legal, and policy compliance checks](https://support.google.com/merchants/answer/6149970?hl=en#con). We implemented an automated LLM auditor that scans all generated taxonomy nodes to ensure that the content is safe and aligned with Google Merchant Center policies. Any node flagged as borderline or violating is pruned prior to serving.

### 3. Efficient classification and privacy-constrained metrics

Once a privacy-safe taxonomy schema is generated via discrete LLM synthesis, classifying hundreds of millions of search queries into this structure presents a significant operational challenge. At this scale, running LLM inference across the full query volume is infeasible due to compute and latency constraints.

To classify queries with high efficiency, we train lightweight distilled classifiers to label the full query volume. This hybrid approach pairs the semantic depth and privacy protections of LLM-synthesized taxonomies with the low latency and compute efficiency required in production.

Since the primary product goal is to provide merchants with reliable macro-level intent intelligence rather than individual query labels, we evaluate performance using[Symmetric Mean Absolute Percentage Error](https://en.wikipedia.org/wiki/Symmetric_mean_absolute_percentage_error) (SMAPE) on aggregated topic distributions. This ensures our evaluation directly measures the fidelity of the trend distributions presented in the product.

## Conclusion and what's next

Our approach demonstrates that unsupervised topic discovery no longer requires a detour through continuous vector space. By performing abstraction, synthesis, and assignment directly in the discrete text domain, we achieve interpretable topic hierarchies, superior emergent trend detection, and seamless, mathematically sound differential privacy.

In Google Shopping, the new algorithm is empowering merchants with privacy-first shopper insights, unlocking visibility into the consumer motivations that drive commerce.

## Acknowledgements

*This work is a collaboration between Google Research and Google Shopping. We would like to thank our co-authors and key contributors: Prem Eruvbetine, Jibek Rakhymbekkyzy, Ravi Kumar, Pritish Kamath, Biren Anand, Sanjeev Koranga, Diptrisha Boral, Seung Woo Shin, Marika Swanberg, Grigorii Stehin, David Ko, Mandy Leung, Simona Wu, Steven Inouye, Steven Do, Vidhya Ananthanarayanan, Kunal Shah, Risa Park, Peter Szécsi, Pim Dubbeldam, Cosmin Boaca, Ethan Leeman, Mikhail Pravilov, Yurii Sushko, and Chris Dibak.*

- Labels:
- [Machine Intelligence](https://research.google/blog/label/machine-intelligence)
- [Natural Language Processing](https://research.google/blog/label/natural-language-processing)
- [Responsible AI](https://research.google/blog/label/responsible-ai)
- [Security, Privacy and Abuse Prevention](https://research.google/blog/label/security-privacy-and-abuse-prevention)

## Quick links

- [2026 Paper](https://arxiv.org/abs/2610.28797)
- [2025 Paper](https://arxiv.org/abs/2506.04681)
- [Google Merchant Center](https://www.google.com/retail/solutions/merchant-center/)
