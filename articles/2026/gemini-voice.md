---
kind: article
title: 'Gemini 3.8 получила голоса на заказ и говорящее лицо, а чужой голос копирует только с записанного согласия'
added: '2026-12-26'
date: '2026-09-23'
date_kind: релиз
sources:
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech/
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-with-live-avatar/
languages:
- en
tags:
- media
- api
- models
- security
models:
- api--gemini-3.8-flash-tts
- api--gemini-3.8-flash-lite-tts
related:
- articles/2026/gemini-4-live.md
- articles/2026/voxtral3.md
- articles/2026/gemini-agent.md
- articles/2026/influence.md
text_type: original_analysis_ru
---

# Gemini 3.8 получила голоса на заказ и говорящее лицо, а чужой голос копирует только с записанного согласия

2026-09-23 · релиз · [2026-W39](../../weeks/2026-W39.md) · [Генеративные сервисы и LoRA](../../topics/03.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Google выпустила Gemini 3.8 Flash TTS и Flash-Lite TTS](../../_documents/originals/gemini-38-tts/gemini-38-tts.ru.md) · перевод с английского · 13 мин · [оригинал](../../_documents/originals/gemini-38-tts/gemini-38-tts.original.md)
> - [Google добавила видеоаватар к Gemini 3.8 Live](../../_documents/originals/gemini-38-avatar/gemini-38-avatar.ru.md) · перевод с английского · 4 мин · [оригинал](../../_documents/originals/gemini-38-avatar/gemini-38-avatar.original.md)
<!-- /read -->

Google за два дня, 23 и 24 сентября 2026 года, выпустила две модели озвучки Gemini 3.8 и живого аватара для голосовых агентов. Голос теперь можно придумать словами или скопировать с 30-секундной записи. Для копии нужна отдельная запись, где владелец голоса соглашается вслух.

## Что произошло

[Первый анонс](../../_documents/originals/gemini-38-tts/gemini-38-tts.ru.md) представляет [Gemini 3.8 Flash TTS](../../_llms/api--gemini-3.8-flash-tts/index.md) для выразительной озвучки и [Flash-Lite TTS](../../_llms/api--gemini-3.8-flash-lite-tts/index.md) для больших объёмов. Обе знают больше ста языков. Прежде голосов было 30, теперь готовых больше двух тысяч, плюс создание нового по описанию. В сценарии можно расставить смех, вздохи и поддакивания слушателя.

[Второй анонс](../../_documents/originals/gemini-38-avatar/gemini-38-avatar.ru.md) добавляет к разговорной Gemini 3.8 Live видео с лицом: губы и мимика следуют за речью на 97 языках, а внешность можно задать своим изображением. Доступно в Gemini Enterprise.

## Цифры и условия

| Проверка | 3.8 Flash TTS | 3.8 Flash-Lite TTS | ElevenLabs v3 | Cartesia Sonic 3.6 |
| --- | ---: | ---: | ---: | ---: |
| Сводный индекс качества Hume AI | 0,920 | 0,914 | 0,706 | 0,840 |
| Естественная вариативность | 4,58 | 4,51 | 5,00 | 3,40 |
| Voice Arena, английский | 1061 | 1087 | 986 | 1068 |
| Voice Arena, японский | 1232 | 1152 | 1048 | — |

В создании голосов по описанию Flash TTS набрала 71,4 против 70,8 у ElevenLabs Voice Design v3. По акцентам отрыв большой, 60,8 против 45,4, а по качеству самого голоса впереди конкуренты: 76,6 и 76,3 против 74,6.

Каждый файл помечен водяным знаком SynthID, для скопированных голосов добавлены метаданные C2PA.

## Границы доказанного

Сравнения проводили внешние компании, Hume AI и Voice Arena, но таблицы собрала Google. Русского языка в них нет.

На английском младшая модель обошла старшую, а Cartesia стоит между ними. Преимущество зависит от языка сильнее, чем обещает заголовок.

У аватара чисел нет совсем: ни задержки, ни качества синхронизации губ. Google пишет «почти в реальном времени» и показывает ролики.

Через месяц [Mistral](voxtral3.md) показала сторонний тест на числа и редкие имена. В нём 3.8 Flash TTS справилась с 60,3% записей, а лидер, Eleven v4, с 98,3%.

## Что проверить

- Озвучьте 50 своих фраз на русском с номерами, суммами и фамилиями. На них синтез ломается чаще всего.
- Сравните обе модели вслепую. Младшая может оказаться не хуже для вашего языка.
- Попробуйте скопировать голос без записи согласия и убедитесь, что сервис откажет.
- Проверьте, доживает ли водяной знак до слушателя после сжатия и телефонной линии.
- Предупредите бухгалтерию: просьбу голосом руководителя подтверждают по второму каналу.

## Связанные материалы

- [Gemini 4 Live отвечает за 0,39 секунды и сама вступает в разговор, когда меняется картинка](gemini-4-live.md)
- [Voxtral 3 собирает голосового агента за 4 цента в минуту, но номера и фамилии путает в каждой пятой записи](voxtral3.md)
- [Google запустила бесплатного агента Gemini в четырёх странах, голосовые поручения — по всему миру](gemini-agent.md)
- [Проверка происхождения обращений от внешних организаций](influence.md)

## Источники

- [Google DeepMind](../../_sources/gemini-38-tts.md) · [Google выпустила Gemini 3.8 Flash TTS и Flash-Lite TTS](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech/)
- [Google DeepMind](../../_sources/gemini-38-avatar.md) · [Google добавила видеоаватар к Gemini 3.8 Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-with-live-avatar/)

<!-- local-sources -->
## Локальные копии источников

- [Google выпустила Gemini 3.8 Flash TTS и Flash-Lite TTS](../../_documents/originals/gemini-38-tts/gemini-38-tts.original.md) · Снимок страницы · [Перевод](../../_documents/originals/gemini-38-tts/gemini-38-tts.ru.md) · [blog.google](../../_sources/blog.google.md)
- [Google добавила видеоаватар к Gemini 3.8 Live](../../_documents/originals/gemini-38-avatar/gemini-38-avatar.original.md) · Снимок страницы · [Перевод](../../_documents/originals/gemini-38-avatar/gemini-38-avatar.ru.md) · [blog.google](../../_sources/blog.google.md)
<!-- /local-sources -->
