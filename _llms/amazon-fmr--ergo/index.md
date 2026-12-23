---
kind: model
title: Ergo
added: '2026-12-23'
id: amazon-fmr--ergo
name: Ergo
author: Amazon Frontier Model Research
info_url: https://huggingface.co/Amazon-FMR/Ergo
research:
- articles/2026/ergo.md
repositories:
- https://huggingface.co/Amazon-FMR/Ergo
parameters:
  total_b: 1100
  active_b: 55
  context_tokens: 1048576
purpose: Программирование и офисные задачи с длинным контекстом
modalities:
  input:
  - text
  output:
  - text
weights:
- description: MXFP4, 626 ГБ
  url: https://huggingface.co/Amazon-FMR/Ergo/tree/main
history:
- date: '2026-11-23'
  event: repository_created
- date: '2026-12-01'
  event: release
- date: '2026-12-01'
  event: related_publication
  note: articles/2026/ergo.md
sources:
- https://huggingface.co/Amazon-FMR/Ergo
- https://www.aboutamazon.com/amazon-ergo
tags:
- models
- weights
- agents
author_role: repository_owner
status: documented
hf_id: Amazon-FMR/Ergo
base_model: null
license: amazon-ergo-open-weight-license
library: transformers
readme_url: https://huggingface.co/Amazon-FMR/Ergo/blob/main/README.md
checked: '2026-12-23'
---

# Ergo

Программирование и офисные задачи с длинным контекстом.

[Указатель 2026-W48](../../catalog/models/2026-W48.md) · [К выпуску](../../weeks/2026-W48.md)

Параметры · всего — 1,1 трлн, активны — 55 млрд на токен. Контекст 1 млн токенов, ответ до 128 тыс.

Лицензия по источнику · amazon-ergo-open-weight-license

[Сведения об объекте](https://huggingface.co/Amazon-FMR/Ergo) · [Amazon выпустила открытую модель Ergo](../../_documents/originals/ergo/ergo.ru.md) · [Карточка модели Amazon Ergo](../../_documents/originals/ergo-card/ergo-card.ru.md)

Карточка сверена по ревизии `6c3135eb42c8` от 23 декабря 2026 года. Репозиторий создан 2026-11-23. Анонс вышел 2026-12-01.

- [MXFP4, 626 ГБ](https://huggingface.co/Amazon-FMR/Ergo/tree/main)

## Упоминания и исследования

- 2026-12-01 · [Amazon открыла веса Ergo: быстрая и недорогая модель, но только для текста](../../articles/2026/ergo.md)
