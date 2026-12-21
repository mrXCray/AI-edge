---
kind: article
title: Маршрут MOSS-Image с адаптерами и пересмотр тарифа
added: '2026-12-19'
date: '2026-10-21'
date_kind: подключение к сервису
sources:
- https://spicyapi.ai/changelog
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
languages:
- en
tags:
- api
- lora
- media
- nsfw
- economics
models:
- api--moss-image
- api--moss-image-lora
related:
- articles/2026/moss.md
- articles/2026/moss-test.md
- articles/2026/adapters.md
- articles/2026/lora-image.md
- articles/2026/kuaishou.md
text_type: original_analysis_ru
---

# Маршрут MOSS-Image с адаптерами и пересмотр тарифа

2026-10-21 · подключение к сервису · [2026-W43](../../weeks/2026-W43.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Читать полностью**
>
> - [MOSS-Image](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · перевод с английского · 12 мин · [оригинал](../../_llms/openmoss-team--moss-image-base/readme.md)
> - [История изменений каталога, API и тарифов](../../_documents/originals/spicy/spicy.5c8fbd44e53f.original.md) · снимок ленты или каталога
<!-- /read -->

После публикации весов у SpicyAPI появились [MOSS-Image](../../_llms/api--moss-image/index.md) и [MOSS-Image LoRA](../../_llms/api--moss-image-lora/index.md). Во втором случае разрешено подключить до трёх адаптеров. Сервис описывает этот режим как доступный без дополнительной фильтрации. В журнале от 26 октября указано снижение цен на оба варианта.

При сравнении с локальным запуском зафиксируйте размер изображения и долю повторных генераций из-за ошибок в тексте. Название маршрута не позволяет надёжно определить точную ревизию весов. Эту зависимость стоит зафиксировать у поставщика, прежде чем обещать воспроизводимость макета.

## Связанные материалы

- [MOSS-Image и воспроизведение длинных надписей](moss.md)
- [Как проверить генератор на длинном тексте и вёрстке](moss-test.md)
- [Как учитывать поддержку LoRA в 18 семействах](adapters.md)
- [Четыре режима генерации и правки через один API](lora-image.md)
- [Что квартальный отчёт Kuaishou говорит о внедрении видеогенерации](kuaishou.md)

## Источники

- [SpicyAPI](../../_sources/spicy.md) · [Журнал изменений](https://spicyapi.ai/changelog)
- [OpenMOSS · GitHub](../../_sources/mossrepo.md) · [Релизы, контрольные точки и тесты генератора](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md)

<!-- local-sources -->
## Локальные копии источников

- [История изменений каталога, API и тарифов](../../_documents/originals/spicy/spicy.original.md) · Снимок страницы · [spicyapi.ai](../../_sources/spicyapi.ai.md)
- [Релизы, контрольные точки и тесты генератора](../../_llms/openmoss-team--moss-image-base/readme.md) · [Перевод](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
