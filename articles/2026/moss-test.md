---
kind: article
title: Как проверить генератор на длинном тексте и вёрстке
added: '2026-12-19'
date: '2026-11-28'
date_kind: публикация наборов данных
sources:
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
- https://arxiv.org/abs/2610.23374
- https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench
- https://huggingface.co/datasets/OpenMOSS-Team/RealLayoutArena
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/layout-bboxes.webp
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/layout-control.webp
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/text-rendering.webp
- https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/geometric-art.webp
languages:
- en
tags:
- inference
- evaluation
- media
- research
models:
- openmoss-team--moss-image-sft
- openmoss-team--moss-image-base
related:
- articles/2026/moss.md
- articles/2026/moss-api.md
text_type: original_analysis_ru
revised: '2026-12-21'
---

# Как проверить генератор на длинном тексте и вёрстке

2026-11-28 · публикация наборов данных · [2026-W48](../../weeks/2026-W48.md) · [Исследования и оборудование](../../topics/01.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Источники и переводы**
>
> - [MOSS-Image](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · перевод с английского · 12 мин · [оригинал](../../_llms/openmoss-team--moss-image-base/readme.md)
> - [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.ru.md) · перевод с английского · 1 ч 31 мин · [оригинал, PDF](../../_documents/originals/mossreport/mossreport.original.pdf) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md)
> - [LongLongTextBench (LLTB): длинный текст на сгенерированных изображениях](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.ru.md) · перевод с английского · 4 мин · [оригинал](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.original.md)
> - [RealLayoutArena: интерфейсы, постеры и инфографика для сравнения моделей](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.original.md)
> - [layout-bboxes.webp](../../_media/moss-layout-bboxes.webp) · оригинал, перевода пока нет
> - [layout-control.webp](../../_media/moss-layout-control.webp) · оригинал, перевода пока нет
> - [text-rendering.webp](../../_media/moss-text-rendering.webp) · оригинал, перевода пока нет
> - [geometric-art.webp](../../_media/moss-geometric-art.webp) · оригинал, перевода пока нет
<!-- /read -->

28 ноября 2026 года OpenMOSS опубликовала на Hugging Face наборы задач LongLongTextBench (LLTB) и RealLayoutArena (RLA), которыми измеряли [MOSS-Image-SFT](../../_llms/openmoss-team--moss-image-sft/index.md) и [MOSS-Image-Base](../../_llms/openmoss-team--moss-image-base/index.md). Теперь длинные надписи и расположение элементов можно проверить на тех же задачах, а не по картинкам из презентации. Разбор описывает устройство тестов и способ раздельно измерить ошибки текста и положения.

## Что произошло

Публикацию наборов фиксирует запись от 28 ноября в [README репозитория](../../_llms/openmoss-team--moss-image-base/readme.ru.md). Задачи описаны в карточках [LLTB](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.original.md) · [Перевод](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.ru.md) и [RLA](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.original.md) · [Перевод](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.ru.md). Итоги на них разобраны в [основном материале](moss.md), доступ через сторонний сервис — в [материале об API](moss-api.md).

LLTB содержит 240 задач, по 120 на английском и китайском. Каждая просит страницу с названием, автором и литературным отрывком трёх длин, по 40 задач на язык и длину. RLA содержит 61 задачу с китайским запросом: 21 интерфейс, 20 постеров, 20 инфографик. Холст около одного мегапикселя.

## Цифры и условия

LLTB: четыре изображения на задачу, холст 1024 × 1024, текст читает Qwen2.5-VL-7B-Instruct. Покрытие считают как долю совпавших слов (английский) или символов (китайский) и усредняют поровну по шести группам «язык — длина» ([перевод, приложение G.1](../../_documents/originals/mossreport/mossreport.ru.md)). Цели в среднем 1 339,8 символа, от 444 до 2 863 (таблица 2). Порядок слов метрика не проверяет и лишние слова прямо не штрафует.

RLA: оценщик видит пару изображений и исходный запрос, названия скрыты. Рейтинг строят моделью Брэдли — Терри ([приложение G.2](../../_documents/originals/mossreport/mossreport.ru.md)). Для основной группы: 11 участников, 1420 голосов, оценено 1045 из 3355 пар «задача — участники», 31,1% (таблица 17).

7Bench: 224 задачи и 576 целевых объектов, локализацию определяет автоматический детектор OWL-ViT ([приложение G.4](../../_documents/originals/mossreport/mossreport.ru.md)). Положительное пересечение с целью у MOSS-Image в 445 случаях, у GPT Image 2 в 271 (таблица 19). У GPT Image 2 22 запроса из 224 заблокированы, их заглушки засчитаны нулём. У Ideogram 4 в LLTB 61 отказ из 960 попыток, все в группе EN-short, засчитаны нулём. Без них Mean-6 равен 68,1 вместо 63,5 (таблица 16).

Память: для профиля `minimal`, 50 шагов и одного изображения 1024 × 1024 [README](../../_llms/openmoss-team--moss-image-base/readme.ru.md) называет пик 3,65 ГиБ видеопамяти и 14 ГиБ оперативной с файловым кэшем.

## Границы доказанного

Наборы, оценщиков и прогоны выбрали авторы модели. Независимого повторения нет. Арена оценила не все пары, а доверительные интервалы не учитывают корреляцию голосов одного оценщика (приложение G.2). Сколько человек голосовало, в просмотренных разделах не сказано.

В 7Bench отчёт сам фиксирует расхождение: для Ideogram 4 в его отчёте указан mIoU около 0,69, авторы MOSS-Image измерили 0,2433 и объясняют это вариантом модели, форматом запроса и реализацией оценки (приложение G.4). Цифры конкурентов, полученные этой оценкой, нельзя считать их паспортными.

Лицензия данных: у LLTB в карточке «other», смешанные литературные источники, у RLA отдельный файл со своими границами. Перед коммерческим использованием его нужно прочитать. Карточка LLTB даёт длины английского в словах, отчёт в символах.

## Что проверить

**Разработка.** Соберите 50 своих макетов с двумя строками и областью для каждой. Образец: [тестовый макет](../../_documents/moss-layout-1024.json) с заголовком «НОЧНОЕ НЕБО», схемой орбит и строкой «19:30 · ЗАЛ № 7». Формат рамок `yxyx`, система `abs_centralized`: начало в центре, Y растёт вниз. Заголовок [-448, -432, -320, 432] на холсте 1024 × 1024 занимает пиксели 80–944 по X и 64–192 по Y. Сделайте серии для Base и SFT на одинаковых seed и контрольную без координат.

Считайте отдельно долю строк с полным совпадением (с пунктуацией и подменой кириллицы латиницей), попадание центра рамки в область и долю изображений, где выполнено и то и другое. Расхождения OCR просмотрите вручную. Заявление не подтверждено, если координаты не уменьшают число перестановок строк относительно контроля.

**ИТ-директор.** Замер памяти справедлив только для названной конфигурации. Записывайте холодный старт отдельно от повторных запросов.

## Связанные материалы

- [MOSS-Image и воспроизведение длинных надписей](moss.md)
- [Маршрут MOSS-Image с адаптерами и пересмотр тарифа](moss-api.md)

## Источники

- [OpenMOSS · GitHub](../../_sources/mossrepo.md) · [Релизы, контрольные точки и тесты генератора](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md)
- [OpenMOSS · arXiv](../../_sources/mossreport.md) · [Технический отчёт MOSS-Image](https://arxiv.org/abs/2610.23374)

<!-- local-sources -->
## Локальные копии источников

- [Релизы, контрольные точки и тесты генератора](../../_llms/openmoss-team--moss-image-base/readme.md) · [Перевод](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · MD · [github.com](../../_sources/github.com.md)
- [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.original.pdf) · [Перевод](../../_documents/originals/mossreport/mossreport.ru.md) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md) · PDF · [arxiv.org](../../_sources/arxiv.org.md)
- [LongLongTextBench](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.original.md) · [Перевод](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [RealLayoutArena](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.original.md) · [Перевод](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.ru.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [layout-bboxes.webp](../../_media/moss-layout-bboxes.webp) · WEBP · [github.com](../../_sources/github.com.md)
- [layout-control.webp](../../_media/moss-layout-control.webp) · WEBP · [github.com](../../_sources/github.com.md)
- [text-rendering.webp](../../_media/moss-text-rendering.webp) · WEBP · [github.com](../../_sources/github.com.md)
- [geometric-art.webp](../../_media/moss-geometric-art.webp) · WEBP · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
