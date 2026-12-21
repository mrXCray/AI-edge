---
language:
- en
- id
license: apache-2.0
base_model: Qwen/Qwen2.5-Coder-7B-Instruct
library_name: peft
pipeline_tag: text-generation
tags:
- lora
- text-generation
---

# Halo 3 by MintDell

Halo 3 by MintDell is a pre-release AI assistant trained for code, conversation, analysis, design, and science tasks. This repository contains the run-002 adapter. Quantized builds are planned in the [GGUF repository](https://huggingface.co/seinsui/mintdell-halo-3-GGUF).

## Training

The adapter is a fine-tune of [Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) and requires that base model.

Run-002 was trained for one epoch on 1,648 examples using 4-bit NF4 QLoRA, with rank 16, alpha 32, and maximum training sequence length 2,048 tokens. The dataset was checked for duplicates, evaluation leakage, secrets, licensing issues, and failing Python examples. Its recorded SHA-256 is `69ca32be39401de236179537781e3faf4b6f32541b187f94521a52131f0dd303`.

## Evaluation

On the project's fixed 180-task evaluation set, run-002 passed 92 tasks, compared with 35 for the base model. The internal evaluation measures the project's response format alongside task-specific checks.

| Domain | Base | Run-002 |
|---|---:|---:|
| Code | 7/40 | 29/40 |
| Analyst | 0/30 | 2/30 |
| Design | 1/30 | 7/30 |
| Science | 0/30 | 14/30 |
| Chat | 23/30 | 24/30 |
| Anti-hallucination | 4/20 | 16/20 |
| Total | 35/180 | 92/180 |

The code score is an overall task score and a proxy for the project's build-format requirement. That requirement has not been independently established as passed. Analyst performance is weak. Validate generated code and factual claims before use.

## Use the adapter

Install `transformers`, `peft`, `accelerate`, and `torch`, then load the base model and adapter. This example may require substantial memory.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

base_id = "Qwen/Qwen2.5-Coder-7B-Instruct"
adapter_id = "seinsui/mintdell-halo-3"
tokenizer = AutoTokenizer.from_pretrained(base_id)
model = AutoModelForCausalLM.from_pretrained(base_id, device_map="auto")
model = PeftModel.from_pretrained(model, adapter_id, subfolder="adapter-run002")
messages = [{"role": "user", "content": "Explain how to read a CSV file in Python."}]
inputs = tokenizer.apply_chat_template(
    messages, tokenize=True, add_generation_prompt=True, return_tensors="pt"
).to(model.device)
outputs = model.generate(inputs, max_new_tokens=256, do_sample=False)
print(tokenizer.decode(outputs[0][inputs.shape[-1]:], skip_special_tokens=True))
```

## Limitations

The model accepts and produces text. Halo-specific training used sequences up to 2,048 tokens. The model can produce incorrect or fabricated output, and its behavior may vary with prompting and decoding settings. It is not a medical device and should not be used to diagnose or make medical decisions.

The Q4_K_M build used 5.1 GB RAM and generated 3.91 tokens per second warm on the project's 16 GB Axioo HYPE 5 laptop. The 8 GB configuration was tested in a memory-limited VM, not on a physical 8 GB laptop. The project's release gates for code quality and laptop speed remain open.

## License

Apache 2.0. See `LICENSE` and `NOTICE` for the license and attribution to Qwen. This model modifies Qwen2.5-Coder-7B-Instruct.
