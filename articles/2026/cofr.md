---
kind: article
title: IBM открыла код нейросетей на основе цепных дробей
added: '2026-12-19'
date: '2026-12-04'
date_kind: публикация кода
sources:
- https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets
- https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models
- https://jantascope.in/ai-news/ibm-ne-opana-sorsa-kiyaa-cofrnets-ai-aarkitekchara-3050-kama-pairaameetarsa-men-behatara-pradarshana-kaa-daavaa
- https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md
- https://arxiv.org/abs/2611.32041
languages:
- en
- hi
tags:
- architecture
- training
- research
- evaluation
models:
- ibm--cofrnets
related:
- articles/2026/spec.md
- articles/2026/qwen.md
text_type: original_analysis_ru
---

# IBM открыла код нейросетей на основе цепных дробей

2026-12-04 · публикация кода · [2026-W49](../../weeks/2026-W49.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

В [CoFrNets](../../_llms/ibm--cofrnets/index.md) вычисление представлено вложенными дробями. В одной из работ авторы заменяют обычный полносвязный блок языковой модели вариантом с затвором без расширения промежуточной размерности. IBM сообщает о конкурентном качестве при сокращении числа параметров на 30–50% в своих сравнениях. В заметке на хинди этот результат также вынесен в заголовок.

Уменьшение числа параметров не гарантирует такого же ускорения на GPU. Сопоставьте время шага, объём активаций, численную устойчивость и качество при одном бюджете обучения. Отдельная ноябрьская работа посвящена устойчивости знаменателей. В локальной копии README есть ссылки на примеры и постановки экспериментов.

## Связанные материалы

- [Спектральное ограничение для устойчивого обучения сетей на цепных дробях](spec.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)

## Источники

- [IBM Research](../../_sources/ibm.md) · [IBM открывает код нейронных сетей на основе цепных дробей](https://research.ibm.com/blog/ibm-is-open-sourcing-cofrnets)
- [IBM Research · NeurIPS](../../_sources/ibmp.md) · [Слои языковой модели на основе цепных дробей с управляемым затвором без расширения размерности](https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models)
- [जनतास्कोप · Jantascope](../../_sources/cofrhi.md) · [IBM открыла архитектуру CoFrNets](https://jantascope.in/ai-news/ibm-ne-opana-sorsa-kiyaa-cofrnets-ai-aarkitekchara-3050-kama-pairaameetarsa-men-behatara-pradarshana-kaa-daavaa)
- [IBM · GitHub](../../_sources/cofrrepo.md) · [Код, примеры и публикации о сетях на основе цепных дробей](https://github.com/IBM/CoFrNets/blob/ccc2c4851176fb0686f8906351d6fbc8061774ab/README.md)
- [IBM · arXiv](../../_sources/specpaper.md) · [Стабилизация обучения сетей на основе цепных дробей](https://arxiv.org/abs/2611.32041)

[Перевод README с формулой и примерами](../../_llms/ibm--cofrnets/readme.ru.md)

<!-- local-sources -->
## Локальные копии источников

- [IBM открывает код нейронных сетей на основе цепных дробей](../../_documents/originals/ibm/ibm.original.md) · [Перевод](../../_documents/originals/ibm/ibm.ru.md) · Снимок страницы · [research.ibm.com](../../_sources/research.ibm.com.md)
- [Слои языковой модели на основе цепных дробей с управляемым затвором без расширения размерности](../../_documents/originals/ibmp/ibmp.original.md) · [Перевод](../../_documents/originals/ibmp/ibmp.ru.md) · Фрагмент · [research.ibm.com](../../_sources/research.ibm.com.md)
- [IBM открыла архитектуру CoFrNets](../../_documents/originals/cofrhi/cofrhi.original.md) · [Перевод](../../_documents/originals/cofrhi/cofrhi.ru.md) · Фрагмент · [jantascope.in](../../_sources/jantascope.in.md)
- [Код, примеры и публикации о сетях на основе цепных дробей](../../_llms/ibm--cofrnets/readme.md) · MD · [github.com](../../_sources/github.com.md)
- [Стабилизация обучения сетей на основе цепных дробей](../../_documents/originals/specpaper/specpaper.original.pdf) · [Перевод](../../_documents/originals/specpaper/specpaper.ru.md) · [Markdown](../../_documents/originals/specpaper/specpaper.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
<!-- /local-sources -->
