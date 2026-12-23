---
kind: translation
source_id: spark-open
source_card: _sources/spark-open.md
title: "Представляем Muse Spark Open, самую способную на сегодня американскую модель с открытыми весами"
original_title: "Introducing Muse Spark Open, The Most Capable US Open‑Weight Model to Date"
date: '2026-10-15'
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/spark-open/spark-open.original.md
original_sha256: 6edb933e6828cc2e7ca660ddddc8c9618e2f9417e981830a97d9130939ea3bc6
sources:
  - https://research.meta.ai/blog/muse-spark-open
tags: [source, models, weights]
translator: claude
---

# Представляем Muse Spark Open, самую способную на сегодня американскую модель с открытыми весами

[Оригинал](spark-open.original.md) · [Источник](../../../_sources/spark-open.md)

> Примечание переводчика: переведён анонс целиком.

15 октября 2026 года·4 минуты чтения

Muse Spark Open доступна уже сегодня. С ней передовые агентные возможности впервые приходят на ваш рабочий стол: на Apple Mac Studio с M5 Ultra.

Сегодня мы выпускаем веса Muse Spark Open, самой способной на данный момент американской модели с открытыми весами. Muse Spark Open изначально мультимодальна, у неё 816 млрд параметров (42 млрд активных) и контекстное окно на 1 млн токенов. Она создана для программирования и агентной работы и особенно хороша в долгих задачах, сложной разработке ПО и многошаговых рассуждениях.

Мы верим, что [будущее — для всех](https://www.meta.com/thefutureisforeveryone/), и это включает свободу запускать передовые модели где угодно, в том числе дома. Muse Spark Open стала первой моделью своего класса, которую можно запустить у себя на столе: на двух Apple Mac Studio с M5 Ultra и последней версией фреймворка MLX.

Muse Spark Open доступна уже сегодня через API на платформах Baseten, Fireworks AI, Groq, Modal, Nebius, OpenRouter и Together AI. Веса модели можно скачать в Amazon SageMaker AI, Google Cloud Model Garden, Hugging Face и Microsoft Foundry Models.

Модель работает на ведущих движках инференса, таких как SGLang, vLLM, TensorRT-LLM, Hugging Face Transformers, Apple MLX, llama.cpp и Unsloth, с оптимизациями для чипов AMD, Apple, Intel и NVIDIA. Разработчики могут легко доработать модель под себя с помощью фреймворка PyTorch.

## Основные тесты

*Таблица с результатами тестов дана картинкой; те же числа есть в карточке модели.*

Подробнее о наших оценках читайте в [отчёте о методике оценки](https://research.meta.ai/static/muse-spark-open-evaluation-methodology).

## Оптимизирована для Apple Silicon

С помощью последней версии MLX мы оптимизировали Muse Spark Open для работы на Mac Studio с M5 Ultra. Вместе это лучший способ запустить мощную модель на собственном настольном компьютере.

Архитектура единой памяти Apple позволяет встроенному GPU чипа M5 Ultra использовать до 512 ГБ на каждом Mac Studio, поэтому двух машин хватает, чтобы вместить модель целиком. А пропускная способность памяти чипа, 1,2 ТБ/с, достаточно высока, чтобы быстро читать ту небольшую часть модели, которая нужна для каждого токена. В итоге два Mac Studio ведут себя как один суперкомпьютер с терабайтом единой памяти.

Мы проверили ряд агентных сценариев, которые целиком выполнялись на устройстве, в Muse Code на базе Muse Spark Open. В их числе выпуск настоящих изменений для iOS в Ice Cubes (клиент Mastodon с открытым исходным кодом): исправления ошибок, новые функции, полная сборка. Ещё один сценарий — работа в DaVinci Resolve от начала до конца: модель просматривала отснятый материал кадр за кадром, находила самые сильные моменты и кадрировала их под вертикальный формат.

## Уже доступна

Мы делимся этой работой, потому что хотим, чтобы лучшие модели были доступны всем. Версия Muse Spark с открытыми весами поставляется со специальными вычислительными ядрами Helion для GPU в SGLang, которые поддерживают автонастройку. На уровне отдельных ядер они дают ускорение в 1,03–3,95× на GPU NVIDIA и AMD, а на AMD MI350 весь процесс от начала до конца ускоряется на 3%.

## Безопасность и готовность к рискам

Выпуск моделей с открытыми весами — один из способов сделать преимущества персонального сверхинтеллекта доступными каждому и продвигать работу над безопасностью во всей отрасли.

У открытых весов есть и свои [особенности](https://research.meta.ai/blog/developing-capable-models-responsibly), которые нужно учитывать, поэтому Muse Spark Open прошла дополнительное дообучение после предобучения (post-training), направленное на безопасность. Результаты показывают сильные защитные меры во всех измеренных категориях риска.

Мы оценили модель по нашему документу [Meta Superintelligence Scaling Framework](https://research.meta.ai/blog/developing-capable-models-responsibly), охватив самые тяжёлые риски, и она прошла пороги, которые он требует для выпуска. Подробные результаты приведены в [карточке модели Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B).

## Лицензия

Мы выпускаем веса под лицензией Muse Model License с ограниченными коммерческими условиями, которые позволяют многим разработчикам пользоваться моделью бесплатно.

## Как начать

Muse Spark Open можно подстроить под свою задачу: дообучите модель с помощью TorchTitan из PyTorch. Для запуска на Apple Silicon используйте MLX, он загружает веса прямо с Hugging Face.

Muse Spark Open уже доступна на Hugging Face: [https://huggingface.co/collections/meta-models/muse-spark-open](https://huggingface.co/collections/meta-models/muse-spark-open)

[Адаптер MLX](https://github.com/ml-explore/mlx-lm) для запуска Muse Spark Open на Mac Studio.

Партнёры по облачному инференсу: Together AI, Fireworks, Baseten, Modal, Groq, Nebius и OpenRouter.

Создали или опубликовали что-то с Muse Spark Open? Расскажите нам на [форумах Hugging Face](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/discussions), нам будет очень интересно посмотреть.
