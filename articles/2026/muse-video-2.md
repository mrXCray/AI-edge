---
kind: article
title: 'Muse Video 2 берёт плату и за исходный ролик, а не только за результат'
added: '2026-12-23'
date: '2026-12-16'
date_kind: релиз
sources:
- https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/
- https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2
- https://dev.meta.ai/docs/muse-video
- https://dev.meta.ai/docs/pricing-rate-limits
languages:
- en
tags:
- media
- multimodal
- api
- economics
models:
- api--muse-video-2
- api--muse-image-2
related:
- articles/2026/seedance.md
- articles/2026/flash-billing.md
- articles/2026/kuaishou.md
- articles/2026/omni12.md
text_type: original_analysis_ru
---

# Muse Video 2 берёт плату и за исходный ролик, а не только за результат

2026-12-16 · релиз · [2026-W51](../../weeks/2026-W51.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Читать полностью**
>
> - [Представляем Muse Video 2 и Muse Image 2: новые способы творить с Muse](../../_documents/originals/muse-video-fb/muse-video-fb.ru.md) · перевод с английского · 4 мин · [оригинал](../../_documents/originals/muse-video-fb/muse-video-fb.original.md)
> - [Начните творить с Muse Image 2 и Muse Video 2](../../_documents/originals/muse-video-dev/muse-video-dev.ru.md) · перевод с английского · 12 мин · [оригинал](../../_documents/originals/muse-video-dev/muse-video-dev.original.md)
> - [Генерация видео с Muse Video 2](../../_documents/originals/muse-video-docs/muse-video-docs.ru.md) · перевод с английского · 14 мин · [оригинал](../../_documents/originals/muse-video-docs/muse-video-docs.original.md)
> - [Цены и лимиты запросов](../../_documents/originals/muse-pricing/muse-pricing.ru.md) · перевод с английского · 12 мин · [оригинал](../../_documents/originals/muse-pricing/muse-pricing.original.md)
<!-- /read -->

Meta 16 декабря 2026 года выпустила Muse Video 2 и Muse Image 2: первая делает ролики со звуком длиной до 30 секунд, вторая создаёт и правит изображения. Обе работают в приложениях Meta и доступны разработчикам через API. Секунда готового видео стоит 0,08 доллара, и столько же стоит каждая секунда ролика, который вы подали на правку или продолжение. Поэтому монтаж из нескольких кусков обходится заметно дороже, чем кажется по прайсу.

## Что произошло

О запуске для пользователей Meta сообщила в [новости от 16 декабря](../../_documents/originals/muse-video-fb/muse-video-fb.ru.md): модели появились в Muse, Meta AI, Instagram, Edits, WhatsApp и Messenger. [Статья для разработчиков](../../_documents/originals/muse-video-dev/muse-video-dev.ru.md) датирована 15 декабря.

В API это два идентификатора, `muse-video-2.0` и `muse-image-2.0`. Видеомодель принимает текст, до 20 изображений, до 5 роликов и до 5 звуковых фрагментов. Она умеет создать клип, продолжить его с последнего кадра, изменить готовый ролик, сохранить персонажа и голос по образцам ([документация](../../_documents/originals/muse-video-docs/muse-video-docs.ru.md)). [Muse Video 2](../../_llms/api--muse-video-2/index.md) и [Muse Image 2](../../_llms/api--muse-image-2/index.md) уже перепродают SpicyAPI и Kie.ai, эти маршруты записаны в карточках.

## Цифры и условия

Условия из [документации](../../_documents/originals/muse-video-docs/muse-video-docs.ru.md) на 23 декабря:

- длительность клипа от 4 до 30 секунд, по умолчанию 10;
- разрешение только 720p, 24 кадра в секунду, шесть соотношений сторон;
- рендер обычно занимает от одной до четырёх минут, файл хранится 30 дней;
- входное видео должно точно совпадать по размеру кадра и частоте, иначе запрос вернёт ошибку. Суммарная длина входных роликов не больше 30 секунд.

[Прайс](../../_documents/originals/muse-pricing/muse-pricing.ru.md): 0,08 доллара за секунду результата и 0,08 за секунду входного видео. Звук и картинки-образцы входят в цену. Изображение стоит 0,01 доллара. Лимит команды составляет 20 запросов на видео и 150 запросов на изображения в минуту.

Посчитаем на примере. Клип в 10 секунд с нуля стоит 0,80 доллара. Правка такого же клипа с сохранением длины стоит уже 1,60: десять секунд входа и десять выхода. Минутный ролик из двух кусков по 30 секунд, где второй продолжает первый, обойдётся в 7,20 доллара вместо 4,80.

## Границы доказанного

Сравнений с другими моделями Meta не привела: ни таблицы тестов, ни размера модели, ни сведений об обучающих данных в сохранённых текстах нет. Отзывы партнёров в статье для разработчиков собраны самой компанией.

Ограничения Meta называет прямо. Персонаж по образцам сохраняется «не всегда точно», голос может измениться от клипа к клипу, мелодия при продолжении может сбиться. Один и тот же запрос способен пройти проверку безопасности в одном прогоне и не пройти в другом. Сгенерированный, но заблокированный ролик получает статус `failed`. Берут ли за него деньги, в прайсе для видео не сказано, хотя для Muse Image 1 написано, что отклонённые картинки не оплачиваются.

Режим без хранения данных на видео не распространяется: запрос, образцы и готовый файл лежат у Meta. Знаменитости, национальные политики и герои крупных студий заблокированы. Невидимая метка Content Seal упомянута для изображений и видео, созданных в Muse и Meta AI. Про результаты API этого в новости не сказано.

## Что проверить

**Производство роликов.** Соберите одну и ту же минутную сцену двумя способами: продолжением клипов и отдельными клипами с общими образцами. Запишите цену, число неудачных попыток и заметные скачки голоса. Если удачным выходит каждый третий клип, реальная секунда стоит 0,24 доллара.

**Разработка.** Сделайте намеренно запрещённый запрос и посмотрите на счёт. Так станет ясно, оплачиваются ли заблокированные ролики. Скачивание поставьте сразу после завершения задачи, потому что через 30 дней файл удалят.

**CISO.** Не отправляйте в образцы лица сотрудников и закрытые макеты, пока не согласован срок хранения.

## Связанные материалы

- [Seedance 2.6 в журнале SpicyAPI](seedance.md)
- [Как SpicyAPI считает секунды видео в Seedance 2.6 Flash](flash-billing.md)
- [Что квартальный отчёт Kuaishou говорит о внедрении видеогенерации](kuaishou.md)
- [Gemini Omni 1.2 Flash снимает 15 секунд за доллар и правит ролик в разговоре](omni12.md)

## Источники

- [Meta](../../_sources/muse-video-fb.md) · [Meta встроила Muse Video 2 и Muse Image 2 в свои приложения](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/)
- [Connor Treacy, Nick Pezzotti, Young Han · Meta](../../_sources/muse-video-dev.md) · [Как начать работу с Muse Image 2 и Muse Video 2](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)
- [Meta](../../_sources/muse-video-docs.md) · [Документация Muse Video 2: параметры, ограничения, примеры запросов](https://dev.meta.ai/docs/muse-video)
- [Meta](../../_sources/muse-pricing.md) · [Цены и лимиты Meta Model API](https://dev.meta.ai/docs/pricing-rate-limits)

<!-- local-sources -->
## Локальные копии источников

- [Meta встроила Muse Video 2 и Muse Image 2 в свои приложения](../../_documents/originals/muse-video-fb/muse-video-fb.original.md) · Снимок страницы · [Перевод](../../_documents/originals/muse-video-fb/muse-video-fb.ru.md) · [about.fb.com](../../_sources/about.fb.com.md)
- [Как начать работу с Muse Image 2 и Muse Video 2](../../_documents/originals/muse-video-dev/muse-video-dev.original.md) · Снимок страницы · [Перевод](../../_documents/originals/muse-video-dev/muse-video-dev.ru.md) · [dev.meta.ai](../../_sources/dev.meta.ai.md)
- [Документация Muse Video 2: параметры, ограничения, примеры запросов](../../_documents/originals/muse-video-docs/muse-video-docs.original.md) · Снимок страницы · [Перевод](../../_documents/originals/muse-video-docs/muse-video-docs.ru.md) · [dev.meta.ai](../../_sources/dev.meta.ai.md)
- [Цены и лимиты Meta Model API](../../_documents/originals/muse-pricing/muse-pricing.original.md) · Снимок страницы · [Перевод](../../_documents/originals/muse-pricing/muse-pricing.ru.md) · [dev.meta.ai](../../_sources/dev.meta.ai.md)
<!-- /local-sources -->
