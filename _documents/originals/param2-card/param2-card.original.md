[Original](https://huggingface.co/bharatgenai/Param2-Embedding-1.4B)

# Param2 Embedding 1.4B

## Index

1. Introduction
2. Architecture
3. Benchmarks
   - MTEB(Indic, v1) comparison
   - Speed
   - Smaller embeddings
4. Usage
   - Input format
   - vLLM server (Docker)
   - Offline inference
5. Intended use and limitations
6. Footnote
7. License
8. Citation

## Introduction

**Param2-Embedding-1.4B** is BharatGen's text embedding model for English and the 22 scheduled languages of India. It turns a query or a passage into one dense vector for search, retrieval, clustering and classification.

- **Highest score on MTEB(Indic, v1) in our own evaluation**: 79.97 (Mean, Task) and 82.19 (Mean, TaskType).
- **Fast to serve.** 7.5 ms per query and 688 documents per second indexed on one H100.
- **Small.** 1.42B parameters in total.
- **Flexible size.** 2048-dimensional embeddings that can be cut to 1024, 512 or 256 dimensions with little loss.
- **Ready to serve.** A vLLM image with an OpenAI-style `/v1/embeddings` endpoint that also accepts `instruction` and `dimensions`.

Supported languages: English, Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu and Urdu.

Part of the Param 2 family, as a specialist model for search.

- Learn more: [bharatgen.com/models/text/param-2-embedding](https://go.bharatgen.com/hf-param-2-embedding-page)
- Build with it at the BharatGen Embeddathon, Techfest 2026, IIT Bombay, 16–17 December: [details](https://go.bharatgen.com/hf-param-2-embedding-embeddathon)
- Also on [AIKosh](https://go.bharatgen.com/hf-param-2-embedding-aikosh)

> **Technical report coming soon.** A detailed technical report on the architecture, training and evaluation of Param2-Embedding-1.4B will be released soon. This card will link to it.

## Architecture

The model is a bidirectional encoder, trained for embeddings rather than generation, topped with a latent-attention pooling head. Every token attends to the full input; the token outputs then attend to a bank of 512 learned latents, and the embedding is the mean over the text tokens (the instruction is attended to but not pooled), L2-normalised.

Model details

| Total parameters | 1.42B (encoder 1.24B + pooling head 0.19B) |
| --- | --- |
| Hidden size / intermediate size | 2048 / 8192 |
| Layers | 16 |
| Attention | Grouped-query, bidirectional; 32 query heads, 8 KV heads |
| Pooling head | Latent attention, 512 latents, 8 heads |
| Embedding size | 2048, truncatable to 1024 / 512 / 256 |
| Max input length | 2048 tokens |
| Vocabulary | 128,000 |
| Activation / normalisation | SiLU / RMSNorm |
| Precision | bfloat16 |

## Benchmarks

| Benchmark | Score (Mean, Task) | Rank |
| --- | --- | --- |
| **MTEB(Indic, v1)** | **79.97** | **Highest score in our own evaluation** |
| MTEB(eng, v2) | 68.62 | #46 of 366 (#21 of 235 among models up to 2.5B parameters) |
| MTEB(Code, v1) | 58.85 | #57 of 280 |

MTEB(Indic, v1) comparison

The ten highest-scoring open models on MTEB(Indic, v1).

| Model | Params | MTEB(Indic, v1) |
| --- | --- | --- |
| **bharatgenai/Param2-Embedding-1.4B** | **1.42B** | **79.97** |
| LingoIITGN/FlowVec-v2 | 7.57B | 78.96 |
| codefuse-ai/F2LLM-v2-14B | 13.99B | 78.85 |
| LingoIITGN/FlowVec-v1 | 7.57B | 78.01 |
| codefuse-ai/F2LLM-v2-8B | 7.57B | 77.93 |
| microsoft/harrier-oss-v1-27b † | 27.01B | 77.90 |
| tencent/KaLM-Embedding-Gemma3-12B-2511 † | 11.77B | 76.97 |
| codefuse-ai/F2LLM-v2-4B | 4.02B | 76.58 |
| nvidia/llama-embed-nemotron-8b † | 7.50B | 76.31 |
| Qwen/Qwen3-Embedding-8B | 7.57B | 76.10 |

Speed

The same ten models on one H100 each, served the same way and timed by the same client.

| Model | Latency, 1 query (p50 / p95) | Indexing, docs/s | Load, queries/s |
| --- | --- | --- | --- |
| **bharatgenai/Param2-Embedding-1.4B** | **7.5 / 8.3 ms** | **688** | **524** |
| LingoIITGN/FlowVec-v2 | 13.0 / 14.5 ms | 109 | 273 |
| codefuse-ai/F2LLM-v2-14B | 19.0 / 21.0 ms | 59 | 172 |
| LingoIITGN/FlowVec-v1 | 13.1 / 14.3 ms | 112 | 270 |
| codefuse-ai/F2LLM-v2-8B | 13.4 / 14.7 ms | 109 | 247 |
| microsoft/harrier-oss-v1-27b | 29.2 / 30.2 ms | 72 | 167 |
| tencent/KaLM-Embedding-Gemma3-12B-2511 | 16.3 / 17.0 ms | 163 | 287 |
| codefuse-ai/F2LLM-v2-4B | 11.1 / 12.5 ms | 195 | 361 |
| nvidia/llama-embed-nemotron-8b | 13.3 / 15.8 ms | 112 | 240 |
| Qwen/Qwen3-Embedding-8B | 13.2 / 14.5 ms | 109 | 248 |

Smaller embeddings

Keep the first *N* values of the 2048-d embedding and re-normalise (or pass `"dimensions": N` to the server). No retraining is needed.

| Dimensions | MTEB(Indic, v1) | MTEB(eng, v2) |
| --- | --- | --- |
| 2048 | 79.97 | 68.62 |
| 1024 | 79.93 | 68.47 |
| 512 | 79.69 | 67.94 |
| 256 | 79.12 | 67.55 |

> See the footnote for evaluation details.

## Usage

Input format

Inputs are `BOS + "<instruction>: " + text`. The instruction is attended to but not pooled.

- **Queries**: add a task instruction, e.g. `Retrieve text based on user query.`
- **Documents and passages**: no instruction.

Similarity is the dot product of the normalised embeddings.

vLLM server (Docker)

The architecture `Param2EmbeddingModel` needs vLLM with Param2-Embedding support, available in this image. The model has its own `model_type`, so pass `--trust-remote-code`. The bundled server accepts `instruction` and `dimensions`, and also serves `/v1/rerank` and `/v1/score`:

```
docker run --gpus all -p 8000:8000 --entrypoint param2-embedding-serve \
  bharatgenai/vllm-openai-param2-embedding:v0.35.0 \
  --model bharatgenai/Param2-Embedding-1.4B --max-model-len 2048 --trust-remote-code

curl localhost:8000/v1/embeddings -H 'Content-Type: application/json' -d '{
  "input": ["भारत की राजधानी क्या है?"],
  "instruction": "Retrieve text based on user query.",
  "dimensions": 1024
}'
```

For documents only (no instruction), the standard vLLM server also works:

```
docker run --gpus all -p 8000:8000 bharatgenai/vllm-openai-param2-embedding:v0.35.0 \
  bharatgenai/Param2-Embedding-1.4B --runner pooling --max-model-len 2048 --trust-remote-code
```

Offline inference

Run this inside the Docker image above. The `vllm_param2_embedding` helpers come with the image and are not on pip.

```
from transformers import AutoTokenizer
from vllm import LLM
from vllm_param2_embedding import prepare

model = "bharatgenai/Param2-Embedding-1.4B"
tok = AutoTokenizer.from_pretrained(model, trust_remote_code=True)
llm = LLM(model=model, runner="pooling", max_model_len=2048, trust_remote_code=True)

prompts, params = prepare(tok, ["भारत की राजधानी क्या है?"], instruction="Retrieve text based on user query.")
q = llm.embed(prompts, pooling_params=params)[0].outputs.embedding
docs = llm.embed(["नई दिल्ली भारत की राजधानी है।"])           # documents: no instruction
scores = [sum(a * b for a, b in zip(q, d.outputs.embedding)) for d in docs]
```

Transformers

Works with transformers 4.57 or newer, on GPU or CPU, without vLLM. Pass `trust_remote_code=True` to both the tokenizer and the model:

```
import torch
from transformers import AutoModel, AutoTokenizer

model_id = "bharatgenai/Param2-Embedding-1.4B"
tok = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
model = AutoModel.from_pretrained(model_id, trust_remote_code=True, dtype=torch.bfloat16).to("cuda").eval()

q = model.encode(["भारत की राजधानी क्या है?"], tok, instruction="Retrieve text based on user query.")
d = model.encode(["नई दिल्ली भारत की राजधानी है।", "मुंबई महाराष्ट्र की राजधानी है।"], tok)   # documents: no instruction
scores = q @ d.T
```

`encode` handles the input format and returns normalised float32 embeddings. It takes `max_length` (default 2048) and `dimensions` (e.g. 1024) as options. On CPU, drop `.to("cuda")`.

## Intended use and limitations

Built for semantic search, retrieval for RAG, clustering, classification and cross-lingual retrieval between English and Indian languages.

It is built for Indian languages first and is not the best choice everywhere:

- **Retrieval tasks alone.** On MTEB(Indic, v1)'s retrieval tasks, Qwen3-Embedding-8B is ahead (94.7 against 89.9).
- **Manipuri** is far better than the alternatives (32.6 against 1.6 on conversational IN22) but still weak.
- **English** is mid-table on MTEB(eng, v2) (68.62, #46 of 366); retrieval is the main gap.
- **Code** was not a training target (58.85 on MTEB(Code, v1), #57 of 280).

Evaluate on your own data and languages before production use, and monitor quality, especially for lower-resource languages.

## Footnote

- **Scores.** This model's scores come from our own evaluation; scores for other models come from the public MTEB leaderboard snapshot of 12 December 2026. The English and code ranks place our score in that snapshot by Borda count, as the leaderboard ranks. All three benchmarks use a 2048-token input limit.
- **Instructions.** Each task uses its own MTEB instruction, except nine Indic classification tasks, which use a task-family instruction chosen on held-out data: Tasks Instruction SentimentAnalysisHindi, BengaliSentimentAnalysis `Classify the sentiment of the given review:` TweetSentimentClassification, UrduRomanSentimentClassification `Classify the sentiment of the given social media post:` Gujarati / Malayalam / Nepali / Punjabi NewsClassification `Classify the topic of the given news article:` HindiDiscourseClassification `Classify the discourse mode of the given text:`
- **†** Scored by us on 14 December 2026 with all 20 tasks, using the prompts mteb registers for each model; the public leaderboard has no full score for these yet.
- **Speed** (December 2026): one NVIDIA H100 80 GB per model, bf16, inputs capped at 512 tokens, the same vLLM version and client for every model. Latency: 300 queries sent one at a time. Indexing: 13,000 Indic and English paragraphs, 32 per request, 8 requests in flight. Load: 3,000 queries, 32 in flight.
- **Parameter counts** are totals, including token embeddings and, for this model, the pooling head.

## License

Param2-Embedding-1.4B is released under the [Apache License 2.0](https://choosealicense.com/licenses/apache-2.0/).

## Citation

A technical report is coming soon. Until then, please cite the model as:

```
@misc{bharatgen_param2_embedding_2026,
  title        = {Param2-Embedding-1.4B: Text Embeddings for English and 22 Indian Languages},
  author       = {{BharatGen}},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/bharatgenai/Param2-Embedding-1.4B}}
}
```

## About BharatGen

BharatGen is an AI company building open-weight AI models for India, for text, speech and vision, across 22 Indian languages and English. It is anchored at IIT Bombay and backed by DST and the IndiaAI Mission (MeitY), Government of India. Learn more at [bharatgen.com](https://go.bharatgen.com/hf-param-2-embedding-site).

## Contact

Ask in the Community tab.
