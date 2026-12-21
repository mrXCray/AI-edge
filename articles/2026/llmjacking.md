---
kind: article
title: Как заметить расход токенов за чужой счёт
added: '2026-12-19'
date: '2026-11-02'
date_kind: дата отчёта
sources:
- https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models
languages:
- en
tags:
- security
- incident
- economics
- governance
models: []
related:
- articles/2026/distill.md
- articles/2026/budget.md
- articles/2026/bacs.md
- articles/2026/railway.md
- articles/2026/agent-attacks.md
text_type: original_analysis_ru
---

# Как заметить расход токенов за чужой счёт

2026-11-02 · дата отчёта · [2026-W45](../../weeks/2026-W45.md) · [Безопасность и управление рисками](../../topics/05.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Рост LLMJacking: как злоумышленники монетизируют скомпрометированные облачные и модельные ресурсы](../../_documents/originals/sec1/sec1.ru.md) · перевод с английского · 17 мин · [оригинал](../../_documents/originals/sec1/sec1.original.md) · копия усечена: Таблица сетевых индикаторов есть в HTML страницы, но не попала в снимок: переснять с таблицами
<!-- /read -->

Mandiant расследовала эпизоды, в которых доступ организаций к облачным моделям использовали посторонние. По данным исследователей, в отдельных случаях сумма лишних начислений превышала 100 тысяч долларов за день. Это верхние примеры из отчёта, типичная стоимость инцидента по ним неизвестна.

Включите в учёт затрат проект, сервисную учётную запись, модель, регион и число входных и выходных токенов. Сравнивайте текущую скорость расхода с ожидаемой для конкретного приложения. Проверьте реакцию на выдачу нового ключа и на активацию ранее не использовавшегося сервиса. Бюджетное предупреждение полезно лишь при известном времени доставки и понятном порядке остановки расходов.

## Связанные материалы

- [Как заметить скоординированное извлечение ответов модели](distill.md)
- [Бюджет отдельного агента в q.beyond AI Operating Suite](budget.md)
- [Швейцария подтвердила применение ИИ-агентов в атаках](bacs.md)
- [Смена инфраструктуры API после двух сбоев Railway](railway.md)
- [Что меняется в реагировании на атаки с автономными агентами](agent-attacks.md)

## Источники

- [Mandiant · Google Cloud](../../_sources/sec1.md) · [Перепродажа доступа к чужим облачным ресурсам и моделям](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models)

<!-- local-sources -->
## Локальные копии источников

- [Перепродажа доступа к чужим облачным ресурсам и моделям](../../_documents/originals/sec1/sec1.original.md) · [Перевод](../../_documents/originals/sec1/sec1.ru.md) · Снимок страницы · [cloud.google.com](../../_sources/cloud.google.com.md)
<!-- /local-sources -->
