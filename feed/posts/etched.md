---
kind: post
title: ИИ сам ускорил код для незнакомого чипа. Но 97% из новости — не про всю модель
added: '2026-12-26'
checked: '2026-12-26'
news: articles/2026/etched.md
sources:
- https://openai.com/index/faster-inference-with-etched/
- https://www.techtimes.com/articles/332824/20261221/openai-etched-chip-kernel-hits-97-ceiling-yet-covers-only-24-kimi-k3s-93-layers.htm
tags:
- hardware
- inference
- agents
- research
---

ИИ сам ускорил код для незнакомого чипа. Но 97% из новости — не про всю модель

OpenAI дала своим моделям документацию к чипам Etched. В обучающих данных этих чипов не было. За 28 часов модели с нуля написали одно вычислительное ядро, то есть часть программы для тяжёлых расчётов. Оно работает на 97% от расчётного предела.

А вся модель целиком? У Kimi K3 обработка запроса стала быстрее на 14,2%. Издание TechTimes отмечает: такая часть нужна лишь 24 слоям этой модели из 93.

Обе цифры важны. Первая показывает, что агент умеет, вторая — сколько от этого пользы.

Чего мы не знаем: как посчитан предел и сколько помогали люди. OpenAI и Etched работали вместе, независимой проверки нет.

Если вам продают быстрый чип, спрашивайте не проценты от предела, а токены в секунду на вашей модели.

Источники:
https://openai.com/index/faster-inference-with-etched/
https://www.techtimes.com/articles/332824/20261221/openai-etched-chip-kernel-hits-97-ceiling-yet-covers-only-24-kimi-k3s-93-layers.htm
