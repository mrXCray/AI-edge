---
kind: post
title: Нейросеть из Nvidia DLSS 5 повторили в открытом коде. Она работает и на картах RTX 40
added: '2026-12-26'
checked: '2026-12-26'
news: articles/2026/opendlss.md
sources:
- https://wccftech.com/nvidia-dlss-5-gets-open-source-vulkan-reimplementation-runs-on-rtx-40-gpus-and-even-in-web-browsers/
- https://news.ycombinator.com/item?id=49906100
tags:
- community
- media
- inference
- hardware
---

Нейросеть из Nvidia DLSS 5 повторили в открытом коде. Она работает и на картах RTX 40

21 сентября разработчик под именем MAAN выложил OpenDLSS-NR. Это повторение нейросети, которая берёт готовый кадр игры и дорисовывает свет, материалы и лица. Сама Nvidia пока включает её только на картах RTX 50.

По замерам автора, на RTX 4070 Super один кадр занимает:
• 1920 × 1080 — 7,8 мс
• 3840 × 2160 — 29,3 мс

Это лучшие значения из 40 кадров, а не средние. При 60 кадрах в секунду на всё есть 16,7 мс, так что в 4K карта не успевает.

Автор пишет о полном совпадении с оригиналом. Независимой проверки мы не нашли. Готовой добавки к играм нет, а обученная часть сети принадлежит Nvidia, и проект её не раздаёт.

Увидите красивый снимок «до и после» — поищите видео. Мерцание на неподвижной картинке незаметно.

Источники:
https://wccftech.com/nvidia-dlss-5-gets-open-source-vulkan-reimplementation-runs-on-rtx-40-gpus-and-even-in-web-browsers/
https://news.ycombinator.com/item?id=49906100
