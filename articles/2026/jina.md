---
kind: article
title: Jina оценивает варианты решения до генерации ответа
added: '2026-12-19'
date: '2026-12-15'
date_kind: препринт и релиз
sources:
- https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/
- https://huggingface.co/jinaai/jina-decision-v1
- https://arxiv.org/abs/2612.23866
languages:
- en
tags:
- research
- models
- agents
- security
- evaluation
models:
- jinaai--jina-decision-v1
related:
- articles/2026/apriel.md
- articles/2026/tesla.md
- articles/2026/flash1214.md
- articles/2026/embed.md
text_type: original_analysis_ru
---

# Jina оценивает варианты решения до генерации ответа

2026-12-15 · препринт и релиз · [2026-W51](../../weeks/2026-W51.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Безопасность и управление рисками](../../topics/05.md)

<!-- read -->
> **Читать полностью**
>
> - [Модель выбора между заданными вариантами с тестами безопасности](../../_documents/originals/decision/decision.ru.md) · перевод с английского · 10 мин · [оригинал](../../_documents/originals/decision/decision.original.md) · копия усечена: Две таблицы есть в HTML страницы, но не попали в снимок, раздел Examples пуст: переснять с таблицами
> - [jina-decision-v1: универсальная модель решений](../../_documents/originals/jind/jind.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/jind/jind.original.md)
> - [jina-decision-v1: эффективные решения по токену, который языковая модель никогда не генерирует](../../_documents/originals/jpaper/jpaper.ru.md) · перевод с английского · 45 мин · [оригинал, PDF](../../_documents/originals/jpaper/jpaper.original.pdf) · [Markdown](../../_documents/originals/jpaper/jpaper.text.md)
<!-- /read -->

В [jina-decision-v1](../../_llms/jinaai--jina-decision-v1/index.md) программа передаёт состояние и допустимые варианты. Специальный выходной слой оценивает маркеры ответов по последнему состоянию входной последовательности. Вместо разбора сгенерированной строки приложение получает распределение вероятностей. В модели 25,2 млрд параметров, активны 3,8 млрд. Веса нужны для всех экспертов. Авторы усреднили три низкоранговые донастройки. На собственном наборе из 14 задач безопасности они сообщают 82,3 балла. Эту оценку нельзя интерпретировать как вероятность правильного решения на произвольном корпоративном запросе.

В сортировке писем удобно отдельно измерять стоимость ложного разрешения и ошибочного отклонения. Добавьте вариант «передать человеку» и откалибруйте пороги на письмах из другого периода. Права на вызов инструмента должен независимо проверять исполняющий сервис. Для коммерческого пилота отдельно учтите отметку CC BY-NC 4.0 в карточке весов.

## Связанные материалы

- [Как ServiceNow распределила бюджет дообучения корпоративного агента](apriel.md)
- [Сербские языковые модели для поиска в архиве](tesla.md)
- [Декабрьская Flash и параллельные вызовы инструментов](flash1214.md)
- [EmbeddingGemma для поиска по медицинским текстам и изображениям](embed.md)

## Источники

- [Jina AI · Elastic](../../_sources/decision.md) · [Модель выбора между заданными вариантами с тестами безопасности](https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/)
- [Jina AI · Hugging Face](../../_sources/jind.md) · [Веса классификатора решений, условия и ограничения](https://huggingface.co/jinaai/jina-decision-v1)
- [Jina AI · arXiv](../../_sources/jpaper.md) · [Выбор ответа по состоянию модели до генерации текста](https://arxiv.org/abs/2612.23866)

<!-- local-sources -->
## Локальные копии источников

- [Модель выбора между заданными вариантами с тестами безопасности](../../_documents/originals/decision/decision.original.md) · [Перевод](../../_documents/originals/decision/decision.ru.md) · Снимок страницы · [jina.ai](../../_sources/jina.ai.md)
- [Веса классификатора решений, условия и ограничения](../../_documents/originals/jind/jind.original.md) · [Перевод](../../_documents/originals/jind/jind.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Выбор ответа по состоянию модели до генерации текста](../../_documents/originals/jpaper/jpaper.original.pdf) · [Перевод](../../_documents/originals/jpaper/jpaper.ru.md) · [Markdown](../../_documents/originals/jpaper/jpaper.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
<!-- /local-sources -->
