---
license: mit
base_model: deepseek-ai/DeepSeek-V4.1-Flash-1214
base_model_relation: quantized
library_name: exllamav3
pipeline_tag: image-text-to-text
language:
- en
- zh
tags:
- exl3
- exllamav3
- quantized
- moe
- deepseek
- deepseek-v4.1-flash
- multimodal
---

# DeepSeek-V4.1-Flash-1214 — EXL3 v3 (`2.5 bpw` · 192 GB VRAM / 2× RTX PRO 6000)

High-fidelity **EXL3 (`mul1`)** quantization of [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214), purpose-built to run cleanly on a **192 GB VRAM workstation (such as 2× NVIDIA RTX PRO 6000 Blackwell 96 GB)** with **up to 1M (`1,048,576`) context**, **DSpark MTP (`3 bpw`)**, **unquantized BF16 Vision**, and external SSD-backed Engram tables.

Built with **[ExLlamaV3](https://github.com/turboderp-org/exllamav3)** (`v1.7.1`, uniform fractional `2.5 bpw mul1` across all 40 routed MoE layers with zero `2.0 bpw` layers, `cal_v3.1` coherent 4K calibration).

> **Engram Tables Required (External):** To avoid duplicating ~189 GiB of unquantized FP8 Engram embeddings, shards **47** and **48** from [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) (`model-00047-of-00048.safetensors` and `model-00048-of-00048.safetensors`) are kept external (`EXL3_SKIP_ENGRAM_COPY=1`). Point your runtime (`EXL3_ENGRAM_DIR` / `engram_table_dir` or symlinks) at those two original shards on SSD (`mmap`).

---

## Designed for 192 GB VRAM Systems (2× RTX PRO 6000)

This checkpoint (`172 GiB` total across `41` shards) is engineered specifically for **192 GB VRAM** dual-GPU workstations (e.g., **2× RTX PRO 6000 Blackwell, `95.6 GiB` usable VRAM per GPU**):

| Component / Budget Item | VRAM Footprint | Notes |
|---|---:|---|
| **Core Text Weights** (`40` routed layers @ `2.5 bpw` + dense/shared/indexers/head @ `5–6 bpw`) | **`165.3 GiB`** | Zero `2.0 bpw` layers; full Blackwell CUDA-graph + INT8 kernel support |
| **BF16 Vision Tower** (`32` blocks + aligner) | **`0.9 GiB`** | Unquantized BF16 (`supports_tp: true`) |
| **DSpark MTP Speculative Drafter** (`3` layers @ `3.0 bpw`) | **`5.1 GiB`** | Target-verified lossless drafting (saves `1.7 GiB` vs `4 bpw` MTP; `0` paged KV layers) |
| **External FP8 Engram Tables** (`layers.1`, `layers.14`) | **`0 GiB` VRAM** | Kept on SSD (`mmap`) via original shards `47–48` |
| **1M (`1,048,576`) Context DSA KV + Indexer Cache** | **`3.13 GiB`** FP16 / **`2.10 GiB`** Q8 | DeepSeek-V4.1 only uses **4 paged KV-source layers** (`[2, 8, 14, 20]`) + `0.50 GiB` fixed SWA rings |
| **Total Weights (`Text + Vision + MTP`)** | **`171.2 GiB`** (`172 GiB` on disk) | Leaves **`~20 GiB`** of 192 GB VRAM for 1M KV cache, scratch, and CUDA graphs |

### Recommended 192 GB VRAM Launch Modes (Up to 1M Context)
- **Full Stack (Text + Vision + DSpark MTP + 1M FP16 Context):** Use **Pipeline Split (`autosplit`)** — `3.13 GiB` single-copy 1M FP16 DSA cache + `~171.2 GiB` weights leaves comfortable headroom across both 96 GB GPUs.
- **Fastest Decode (`TP=2` + Vision + 1M FP16 Context, no MTP in VRAM):** `~166.2 GiB` weights split 50/50 (`83.1 GiB`/GPU) + `3.13 GiB`/GPU replicated 1M FP16 DSA cache → **`~17+ GiB` total headroom**.
- **`TP=2` + DSpark MTP (`3 bpw`) + Vision + 1M Q8 (`k8/v8`) Context:** Because DSpark MTP does not run in TP (`supports_tp: false`), split its 3 blocks `2+1` across the two GPUs and use **Q8 KV cache** (`2.10 GiB`/GPU) with `max_batch_size=4` to stay within `95.6 GiB`/GPU.

---

## SWE-bench Verified-100 (Air-Gapped Agentic Coding Evaluation)

Evaluated on a deterministic **100-task stratified subset** of `princeton-nlp/SWE-Bench_Verified` (proportional by `repo × difficulty`, `seed=42`, exact task IDs in [`eval/swebench-verified-100/verified-100-stratified-seed42.json`](eval/swebench-verified-100/verified-100-stratified-seed42.json)) served via **TensorFold** (`TP=2` on 2× RTX PRO 6000 Blackwell, `1M` context, DSpark MTP active) inside **strictly air-gapped Docker containers (`--network none`, verified on 100/100 trajectories)** using `mini-swe-agent v2.4.6` with production sampling (`temperature=1.0`, `top_p=0.95`, `reasoning_effort="max"`, `max_tokens=128,000`, `reasoning_content` preserved across tool-call turns) and graded with the **official `swebench` harness** (`swebench v5.0.2`).

![DeepSeek-V4.1-Flash-1214 EXL3 2.5 bpw Air-Gapped SWE-bench Verified-100](assets/dsv41_1214_250_swebench100_airgapped.png)

### Headline Results (Official `swebench` Harness · Air-Gapped `--network none`)

| Turn Cap | Resolved | Evaluated | Resolution Rate | Unresolved | Empty Patch (>cap) | Eval Errors | Infra Failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| **50 turns** | **`70`** | `100` | **`70.00%`** | `12` | `18` | `0` | `0` |
| **250 turns** | **`82`** | `100` | **`82.00%`** | `18` | `0` | `0` | `0` |

- **Integrity & submissions:** **`100 / 100`** trajectories verified `run_args = ["--rm", "--network", "none"]` (zero external network access); **`100 / 100`** cleanly `Submitted` (`82` in `<= 50` turns, `18` in `51–126` turns); `0` format errors, `0` length truncations, `0` agent/eval/infra errors.
- **Turns & reasoning:** `3,564` total API calls (median `31.0`, mean `35.64`, max `126`); **`3,548 / 3,564`** assistant turns preserved `reasoning_content`.
- **Tokens & runtime:** `179.46M` total tokens (`176.59M` prompt with **`96.45%`** KV cache hit rate; `2.87M` completion / `28.7K` mean per task, of which `2.15M` [`74.68%`] reasoning); median task wall time `341.8s` (mean `463.1s`), total elapsed `14,171s` (`3h 56m`) at 4 concurrent workers.

### Breakdown by Difficulty & Repository

| Difficulty | Tasks | Resolved @50 | Rate @50 | Resolved @250 | Rate @250 |
|---|---:|---:|---:|---:|---:|
| `<15 min fix` | 39 | 33 | 84.6% | **35** | **89.7%** |
| `15 min - 1 hour` | 52 | 34 | 65.4% | **44** | **84.6%** |
| `1-4 hours` | 8 | 3 | 37.5% | **3** | **37.5%** |
| `>4 hours` | 1 | 0 | 0.0% | 0 | 0.0% |

| Repository | Tasks | Resolved @50 | Rate @50 | Resolved @250 | Rate @250 |
|---|---:|---:|---:|---:|---:|
| `django/django` | 46 | 35 | 76.1% | 40 | 87.0% |
| `sympy/sympy` | 15 | 8 | 53.3% | 10 | 66.7% |
| `sphinx-doc/sphinx` | 9 | 4 | 44.4% | 5 | 55.6% |
| `matplotlib/matplotlib` | 7 | 3 | 42.9% | 6 | 85.7% |
| `scikit-learn/scikit-learn` | 6 | **6** | **100.0%** | **6** | **100.0%** |
| `astropy/astropy` | 5 | **5** | **100.0%** | **5** | **100.0%** |
| `pytest-dev/pytest` | 5 | 4 | 80.0% | 4 | 80.0% |
| `pydata/xarray` | 4 | **4** | **100.0%** | **4** | **100.0%** |
| `pylint-dev/pylint` | 2 | 1 | 50.0% | **2** | **100.0%** |
| `psf/requests` | 1 | 0 | 0.0% | 0 | 0.0% |

> **Methodology note on comparison figure:** Reference scores for [`local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE`](https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE) (`71%` @50 / `74%` @250) and Native `1214` MXFP4 (`72%` @50 / `76%` @250) are taken from their published model card. Because the two evaluations use different agent scaffolds (`mini-swe-agent v2.4.6` on TensorFold vs. LIL's FLARE harness) and independently sampled `seed=42` stratified-100 splits, cross-harness resolution deltas should be treated as directional rather than paired. Reproducible artifacts ([`verified-100-stratified-seed42.json`](eval/swebench-verified-100/verified-100-stratified-seed42.json), [`summary.json`](eval/swebench-verified-100/summary.json), [`t50` report](eval/swebench-verified-100/DeepSeek-V4.1-Flash-1214.dsv41-250-airgapped-max-verified100-t50.json), [`t250` report](eval/swebench-verified-100/DeepSeek-V4.1-Flash-1214.dsv41-250-airgapped-max-verified100-t250.json)) are included in this repository.

---

## Quality Evaluation vs Source Weights (123 Held-Out 4K Conversations)

Exact full-vocabulary (`129,280`) teacher-forced next-token evaluation against original [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) FP8/MXFP4 weights (with full external FP8 Engram tables active on all runs) across **123 held-out multi-domain conversations** (**268,575** total tokens / **128,774** scored assistant tokens, `max_len=4096`, `stride=4`, zero calibration overlap).

![DeepSeek-V4.1-Flash-1214 EXL3 2.5 bpw Quality Evaluation](assets/dsv41_1214_250_quality.png)

### Summary

| Metric | **EXL3 v3 `2.5 bpw` (INT8 default)** | **EXL3 v3 `2.5 bpw` (FP16 kernels)** |
|---|---:|---:|
| **Overall KL vs Source (nats)** | **`0.01529`** | **`0.01488`** |
| **Overall Top-1 Agreement** | **`96.40%`** | **`96.45%`** |
| **Quant PPL (vs Source `2.3318`)** | **`2.3237`** (`−0.35%`) | **`2.3234`** (`−0.36%`) |
| **Long Context `pos 2049–4096` KL** | **`0.00961`** (`96.58%` Top-1) | **`0.00958`** (`96.62%` Top-1) |
| **Core Weights Size (in RAM/VRAM)** | **`172 GiB`** (`41` shards, `2.53 bpw` avg) | **`172 GiB`** (`41` shards, `2.53 bpw` avg) |

### Per-Domain Results

| Domain | Scored Tokens | INT8 KL | **FP16 KL** | INT8 Top-1 | **FP16 Top-1** | Quant PPL (INT8) | Drift |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Code Generation** | 22,724 | `0.00535` | **`0.00507`** | 97.33% | **97.35%** | `2.5786` | −0.20% |
| **Mathematics** | 25,883 | `0.00616` | **`0.00603`** | 97.67% | **97.72%** | `1.8957` | +0.29% |
| **Single Tool Calls** | 5,610 | `0.00932` | **`0.00919`** | 98.27% | **98.41%** | `1.4700` | −0.03% |
| **Parallel Tool Calls** | 6,797 | `0.01001` | **`0.00961`** | 98.85% | **98.88%** | `1.4501` | +0.14% |
| **Agentic Coding** | 5,602 | `0.02099` | **`0.01855`** | 98.32% | **98.52%** | `1.6245` | −0.16% |
| **Multi-Step Tools** | 14,387 | **`0.02124`** | `0.02206` | **94.23%** | 94.15% | `2.8240` | −0.70% |
| **General Chat** | 10,943 | `0.02165` | **`0.02145`** | 95.21% | **95.35%** | `3.0037` | −0.67% |
| **Tool Abstention** | 18,475 | `0.02177` | **`0.02037`** | 95.02% | **95.06%** | `2.6138` | −1.13% |
| **Code Editing** | 2,703 | `0.02304` | **`0.02221`** | **98.52%** | **98.52%** | `1.4071` | +0.17% |
| **Short Chat** | 6,690 | `0.02314` | **`0.02288`** | 95.58% | **95.62%** | `2.9392` | −0.62% |
| **Multi-Turn Chat** | 8,960 | `0.03204` | **`0.03139`** | 93.88% | **94.08%** | `3.1336` | −0.64% |
| **Overall (11 Domains)** | **128,774** | **`0.01529`** | **`0.01488`** | **`96.40%`** | **`96.45%`** | **`2.3237`** | **−0.35%** |

### Position-Bucket Fidelity (Sparse Attention & Long Context)

| Token Position Range | Scored Tokens | INT8 KL | **FP16 KL** | INT8 Top-1 | **FP16 Top-1** | PPL Drift (INT8) |
|---|---:|---:|---:|---:|---:|---:|
| `1 – 512` | 17,389 | `0.02913` | **`0.02824`** | 95.42% | **95.47%** | −0.88% |
| `513 – 2,048` | 61,754 | `0.01593` | **`0.01535`** | 96.53% | **96.59%** | −0.17% |
| **`2,049 – 4,096`** | **49,631** | **`0.00961`** | **`0.00958`** | **96.58%** | **96.62%** | **−0.39%** |

### Series Comparison (`2.9 bpw` vs `2.5 bpw`)

![DeepSeek-V4.1-Flash-1214 EXL3 v3 2.9 bpw vs 2.5 bpw Comparison](assets/dsv41_1214_series_250_vs_290.png)

- **`2.9 bpw` (`199 GiB`, 2× DGX Spark):** [`Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`](https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw) — `0.01014` KL (`97.13%` Top-1)
- **`2.5 bpw` (`172 GiB`, 2× RTX PRO 6000):** [`Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000`](https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000) — `0.01529` KL (`96.40%` Top-1) **(this repo)**

---

## Architecture & Bitrate Recipe (`2.53 bpw` avg, `172 GiB` / `41` shards)

| Component | Bitrate | Codebook / Format |
|---|---:|---|
| Routed MoE experts (all `40` layers) | **`2.5 bpw`** | Uniform EXL3 `mul1` (zero `2.0 bpw`) |
| Dense MLA attention (`wq_a`, `wq_b`, `wkv`, `wo_a`, `wo_b`) | **`5.0 bpw`** | EXL3 `mul1` (CUDA-graph + INT8 ready) |
| Shared experts | **`5.0 bpw`** | EXL3 `mul1` |
| Sensitive sparse indexers (`indexer.wq_b`) & `lm_head` | **`6.0 bpw`** | EXL3 `mul1` |
| DSpark MTP drafter (`3` layers) | **`3.0 bpw`** | EXL3 `mul1` (`5.06 GiB`, target-verified) |
| Vision tower (`32` blocks + aligner) | **`16.0 bpw`** | Unquantized BF16 (`0.90 GiB`) |
| Engram tables (`layers.1`, `layers.14`) | External FP8 | Shards `47–48` from base repo |

## Calibration (`cal_v3.1`, coherent variable-length 4K)

- **Shape:** `283 × 4096` (`452,299` valid tokens, zero cross-conversation packing, `max BOS/row == 1`)
- **Formatting:** Rendered with `1214`'s native `encoding/encoding.py` + `tokenize_prompt()` across `chat`, `thinking` (`effort=50` & `effort=100`), including **148 DSML tool blocks** (with parallel calls), **173 non-empty `<think>` spans** (`83.9K` thinking tokens), **16 SWE trajectories**, `repo_prompts`, `CommitPackFT`, and **70 long sequences (`>2048`, `112.4K` sparse-context tokens)**.
- **Hessians:** MoE affinity-weighted (`-mae 0.01 -mar 262144 --out_scales auto`), `47,887/47,887` `.mul1` markers verified, `0` non-finite errors, `0` Viterbi retries, `0` main-model fallbacks.

## Usage & Compatibility

- Compatible with stock **[ExLlamaV3](https://github.com/turboderp-org/exllamav3) `v1.7.1+`**, **[TabbyAPI](https://github.com/theroyallab/tabbyAPI)**, and **TensorFold**.
- Place or symlink `model-00047-of-00048.safetensors` and `model-00048-of-00048.safetensors` from [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) alongside this checkpoint (or configure `EXL3_ENGRAM_DIR` / `engram_table_dir`).

## Credits

- **Base Model:** [DeepSeek AI](https://huggingface.co/deepseek-ai) — [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **EXL3 Format & Engine:** [turboderp](https://github.com/turboderp-org) — [ExLlamaV3](https://github.com/turboderp-org/exllamav3)
- **Quantization & Evaluation:** Mia-AiLab
