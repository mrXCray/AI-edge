---
kind: article
title: Kimi K3.1 Pro и стоимость первого токена на длинном контексте
added: '2026-12-19'
date: '2026-11-04'
date_kind: публикация разработчиков vLLM
sources:
- https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-11-04-kimi-k31-pro.md
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf
languages:
- en
tags:
- models
- inference
- evaluation
- hardware
models:
- moonshotai--kimi-k3.1-pro
- moonshotai--kimi-k3
related:
- articles/2026/copilot.md
- articles/2026/qwen.md
- articles/2026/sagemaker.md
- articles/2026/mistral.md
- articles/2026/aisi-cyber.md
text_type: original_analysis_ru
revised: '2026-12-21'
---

# Kimi K3.1 Pro и стоимость первого токена на длинном контексте

2026-11-04 · публикация разработчиков vLLM · [2026-W45](../../weeks/2026-W45.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [vLLM: поддержка Kimi K3.1 Pro с первого дня](../../_documents/originals/kimiv/kimiv.ru.md) · перевод с английского · 23 мин · [оригинал](../../_documents/originals/kimiv/kimiv.original.md)
> - [Kimi K3.1 Pro: описание модели (README)](../../_documents/originals/k31/k31.ru.md) · перевод с английского · 15 мин · [оригинал](../../_documents/originals/k31/k31.original.md)
> - [Kimi K3](../../_llms/moonshotai--kimi-k3/readme.ru.md) · перевод с английского · 14 мин · [оригинал](../../_llms/moonshotai--kimi-k3/readme.md)
> - [Kimi K3: открытый интеллект передового уровня. Технический отчёт о Kimi K3](../../_documents/kimi-k3-2026-08.full.ru.md) · перевод с английского · 2 ч 48 мин · [оригинал, PDF](../../_documents/kimi-k3-2026-08.pdf) · [Markdown](../../_documents/kimi-k3-2026-08.text.md)
<!-- /read -->

Команда vLLM (Inferact) 4 ноября опубликовала запись о поддержке [Kimi K3.1 Pro](../../_llms/moonshotai--kimi-k3.1-pro/index.md) с первого дня и показала, как сократить время до первого токена на длинном контексте. Для инженера, который выбирает, как запускать модель на 2,8 трлн параметров, это ориентиры по памяти и задержке, но все цифры получены самими авторами движка и никем не повторены.

## Что произошло

Kimi K3.1 Pro (Moonshot AI) — мультимодальная модель Mixture-of-Experts: 2,8 трлн параметров, 104 млрд активных на токен, контекст 1 млн токенов. По README она получена посттренировкой из [Kimi K3](../../_llms/moonshotai--kimi-k3/index.md) ([README, раздел 1](../../_documents/originals/k31/k31.ru.md)). Главное отличие: в 24 слоях с полным вниманием плотный MLA заменён разреженным вниманием DSA. Небольшой «индексатор» оценивает все прошлые токены и оставляет 2 048 лучших, внимание считается только по ним. Остальные 69 слоёв — линейное внимание KDA, как в K3 ([отчёт о K3, раздел 2.1](../../_documents/kimi-k3-2026-08.full.ru.md)).

vLLM описывает изменения движка: единый KV-кэш на блок для латента MLA, ключей индексатора и состояния KDA; префилл, разбитый по токенам вместо голов внимания; контекстный параллелизм при декодировании (DCP); поддержку GPU AMD, TPU и ускорителей Alibaba T-Head ([перевод записи](../../_documents/originals/kimiv/kimiv.ru.md)).

## Цифры и условия

Префилл (обработка промпта до первого токена). На 8 GPU GB300, TP8, с настоящими весами, по одному запросу: время до первого токена при разбиении по токенам против разбиения по головам — 0,71 против 0,82 с на 27 тысячах токенов, 2,89 против 3,72 с на 108 тысячах, 9,42 против 15,89 с на 340 тысячах. Ускорение 1,16, 1,29 и 1,69 раза ([раздел «Префилл»](../../_documents/originals/kimiv/kimiv.ru.md)). Цена — около 0,8 ГиБ KV-кэша на GPU под буферы обмена.

Память. KV-кэш на токен в 24 слоях: 13 824 байта у K3 с FP8, 16 992 у K3.1 Pro с FP8, 10 080 у K3.1 Pro с NVFP4 и MXFP4. На 8 GB300 DCP8 вмещает 21,8 млн токенов KV против 3,04 млн у TP8 (FP8). Но при конкурентности 1 и контексте 32 тысячи время на выходной токен 11,48 мс при DCP8 против 9,35 мс при TP8 ([разделы «Объём KV-кэша» и «Когда использовать DCP»](../../_documents/originals/kimiv/kimiv.ru.md)).

Агентная нагрузка. По бенчмарку SemiAnalysis AgentX: GB300 — до 375,9 токена в секунду на пользователя и 37,8 тысячи на GPU, Rubin — 815,6 и 68,7 тысячи. Это разные точки фронтира, а не одна конфигурация. Длина принятия спекулятивных токенов задана синтетически (3,36 на GB300, 3,84 и 3,0 на Rubin) ([рисунки 7 и 8](../../_documents/originals/kimiv/kimiv.ru.md)).

Состав K3 (69 слоёв KDA и 24 слоя MLA) подтверждает таблица 1 на странице 11 [отчёта](../../_documents/kimi-k3-2026-08.full.ru.md) ([Markdown](../../_documents/kimi-k3-2026-08.text.md)).

## Границы доказанного

Исходник vLLM помечен как черновик. В Markdown есть комментарий: «DRAFT: every "TODO" is a blank to fill. Re-measure on the release image before publishing» ([оригинал](../../_documents/originals/kimiv/kimiv.original.md) · [Перевод](../../_documents/originals/kimiv/kimiv.ru.md)). Пустых TODO в тексте не осталось, но просьба перемерить цифры на релизном образе не снята. Считайте таблицы записи предварительными.

Все замеры сделал сам vLLM на железе, которого у читателя, скорее всего, нет. Независимых повторений нет, как нет цены за токен и стоимости владения. Префилл измерен по одному запросу, поведение под конкурентной нагрузкой из таблицы не следует. В 100-шаговом RL без расхождения нет сравнения с обычным запуском: рост AIME mean@8 с 0,451 до 0,664 не доказывает пользу побитового совпадения. Спекулятор DSpark выпущен как предварительный чекпоинт. Отчёт о K3 описывает предыдущую модель и ничего не доказывает о качестве K3.1 Pro.

## Что проверить

**Разработка.** Прогоните свой профиль запросов: промпты 30, 100 и 300 тысяч токенов, по одному и при вашей конкурентности. Сравните время до первого токена при разбиении по головам и по токенам. Если выигрыш на 300 тысячах ниже 1,3 раза, цифры vLLM к вашему стенду не переносятся. Отдельно измерьте скорость генерации и число одновременных сессий при DCP и TP, а также точность с NVFP4 и MXFP4 на ваших задачах: потеря качества от квантования в записи не измерена.

**ИТ-директор.** Просите результаты на релизном образе vLLM, не на черновых прогонах. Записывайте в журнал версию образа, GPU, режим TP/DCP, формат KV и спекулятор.

## Связанные материалы

- [Как Kimi K3.1 Pro дошла до GitHub Copilot](copilot.md)
- [Qwen4-35B-A3B и память за пределами активных экспертов](qwen.md)
- [Как подбирать конфигурацию инференса для нескольких LoRA](sagemaker.md)
- [Mistral 5 Nano и Flash требуют разной инфраструктуры](mistral.md)
- [GPT-6 Astra взломала учебную сеть, куда британцы не закладывали ни одного пути взлома](aisi-cyber.md)

## Источники

- [vLLM · инженерный блог](../../_sources/kimiv.md) · [Как обслуживать запросы к Kimi K3.1 Pro](https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-11-04-kimi-k31-pro.md)
- [Moonshot AI · Hugging Face](../../_sources/k31.md) · [Технические характеристики и ограничения K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md)
- [Moonshot AI · GitHub](../../_sources/kimirepo.md) · [Предшествующая архитектура и документация Kimi K3](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md)
- [Kimi Team](../../_sources/kimipdf.md) · [Технический отчёт о предшествующей версии Kimi K3](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf)

[Русский перевод аннотации отчёта](../../_documents/kimi-k3-2026-08.ru.md)

<!-- local-sources -->
## Локальные копии источников

- [Как обслуживать запросы к Kimi K3.1 Pro](../../_documents/originals/kimiv/kimiv.original.md) · [Перевод](../../_documents/originals/kimiv/kimiv.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технические характеристики и ограничения K3.1 Pro](../../_documents/originals/k31/k31.original.md) · [Перевод](../../_documents/originals/k31/k31.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [Предшествующая архитектура и документация Kimi K3](../../_llms/moonshotai--kimi-k3/readme.md) · [Перевод](../../_llms/moonshotai--kimi-k3/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технический отчёт о предшествующей версии Kimi K3](../../_documents/kimi-k3-2026-08.pdf) · [Перевод](../../_documents/kimi-k3-2026-08.full.ru.md) · [Markdown](../../_documents/kimi-k3-2026-08.text.md) · PDF · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
