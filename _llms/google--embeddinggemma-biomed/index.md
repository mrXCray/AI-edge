---
kind: model
title: EmbeddingGemma for Biomedicine
added: '2026-12-19'
id: google--embeddinggemma-biomed
name: EmbeddingGemma for Biomedicine
author: Google DeepMind
info_url: https://huggingface.co/google/embeddinggemma-biomed
research:
- articles/2026/embed.md
repositories:
- https://huggingface.co/google/embeddinggemma-biomed
parameters:
  total_b: 0.74
  active_b: null
  text_b: 0.27
  text_vision_b: 0.44
  audio_b: 0.3
  context_tokens: 8192
  embedding_dim: 768
purpose: Мультимодальный поиск. Звуковой энкодер без специальной донастройки
modalities:
  input:
  - text
  - image
  - audio
  output:
  - embedding
weights:
- description: Условия доступа указаны в карточке модели
  url: https://huggingface.co/google/embeddinggemma-biomed/tree/main
history:
- date: '2026-12-17'
  event: related_publication
  note: articles/2026/embed.md
sources:
- https://huggingface.co/google/embeddinggemma-biomed
tags:
- models
- weights
- multimodal
- retrieval
status: documented
hf_id: google/embeddinggemma-biomed
license: Health AI Developer Foundations Terms of Use
readme_url: https://huggingface.co/google/embeddinggemma-biomed/blob/main/README.md
---

# EmbeddingGemma for Biomedicine

Мультимодальный поиск. Звуковой энкодер без специальной донастройки.

[Указатель 2026-W51](../../catalog/models/2026-W51.md) · [К выпуску](../../weeks/2026-W51.md)

Параметры · всего — 0,74 млрд.

Лицензия по источнику · Health AI Developer Foundations Terms of Use

[Сведения об объекте](https://huggingface.co/google/embeddinggemma-biomed)

[README у издателя](https://huggingface.co/google/embeddinggemma-biomed/blob/main/README.md)

- [Условия доступа указаны в карточке модели](https://huggingface.co/google/embeddinggemma-biomed/tree/main)

## Упоминания и исследования

- 2026-12-17 · [EmbeddingGemma для поиска по медицинским текстам и изображениям](../../articles/2026/embed.md)
