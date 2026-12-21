---
kind: article
title: Что меняется в реагировании на атаки с автономными агентами
added: '2026-12-19'
date: '2026-10-30'
date_kind: дата исследования
sources:
- https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks
languages:
- en
tags:
- security
- incident
- agents
models: []
related:
- articles/2026/bacs.md
- articles/2026/llmjacking.md
text_type: original_analysis_ru
---

# Что меняется в реагировании на атаки с автономными агентами

2026-10-30 · дата исследования · [2026-W44](../../weeks/2026-W44.md) · [Безопасность и управление рисками](../../topics/05.md)

<!-- read -->
> **Читать полностью**
>
> - [ARTEX и компания: агентные наступательные фреймворки выходят на сцену](../../_documents/originals/sec2/sec2.ru.md) · перевод с английского · 34 мин · [оригинал](../../_documents/originals/sec2/sec2.original.md)
<!-- /read -->

Google Threat Intelligence Group описала наблюдения с конца августа, когда в реальных вторжениях стали появляться многоагентные платформы. В отчёте от 30 октября отдельно рассматривается рост автоматизации операций. Присутствие такого ПО само по себе не доказывает полностью автономную атаку.

Для центра мониторинга полезная проверка — восстановить цепочку событий одного субъекта между облачной консолью, рабочей станцией и приложением. Измерьте, сколько времени проходит от первого достоверного сигнала до ограничения полномочий. Если это время больше интервала между действиями, заранее согласуйте узкие обратимые меры с владельцами систем.

## Связанные материалы

- [Швейцария подтвердила применение ИИ-агентов в атаках](bacs.md)
- [Как заметить расход токенов за чужой счёт](llmjacking.md)

## Источники

- [Google Threat Intelligence Group](../../_sources/sec2.md) · [Наблюдения за использованием агентных платформ в реальных атаках](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)

<!-- local-sources -->
## Локальные копии источников

- [Наблюдения за использованием агентных платформ в реальных атаках](../../_documents/originals/sec2/sec2.original.md) · [Перевод](../../_documents/originals/sec2/sec2.ru.md) · Снимок страницы · [cloud.google.com](../../_sources/cloud.google.com.md)
<!-- /local-sources -->
