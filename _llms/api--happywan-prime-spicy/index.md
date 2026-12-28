---
kind: model
title: HappyWan Prime Spicy
added: '2026-12-27'
id: api--happywan-prime-spicy
name: HappyWan Prime Spicy
author: SpicyAPI
info_url: https://spicyapi.ai/changelog
research:
- articles/2026/spicy52.md
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Синтез видео со звуком
modalities:
  input:
  - text
  - image
  - video
  output:
  - video
  - audio
weights: []
history:
- date: '2026-12-21'
  event: provider_update
  provider: SpicyAPI
  detail: Заявлены пять способов работы с видео, 4K, HDR и HEVC 10 бит. Метка NSFW относится к заявлению посредника. Примеры и веса не проверялись.
- date: '2026-12-23'
  event: provider_update
  provider: SpicyAPI
  detail: В обоих вариантах разрешена длительность от 2 до 45 целых секунд. При посекундной оплате ограничьте доступную длительность на стороне клиента.
- date: '2026-12-23'
  event: provider_update
  provider: SpicyAPI
  detail: У пяти маршрутов убрали seed, у режима с референсом также instructions. Проверьте сериализацию старых заданий. Воспроизведение результата по фиксированному начальному значению больше нельзя обещать.
sources:
- https://spicyapi.ai/changelog
tags:
- models
- api
- media
- nsfw
status: catalog
role: provider_route
---

# HappyWan Prime Spicy

Синтез видео со звуком. [Первоисточник](https://spicyapi.ai/changelog).

2026-12-21 · [SpicyAPI](../../catalog/services/2026-W52.md) · Заявлены пять способов работы с видео, 4K, HDR и HEVC 10 бит. Метка NSFW относится к заявлению посредника. Примеры и веса не проверялись.

2026-12-23 · [SpicyAPI](../../catalog/services/2026-W52.md) · В обоих вариантах разрешена длительность от 2 до 45 целых секунд. При посекундной оплате ограничьте доступную длительность на стороне клиента.

2026-12-23 · [SpicyAPI](../../catalog/services/2026-W52.md) · У пяти маршрутов убрали seed, у режима с референсом также instructions. Проверьте сериализацию старых заданий. Воспроизведение результата по фиксированному начальному значению больше нельзя обещать.

[SpicyAPI изменила длительность роликов HappyWan и убрала два поля запроса](../../articles/2026/spicy52.md) · 2026-12-23
