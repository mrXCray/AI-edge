---
kind: model
title: KIE NSFW Moderation
added: '2026-12-20'
id: api--kie-nsfw-moderation
name: KIE NSFW Moderation
author: Kie.ai
info_url: https://kie.ai/changelog
research: []
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Модерация текста и изображений
modalities:
  input:
  - image
  - text
  output:
  - labels
weights: []
history:
- date: '2026-11-23'
  event: provider_update
  provider: Kie.ai
  detail: Классификация текста и изображений в одном запросе для модерации.
sources:
- https://kie.ai/changelog
- https://docs.kie.ai/market/kie/nsfw-moderation
tags:
- api
- models
- nsfw
---

# KIE NSFW Moderation

Модерация текста и изображений. Параметры, доступность весов и принадлежность конкретной версии сервиса требуют независимой проверки.

[Реестр недели](../../catalog/models/2026-W48.md)

- [2026-11-23](../../catalog/services/2026-W48.md) · [Kie.ai](../../_sources/kie-log.md) · Классификация текста и изображений в одном запросе для модерации. [Документация по анонсу](https://docs.kie.ai/market/kie/nsfw-moderation)

[Что именно проверяет API модерации Kie.ai](../../articles/2026/kie-moderation.md)
