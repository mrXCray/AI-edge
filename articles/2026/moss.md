---
kind: article
title: MOSS-Image и воспроизведение длинных надписей
added: '2026-12-19'
date: '2026-10-16'
date_kind: выход весов
sources:
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
- https://arxiv.org/abs/2610.23374
languages:
- en
tags:
- models
- training
- weights
- research
- media
- evaluation
models:
- openmoss-team--moss-image-base
- openmoss-team--moss-image-sft
related:
- articles/2026/moss-api.md
- articles/2026/moss-test.md
text_type: original_analysis_ru
---

# MOSS-Image и воспроизведение длинных надписей

2026-10-16 · выход весов · [2026-W42](../../weeks/2026-W42.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Читать полностью**
>
> - [MOSS-Image](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · перевод с английского · 12 мин · [оригинал](../../_llms/openmoss-team--moss-image-base/readme.md)
> - [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.ru.md) · перевод с английского · 1 ч 30 мин · [оригинал, PDF](../../_documents/originals/mossreport/mossreport.original.pdf) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md)
<!-- /read -->

Команда OpenMOSS выпустила [MOSS-Image-Base](../../_llms/openmoss-team--moss-image-base/index.md) и [MOSS-Image-SFT](../../_llms/openmoss-team--moss-image-sft/index.md). Основа генератора содержит 5 млрд параметров. Авторы разделили исходную модель и вариант после обучения по размеченным примерам. В октябре появились инструменты дообучения и технический отчёт. Дата записи препринта и дата сообщения о нём в репозитории различаются.

Для макетов с текстом проверяйте дословность надписей отдельно от композиции. Составьте набор одинаковых заданий с длинным заголовком, числами, несколькими языками и похожими символами. Сравните долю полностью верных строк и число перестановок блоков. Авторские иллюстрации ниже показывают два набора примеров, сами по себе они не дают оценки качества.

## Примеры авторов

**Base**

![Сетка примеров Base](../../_media/moss-base.webp)

**SFT**

![Сетка примеров SFT](../../_media/moss-sft.webp)

## Связанные материалы

- [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](moss-api.md)
- [Как проверить генератор на длинном тексте и вёрстке](moss-test.md)

## Источники

- [OpenMOSS · GitHub](../../_sources/mossrepo.md) · [Релизы, контрольные точки и тесты генератора](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md)
- [OpenMOSS · arXiv](../../_sources/mossreport.md) · [Технический отчёт MOSS-Image](https://arxiv.org/abs/2610.23374)

<!-- local-sources -->
## Локальные копии источников

- [Релизы, контрольные точки и тесты генератора](../../_llms/openmoss-team--moss-image-base/readme.md) · [Перевод](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.original.pdf) · [Перевод](../../_documents/originals/mossreport/mossreport.ru.md) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
<!-- /local-sources -->
