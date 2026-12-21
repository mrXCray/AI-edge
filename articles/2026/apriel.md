---
kind: article
title: Как ServiceNow распределила бюджет дообучения корпоративного агента
added: '2026-12-19'
date: '2026-12-15'
date_kind: дата работы
sources:
- https://huggingface.co/papers/2612.25636
- https://arxiv.org/abs/2612.25636
- https://huggingface.co/collections/ServiceNow-AI/apriel-agent-preview
languages:
- en
tags:
- training
- models
- agents
- research
- evaluation
models:
- servicenow-ai--apriel-agent-26b-a4b-preview
related:
- articles/2026/jina.md
- articles/2026/federated.md
text_type: original_analysis_ru
---

# Как ServiceNow распределила бюджет дообучения корпоративного агента

2026-12-15 · дата работы · [2026-W51](../../weeks/2026-W51.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Apriel Agent Preview: эффективное дообучение корпоративных агентов](../../_documents/originals/apaper/apaper.ru.md) · перевод с английского · 83 мин · [оригинал, PDF](../../_documents/originals/apaper/apaper.original.pdf) · [Markdown](../../_documents/originals/apaper/apaper.text.md)
> - [Коллекция весов и демонстрация агента](../../_documents/originals/apriel/apriel.original.md) · снимок ленты или каталога
<!-- /read -->

ServiceNow описала [Apriel Agent Preview](../../_llms/servicenow-ai--apriel-agent-26b-a4b-preview/index.md). Для дообучения команда генерировала проверяемые задания по выявленным пробелам, управляла сложностью и переносила более узкие задачи на поздние этапы. Затем использовала дистилляцию и объединение специализированных вариантов. Указанный бюджет дообучения — около 12 500 GPU-часов.

В публичном строгом режиме AutomationBench команда сообщает 38,83% успешных заданий. Для корпоративного внедрения важна структура остальных исходов. Разделите неверное действие, отказ от действия и выполнение с нарушением регламента. Прогон на реальных ролях и ограничениях доступа позволяет проверить, какие ошибки устраняются изменением интерфейса инструмента.

## Связанные материалы

- [Jina оценивает варианты решения до генерации ответа](jina.md)
- [Федеративное обучение с проверяемой обработкой на сервере](federated.md)

## Источники

- [ServiceNow AI · Hugging Face Papers](../../_sources/hfass.md) · [Как дообучали агента для корпоративных задач](https://huggingface.co/papers/2612.25636)
- [ServiceNow AI · arXiv](../../_sources/apaper.md) · [Корпоративный агент и выбор учебных задач](https://arxiv.org/abs/2612.25636)
- [ServiceNow AI · Hugging Face](../../_sources/apriel.md) · [Коллекция весов и демонстрация агента](https://huggingface.co/collections/ServiceNow-AI/apriel-agent-preview)

<!-- local-sources -->
## Локальные копии источников

- [Как дообучали агента для корпоративных задач](../../_documents/originals/apaper/apaper.original.pdf) · [Перевод](../../_documents/originals/apaper/apaper.ru.md) · [Markdown](../../_documents/originals/apaper/apaper.text.md) · PDF · [huggingface.co](../../_sources/huggingface.co.md)
- [Корпоративный агент и выбор учебных задач](../../_documents/originals/apaper/apaper.original.pdf) · [Перевод](../../_documents/originals/apaper/apaper.ru.md) · [Markdown](../../_documents/originals/apaper/apaper.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
- [Коллекция весов и демонстрация агента](../../_documents/originals/apriel/apriel.original.md) · Снимок страницы · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
