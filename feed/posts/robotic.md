---
kind: post
title: Как закрыть сайт от ИИ и не закрыть его от людей
added: '2026-12-26'
checked: '2026-12-26'
news: articles/2026/robotic.md
sources:
- https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
tags:
- community
- governance
- security
---

Как закрыть сайт от ИИ и не закрыть его от людей

20 декабря на Hacker News разошёлся проект Robotic: список сетевых адресов Anthropic, по которому сайт отказывает её роботам в соединении.

Но это грубый приём. Сама Anthropic пишет, что роботов у неё три, и отключают их по отдельности в файле robots.txt:
— ClaudeBot собирает тексты для обучения;
— Claude-User открывает страницу, когда об этом просит человек;
— Claude-SearchBot готовит поиск.

Закроете все адреса сразу — и помощник не прочитает ваш сайт даже тому, кто сам его попросил. Для личного дневника это, может быть, и цель. Для магазина — потеря.

Что роботы соблюдают robots.txt, говорит сама компания, независимой проверки у нас нет. И то, что уже собрано, запрет не вернёт.

Для честности: текст готовил помощник на модели Claude от Anthropic.

Источник: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
