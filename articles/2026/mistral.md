---
kind: article
title: Mistral 5 Nano и Flash требуют разной инфраструктуры
added: '2026-12-19'
date: '2026-12-17'
date_kind: предварительный выпуск
sources:
- https://mistral.ai/news/mistral-5
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
languages:
- en
tags:
- models
- weights
- inference
- hardware
- multimodal
models:
- mistralai--nemochonk-nano-95b-a7b-preview
- mistralai--nemochonk-flash-422b-a24b-preview
related:
- articles/2026/kimi.md
- articles/2026/sagemaker.md
- articles/2026/qwen.md
- articles/2026/chonk-cpp.md
text_type: original_analysis_ru
revised: '2026-12-23'
---

# Mistral 5 Nano и Flash требуют разной инфраструктуры

2026-12-17 · предварительный выпуск · [2026-W51](../../weeks/2026-W51.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Mistral 5. Nano и Flash](../../_documents/originals/mistral/mistral.ru.md) · перевод с английского · 19 мин · [оригинал](../../_documents/originals/mistral/mistral.original.md) · [Markdown](../../_documents/originals/mistral/mistral.tables.text.md)
> - [Mistral 5 Nano - NemoChonk 95B (Preview): карточка модели](../../_documents/originals/m5n/m5n.ru.md) · перевод с английского · 12 мин · [оригинал](../../_documents/originals/m5n/m5n.original.md)
> - [Mistral 5 Flash Preview (NemoChonk-Flash-422B-A24B-Preview): карточка модели](../../_documents/originals/m5f/m5f.ru.md) · перевод с английского · 11 мин · [оригинал](../../_documents/originals/m5f/m5f.original.md)
<!-- /read -->

Mistral AI 17 декабря 2026 года выпустила в предварительной версии две открытые модели семейства Mistral 5, Nano и Flash, предобученные совместно с NVIDIA. Nano рассчитана на один GPU, Flash требует нескольких. Лицензия у обеих одна, поэтому выбор между ними — это решение об инфраструктуре, а не только о качестве, и часть сравнений в анонсе Mistral сделала на собственных тестах.

## Что произошло

Анонс называет модели NemoChonks и описывает их как предварительные выпуски ([перевод анонса](../../_documents/originals/mistral/mistral.ru.md)). Веса опубликованы на Hugging Face ([карточка Nano](../../_documents/originals/m5n/m5n.ru.md), [карточка Flash](../../_documents/originals/m5f/m5f.ru.md)). Модели доступны через API Mistral, OpenRouter и Mistral Vibe. Предобучение проводили вместе команды Mistral и Nemotron, дообучение выполнила Mistral.

Обе модели — mixture-of-experts: [Nano](../../_llms/mistralai--nemochonk-nano-95b-a7b-preview/index.md) имеет 95,2 млрд параметров, из них 6,7 млрд активных; [Flash](../../_llms/mistralai--nemochonk-flash-422b-a24b-preview/index.md) — 422,1 и 24,1 млрд. Вход — текст и изображения, выход — текст, контекст 1 млн токенов, усилие рассуждения low, high, max.

## Цифры и условия

Оборудование по таблицам карточек: Nano — одна H100 или H200 (FP8); Flash — 8 H100, 4 H200, 2 B200 или 2 B300. Пример запуска Flash в карточке использует `--tensor-parallel-size 4`. Рекомендованное сэмплирование: temperature 1,0, top_p 1,0, min_p 0,005. Образец запуска в карточках основан на форке vLLM, который авторы называют эталонной реализацией, а не максимально оптимизированной.

Цена за миллион токенов в превью ([перевод анонса, раздел «Начните разработку»](../../_documents/originals/mistral/mistral.ru.md)): Flash 0,21 доллара на входе, 0,025 на кэшированном входе, 0,60 на выходе; Nano 0,105, 0,0125 и 0,30.

Из карточки Flash ([перевод, раздел «Бенчмарки»](../../_documents/originals/m5f/m5f.ru.md)): Artificial Analysis Intelligence Index 40,4 против 40,6 у DeepSeek V4.1 Flash 1214; Terminal-Bench 4.1 44,4 против 53,0; Coding Agent Index 43,1 против 49,0; Cyber Index 65,0 против 56,8 у DeepSeek 1017. Из карточки Nano ([перевод](../../_documents/originals/m5n/m5n.ru.md)): Intelligence Index 35,7, Cyber Index 64,4 против 49,9 у GLM-5.3-Flash.

Внутренний тест Mistral из 200 влитых PR, Pass@1 с графика анонса: Flash 77,2%, Nano 68,3%, Mistral Large 4 60,5%, Kimi K3.1 74,0%, DeepSeek V4.1 Flash 1214 77,8%, Claude Opus 5.5 82,3%.

