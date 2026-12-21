---
kind: article
title: Можно ли обучить одну архитектуру, а развернуть другую
added: '2026-12-19'
date: '2026-12-09'
date_kind: публикация MIT о более раннем препринте
sources:
- https://news.mit.edu/2026/designing-deep-learning-models-require-less-memory-power-when-deployed-1209
- https://arxiv.org/pdf/2512.04198
- https://www.ithome.com.tw/news/181165
languages:
- en
- zh-Hant
tags:
- research
- training
- architecture
- inference
models: []
related:
- articles/2026/ntu.md
- articles/2026/distill.md
text_type: original_analysis_ru
---

# Можно ли обучить одну архитектуру, а развернуть другую

2026-12-09 · публикация MIT о более раннем препринте · [2026-W50](../../weeks/2026-W50.md) · [Исследования и оборудование](../../topics/01.md)

<!-- read -->
> **Читать полностью**
>
> - [Как снизить потребление памяти и энергии после развёртывания](../../_documents/originals/mit-not/mit-not.ru.md) · перевод с английского · 6 мин · [оригинал](../../_documents/originals/mit-not/mit-not.original.md)
> - [Сеть Тесея (как корабль)](../../_documents/originals/not-paper/not-paper.ru.md) · перевод с английского · 71 мин · [оригинал, PDF](../../_documents/originals/not-paper/not-paper.original.pdf) · [Markdown](../../_documents/originals/not-paper/not-paper.text.md)
> - [MIT снижает энергопотребление ИИ на уровне архитектуры модели](../../_documents/originals/not-tw/not-tw.ru.md) · перевод с китайского · 4 мин · [оригинал](../../_documents/originals/not-tw/not-tw.original.md)
<!-- /read -->

В Network of Theseus сеть-проводник постепенно уступает место целевой. Авторы заменяют блоки по одному и измеряют сходство промежуточных представлений. Это даёт обучающий сигнал даже там, где формы тензоров и реализация слоёв различаются. В работе проверяли и случай с изначально необученным проводником. Сама статья появилась в архиве ещё в декабре 2025 года.

Практический вопрос для разработчика — можно ли обучать удобную для оптимизации сеть, а поставить на устройство вариант, который хорошо исполняется его ускорителем. iThome приводит сокращение времени вывода на 11–16% в отдельных опытах с изображениями. Время не даёт прямой оценки экономии энергии. Для проверки нужны джоули на пример, пиковая память и качество на одних данных при одинаковых размерах пакета.

## Как поставить контрольный эксперимент

Сравните три запуска целевой сети с одинаковым бюджетом. Обучите её с нуля, затем с обычной дистилляцией выходов и с поэтапной заменой. Учитывайте время обеих сетей во время переноса. Разделите дополнительные затраты энергии на обучение на экономию при одном вызове. Получится минимальное число вызовов, после которого замена окупится по энергии, если экономия положительна.

## Связанные материалы

- [Три поколения ускорителей для обучения и вывода на устройстве](ntu.md)
- [Как заметить скоординированное извлечение ответов модели](distill.md)

## Источники

- [MIT News](../../_sources/mit-not.md) · [Как снизить потребление памяти и энергии после развёртывания](https://news.mit.edu/2026/designing-deep-learning-models-require-less-memory-power-when-deployed-1209)
- [V. Subramaniam et al.](../../_sources/not-paper.md) · [Сеть Тесея (как корабль)](https://arxiv.org/pdf/2512.04198)
- [iThome](../../_sources/not-tw.md) · [Исследователи MIT меняют архитектуру для снижения энергопотребления](https://www.ithome.com.tw/news/181165)

<!-- local-sources -->
## Локальные копии источников

- [Как снизить потребление памяти и энергии после развёртывания](../../_documents/originals/mit-not/mit-not.original.md) · [Перевод](../../_documents/originals/mit-not/mit-not.ru.md) · Снимок страницы · [news.mit.edu](../../_sources/news.mit.edu.md)
- [Сеть Тесея (как корабль)](../../_documents/originals/not-paper/not-paper.original.pdf) · [Перевод](../../_documents/originals/not-paper/not-paper.ru.md) · [Markdown](../../_documents/originals/not-paper/not-paper.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
- [Исследователи MIT меняют архитектуру для снижения энергопотребления](../../_documents/originals/not-tw/not-tw.original.md) · [Перевод](../../_documents/originals/not-tw/not-tw.ru.md) · Снимок страницы · [www.ithome.com.tw](../../_sources/www.ithome.com.tw.md)
<!-- /local-sources -->
