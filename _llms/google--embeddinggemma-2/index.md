---
kind: model
title: EmbeddingGemma 2
added: '2026-12-26'
id: google--embeddinggemma-2
name: EmbeddingGemma 2
author: Google
info_url: https://huggingface.co/google/embeddinggemma-2
research:
- articles/2026/embeddinggemma2.md
repositories:
- https://huggingface.co/google/embeddinggemma-2
parameters:
  total_b: 0.744
  active_b: null
  context_tokens: 8192
purpose: 'Поиск по смыслу среди текста, изображений, звука и видео'
modalities:
  input:
  - text
  - image
  - audio
  - video
  output:
  - embedding
weights:
- description: Safetensors, около 1,5 ГБ
  url: https://huggingface.co/google/embeddinggemma-2/tree/main
history:
- date: '2026-09-14'
  event: repository_created
- date: '2026-10-06'
  event: release
- date: '2026-10-06'
  event: related_publication
  note: articles/2026/embeddinggemma2.md
sources:
- https://huggingface.co/google/embeddinggemma-2
- https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/
tags:
- models
- weights
- retrieval
- multimodal
author_role: repository_owner
status: documented
hf_id: google/embeddinggemma-2
base_model: null
license: apache-2.0
library: transformers
readme_url: https://huggingface.co/google/embeddinggemma-2/blob/main/README.md
checked: '2026-12-26'
---

# EmbeddingGemma 2

Поиск по смыслу среди текста, изображений, звука и видео.

[Указатель 2026-W41](../../catalog/models/2026-W41.md) · [К выпуску](../../weeks/2026-W41.md)

Параметры · около 744 млн. Из них 270 млн — текст, 170 млн — изображения, 300 млн — звук. Контекст 8 тысяч токенов.

Лицензия по источнику · apache-2.0

[Сведения об объекте](https://huggingface.co/google/embeddinggemma-2) · [EmbeddingGemma 2: открытая мультимодальная модель эмбеддингов](../../_documents/originals/embeddinggemma2/embeddinggemma2.ru.md)

Карточка сверена по ревизии `f9972ac22e69` 26 декабря 2026 года. Репозиторий создан 2026-09-14. Анонс вышел 2026-10-06.

- [Safetensors, около 1,5 ГБ](https://huggingface.co/google/embeddinggemma-2/tree/main)

## Упоминания и исследования

- 2026-10-06 · [EmbeddingGemma 2 ищет по тексту, фото, звуку и видео прямо на телефоне](../../articles/2026/embeddinggemma2.md)
