---
kind: article
title: Голосовую модель сжали до 0,7 МБ, и теперь она говорит прямо на странице без сервера
added: '2026-12-26'
date: '2026-12-22'
date_kind: проект
sources:
- https://news.ycombinator.com/item?id=51000025
- https://mesmer.tools/free-tools/tts-generator
- https://huggingface.co/mesmertech/mesm-tts
- https://huggingface.co/mesmertech/mesm-tts/blob/40a3b2aa25ac9f1eea64b7ecb1da39891590820e/benchmarks/README.md
- https://huggingface.co/hexgrad/Kokoro-82M
- https://huggingface.co/gradium/phonon-31m-en
- https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1
languages:
- en
tags:
- community
- media
- inference
models:
- hf/2026-11-05/8e/mesmertech--mesm-tts
- hexgrad--kokoro-82m
- gradium--phonon-31m-en
- sahilmahendrakar--paradee-8m-v1.1
- api--claude-opus-5.5
- api--gemini-4-neon
related:
- articles/2026/voxtral3.md
- articles/2026/onkey.md
- articles/2026/smolmaxxing.md
- articles/2026/needle.md
text_type: original_analysis_ru
revised: '2026-12-28'
---

# Голосовую модель сжали до 0,7 МБ, и теперь она говорит прямо на странице без сервера

2026-12-22 · проект · [2026-W52](../../weeks/2026-W52.md) · [Проекты сообщества](../../topics/07.md) · [Генеративные сервисы и LoRA](../../topics/03.md)

<!-- read -->
> **Источники и переводы**
>
> - [Mesmer: синтез речи в 0,7 МБ прямо в браузере](../../_documents/originals/mesmer-tts/mesmer-tts.ru.md) · перевод части с английского · 3 мин · [фрагмент](../../_documents/originals/mesmer-tts/mesmer-tts.original.md) · сохранён фрагмент: Переведены пост и выбранные реплики. Дискуссия сохранена частично
> - [Mesmer: страница генератора речи с моделью на 578 КБ](../../_documents/originals/mesmer-page/mesmer-page.ru.md) · перевод с английского · 13 мин · [оригинал](../../_documents/originals/mesmer-page/mesmer-page.original.md)
> - [Mesmer. Десять английских голосов и движок для браузера](../../_documents/originals/mesm-doc/mesm-doc.ru.md) · перевод с английского · 21 мин · [оригинал](../../_documents/originals/mesm-doc/mesm-doc.original.md)
> - [Как измеряли размер, задержку и качество Mesmer](../../_documents/originals/mesm-tests/mesm-tests.ru.md) · перевод с английского · 17 мин · [оригинал](../../_documents/originals/mesm-tests/mesm-tests.original.md)
> - [Kokoro. Синтез речи с 82 млн параметров](../../_documents/originals/kokoro82/kokoro82.ru.md) · перевод с английского · 5 мин · [оригинал](../../_documents/originals/kokoro82/kokoro82.original.md)
> - [Английская речевая модель Phonon](../../_documents/originals/phonon31/phonon31.ru.md) · перевод с английского · 9 мин · [оригинал](../../_documents/originals/phonon31/phonon31.original.md)
> - [Архитектура и обучение Paradee](../../_documents/originals/paradee8/paradee8.ru.md) · перевод с английского · 9 мин · [оригинал](../../_documents/originals/paradee8/paradee8.original.md)
<!-- /read -->

22 декабря 2026 года разработчик под именем mesmertech показал Mesmer, синтез речи весом 0,7 МБ. Это меньше одной фотографии с телефона. Модель открывается вместе со страницей и озвучивает текст прямо в браузере, в сотни раз быстрее обычной речи.

## Что произошло

За основу взяли Kokoro, известную открытую модель для озвучки. Её дистиллировали: маленькую сеть учили повторять ответы большой. На это ушёл день работы в Google Colab. Сама сеть занимает около 400 КБ в сжатом виде, остальное — программа, которая её запускает.

Скорость подняли необычным способом. Автор поручил модели Neon перебирать варианты кода и оставлять те, что быстрее. В прошлый раз он делал то же с Opus 5.5 и упёрся в потолок. Дальше скорость росла только за счёт качества. [По его словам](../../_documents/originals/mesmer-tts/mesmer-tts.ru.md), теперь вышло в 4–5 раз быстрее прежней версии.

## Цифры и условия

| Показатель | Значение |
| --- | --- |
| Вариант по умолчанию, Heart v3 | Сжатая модель 0,65 МБ. Первая загрузка 0,98 МБ |
| Компактная Heart v4 | Сжатая модель 0,41 МБ. Первая загрузка 0,74 МБ |
| Скорость v3 и v4 относительно речи | 990× и 1326× при Relaxed SIMD, 596× и 865× при SIMD128 |
| Интерес на Hacker News | 244 балла |

## Границы доказанного

В [методике автора](../../_documents/originals/mesm-tests/mesm-tests.original.md) · [Перевод](../../_documents/originals/mesm-tests/mesm-tests.ru.md) и [описании моделей](../../_documents/originals/mesm-doc/mesm-doc.original.md) · [Перевод](../../_documents/originals/mesm-doc/mesm-doc.ru.md) описана проверка на одном потоке с WebAssembly в V8 под Node.js. Для теста отобрали 200 фрагментов WikiText-103. Это сравнение вариантов на стенде разработчика. Скорость на конкретном телефоне требует отдельного замера.

