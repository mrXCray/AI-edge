---
kind: article
title: 'Gemini 4 Neon почти догнала старшую модель за меньшую цену, но половину успеха делает обвязка'
added: '2026-12-25'
date: '2026-11-18'
date_kind: релиз
sources:
- https://deepmind.google/blog/introducing-gemini-4-neon/
- https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf
languages:
- en
tags:
- models
- api
- evaluation
- economics
models:
- api--gemini-4-neon
- api--gemini-4-carbon
related:
- articles/2026/carbon.md
- articles/2026/argon.md
- articles/2026/gpt62.md
- articles/2026/pplx-harness.md
- articles/2026/gpt63.md
text_type: original_analysis_ru
---

# Gemini 4 Neon почти догнала старшую модель за меньшую цену, но половину успеха делает обвязка

2026-11-18 · релиз · [2026-W47](../../weeks/2026-W47.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Представляем Gemini 4 Neon](../../_documents/originals/neon/neon.ru.md) · перевод с английского · 19 мин · [оригинал](../../_documents/originals/neon/neon.original.md)
> - [Карточка модели Gemini 4 Neon](../../_documents/originals/neon-card/neon-card.ru.md) · перевод с английского · 12 мин · [оригинал, PDF](../../_documents/originals/neon-card/neon-card.original.pdf) · [Markdown](../../_documents/originals/neon-card/neon-card.text.md)
<!-- /read -->

Google 18 ноября 2026 года выпустила Gemini 4 Neon и сразу открыла её разработчикам и подписчикам. Модель дешевле Carbon и обходит её в сводном индексе. Один из тестов показывает, как сильно результат зависит от программы вокруг модели.

## Что произошло

[Анонс](../../_documents/originals/neon/neon.ru.md) ставит [Neon](../../_llms/api--gemini-4-neon/index.md) между старшей [Carbon](../../_llms/api--gemini-4-carbon/index.md) и младшей Hydrogen. Она рассчитана на ежедневную работу с кодом и долгие поручения агентам. Доступна в Gemini API, корпоративной платформе, Antigravity и приложении Gemini по подпискам Pro и Ultra.

23 ноября страницу обновили. В книге сохранена редакция с этим изменением.

## Цифры и условия

Вход стоит $3 за миллион токенов, выход $15, чтение из кэша $0,15. Цена одинакова при контексте до миллиона токенов.

| Тест | Neon | Сравнение |
| --- | --- | --- |
| Индекс Artificial Analysis v5.0.1 | 61 | третье место, Carbon — 60 |
| AutomationBench | 56,3% | первое место |
| CursorBench 4.1 | 65,4% | — |
| FrontierCode 2.0 | 46,2% | Claude Opus 5.5 — 47,3% |
| Terminal-Bench 4.1 | 65,2% | Claude Opus 5.5 — 65,8% |
| Terminal-Bench-Science | 70,5% | — |

На SWE-sweep модель решила 39,0% задач в собственной программе Google Antigravity и 12,8% в простой обвязке mini-SWE. Разница втрое.

По безопасности Google приводит 0,09% рассогласованных действий агентов, 99,2% прохождения проверки честности и 2,45% срезанных углов в программировании.

Клиент Glean сообщает, что Neon работает втрое быстрее Carbon и стоит 60% её цены.

### Из карточки модели

Из [карточки модели](../../_documents/originals/neon-card/neon-card.ru.md) видно, что полную проверку опасных возможностей Neon не проходила. Google сочла прирост над Argon недостаточным и перенесла прежние выводы. По биологии и кибербезопасности критический уровень по-прежнему не исключён.

Необоснованных отказов на 3,00 пункта меньше, чем у младшей Gemini 4 Hydrogen, безопасность ответов почти та же.

Полный отчёт о безопасности на 74 страницы [сохранён](../../_sources/neon-safety.md) на английском.

## Границы доказанного

Результат 39,0% получила не модель сама по себе, а модель вместе с Antigravity. Если вы подключаете Neon к своей программе, ближе к вам может оказаться 12,8%. То же верно для конкурентов: сравнивать стоит одинаковые обвязки. Похожий вывод дал [опыт Perplexity](pplx-harness.md).

Измерения безопасности проведены Google. Показатель 0,09% зависит от набора заданий, который не опубликован в анонсе.

Меньшая доля выдуманных фактов подтверждена внутренним тестом и только среди моделей Google. Сравнения с другими компаниями здесь нет.

Первое место в индексе и на отдельных тестах держится недолго. Уже [в декабре](gpt63.md) таблицы изменились.

## Что проверить

- Испытывайте модель в той программе, где она будет работать. Запишите версию обвязки, инструменты и предел шагов вместе с результатом.
- Сравните Neon и Carbon на двадцати задачах. Если принятых решений столько же, старшая модель не окупается.
- Посчитайте отказы. Google сообщает о 1,98% отклонённых задач в Terminal-Bench, у команды безопасности доля может быть выше.
- Долгим поручениям задайте предел расхода. Дешёвый токен не спасает, если агент ходит по кругу.

## Связанные материалы

- [Gemini 4 Carbon стала сильнее в поиске уязвимостей, и Google снова начала с защитников](carbon.md)
- [Google открыла Gemini 4 Argon сначала защитникам и только через две недели остальным](argon.md)
- [GPT-6.2 Astra подешевела и впервые отнесена к моделям, которые заметно ускоряют разработку ИИ](gpt62.md)
- [Perplexity сократила набор инструментов агента втрое и снизила расход токенов](pplx-harness.md)
- [GPT-6.3 Astra работает часами и чаще идёт дальше, чем её просили](gpt63.md)

## Источники

- [Koray Kavukcuoglu · Google DeepMind](../../_sources/neon.md) · [Google выпустила Gemini 4 Neon](https://deepmind.google/blog/introducing-gemini-4-neon/)
- [Google](../../_sources/neon-card.md) · [Карточка модели Gemini 4 Neon](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)

<!-- local-sources -->
## Локальные копии источников

- [Google выпустила Gemini 4 Neon](../../_documents/originals/neon/neon.original.md) · Снимок страницы · [Перевод](../../_documents/originals/neon/neon.ru.md) · [deepmind.google](../../_sources/deepmind.google.md)
<!-- /local-sources -->
