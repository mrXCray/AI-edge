---
kind: article
title: 'AlphaGenome 2 показывает, в каких именно клетках опечатка в ДНК ломает работу гена'
added: '2026-12-26'
date: '2026-11-11'
date_kind: исследование
sources:
- https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/
- https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/
languages:
- en
tags:
- research
- models
- evaluation
- api
models:
- api--alphagenome-2
related:
- articles/2026/neurips-best.md
- articles/2026/theta.md
- articles/2026/embed.md
- articles/2026/signal-proof.md
text_type: original_analysis_ru
---

# AlphaGenome 2 показывает, в каких именно клетках опечатка в ДНК ломает работу гена

2026-11-11 · исследование · [2026-W46](../../weeks/2026-W46.md) · [Исследования и оборудование](../../topics/01.md)

<!-- read -->
> **Читать полностью**
>
> - [AlphaGenome 2: предсказания для отдельных типов клеток](../../_documents/originals/alphagenome2/alphagenome2.ru.md) · перевод с английского · 12 мин · [оригинал](../../_documents/originals/alphagenome2/alphagenome2.original.md)
> - [Первый анонс AlphaGenome](../../_documents/originals/alphagenome-blog/alphagenome-blog.ru.md) · перевод с английского · 10 мин · [оригинал](../../_documents/originals/alphagenome-blog/alphagenome-blog.original.md)
<!-- /read -->

Google DeepMind 11 ноября 2026 года выпустила AlphaGenome 2. Модель читает участок ДНК и предсказывает, как изменение одной буквы повлияет на конкретный тип клеток. Прежняя видела только среднее по ткани и пропускала то, что происходит, например, лишь в иммунных клетках кишечника.

## Что произошло

Инструкция ДНК у всех клеток тела одна, но мышечная и иммунная клетка читают в ней разные страницы. Поэтому вредная замена может проявиться только в одной из них.

[Первая версия](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/) выдавала сразу тысячи предсказаний по усреднённым образцам. [AlphaGenome 2](../../_documents/originals/alphagenome2/alphagenome2.ru.md) работает иначе: ей дают миллион букв ДНК и описание клетки, и она отвечает именно для этой клетки. Описание берут из каталога или строят по собственному опыту, где измерены хотя бы несколько десятков клеток. Переучивать [модель](../../_llms/api--alphagenome-2/index.md) не нужно.

Обучали её на 107 миллионах профилей отдельных клеток человека и мыши.

## Цифры и условия

| Проверка на TenK10K, 28 типов иммунных клеток | AlphaGenome 2 | Прежние лучшие |
| --- | ---: | ---: |
| Найдено причинных замен | 30% | 16% |
| Верно указано направление влияния | 43% | 23% |

Есть и показательный пример. Недавно учёные выяснили, что одна замена в удалённом «переключателе» вызывает воспаление кишечника: она слишком сильно включает ген ETS2 в макрофагах. Модель воспроизвела этот вывод сама, указав и клетки, и ген.

На данных о вакцине от ковида она отличила разбуженные иммунные клетки от спокойных. Замена, связанная с тяжёлым течением болезни, действовала сильнее именно в разбуженных.

## Границы доказанного

30% найденных — это и 70% пропущенных. Модель помогает решить, что проверять в пробирке, но диагноза не ставит.

Пример с ETS2 подобран уже после открытия. Это показывает, что модель способна повторить известное, а не найти новое.

Сравнение провела сама DeepMind. В тексте говорится о 68 тканях и больше чем о 100 миллионах клеток, точное число 107 миллионов относится к людям и мышам вместе.

Доступ ограничен: через API для некоммерческой науки, для компаний — закрытая предварительная версия. О весах речи нет.

## Что проверить

- Возьмите замены с уже известным эффектом в ваших клетках и посмотрите, сколько из них модель найдёт. Известные из TenK10K не годятся, они могли повлиять на настройку.
- Смотрите на уверенность. Google пишет, что направление эффекта модель угадывает точно, когда уверена.
- Не загружайте геном пациента в чужой API без согласия и юриста. Обезличить ДНК по-настоящему нельзя.
- Предсказание записывайте как гипотезу рядом с планом опыта, который её опровергнет.

## Связанные материалы

- [Лучшие статьи NeurIPS 2026: малая модель догоняет учителя, а выводы о предвзятости ИИ при отборе резюме шатки](neurips-best.md)
- [Theta сжимает веса нейросетей вдвое, но теряет часть их точности](theta.md)
- [EmbeddingGemma для поиска по медицинским текстам и изображениям](embed.md)
- [ИИ за четыре недели доказал правильность кода Signal, а людям осталось проверить один процент](signal-proof.md)

## Источники

- [Google DeepMind](../../_sources/alphagenome2.md) · [AlphaGenome 2: предсказания для отдельных типов клеток](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/)

<!-- local-sources -->
## Локальные копии источников

- [AlphaGenome 2: предсказания для отдельных типов клеток](../../_documents/originals/alphagenome2/alphagenome2.original.md) · Снимок страницы · [Перевод](../../_documents/originals/alphagenome2/alphagenome2.ru.md) · [deepmind.google](../../_sources/deepmind.google.md)
- [Первый анонс AlphaGenome](../../_documents/originals/alphagenome-blog/alphagenome-blog.original.md) · [Перевод](../../_documents/originals/alphagenome-blog/alphagenome-blog.ru.md) · Снимок страницы · [у издателя](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/) · [deepmind.google](../../_sources/deepmind.google.md)
<!-- /local-sources -->
