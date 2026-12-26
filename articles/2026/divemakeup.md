---
kind: article
title: 'Dive Makeup сначала только подсказывает поверх экрана, а управлять компьютером начинает с разрешения'
added: '2026-12-26'
date: '2026-12-18'
date_kind: проект
sources:
- https://www.notebookcheck.net/New-open-source-OpenAI-Skydive-alternative-is-just-30-MB-runs-natively-on-Mac-and-Windows.1482396.0.html
- https://news.ycombinator.com/item?id=50947359
languages:
- en
tags:
- community
- agents
- security
models: []
related:
- articles/2026/skydive.md
- articles/2026/opensky.md
- articles/2026/big-arrow.md
- articles/2026/hob.md
text_type: original_analysis_ru
---

# Dive Makeup сначала только подсказывает поверх экрана, а управлять компьютером начинает с разрешения

2026-12-18 · проект · [2026-W51](../../weeks/2026-W51.md) · [Проекты сообщества](../../topics/07.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Замена Skydive размером 30 МБ работает на Mac и Windows](../../_documents/originals/divemakeup-press/divemakeup-press.ru.md) · перевод с английского · 3 мин · [оригинал](../../_documents/originals/divemakeup-press/divemakeup-press.original.md)
> - [Dive Makeup: что говорят о замене Skydive на Go](../../_documents/originals/divemakeup/divemakeup.ru.md) · перевод с английского · 3 мин · [оригинал](../../_documents/originals/divemakeup/divemakeup.original.md)
<!-- /read -->

18 декабря 2026 года Notebookcheck написал о Dive Makeup, ещё одной открытой замене Skydive. Приложение весит около 30 МБ и по умолчанию ничего не нажимает. Оно смотрит на экран и рисует подсказки, а управление включается отдельно.

## Что произошло

После выхода Skydive похожие программы появлялись почти каждый день. Одну, как сообщалось, собрали за полчаса. Dive Makeup отличается двумя решениями.

Первое — размер. Программа целиком написана на Go и рисует окна сама. Соседи обычно тащат с собой целый браузер.

Второе — порядок доверия. Сначала это наставник: он показывает, куда нажать, а нажимаете вы. Мышь и клавиатуру программа получает, только если вы разрешите. И даже тогда она просит подтвердить действия, которые что-то меняют. Когда открыт менеджер паролей или окно входа, съёмка экрана останавливается. Двойное нажатие Esc или просто движение мыши сразу отбирает у программы управление. [Подробности есть в статье](../../_documents/originals/divemakeup-press/divemakeup-press.ru.md).

## Цифры и условия

| Показатель | Значение |
| --- | --- |
| Размер | около 30 МБ |
| Системы | macOS 14 и новее, Windows 10 и 11 |
| Linux | предварительная версия |
| Цена и лицензия | бесплатно, Apache 2.0 |
| Интерес на Hacker News | 302 балла |

## Границы доказанного

Статья пересказывает описание проекта, испытаний в ней нет. Насколько точны подсказки и как часто программа ошибается, неизвестно. Проект совсем молодой: меньше ста звёзд и восемь правок на GitHub. Ключ к модели нужен свой, но есть учебный режим, который работает без сети и без ключа.

Маленький размер не делает её легче для модели. Снимки экрана по-прежнему кто-то должен разбирать, и часто это облачный сервис.

[Читатели](../../_documents/originals/divemakeup/divemakeup.ru.md) говорили в основном о самой идее. Кому-то жаль энергии: агент всматривается в каждый кадр, хотя приложениям проще дать понятный вход для программ. Другой не готов доверить компьютер, на котором открыт банк. Третий напомнил о людях с инвалидностью, для которых управление голосом меняет всё.

Режим наставника здесь самое интересное. Он учит, а не делает за вас, и ошибка в нём стоит дешевле. Похожую мысль развивает [Big Arrow](big-arrow.md).

Репозиторий мы не открывали: облачному сеансу книги чужие проекты на GitHub недоступны. 

## Что проверить

- Поработайте неделю только с подсказками, без разрешения на управление.
- Откройте менеджер паролей и убедитесь, что съёмка действительно остановилась.
- Узнайте, какой модели уходят снимки экрана и сколько их хранят.
- Проверьте подпись файла и адрес, с которого его скачали.

## Связанные материалы

- [Skydive управляет вашим компьютером в пять раз быстрее, чем прежний агент ChatGPT, и постоянно видит экран](skydive.md)
- [Opensky повторяет Skydive с открытым кодом, но снимки вашего экрана всё равно уходят поставщику модели](opensky.md)
- [Агент рисует на экране большую стрелку, когда дальше может нажать только человек](big-arrow.md)
- [Помощник Hob работает с вашими файлами без облака, но модель он выбирает по мощности компьютера](hob.md)

## Источники

- [Anubhav Sharma · Notebookcheck](../../_sources/divemakeup-press.md) · [Замена Skydive размером 30 МБ работает на Mac и Windows](https://www.notebookcheck.net/New-open-source-OpenAI-Skydive-alternative-is-just-30-MB-runs-natively-on-Mac-and-Windows.1482396.0.html)
- [Читатели Hacker News](../../_sources/divemakeup.md) · [Dive Makeup: что говорят о замене Skydive на Go](https://news.ycombinator.com/item?id=50947359)

<!-- local-sources -->
## Локальные копии источников

- [Замена Skydive размером 30 МБ работает на Mac и Windows](../../_documents/originals/divemakeup-press/divemakeup-press.original.md) · Снимок страницы · [Перевод](../../_documents/originals/divemakeup-press/divemakeup-press.ru.md) · [www.notebookcheck.net](../../_sources/www.notebookcheck.net.md)
- [Dive Makeup: что говорят о замене Skydive на Go](../../_documents/originals/divemakeup/divemakeup.original.md) · Снимок страницы · [Перевод](../../_documents/originals/divemakeup/divemakeup.ru.md) · [news.ycombinator.com](../../_sources/news.ycombinator.com.md)
<!-- /local-sources -->
