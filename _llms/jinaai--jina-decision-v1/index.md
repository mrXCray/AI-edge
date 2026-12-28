---
kind: model
title: jina-decision-v1
added: '2026-12-19'
id: jinaai--jina-decision-v1
name: jina-decision-v1
author: Jina AI · Elastic
info_url: https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/
research:
- https://arxiv.org/abs/2612.23866
- articles/2026/jina.md
- articles/2026/decision2.md
repositories:
- https://huggingface.co/jinaai/jina-decision-v1
parameters:
  total_b: 25.2
  active_b: 3.8
  context_declared: 256K
purpose: Оценка вероятностей для заданных вариантов ответа
modalities:
  input:
  - text
  output:
  - probabilities
weights:
- description: Safetensors · BF16
  url: https://huggingface.co/jinaai/jina-decision-v1/tree/main
history:
- date: '2026-12-15'
  event: related_publication
  note: articles/2026/jina.md
- date: '2026-12-15'
  event: related_publication
  note: articles/2026/decision2.md
- date: '2026-12-26'
  utc: '2026-12-26T23:58:17.000Z'
  event: last_modified
  note: Правка репозитория. Изменение весов не установлено.
sources:
- https://huggingface.co/jinaai/jina-decision-v1
- https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/
- https://arxiv.org/abs/2612.23866
tags:
- models
- weights
- security
- agents
status: documented
hf_id: jinaai/jina-decision-v1
license: CC BY-NC 4.0
readme_url: https://huggingface.co/jinaai/jina-decision-v1/blob/main/README.md
---

# jina-decision-v1

Оценка вероятностей для заданных вариантов ответа.

[Указатель 2026-W51](../../catalog/models/2026-W51.md) · [К выпуску](../../weeks/2026-W51.md)

Параметры · всего — 25,2 млрд, активны — 3,8 млрд.

Лицензия по источнику · CC BY-NC 4.0

[Сведения об объекте](https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/) · [huggingface.co](https://huggingface.co/jinaai/jina-decision-v1)

[README у издателя](https://huggingface.co/jinaai/jina-decision-v1/blob/main/README.md)

- [Safetensors · BF16](https://huggingface.co/jinaai/jina-decision-v1/tree/main)

## Упоминания и исследования

- 2026-12-15 · [Jina оценивает варианты решения до генерации ответа](../../articles/2026/jina.md)
- 2026-12-15 · [Gemini Decision 2 не пишет текст, а за десятые доли секунды отвечает «да», «нет» или «насколько»](../../articles/2026/decision2.md)
