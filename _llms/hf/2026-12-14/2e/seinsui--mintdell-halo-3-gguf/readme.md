---
language:
- en
- id
license: apache-2.0
base_model: Qwen/Qwen2.5-Coder-7B-Instruct
pipeline_tag: text-generation
tags:
- gguf
- text-generation
---

# Halo 3 by MintDell — GGUF

These quantized builds contain the run-002 pre-release of Halo 3 by MintDell. The [adapter model card](https://huggingface.co/seinsui/mintdell-halo-3) records the base model, training details, evaluation, and limitations.

| Variant | File | SHA-256 |
|---|---|---|
| Q4_K_M | `halo3-run002-q4_k_m.gguf` | `3ca05fc4a2c504bbf0a964dd74024bf8c369de3ceb1a6850aad05ef2f11a5190` |
| Q3_K_M (upload pending) | `halo3-run002-q3_k_m.gguf` | `20e48107c67c71276ab7ec40e7f4a940b3450c66521c2ffa3128daf735ba5aa6` |

## Run with Ollama

Download the Q4_K_M file and the Modelfile from this repository into the same directory, then run:

```bash
ollama create halo-3-run002 -f Modelfile
ollama run halo-3-run002
```

The supplied Modelfile uses a context size of 4,096. For the 8 GB configuration, change its `FROM` line to the Q3_K_M file and `num_ctx` to 2,048.

On an Axioo HYPE 5 laptop with 16 GB RAM, Q4_K_M used 5.1 GB and generated 3.91 tokens per second warm. The Q3 8 GB configuration was tested in a memory-limited VM. The project's code quality and laptop speed release gates remain open.

This model can produce incorrect output. Check generated code and factual claims. It is not a medical device.

## License

Apache 2.0. See `LICENSE` and `NOTICE` for attribution to Qwen.
