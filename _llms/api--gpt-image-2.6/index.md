---
kind: model
title: GPT Image 2.6
added: '2026-12-19'
id: api--gpt-image-2.6
name: GPT Image 2.6
author: OpenAI
info_url: https://spicyapi.ai/changelog
research:
- articles/2026/images26.md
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
- date: '2026-11-05'
  event: provider_update
  provider: SpicyAPI
  version: 2026.11.05
  detail: Добавили генерацию GIF и новые варианты изображений и видео
- date: '2026-11-07'
  event: provider_update
  provider: SpicyAPI
  version: 2026.11.07.2
  detail: Цена изображения стала зависеть от числа токенов
- date: '2026-11-05'
  event: provider_update
  provider: Kie.ai
  detail: 'Варианты Flare и Sunburst до 4K, вывод GIF и прозрачный фон. Отдельный вариант Economy только в 1K.'
- date: '2026-11-04'
  event: related_publication
  note: articles/2026/images26.md
sources:
- https://spicyapi.ai/changelog
- https://kie.ai/changelog
- https://docs.kie.ai/market/gpt/gpt-image-2-6-flare-text-to-image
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

# GPT Image 2.6

Генерация и обработка изображений. Издатель базовой модели — OpenAI. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-11-05](../../catalog/services/2026-W45.md) · [SpicyAPI](../../_sources/spicy.md) · Добавили генерацию GIF и новые варианты изображений и видео.
- [2026-11-05](../../catalog/services/2026-W45.md) · [Kie.ai](../../_sources/kie-log.md) · Варианты Flare и Sunburst до 4K, вывод GIF и прозрачный фон. Отдельный вариант Economy только в 1K. [Документация по анонсу](https://docs.kie.ai/market/gpt/gpt-image-2-6-flare-text-to-image)
- [2026-11-07](../../catalog/services/2026-W45.md) · [SpicyAPI](../../_sources/spicy.md) · Цена изображения стала зависеть от числа токенов.

## Упоминания и исследования

- 2026-11-04 · [Images 2.6 рисует быстрее и собирает GIF, а сложность сцены и качество теперь настраивают отдельно](../../articles/2026/images26.md)
