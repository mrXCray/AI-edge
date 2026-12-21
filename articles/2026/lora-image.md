---
kind: article
title: Четыре режима генерации и правки через один API
added: '2026-12-19'
date: '2026-09-21'
date_kind: запись сервиса
sources:
- https://spicyapi.ai/changelog
languages:
- en
tags:
- api
- lora
- media
models:
- api--qwen-image-2.1
- api--qwen-image-2.1-lora
related:
- articles/2026/adapters.md
- articles/2026/moss-api.md
- articles/2026/sdk.md
- articles/2026/h3.md
text_type: original_analysis_ru
---

# Четыре режима генерации и правки через один API

2026-09-21 · запись сервиса · [2026-W39](../../weeks/2026-W39.md) · [Генеративные сервисы и LoRA](../../topics/03.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [История изменений каталога, API и тарифов](../../_documents/originals/spicy/spicy.5c8fbd44e53f.original.md) · снимок ленты или каталога
<!-- /read -->

Для [Qwen Image 2.1](../../_llms/api--qwen-image-2.1/index.md) сервис открыл генерацию и редактирование с опорным изображением. Параллельно появился вариант [Qwen Image 2.1 LoRA](../../_llms/api--qwen-image-2.1-lora/index.md) для собственных адаптеров. Это четыре сочетания двух операций и двух способов запуска.

При переносе рабочего процесса с локальной станции сохраняйте отдельно имя базового чекпойнта, идентификатор и силу адаптера, разрешение и входные изображения. Для проверки совместимости повторите один запрос с фиксированными параметрами, меняя только адаптер. Успех HTTP-запроса ещё не подтверждает, что стиль применился.

## Связанные материалы

- [Как учитывать поддержку LoRA в 18 семействах](adapters.md)
- [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](moss-api.md)
- [Как отслеживать долгие генерации через SpicyAPI](sdk.md)
- [Разделение видеоадаптеров и адаптеров изображений](h3.md)

## Источники

- [SpicyAPI](../../_sources/spicy.md) · [Журнал изменений](https://spicyapi.ai/changelog)

<!-- local-sources -->
## Локальные копии источников

- [История изменений каталога, API и тарифов](../../_documents/originals/spicy/spicy.original.md) · Снимок страницы · [spicyapi.ai](../../_sources/spicyapi.ai.md)
<!-- /local-sources -->
