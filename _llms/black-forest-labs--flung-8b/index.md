---
kind: model
title: FLUNG 8B
added: '2026-12-23'
id: black-forest-labs--flung-8b
name: FLUNG 8B
author: Black Forest Labs
info_url: https://huggingface.co/black-forest-labs/flung-8b
research:
- articles/2026/flung.md
repositories:
- https://huggingface.co/black-forest-labs/flung-8b
parameters:
  total_b: 9.03
  active_b: null
purpose: Исследование потоковой генерации текста блоками
modalities:
  input:
  - text
  output:
  - text
weights:
- description: Safetensors, около 18 ГБ
  url: https://huggingface.co/black-forest-labs/flung-8b/tree/main
history:
- date: '2026-12-04'
  event: repository_created
- date: '2026-12-04'
  event: related_publication
  note: articles/2026/flung.md
sources:
- https://huggingface.co/black-forest-labs/flung-8b
tags:
- models
- weights
- research
author_role: repository_owner
status: documented
hf_id: black-forest-labs/flung-8b
base_model: null
license: cc-by-nc-4.0
library: transformers
readme_url: https://huggingface.co/black-forest-labs/flung-8b/blob/main/README.md
checked: '2026-12-23'
---

# FLUNG 8B

Исследование потоковой генерации текста блоками.

[Указатель 2026-W49](../../catalog/models/2026-W49.md) · [К выпуску](../../weeks/2026-W49.md)

Параметры · 7,9 млрд, вместе с таблицами слов — 9,03 млрд.

Лицензия по источнику · cc-by-nc-4.0

[Сведения об объекте](https://huggingface.co/black-forest-labs/flung-8b) · [Карточка модели FLUNG 8B](../../_documents/originals/flung-card/flung-card.ru.md)

Карточка сверена по ревизии `38e2406e4850` от 23 декабря 2026 года. Репозиторий создан 2026-12-04.

- [Safetensors, около 18 ГБ](https://huggingface.co/black-forest-labs/flung-8b/tree/main)

## Упоминания и исследования

- 2026-12-04 · [Авторы FLUX научили потоковую модель писать текст блоками по 128 токенов](../../articles/2026/flung.md)
