---
kind: model
title: Theta-3B
added: '2026-12-23'
id: weightspacelabs--theta-3b
name: Theta-3B
author: Weight Space Labs
info_url: https://huggingface.co/weightspacelabs/theta-3B
research:
- articles/2026/theta.md
repositories:
- https://huggingface.co/weightspacelabs/theta-3B
parameters:
  total_b: 3
  active_b: null
purpose: Сжатие и восстановление весов других нейросетей
modalities:
  input:
  - weights
  output:
  - weights
weights:
- description: Safetensors, около 15 ГБ
  url: https://huggingface.co/weightspacelabs/theta-3B/tree/main
history:
- date: '2026-12-04'
  event: repository_created
- date: '2026-12-08'
  event: related_publication
  note: articles/2026/theta.md
sources:
- https://huggingface.co/weightspacelabs/theta-3B
- https://weightspacelabs.ai/theta/
tags:
- models
- weights
- research
author_role: repository_owner
status: documented
hf_id: weightspacelabs/theta-3B
base_model: null
license: mit
library: pytorch
readme_url: https://huggingface.co/weightspacelabs/theta-3B/blob/main/README.md
checked: '2026-12-23'
---

# Theta-3B

Сжатие и восстановление весов других нейросетей.

[Указатель 2026-W49](../../catalog/models/2026-W49.md) · [К выпуску](../../weeks/2026-W49.md)

Параметры · 3 млрд. Есть младшие версии на 200 млн и 1 млрд.

Лицензия по источнику · mit

[Сведения об объекте](https://huggingface.co/weightspacelabs/theta-3B) · [Theta: модель, которую обучили на весах 50 000 нейросетей](../../_documents/originals/theta/theta.ru.md)

Карточка сверена по ревизии `9b4d99992ce2` от 23 декабря 2026 года. Репозиторий создан 2026-12-04.

- [Safetensors, около 15 ГБ](https://huggingface.co/weightspacelabs/theta-3B/tree/main)

## Упоминания и исследования

- 2026-12-08 · [Theta сжимает веса нейросетей вдвое, но теряет часть их точности](../../articles/2026/theta.md)
