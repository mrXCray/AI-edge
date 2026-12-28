# 🌌 HyperTreeSearch

**Supervised Hierarchical Projection** for compressing RAG vector indexes into the Poincaré Ball ($\mathbb{B}_{c}^{d}$), achieving **48x embedding matrix compression** while preserving tree structure.

* 🌐 **Interactive Geometry Demo:** [max337-228.github.io/HyperTreeSearch](https://max337-228.github.io/HyperTreeSearch/)

* 🔧 **Upstream Contribution:** `geoopt` Pull Request #336
* 📄 **License:** MIT

---

## 1. Overview & Motivation

Standard RAG systems store dense embeddings ($\mathbb{R}^{384}–\mathbb{R}^{1536}$) in flat Euclidean space, consuming large amounts of RAM. However, codebases, Markdown docs, and vulnerability taxonomies naturally form trees.

In hyperbolic space, circumference and volume grow exponentially with radius—allowing deep hierarchies to fit cleanly into low dimensions ($D = 8$) where Euclidean space suffers severe leaf collisions.

### Key Characteristics
* **Drop-in Middleware:** Wraps around any pretrained text encoder (MiniLM, OpenAI, GigaChat, etc.) without retraining the base model.
* **Multi-Source Parsers:** Builds trees from directories, Markdown headers (`#`–`####`), Python AST (`module -> class -> function`), and standard CSV/JSON tables (`id`, `parent_id`, `title`, `text`).
* **Production SDK:** Supports binary index serialization (`.htree`), LLM context formatting, and Function Calling / Tool JSON schemas.

---

## 2. Mathematical Formulation

Given a base text embedding $e_i \in \mathbb{R}^{384}$, an MLP encoder maps it to a tangent vector $h_i \in T_0\mathbb{B}^d_c$ with isotropic norm clipping ($\lVert h_i \rVert_2 \le R_{\max} = 4.0$) for `float32` numerical stability near the boundary.

The exponential map projects $h_i into the Poincaré ball with learnable curvature c > 0$:

$$\exp_{0}^{c}(h_{i}) = \tanh\left(\sqrt{c}\|h_{i}\|\right)\frac{h_{i}}{\sqrt{c}\|h_{i}\|}$$

Geodesic distance between two points $u, v \in \mathbb{B}^d_c$:

$$d_{\mathbb{B}}(u,v) = \frac{1}{\sqrt{c}}\,\mathrm{arcosh}\left(1 + 2c\frac{\|u-v\|^{2}}{(1 - c\|u\|^{2})(1 - c\|v\|^{2})}\right)$$

---

## 3. Experimental Validation

To isolate the impact of non-Euclidean geometry, the Poincaré Ball model was tested against unsupervised PCA and a supervised Euclidean MLP sharing the exact same architecture and Cross-Entropy objective.

Evaluation measured **Test Recall@3** strictly on hidden edges (**Zero-Leakage 80/20 split** across **10 random seeds**, $D = 8$) using the paired Wilcoxon test:

| Dataset / Topology | Nodes | Poincaré Ball ($D=8$) | Supervised Euclidean MLP | $p$-value | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Python Code AST (`geoopt`)** | 57 | **0.486 ± 0.067** | 0.122 ± 0.055 | `0.0020` | ~4x improvement on code hierarchy |
| **Wide Shallow Tree** ($r=5, h=3$) | 156 | **0.291 ± 0.065** | 0.110 ± 0.038 | `0.0020` | Strongest gains on broad branching |
| **Balanced & Complex Hierarchies** | 341–364 | **0.106–0.138** | 0.053–0.055 | `0.0020` | ~2x improvement over Euclidean |
| **Deep Narrow Binary Tree** ($r=2, h=8$) | 511 | **0.079 ± 0.018** | 0.056 ± 0.020 | `0.0840` | Positive trend on narrow trees |
| **MITRE CWE v5.1 Security Graph** | 957 | **0.175 ± 0.023** | 0.162 ± 0.018 | `0.3750` | Rich text cues already aid baseline (PCA: `0.109`) |

---

## 4. Choosing Dimension $D$ & System Profiling

Compression scales as $D_{\text{in}} / D_{\text{out}}$ (e.g., $384 / 8 = \mathbf{48\times}$). Setting $D = 8$ offers the optimal Pareto trade-off between memory savings and `float32` boundary stability ($\|z\| < 1/\sqrt{c}$):

* **At 10,000 chunks:** Vector matrix RAM drops from **14.6 MB** (384D) to **0.3 MB** (8D); CPU search latency improves from **0.97 ms** to **0.86 ms**.
* **At 100,000 chunks:** Vector matrix RAM drops from **146.5 MB** to **3.1 MB** (**47.3x** reduction); CPU exact search accelerates **2.6x** (from **13.67 ms** down to **5.30 ms**).

---

## 5. Quickstart

Install dependencies (`pip install -r requirements.txt`) and launch the bilingual (RU / EN) Gradio playground via `python app.py`, or integrate the SDK directly:

    from hypertree_sdk import HyperbolicRAG

    rag = HyperbolicRAG(dim=8)
    rag.ingest_folder("./docs")        # or rag.ingest_table("cwe_dataset.csv")
    rag.save("knowledge.htree")

    context = rag.get_context("Poincare exponential map", top_k=3)

---

## 6. Repository Layout

* `hypertree.py` & `hypertree_sdk.py` — Core Poincaré projector, AST/Markdown/CSV parsers, and LLM context/tool helpers.
* `app.py` — Bilingual (RU / EN) Gradio playground comparing 384D baseline vs. 8D Poincaré retrieval.
* `scientific_benchmark.py` & `cwe_security_benchmark.py` — Reproducible statistical evaluation scripts.
* `test_hypertree.py` — Automated `pytest` CI suite.
* `index.html` — Interactive geometry visualization for GitHub Pages.
