---
kind: article
title: 'В тесте на грязный код Opus 5.5 с усиленным размышлением потратил вчетверо больше денег и решил меньше'
added: '2026-12-26'
date: '2026-10-15'
date_kind: проект
sources:
- https://news.ycombinator.com/item?id=50108717
- https://byteiota.com/slopcodebench-oct-2026-xhigh-reasoning-hurts-and-costs-more/
languages:
- en
tags:
- community
- evaluation
- agents
- economics
models:
- api--claude-opus-5.5
- api--gpt-6.1-sol
related:
- articles/2026/opus55.md
- articles/2026/gpt61-sol.md
- articles/2026/sonnet55.md
- articles/2026/starskirmish.md
text_type: original_analysis_ru
---

# В тесте на грязный код Opus 5.5 с усиленным размышлением потратил вчетверо больше денег и решил меньше

2026-10-15 · проект · [2026-W42](../../weeks/2026-W42.md) · [Проекты сообщества](../../topics/07.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [SlopCodeBench за октябрь: пост автора и вопросы читателей](../../_documents/originals/slopcode-oct/slopcode-oct.ru.md) · перевод с английского · 9 мин · [оригинал](../../_documents/originals/slopcode-oct/slopcode-oct.original.md)
> - [SlopCodeBench: рассуждение xhigh обошлось дороже и дало меньше](../../_documents/originals/slopcode-oct-press/slopcode-oct-press.ru.md) · перевод с английского · 6 мин · [оригинал](../../_documents/originals/slopcode-oct-press/slopcode-oct-press.original.md)
<!-- /read -->

15 октября 2026 года компания HumanLayer обновила результаты SlopCodeBench. Этот тест показывает, как модель портит собственный код, когда требования растут. Неожиданный вывод: больше размышлять — не значит работать лучше.

## Что произошло

Обычный тест даёт одну задачу и проверяет ответ. SlopCodeBench открывает требования по одному. Модель пишет первую часть программы, потом узнаёт о второй, потом о третьей. И всё время работает со своим же старым кодом. По [словам автора обновления](../../_documents/originals/slopcode-oct/slopcode-oct.ru.md), так и живёт настоящая разработка.

В октябре проверили несколько моделей с обычным и повышенным уровнем размышления. Числа пересказало издание [ByteIota](../../_documents/originals/slopcode-oct-press/slopcode-oct-press.ru.md).

## Цифры и условия

Всего 196 шагов. Засчитан только шаг, где прошли все проверки.

| Модель и уровень | Пройдено шагов | Цена прогона |
| --- | --- | --- |
| GPT-6 Astra, xhigh | 32 | $758,62 |
| [GPT-6.1 Sol](../../_llms/api--gpt-6.1-sol/index.md), medium | 29 | $178,51 |
| [Claude Opus 5.5](../../_llms/api--claude-opus-5.5/index.md), medium | 28 | $193 |
| Claude Opus 5.5, xhigh | 25 | $817 |

Усиленное размышление помогло только Astra: плюс три шага за почти тройную цену. Opus 5.5 и GPT-6 Sol с ним сдали меньше. Издание поэтому советует начинать со среднего уровня.

Даже лидер по этой строгой мерке прошёл 16% шагов. Если считать только основные проверки, Opus 5.5 справился примерно с тремя четвертями: 145 шагов из 196. До конца чисто довести удалось не больше трёх программ из 36.

Есть и парадокс. С усиленным размышлением Opus писал более опрятный код: замечаний было к 78% строк вместо 94%. Но работал этот код чуть хуже.

## Границы доказанного

Разница между 25 и 28 шагами мала. Один из читателей справедливо спросил, не случайность ли это: повторных прогонов в пересказе не видно. Для уровня high, который лежит посередине, данных нет.

К статье ByteIota есть вопросы. Там сказано, что Fable 5.1 за $1550 вышла в 8,68 раза дороже Astra. По числам самой статьи выходит примерно вдвое, а в 8,68 раза она дороже GPT-6.1 Sol. Саму Sol издание назвало в 1,46 раза дешевле Astra, а по ценам из таблицы выходит в 4,25 раза. Поэтому мы берём только сами результаты.

Маленькая выборка обманчива. Автор обновления рассказал, что на шести задачах Fable набирала 33%, а на полном наборе — около 15%.

Исходный отчёт лежит на GitHub, его мы не открывали.

## Что проверить

- Сравните средний и высокий уровень размышления на своей многошаговой задаче.
- Повторите прогон хотя бы трижды: одна попытка ничего не докажет.
- Считайте цену одного решённого шага, а не цену токена.
- После каждого нового требования запускайте старые проверки: чаще всего ломается уже готовое.

## Связанные материалы

- [Claude Opus 5.5 дешевле на 40%, но за опасными темами стоит другая модель](opus55.md)
- [GPT-6.1 Sol подошла к старшей модели за пятую часть цены и чаще слушается запретов](gpt61-sol.md)
- [Claude Sonnet 5.5 обгоняет Opus, но только на самом дорогом уровне рассуждений](sonnet55.md)
- [Модели за час пишут ботов для StarCraft: первой пришла GPT-6 Astra, но у трёх сильнейших ботов она выигрывает лишь 7% игр](starskirmish.md)

## Источники

- [dhorthy · HumanLayer](../../_sources/slopcode-oct.md) · [SlopCodeBench за октябрь: пост автора и вопросы читателей](https://news.ycombinator.com/item?id=50108717)
- [ByteIota](../../_sources/slopcode-oct-press.md) · [SlopCodeBench: рассуждение xhigh обошлось дороже и дало меньше](https://byteiota.com/slopcodebench-oct-2026-xhigh-reasoning-hurts-and-costs-more/)

<!-- local-sources -->
## Локальные копии источников

- [SlopCodeBench за октябрь: пост автора и вопросы читателей](../../_documents/originals/slopcode-oct/slopcode-oct.original.md) · Снимок страницы · [Перевод](../../_documents/originals/slopcode-oct/slopcode-oct.ru.md) · [news.ycombinator.com](../../_sources/news.ycombinator.com.md)
- [SlopCodeBench: рассуждение xhigh обошлось дороже и дало меньше](../../_documents/originals/slopcode-oct-press/slopcode-oct-press.original.md) · Снимок страницы · [Перевод](../../_documents/originals/slopcode-oct-press/slopcode-oct-press.ru.md) · [byteiota.com](../../_sources/byteiota.com.md)
<!-- /local-sources -->
