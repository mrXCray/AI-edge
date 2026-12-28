---
kind: model
title: Kling 4.5 Preview
added: '2026-12-19'
id: api--kling-4.5-preview
name: Kling 4.5 Preview
author: Kuaishou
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
- date: '2026-12-15'
  event: provider_update
  provider: SpicyAPI
  version: 2026.12.15.3
  detail: Расширили выбор видеомоделей и работы с референсами
- date: '2026-12-16'
  event: provider_update
  provider: SpicyAPI
  version: 2026.12.16.1
  detail: Добавили черновой рендер и расширили каталог генераторов
- date: '2026-12-17'
  event: provider_update
  provider: KovAPI
  version: null
  detail: Позиция в календаре запусков платформы
- date: '2026-12-16'
  event: provider_update
  provider: Kie.ai
  detail: 'Предварительная версия: видео от 3 до 45 секунд со звуком, 480p или 1080p.'
- date: '2026-12-23'
  event: provider_update
  provider: Kie.ai
  detail: В обработку передают идентификатор черновика. Результат 1080p наследует параметры запроса. Дата из предыдущей проверки журнала, способ передачи сверен со схемой.
sources:
- https://spicyapi.ai/changelog
- https://kovapi.com/new
- https://kie.ai/changelog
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

# Kling 4.5 Preview

Создание и обработка видео. Издатель базовой модели — Kuaishou. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-12-15](../../catalog/services/2026-W51.md) · [SpicyAPI](../../_sources/spicy.md) · Расширили выбор видеомоделей и работы с референсами.
- [2026-12-16](../../catalog/services/2026-W51.md) · [SpicyAPI](../../_sources/spicy.md) · Добавили черновой рендер и расширили каталог генераторов.
- [2026-12-16](../../catalog/services/2026-W51.md) · [Kie.ai](../../_sources/kie-log.md) · Предварительная версия: видео от 3 до 45 секунд со звуком, 480p или 1080p.
- [2026-12-17](../../catalog/services/2026-W51.md) · [KovAPI](../../_sources/kov.md) · Позиция в календаре запусков платформы.

2026-12-23 · [Kie.ai](../../catalog/services/2026-W52.md) · В обработку передают идентификатор черновика. Результат 1080p наследует параметры запроса. Дата из предыдущей проверки журнала, способ передачи сверен со схемой.
