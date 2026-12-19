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

Генерация и обработка изображений с подключаемыми адаптерами LoRA. Издатель базовой модели — OpenMOSS. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

Название обозначает режим подключения адаптеров. Отдельный файл адаптера этим не подтверждён.

## История

- [2026-10-21](../../catalog/services/2026-W43.md) · [SpicyAPI](../../_sources/spicy.md) · Сервис добавил семейство с поддержкой длинных надписей и адаптеров.
- [2026-10-26](../../catalog/services/2026-W44.md) · [SpicyAPI](../../_sources/spicy.md) · Изменены цены на генерацию с адаптерами и без них.
