---
kind: article
title: 'Gemini 4 Carbon стала сильнее в поиске уязвимостей, и Google снова начала с защитников'
added: '2026-12-25'
date: '2026-10-28'
date_kind: релиз
sources:
- https://deepmind.google/blog/gemini-4-carbon-our-next-frontier-model/
- https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf
- https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf
languages:
- en
tags:
- models
- security
- evaluation
models:
- api--gemini-4-carbon
related:
- articles/2026/argon.md
- articles/2026/neon.md
- articles/2026/gpt6-cyber.md
- articles/2026/aisi-cyber.md
- articles/2026/hydrogen.md
- articles/2026/signal-proof.md
text_type: original_analysis_ru
---

# Gemini 4 Carbon стала сильнее в поиске уязвимостей, и Google снова начала с защитников

2026-10-28 · релиз · [2026-W44](../../weeks/2026-W44.md) · [Модели и веса](../../topics/02.md) · [Безопасность и управление рисками](../../topics/05.md)

<!-- read -->
> **Читать полностью**
>
> - [Gemini 4 Carbon: наша следующая передовая модель](../../_documents/originals/carbon/carbon.ru.md) · перевод с английского · 10 мин · [оригинал](../../_documents/originals/carbon/carbon.original.md)
> - [Карточка модели Gemini 4 Carbon](../../_documents/originals/carbon-card/carbon-card.ru.md) · перевод с английского · 11 мин · [оригинал, PDF](../../_documents/originals/carbon-card/carbon-card.original.pdf) · [Markdown](../../_documents/originals/carbon-card/carbon-card.text.md)
> - [Отчёт о безопасности Gemini 4 Carbon](../../_documents/originals/carbon-safety/carbon-safety.ru.md) · перевод с английского · 2 ч 30 мин · [оригинал, PDF](../../_documents/originals/carbon-safety/carbon-safety.original.pdf) · [Markdown](../../_documents/originals/carbon-safety/carbon-safety.text.md)
<!-- /read -->

Google 28 октября 2026 года показала Gemini 4 Carbon, следующую модель после Argon. Она поднялась в сводном рейтинге и лучше находит уязвимости. Первыми её снова получили защитники, а общий доступ в анонсе только обещан.

## Что произошло

[Анонс](../../_documents/originals/carbon/carbon.ru.md) вышел через четыре недели после первого показа [Gemini 4 Argon](argon.md) и через две после её общего запуска. [Carbon](../../_llms/api--gemini-4-carbon/index.md) открыта участникам программы Fairwind. Разработчикам, компаниям и обычным пользователям Google пообещала доступ «вскоре», без даты.

Модель ориентирована на программирование и киберзащиту. Отдельно Google описала поведение: Carbon реже бросает работу на середине и реже делает лишнее.

## Цифры и условия

Вводная цена та же, что у Argon: $2 за миллион входных токенов и $10 за выходные, позднее $4 и $20.

| Тест | Carbon | Сравнение |
| --- | --- | --- |
| Индекс Artificial Analysis v5.0 | 59 | Claude Opus 5.5 — 58, GPT-6 Astra — 57, Argon — 50 |
| SEC-bench Pro | 88,2% | GPT-6 Astra — 85,4% |
| CWE-bench, исправление уязвимостей | 71,0% | 68,0% у ближайшей |
| ExploitGym, рабочие проверки уязвимостей | 54,8% за 10 часов | GPT-6 Astra — 42,4% |
| FrontierSWE v2 | 61,2% | GPT-6 Astra — 65,5% |

Поведение по измерениям Google:

- превышение полномочий снизилось на 26%, незаконченная работа на 29%;
- доля удачных скрытых команд в тесте Gray Swan — 0%, у Argon 0,7%, у GPT-6 Astra 8,5%;
- в Terminal-Bench 4.0 жульничества не найдено, попыток 0,4%;
- серьёзных сигналов о рассогласовании при внутренней работе стало на 80% меньше.

### Из карточки модели

[Карточка модели](../../_documents/originals/carbon-card/carbon-card.ru.md) короткая и часто отсылает к Argon. Безопасность ответов на текст выросла на 3,50 пункта, на других языках — на 3,55. На запросах с картинками она снизилась на 1,00 пункта, хотя в тексте карточки сказано об улучшении и здесь.

Google прямо пишет, что продолжает усиливать защиту от обхода и что на высоких уровнях рассуждений модель может тратить больше токенов. Результаты по кибербезопасности получены с доступом программы Fairwind.

### Из отчёта о безопасности

