---
kind: article
title: 'Amazon открыла веса Ergo: быстрая и недорогая модель, но только для текста'
added: '2026-12-23'
date: '2026-12-01'
date_kind: релиз
sources:
- https://www.aboutamazon.com/amazon-ergo
- https://huggingface.co/Amazon-FMR/Ergo
- https://research.meta.ai/blog/muse-glimmer-1-5
languages:
- en
tags:
- models
- weights
- agents
- economics
models:
- amazon-fmr--ergo
related:
- articles/2026/kimi.md
- articles/2026/mistral-weights.md
- articles/2026/muse-glimmer.md
text_type: original_analysis_ru
---

# Amazon открыла веса Ergo: быстрая и недорогая модель, но только для текста

2026-12-01 · релиз · [2026-W49](../../weeks/2026-W49.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Представляем Amazon Ergo](../../_documents/originals/ergo/ergo.ru.md) · перевод с английского · 22 мин · [оригинал](../../_documents/originals/ergo/ergo.original.md)
> - [Amazon Ergo](../../_documents/originals/ergo-card/ergo-card.ru.md) · перевод с английского · 8 мин · [оригинал](../../_documents/originals/ergo-card/ergo-card.original.md)
> - [Muse Glimmer 1.5: новый рубеж для локальных агентных моделей](../../_documents/originals/glimmer15/glimmer15.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/glimmer15/glimmer15.original.md)
<!-- /read -->

Amazon 1 декабря 2026 года выпустила Ergo, свою первую модель с открытыми весами такого масштаба: 1,1 трлн параметров и миллион токенов контекста. В Bedrock она стоит 1 доллар за миллион входных токенов и 3 за выходные и отвечает быстрее 400 токенов в секунду. Среди открытых моделей Ergo держится рядом с лидером, до закрытых ей далеко. Картинок она не понимает.

## Что произошло

[Анонс Amazon](../../_documents/originals/ergo/ergo.ru.md) и [карточка модели](../../_documents/originals/ergo-card/ergo-card.ru.md) описывают смесь экспертов для программирования и офисной работы. На каждый токен работают 55 млрд параметров. Веса лежат на Hugging Face в трёх вариантах точности, запускать их можно в SGLang и vLLM. В Bedrock модель обслуживают чипы Trainium3.

Amazon пишет, что инфраструктуру обучения построила с нуля за 11 месяцев. В книге есть [карточка Ergo](../../_llms/amazon-fmr--ergo/index.md).

## Цифры и условия

Цена за миллион токенов: 1 доллар за вход, 0,03 за вход из кэша, 3 за выход. Режим Turbo на 2 200 токенов в секунду доступен в ограниченном превью, цены у него ещё нет.

| Тест | Ergo | Лучшая открытая | Opus 5.5 |
| --- | ---: | ---: | ---: |
| DeepSWE | 74,2 | Kimi K3.1 Pro, 77,9 | 71,3 |
| Terminal-Bench 4.0 | 46,2 | Kimi K3.1 Pro, 63,3 | 65,2 |
| FrontierSWE v2 | 31,5 | Ergo | 62,3 |
| AI SWE, внутренний | 65,4 | Ergo | 85,3 |
| Ultra Long Horizon, внутренний | 20,5 | Ergo | 60,1 |

На внутреннем тесте AI SWE одна задача в среднем заняла 14,3 минуты и 1,41 доллара. У Kimi K3.1 Pro вышло 21,7 минуты и 1,58 доллара ([перевод, раздел о скорости](../../_documents/originals/ergo/ergo.ru.md)).

Файлы весов в точности MXFP4 занимают 626 ГБ. Знания модели заканчиваются июнем 2026 года, максимальная длина ответа 128 тыс. токенов.

## Границы доказанного

Первые места Ergo получены в основном на наборе FMR-Bench, который составила сама Amazon. Его задачи не опубликованы. На большинстве открытых тестов среди открытых моделей лидирует [Kimi K3.1 Pro](kimi.md). Знаком † в таблице Amazon отмечены результаты независимых рейтингов, остальное компания запускала сама, и настройки чужих моделей мы проверить не можем.

Низкая цена токена не всегда означает дешёвую работу. По данным Artificial Analysis, которые приводит [анонс Muse Glimmer 1.5](../../_documents/originals/glimmer15/glimmer15.ru.md), Ergo набрала 38 пунктов индекса и потратила 171,5 млн выходных токенов. Kimi K3.1 Pro получила 47 и обошлась 113,2 млн. Размышления у Ergo не отключаются, так что на простых запросах она тоже расходует лишнее.

Заявление об обучении базовой модели в 19,6 раза эффективнее, чем у Kimi K2, помечено как собственная оценка Amazon. Сравнение идёт с моделью прошлого поколения и по потерям на коде, а не по качеству ответов.

Лицензия Amazon Ergo Open-Weights License бесплатна. Она разрешает запуск, дообучение и распространение при соблюдении правил допустимого использования. Это не MIT: список запретов нужно прочитать.

## Что проверить

**Разработка.** Дайте Ergo и Kimi K3.1 Pro по 30 задач из своего репозитория. Считайте цену решённой задачи вместе с неудачными попытками, а не цену токена. На короткой правке отдельно посмотрите, сколько токенов ушло на размышления.

**ИТ-директор.** Проверьте скорость на своём регионе Bedrock в рабочие часы. Число 400 токенов в секунду дано без указания длины запроса и нагрузки.

**CISO.** Карточка перекладывает защиту самостоятельной установки на владельца. Запускайте агента в песочнице без доступа к секретам и записывайте его команды.

**Работа с документами.** Если в потоке есть сканы и схемы, Ergo понадобится отдельная модель для распознавания. Заложите её цену сразу.

## Связанные материалы

- [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](kimi.md)
- [Mistral открыла веса Large 4: сильный код и спорное лидерство в защите](mistral-weights.md)
- [Muse Glimmer 1.5 помещается в одну видеокарту вместе с длинным контекстом](muse-glimmer.md)

## Источники

- [Amazon](../../_sources/ergo.md) · [Amazon выпустила открытую модель Ergo](https://www.aboutamazon.com/amazon-ergo)
- [Amazon Frontier Model Research](../../_sources/ergo-card.md) · [Карточка модели Amazon Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- [Meta Superintelligence Labs](../../_sources/glimmer15.md) · [Muse Glimmer 1.5: Meta выпустила локальную модель для агентов](https://research.meta.ai/blog/muse-glimmer-1-5)

<!-- local-sources -->
## Локальные копии источников

- [Amazon выпустила открытую модель Ergo](../../_documents/originals/ergo/ergo.original.md) · Снимок страницы · [Перевод](../../_documents/originals/ergo/ergo.ru.md) · [www.aboutamazon.com](../../_sources/www.aboutamazon.com.md)
- [Карточка модели Amazon Ergo](../../_documents/originals/ergo-card/ergo-card.original.md) · MD · [Перевод](../../_documents/originals/ergo-card/ergo-card.ru.md) · [huggingface.co](../../_sources/huggingface.co.md)
- [Muse Glimmer 1.5: Meta выпустила локальную модель для агентов](../../_documents/originals/glimmer15/glimmer15.original.md) · Снимок страницы · [Перевод](../../_documents/originals/glimmer15/glimmer15.ru.md) · [research.meta.ai](../../_sources/research.meta.ai.md)
<!-- /local-sources -->
