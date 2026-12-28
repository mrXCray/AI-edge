---
kind: model
title: Gemini Helium
added: '2026-12-26'
id: api--gemini-helium
name: Gemini Helium
author: Google
info_url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
research:
- articles/2026/helium.md
repositories: []
parameters:
  total_b: null
  active_b: null
  context_tokens: 1000000
purpose: Быстрая модель для массовых задач и роли помощника
modalities:
  input:
  - text
  - image
  - audio
  - video
  - pdf
  output:
  - text
weights: []
history:
- date: '2026-12-18'
  event: release
- date: '2026-12-18'
  event: related_publication
  note: articles/2026/helium.md
- date: '2026-12-23'
  event: provider_update
  provider: SpicyAPI
  detail: Вход и выход за миллион токенов в долларах США. Opus 5.6 — 3,20 и 16, Sonnet 5.6 — 1,60 и 8, Gemini Helium — 1,12 и 5,60, Muse Glimmer 1.5 — 0,40 и 1,59, Mistral 5 Flash — 0,14 и 0,40, Nano — 0,07 и 0,20. Цены посредника на дату записи.
sources:
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
- https://spicyapi.ai/changelog
tags:
- models
- api
- agents
status: documented
license: null
checked: '2026-12-26'
---

# Gemini Helium

Быстрая модель для массовых задач и роли помощника. Контекст — миллион токенов.

[Указатель 2026-W51](../../catalog/models/2026-W51.md) · [К выпуску](../../weeks/2026-W51.md)

[Сведения об объекте](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [Google выпустила Gemini Helium](../../_documents/originals/helium/helium.ru.md)

Подтверждённого списка доступных весов в карточке пока нет.

## Упоминания и исследования

- 2026-12-18 · [Gemini Helium обходит Hydrogen и тратит меньше токенов, а максимальное усилие стоит в семь раз дороже среднего](../../articles/2026/helium.md)

2026-12-23 · [SpicyAPI](../../catalog/services/2026-W52.md) · Вход и выход за миллион токенов в долларах США. Opus 5.6 — 3,20 и 16, Sonnet 5.6 — 1,60 и 8, Gemini Helium — 1,12 и 5,60, Muse Glimmer 1.5 — 0,40 и 1,59, Mistral 5 Flash — 0,14 и 0,40, Nano — 0,07 и 0,20. Цены посредника на дату записи.
