---
kind: article
title: 'Mistral открыла веса Large 4: сильный код и спорное лидерство в защите'
added: '2026-12-23'
date: '2026-10-29'
date_kind: релиз весов
sources:
- https://mistral.ai/news/mistral-large-4-oss/
- https://www.aboutamazon.com/amazon-ergo
languages:
- en
tags:
- models
- weights
- security
- evaluation
models:
- mistralai--mistral-large-4-1t-a52b
related:
- articles/2026/mistral.md
- articles/2026/ergo.md
- articles/2026/kimi.md
- articles/2026/mistral-large4-preview.md
- articles/2026/watermark.md
text_type: original_analysis_ru
---

# Mistral открыла веса Large 4: сильный код и спорное лидерство в защите

2026-10-29 · релиз весов · [2026-W44](../../weeks/2026-W44.md) · [Модели и веса](../../topics/02.md) · [Безопасность и управление рисками](../../topics/05.md)

<!-- read -->
> **Читать полностью**
>
> - [Mistral Large 4 (Le Chonk): создана для программистов, ей доверяют защитники](../../_documents/originals/ml4-weights/ml4-weights.ru.md) · перевод с английского · 22 мин · [оригинал](../../_documents/originals/ml4-weights/ml4-weights.original.md)
> - [Представляем Amazon Ergo](../../_documents/originals/ergo/ergo.ru.md) · перевод с английского · 22 мин · [оригинал](../../_documents/originals/ergo/ergo.original.md)
<!-- /read -->

Mistral AI 29 октября 2026 года открыла веса Mistral Large 4, модели на триллион параметров, которую сама компания зовёт Le Chonk. За три недели после превью её дообучили, и результат на задачах терминала вырос с 28 до 41%. Компания заявляет первенство в коде и защите. Первое держится на небольшом отрыве, второе её же графики не подтверждают.

## Что произошло

[Анонс](../../_documents/originals/ml4-weights/ml4-weights.ru.md) сообщает о выпуске весов улучшенной версии и новой цене API. Модель понимает изображения, обучена с нуля в Европе и получила три режима размышления: Low, Medium и High. Запускать её можно в vLLM или SGLang. В книге есть [карточка модели](../../_llms/mistralai--mistral-large-4-1t-a52b/index.md), а о следующем поколении рассказывает [разбор Mistral 5](mistral.md).

## Цифры и условия

Все числа ниже взяты с девяти графиков анонса ([перевод с таблицами](../../_documents/originals/ml4-weights/ml4-weights.ru.md)):

| Тест | Large 4 | Ближайшие открытые модели |
| --- | ---: | --- |
| FrontierCode 2.0 | 19,7% | DeepSeek V4.1 Flash 19,3%, GLM-5.3 17,8% |
| Terminal-Bench 4.0 | 41% | GLM-5.3 40%, DeepSeek V4.1 Flash 1017 31% |
| Cyber Index | 51% | DeepSeek V4.1 Flash 1017 57%, MiMo-V2.6-Pro 56% |
| FinWorkBench | 73,3% | Kimi K3 77,3% |
| BrowseComp | 84,5 | Kimi K3 91,2 |

В индексе агентов-программистов Large 4 набрала 48%, почти столько же, сколько GLM-5.3, но израсходовала на 47% меньше токенов. В слепом сравнении кода люди предпочли её GLM-5.3 и Kimi K3 в 64% случаев, а у Claude Opus 5.5 она выиграла только 22%.

Цена за миллион токенов: 0,70 доллара за вход, 0,07 за вход из кэша, 2,10 за выход. Веса занимают около 1 060 ГБ.

## Границы доказанного

Отрыв в коде мал: 0,4 пункта на FrontierCode и один пункт на Terminal-Bench. Число повторов и разброс не указаны. Через месяц Amazon прогнала тот же Terminal-Bench 4.0 сама и получила для Large 4 30,1, а для GLM 5.3 36,9 ([таблица в анонсе Ergo](../../_documents/originals/ergo/ergo.ru.md)). Порядок моделей поменялся. Причина может быть в обвязке или настройках, но первое место уже не выглядит надёжным.

Во вступлении сказано о лидерстве среди открытых моделей в защитной кибербезопасности. На графике Cyber Index модель уступает двум открытым соперникам. Сильная сторона здесь другая: по данным Mistral, Large 4 отказывает на 97% вредоносных запросов и при этом выполняет законные задачи защиты. Отказы проверены на открытых наборах JailbreakBench, StrongREJECT и AgentHarm.

Отзывы Cisco, Cloudflare, CrowdStrike и других партнёров описывают их впечатления. Чисел и условий испытаний в них почти нет. Сведений об обучающих данных в анонсе нет, хотя слова о ясном происхождении модели повторяются несколько раз.

Лицензия разрешает личный запуск, изменение и дообучение. Отдельный договор нужен только тем, кто продаёт доступ к модели как услугу.

## Что проверить

**Разработка.** Повторите 40 своих задач в той же обвязке на Large 4 и GLM-5.3 по три раза. Если разница меньше разброса между повторами, выбирайте по цене и расходу токенов.

**CISO.** Возьмите десять закрытых уязвимостей из своего кода и проверьте весь путь: найти, воспроизвести, исправить. Рядом поставьте DeepSeek V4.1 Flash. Отдельно посчитайте отказы на законных запросах.

**ИТ-директор.** Терабайт весов требует узла из восьми современных ускорителей. Сравните его цену с API при своей нагрузке, а заодно проверьте Mistral 5 Flash: она вышла через семь недель и намного легче.

## Связанные материалы

- [Mistral 5 Nano и Flash требуют разной инфраструктуры](mistral.md)
- [Amazon открыла веса Ergo: быстрая и недорогая модель, но только для текста](ergo.md)
- [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](kimi.md)
- [Mistral показала Large 4 до выпуска весов: сильна в защите, потому что не отказывается отвечать](mistral-large4-preview.md)
- [Mistral пометила тексты своих моделей невидимым знаком и показала, как редко он ошибается](watermark.md)

## Источники

- [Mistral AI](../../_sources/ml4-weights.md) · [Mistral открыла веса Mistral Large 4](https://mistral.ai/news/mistral-large-4-oss/)
- [Amazon](../../_sources/ergo.md) · [Amazon выпустила открытую модель Ergo](https://www.aboutamazon.com/amazon-ergo)

<!-- local-sources -->
## Локальные копии источников

- [Mistral открыла веса Mistral Large 4](../../_documents/originals/ml4-weights/ml4-weights.original.md) · Снимок страницы · [Перевод](../../_documents/originals/ml4-weights/ml4-weights.ru.md) · [mistral.ai](../../_sources/mistral.ai.md)
- [Amazon выпустила открытую модель Ergo](../../_documents/originals/ergo/ergo.original.md) · Снимок страницы · [Перевод](../../_documents/originals/ergo/ergo.ru.md) · [www.aboutamazon.com](../../_sources/www.aboutamazon.com.md)
<!-- /local-sources -->
