---
kind: article
title: 'AISI просит разработчиков ИИ доказывать безопасность: девять утверждений о надзоре и семь правил учёта риска'
added: '2026-12-25'
date: '2026-12-10'
date_kind: документ
sources:
- https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices
- https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e7d6b797ca98761b3_Technical_Best_Practice_for_Monitoring_of_Frontier_AI_Systems.pdf
- https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e162c7ab68174a9b1_Technical_Best_Practice_for_Risk_Documentation_of_High_Stakes_Frontier_AI_Activities.pdf
- https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e77a06ee974ed4f01_Technical_Best_Practice_for_Transparency_into_AI_RD_Automation.pdf
languages:
- en
tags:
- governance
- security
- agents
models: []
related:
- articles/2026/si-accord.md
- articles/2026/aisi-monitor.md
- articles/2026/si-rmf.md
- articles/2026/si-incident-practices.md
- articles/2026/monitoring.md
- articles/2026/safety-cases.md
text_type: original_analysis_ru
---

# AISI просит разработчиков ИИ доказывать безопасность: девять утверждений о надзоре и семь правил учёта риска

2026-12-10 · документ · [2026-W50](../../weeks/2026-W50.md) · [Безопасность и управление рисками](../../topics/05.md)

<!-- read -->
> **Читать полностью**
>
> - [К более безопасной разработке передового ИИ: наши первые лучшие технические практики](../../_documents/originals/aisi-practices/aisi-practices.ru.md) · перевод с английского · 6 мин · [оригинал](../../_documents/originals/aisi-practices/aisi-practices.original.md)
> - [Рекомендуемые технические практики мониторинга передовых ИИ-систем](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.ru.md) · перевод с английского · 1 ч 34 мин · [оригинал, PDF](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.original.pdf) · [Markdown](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.text.md)
> - [Рекомендуемые технические практики документирования рисков при работах с высокой ценой ошибки в области передового ИИ](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.ru.md) · перевод с английского · 33 мин · [оригинал, PDF](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.original.pdf) · [Markdown](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.text.md)
> - [Рекомендуемые технические практики прозрачности автоматизации исследований и разработки ИИ (AI R&D)](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.ru.md) · перевод с английского · 21 мин · [оригинал, PDF](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.original.pdf) · [Markdown](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.text.md)
<!-- /read -->

Британский институт безопасности ИИ опубликовал три документа для компаний, которые создают самые сильные модели. Он просит не обещать безопасность, а формулировать её так, чтобы утверждение можно было опровергнуть, и давать доказательства внешним проверяющим. Документы добровольные и пока вынесены на обсуждение.

## Что произошло

[Статья AISI](../../_documents/originals/aisi-practices/aisi-practices.ru.md) вышла 10 декабря 2026 года. Она связывает новые практики с [Соглашением Белого дома](si-accord.md), в котором компании обещали четыре уровня контроля. Документы объясняют, как показать, что эти уровни работают.

- [Наблюдение за моделями](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.ru.md): как обнаружить и остановить опасные действия ИИ внутри самой компании.
- [Учёт риска](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.ru.md): какие бумаги и подписи нужны перед опасной работой.
- [Автоматизация разработки ИИ](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.ru.md): что сообщать государству и обществу о том, насколько ИИ уже создаёт ИИ.

## Цифры и условия

В документе о наблюдении девять утверждений. Первые шесть образуют цепочку:

| Утверждение | Где может порваться |
| --- | --- |
| Политика охватывает все пути к вреду | Забытый путь |
| Наблюдение включено везде, где нужно | Пробел или незамеченный сбой |
| Модель не может его отключить | Обход или подмена |
| Наблюдатель замечает опасное действие | Пропуск или сговор |
| Человек верно оценивает сигнал | Ошибка или обман |
| Вмешательство успевает | Опоздание |

Ещё три касаются будущих моделей, честности самих измерений и внешней проверки.

Документ об учёте риска содержит семь принципов. Опасная работа не начинается без актуальной оценки, независимого рецензента и конкретного человека, который принял риск. Заранее записывают условия, при которых работу остановят.

В документе об автоматизации принципов три: сообщать о скорости прогресса, объяснять управление рисками и пускать внешних аудиторов. Подробности предназначены правительству, обществу — короткая версия.

## Границы доказанного

