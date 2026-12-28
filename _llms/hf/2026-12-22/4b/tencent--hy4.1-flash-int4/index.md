---
kind: model
id: hf/2026-12-22/4b/tencent--hy4.1-flash-int4
title: Hy4.1-flash-INT4
name: Hy4.1-flash-INT4
author: tencent
author_role: repository_owner
hf_id: tencent/Hy4.1-flash-INT4
info_url: https://huggingface.co/tencent/Hy4.1-flash-INT4
research:
- articles/2026/hy41.md
repositories:
- https://huggingface.co/tencent/Hy4.1-flash-INT4
- https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash-INT4
parameters:
  total_b: 220
  active_b: 12
  engram_b: 63.5
  text_active_b: 11.3
purpose: Работа с изображениями, документами и интерфейсами
modalities:
  input:
  - text
  - image
  output:
  - text
weights:
- safetensors
- INT4
base_model: null
license: Tencent Hy License 1.0
history:
- date: '2026-12-22'
  event: repository_created
  utc: '2026-12-22T12:28:13.000Z'
- date: '2026-12-24'
  utc: '2026-12-24T08:06:46.000Z'
  event: last_modified
  note: Правка репозитория. Изменение весов не установлено.
added: '2026-12-27'
sources:
- https://huggingface.co/tencent/Hy4.1-flash-INT4
- https://huggingface.co/api/models?sort=createdAt&direction=-1&limit=1000
- https://huggingface.co/api/models?sort=lastModified&direction=-1&limit=1000
- https://github.com/arielshakaramiro/hf-model-watcher/blob/57b13709dfc67cdc1d829a9e52d561ce27b3b798/catalog/vision.csv
tags:
- models
- catalog
- weights
status: catalog
revision: 511b3709fccd1889fbc2f5abb8b957fbdbaf1872
readme: readme.md
context_tokens: 1048576
---

# Hy4.1-flash-INT4

Генерация текста · 2026-12-22 · tencent

[Карточка и README](https://huggingface.co/tencent/Hy4.1-flash-INT4) · [Файлы](https://huggingface.co/tencent/Hy4.1-flash-INT4/tree/main) · [День](../../README.md)

[W52](../../../../../weeks/2026-W52.md) · [Как получены сведения](../../../../../_sources/hf.md)

Правка на площадке 2026-12-24T08:06:46.000Z. Состав изменений не установлен.

[Картотека](../../../../../_sources/hy41-int4.md) · [Описание](readme.md) · [Лицензия](LICENSE)

[У Hy4.1 flash активны около 12 миллиардов параметров, но для хранения нужны все 220 миллиардов](../../../../../articles/2026/hy41.md) · 2026-12-24

[Документация на китайском языке](readme.zh.md) · [Оригинал в архиве](../../../../../_documents/originals/hy41-int4-zh/hy41-int4-zh.original.md)
