---
kind: article
title: Mistral 5 Nano и Flash требуют разной инфраструктуры
added: '2026-12-19'
date: '2026-12-17'
date_kind: предварительный выпуск
sources:
- https://mistral.ai/news/mistral-5
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
languages:
- en
tags:
- models
- weights
- inference
- hardware
- multimodal
models:
- mistralai--nemochonk-nano-95b-a7b-preview
- mistralai--nemochonk-flash-422b-a24b-preview
related:
- articles/2026/kimi.md
- articles/2026/sagemaker.md
- articles/2026/qwen.md
text_type: original_analysis_ru
---

# Mistral 5 Nano и Flash требуют разной инфраструктуры

2026-12-17 · предварительный выпуск · [2026-W51](../../weeks/2026-W51.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Mistral 5. Nano и Flash](../../_documents/originals/mistral/mistral.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/mistral/mistral.original.md)
> - [Mistral 5 Nano - NemoChonk 95B (Preview): карточка модели](../../_documents/originals/m5n/m5n.ru.md) · перевод с английского · 12 мин · [оригинал](../../_documents/originals/m5n/m5n.original.md)
> - [Mistral 5 Flash Preview (NemoChonk-Flash-422B-A24B-Preview): карточка модели](../../_documents/originals/m5f/m5f.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/m5f/m5f.original.md)
<!-- /read -->

Mistral и NVIDIA совместно провели предобучение. В карточке [Mistral 5 Nano Preview](../../_llms/mistralai--nemochonk-nano-95b-a7b-preview/index.md) указаны 95,2 млрд параметров, из них 6,7 млрд активны. У [Mistral 5 Flash Preview](../../_llms/mistralai--nemochonk-flash-422b-a24b-preview/index.md) — 422,1 и 24,1 млрд соответственно. Обе принимают текст и изображения. В качестве контекста указан миллион токенов.

Для Nano издатель приводит вариант с одной H100 или H200 в FP8. Для Flash среди вариантов указаны четыре H200. При выборе аппаратуры нужны отдельные замеры с целевой длиной запросов и параллелизмом. Название лицензии в карточках — Mistral 5 Ecosystem Open-Weight License. Условия использования стоит сверять именно для выбранных весов.

## Связанные материалы

- [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](kimi.md)
- [Как подбирать конфигурацию инференса для нескольких LoRA](sagemaker.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)

## Источники

- [Mistral AI](../../_sources/mistral.md) · [Предварительный выпуск двух моделей семейства Mistral 5](https://mistral.ai/news/mistral-5)
- [Mistral AI · Hugging Face](../../_sources/m5n.md) · [Архитектура и требования Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Mistral AI · Hugging Face](../../_sources/m5f.md) · [Архитектура и требования Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)

<!-- local-sources -->
## Локальные копии источников

- [Предварительный выпуск двух моделей семейства Mistral 5](../../_documents/originals/mistral/mistral.original.md) · [Перевод](../../_documents/originals/mistral/mistral.ru.md) · Снимок страницы · [mistral.ai](../../_sources/mistral.ai.md)
- [Архитектура и требования Nano](../../_documents/originals/m5n/m5n.original.md) · [Перевод](../../_documents/originals/m5n/m5n.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Архитектура и требования Flash](../../_documents/originals/m5f/m5f.original.md) · [Перевод](../../_documents/originals/m5f/m5f.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
