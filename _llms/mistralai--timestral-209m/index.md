---
kind: model
title: Timestral 209M
added: '2026-12-26'
id: mistralai--timestral-209m
name: Timestral 209M
author: Mistral AI
info_url: https://huggingface.co/mistralai/Timestral-209M
research:
- articles/2026/timestral.md
repositories:
- https://huggingface.co/mistralai/Timestral-209M
parameters:
  total_b: 0.209
  active_b: null
  context_tokens: 32768
purpose: 'Прогноз временных рядов без обучения на своих данных'
modalities:
  input:
  - time_series
  output:
  - time_series
weights:
- description: Веса модели 209M
  url: https://huggingface.co/mistralai/Timestral-209M/tree/main
history:
- date: '2026-10-14'
  event: repository_created
- date: '2026-10-15'
  event: release
- date: '2026-10-15'
  event: related_publication
  note: articles/2026/timestral.md
sources:
- https://huggingface.co/mistralai/Timestral-209M
- https://mistral.ai/news/timestral/
tags:
- models
- weights
- industry
author_role: repository_owner
status: documented
hf_id: mistralai/Timestral-209M
base_model: null
license: other
library: timestral
readme_url: https://huggingface.co/mistralai/Timestral-209M/blob/main/README.md
checked: '2026-12-26'
---

# Timestral 209M

Прогноз временных рядов без обучения на своих данных.

[Указатель 2026-W42](../../catalog/models/2026-W42.md) · [К выпуску](../../weeks/2026-W42.md)

Параметры · 209 млн. До 32 768 точек истории. В семействе есть версии на 5, 28 и 123 млн.

Лицензия по источнику · изменённая MIT

[Сведения об объекте](https://huggingface.co/mistralai/Timestral-209M) · [Mistral выпустила Timestral — модели прогнозов временных рядов](../../_documents/originals/timestral/timestral.ru.md)

Карточка сверена по ревизии `9874d252ab0a` 26 декабря 2026 года. Репозиторий создан 2026-10-14. Анонс вышел 2026-10-15.

- [Веса модели 209M](https://huggingface.co/mistralai/Timestral-209M/tree/main)

## Упоминания и исследования

- 2026-10-15 · [Timestral предсказывает показания датчиков без обучения на ваших данных и обходится без видеокарты](../../articles/2026/timestral.md)
