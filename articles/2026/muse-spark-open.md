---
kind: article
title: 'Meta открыла веса Muse Spark, но запустить модель смогут немногие'
added: '2026-12-23'
date: '2026-10-15'
date_kind: релиз весов
sources:
- https://research.meta.ai/blog/muse-spark-open
- https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- https://research.meta.ai/blog/muse-glimmer-1-5
languages:
- en
tags:
- models
- weights
- multimodal
- hardware
models:
- meta-models--muse-spark-open-816b-a42b
related:
- articles/2026/muse-glimmer.md
- articles/2026/mistral-weights.md
- articles/2026/flash1017.md
text_type: original_analysis_ru
---

# Meta открыла веса Muse Spark, но запустить модель смогут немногие

2026-10-15 · релиз весов · [2026-W42](../../weeks/2026-W42.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [Представляем Muse Spark Open, самую способную на сегодня американскую модель с открытыми весами](../../_documents/originals/spark-open/spark-open.ru.md) · перевод с английского · 4 мин · [оригинал](../../_documents/originals/spark-open/spark-open.original.md)
> - [Карточка модели Muse Spark Open](../../_documents/originals/spark-open-card/spark-open-card.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/spark-open-card/spark-open-card.original.md)
> - [Muse Glimmer 1.5: новый рубеж для локальных агентных моделей](../../_documents/originals/glimmer15/glimmer15.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/glimmer15/glimmer15.original.md)
<!-- /read -->

Meta 15 октября 2026 года открыла веса Muse Spark Open и назвала её самой способной американской моделью с открытыми весами. В ней 816 млрд параметров и миллион токенов контекста. Сжатой версии нужно не меньше 700 ГБ видеопамяти. Meta предлагает и необычный домашний вариант: два Mac Studio, соединённые вместе.

## Что произошло

[Анонс Meta](../../_documents/originals/spark-open/spark-open.ru.md) описывает смесь экспертов, где на токен работают 42 млрд параметров. Модель понимает изображения и видео, рассчитана на программирование и длинные задачи. Её сразу поддержали SGLang, vLLM, MLX и llama.cpp, а в аренду предложили Together AI, Fireworks, Groq и другие.

Файлы на Hugging Face выдают после запроса и принятия условий, [карточка](../../_documents/originals/spark-open-card/spark-open-card.ru.md) открыта всем. В книге есть [карточка модели](../../_llms/meta-models--muse-spark-open-816b-a42b/index.md).

## Цифры и условия

Память по карточке: не меньше 700 ГБ для версии NVFP4 и 2 ТБ для полной точности. У одного Mac Studio с M5 Ultra графическому процессору доступно до 512 ГБ, поэтому нужны два. Скорость генерации на них Meta не назвала.

Из таблицы карточки, усилие xhigh:

| Тест | Muse Spark Open | Лучший в таблице |
| --- | ---: | --- |
| Индекс Artificial Analysis | 39 | GLM 5.3, 45 |
| MCP-Atlas, вызов инструментов | 89,2 | Muse Spark Open |
| AA Omniscience, знание фактов | 25 | Muse Spark Open |
| DeepSWE 1.1 | 60 | Kimi K3, 68 |
| Terminal-Bench 2.1 | 76,4 | Kimi K3, 85,0 |

Индекс здесь посчитан по прежней методике Artificial Analysis. По версии 5.0.2 у той же модели уже 25 пунктов ([график в анонсе Muse Glimmer 1.5](../../_documents/originals/glimmer15/glimmer15.ru.md)). Сравнивать 39 с нынешними таблицами нельзя.

## Границы доказанного

Формула «самая способная американская» обходит сравнение с китайскими моделями. В таблице самой Meta GLM 5.3 и Kimi K3 впереди по общему индексу и на задачах программирования. Muse Spark Open впереди в вызове инструментов, знании фактов и части тестов с изображениями.

Через полтора месяца первенство внутри страны оспорила Amazon. По её замерам [Ergo](ergo.md) набирает на DeepSWE 74,2 против 56,6 у Muse Spark Open. Ещё показательнее [Muse Glimmer 1.5](muse-glimmer.md): модель самой Meta на 30 млрд параметров в декабре обогнала Spark Open по индексу, 34 против 25. За два месяца ценность огромных весов для домашнего запуска заметно упала.

Защита от вредоносных запросов выглядит сильной. На StrongREJECT с подбором атак показатель 0,5, у соседей по таблице он больше 60. Но у этой осторожности есть цена: на FORTRESS модель отказывает и на безобидные запросы чаще других, 17,4 против 2,7 у Kimi K3. Все проверки провела Meta, и относятся они к исходным весам, а не к дообученным.

Лицензия Muse Model License допускает бесплатное применение с ограниченными коммерческими условиями. Для личного запуска их достаточно прочитать один раз. Это не свободная лицензия вроде Apache 2.0.

## Что проверить

**Личный запуск.** Прежде чем думать о двух Mac Studio, попробуйте Muse Glimmer 1.5 на одном компьютере. Если её хватает для ваших задач, большая модель не нужна.

**Владелец Mac Studio.** Найдите замеры скорости на контексте хотя бы 100 тыс. токенов. Медленная обработка длинного запроса сделает агента непригодным, даже если модель помещается в память.

**Разработка.** Посчитайте ложные отказы на 50 обычных запросах, где встречаются слова «пароль», «взлом» и «уязвимость». Они покажут, мешает ли осторожность работе.

**ИТ-директор.** При аренде уточните точность весов. Одна и та же модель у разных поставщиков может работать в NVFP4 и в полной точности.

## Связанные материалы

- [Muse Glimmer 1.5 помещается в одну видеокарту вместе с длинным контекстом](muse-glimmer.md)
- [Mistral открыла веса Large 4: сильный код и спорное лидерство в защите](mistral-weights.md)
- [DeepSeek изменил обучение для задач разработки по описанию](flash1017.md)

## Источники

- [Meta Superintelligence Labs](../../_sources/spark-open.md) · [Meta открыла веса Muse Spark](https://research.meta.ai/blog/muse-spark-open)
- [Meta Superintelligence Labs](../../_sources/spark-open-card.md) · [Карточка модели Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)
- [Meta Superintelligence Labs](../../_sources/glimmer15.md) · [Muse Glimmer 1.5: Meta выпустила локальную модель для агентов](https://research.meta.ai/blog/muse-glimmer-1-5)

<!-- local-sources -->
## Локальные копии источников

- [Meta открыла веса Muse Spark](../../_documents/originals/spark-open/spark-open.original.md) · Снимок страницы · [Перевод](../../_documents/originals/spark-open/spark-open.ru.md) · [research.meta.ai](../../_sources/research.meta.ai.md)
- [Карточка модели Muse Spark Open](../../_documents/originals/spark-open-card/spark-open-card.original.md) · Снимок страницы · [Перевод](../../_documents/originals/spark-open-card/spark-open-card.ru.md) · [huggingface.co](../../_sources/huggingface.co.md)
- [Muse Glimmer 1.5: Meta выпустила локальную модель для агентов](../../_documents/originals/glimmer15/glimmer15.original.md) · Снимок страницы · [Перевод](../../_documents/originals/glimmer15/glimmer15.ru.md) · [research.meta.ai](../../_sources/research.meta.ai.md)
<!-- /local-sources -->
