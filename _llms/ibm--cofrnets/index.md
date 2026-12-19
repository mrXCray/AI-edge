---
kind: model
title: CoFrNets
added: '2026-12-19'
id: ibm--cofrnets
name: CoFrNets
author: IBM Research
info_url: https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md
research:
- https://arxiv.org/abs/2611.32041
- https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets
- https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models
- articles/2026/spec.md
- articles/2026/cofr.md
repositories:
- https://github.com/IBM/CoFrNets
parameters:
  total_b: null
  active_b: null
purpose: Семейство нейросетевых слоёв на основе цепных дробей
modalities:
  input:
  - features
  output:
  - features
weights: []
history:
- date: '2026-11-24'
  event: related_publication
  note: articles/2026/spec.md
- date: '2026-12-04'
  event: related_publication
  note: articles/2026/cofr.md
sources:
- https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md
- https://arxiv.org/abs/2611.32041
- https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets
- https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models
tags:
- models
- architecture
status: documented
license: Apache-2.0 (код)
role: architecture
readme: readme.md
readme_url: https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md
---

# CoFrNets

Семейство нейросетевых слоёв на основе цепных дробей.

[Указатель 2026-W48](../../catalog/models/2026-W48.md) · [К выпуску](../../weeks/2026-W48.md)

Лицензия по источнику · Apache-2.0 (код)

[Сведения об объекте](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md) · [github.com](https://github.com/IBM/CoFrNets)

[Исходный README](readme.md) · [Редакция издателя](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md) · [Лицензия](LICENSE)

Подтверждённого списка доступных весов в карточке пока нет.

## Упоминания и исследования

- 2026-11-24 · [Спектральное ограничение для устойчивого обучения сетей на цепных дробях](../../articles/2026/spec.md)
- 2026-12-04 · [IBM открыла код нейросетей на основе цепных дробей](../../articles/2026/cofr.md)

[README на русском](readme.ru.md)
