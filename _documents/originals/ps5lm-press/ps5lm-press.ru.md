---
kind: translation
source_id: ps5lm-press
source_card: _sources/ps5lm-press.md
title: "Взломанные PS5 запускают локальные модели быстрее 100 токенов в секунду"
original_title: "Jailbroken PS5s can now run local AI models at over 100+ tokens per second — fork of PS5LM goes native, hijacks the CPU, and accesses the GPU and more RAM"
date: '2026-10-16'
added: '2026-12-26'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/ps5lm-press/ps5lm-press.original.md
original_sha256: b091172cc033d8373ca1f6100ccfc56e62c7e6799f6bf0bfa7c2cd2f1778c518
sources:
  - https://www.tomshardware.com/video-games/playstation/jailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram
tags: [source, community, inference, hardware]
translator: claude
---

# Взломанные PS5 запускают локальные модели быстрее 100 токенов в секунду

[Оригинал](ps5lm-press.original.md) · [Источник](../../../_sources/ps5lm-press.md)

> Примечание переводчика: переведён текст целиком.

[Новости](https://www.tomshardware.com/news)

Автор:
[Jhet Borja](https://www.tomshardware.com/author/jhet-borja)

Опубликовано
16 октября 2026 года

С моделью можно даже переписываться удалённо, с других устройств.

![Год с Xbox Series X и PS5](https://cdn.mos.cms.futurecdn.net/p6RKS3uArE9EvG6rNBgPYb.jpg)

(Изображение: Tom's Hardware)

Список того, что умеет взломанная PS5, растёт. Пользователь Reddit [u/AdIllustrious7246](https://www.reddit.com/r/LocalLLM/comments/1x4y61f/qwen_27b_at_20_toks_on_a_jailbroken_ps5s_gpu_i/) выложил свой форк PS5LM — порта llama.cpp для PS5, который запускает большие языковые модели локально. Улучшение огромное: PS5LM теперь работает на PS5 нативно и использует GPU, а значит, тянет более крупные модели, например Qwen3.8-27B со скоростью 20 токенов в секунду.

14 дней назад пользователь GitHub cobanov выложил [на Reddit неофициальный порт llama.cpp](https://www.reddit.com/r/ps5homebrew/comments/1wvbjwn/unofficial_llamacpp_port_for_ps5_in_progress_run/), чтобы на взломанных PS5 можно было запускать чат-модели локально и без сети. По словам u/AdIllustrious7246, версия cobanov работает на CPU как внедряемый код (payload), и это ограничивает её 6 ГиБ памяти. Такой запуск, по сути, захватывает процессор: языковая модель встраивается в его инструкции рядом с главным экраном и системными службами. Но доступ к памяти ограничен примерно 6,25 ГиБ, потому что, если занять больше, главный экран зависнет. cobanov пошёл этим путём, чтобы llama.cpp заработала как можно скорее, а позже собирался задействовать GPU и запускать более крупные модели. Однако u/AdIllustrious7246 со своим форком, похоже, успел раньше.

> [Qwen 27B со скоростью ~20 ток./с на GPU взломанной PS5. Мой форк PS5LM стал нативным приложением](https://www.reddit.com/r/LocalLLM/comments/1x4y61f/qwen_27b_at_20_toks_on_a_jailbroken_ps5s_gpu_i)
>
> из [r/LocalLLM](https://www.reddit.com/r/LocalLLM)

u/AdIllustrious7246 использует PS5_Vulkan — порт графического драйвера RADV, который позволяет отправлять инструкции на GPU консоли. Обычно GPU в PS5 закрыт, и обратиться к нему, как к видеокарте в ПК, нельзя, хотя это и GPU от AMD. PS5_Vulkan — один из проектов, благодаря которым стало возможным множество любительских разработок: он расширил круг того, что можно делать на GPU, вплоть до запуска языковых моделей.

Последние видео Tom's Hardware

Смотрите видео полностью здесь:

Теперь llama.cpp работает на PS5 нативно, полностью использует GPU и получает больше памяти. Поэтому u/AdIllustrious7246 удалось запустить модель с 27 млрд параметров со скоростью 20 токенов в секунду, а модели поменьше, Gemma 4 E4B и Llama 3.2 3B, — со скоростью 61 и 124 токена в секунду соответственно. Раньше большая языковая модель на 6,8 ГиБ приводила к зависанию и сбою системы, потому что всё упиралось в CPU. GPU же справляются с языковыми моделями гораздо лучше, и поэтому цены на видеокарты и память сейчас безумные.

Запуск на GPU намного ускорил выдачу токенов, а нативная работа позволила занять больше памяти — до 11,4 ГиБ, по словам u/AdIllustrious7246. Разработчик не только сделал приложение нативным, но и добавил панель с полезными данными: текущая скорость генерации в токенах в секунду, загрузка GPU и CPU, энергопотребление, температура и то, как память делится между моделью и KV-кешем. Приложение работает и с веб-интерфейсом llama.cpp, так что переписываться с моделью можно через браузер с других устройств в локальной сети.

Достижение впечатляет: PS5 может служить ИИ-помощником, пока на ней не играют. Но комментаторам вспоминается нехватка видеокарт времён майнинга криптовалют. Впрочем, повторение маловероятно: у нас и так уже кризис с GPU и оперативной памятью из-за спроса крупных центров обработки данных для ИИ, а у PS5 не самый быстрый GPU и не самый большой объём памяти.
