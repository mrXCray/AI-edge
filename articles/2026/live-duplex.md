---
kind: article
title: 'Gemini Live Duplex 1 слушает и смотрит, пока говорит, и может вас перебить'
added: '2026-12-26'
date: '2026-12-16'
date_kind: релиз
sources:
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/
languages:
- en
tags:
- models
- api
- multimodal
- agents
- economics
models:
- api--gemini-live-duplex-1
- api--gemini-live-1
- api--gemini-4-live
related:
- articles/2026/gemini-4-live.md
- articles/2026/gpt-live12.md
- articles/2026/voxtral3.md
- articles/2026/gemini-voice.md
text_type: original_analysis_ru
---

# Gemini Live Duplex 1 слушает и смотрит, пока говорит, и может вас перебить

2026-12-16 · релиз · [2026-W51](../../weeks/2026-W51.md) · [Корпоративные продукты и ИТ](../../topics/06.md) · [Модели и веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [Google показала Gemini Live 1 и Gemini Live Duplex 1](../../_documents/originals/gemini-duplex1/gemini-duplex1.ru.md) · перевод с английского · 13 мин · [оригинал](../../_documents/originals/gemini-duplex1/gemini-duplex1.original.md)
<!-- /read -->

Google 16 декабря 2026 года выпустила две голосовые модели. Gemini Live Duplex 1 ведёт разговор без очереди: поддакивает, перебивает и видит камеру, даже когда говорит сама. Gemini Live 1 обычная, по очереди, зато лучше выполняет поручения.

## Что произошло

Голосовые помощники до сих пор работали как рация: один говорит, другой ждёт. Скажешь «ага» посреди ответа, и он замолкает. [Duplex 1](../../_documents/originals/gemini-duplex1/gemini-duplex1.ru.md) держит три непрерывных потока: ваше видео, ваш голос и свой. Поэтому «ага» её не сбивает, а ошибку на рисунке она замечает на полуслове.

[Gemini Live Duplex 1](../../_llms/api--gemini-live-duplex-1/index.md) предлагают для живой совместной работы, [Gemini Live 1](../../_llms/api--gemini-live-1/index.md) для колл-центров и агентов на 70 с лишним языках. Вторая уже работает в мобильном приложении Gemini.

## Цифры и условия

| Показатель | Duplex 1 | Live 1 | [Gemini 4 Live](../../_llms/api--gemini-4-live/index.md) |
| --- | ---: | ---: | ---: |
| Индекс Artificial Analysis | 90,9 | 89,6 | 86,6 |
| Задачи на разных языках, Tau-Bench 3.0 | 82,0% | 88,0% | 79,2% |
| Общение с видео, LiveAV-Bench | 72,8 | 66,6 | 62,3 |
| В нём же: ум | 62,3 | 63,7 | 60,9 |
| В нём же: скорость | 93,2 | 88,7 | 78,3 |

Между ними в общем индексе стоит Phonic 1.1 с 90,2.

Как модель справляется с перебиваниями и посторонней речью, проверили на Full-Duplex-Bench: 88,4% против 80,1% у GPT-Live-1.

Повторный вход из кэша дешевле на 95%. Для долгих звонков это главная статья экономии, ведь история разговора отправляется снова и снова.

## Границы доказанного

LiveAV-Bench придумала сама Google и первой в нём победила. Методика опубликована, чужих проверок пока нет.

По уму Duplex чуть слабее обычной Live 1, а поручения выполняет заметно хуже. Живость куплена не даром.

Google сама называет новый риск: поддакивание можно принять за согласие. Человек говорит об опасном, а модель кивает «угу». Проверки на это сделаны, результаты вынесены в карточки моделей.

Цены за минуту в анонсе нет. Живое видео тратит токены непрерывно, даже когда все молчат.

## Что проверить

- Для заказов и записи на приём берите Live 1, для обучения и мозгового штурма — Duplex.
- Расскажите модели о чём-то недопустимом и послушайте, поддакивает ли она.
- Поговорите в шумной комнате, где рядом беседуют другие. Кого она слушает?
- Измерьте расход за час молчания с включённой камерой.
- Подтверждение денег и договоров принимайте только явным «да» в ответ на прямой вопрос.

## Связанные материалы

- [Gemini 4 Live отвечает за 0,39 секунды и сама вступает в разговор, когда меняется картинка](gemini-4-live.md)
- [ChatGPT смотрит, слушает и говорит одновременно, но может принять пропущенный шаг за выполненный](gpt-live12.md)
- [Voxtral 3 собирает голосового агента за 4 цента в минуту, но номера и фамилии путает в каждой пятой записи](voxtral3.md)
- [Gemini 3.8 получила голоса на заказ и говорящее лицо, а чужой голос копирует только с записанного согласия](gemini-voice.md)

## Источники

- [Google DeepMind](../../_sources/gemini-duplex1.md) · [Google показала Gemini Live 1 и Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

<!-- local-sources -->
## Локальные копии источников

- [Google показала Gemini Live 1 и Gemini Live Duplex 1](../../_documents/originals/gemini-duplex1/gemini-duplex1.original.md) · Снимок страницы · [Перевод](../../_documents/originals/gemini-duplex1/gemini-duplex1.ru.md) · [blog.google](../../_sources/blog.google.md)
<!-- /local-sources -->
