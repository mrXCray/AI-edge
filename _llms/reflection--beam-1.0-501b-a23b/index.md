---
kind: model
title: Beam 1.0
added: '2026-12-23'
id: reflection--beam-1.0-501b-a23b
name: Beam 1.0
author: Reflection
info_url: https://huggingface.co/reflection/Beam-1.0-501B-A23B
research:
- articles/2026/beam.md
repositories:
- https://huggingface.co/reflection/Beam-1.0-501B-A23B
parameters:
  total_b: 501.3
  active_b: 23.4
  context_tokens: 1000000
purpose: Программирование, вызов инструментов и работа с длинным контекстом
modalities:
  input:
  - text
  output:
  - text
weights:
- description: Safetensors, около 1 ТБ. Форматы BF16, FP8 и NVFP4
  url: https://huggingface.co/reflection/Beam-1.0-501B-A23B/tree/main
history:
- date: '2026-10-07'
  event: repository_created
- date: '2026-10-05'
  event: release
- date: '2026-10-05'
  event: related_publication
  note: articles/2026/beam.md
sources:
- https://huggingface.co/reflection/Beam-1.0-501B-A23B
- https://reflection.ai/blog/introducing-beam
tags:
- models
- weights
- agents
author_role: repository_owner
status: documented
hf_id: reflection/Beam-1.0-501B-A23B
base_model: null
license: apache-2.0
library: null
readme_url: https://huggingface.co/reflection/Beam-1.0-501B-A23B/blob/main/README.md
checked: '2026-12-23'
---

# Beam 1.0

Программирование, вызов инструментов и работа с длинным контекстом.

[Указатель 2026-W41](../../catalog/models/2026-W41.md) · [К выпуску](../../weeks/2026-W41.md)

Параметры · всего — 501,3 млрд, активны — 23,4 млрд на токен. Контекст до 1 млн токенов.

Лицензия по источнику · apache-2.0

[Сведения об объекте](https://huggingface.co/reflection/Beam-1.0-501B-A23B) · [Reflection представила открытую модель Beam](../../_documents/originals/beam-blog/beam-blog.ru.md) · [Карточка модели Beam 1.0](../../_documents/originals/beam-card/beam-card.ru.md)

Карточка сверена по ревизии `26ffcbfd40e0` от 23 декабря 2026 года. Репозиторий создан 2026-10-07. Анонс вышел 2026-10-05.

- [Safetensors, около 1 ТБ. Форматы BF16, FP8 и NVFP4](https://huggingface.co/reflection/Beam-1.0-501B-A23B/tree/main)

## Упоминания и исследования

- 2026-10-05 · [Beam даёт американские открытые веса на 501 млрд параметров, но в больших задачах кода уступает](../../articles/2026/beam.md)
