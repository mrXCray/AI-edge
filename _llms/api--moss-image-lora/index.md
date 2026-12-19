---
kind: model
title: MOSS-Image LoRA
added: '2026-12-19'
id: api--moss-image-lora
name: MOSS-Image LoRA
author: OpenMOSS
info_url: https://spicyapi.ai/changelog
research: []
repositories: []
parameters:
  total_b: null
  active_b: null
  backbone_b: 5
purpose: Генерация и обработка изображений с подключаемыми адаптерами LoRA
modalities:
  input:
  - text
  output:
  - image
weights: []
history:
- date: '2026-10-21'
  event: provider_update
  provider: SpicyAPI
  version: 2026.10.21
  detail: Сервис добавил семейство с поддержкой длинных надписей и адаптеров
- date: '2026-10-26'
  event: provider_update
  provider: SpicyAPI
  version: 2026.10.26
  detail: Изменены цены на генерацию с адаптерами и без них
sources:
- https://spicyapi.ai/changelog
tags:
- models
- catalog
- api
- media
- lora
- nsfw
role: hosted_route
author_role: base_publisher
providers:
- SpicyAPI
---

# MOSS-Image LoRA

Генерация и обработка изображений с подключаемыми адаптерами LoRA.

[Указатель 2026-W43](../../catalog/models/2026-W43.md) · [К выпуску](../../weeks/2026-W43.md)

Запись относится к маршруту сервиса. Поддержка адаптеров не подтверждает наличие самостоятельного файла LoRA.

Параметры · основная сеть — 5 млрд.

[Сведения об объекте](https://spicyapi.ai/changelog)

Подтверждённого списка доступных весов в карточке пока нет.

## Упоминания и исследования

- 2026-10-21 · [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](../../articles/2026/moss-api.md)

## У провайдеров

- [2026-10-21](../../catalog/services/2026-W43.md) · SpicyAPI · Сервис добавил семейство с поддержкой длинных надписей и адаптеров
- [2026-10-26](../../catalog/services/2026-W44.md) · SpicyAPI · Изменены цены на генерацию с адаптерами и без них

[Датированные записи поставщика](../../_sources/spicy.md)
