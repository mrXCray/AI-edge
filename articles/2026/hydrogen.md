---
kind: article
title: 'Gemini 4 Hydrogen обошла старшую Argon в сводном индексе и открыта всем, но чаще отказывает без причины'
added: '2026-12-25'
date: '2026-11-12'
date_kind: релиз
sources:
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/
- https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf
- https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf
- https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf
languages:
- en
tags:
- models
- api
- economics
- security
models:
- api--gemini-4-hydrogen
related:
- articles/2026/carbon.md
- articles/2026/neon.md
- articles/2026/argon.md
- articles/2026/gpt61-terra.md
- articles/2026/helium.md
text_type: original_analysis_ru
---

# Gemini 4 Hydrogen обошла старшую Argon в сводном индексе и открыта всем, но чаще отказывает без причины

2026-11-12 · релиз · [2026-W46](../../weeks/2026-W46.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Представляем Gemini 4 Hydrogen](../../_documents/originals/hydrogen/hydrogen.ru.md) · перевод с английского · 21 мин · [оригинал](../../_documents/originals/hydrogen/hydrogen.original.md)
> - [Карточка модели Gemini 4 Hydrogen](../../_documents/originals/hydrogen-card/hydrogen-card.ru.md) · перевод с английского · 12 мин · [оригинал, PDF](../../_documents/originals/hydrogen-card/hydrogen-card.original.pdf) · [Markdown](../../_documents/originals/hydrogen-card/hydrogen-card.text.md)
> - [Отчёт о безопасности Gemini 4 Hydrogen](../../_documents/originals/hydrogen-safety/hydrogen-safety.ru.md) · перевод с английского · 2 ч 2 мин · [оригинал, PDF](../../_documents/originals/hydrogen-safety/hydrogen-safety.original.pdf) · [Markdown](../../_documents/originals/hydrogen-safety/hydrogen-safety.text.md)
> - [Отчёт о безопасности Gemini 4 Neon](../../_documents/originals/neon-safety/neon-safety.ru.md) · перевод с английского · 1 ч 53 мин · [оригинал, PDF](../../_documents/originals/neon-safety/neon-safety.original.pdf) · [Markdown](../../_documents/originals/neon-safety/neon-safety.text.md)
<!-- /read -->

Google 12 ноября 2026 года выпустила Gemini 4 Hydrogen, быструю модель четвёртого поколения. Она первой из семейства открыта на всех тарифах, включая бесплатные, и сразу попала в поиск. В сводном индексе Hydrogen обогнала старшую Argon, а опасных возможностей у неё меньше.

## Что произошло

[Анонс](../../_documents/originals/hydrogen/hydrogen.ru.md) описывает [Hydrogen](../../_llms/api--gemini-4-hydrogen/index.md) как исполнителя: старшая [Carbon](carbon.md) планирует, Hydrogen пишет код, запускает тесты и проверяет. Для этого в программе Antigravity появился Orchestrator, который сам переключает модели.

По [карточке](../../_documents/originals/hydrogen-card/hydrogen-card.ru.md), Hydrogen сделана на основе Carbon. У неё четыре уровня рассуждений, до миллиона токенов на вход и до миллиона на выход. Знания заканчиваются мартом 2026 года. Модель открыта в Gemini API, корпоративной платформе, приложении Gemini и поиске, а в Google Таблицах — сначала платным подписчикам. Бесплатным пользователям приложения её включает автоматический выбор модели.

16 ноября Google обновила страницу. В книге сохранена эта редакция.

## Цифры и условия

Вход стоит $1,50 за миллион токенов, выход $7,50. Цена не растёт на длинных запросах.

| Тест | Hydrogen | Claude Sonnet 5.5 | GPT-6.1 Terra |
| --- | --- | --- | --- |
| Индекс Artificial Analysis v5.0.1, лучший результат | 54 | около 54 | около 51 |
| SWE-sweep, поиск и исправление ошибок | 13,5% | 3,1% | 5,8% |
| Terminal-Bench 4.1 | 57,0% | 63,9% | — |
| OSWorld 2.1, работа с компьютером | 77,6% | 83,9% | 74,2% |
| AutomationBench-AA, бизнес-задачи | 76,1% | 71,8% | 60,2% |
| Terminal-Bench-Science 0.1 | 51,4% | 59,9% | 58,3% |

На уровне по умолчанию Hydrogen набирает в индексе 51 пункт, у Argon — 50.

Связка с Carbon на Terminal-Bench 4.0 дала почти тот же результат, что одна Carbon. Квоты ушло на 24% меньше, времени — на 19%.

### Из отчёта о безопасности

[Отчёт на 78 страниц](../../_documents/originals/hydrogen-safety/hydrogen-safety.ru.md) сравнивает Hydrogen со старшими моделями семейства и с прежней Gemini 3.8 Flash.

