---
kind: article
title: 'Muse Glimmer 1.5 помещается в одну видеокарту вместе с длинным контекстом'
added: '2026-12-23'
date: '2026-12-18'
date_kind: релиз
sources:
- https://research.meta.ai/blog/muse-glimmer-1-5
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
languages:
- en
tags:
- models
- weights
- inference
- multimodal
models:
- meta-models--muse-glimmer-1.5-30b
- meta-models--muse-glimmer-1.5-30b-nvfp4
- meta-models--muse-glimmer-1.5-30b-int4
related:
- articles/2026/qwen.md
- articles/2026/mistral.md
- articles/2026/chip.md
text_type: original_analysis_ru
---

# Muse Glimmer 1.5 помещается в одну видеокарту вместе с длинным контекстом

2026-12-18 · релиз · [2026-W51](../../weeks/2026-W51.md) · [Модели и веса](../../topics/02.md) · [Исследования и оборудование](../../topics/01.md)

<!-- read -->
> **Читать полностью**
>
> - [Muse Glimmer 1.5: новый рубеж для локальных агентных моделей](../../_documents/originals/glimmer15/glimmer15.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/glimmer15/glimmer15.original.md)
> - [Карточка модели Muse Glimmer 1.5](../../_documents/originals/glimmer15-card/glimmer15-card.ru.md) · перевод с английского · 15 мин · [оригинал](../../_documents/originals/glimmer15-card/glimmer15-card.original.md)
<!-- /read -->

Meta 18 декабря 2026 года открыла веса Muse Glimmer 1.5, плотной модели на 30 млрд параметров для локальных агентов. Сжатая версия вместе с кэшем на миллион токенов занимает около 22 ГиБ, то есть почти целиком укладывается в видеокарту на 24 ГБ. Для личного применения это самый доступный из декабрьских релизов: лицензия Apache 2.0, готовый пакет запуска и поддержка Mac.

## Что произошло

[Анонс Meta](../../_documents/originals/glimmer15/glimmer15.ru.md) описывает модель, которая принимает текст, изображения и видео, отвечает текстом и вызывает инструменты. Архитектура та же, что у версии 1.0, выросли навыки агента и программирования. Вместе с полными весами вышли две четырёхбитные версии и ускоритель генерации DFlash-2. Пакет muse-inference поднимает локальный сервер, к которому подключаются обычные программы.

В книге есть карточки [полной версии](../../_llms/meta-models--muse-glimmer-1.5-30b/index.md), [NVFP4](../../_llms/meta-models--muse-glimmer-1.5-30b-nvfp4/index.md) для новых карт NVIDIA и [INT4](../../_llms/meta-models--muse-glimmer-1.5-30b-int4/index.md) для Mac, AMD, Intel и старых карт NVIDIA.

## Цифры и условия

Память на веса и кэш в миллион токенов: 22,1 ГиБ у INT4 и 21,8 ГиБ у NVFP4. К ним добавляются рабочие буферы на 2,5–3,5 ГиБ, поэтому на карте с 24 ГиБ Meta обещает 512 тыс. токенов или миллион с выгрузкой зрительного модуля на процессор. Потеря качества от сжатия по 16 тестам составила 2,0% и 1,3% ([анонс, таблица квантования](../../_documents/originals/glimmer15/glimmer15.ru.md)).

Скорость генерации на запросе в 32 тыс. токенов: RTX 5090 выдаёт 226,7 токена в секунду в NVFP4, Apple M5 Max 49,8. Это замеры с ускорителем DFlash-2 и одним пользователем. Без него генерация должна идти медленнее.

Из таблицы тестов анонса, версия 1.5 с усилием xhigh:

| Тест | Glimmer 1.5 | Glimmer 1.0 | Qwen4-35B-A3B |
| --- | ---: | ---: | ---: |
| DeepSWE v1.1 | 74,1 | 4,4 | 63,0 |
| Terminal-Bench 4.1 | 34,9 | 0,5 | 21,2 |
| AutomationBench | 65,0 | 6,8 | 57,9 |
| AA-Omniscience v1.1 | −5,9 | −32,0 | 2,0 |

Индекс Artificial Analysis v5.0.2 вырос с 6 до 34, но и токенов на его прохождение ушло больше: 88,65 млн против 39,5 млн у версии 1.0 с усилием high.

## Границы доказанного

Строки с пометкой AA взяты у Artificial Analysis, остальное измерила сама Meta. На графике токенов видно, что выше 34 стоят Kimi K3.1 Pro (47), DeepSeek V4.1 Flash (41) и [Ergo](ergo.md) (38), но это модели в сотни миллиардов и триллион параметров. Среди моделей, которые Meta поставила рядом по размеру, Glimmer 1.5 впереди почти везде. Исключения видны в той же таблице: ScreenSpot Pro лучше проходит Inkling 2 Mini, а знание фактов лучше у [Qwen4-35B-A3B](qwen.md).

Отрицательное значение AA-Omniscience по устройству этого индекса означает, что неверных ответов больше, чем верных. Для вопросов на знание фактов модели нужен поиск. Знания заканчиваются 28 февраля 2026 года, звук на вход не принимается ([карточка модели](../../_documents/originals/glimmer15-card/glimmer15-card.ru.md)).

Отказы на вредоносные запросы, 98,3% на внутреннем наборе и 95,8% на трёх открытых, измерены на исходных весах. После публикации их можно дообучить: в каталоге книги уже есть производные версии с пометкой uncensored.

## Что проверить

**Личный запуск.** Поставьте INT4 на свой Mac или NVFP4 на RTX 50-й серии и дайте модели документ на 200 тыс. токенов. Замерьте время до первого слова и расход памяти. Затем отключите DFlash-2 и сравните скорость.

**Разработка.** Прогоните 30 своих задач на Glimmer 1.5 и Qwen4-35B-A3B в одной обвязке. Преимущество на DeepSWE в 11 пунктов должно быть видно. Если его нет, выбирайте по скорости.

**Поиск фактов.** Задайте 50 вопросов по своей области без доступа к интернету и посчитайте выдуманные ответы. По тесту Omniscience их будет много.

## Связанные материалы

- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)
- [Mistral 5 Nano и Flash требуют разной инфраструктуры](mistral.md)
- [Чиплеты TUM для локального инференса без облака](chip.md)

## Источники

- [Meta Superintelligence Labs](../../_sources/glimmer15.md) · [Muse Glimmer 1.5: Meta выпустила локальную модель для агентов](https://research.meta.ai/blog/muse-glimmer-1-5)
- [Meta Superintelligence Labs](../../_sources/glimmer15-card.md) · [Карточка модели Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)

<!-- local-sources -->
## Локальные копии источников

- [Muse Glimmer 1.5: Meta выпустила локальную модель для агентов](../../_documents/originals/glimmer15/glimmer15.original.md) · Снимок страницы · [Перевод](../../_documents/originals/glimmer15/glimmer15.ru.md) · [research.meta.ai](../../_sources/research.meta.ai.md)
- [Карточка модели Muse Glimmer 1.5](../../_documents/originals/glimmer15-card/glimmer15-card.original.md) · MD · [Перевод](../../_documents/originals/glimmer15-card/glimmer15-card.ru.md) · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
