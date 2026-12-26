---
kind: article
title: 'Opensky повторяет Skydive с открытым кодом, но с облачной моделью снимки вашего экрана уходят её поставщику'
added: '2026-12-26'
date: '2026-12-16'
date_kind: проект
sources:
- https://fosspost.org/news/opensky-launches-as-mit-licensed-open-source-alternative-to-openais-skydive-agent/
- https://news.ycombinator.com/item?id=50920909
languages:
- en
tags:
- community
- agents
- security
models: []
related:
- articles/2026/skydive.md
- articles/2026/divemakeup.md
- articles/2026/big-arrow.md
- articles/2026/codex-sandbox.md
text_type: original_analysis_ru
---

# Opensky повторяет Skydive с открытым кодом, но с облачной моделью снимки вашего экрана уходят её поставщику

2026-12-16 · проект · [2026-W51](../../weeks/2026-W51.md) · [Проекты сообщества](../../topics/07.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Opensky вышел под лицензией MIT как замена Skydive](../../_documents/originals/opensky-press/opensky-press.ru.md) · перевод с английского · 5 мин · [оригинал](../../_documents/originals/opensky-press/opensky-press.original.md)
> - [Opensky: что говорят об открытой замене Skydive](../../_documents/originals/opensky/opensky.ru.md) · перевод с английского · 5 мин · [оригинал](../../_documents/originals/opensky/opensky.original.md)
<!-- /read -->

14 декабря 2026 года OpenAI начала открывать Skydive, агента, который сам управляет компьютером. В тот же день на GitHub появилась открытая замена, Opensky. Через два дня её обсуждали на Hacker News. Она работает на Mac, Windows и Linux, а модель можно выбрать свою.

## Что произошло

Skydive доступен не всем: сначала только на Mac и на дорогих тарифах. Opensky делает похожее. Вы говорите или пишете просьбу, программа щёлкает, прокручивает и печатает за вас.

Простые команды вроде «открой» или «прокрути» выполняются без модели. Для сложных Opensky отправляет снимок экрана выбранной модели. Подойдут ChatGPT, Gemini, DeepSeek или локальная через Ollama. Речь тоже можно распознавать у себя, тогда звук с компьютера не уходит. Есть и удобный режим: программа ставит номера на кнопки, а вы говорите «щёлкни два». [Издание FOSS Post разобрало документацию](../../_documents/originals/opensky-press/opensky-press.ru.md).

## Цифры и условия

| Показатель | Значение |
| --- | --- |
| Версия на момент статьи | 0.8.0 |
| Лицензия | MIT, условий на применение нет |
| Интерес на Hacker News | 615 баллов |
| Правок за два дня, по словам читателя | 356 |

Сравнения скорости со Skydive нет. Авторы честно пишут, что измеряли другую задачу.

## Границы доказанного

«Открытый код» не означает «данные остаются дома». Если модель облачная, её поставщик получает снимки экрана и текст просьбы. С локальной моделью они остаются у вас. В режиме Gemini Live звук и экран уходят постоянно, даже когда вы молчите.

Вторая опасность — чужие указания. Модель может прочитать на странице спрятанный приказ и выполнить его. Документ проекта говорит об этом прямо. Кнопка остановки не отменит уже сделанный щелчок. В Windows программа не управляет окнами администратора, а в Linux авторы просят никогда не запускать её от имени root.

[Читатели](../../_documents/originals/opensky/opensky.ru.md) удивлялись скорости разработки и сомневались в будущем. По впечатлению одного, такие проекты разгоняют недели две, а потом интерес пропадает. Другой обратил внимание, что шаги идут друг за другом. Третий пишет, что Skydive начинает действовать, пока вы ещё говорите, и ни одна замена толком этого не умеет.

Мы программу не испытывали, издание о своих испытаниях не сообщает. Оценка основана на документации.

Репозиторий мы не открывали: облачному сеансу книги чужие проекты на GitHub недоступны. 

## Что проверить

- Начните с отдельной учётной записи без почты и банка.
- Включите просмотр действия перед выполнением.
- Попробуйте локальную модель, если на экране бывают чужие данные.
- Узнайте, кто сейчас поддерживает проект и как часто выходят исправления.

## Связанные материалы

- [Skydive управляет вашим компьютером в пять раз быстрее, чем прежний агент ChatGPT, и постоянно видит экран](skydive.md)
- [Dive Makeup сначала только подсказывает поверх экрана, а управлять компьютером начинает с разрешения](divemakeup.md)
- [Агент рисует на экране большую стрелку, когда дальше может нажать только человек](big-arrow.md)
- [OpenAI объяснила, от чего песочница Codex защищает, а от чего нет](codex-sandbox.md)

## Источники

- [Lucy Donald · FOSS Post](../../_sources/opensky-press.md) · [Opensky вышел под лицензией MIT как замена Skydive](https://fosspost.org/news/opensky-launches-as-mit-licensed-open-source-alternative-to-openais-skydive-agent/)
- [Читатели Hacker News](../../_sources/opensky.md) · [Opensky: что говорят об открытой замене Skydive](https://news.ycombinator.com/item?id=50920909)

<!-- local-sources -->
## Локальные копии источников

- [Opensky вышел под лицензией MIT как замена Skydive](../../_documents/originals/opensky-press/opensky-press.original.md) · Снимок страницы · [Перевод](../../_documents/originals/opensky-press/opensky-press.ru.md) · [fosspost.org](../../_sources/fosspost.org.md)
- [Opensky: что говорят об открытой замене Skydive](../../_documents/originals/opensky/opensky.original.md) · Снимок страницы · [Перевод](../../_documents/originals/opensky/opensky.ru.md) · [news.ycombinator.com](../../_sources/news.ycombinator.com.md)
<!-- /local-sources -->
