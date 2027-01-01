---
kind: model
id: research--cogr-1.7b
title: CoGR-1.7B
name: CoGR-1.7B
added: '2026-12-28'
sources:
- https://arxiv.org/pdf/2609.00638
- https://machinelearning.apple.com/research/co-evolving-generative-retriever
- https://arxiv.org/abs/2609.00638
author: Runpeng Dai, Kaili Huang, Changsung Kang, Ciya Liao
info_url: https://arxiv.org/abs/2609.00638
research:
- https://arxiv.org/pdf/2609.00638
- articles/2026/apple-match.md
repositories: []
parameters:
  backbone_b: 1.7
  generators: 2
purpose: Отбор кандидатов по терминам запроса и объекта
modalities:
  input:
  - text
  output:
  - keywords
weights: []
weight_status: Публикация не подтверждена
history:
- date: '2026-09-01'
  event: preprint_v1
  version: 2609.00638v1
- date: '2026-12-21'
  event: listed_by_apple
tags:
- models
- research
- retrieval
- training
---

# CoGR-1.7B

Вариант из [работы о совместном обучении](../../_documents/originals/apple-match/apple-match.original.pdf) · [Перевод](../../_documents/originals/apple-match/apple-match.ru.md) · [Markdown](../../_documents/originals/apple-match/apple-match.text.md). Масштаб относится к основе генератора. Свободный доступ к статье не подтверждает публикацию обученных весов.

[Apple и Университет Северной Каролины обучили обе стороны поиска выбирать общие ключевые слова](../../articles/2026/apple-match.md) · 2026-12-21