Это версия 1.0 для обсуждения. Ни одна компания в тексте не названа выполнившей её, и проверок соблюдения AISI не описывает.

Документы намеренно не говорят, какой риск допустим. Порог выбирает сам разработчик. Значит, аккуратные бумаги возможны и при плохом решении.

Наблюдение здесь проверяют на предотвращение тяжёлого вреда от самой модели. Злоумышленники, сотрудники-нарушители и обычная защита сетей остаются за рамками.

AISI и сам показывает предел подхода. Неделей раньше институт сообщил, что [следить за новыми моделями становится труднее](aisi-monitor.md). Поэтому утверждение «наблюдатель замечает опасное действие» придётся доказывать заново для каждой версии.

## Что проверить

Документы написаны для крупных лабораторий, но цепочка из шести звеньев годится и для компании, которая запускает агентов.

- Возьмите одного агента с доступом к данным и пройдите все шесть звеньев. По каждому запишите доказательство, а не намерение.
- Назначьте человека, который принимает риск этого агента. Рядом запишите событие, после которого агент выключается.
- Измерьте время от сигнала до остановки на учебном сбое. Сравните его с временем, за которое агент успевает нанести вред.
- У поставщика модели спросите, какие из девяти утверждений он может подтвердить и кто это проверял.

## Связанные материалы

- [Шесть компаний подписали в Белом доме соглашение о самоконтроле, а ИИ в США переименовали в «сверхинтеллект»](si-accord.md)
- [AISI: новые модели реже показывают ход рассуждений и лучше скрывают действия от наблюдателя](aisi-monitor.md)
- [NIST переписывает рамку управления рисками ИИ: новые риски агентов, четыре прежние функции](si-rmf.md)
- [NIST, АНБ и CISA описали, что делать, если агент сам нарушил границы задания](si-incident-practices.md)
- [OpenAI сразу замечает около 80% реальных инцидентов со своими агентами](monitoring.md)
- [OpenAI хочет, чтобы обучение сильных моделей начинали только с письменным доказательством безопасности](safety-cases.md)

## Источники

- [UK AI Security Institute](../../_sources/aisi-practices.md) · [AISI выпустил первые технические практики для разработчиков моделей](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices)
- [UK AI Security Institute](../../_sources/aisi-bp-monitor.md) · [AISI: практика контроля передовых ИИ-систем](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e7d6b797ca98761b3_Technical_Best_Practice_for_Monitoring_of_Frontier_AI_Systems.pdf)
- [UK AI Security Institute](../../_sources/aisi-bp-risk.md) · [AISI: описание рисков перед опасными работами](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e162c7ab68174a9b1_Technical_Best_Practice_for_Risk_Documentation_of_High_Stakes_Frontier_AI_Activities.pdf)
- [UK AI Security Institute](../../_sources/aisi-bp-rd.md) · [AISI: прозрачность автоматизации исследований ИИ](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e77a06ee974ed4f01_Technical_Best_Practice_for_Transparency_into_AI_RD_Automation.pdf)

<!-- local-sources -->
## Локальные копии источников

- [AISI выпустил первые технические практики для разработчиков моделей](../../_documents/originals/aisi-practices/aisi-practices.original.md) · Снимок страницы · [Перевод](../../_documents/originals/aisi-practices/aisi-practices.ru.md) · [www.aisi.gov.uk](../../_sources/www.aisi.gov.uk.md)
- [AISI: практика контроля передовых ИИ-систем](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.original.pdf) · PDF · [Markdown](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.text.md) · [Перевод](../../_documents/originals/aisi-bp-monitor/aisi-bp-monitor.ru.md) · [cdn.prod.website-files.com](../../_sources/cdn.prod.website-files.com.md)
- [AISI: описание рисков перед опасными работами](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.original.pdf) · PDF · [Markdown](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.text.md) · [Перевод](../../_documents/originals/aisi-bp-risk/aisi-bp-risk.ru.md) · [cdn.prod.website-files.com](../../_sources/cdn.prod.website-files.com.md)
- [AISI: прозрачность автоматизации исследований ИИ](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.original.pdf) · PDF · [Markdown](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.text.md) · [Перевод](../../_documents/originals/aisi-bp-rd/aisi-bp-rd.ru.md) · [cdn.prod.website-files.com](../../_sources/cdn.prod.website-files.com.md)
<!-- /local-sources -->