На странице анонса есть ещё 17 графиков, они сохранены 23 декабря ([перевод](../../_documents/originals/mistral/mistral.ru.md), [все числа таблицами](../../_documents/originals/mistral/mistral.tables.text.md)). Сильные места Flash: внутренний набор из 301 задачи (72,1% против 59,3% у DeepSeek 1214), трудная часть CritPt (53,5 против 52,5 у Claude Fable 5.1), Cyber Index (65). Слабые: внутренний тест фронтенда (74,6% против 76,7% у DeepSeek) и AutomationBench (71,4% против 73,4%). В слепом сравнении Surge AI Flash выиграла у Kimi K3.1 Pro 17:8, но проиграла Claude Opus 5.5 7:18.

## Границы доказанного

Независимыми можно считать индексы Artificial Analysis из карточек, но их приводит сама Mistral, и версию «Preview» оценщик может обновить. Остальное — собственные тесты: 200 PR из монорепозитория Mistral, 301 многоходовая задача, Agentic CAD-QA, внутренние тесты безопасности. Кода и данных этих тестов в локальных файлах нет.

Текст анонса сильнее карточек. На собственном тесте из 200 PR Flash на 0,6 пункта ниже DeepSeek V4.1 Flash 1214, это и стоит за словами «не уступает». График вклада в монорепозиторий с подписью «в 13 раз за 9 недель» не имеет шкалы, что именно посчитано, не сказано. Анонс обещает, что Flash конкурентоспособна на FrontierCode 2.0, но в карточке у неё 24,9, а на графике анонса 26,7 против 28,4 у DeepSeek 1214 и 28,2 у младшей Nano, и в индексе кодирующих агентов она отстаёт от него на шесть пунктов. Слепое сравнение Surge AI — это по 25 ранжирований на пару, для вывода мало. У девяти из пятнадцати столбчатых графиков ось начинается не с нуля, поэтому разрывы выглядят больше, чем они есть. Анонс называет DeepSeek-V4.1-Flash-1012, хотя в карточках и на графиках речь идёт о ревизиях 1017 и 1214. Возможна опечатка. Карточка Flash даёт для DeepSeek 1214 параметры 552 млрд всего и 8 или 16 млрд активных, а [карточка модели в книге](../../_llms/deepseek-ai--deepseek-v4.1-flash-1214/index.md) — 763 млрд. Расхождение не разрешено.

Лицензия названа в анонсе «Mistral Ecosystem Open-Weight 5», в карточках — Mistral 5 Ecosystem Open-Weight License. Модифицированная MIT требует отдельного соглашения для сервисов Model-as-a-Service и для организаций с годовой выручкой свыше 1 млрд долларов. Внешний red teaming ещё идёт, результатов нет. Доля отказов 97,7–100% дана как предварительная.

## Что проверить

**ИТ-директор.** Для Nano и Flash замерьте пропускную способность и задержку на вашей длине запросов, а не только по таблице оборудования. Запишите размер кэша при контексте 100 тысяч токенов и более. Для личного запуска лицензия ограничений не ставит. Это модифицированная MIT для коммерческого и некоммерческого использования, отдельное соглашение нужно только сервисам Model-as-a-Service и организациям с выручкой свыше 1 млрд долларов в год ([перевод карточки Nano](../../_documents/originals/m5n/m5n.ru.md)).

**Разработка.** Прогоните 50 своих задач на Flash и DeepSeek 1214 в одинаковой обвязке. Если Flash уступает по тестам, заявление о паритете на кодировании не подтверждено.

**CISO.** Проверьте отказы на собственном наборе вредоносных запросов и посмотрите журнал вызовов инструментов. Закрепите, что доступ к наступательным возможностям идёт только через Cyber Program с проверкой клиента.

## Связанные материалы

- [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](kimi.md)
- [Как подбирать конфигурацию инференса для нескольких LoRA](sagemaker.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)
- [Одна видеокарта 2020 года запустила модель на 95 млрд параметров в три с лишним раза быстрее обычного](chonk-cpp.md)

## Источники

- [Mistral AI](../../_sources/mistral.md) · [Предварительный выпуск двух моделей семейства Mistral 5](https://mistral.ai/news/mistral-5)
- [Mistral AI · Hugging Face](../../_sources/m5n.md) · [Архитектура и требования Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Mistral AI · Hugging Face](../../_sources/m5f.md) · [Архитектура и требования Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)

<!-- local-sources -->
## Локальные копии источников

- [Предварительный выпуск двух моделей семейства Mistral 5](../../_documents/originals/mistral/mistral.original.md) · [Перевод](../../_documents/originals/mistral/mistral.ru.md) · Снимок страницы · [mistral.ai](../../_sources/mistral.ai.md)
- [Архитектура и требования Nano](../../_documents/originals/m5n/m5n.original.md) · [Перевод](../../_documents/originals/m5n/m5n.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Архитектура и требования Flash](../../_documents/originals/m5f/m5f.original.md) · [Перевод](../../_documents/originals/m5f/m5f.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
<!-- /local-sources -->
