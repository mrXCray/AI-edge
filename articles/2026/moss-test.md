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
---

# Как проверить генератор на длинном тексте и вёрстке

2026-11-28 · публикация наборов данных · [2026-W48](../../weeks/2026-W48.md) · [Исследования и оборудование](../../topics/01.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Читать полностью**
>
> - [MOSS-Image](../../_llms/openmoss-team--moss-image-base/readme.ru.md) · перевод с английского · 12 мин · [оригинал](../../_llms/openmoss-team--moss-image-base/readme.md)
> - [Технический отчёт MOSS-Image](../../_documents/originals/mossreport/mossreport.ru.md) · перевод с английского · 1 ч 30 мин · [оригинал, PDF](../../_documents/originals/mossreport/mossreport.original.pdf) · [Markdown](../../_documents/originals/mossreport/mossreport.text.md)
> - [LongLongTextBench](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.original.md) · оригинал, перевода пока нет
> - [RealLayoutArena](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.original.md) · оригинал, перевода пока нет
> - [layout-bboxes.webp](../../_media/moss-layout-bboxes.webp) · оригинал, перевода пока нет
> - [layout-control.webp](../../_media/moss-layout-control.webp) · оригинал, перевода пока нет
> - [text-rendering.webp](../../_media/moss-text-rendering.webp) · оригинал, перевода пока нет
> - [geometric-art.webp](../../_media/moss-geometric-art.webp) · оригинал, перевода пока нет
<!-- /read -->

Команда [MOSS-Image-SFT](../../_llms/openmoss-team--moss-image-sft/index.md) сообщила о доступности LongLongTextBench и RealLayoutArena. Это продолжение октябрьской публикации. Для прикладной проверки важны две независимые ошибки. Генератор может верно написать слова, но поставить цену рядом с другим товаром. Может случиться и обратное.

Разметьте строки и ожидаемую привязку каждой строки к элементу макета. Сравните [MOSS-Image-Base](../../_llms/openmoss-team--moss-image-base/index.md) с дообученной версией при одинаковом размере изображения. Если используете распознавание текста, вручную проверьте выборку расхождений. Ошибки OCR иначе попадут в оценку генератора.

[LongLongTextBench](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench) · [RealLayoutArena](https://huggingface.co/datasets/OpenMOSS-Team/RealLayoutArena)

## Как отдельно измерить ошибки текста и расположения

Откройте [тестовый макет](../../_documents/moss-layout-1024.json). В нём три области. Вверху должно быть написано «НОЧНОЕ НЕБО», посередине — схема орбит, внизу — «19:30 · ЗАЛ № 7». Точка, двоеточие и знак номера позволяют заметить ошибки в коротких строках. Пример составлен для этой проверки. Иллюстрации ниже взяты у авторов и показывают другие задания.

Вставьте JSON целиком в поле запроса Gradio и задайте холст 1024 × 1024. Для каждой версии модели сделайте серию с одинаковым набором начальных значений генератора случайных чисел. В контрольном варианте оставьте описание и точный текст строк, убрав явные координаты. Запишите версию весов, число шагов и разрешение.

В формате `yxyx` сначала задаётся верхняя граница, затем левая, нижняя и правая. В `abs_centralized` начало координат расположено в центре. Поэтому прямоугольник заголовка `[-448, -432, -320, 432]` на холсте 1024 × 1024 занимает пиксели от 80 до 944 по горизонтали и от 64 до 192 по вертикали. Увеличение X смещает элемент вправо, увеличение Y — вниз.

| Проверка | Как посчитать |
| --- | --- |
| Точный текст | Доля строк с полным совпадением, включая пунктуацию. Отдельно проверить подмену кириллицы похожими латинскими буквами. |
| Положение | Для каждой распознанной строки проверить, попал ли центр рамки в отведённую область. Отдельно считать пропуски. |
| Готовность к публикации | Доля изображений, где обе строки одновременно точны, расположены в своих областях и отсутствуют лишние надписи. |

## Память и время

В [README авторов](../../_llms/openmoss-team--moss-image-base/readme.md) · [Перевод](../../_llms/openmoss-team--moss-image-base/readme.ru.md) для профиля `minimal` приведён замер при 50 шагах и одном изображении 1024 × 1024. Пик выделенной памяти GPU составил 3,65 ГиБ, зарезервированной — 3,85 ГиБ. Занято 14 ГиБ системной памяти с учётом файлового кеша. В этом режиме веса DiT остаются в оперативной памяти, а части модели для обработки текста и декодирования читаются по мере необходимости. Замер относится к конкретной конфигурации. При сравнении режимов разделяйте холодный старт и повторные запросы.

## Примеры OpenMOSS

**Рамки элементов макета** · [оригинал](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/layout-bboxes.webp)

![Рамки элементов макета](../../_media/moss-layout-bboxes.webp)

**Управление расположением элементов** · [оригинал](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/layout-control.webp)

![Управление расположением элементов](../../_media/moss-layout-control.webp)

**Воспроизведение надписей** · [оригинал](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/text-rendering.webp)

![Воспроизведение надписей](../../_media/moss-text-rendering.webp)

**Геометрическая композиция** · [оригинал](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/geometric-art.webp)

![Геометрическая композиция](../../_media/moss-geometric-art.webp)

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
- [LongLongTextBench](../../_documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.original.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [RealLayoutArena](../../_documents/originals/doc-db1ba8254678/doc-db1ba8254678.original.md) · MD · [huggingface.co](../../_sources/huggingface.co.md)
- [layout-bboxes.webp](../../_media/moss-layout-bboxes.webp) · WEBP · [github.com](../../_sources/github.com.md)
- [layout-control.webp](../../_media/moss-layout-control.webp) · WEBP · [github.com](../../_sources/github.com.md)
- [text-rendering.webp](../../_media/moss-text-rendering.webp) · WEBP · [github.com](../../_sources/github.com.md)
- [geometric-art.webp](../../_media/moss-geometric-art.webp) · WEBP · [github.com](../../_sources/github.com.md)
<!-- /local-sources -->
