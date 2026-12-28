---
kind: model
id: argus--guard-4b-mlx-lora
name: ARGUS Guard 4B · MLX LoRA
title: ARGUS Guard 4B · MLX LoRA
author: Jalendar Reddy
info_url: https://huggingface.co/jalendarreddy/argus-guard-4b
research:
- articles/2026/guard-local.md
repositories:
- https://huggingface.co/jalendarreddy/argus-guard-4b
parameters:
  total_b: null
purpose: Проверка текста перед передачей агенту. Испытания преимущественно на английском.
modalities:
  input:
  - text
  output:
  - classification
weights:
- path: adapter/mlx_lora.safetensors
  format: safetensors
history:
- date: '2026-12-26'
  event: repository_revision
  revision: 62718cbe8e3a3c9859216477f0184d88ffd62d9b
  version: ARGUS Guard 4B · MLX LoRA
sources:
- https://huggingface.co/jalendarreddy/argus-guard-4b/blob/62718cbe8e3a3c9859216477f0184d88ffd62d9b/README.md
added: '2026-12-28'
status: catalog
license: Apache-2.0
tags:
- security
- models
- weights
- lora
base_model: Qwen3-4B-Instruct-2507
---

# ARGUS Guard 4B · MLX LoRA

Проверка текста перед передачей агенту. Испытания преимущественно на английском. Дата ревизии относится к репозиторию. [Измерения и оговорки](../../articles/2026/guard-local.md) · [Источник](../../_sources/argus-hf.md) · [README](readme.md) · [Лицензия](LICENSE). Веса не скачивались.
