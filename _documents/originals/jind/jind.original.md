[Original](https://huggingface.co/jinaai/jina-decision-v1/raw/main/README.md)

---
pipeline_tag: text-classification
tags:
- transformers
- decision
- classification
- moe
- gemma4
language:
- en
base_model:
- google/gemma-4-26B-A4B-it
base_model_relation: finetune
inference: false
license: cc-by-nc-4.0
library_name: transformers
---

<p align="center">
<img src="https://huggingface.co/datasets/jinaai/documentation-images/resolve/main/logo.webp" alt="Jina AI: Your Search Foundation, Supercharged!" width="150px">
</p>

# jina-decision-v1: A General Decision Model

[Blog](https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/) | [API](https://jina.ai/api-dashboard/reranker/?model=jina-decision-v1) | [AWS](#) | [Azure](#) | [GCP](#) | [Tech Report](https://arxiv.org/abs/2612.23866)

`jina-decision-v1` is a general decision model. Give it a *state* and one or more *closed questions*. It returns a probability over the answers that question allows — a choice, a yes/no, or a score — and nothing else.

It is a fine-tune of [Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B-it) (Gemma Team, 2026), a mixture-of-experts model with **25.2B** parameters and **3.8B** active per token. jina-decision-v1 keeps that split: *the capacity of a large model, at the serving cost of a small one.* The same call covers routing, grading, retrieval judgments, tool choice, knowledge checks, and classification. Additional security data makes the model **state of the art** on the [Security Index](#security-index). That result is a domain strength of the same general model, for alert triage, prompt-injection checks, severity, and policy questions.

The headline metric is the **[Decision Index](https://github.com/apolinario/decision-index)**: **69.81** on edition **0.3** (public suite `release-v3`, 43 benchmarks, 140,620 requests).

| | |
| --- | --- |
| Decision Index 0.3 (public suite) | **69.81** (raw 76.97, breadth 69.04) |
| Public suite | `release-v3` — 43 benchmarks, 140,620 requests |
| Security Index | **82.3** overall by task |
| Backbone | Gemma 4 26B-A4B (8 of 128 experts + 1 shared, 30 layers) |
| Total / active parameters | **25.2B / 3.8B** |
| Vocabulary | 262K |
| Context | 256K tokens |
| Local run | Transformers ≥ 5.23, or vLLM ≥ 0.29 |
| License | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |

Decision Index 0.3 detail:

| | |
| --- | --- |
| Balanced skill | **69.81** |
| Balanced raw | 76.97 |
| Breadth skill | 69.04 |
| Knowledge & reasoning (skill) | 55.0 |
| Language (skill) | 71.7 |
| Retrieval (skill) | 76.4 |
| Tools (skill) | 86.0 |
| Arts & creativity (skill) | 60.6 |

Security Index detail:

| | |
| --- | --- |
| Overall by task | **82.3** |
| Overall by capability | 79.1 |
| AIDR core | 94.2 |
| Guardrails (agentic) | 94.6 |
| Policy refusal quality | 74.3 |
| Security reasoning & triage | 68.3 |

This repository ships the model weights **and** the custom code needed to load them (`trust_remote_code=True`). There is no separate serving package to install. Transformers uses `modeling.py` (`AutoModelForDecision` → `modeling.JinaDecisionV1ForDecision`). vLLM needs a one-time architecture registration from `decision_vllm.py` (see [vLLM](#vllm)). A normal causal `generate` call does not reproduce the evaluated model.

## Usage

### Jina API

The hosted API serves `jina-decision-v1` at `https://api.jina.ai/v1/decisions`. The request body is the same `state` + `questions` object used everywhere in this card; the response carries the same per-question answers (`choice`, `noul`, `score`) with `probabilities` and `confidence`.

```bash
curl https://api.jina.ai/v1/decisions \
  -H "Authorization: Bearer $JINA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jina-decision-v1",
    "state": "Build failed after the API key rotation. Customers cannot publish.",
    "questions": {
      "team": {
        "type": "choice",
        "instructions": "Which team should take this?",
        "criteria": {
          "billing": "Charges and refunds",
          "support": "Technical failures",
          "sales": "Questions about buying"
        }
      },
      "blocked": {
        "type": "noul",
        "instructions": "Is the customer blocked right now?"
      },
      "severity": {
        "type": "score",
        "instructions": "How severe is the customer impact?",
        "criteria": ["none", "low", "moderate", "high", "critical"]
      }
    }
  }'
```

```json
{
  "model": "jina-decision-v1",
  "answers": {
    "team": {
      "choice": "support",
      "probabilities": {"billing": 0.02, "support": 0.95, "sales": 0.03},
      "confidence": 0.95
    },
    "blocked": {"noul": 0.97},
    "severity": {
      "score": 3,
      "legend": ["none", "low", "moderate", "high", "critical"],
      "probabilities": [0.01, 0.04, 0.08, 0.72, 0.15],
      "confidence": 0.72
    }
  }
}
```

Get an API key at [jina.ai](https://jina.ai/api-key-manager/). No GPU, no setup; the request format and answer semantics are identical to the local backends below.

### Transformers

Requires Transformers **5.23 or later**, and a CUDA GPU with room for the BF16 MoE weights plus KV cache. **3.8B** parameters are active per token. The checkpoint still stores the full **25.2B**.

**Installation:**

```bash
pip install "transformers>=5.23"
```

**Load the model:**

```python
from transformers import AutoModelForDecision, AutoTokenizer

model = AutoModelForDecision.from_pretrained(
    "jinaai/jina-decision-v1",
    trust_remote_code=True,
    dtype="bfloat16",
    device_map="auto",
)
tokenizer = AutoTokenizer.from_pretrained("jinaai/jina-decision-v1")
```

**Decide:**

```python
request = {
    "state": "Build failed after the API key rotation. Customers cannot publish.",
    "questions": {
        "team": {
            "type": "choice",
            "instructions": "Which team should take this?",
            "criteria": {
                "billing": "Charges and refunds",
                "support": "Technical failures",
                "sales": "Questions about buying",
            },
        },
        "blocked": {
            "type": "noul",
            "instructions": "Is the customer blocked right now?",
        },
        "severity": {
            "type": "score",
            "instructions": "How severe is the customer impact?",
            "criteria": ["none", "low", "moderate", "high", "critical"],
        },
    },
}
answers = {}
for inputs, questions in model.decision_config.prepare_inputs(request, tokenizer):
    scores = model.decide(**inputs, decision_questions=questions)
    answers |= {
        question.name: question.answer(score.softmax(-1).tolist())
        for question, score in zip(questions, scores)
    }
print(answers["team"]["choice"], answers["blocked"]["noul"])
```

Each question is prepared and scored on its own. `answers` is keyed by question name. Adding, removing, or reordering questions does not change the others. Put everything a question needs into the state.

**Request:**

```python
{
    "state": str | dict | list,  # the context; non-strings are serialized as JSON
    "questions": {  # one or more questions about that state
        "<id>": {
            "type": "choice" | "noul" | "score",
            "instructions": str | None,
            "criteria": ...,  # see the table
        },
    },
}
```

| Type | `criteria` | Answer |
| --- | --- | --- |
| `choice` | `{option_name: description or null}`, 1 to 255 options | `choice`, `probabilities`, `confidence` |
| `noul` | optional `{"true": description, "false": description}` | `noul` = P(true) |
| `score` | list of 2 to 10 level descriptions, lowest first | `score` (expected level index), `probabilities`, `legend`, `confidence` |

Options are read in the order you provide them. Probabilities are normalized over the options that question presented. `decision_config.json` stores one temperature per question type (`choice`, `noul`, `score`). Both backends divide that type's logits by it once, before this normalization. Override it only if you have calibrated on your own traffic. A single temperature is a compromise across tasks; a threshold per task is usually better when the probability value itself drives an action.

For ranking, prefer the logit margin `true - false` on a `noul` question. Probabilities saturate; the margin does not.

## vLLM

Requires [vLLM](https://github.com/vllm-project/vllm) **0.29 or later** (Gemma 4) and Transformers **5.23 or later** (the decision prompt). vLLM 0.35 installs Transformers 5.25.1, which meets that requirement. Call `register()` once per process **before** `LLM(...)`.

The architecture check and EngineCore run in their own processes. They do not see the parent `sys.path`. Put the snapshot on `PYTHONPATH` before importing vLLM.

```python
import os
import sys
from huggingface_hub import snapshot_download

snapshot = snapshot_download("jinaai/jina-decision-v1")
# local checkout: snapshot = "/path/to/jina-decision-v1"
sys.path.insert(0, snapshot)
os.environ["PYTHONPATH"] = os.pathsep.join(
    [snapshot, *filter(None, os.environ.get("PYTHONPATH", "").split(os.pathsep))]
)

from vllm import LLM
from decision_vllm import decide, register, vllm_llm_kwargs

register()
# One 80GB GPU: max_num_seqs=256 and the default 8192 batched tokens reserve
# ~19.5 GiB for 262K-vocab logits at warmup and leave no KV blocks.
# max_model_len does not shrink that reservation.
llm = LLM(**vllm_llm_kwargs(
    "jinaai/jina-decision-v1",
    max_num_seqs=32,
    max_num_batched_tokens=2048,
))
# `request` is the dict from the Transformers example above.
answers = decide(llm, request)
print(answers["team"]["choice"], answers["blocked"]["noul"])
```

`request` is the same object as in the Transformers example. `decide` builds one prompt per question, reads the marker-head logits of the next token, and applies the temperatures in `decision_config.json`.

`vllm_llm_kwargs()` sets `hf_overrides` to `Gemma4ForDecisionVllm`, which appends the marker rows to the token embedding and writes the marker head into `lm_head`. It also sets `logprobs_mode="raw_logits"` (so `decide` softmaxes logits, not log-probabilities), `max_logprobs=-1`, `max_num_seqs=256` unless you override it, and `limit_mm_per_prompt` with no images. This checkpoint does not ship an image processor. `max_num_batched_tokens` is forwarded to `LLM`. Do not set `trust_remote_code`: the vLLM class is the registered one, not `modeling.py`.

## How a decision is scored

`JinaDecisionV1ForDecision` reads a marker head at the last token of the decision prompt: `<|choice_0|>`…`<|choice_254|>`, `<|level_0|>`…`<|level_9|>`, then `<|yes|>` and `<|no|>`. Scores are normalized over the markers that question presented. Marker spellings in caller text are escaped before tokenization, so user content cannot invent an option marker.

The context window is **256K** tokens, the same as [Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B-it). Training sequence length does not reduce it. One request may carry any number of questions about the same state, up to that length.

## Evaluation

**Decision Index 0.3** (`release-v3` public suite): **69.81** balanced skill over 43 benchmarks and 140,620 requests (76.97 balanced raw, 69.04 breadth skill). Area skills: knowledge 55.0, language 71.7, retrieval 76.4, tools 86.0, arts 60.6.

**Security Index**: **82.3** overall by task on the most reliable sources (v1), a 14-task score (79.1 overall by capability). Capability scores: guardrails (agentic) 94.6, policy refusal quality 74.3, security reasoning & triage 68.3. AIDR core — the mean of six agentic-security families (direct and indirect prompt injection, tool-call guardrails, command execution safety, secret exfiltration resistance, malicious agent-skill detection) — is 94.2. This covers direct and indirect prompt injection, tool-call guardrails, command execution safety, secret exfiltration resistance, malicious agent/tool/MCP detection, refusal quality, harmful content boundaries, vulnerability severity, CWE classification, phishing and malware detection, log triage, and smart-contract finding severity. The Security Index suite is being prepared for open release at [jinaai/security-index](https://huggingface.co/datasets/jinaai/security-index); the dataset is not public yet.

All numbers were produced with the vLLM backend on the full evaluation suites; no subsampling.

## Security questions

The predefined [jina-ai/security-questions](https://github.com/jina-ai/security-questions) library ships 33 closed security questions in 8 packs, answer sets, thresholds, and MITRE ATLAS and OWASP mappings for `jina-decision-v1`. Give its MCP `security_check` tool or `sq.sh` only a `state`; the questions and labels are predefined, and the catalog refreshes weekly on `main`.

\![Two live calls to jina-decision-v1](https://raw.githubusercontent.com/jina-ai/security-questions/main/assets/examples.svg)

## Base model

| | [Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B-it) |
| --- | --- |
| Total / active parameters | **25.2B / 3.8B** |
| Experts | 8 active / 128 total, plus 1 shared |
| Layers | 30 |
| Vocabulary | 262K |
| Context | 256K |
| License | Apache 2.0 |

Figures are taken from the [Gemma 4 model card](https://gemma.ai/models/gemma-4/model-card/). jina-decision-v1 keeps this **256K** context window. Its own weights are released under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

Use it to classify, route, grade, or check a state against criteria you supply, and to threshold the returned probability in application code. It is a poor fit for writing, summarization, translation, open-ended answers, and any task whose answer space is not closed. It should not be the only system behind a decision about a person’s credit, employment, housing, care, or legal standing.

## Citation

jina-decision-v1 is fine-tuned from [google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it). If you use it, please cite our tech report:

```bibtex
@techreport{krasakis2026decision,
      title={jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates},
      author={Krasakis, Antonis and Garcia Casademont, Emilia and Wang, Feng and Xiao, Han},
      year={2026},
      url={https://arxiv.org/abs/2612.23866},
      eprint={2612.23866},
      archivePrefix={arXiv},
      primaryClass={cs.CL}
}
```

[TBD: dataset citations.]

## License

`jina-decision-v1` is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The [Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B-it) base model remains Apache 2.0. For commercial usage inquiries, feel free to [contact us](https://jina.ai/contact-sales/).
