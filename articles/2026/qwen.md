---
kind: article
title: Qwen4-35B-A3B и память за пределами активных экспертов
added: '2026-12-19'
date: '2026-12-04'
date_kind: выпуск весов
sources:
- https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/tech_report.pdf
languages:
- en
tags:
- architecture
- models
- inference
- hardware
- weights
models:
- qwen--qwen4-35b-a3b
related:
- articles/2026/qwen-mtp.md
- articles/2026/chip.md
- articles/2026/kimi.md
- articles/2026/cofr.md
- articles/2026/mistral.md
text_type: original_analysis_ru
---

# Qwen4-35B-A3B и память за пределами активных экспертов

2026-12-04 · выпуск весов · [2026-W49](../../weeks/2026-W49.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [Qwen4](../../_llms/qwen--qwen4-35b-a3b/readme.ru.md) · перевод с английского · 8 мин · [оригинал](../../_llms/qwen--qwen4-35b-a3b/readme.md)
> - [Qwen4-35B-A3B](../../_documents/originals/qwen/qwen.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/qwen/qwen.original.md)
> - [Предшествующая архитектура Qwen3.8-Next и оценка устойчивости обучения](../../_documents/qwen38-next-2026-08.full.ru.md) · перевод с английского · 1 ч 32 мин · [оригинал, PDF](../../_documents/qwen38-next-2026-08.pdf) · [Markdown](../../_documents/qwen38-next-2026-08.text.md)
<!-- /read -->

Для [Qwen4-35B-A3B](../../_llms/qwen--qwen4-35b-a3b/index.md) издатель указывает 35 млрд параметров основной сети, из которых около 3 млрд активны на токен. Сверх основной сети перечислены таблица n-грамм на 20 млрд и модуль предсказания нескольких токенов на 2 млрд. Поэтому размер полного набора тензоров нельзя оценивать только по обозначению A3B.

В карточке описаны линейное и разреженное внимание, нативное окно 1 048 576 токенов. При локальном запуске отдельно измерьте VRAM, RAM и чтение с диска на холодном и повторном запросах. В отчёте об архитектуре-предшественнице таблицы подкачиваются из памяти хоста. Конкретное поведение зависит от реализации движка и формата весов.

[Справочный отчёт предшествующей версии · PDF](../../_documents/qwen38-next-2026-08.pdf) · [Перевод](../../_documents/qwen38-next-2026-08.full.ru.md) · [Markdown](../../_documents/qwen38-next-2026-08.text.md)

## Связанные материалы

- [Обновление MTP без замены основных весов Qwen4](qwen-mtp.md)
- [Чиплеты TUM для локального инференса без облака](chip.md)
- [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](kimi.md)
- [IBM открыла код нейросетей на основе цепных дробей](cofr.md)
- [Mistral 5 Nano и Flash требуют разной инфраструктуры](mistral.md)

## Источники

- [Qwen · GitHub](../../_sources/qwenrepo.md) · [Объявление о доступности весов и поддержке инструментов](https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md)
- [Qwen · Hugging Face](../../_sources/qwen.md) · [Спецификация весов и обновление модуля многотокенного предсказания](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen Team](../../_sources/qwenpdf.md) · [Предшествующая архитектура Qwen3.8-Next и оценка устойчивости обучения](https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/tech_report.pdf)

[Русский перевод аннотации отчёта](../../_documents/qwen38-next-2026-08.ru.md)

<!-- local-sources -->
## Локальные копии источников

- [Объявление о доступности весов и поддержке инструментов](../../_llms/qwen--qwen4-35b-a3b/readme.md) · [Перевод](../../_llms/qwen--qwen4-35b-a3b/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Спецификация весов и обновление модуля многотокенного предсказания](../../_documents/originals/qwen/qwen.original.md) · [Перевод](../../_documents/originals/qwen/qwen.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Предшествующая архитектура Qwen3.8-Next и оценка устойчивости обучения](../../_documents/qwen38-next-2026-08.pdf) · [Перевод](../../_documents/qwen38-next-2026-08.full.ru.md) · [Markdown](../../_documents/qwen38-next-2026-08.text.md) · PDF · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
