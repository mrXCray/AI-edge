---
kind: model
title: Gemini 3.8 Flash TTS
added: '2026-12-19'
id: api--gemini-3.8-flash-tts
name: Gemini 3.8 Flash TTS
author: Google
info_url: https://spicyapi.ai/changelog
research:
- articles/2026/gemini-voice.md
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Обработка или синтез речи и звука
modalities:
  input: []
  output:
  - audio
weights: []
history:
- date: '2026-09-29'
  event: provider_update
  provider: SpicyAPI
  version: 2026.09.29.1
  detail: Расширена линейка синтеза речи
- date: '2026-09-28'
  event: provider_update
  provider: Kie.ai
  detail: Выразительный синтез речи с настройкой тона, темпа и произношения, один или несколько голосов.
- date: '2026-09-23'
  event: related_publication
  note: articles/2026/gemini-voice.md
- date: '2026-12-22'
  event: provider_update
  provider: KovAPI
  detail: Доступно 30 голосов. Площадка указала $0,015 за запрос. Ограничение длины проверить отдельно.
sources:
- https://spicyapi.ai/changelog
- https://kie.ai/changelog
- https://docs.kie.ai/market/google/gemini-3-8-flash-tts
- https://kovapi.com/new.json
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

# Gemini 3.8 Flash TTS

Обработка или синтез речи и звука. Издатель базовой модели — Google. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-09-28](../../catalog/services/2026-W40.md) · [Kie.ai](../../_sources/kie-log.md) · Выразительный синтез речи с настройкой тона, темпа и произношения, один или несколько голосов. [Документация по анонсу](https://docs.kie.ai/market/google/gemini-3-8-flash-tts)
- [2026-09-29](../../catalog/services/2026-W40.md) · [SpicyAPI](../../_sources/spicy.md) · Расширена линейка синтеза речи.

## Упоминания и исследования

- 2026-09-23 · [Gemini 3.8 получила голоса на заказ и говорящее лицо, а чужой голос копирует только с записанного согласия](../../articles/2026/gemini-voice.md)

2026-12-22 · [KovAPI](../../catalog/services/2026-W52.md) · Доступно 30 голосов. Площадка указала $0,015 за запрос. Ограничение длины проверить отдельно.
