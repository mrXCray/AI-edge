---
kind: model
title: MOSS-Image-Base
added: '2026-12-19'
id: openmoss-team--moss-image-base
name: MOSS-Image-Base
author: OpenMOSS
info_url: https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
research:
- https://arxiv.org/abs/2610.23374
- articles/2026/moss.md
- articles/2026/moss-test.md
repositories:
- https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- https://github.com/OpenMOSS/MOSS-Image
- https://modelscope.cn/models/openmoss/MOSS-Image-Base
parameters:
  total_b: null
  active_b: null
  backbone_b: 5
purpose: Генерация изображений с текстом и сложной композицией
modalities:
  input:
  - text
  output:
  - image
weights:
- description: Веса Base
  url: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/tree/main
history:
- date: '2026-10-16'
  event: related_publication
  note: articles/2026/moss.md
- date: '2026-11-28'
  event: related_publication
  note: articles/2026/moss-test.md
sources:
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
- https://arxiv.org/abs/2610.23374
- https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
tags:
- models
- weights
- media
status: documented
hf_id: OpenMOSS-Team/MOSS-Image-Base
license: null
readme_url: https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
readme: readme.md
---

# MOSS-Image-Base

Генерация изображений с текстом и сложной композицией.

[Указатель 2026-W42](../../catalog/models/2026-W42.md) · [К выпуску](../../weeks/2026-W42.md)

Параметры · основная сеть — 5 млрд.

[Сведения об объекте](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md) · [huggingface.co](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base) · [github.com](https://github.com/OpenMOSS/MOSS-Image) · [modelscope.cn](https://modelscope.cn/models/openmoss/MOSS-Image-Base)

[Исходный README](readme.md) · [Перевод](readme.ru.md) · [Редакция издателя](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md) · [Лицензия](LICENSE)

- [Веса Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/tree/main)

## Упоминания и исследования

- 2026-10-16 · [MOSS-Image и воспроизведение длинных надписей](../../articles/2026/moss.md)
- 2026-11-28 · [Как проверить генератор на длинном тексте и вёрстке](../../articles/2026/moss-test.md)
