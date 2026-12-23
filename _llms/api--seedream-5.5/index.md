---
kind: model
title: Seedream 5.5
added: '2026-12-19'
id: api--seedream-5.5
name: Seedream 5.5
author: ByteDance
info_url: https://spicyapi.ai/changelog
research: []
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Генерация и обработка изображений
modalities:
  input: []
  output:
  - image
weights: []
history:
- date: '2026-11-06'
  event: provider_update
  provider: SpicyAPI
  version: 2026.11.06
  detail: Выход генератора с прозрачным PNG и слоями
- date: '2026-11-07'
  event: provider_update
  provider: SpicyAPI
  version: 2026.11.07.1
  detail: Сервис сообщил о снятии фильтра контента
- date: '2026-11-10'
  event: provider_update
  provider: SpicyAPI
  version: 2026.11.10
  detail: Уточнены характеристики выходных изображений
- date: '2026-11-12'
  event: provider_update
  provider: KovAPI
  version: null
  detail: Позиция в календаре запусков платформы
- date: '2026-11-26'
  event: provider_update
  provider: Kie.ai
  detail: Добавился вариант разрешения 3K.
- date: '2026-12-03'
  event: provider_update
  provider: SpicyAPI
  version: 2026.12.03
  detail: Новый размер результата 3K
- date: '2026-11-10'
  event: provider_update
  provider: Kie.ai
  detail: 'Многошаговая правка, прозрачный фон и разделение на слои. При запуске до 2K.'
sources:
- https://spicyapi.ai/changelog
- https://kovapi.com/new
- https://kie.ai/changelog
- https://docs.kie.ai/market/seedream/5-5-text-to-image
tags:
- models
- catalog
- api
- media
- nsfw
role: hosted_route
author_role: base_publisher
providers:
- SpicyAPI
- KovAPI
---

# Seedream 5.5

Генерация и обработка изображений. Издатель базовой модели — ByteDance. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-11-06](../../catalog/services/2026-W45.md) · [SpicyAPI](../../_sources/spicy.md) · Выход генератора с прозрачным PNG и слоями.
- [2026-11-07](../../catalog/services/2026-W45.md) · [SpicyAPI](../../_sources/spicy.md) · Сервис сообщил о снятии фильтра контента.
- [2026-11-10](../../catalog/services/2026-W46.md) · [SpicyAPI](../../_sources/spicy.md) · Уточнены характеристики выходных изображений.
- [2026-11-10](../../catalog/services/2026-W46.md) · [Kie.ai](../../_sources/kie-log.md) · Многошаговая правка, прозрачный фон и разделение на слои. При запуске до 2K. [Документация по анонсу](https://docs.kie.ai/market/seedream/5-5-text-to-image)
- [2026-11-12](../../catalog/services/2026-W46.md) · [KovAPI](../../_sources/kov.md) · Позиция в календаре запусков платформы.
- [2026-12-03](../../catalog/services/2026-W49.md) · [SpicyAPI](../../_sources/spicy.md) · Новый размер результата 3K.

- [2026-11-26](../../catalog/services/2026-W48.md) · [Kie.ai](../../_sources/kie-log.md) · Добавился вариант разрешения 3K. [Документация по анонсу](https://docs.kie.ai/market/seedream/5-5-text-to-image)
