---
kind: model
id: argus--guard-4b-q8-0
name: ARGUS Guard 4B · Q8_0
title: ARGUS Guard 4B · Q8_0
author: Jalendar Reddy
info_url: https://huggingface.co/jalendarreddy/argus-guard-4b
research:
- articles/2026/guard-local.md
repositories:
- https://huggingface.co/jalendarreddy/argus-guard-4b
parameters:
  total_b: 4
purpose: Проверка текста перед передачей агенту. Испытания преимущественно на английском.
modalities:
  input:
  - text
  output:
  - classification
weights:
- path: gguf/argus-guard-4b-q8_0.gguf
  format: GGUF
history:
- date: '2026-12-26'
  event: repository_revision
  revision: 62718cbe8e3a3c9859216477f0184d88ffd62d9b
  version: ARGUS Guard 4B · Q8_0
sources:
- https://huggingface.co/jalendarreddy/argus-guard-4b/blob/62718cbe8e3a3c9859216477f0184d88ffd62d9b/README.md
added: '2026-12-28'
status: catalog
license: Apache-2.0
tags:
- security
- models
- weights
---

# ARGUS Guard 4B · Q8_0

Проверка текста перед передачей агенту. Испытания преимущественно на английском. Дата ревизии относится к репозиторию. [Измерения и оговорки](../../articles/2026/guard-local.md) · [Источник](../../_sources/argus-hf.md) · [README](readme.md) · [Лицензия](LICENSE). Веса не скачивались.
