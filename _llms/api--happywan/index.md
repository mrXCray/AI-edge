---
kind: model
title: HappyWan
added: '2026-12-19'
id: api--happywan
name: HappyWan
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
  detail: Появились видеосцены со звуком длительностью до 45 секунд
- date: '2026-12-08'
  event: provider_update
  provider: KovAPI
  version: null
  detail: Позиция в календаре запусков платформы
- date: '2026-12-07'
  event: provider_update
  provider: Kie.ai
  detail: 'Видео со звуком от 2 до 45 секунд, до 1080p. Генерация, образцы, правка и продолжение в одном запросе.'
sources:
- https://spicyapi.ai/changelog
- https://kovapi.com/new
- https://kie.ai/changelog
- https://docs.kie.ai/market/happywan/video
tags:
- models
- catalog
- api
- media
role: hosted_route
author_role: base_publisher
providers:
- SpicyAPI
- KovAPI
---

# HappyWan

Создание и обработка видео. Издатель базовой модели — Alibaba. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-12-07](../../catalog/services/2026-W50.md) · [Kie.ai](../../_sources/kie-log.md) · Видео со звуком от 2 до 45 секунд, до 1080p. Генерация, образцы, правка и продолжение в одном запросе. [Документация по анонсу](https://docs.kie.ai/market/happywan/video)
- [2026-12-08](../../catalog/services/2026-W50.md) · [SpicyAPI](../../_sources/spicy.md) · Появились видеосцены со звуком длительностью до 45 секунд.
- [2026-12-08](../../catalog/services/2026-W50.md) · [KovAPI](../../_sources/kov.md) · Позиция в календаре запусков платформы.
