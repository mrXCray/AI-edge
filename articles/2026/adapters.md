---
kind: article
title: Как учитывать поддержку LoRA в 18 семействах
added: '2026-12-19'
date: '2026-10-10'
date_kind: запись сервиса
sources:
- https://spicyapi.ai/changelog
languages:
- en
tags:
- lora
- api
- media
- nsfw
models:
- api--flux.2-dev-lora
- api--flux.1-fill-dev-lora
- api--ltx-2.3-lora
related:
- articles/2026/h3.md
- articles/2026/civitai.md
- articles/2026/moss-api.md
- articles/2026/lora-image.md
- articles/2026/sagemaker.md
text_type: original_analysis_ru
---

# Как учитывать поддержку LoRA в 18 семействах

2026-10-10 · запись сервиса · [2026-W41](../../weeks/2026-W41.md) · [Генеративные сервисы и LoRA](../../topics/03.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [История изменений каталога, API и тарифов](../../_documents/originals/spicy/spicy.5c8fbd44e53f.original.md) · снимок ленты или каталога
<!-- /read -->

SpicyAPI добавил 33 способа вызова для 18 семейств. Например, [FLUX.2 Dev LoRA](../../_llms/api--flux.2-dev-lora/index.md) принимает задания на генерацию и редактирование, [FLUX.1 Fill Dev LoRA](../../_llms/api--flux.1-fill-dev-lora/index.md) ориентирован на работу с маской, а [LTX-2.3 LoRA](../../_llms/api--ltx-2.3-lora/index.md) даёт видео со звуком. В записи сервиса указано отсутствие дополнительного фильтра платформы.

Это поддержка подключения весов пользователя. Для отдельного опубликованного адаптера нужны его автор, версия и совместимая база. У провайдера лимит числа подключаемых адаптеров зависит от маршрута. Список всех 18 семейств приведён в журнале недели. Для закрытых проектов отдельно проверяйте, куда отправляются файлы и кто может использовать ссылку на них.

## Связанные материалы

- [Как идентифицировать портретный адаптер BEAUTY NSWF](lora-krea.md)
- [Разделение видеоадаптеров и адаптеров изображений](h3.md)
- [Версия LoRA для SD 1.5 в каталоге Civitai](civitai.md)
- [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](moss-api.md)
- [Четыре режима генерации и правки через один API](lora-image.md)
- [Как подбирать конфигурацию инференса для нескольких LoRA](sagemaker.md)

## Источники

- [SpicyAPI](../../_sources/spicy.md) · [Журнал изменений](https://spicyapi.ai/changelog)

<!-- local-sources -->
## Локальные копии источников

- [История изменений каталога, API и тарифов](../../_documents/originals/spicy/spicy.original.md) · Снимок страницы · [spicyapi.ai](../../_sources/spicyapi.ai.md)
<!-- /local-sources -->
