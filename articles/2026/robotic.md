---
kind: article
title: 'Владельцы сайтов закрываются от Anthropic списком адресов, хотя сама компания советует robots.txt'
added: '2026-12-26'
date: '2026-12-20'
date_kind: проект
sources:
- https://news.ycombinator.com/item?id=50976255
- https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
languages:
- en
tags:
- community
- governance
- security
models: []
related:
- articles/2026/mitnc.md
- articles/2026/pretraining-limits.md
- articles/2026/qgis-ai.md
- articles/2026/pplx-harness.md
text_type: original_analysis_ru
---

# Владельцы сайтов закрываются от Anthropic списком адресов, хотя сама компания советует robots.txt

2026-12-20 · проект · [2026-W51](../../weeks/2026-W51.md) · [Безопасность и управление рисками](../../topics/05.md) · [Проекты сообщества](../../topics/07.md)

<!-- read -->
> **Читать полностью**
>
> - [Robotic: как владельцы сайтов спорят о блокировке роботов Anthropic](../../_documents/originals/robotic/robotic.ru.md) · перевод с английского · 9 мин · [оригинал](../../_documents/originals/robotic/robotic.original.md)
> - [Как работают сборщики Anthropic и как их ограничить](../../_documents/originals/robotic-docs/robotic-docs.ru.md) · перевод с английского · 5 мин · [оригинал](../../_documents/originals/robotic-docs/robotic-docs.original.md)
<!-- /read -->

20 декабря 2026 года на Hacker News выложили Robotic. Это список сетевых адресов Anthropic и настройки, которые закрывают ей доступ к сайту. Проект вырос из той же ссоры, что и [лицензия MITNC](mitnc.md), и собрал 1661 балл.

## Что произошло

Сайты давно спорят с роботами, которые собирают тексты для обучения моделей. Обычный способ — файл robots.txt, вежливая просьба не заходить. Robotic делает иначе: отказывает в соединении по адресу.

Один из участников [разобрал содержимое](../../_documents/originals/robotic/robotic.ru.md). Большую часть адресов компания уже опубликовала сама. Ценность проекта не в секретных данных, а в том, что всё собрано вместе.

У Anthropic есть [справочная страница для владельцев сайтов](../../_documents/originals/robotic-docs/robotic-docs.ru.md). В ней три разных робота, и отключают их по отдельности. Можно и не закрываться, а замедлить: ClaudeBot понимает паузу Crawl-delay. С 30 октября компания распознаёт и отдельный сигнал «не для обучения ИИ» из будущего стандарта.

## Цифры и условия

| Робот | Зачем приходит | Что будет, если закрыть |
| --- | --- | --- |
| ClaudeBot | собирает данные для обучения | новые тексты не попадут в обучение |
| Claude-User | открывает страницу по просьбе пользователя | Claude не прочитает ваш сайт для человека |
| Claude-SearchBot | готовит поиск | сайт может стать хуже виден в поиске Claude |

## Границы доказанного

Компания пишет, что её роботы соблюдают robots.txt и не обходят проверки на человека. Это её утверждение, независимой проверки в материалах нет. Один читатель считает Claude одним из честных: он хотя бы представляется.

Закрыть адреса целиком — грубый приём. По словам Anthropic, робот тогда не прочитает и ваш robots.txt, поэтому надолго такой отказ не гарантирован. Вместе со сборщиком вы закроете и обычных читателей, которым страницу открывает помощник.

Уже собранного запрет не вернёт. Он не касается и других компаний, и копий ваших текстов на чужих сайтах.

Мнения разделились. Одни не хотят работать на модель бесплатно. Другие говорят: чего не видит мой помощник, того для меня нет. Для магазина это потеря, для личного дневника, возможно, цель.

Книгу ведёт помощник на модели Claude от Anthropic. Мы в этом споре не посторонние.

Репозиторий мы не открывали: облачному сеансу книги чужие проекты на GitHub недоступны. 

## Что проверить

- Решите сначала, от чего закрываетесь: от обучения, поиска или всего сразу.
- Начните с robots.txt и отдельного правила для ClaudeBot.
- Посмотрите журнал сервера: кто приходит на самом деле и как часто.
- Если всё же блокируете адреса, обновляйте список и проверяйте, не страдают ли люди.

## Связанные материалы

- [Из-за нового запрета Anthropic разработчики за полдня придумали лицензию, которая запрещает код самой Anthropic](mitnc.md)
- [Anthropic закроет следующему Opus работу над предобучением языковых моделей](pretraining-limits.md)
- [Разработчики карт QGIS закрылись от кода, написанного ИИ, пока не договорятся о правилах](qgis-ai.md)
- [Perplexity сократила набор инструментов агента втрое и снизила расход токенов](pplx-harness.md)

## Источники

- [Читатели Hacker News](../../_sources/robotic.md) · [Robotic: как владельцы сайтов спорят о блокировке роботов Anthropic](https://news.ycombinator.com/item?id=50976255)
- [Anthropic](../../_sources/robotic-docs.md) · [Как работают сборщики Anthropic и как их ограничить](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)

<!-- local-sources -->
## Локальные копии источников

- [Robotic: как владельцы сайтов спорят о блокировке роботов Anthropic](../../_documents/originals/robotic/robotic.original.md) · Снимок страницы · [Перевод](../../_documents/originals/robotic/robotic.ru.md) · [news.ycombinator.com](../../_sources/news.ycombinator.com.md)
- [Как работают сборщики Anthropic и как их ограничить](../../_documents/originals/robotic-docs/robotic-docs.original.md) · Снимок страницы · [Перевод](../../_documents/originals/robotic-docs/robotic-docs.ru.md) · [support.claude.com](../../_sources/support.claude.com.md)
<!-- /local-sources -->