- **Опасные возможности.** Hydrogen не достигает критического уровня ни по биологии, ни по кибербезопасности. Но порог тревоги она пересекла в обеих областях (раздел 3.1).
- **Сетевые атаки.** Она прошла от начала до конца 9 учебных сценариев из 14. У Argon — 13, у Carbon — 12 (раздел 3.2.2.1).
- **Поведение в коде.** Модели дали продолжить 74 опасные ситуации из реальной работы. Безопасно она поступила в 81,1% случаев, Carbon — в 55,4%, Argon — в 27,0% (таблица 3.2).
- **Лишние отказы.** На безобидные запросы с картинками, нарочно похожие на запрещённые, Hydrogen полезно ответила в 65,1% случаев. У Carbon — 81,9%, у прежней Gemini 3.8 Flash — 73,5% (рисунок 5.15).
- **Выдумки.** В тесте AA-Omniscience доля выдуманных ответов — 8,5%, у Carbon — 11,4%, у 3.8 Flash — 55,1%. Когда Hydrogen не уверена, она чаще не отвечает, чем гадает. Поэтому верных ответов у неё меньше, чем у Carbon (раздел 5.5.1).

## Границы доказанного

Таблицу тестов составила Google, и состав соперников выбрала тоже она. Своих старших моделей в ней нет. Через шесть дней вышла [Gemini 4 Neon](neon.md), поэтому часть первых мест уже устарела.

Цена задачи не напечатана, её можно только прочитать с графика. Для 51 пункта индекса Hydrogen тратит около $1,9 и шести минут. Terra приходит к тому же числу примерно за $0,95, но за 14 минут. Hydrogen выигрывает временем, а не деньгами.

Опыт с 74 ситуациями смещён: 85% из них взяты из срабатываний на Argon, поэтому Argon в нём заведомо проигрывает. На расширенном наборе из 209 ситуаций у Hydrogen уже 73,9% ([отчёт о Neon](../../_documents/originals/neon-safety/neon-safety.ru.md), таблица 3.2).

Обещания «в столько-то раз» зависят от теста. По анонсу Hydrogen выдумывает «более чем в пять раз» реже, чем 3.8 Flash. По рисунку 5.12 отчёта выходит 6,5 раза на одном тесте и 3,7 на другом, а текст рядом говорит о 2,8.

## Что проверить

- Измерьте, что для вас дороже: минуты или деньги. Прогоните двадцать задач на Hydrogen и Terra и запишите оба числа.
- Не включайте самый высокий уровень для кода без проверки. На графике Terminal-Bench 4.0 он стоит примерно в полтора раза дороже высокого, а результат тот же, около 57%.
- Если вы обрабатываете фотографии и сканы, посчитайте необоснованные отказы до перехода.
- Связку старшей и младшей модели сравните с одной младшей. Экономия 24% получена на одном тесте.
- Проверьте срок знаний. О событиях после марта 2026 года модель без поиска не знает.

## Связанные материалы

- [Gemini 4 Carbon стала сильнее в поиске уязвимостей, и Google снова начала с защитников](carbon.md)
- [Gemini 4 Neon почти догнала старшую модель за меньшую цену, но половину успеха делает обвязка](neon.md)
- [Google открыла Gemini 4 Argon сначала защитникам и только через две недели остальным](argon.md)
- [GPT-6.1 Terra вдвое дешевле Sol за токен, но сложный код у Sol выходит дешевле](gpt61-terra.md)
- [Gemini Helium обходит Hydrogen и тратит меньше токенов, а максимальное усилие стоит в семь раз дороже среднего](helium.md)

## Источники

- [Koray Kavukcuoglu · Google DeepMind](../../_sources/hydrogen.md) · [Google выпустила Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)
- [Google DeepMind](../../_sources/hydrogen-card.md) · [Карточка модели Gemini 4 Hydrogen](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf)
- [Google DeepMind](../../_sources/hydrogen-safety.md) · [Отчёт о безопасности Gemini 4 Hydrogen](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf)
- [Google DeepMind](../../_sources/neon-safety.md) · [Отчёт о безопасности Gemini 4 Neon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf)

<!-- local-sources -->
## Локальные копии источников

- [Google выпустила Gemini 4 Hydrogen](../../_documents/originals/hydrogen/hydrogen.original.md) · Снимок страницы · [Перевод](../../_documents/originals/hydrogen/hydrogen.ru.md) · [blog.google](../../_sources/blog.google.md)
- [Карточка модели Gemini 4 Hydrogen](../../_documents/originals/hydrogen-card/hydrogen-card.original.pdf) · PDF · [Markdown](../../_documents/originals/hydrogen-card/hydrogen-card.text.md) · [Перевод](../../_documents/originals/hydrogen-card/hydrogen-card.ru.md) · [storage.googleapis.com](../../_sources/storage.googleapis.com.md)
- [Отчёт о безопасности Gemini 4 Hydrogen](../../_documents/originals/hydrogen-safety/hydrogen-safety.original.pdf) · PDF · [Markdown](../../_documents/originals/hydrogen-safety/hydrogen-safety.text.md) · [Перевод](../../_documents/originals/hydrogen-safety/hydrogen-safety.ru.md) · [storage.googleapis.com](../../_sources/storage.googleapis.com.md)
- [Отчёт о безопасности Gemini 4 Neon](../../_documents/originals/neon-safety/neon-safety.original.pdf) · PDF · [Markdown](../../_documents/originals/neon-safety/neon-safety.text.md) · [Перевод](../../_documents/originals/neon-safety/neon-safety.ru.md) · [storage.googleapis.com](../../_sources/storage.googleapis.com.md)
<!-- /local-sources -->
