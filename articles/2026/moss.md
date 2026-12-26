---
kind: article
title: MOSS-Image и воспроизведение длинных надписей
added: '2026-12-19'
date: '2026-10-16'
date_kind: выход весов
sources:
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
- https://arxiv.org/abs/2610.23374
languages:
- en
tags:
- models
- training
- weights
- research
- media
- evaluation
models:
- openmoss-team--moss-image-base
- openmoss-team--moss-image-sft
related:
- articles/2026/moss-api.md
- articles/2026/moss-test.md
- articles/2026/nano-banana3.md
- articles/2026/images26.md
text_type: original_analysis_ru
revised: '2026-12-21'
---

# MOSS-Image и воспроизведение длинных надписей

2026-10-16 · выход весов · [2026-W42](../../weeks/2026-W42.md) · [Исследования и оборудование](../../topics/01.md) · [Модели и веса](../../topics/02.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Читать полностью**
>
> - [MOSS-Image](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · перевод с английского · 12 мин · [оригинал](../../_llms/openmoss-team--moss-image-base/readme.md)
> - [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.ru.md) · перевод с английского · 1 ч 31 мин · [оригинал, PDF](../../_documents/originals/mossreport/mossreport.original.pdf) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md)
<!-- /read -->

Команда OpenMOSS (MOSI.AI) 16 октября 2026 года открыла код и веса двух моделей генерации изображений, [MOSS-Image-Base](../../_llms/openmoss-team--moss-image-base/index.md) и [MOSS-Image-SFT](../../_llms/openmoss-team--moss-image-sft/index.md), с 5 млрд параметров в основной сети. Авторы заявляют сильную отрисовку длинных надписей и управление вёрсткой, поэтому модель стоит проверить тем, кто делает постеры, инфографику и интерфейсные макеты. Все цифры в отчёте получены самими авторами.

## Что произошло

По [README репозитория](../../_llms/openmoss-team--moss-image-base/readme.ru.md) выход состоялся 16 октября. Base — базовая text-to-image модель, SFT дообучена из неё на отобранных данных. В тот же день заявлена поддержка в SGLang, vLLM-Omni и ComfyUI. Технический отчёт README датирует 19 октября, карточка источника в книге — 16 октября. Доступ через платформу MOSI API открыт 20 октября. Доступ через сторонний API описан в [разборе API](moss-api.md), методика проверки — в [разборе тестов](moss-test.md).

Устройство по [отчёту](../../_documents/originals/mossreport/mossreport.ru.md): диффузионный трансформер с единым потоком, обученный с нуля (раздел 2). Текстовый энкодер Qwen3.5-9B заморожен и в 5 млрд не входит (приложение A.1, таблица 5). Подписи и макеты идут через один текстовый канал, лимит текста на финальных этапах 4 096 токенов. Корпус сократили примерно с 5 до 3 млрд картинок дедупликацией и удалением сгенерированных (раздел 3.1). Улучшитель запросов Layout PE работает на GPT-6 при выводе и в веса не входит (раздел 4).

## Цифры и условия

На LongLongTextBench покрытие текста Mean-6 у MOSS-Image 96,3 ([перевод, таблица 4](../../_documents/originals/mossreport/mossreport.ru.md)). Это лучший результат среди моделей с открытыми весами в таблице: у Qwen Image 2512 64,9, у Ideogram 4.0 63,5. Среди закрытых систем GPT Image 2 получает 99,0, Nano Banana Pro 96,6. На самых длинных текстах MOSS-Image набирает 97,1 для английского и 92,4 для китайского. Оценка относится к базовой модели без улучшителя запросов (раздел 5.1).

На 7Bench средний IoU по найденным объектам 0,88 и Layout AUC 0,70 против 0,44 и 0,20 у Ideogram 4.0 ([таблица 3](../../_documents/originals/mossreport/mossreport.ru.md)).

В человеческой арене RealLayoutArena связка «MOSS-Image + Layout PE» набрала 1698,70 Elo и заняла второе место после GPT Image 2 с 1844,35 (раздел 5.3). Если все генераторы получают один и тот же улучшенный запрос, MOSS-Image даёт 1807,34 (доверительный интервал 1727,44–1887,24) против 1748,51 у ERNIE Image (раздел 5.4.2). Эти интервалы пересекаются.

## Границы доказанного

Независимого повторения в локальных файлах нет. Наборы задач и оценщиков выбрали авторы модели. Числа других моделей на LongTextBench взяты из публичных отчётов, остальное авторы измеряли сами (раздел 5.1).

Второе место на арене относится к связке с GPT-6. Результата без внешнего агента для сквозного сравнения в отчёте нет. Для короткого запроса оценка 1081,70 (раздел 5.4.1).

Отчёт не описывает SFT: оценки даны для базовой модели. README лишь говорит, что в одном примере SFT группирует текст чище. Лицензия в README указана только для кода пайплайна (Apache License 2.0), лицензия весов в локальных копиях не найдена. Модель не принимает референсные изображения и не редактирует их (раздел 8).

Переводчик отметил: рисунок 4 и формулы (3), (4) восстановлены по смыслу, текст говорит о трёх этапах обучения, а таблица 1 перечисляет четыре.

## Что проверить

**Разработка.** Прогоните Base и SFT на 30–50 ваших макетах с длинными заголовками и числами. Фиксируйте разрешение, шаги и seed. Считайте долю дословно верных строк и сравните с текущей моделью. LLTB охватывает только английский и китайский: если на кириллице доля заметно ниже, перенос заявления не подтверждён.

**Лицензия.** Открытым подтверждён только код пайплайна (Apache-2.0). У весов в карточке `license: null`, Apache-2.0 для всего выпуска называет лишь SpicyAPI. Запишите лицензию весов, когда авторы её укажут. Посчитайте отдельно стоимость внешнего GPT-6 для Layout PE: без него результат сквозной арены не воспроизвести.

**CISO.** Пример README использует `trust_remote_code=True`, то есть исполняет код из репозитория. Закрепите ревизию и прочитайте код до первого запуска.

## Связанные материалы

- [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](moss-api.md)
- [Как проверить генератор на длинном тексте и вёрстке](moss-test.md)
- [Nano Banana 3 разбирает картинку на слои и меняет один предмет, не трогая остальное](nano-banana3.md)
- [Images 2.6 рисует быстрее и собирает GIF, а сложность сцены и качество теперь настраивают отдельно](images26.md)

## Источники

- [OpenMOSS · GitHub](../../_sources/mossrepo.md) · [Релизы, контрольные точки и тесты генератора](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md)
- [OpenMOSS · arXiv](../../_sources/mossreport.md) · [Технический отчёт MOSS-Image](https://arxiv.org/abs/2610.23374)

<!-- local-sources -->
## Локальные копии источников

- [Релизы, контрольные точки и тесты генератора](../../_llms/openmoss-team--moss-image-base/readme.md) · [Перевод](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.original.pdf) · [Перевод](../../_documents/originals/mossreport/mossreport.ru.md) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
<!-- /local-sources -->
