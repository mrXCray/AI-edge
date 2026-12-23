---
kind: model
title: DR-Tulu2-4B
added: '2026-12-23'
id: allenai--dr-tulu2-4b
name: DR-Tulu2-4B
author: Allen Institute for AI
info_url: https://huggingface.co/allenai/DR-Tulu2-4B
research:
- articles/2026/dr-tulu2.md
repositories:
- https://huggingface.co/allenai/DR-Tulu2-4B
parameters:
  total_b: 4.54
  active_b: null
purpose: Глубокий поиск с ответом по источникам
modalities:
  input:
  - text
  output:
  - text
weights:
- description: Safetensors, около 9 ГБ
  url: https://huggingface.co/allenai/DR-Tulu2-4B/tree/main
history:
- date: '2026-11-30'
  event: repository_created
- date: '2026-12-01'
  event: release
- date: '2026-12-01'
  event: related_publication
  note: articles/2026/dr-tulu2.md
sources:
- https://huggingface.co/allenai/DR-Tulu2-4B
- https://allenai.org/papers/dr-tulu2
tags:
- models
- weights
- agents
author_role: repository_owner
status: documented
hf_id: allenai/DR-Tulu2-4B
base_model: Qwen/Qwen3.5-4B
license: apache-2.0
library: transformers
readme_url: https://huggingface.co/allenai/DR-Tulu2-4B/blob/main/README.md
checked: '2026-12-23'
---

# DR-Tulu2-4B

Глубокий поиск с ответом по источникам.

[Указатель 2026-W49](../../catalog/models/2026-W49.md) · [К выпуску](../../weeks/2026-W49.md)

Параметры · 4 млрд по карточке, 4,54 млрд по файлам. Обучена с контекстом 128 тыс. токенов.

Лицензия по источнику · apache-2.0

[Сведения об объекте](https://huggingface.co/allenai/DR-Tulu2-4B) · [Карточка модели DR-Tulu2-4B](../../_documents/originals/tulu-card/tulu-card.ru.md) · [DR Tulu 2: агента учат искать в придуманных интернет-средах](../../_documents/originals/tulu-paper/tulu-paper.ru.md)

Карточка сверена по ревизии `bde87918a225` от 23 декабря 2026 года. Репозиторий создан 2026-11-30. Анонс вышел 2026-12-01.

- [Safetensors, около 9 ГБ](https://huggingface.co/allenai/DR-Tulu2-4B/tree/main)

## Упоминания и исследования

- 2026-12-01 · [Модель на 4 млрд параметров научили искать в интернете, ни разу не выпустив её в сеть](../../articles/2026/dr-tulu2.md)
