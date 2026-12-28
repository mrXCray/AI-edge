---
kind: model
id: fast-prompt-guard--base
name: fast-prompt-guard · base
title: fast-prompt-guard · base
author: anthod0
info_url: https://github.com/anthod0/fast-prompt-guard
research:
- articles/2026/guard-local.md
repositories:
- https://github.com/anthod0/fast-prompt-guard
parameters:
  total_b: null
purpose: Проверка текста перед передачей агенту. Испытания преимущественно на английском.
modalities:
  input:
  - text
  output:
  - classification
weights:
- path: packages/prompt-guard/dist/base.bin
  format: bin
  bytes: 1150530
  git_blob: 5eee19557b0759526fe0cab0cea6a951013b4b26
  url: https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/packages/prompt-guard/dist/base.bin
history:
- date: '2026-12-25'
  event: repository_revision
  revision: df75066be4d331b8d432b76ee2189e300d8f0b7f
  version: fast-prompt-guard · base
sources:
- https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/README.md
added: '2026-12-28'
status: catalog
license: MIT
tags:
- security
- models
- weights
---

# fast-prompt-guard · base

Проверка текста перед передачей агенту. Испытания преимущественно на английском. Дата ревизии относится к репозиторию. [Измерения и оговорки](../../articles/2026/guard-local.md) · [Источник](../../_sources/fast-guard.md) · [README](readme.md) · [Лицензия](LICENSE). Веса не скачивались.
