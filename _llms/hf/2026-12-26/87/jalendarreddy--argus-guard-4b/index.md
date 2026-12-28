---
kind: model
id: hf/2026-12-26/87/jalendarreddy--argus-guard-4b
title: ARGUS Guard 4B
name: ARGUS Guard 4B
author: jalendarreddy
author_role: repository_owner
hf_id: jalendarreddy/argus-guard-4b
info_url: https://huggingface.co/jalendarreddy/argus-guard-4b
research:
- articles/2026/guard-local.md
repositories:
- https://huggingface.co/jalendarreddy/argus-guard-4b
parameters:
  total_b: 4
  scale: номинальный класс
purpose: Проверка текста перед передачей агенту. Испытания преимущественно на английском.
modalities:
  input:
  - text
  output:
  - text
weights:
- path: adapter/mlx_lora.safetensors
  format: safetensors
- path: gguf/argus-guard-4b-q8_0.gguf
  format: GGUF
- path: model-00001-of-00003.safetensors
  format: safetensors
- path: model-00002-of-00003.safetensors
  format: safetensors
- path: model-00003-of-00003.safetensors
  format: safetensors
base_model: Qwen3-4B-Instruct-2507
license: apache-2.0
history:
- date: '2026-12-26'
  event: repository_created
  utc: '2026-12-26T14:30:42.000Z'
- date: '2026-12-26'
  utc: '2026-12-26T16:19:10.000Z'
  event: last_modified
  note: Правка репозитория. Изменение весов не установлено.
added: '2026-12-27'
sources:
- https://huggingface.co/jalendarreddy/argus-guard-4b
- https://huggingface.co/api/models?sort=createdAt&direction=-1&limit=1000
- https://huggingface.co/api/models?sort=lastModified&direction=-1&limit=1000
- https://huggingface.co/jalendarreddy/argus-guard-4b/blob/62718cbe8e3a3c9859216477f0184d88ffd62d9b/README.md
tags:
- models
- catalog
- weights
- security
status: catalog
---

# ARGUS Guard 4B

Проверка текста перед передачей агенту. Испытания преимущественно на английском. · 2026-12-26 · jalendarreddy

[Карточка и README](https://huggingface.co/jalendarreddy/argus-guard-4b) · [Файлы](https://huggingface.co/jalendarreddy/argus-guard-4b/tree/main) · [День](../../README.md)

[W52](../../../../../weeks/2026-W52.md) · [Как получены сведения](../../../../../_sources/hf.md)

Правка на площадке 2026-12-26T16:19:10.000Z. Состав изменений не установлен.

[Оригинальный README](readme.md) · [Условия](LICENSE) · [Авторство и базовая модель](NOTICE) · [Методика](../../../../../_sources/argus-hf.md)

[Разбор испытаний](../../../../../articles/2026/guard-local.md)
