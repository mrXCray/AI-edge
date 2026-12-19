---
kind: article
title: Как проверить генератор на длинном тексте и вёрстке
added: '2026-12-19'
date: '2026-11-28'
date_kind: публикация наборов данных
sources:
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
- https://arxiv.org/abs/2610.23374
- https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench
- https://huggingface.co/datasets/OpenMOSS-Team/RealLayoutArena
languages:
- en
tags:
- evaluation
- media
- research
models:
- openmoss-team--moss-image-sft
- openmoss-team--moss-image-base
related:
- articles/2026/moss.md
- articles/2026/moss-api.md
text_type: original_analysis_ru
---

# Как проверить генератор на длинном тексте и вёрстке

2026-11-28 · публикация наборов данных · [2026-W48](../../weeks/2026-W48.md) · [Исследования и оборудование](../../topics/01.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

Команда [MOSS-Image-SFT](../../_llms/openmoss-team--moss-image-sft/index.md) сообщила о доступности LongLongTextBench и RealLayoutArena. Это продолжение октябрьской публикации. Для прикладной проверки важны две независимые ошибки. Генератор может верно написать слова, но поставить цену рядом с другим товаром. Может случиться и обратное.

Разметьте строки и ожидаемую привязку каждой строки к элементу макета. Сравните [MOSS-Image-Base](../../_llms/openmoss-team--moss-image-base/index.md) с дообученной версией при одинаковом размере изображения. Если используете распознавание текста, вручную проверьте выборку расхождений. Ошибки OCR иначе попадут в оценку генератора.

[LongLongTextBench](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench) · [RealLayoutArena](https://huggingface.co/datasets/OpenMOSS-Team/RealLayoutArena)

## Связанные материалы

- [MOSS-Image и воспроизведение длинных надписей](moss.md)
- [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](moss-api.md)

## Источники

- [OpenMOSS · GitHub](../../_sources/mossrepo.md) · [Релизы, контрольные точки и тесты генератора](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md)
- [OpenMOSS · arXiv](../../_sources/mossreport.md) · [Технический отчёт MOSS-Image](https://arxiv.org/abs/2610.23374)
