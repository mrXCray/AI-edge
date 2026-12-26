---
kind: post
title: Mistral открыла две модели. Первый вопрос при выборе — сколько у вас видеокарт
added: '2026-12-26'
checked: '2026-12-26'
news: articles/2026/mistral.md
sources:
- https://mistral.ai/news/mistral-5
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
tags:
- models
- weights
- inference
- hardware
- multimodal
---

Mistral открыла две модели. Первый вопрос при выборе — сколько у вас видеокарт

Mistral 5 Nano работает на одной серверной видеокарте NVIDIA H100. Старшей, Mistral 5 Flash, таких нужно восемь, а более новых — от двух. Обе понимают текст и картинки, веса открыты.

Что даёт разница в железе? Mistral проверила модели на 200 правках из своего кода. Сколько удалось с первой попытки:
• Flash — 77,2%
• Nano — 68,3%
• DeepSeek V4.1 Flash — 77,8%

В анонсе сказано, что Flash не уступает DeepSeek. На этом тесте она чуть ниже. Тест внутренний, его данных мы не видели. А сами модели пока вышли в предварительной версии.

Для личного запуска лицензия ограничений не ставит. Отдельный договор нужен сервисам, которые продают доступ к моделям, и организациям с годовой выручкой больше 1 млрд долларов.

До покупки железа прогоните через API 50 своих задач.

Источники:
https://mistral.ai/news/mistral-5
https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
