---
kind: model
title: Claude Opus 5.6
added: '2026-12-27'
id: api--claude-opus-5.6
name: Claude Opus 5.6
author: Anthropic
info_url: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
research:
- articles/2026/claude56.md
- articles/2026/hn-sentiment.md
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Диалог, обработка документов и вызов инструментов
modalities:
  input:
  - text
  - image
  output:
  - text
weights: []
history:
- date: '2026-12-21'
  event: provider_update
  provider: Anthropic
  detail: В анонсе указаны прежние ставки за токены. Число обращений к инструментам и расход токенов могут измениться. Сравнение на FrontierCode 2.0 Main относится к испытаниям разработчика.
- date: '2026-12-23'
  event: provider_update
  provider: SpicyAPI
  detail: Вход и выход за миллион токенов в долларах США. Opus 5.6 — 3,20 и 16, Sonnet 5.6 — 1,60 и 8, Gemini Helium — 1,12 и 5,60, Muse Glimmer 1.5 — 0,40 и 1,59, Mistral 5 Flash — 0,14 и 0,40, Nano — 0,07 и 0,20. Цены посредника на дату записи.
sources:
- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
- https://spicyapi.ai/changelog
tags:
- models
- api
status: catalog
role: provider_route
---

# Claude Opus 5.6

Диалог, обработка документов и вызов инструментов. [Первоисточник](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6).

2026-12-21 · [Anthropic](../../catalog/services/2026-W52.md) · В анонсе указаны прежние ставки за токены. Число обращений к инструментам и расход токенов могут измениться. Сравнение на FrontierCode 2.0 Main относится к испытаниям разработчика.

2026-12-23 · [SpicyAPI](../../catalog/services/2026-W52.md) · Вход и выход за миллион токенов в долларах США. Opus 5.6 — 3,20 и 16, Sonnet 5.6 — 1,60 и 8, Gemini Helium — 1,12 и 5,60, Muse Glimmer 1.5 — 0,40 и 1,59, Mistral 5 Flash — 0,14 и 0,40, Nano — 0,07 и 0,20. Цены посредника на дату записи.

[Claude Sonnet 5.6 чаще обращается к инструментам, меняя стоимость работы в Claude Code](../../articles/2026/claude56.md) · 2026-12-21

[На Hacker News ругают лаборатории и хвалят модели, а к декабрю отношение к Anthropic и OpenAI сравнялось](../../articles/2026/hn-sentiment.md) · 2026-12-23
