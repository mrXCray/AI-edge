---
kind: model
title: AliceAI-Foundation-80B-A3B-Base
added: '2026-12-23'
id: yandex--aliceai-foundation-80b-a3b-base
name: AliceAI-Foundation-80B-A3B-Base
author: Яндекс
info_url: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
research:
- articles/2026/alice-80b.md
repositories:
- https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
parameters:
  total_b: 81.29
  active_b: 3
  context_tokens: 262144
purpose: Базовая модель для русского языка и дообучения
modalities:
  input:
  - text
  output:
  - text
weights:
- description: Safetensors, около 163 ГБ
  url: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base/tree/main
history:
- date: '2026-09-12'
  event: repository_created
- date: '2026-09-21'
  event: release
- date: '2026-09-21'
  event: related_publication
  note: articles/2026/alice-80b.md
sources:
- https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- https://habr.com/ru/companies/yandex/articles/1083300/
tags:
- models
- weights
- training
author_role: repository_owner
status: documented
hf_id: yandex/AliceAI-Foundation-80B-A3B-Base
base_model: null
license: apache-2.0
library: transformers
readme_url: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base/blob/main/README.md
checked: '2026-12-23'
---

# AliceAI-Foundation-80B-A3B-Base

Базовая модель для русского языка и дообучения.

[Указатель 2026-W39](../../catalog/models/2026-W39.md) · [К выпуску](../../weeks/2026-W39.md)

Параметры · всего — 81,3 млрд по файлам, в карточке 80 млрд, активны — 3 млрд на токен. Контекст 262 144 токена.

Лицензия по источнику · apache-2.0

[Сведения об объекте](https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base) · [Карточка модели AliceAI-Foundation-80B-A3B-Base](../../_documents/originals/alice-card/alice-card.original.md) · [Яндекс рассказал, как обучал AliceAI-Foundation-80B-A3B-Base](../../_documents/originals/alice-habr/alice-habr.original.md)

Карточка сверена по ревизии `6feae06f7971` от 23 декабря 2026 года. Репозиторий создан 2026-09-12. Анонс вышел 2026-09-21.

- [Safetensors, около 163 ГБ](https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base/tree/main)

## Упоминания и исследования

- 2026-09-21 · [Яндекс открыл базовую модель на 80 млрд параметров, обученную с нуля](../../articles/2026/alice-80b.md)
