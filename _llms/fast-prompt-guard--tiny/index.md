---
kind: model
id: fast-prompt-guard--tiny
name: fast-prompt-guard · tiny
title: fast-prompt-guard · tiny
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
- path: packages/prompt-guard/dist/tiny.bin
  format: bin
  bytes: 295588
  git_blob: d813c56a8530a37420527eb754937c82e9338610
  url: https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/packages/prompt-guard/dist/tiny.bin
history:
- date: '2026-12-25'
  event: repository_revision
  revision: df75066be4d331b8d432b76ee2189e300d8f0b7f
  version: fast-prompt-guard · tiny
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

# fast-prompt-guard · tiny

Проверка текста перед передачей агенту. Испытания преимущественно на английском. Дата ревизии относится к репозиторию. [Измерения и оговорки](../../articles/2026/guard-local.md) · [Источник](../../_sources/fast-guard.md) · [README](readme.md) · [Лицензия](LICENSE). Веса не скачивались.
