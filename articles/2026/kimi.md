---
kind: article
title: Kimi K3.1 Pro и стоимость первого токена на длинном контексте
added: '2026-12-19'
date: '2026-11-04'
date_kind: публикация разработчиков vLLM
sources:
- https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-11-04-kimi-k31-pro.md
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf
languages:
- en
tags:
- models
- inference
- evaluation
- hardware
models:
- moonshotai--kimi-k3.1-pro
- moonshotai--kimi-k3
related:
- articles/2026/copilot.md
- articles/2026/qwen.md
- articles/2026/sagemaker.md
- articles/2026/mistral.md
text_type: original_analysis_ru
---

# Kimi K3.1 Pro и стоимость первого токена на длинном контексте

2026-11-04 · публикация разработчиков vLLM · [2026-W45](../../weeks/2026-W45.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [vLLM: поддержка Kimi K3.1 Pro с первого дня](../../_documents/originals/kimiv/kimiv.ru.md) · перевод с английского · 23 мин · [оригинал](../../_documents/originals/kimiv/kimiv.original.md)
> - [Kimi K3.1 Pro: описание модели (README)](../../_documents/originals/k31/k31.ru.md) · перевод с английского · 15 мин · [оригинал](../../_documents/originals/k31/k31.original.md)
> - [Kimi K3](../../_llms/moonshotai--kimi-k3/readme.ru.md) · перевод с английского · 14 мин · [оригинал](../../_llms/moonshotai--kimi-k3/readme.md)
> - [Kimi K3: открытый интеллект передового уровня. Технический отчёт о Kimi K3](../../_documents/kimi-k3-2026-08.full.ru.md) · перевод с английского · 2 ч 53 мин · [оригинал, PDF](../../_documents/kimi-k3-2026-08.pdf) · [Markdown](../../_documents/kimi-k3-2026-08.text.md)
<!-- /read -->

У [Kimi K3.1 Pro](../../_llms/moonshotai--kimi-k3.1-pro/index.md) 2,8 трлн параметров, из них 104 млрд активны. Разработчики vLLM изменили распределение работы при обработке длинного ввода. В их испытании на восьми GB300 и запросе на 340 тысяч токенов разбиение по токенам дало ускорение до 1,69 раза по времени до первого токена относительно разбиения по головам внимания.

Эта цифра относится к предварительной обработке запроса. Скорость дальнейшей генерации и число одновременно обслуживаемых сессий измеряйте отдельно. Учитывайте объём кеша и затраты на обмен данными между GPU. Прилагаемый отчёт описывает [Kimi K3](../../_llms/moonshotai--kimi-k3/index.md), что позволяет отделить исходные архитектурные решения от оптимизаций новой версии.

[Справочный отчёт предшествующей версии · PDF](../../_documents/kimi-k3-2026-08.pdf) · [Перевод](../../_documents/kimi-k3-2026-08.full.ru.md) · [Markdown](../../_documents/kimi-k3-2026-08.text.md)

## Связанные материалы

- [Как Kimi K3.1 Pro дошла до GitHub Copilot](copilot.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)
- [Как подбирать конфигурацию инференса для нескольких LoRA](sagemaker.md)
- [Mistral 5 Nano и Flash требуют разной инфраструктуры](mistral.md)

## Источники

- [vLLM · инженерный блог](../../_sources/kimiv.md) · [Как обслуживать запросы к Kimi K3.1 Pro](https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-11-04-kimi-k31-pro.md)
- [Moonshot AI · Hugging Face](../../_sources/k31.md) · [Технические характеристики и ограничения K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md)
- [Moonshot AI · GitHub](../../_sources/kimirepo.md) · [Предшествующая архитектура и документация Kimi K3](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md)
- [Kimi Team](../../_sources/kimipdf.md) · [Технический отчёт о предшествующей версии Kimi K3](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf)

[Русский перевод аннотации отчёта](../../_documents/kimi-k3-2026-08.ru.md)

<!-- local-sources -->
## Локальные копии источников

- [Как обслуживать запросы к Kimi K3.1 Pro](../../_documents/originals/kimiv/kimiv.original.md) · [Перевод](../../_documents/originals/kimiv/kimiv.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технические характеристики и ограничения K3.1 Pro](../../_documents/originals/k31/k31.original.md) · [Перевод](../../_documents/originals/k31/k31.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Предшествующая архитектура и документация Kimi K3](../../_llms/moonshotai--kimi-k3/readme.md) · [Перевод](../../_llms/moonshotai--kimi-k3/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технический отчёт о предшествующей версии Kimi K3](../../_documents/kimi-k3-2026-08.pdf) · [Перевод](../../_documents/kimi-k3-2026-08.full.ru.md) · [Markdown](../../_documents/kimi-k3-2026-08.text.md) · PDF · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
