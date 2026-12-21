---
kind: article
title: Обновление MTP без замены основных весов Qwen4
added: '2026-12-19'
date: '2026-12-07'
date_kind: обновление компонента
sources:
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md
languages:
- en
tags:
- models
- inference
- weights
- evaluation
models:
- qwen--qwen4-35b-a3b
related:
- articles/2026/qwen.md
- articles/2026/recipe.md
text_type: original_analysis_ru
---

# Обновление MTP без замены основных весов Qwen4

2026-12-07 · обновление компонента · [2026-W50](../../weeks/2026-W50.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [Qwen4-35B-A3B](../../_documents/originals/qwen/qwen.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/qwen/qwen.original.md)
> - [Qwen4](../../_llms/qwen--qwen4-35b-a3b/readme.ru.md) · перевод с английского · 8 мин · [оригинал](../../_llms/qwen--qwen4-35b-a3b/readme.md)
<!-- /read -->

В карточке [Qwen4-35B-A3B](../../_llms/qwen--qwen4-35b-a3b/index.md) появилась пометка от 7 декабря. Изменился модуль многотокенного предсказания MTP для ускорения генерации. Основные веса, согласно издателю, остались прежними.

Для воспроизводимости сохраните ревизию MTP отдельно от контрольной суммы основной сети. На одном наборе запросов сравните три режима — без предсказания, со старым модулем и с новым. Показатель полезности — число принятых токенов в секунду при сопоставимых результатах. Скорость обработки длинного входного текста измеряйте отдельным прогоном.

## Связанные материалы

- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)
- [Почему при смене версии модели нужно проверять преобразователь сообщений](recipe.md)

## Источники

- [Qwen · Hugging Face](../../_sources/qwen.md) · [Спецификация весов и обновление модуля многотокенного предсказания](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen · GitHub](../../_sources/qwenrepo.md) · [Объявление о доступности весов и поддержке инструментов](https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md)

<!-- local-sources -->
## Локальные копии источников

- [Спецификация весов и обновление модуля многотокенного предсказания](../../_documents/originals/qwen/qwen.original.md) · [Перевод](../../_documents/originals/qwen/qwen.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Объявление о доступности весов и поддержке инструментов](../../_llms/qwen--qwen4-35b-a3b/readme.md) · [Перевод](../../_llms/qwen--qwen4-35b-a3b/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
