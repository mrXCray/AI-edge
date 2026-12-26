---
kind: model
title: Qwen4-35B-A3B
added: '2026-12-19'
id: qwen--qwen4-35b-a3b
name: Qwen4-35B-A3B
author: Qwen Team · Alibaba
info_url: https://huggingface.co/Qwen/Qwen4-35B-A3B
research:
- https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/tech_report.pdf
- articles/2026/qwen.md
- articles/2026/qwen-mtp.md
- articles/2026/chonk-cpp.md
repositories:
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/QwenLM/Qwen4
- https://www.modelscope.cn/collections/Qwen/Qwen4
- https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
parameters:
  total_b: null
  active_b: 3
  backbone_b: 35
  ngram_embedding_b: 20
  mtp_b: 2
  catalog_tensor_count_b: 56.82
  context_tokens: 1048576
purpose: Длинный контекст и мультимодальные агентные задачи
modalities:
  input:
  - text
  - image
  - video
  output:
  - text
weights:
- description: Safetensors. MTP обновлён 7 декабря
  url: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main
history:
- date: '2026-12-03'
  event: repository_created
- date: '2026-12-04'
  event: catalog_seen
- date: '2026-12-04'
  event: related_publication
  note: articles/2026/qwen.md
- date: '2026-12-07'
  event: related_publication
  note: articles/2026/qwen-mtp.md
- date: '2026-12-18'
  event: related_publication
  note: articles/2026/chonk-cpp.md
sources:
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md
- https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/tech_report.pdf
- https://github.com/arielshakaramiro/hf-model-watcher/blob/b9db48ead192c9d86d850e067329aaa233db190a/catalog/vision.csv
tags:
- models
- weights
- multimodal
- architecture
status: documented
hf_id: Qwen/Qwen4-35B-A3B
license: Apache-2.0
readme_url: https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md
readme: readme.md
---

# Qwen4-35B-A3B

Длинный контекст и мультимодальные агентные задачи.

[Указатель 2026-W49](../../catalog/models/2026-W49.md) · [К выпуску](../../weeks/2026-W49.md)

Параметры · основная сеть — 35 млрд, активны — 3 млрд, таблица n-грамм — 20 млрд, MTP — 2 млрд.

Лицензия по источнику · Apache-2.0

[Сведения об объекте](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [github.com](https://github.com/QwenLM/Qwen4) · [modelscope.cn](https://www.modelscope.cn/collections/Qwen/Qwen4) · [huggingface.co](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)

[Исходный README](readme.md) · [Перевод](readme.ru.md) · [Редакция издателя](https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md)

- [Safetensors. MTP обновлён 7 декабря](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main)

## Упоминания и исследования

- 2026-12-04 · [Qwen4-35B-A3B и память за пределами активных экспертов](../../articles/2026/qwen.md)
- 2026-12-07 · [Обновление MTP без замены основных весов Qwen4](../../articles/2026/qwen-mtp.md)
- 2026-12-18 · [Одна видеокарта 2020 года запустила модель на 95 млрд параметров в три с лишним раза быстрее обычного](../../articles/2026/chonk-cpp.md)