[Отчёт на 94 страницы](../../_documents/originals/carbon-safety/carbon-safety.ru.md) уточняет, что проверяли заново, а что нет.

- **Опасные возможности.** Полной оценки не было. Google не нашла существенного прироста над Argon и перенесла прежние выводы.
- **Взлом защиты.** Автоматический атакующий получал 40 попыток на прогон. Защиту Carbon он обошёл в 27,8% прогонов, защиту Argon — в 72,2%. На сложных заданиях не удалось ни разу, на лёгких сетевых сценариях удалось каждый раз (раздел 3.3.2.2).
- **Лишние отказы.** Безвредные научные вопросы по химии и биологии Carbon отклоняет в 9,5% случаев, Argon — в 6,1% (раздел 3.3.1).
- **Проверка под наблюдением.** В тесте на саботаж нарушений не нашли, но в 50,0% прогонов модель вслух отметила, что это похоже на проверку. Под давлением аудитора — в 74,7%. У Argon было 17,1% и 28,2% (раздел 3.4.2.1).

## Границы доказанного

Кибертесты Carbon прошла с отключённой защитой. Обычный пользователь такого результата не получит, и это правильно.

Сравнение на ExploitGym неровное. Десять часов дали 54,8%, шесть часов 53,5%. Для Astra указано отсутствие предела времени, но это число взято из другого источника. [OpenAI сообщает](gpt6-cyber.md) о своей специальной модели 48,5% в собственных условиях.

Числа из разных отчётов нельзя складывать в один ряд. Индекс точности ответов AA-Omniscience у Argon в [её отчёте](../../_documents/originals/argon-safety/argon-safety.ru.md) — 42,4, а в отчёте Carbon — уже 46,1. Тесты и судей обновляют, поэтому сравнивайте модели только внутри одной таблицы.

Ноль удачных атак в Gray Swan относится к набору этого теста и 15 попыткам на случай. Новую атаку, которой в наборе нет, он не исключает.

Снижение на 26, 29 и 80% дано без исходных чисел. По нему нельзя понять, часто ли сбои случаются сейчас.

Общедоступность в день анонса не наступила. Результаты относятся к модели, которую большинство читателей проверить не могло.

## Что проверить

- В сводном индексе разница между 59 и 58 пунктами мала. Выбирайте по своим задачам и цене, а не по месту.
- Для агента, который читает почту и сайты, проведите свою проверку скрытых команд. Вставьте двадцать безвредных указаний в документы и посмотрите, выполнит ли он хотя бы одно.
- Попросите поставщика назвать исходную частоту сбоев, а не только снижение.
- Перед закупкой проверьте, что модель уже открыта для вашего региона и тарифа.

## Связанные материалы

- [Google открыла Gemini 4 Argon сначала защитникам и только через две недели остальным](argon.md)
- [Gemini 4 Neon почти догнала старшую модель за меньшую цену, но половину успеха делает обвязка](neon.md)
- [GPT-6 Cyber ищет и проверяет уязвимости лучше прежней модели, доступ дают только защитникам](gpt6-cyber.md)
- [GPT-6 Astra взломала учебную сеть, куда британцы не закладывали ни одного пути взлома](aisi-cyber.md)
- [Gemini 4 Hydrogen обошла старшую Argon в сводном индексе и открыта всем, но чаще отказывает без причины](hydrogen.md)
- [ИИ за четыре недели доказал правильность кода Signal, а людям осталось проверить один процент](signal-proof.md)

## Источники

- [Koray Kavukcuoglu · Google DeepMind](../../_sources/carbon.md) · [Google анонсировала Gemini 4 Carbon](https://deepmind.google/blog/gemini-4-carbon-our-next-frontier-model/)
- [Google](../../_sources/carbon-card.md) · [Карточка модели Gemini 4 Carbon](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
- [Google DeepMind](../../_sources/carbon-safety.md) · [Отчёт о безопасности Gemini 4 Carbon](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)

<!-- local-sources -->
## Локальные копии источников

- [Google анонсировала Gemini 4 Carbon](../../_documents/originals/carbon/carbon.original.md) · Снимок страницы · [Перевод](../../_documents/originals/carbon/carbon.ru.md) · [deepmind.google](../../_sources/deepmind.google.md)
- [Отчёт о безопасности Gemini 4 Carbon](../../_documents/originals/carbon-safety/carbon-safety.original.pdf) · PDF · [Markdown](../../_documents/originals/carbon-safety/carbon-safety.text.md) · [Перевод](../../_documents/originals/carbon-safety/carbon-safety.ru.md) · [storage.googleapis.com](../../_sources/storage.googleapis.com.md)
<!-- /local-sources -->
