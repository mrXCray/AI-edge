---
kind: model
title: Nemotron 3.5 Transcribe
added: '2026-12-19'
id: api--nemotron-3.5-transcribe
name: Nemotron 3.5 Transcribe
author: NVIDIA
info_url: https://spicyapi.ai/changelog
research: []
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Обработка или синтез речи и звука
modalities:
  input:
  - audio
  output:
  - text
weights: []
history:
- date: '2026-11-05'
  event: provider_update
  provider: Kie.ai
  detail: Распознавание речи на 40 языках, временная разметка и разделение по говорящим.
- date: '2026-11-13'
  event: provider_update
  provider: SpicyAPI
  version: 2026.11.13
  detail: Пополнение распознавания речи и визуальных моделей
sources:
- https://spicyapi.ai/changelog
- https://kie.ai/changelog
- https://docs.kie.ai/market/nvidia/nemotron-3-5-transcribe
tags:
- models
- catalog
- api
- media
role: hosted_route
author_role: base_publisher
providers:
- SpicyAPI
---

# Nemotron 3.5 Transcribe

Обработка или синтез речи и звука. Издатель базовой модели — NVIDIA. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-11-13](../../catalog/services/2026-W46.md) · [SpicyAPI](../../_sources/spicy.md) · Пополнение распознавания речи и визуальных моделей.

- [2026-11-05](../../catalog/services/2026-W45.md) · [Kie.ai](../../_sources/kie-log.md) · Распознавание речи на 40 языках, временная разметка и разделение по говорящим. [Документация по анонсу](https://docs.kie.ai/market/nvidia/nemotron-3-5-transcribe)
