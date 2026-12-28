---
kind: article
title: Какая LoRA для H3 меняет стиль, а какая — движение
added: '2026-12-19'
date: '2026-12-13'
date_kind: публикации в каталоге 12 и 13 декабря
sources:
- https://neyrolearn.cloud/news/civitai--3054727-lowpolystyle-minimax-moss-krea2-zit-sd/
- https://neyrolearn.cloud/news/civitai--3081769-cxy-kiss-h3/
- https://civitai.com/api/v1/models/3054727
- https://civitai.com/api/v1/models/3081769
languages:
- ru
tags:
- models
- lora
- media
- catalog
- nsfw
models:
- api--minimax-h3
- civitai--3054727
- civitai--3081769
- api--minimax-h3-image-lora
- api--minimax-h3-lora
related:
- articles/2026/h3.md
- articles/2026/civitai.md
- articles/2026/lora-krea.md
text_type: original_analysis_ru
revised: '2026-12-28'
---

# Какая LoRA для H3 меняет стиль, а какая — движение

2026-12-13 · публикации в каталоге 12 и 13 декабря · [2026-W50](../../weeks/2026-W50.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Источники и переводы**
>
> - [LowPolyStyle — LoRA для MiniMax H3: 3D low-poly стиль](../../_documents/originals/nl-3054727/nl-3054727.original.md) · оригинал на русском
> - [Cxy Kiss H3 — LoRA для MiniMax H3: сцены поцелуев в видео](../../_documents/originals/nl-3081769/nl-3081769.original.md) · оригинал на русском
> - [civitai.com/api/v1/models/3054727](../../_documents/feeds/metadata/ref-82c911aa0786.json) · исходные данные, JSON
> - [civitai.com/api/v1/models/3081769](../../_documents/feeds/metadata/ref-0d34894ceb3d.json) · исходные данные, JSON
<!-- /read -->

В середине декабря каталог NeyroLearn опубликовал описания двух LoRA для видеомодели [MiniMax H3](../../_llms/api--minimax-h3/index.md), и они решают разные задачи: [LowPolyStyle](../../_llms/civitai--3054727/index.md) меняет стиль картинки, [Cxy Kiss H3](../../_llms/civitai--3081769/index.md) настраивает движение головы и мимику в ролике. Для реестра адаптеров это пример того, что одинаковая база ещё не означает одинаковый тип применения, а сведения вторичного каталога нужно сверять с Civitai.

## Что произошло

LoRA — небольшой файл дополнительных весов, который подключают к базовой модели и меняют её стиль или поведение без переобучения всей сети. По карточкам, NeyroLearn разместил описание LowPolyStyle 12 декабря, Cxy Kiss H3 — 13 декабря. Оба описания написаны на русском языке по карточкам Civitai.

LowPolyStyle, автор TeraWatt, переводит запросы в стилизованную 3D-графику с угловатыми формами и упрощёнными деталями. Каталог описывает его как адаптер и для изображений, и для видео: видео в режиме text-to-video на базе MiniMax H3. В заголовке карточки также упомянуты MOSS, Krea2, ZIT и SD, но описание названо базой только MiniMax H3. Стиль включается триггер-словом LowPolyStyle_TeraWatt.

Cxy Kiss H3, автор CxyKissLover (в карточке также CxyGodKiss), предназначен для видео с крупными планами лиц. Это бета-версия V0.5. Содержание роликов в разборе не описывается: для нас важны параметры обучения и условия применения.

## Цифры и условия

Все данные ниже взяты из описаний NeyroLearn: [LowPolyStyle](../../_documents/originals/nl-3054727/nl-3054727.original.md) и [Cxy Kiss H3](../../_documents/originals/nl-3081769/nl-3081769.original.md), раздел «Подробнее».

- LowPolyStyle: тип LORA, база MiniMax H3, источник Civitai, одно триггер-слово. Версия, размер файла и параметры обучения в описании не названы.
- Cxy Kiss H3: версия V0.5 Beta, обучение 600 шагов на 40 отобранных клипах, bucket 768, 24 кадра в секунду, Rank и Alpha по 16. Обучали на видеокарте NVIDIA RTX 6000 Pro 96 ГБ.
- Рекомендуемая сила: 0,6–1,2, в примерах автора 1,2 (раздел «Ключевые особенности»).
- Автор противопоставляет набор из 40 клипов прежним версиям, обучавшимся на 200–300 роликах. Меньший ранг нужен для меньшего размера файла.
- Триггер-слова для Cxy Kiss не указаны.

Два маршрута SpicyAPI для H3 — [MiniMax H3 Image LoRA](../../_llms/api--minimax-h3-image-lora/index.md) и [MiniMax H3 LoRA](../../_llms/api--minimax-h3-lora/index.md) — описаны в [отдельном разборе](h3.md).

## Границы доказанного

Даты 12 и 13 декабря относятся к публикациям NeyroLearn. По данным Civitai, версия LowPolyStyle для MiniMax H3 (3475587) вышла 17 ноября в 01:42 по Москве, 16 ноября по UTC. Версия Cxy Kiss H3 (3514273) датирована 12 декабря. В API у LowPolyStyle нашлись восемь отдельных версий для разных баз. Наличие одной записи каталога не означает взаимозаменяемость этих файлов. Утверждения об обучении из вторичного описания отдельно не подтверждены.

Нет независимых проверок качества и воспроизводимых примеров. Для LowPolyStyle не подтверждён состав обучающего набора. Для Cxy Kiss нет лицензии и сведений о происхождении исходных клипов. Наличие маршрута H3 LoRA у SpicyAPI не доказывает, что конкретный файл на нём загрузится.

## Что проверить

**Разработка.** Перед подключением сверьте с карточкой Civitai: тип, базовую ревизию, версию файла, размер и SHA256. Затем запустите каждый адаптер на фиксированном запросе при силе 0, середине рекомендуемого диапазона и верхней границе. Для Cxy Kiss сравните 0,6, 1,0 и 1,2 и посмотрите, не появляются ли артефакты лиц. Если при силе 0 и 1,2 ролики совпадают, адаптер не применяется на этом маршруте.

**Лицензия и хранение.** У обоих адаптеров лицензия не указана, права остаются у авторов. Для личного запуска сверьте разрешения автора на странице модели Civitai: скачивание, запуск у себя, публикация результатов. Для Cxy Kiss H3 в описании названы ролики 18+. В реестр заносите идентификатор модели Civitai, версию, хеш и дату проверки, а описание каталога храните как справку, не как свидетельство.

## Связанные материалы

- [Разделение видеоадаптеров и адаптеров изображений](h3.md)
- [Версия LoRA для SD 1.5 в каталоге Civitai](civitai.md)
- [Как идентифицировать портретный адаптер BEAUTY NSWF](lora-krea.md)

## Источники

Сверка от 28 декабря 2026. Даты версий отделены от публикаций вторичных каталогов.

- [LowPolyStyle · Civitai](https://civitai.com/api/v1/models/3054727) · [технические данные](../../_documents/feeds/catalogs/civitai-first/3054727.json) · [проверка](../../_sources/civ-api-3054727.md)
- [Cxy Kiss H3 · Civitai](https://civitai.com/api/v1/models/3081769) · [технические данные](../../_documents/feeds/catalogs/civitai-first/3081769.json) · [проверка](../../_sources/civ-api-3081769.md)

- [NeyroLearn](../../_sources/nl-3054727.md) · [LowPolyStyle — LoRA для MiniMax H3: 3D low-poly стиль](https://neyrolearn.cloud/news/civitai--3054727-lowpolystyle-minimax-moss-krea2-zit-sd/)
- [NeyroLearn](../../_sources/nl-3081769.md) · [Cxy Kiss H3 — LoRA для MiniMax H3: сцены поцелуев в видео](https://neyrolearn.cloud/news/civitai--3081769-cxy-kiss-h3/)

<!-- local-sources -->
## Локальные копии источников

- [LowPolyStyle — LoRA для MiniMax H3: 3D low-poly стиль](../../_documents/originals/nl-3054727/nl-3054727.original.md) · Снимок страницы · [neyrolearn.cloud](../../_sources/neyrolearn.cloud.md)
- [Cxy Kiss H3 — LoRA для MiniMax H3: сцены поцелуев в видео](../../_documents/originals/nl-3081769/nl-3081769.original.md) · Снимок страницы · [neyrolearn.cloud](../../_sources/neyrolearn.cloud.md)
<!-- /local-sources -->
