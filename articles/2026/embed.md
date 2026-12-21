---
kind: article
title: EmbeddingGemma для поиска по медицинским текстам и изображениям
added: '2026-12-19'
date: '2026-12-17'
date_kind: выпуск модели
sources:
- https://huggingface.co/google/embeddinggemma-biomed
languages:
- en
tags:
- models
- retrieval
- research
- multimodal
models:
- google--embeddinggemma-biomed
related:
- articles/2026/tesla.md
- articles/2026/jina.md
text_type: original_analysis_ru
---

# EmbeddingGemma для поиска по медицинским текстам и изображениям

2026-12-17 · выпуск модели · [2026-W51](../../weeks/2026-W51.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [EmbeddingGemma для биомедицины](../../_documents/originals/embed/embed.ru.md) · перевод с английского · 27 мин · [оригинал](../../_documents/originals/embed/embed.original.md)
<!-- /read -->

В [EmbeddingGemma for Biomedicine](../../_llms/google--embeddinggemma-biomed/index.md) единый набор весов на 740 млн параметров включает текстовую, визуальную и звуковую части. Для текста нужны 270 млн, для сочетания текста и изображения — 440 млн. Аудиокодировщик на 300 млн параметров сохранён без специальной доменной адаптации.

Такая конструкция позволяет сравнить два варианта поиска без смены всей системы. Для документов с иллюстрациями разметьте запросы, на которые можно ответить по подписи, и запросы, где необходим сам рисунок. Оцените долю найденных первоисточников и память каждого режима. Оценка поиска документов не устанавливает пригодность модели для клинических решений.

## Связанные материалы

- [Сербские языковые модели для поиска в архиве](tesla.md)
- [Jina оценивает варианты решения до генерации ответа](jina.md)

## Источники

- [Google · Hugging Face](../../_sources/embed.md) · [Векторные представления медицинских текстов и изображений](https://huggingface.co/google/embeddinggemma-biomed)

<!-- local-sources -->
## Локальные копии источников

- [Векторные представления медицинских текстов и изображений](../../_documents/originals/embed/embed.original.md) · [Перевод](../../_documents/originals/embed/embed.ru.md) · Снимок страницы · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