![Сравнение вариантов Heart по данным автора](../../_media/mesm-doc/browser_v3.png)

При обучении самая маленькая модель шумела, а длинные тексты превращались в бессмыслицу. Автор пишет, что недавно исправил и то и другое. Слабое место — сокращения, военные звания и диапазоны дат. Тому, кто спросил о таких текстах, автор посоветовал другую модель, Phonon. По его словам, она звучит богаче, но работает гораздо медленнее: на процессоре компьютера всего в 3–4 раза быстрее речи, на iPhone — в 1–2 раза.

О русском языке ничего не сказано. Рассчитывать на него не стоит. Остальные голоса, кроме одного, пока крупнее и примерно впятеро медленнее. Ужать модель ещё сильнее и сохранить сходство с Kokoro, по мнению автора, будет трудно.

Интересна и оговорка о коде. Когда попросили исходники, автор честно ответил, что движок получен автоматическим перебором, и предложил спросившему: пусть в нём разберётся ваш ИИ-помощник. Значит, человек целиком этот код, возможно, не читал. Для забавы это нормально, а в рабочий продукт такой файл брать рискованно.

## Что проверить

- Вставьте свой текст с числами, датами и сокращениями.
- Откройте страницу на старом телефоне и засеките время.
- Послушайте три минуты подряд: исправлены ли шум и сбои на длинном тексте.
- Проверьте лицензию исходной модели Kokoro, если речь о продукте.

## Связанные материалы

[mesm-tts](../../_llms/hf/2026-11-05/8e/mesmertech--mesm-tts/index.md) · [Kokoro-82M](../../_llms/hexgrad--kokoro-82m/index.md) · [phonon-31m-en](../../_llms/gradium--phonon-31m-en/index.md) · [Paradee-8M-v1.1](../../_llms/sahilmahendrakar--paradee-8m-v1.1/index.md) · [Claude Opus 5.5](../../_llms/api--claude-opus-5.5/index.md) · [Gemini 4 Neon](../../_llms/api--gemini-4-neon/index.md)

- [Voxtral 3 собирает голосового агента за 4 цента в минуту, но номера и фамилии путает в каждой пятой записи](voxtral3.md)
- [Программа OnKey слушает Spotify, выучивает мелодию и показывает, где вы поёте мимо нот](onkey.md)
- [Модель на 16 млрд параметров запустили на iPad 2013 года, пользы пока мало, но приёмы пригодятся](smolmaxxing.md)
- [Модель на 29 МБ управляет умным домом по простым просьбам, но путается, если просьба не прямая](needle.md)

## Источники

- [mesmertech](../../_sources/mesmer-tts.md) · [Mesmer: синтез речи в 0,7 МБ прямо в браузере](https://news.ycombinator.com/item?id=51000025)

<!-- local-sources -->
## Локальные копии источников

- [Mesmer: синтез речи в 0,7 МБ прямо в браузере](../../_documents/originals/mesmer-tts/mesmer-tts.original.md) · Снимок страницы · [Перевод](../../_documents/originals/mesmer-tts/mesmer-tts.ru.md) · [news.ycombinator.com](../../_sources/news.ycombinator.com.md)
- [Mesmer: страница генератора речи с моделью на 578 КБ](../../_documents/originals/mesmer-page/mesmer-page.original.md) · [Перевод](../../_documents/originals/mesmer-page/mesmer-page.ru.md) · Снимок страницы · [у издателя](https://mesmer.tools/free-tools/tts-generator) · [mesmer.tools](../../_sources/mesmer.tools.md)
<!-- /local-sources -->

## Дополнение к источникам

Авторское изложение по дополнительным материалам.

- mesmertech · [mesm-tts: ten tiny English voices, up to 1,300× faster than real time in WebAssembly](https://huggingface.co/mesmertech/mesm-tts) · [Mesmer. Десять английских голосов и движок для браузера](../../_sources/mesm-doc.md). [Оригинал в книге](../../_documents/originals/mesm-doc/mesm-doc.original.md) · [Перевод](../../_documents/originals/mesm-doc/mesm-doc.ru.md)
- mesmertech · [Benchmarks: data and methodology](https://huggingface.co/mesmertech/mesm-tts/blob/40a3b2aa25ac9f1eea64b7ecb1da39891590820e/benchmarks/README.md) · [Как измеряли размер, задержку и качество Mesmer](../../_sources/mesm-tests.md). [Оригинал в книге](../../_documents/originals/mesm-tests/mesm-tests.original.md) · [Перевод](../../_documents/originals/mesm-tests/mesm-tests.ru.md)
- hexgrad · [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) · [Kokoro. Синтез речи с 82 млн параметров](../../_sources/kokoro82.md). [Оригинал в книге](../../_documents/originals/kokoro82/kokoro82.original.md) · [Перевод](../../_documents/originals/kokoro82/kokoro82.ru.md)
- gradium · [Phonon-31M-EN](https://huggingface.co/gradium/phonon-31m-en) · [Английская речевая модель Phonon](../../_sources/phonon31.md). [Оригинал в книге](../../_documents/originals/phonon31/phonon31.original.md) · [Перевод](../../_documents/originals/phonon31/phonon31.ru.md)
- sahilmahendrakar · [Paradee-8M-v1.1](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1) · [Архитектура и обучение Paradee](../../_sources/paradee8.md). [Оригинал в книге](../../_documents/originals/paradee8/paradee8.original.md) · [Перевод](../../_documents/originals/paradee8/paradee8.ru.md)
