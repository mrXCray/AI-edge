---
kind: model
title: HappyWan Prime
added: '2026-12-19'
id: api--happywan-prime
name: HappyWan Prime
author: Alibaba
info_url: https://spicyapi.ai/changelog
research: []
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Создание и обработка видео
modalities:
  input: []
  output:
  - video
weights: []
history:
- date: '2026-12-08'
  event: provider_update
  provider: SpicyAPI
  version: 2026.12.08
  detail: Добавлены видеомодели нескольких поставщиков
- date: '2026-12-07'
  event: provider_update
  provider: Kie.ai
  detail: 'Видео со звуком от 2 до 45 секунд, до 1080p. Генерация, образцы, правка и продолжение в одном запросе.'
- date: '2026-12-17'
  event: provider_update
  provider: Kie.ai
  detail: 'Добавлены 4K до 4096 × 2160 и HDR.'
sources:
- https://spicyapi.ai/changelog
- https://kie.ai/changelog
- https://docs.kie.ai/market/happywan/video
- https://docs.kie.ai/market/happywan/video-prime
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

# HappyWan Prime

Создание и обработка видео. Издатель базовой модели — Alibaba. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-12-07](../../catalog/services/2026-W50.md) · [Kie.ai](../../_sources/kie-log.md) · Видео со звуком от 2 до 45 секунд, до 1080p. Генерация, образцы, правка и продолжение в одном запросе. [Документация по анонсу](https://docs.kie.ai/market/happywan/video)
- [2026-12-08](../../catalog/services/2026-W50.md) · [SpicyAPI](../../_sources/spicy.md) · Добавлены видеомодели нескольких поставщиков.
- [2026-12-17](../../catalog/services/2026-W51.md) · [Kie.ai](../../_sources/kie-log.md) · Добавлены 4K до 4096 × 2160 и HDR. [Документация по анонсу](https://docs.kie.ai/market/happywan/video-prime)
