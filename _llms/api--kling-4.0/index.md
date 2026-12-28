---
kind: model
title: Kling 4.0
added: '2026-12-19'
id: api--kling-4.0
name: Kling 4.0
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
- date: '2026-10-16'
  event: provider_update
  provider: SpicyAPI
  version: 2026.10.16.1
  detail: Добавлены генераторы видео и изображений
- date: '2026-10-22'
  event: provider_update
  provider: SpicyAPI
  version: 2026.10.22.1
  detail: Новые режимы правки и продолжения видео, снижение цены за секунду
- date: '2026-10-22'
  event: provider_update
  provider: Kie.ai
  detail: Видео до 30 секунд с опорными материалами.
- date: '2026-10-26'
  event: provider_update
  provider: KovAPI
  version: null
  detail: Позиция в календаре запусков платформы
- date: '2026-11-20'
  event: provider_update
  provider: Kie.ai
  detail: В дополнение к октябрьскому запуску появились 4K и HDR.
- date: '2026-11-30'
  event: provider_update
  provider: KovAPI
  version: null
  detail: Позиция в календаре запусков платформы
- date: '2026-12-22'
  event: provider_update
  provider: SpicyAPI
  detail: Для генерации из текста или картинки, продления и обычного референса секунда 720p подешевела с $0,1884 до $0,157, 1080p с $0,282 до $0,235. Для видеореференса и редактирования ставки теперь $0,094 и $0,141, учитывается и длительность входа.
sources:
- https://spicyapi.ai/changelog
- https://kovapi.com/new
- https://kie.ai/changelog
- https://docs.kie.ai/market/kling/v4-reference-to-video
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

# Kling 4.0

Создание и обработка видео.

[Указатель 2026-W42](../../catalog/models/2026-W42.md) · [К выпуску](../../weeks/2026-W42.md)

Дата в истории относится к обслуживающей платформе.

[Сведения об объекте](https://spicyapi.ai/changelog)

Подтверждённого списка доступных весов в карточке пока нет.

## Упоминания и исследования

- 2026-11-19 · [Что квартальный отчёт Kuaishou говорит о внедрении видеогенерации](../../articles/2026/kuaishou.md)

## У провайдеров

- [2026-10-16](../../catalog/services/2026-W42.md) · SpicyAPI · Добавлены генераторы видео и изображений
- [2026-10-22](../../catalog/services/2026-W43.md) · SpicyAPI · Новые режимы правки и продолжения видео, снижение цены за секунду
- [2026-10-26](../../catalog/services/2026-W44.md) · KovAPI · Позиция в календаре запусков платформы
- [2026-11-30](../../catalog/services/2026-W49.md) · KovAPI · Позиция в календаре запусков платформы

- [2026-10-22](../../catalog/services/2026-W43.md) · [Kie.ai](../../_sources/kie-log.md) · Видео до 30 секунд с опорными материалами. [Документация по анонсу](https://docs.kie.ai/market/kling/v4-reference-to-video)

- [2026-11-20](../../catalog/services/2026-W47.md) · [Kie.ai](../../_sources/kie-log.md) · В дополнение к октябрьскому запуску появились 4K и HDR. [Документация по анонсу](https://docs.kie.ai/market/kling/v4-reference-to-video)

2026-12-22 · [SpicyAPI](../../catalog/services/2026-W52.md) · Для генерации из текста или картинки, продления и обычного референса секунда 720p подешевела с $0,1884 до $0,157, 1080p с $0,282 до $0,235. Для видеореференса и редактирования ставки теперь $0,094 и $0,141, учитывается и длительность входа.
