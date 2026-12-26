---
kind: article
title: 'Gemini Helium обходит Hydrogen и тратит меньше токенов, а максимальное усилие стоит в семь раз дороже среднего'
added: '2026-12-26'
date: '2026-12-18'
date_kind: релиз
sources:
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
languages:
- en
tags:
- models
- api
- agents
- economics
- security
models:
- api--gemini-helium
- api--gemini-4-hydrogen
- api--gpt-6.1-terra
- api--claude-sonnet-5.5
related:
- articles/2026/hydrogen.md
- articles/2026/neon.md
- articles/2026/gpt61-terra.md
- articles/2026/sonnet55.md
- articles/2026/haiku55.md
- articles/2026/titanium.md
text_type: original_analysis_ru
---

# Gemini Helium обходит Hydrogen и тратит меньше токенов, а максимальное усилие стоит в семь раз дороже среднего

2026-12-18 · релиз · [2026-W51](../../weeks/2026-W51.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Google выпустила Gemini Helium](../../_documents/originals/helium/helium.ru.md) · перевод с английского · 20 мин · [оригинал](../../_documents/originals/helium/helium.original.md)
<!-- /read -->

Google 18 декабря 2026 года выпустила Gemini Helium, быструю модель для массовой работы и роли помощника при старших моделях. Она набирает больше, чем Hydrogen месячной давности, при меньшем расходе. С 23 декабря есть отдельный вариант для защитников.

## Что произошло

[Анонс](../../_documents/originals/helium/helium.ru.md) ставит [Helium](../../_llms/api--gemini-helium/index.md) на место [Hydrogen](../../_llms/api--gemini-4-hydrogen/index.md). Главное применение — параллельные помощники: старшая Neon раздаёт поручения, двадцать пять Helium ищут ошибки в игре, Neon разбирает отчёты.

Модель открыта всем, включая бесплатных пользователей приложения Gemini. Разработчикам вернули минимальный уровень размышлений для простых запросов.

Защитники из программы Fairwind получили свою версию. Она исправляет уязвимости почти так же, как Neon, вдвое дешевле.

## Цифры и условия

Цена: $1,50 за миллион входных токенов и $7,50 за выходные. Контекст — миллион токенов.

| Тест | Helium | Hydrogen | [GPT-6.1 Terra](../../_llms/api--gpt-6.1-terra/index.md) | [Sonnet 5.5](../../_llms/api--claude-sonnet-5.5/index.md) |
| --- | ---: | ---: | ---: | ---: |
| Индекс Artificial Analysis | 55 | 50 | 47 | 52 |
| AutomationBench v1.5 | 52,0% | 44,0% | 24,0% | 35,0% |
| Terminal-Bench 4.1 | 60,0% | 59,7% | 53,3% | 63,9% |
| Поиск ошибок в проекте, SWE-sweep | 9,1% | 5,3% | 6,2% | 6,1% |
| Скрытые команды, успех атаки | 1,3% | 3,7% | 9,0% | 3,1% |

Усилие решает всё. На SWE-sweep среднее даёт около 2,3% примерно за $1,5, а максимальное 9,1% примерно за $10,5. Это всё равно дешевле соседей: лучший результат Sonnet, 6,1%, обходится примерно в $130. Цены и 2,3% сняты на глаз с графика, в тексте Google их нет.

Поведение тоже улучшилось: углы модель срезает в 1,2% задач против 3,2% у Hydrogen, а лишнего, о чём не просили, делает вдвое меньше.

## Границы доказанного

Таблицу составила Google. На Terminal-Bench Sonnet впереди, а прирост к Hydrogen там 0,3 пункта, то есть его почти нет.

SWE-sweep показывает и другое: даже лучшая модель находит и чинит меньше десятой части ошибок. С родной обвязкой Google и помощниками выходит 18,9%, но соседей с ней не проверяли.

«На 40% реже откатывают правки» — внутренние данные без размера выборки.

Рассказ о безопасности короткий, а подробный отчёт пока не разобран в книге. По биологии и киберзащите Google сама ставит Helium близко к старшей Argon.

## Что проверить

- Замените Hydrogen на Helium и прогоните свои задачи на среднем усилии. Обещана экономия 20–30%.
- Решите заранее, каким задачам разрешён максимальный уровень. Он дороже в семь раз.
- Для длинной работы в терминале сравните с Sonnet 5.5.
- Когда помощников много, считайте цену всей группы и проверьте, кто сверяет их отчёты.
- Попробуйте скрытую команду в файле. 1,3% за 15 попыток — это не ноль, если попыток тысячи.

## Связанные материалы

- [Gemini 4 Hydrogen обошла старшую Argon в сводном индексе и открыта всем, но чаще отказывает без причины](hydrogen.md)
- [Gemini 4 Neon почти догнала старшую модель за меньшую цену, но половину успеха делает обвязка](neon.md)
- [GPT-6.1 Terra вдвое дешевле Sol за токен, но сложный код у Sol выходит дешевле](gpt61-terra.md)
- [Claude Sonnet 5.5 обгоняет Opus, но только на самом дорогом уровне рассуждений](sonnet55.md)
- [Claude Haiku 5.5 берёт за короткие запросы вдесятеро меньше, но для сложного кода Sonnet выгоднее](haiku55.md)
- [Как Google оценивает результат применения ИИ в защитной разработке](titanium.md)

## Источники

- [Google DeepMind](../../_sources/helium.md) · [Google выпустила Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

<!-- local-sources -->
## Локальные копии источников

- [Google выпустила Gemini Helium](../../_documents/originals/helium/helium.original.md) · Снимок страницы · [Перевод](../../_documents/originals/helium/helium.ru.md) · [blog.google](../../_sources/blog.google.md)
<!-- /local-sources -->
