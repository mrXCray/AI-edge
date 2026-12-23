---
kind: model
title: Suno API на Kie.ai
added: '2026-12-23'
id: api--kie-suno-api
name: Suno API на Kie.ai
author: Kie.ai
info_url: https://kie.ai/changelog
research: []
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Создание музыки и речи
modalities:
  input:
  - audio
  - text
  output:
  - audio
weights: []
history:
- date: '2026-10-15'
  event: provider_update
  provider: Kie.ai
  detail: 'Преобразование в WAV стало доступно для отдельных дорожек, полученных разделением песни.'
- date: '2026-10-17'
  event: provider_update
  provider: Kie.ai
  detail: 'Кавер на уже созданную песню по её идентификатору, без повторной загрузки файла.'
- date: '2026-11-11'
  event: provider_update
  provider: Kie.ai
  detail: 'Синтез речи Suno Speech с фоновой музыкой по желанию, сценарий до 5000 знаков.'
- date: '2026-12-14'
  event: provider_update
  provider: Kie.ai
  detail: 'Режим Max для V6, V6 Mini и V6 Wild: больше вычислений на песню ради ровного вокала и стиля.'
sources:
- https://kie.ai/changelog
- https://docs.kie.ai/suno-api/convert-to-wav
- https://docs.kie.ai/suno-api/upload-and-cover-audio
- https://docs.kie.ai/suno-api/generate-speech
- https://docs.kie.ai/suno-api/generate-music
tags:
- models
- catalog
- api
- media
role: hosted_route
author_role: provider
providers:
- Kie.ai
---

# Suno API на Kie.ai

Создание музыки и речи. Сервис самой платформы Kie.ai. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

[Реестр недели](../../catalog/models/2026-W42.md)

## История

- [2026-10-15](../../catalog/services/2026-W42.md) · [Kie.ai](../../_sources/kie-log.md) · Преобразование в WAV стало доступно для отдельных дорожек, полученных разделением песни. [Документация по анонсу](https://docs.kie.ai/suno-api/convert-to-wav)
- [2026-10-17](../../catalog/services/2026-W42.md) · [Kie.ai](../../_sources/kie-log.md) · Кавер на уже созданную песню по её идентификатору, без повторной загрузки файла. [Документация по анонсу](https://docs.kie.ai/suno-api/upload-and-cover-audio)
- [2026-11-11](../../catalog/services/2026-W46.md) · [Kie.ai](../../_sources/kie-log.md) · Синтез речи Suno Speech с фоновой музыкой по желанию, сценарий до 5000 знаков. [Документация по анонсу](https://docs.kie.ai/suno-api/generate-speech)
- [2026-12-14](../../catalog/services/2026-W51.md) · [Kie.ai](../../_sources/kie-log.md) · Режим Max для V6, V6 Mini и V6 Wild: больше вычислений на песню ради ровного вокала и стиля. [Документация по анонсу](https://docs.kie.ai/suno-api/generate-music)
