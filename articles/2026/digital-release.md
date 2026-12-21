---
kind: article
title: Digital.ai Release 26.3 и право агента продвигать сборку
added: '2026-12-19'
date: '2026-11-18'
date_kind: анонс поставщика
sources:
- https://digital.ai/press-releases/digital-ai-release-26-3-brings-ai-agents-into-governed-enterprise-delivery/
- https://digital.ai/zh-TW/press-releases/digital-ai-release-26-3-brings-ai-agents-into-governed-enterprise-delivery/
- https://docs.digital.ai/release/docs/release-notes/release-notes-release
languages:
- en
- zh-Hant
tags:
- agents
- enterprise
- governance
models: []
related:
- articles/2026/shadow-flow.md
- articles/2026/mendix.md
text_type: original_analysis_ru
revised: '2026-12-21'
---

# Digital.ai Release 26.3 и право агента продвигать сборку

2026-11-18 · анонс поставщика · [2026-W47](../../weeks/2026-W47.md) · [Безопасность и управление рисками](../../topics/05.md) · [Корпоративные продукты и ИТ](../../topics/06.md)

<!-- read -->
> **Читать полностью**
>
> - [Digital.ai Release 26.3 включает ИИ-агентов в управляемую корпоративную поставку ПО](../../_documents/originals/digital-press/digital-press.ru.md) · перевод с английского · 7 мин · [оригинал](../../_documents/originals/digital-press/digital-press.original.md)
> - [Digital.ai Release 26.3 вводит ИИ-агентов в управляемую корпоративную поставку ПО](../../_documents/originals/digital-tw/digital-tw.ru.md) · перевод с китайского · 7 мин · [оригинал](../../_documents/originals/digital-tw/digital-tw.original.md)
> - [Примечания к выпуску Digital.ai Release 26.3.x](../../_documents/originals/digital-docs/digital-docs.ru.md) · перевод с английского · 45 мин · [оригинал](../../_documents/originals/digital-docs/digital-docs.original.md)
<!-- /read -->

Digital.ai 18 ноября объявила о выпуске Release 26.3: платформы оркестрации релизов, в которой ИИ-агенты работают в тех же конвейерах, что люди и автоматизация. Для CISO и ИТ-директора важно не само появление агентов, а вопрос, кто и на каком основании может подтвердить выпуск в промышленную среду, и что из этого остаётся в журнале.

## Что произошло

18 ноября 2026 года Digital.ai выпустила Release 26.3 и объявила три ИИ-возможности. Первая — DevOps Agent Orchestration: агент подключается к существующему релизному процессу рядом с детерминированными шагами, такими как тесты и проверки безопасности. Вторая — Release MCP Server: из Cursor, Claude Code и Codex можно запускать и анализировать релизы. Третья — Release Assistant, встроенный помощник для разбора конвейеров и сбоев ([перевод пресс-релиза](../../_documents/originals/digital-press/digital-press.ru.md)).

Компания заявляет, что агенты подчиняются тем же политикам, согласованиям и аудиторскому следу, что и остальные участники, а где политика требует, нужно одобрение человека. Все три возможности объявлены доступными сразу, в том числе с вариантом «своя модель». Пресс-релиз не говорит, что агент сам продвигает сборку в промышленную среду. Это вывод для проверки, а не утверждение поставщика.

Документация уточняет устройство ([перевод примечаний к выпуску](../../_documents/originals/digital-docs/digital-docs.ru.md)). MCP-сервер теперь входит в комплект через плагин Release MCP Tools. AI Assistant (прежнее название Ask Release) доступен и в локальной установке. 

## Цифры и условия

Числовых показателей эффективности в источниках нет. Есть сроки, версии и ограничения.

- Известные проблемы затрагивают версии 26.3.0–26.3.2: сбой прав на редактирование скриптов в 26.3.0 (исправлен в 26.3.1) и ошибка `install-service.sh` на JDK 25 до 26.3.2. Для новой установки документация советует 26.3.3 и новее, при обновлении советует пропустить 26.3.0 (раздел «Известные проблемы»).
- Автономный Release MCP Server поддерживается до Release 26.1.5 включительно и будет выведен из эксплуатации 31 декабря 2026 года (раздел «Прекращение поддержки»).
- JDK 21 остаётся вариантом по умолчанию. JDK 25 не поддерживает Java Security Manager, которым прежние версии изолировали выполнение скриптов, поэтому модель безопасности скриптов меняется (раздел «Изменения платформы Java»).
- Удалена поддержка TLS 1.0 и 1.1, а встроенные ingress-контроллеры NGINX и HAProxy убраны из Helm-чарта.
- Reporting Agent помечен как Tech Preview и требует права View reports. AI Assistant описан как помощник только для чтения.

## Границы доказанного

Пресс-релиз и документация исходят от поставщика. Независимой оценки, отзывов заказчиков или результатов испытаний нет. Утверждение «те же политики и аудиторский след» в пресс-релизе не сопровождается описанием полей журнала. В документации не найдено описания, как журнал различает запрос разработчика, вывод агента и решение согласующего. Это значит, что утверждения нет, а не что функции нет: стоит смотреть полные страницы по политикам.

Копия на китайском ([перевод](../../_documents/originals/digital-tw/digital-tw.ru.md)) — тот же релиз в машинном переводе с искажениями. Фактов из неё в разборе нет, опора на английский текст и документацию. В сохранённой копии документации у блоков «Подробнее» об AI Assistant ссылки отсутствуют.

Слова «доступен уже сейчас» не отвечают на вопрос о стадии каждой функции: Reporting Agent при этом назван Tech Preview. Цены нет.

## Что проверить

**CISO.** Настройте политику, по которой агент не может согласовать собственный запуск. Затем замените артефакт после согласования и проверьте, что разрешение потеряло силу. В журнале должны быть раздельно: запрос разработчика, вывод агента, хеш одобренного артефакта, согласующий и субъект, выполнивший поставку. Если любое поле отсутствует, заявление о «полном аудиторском следе» не подтверждено.

**ИТ-директор.** Зафиксируйте полный номер версии: ставьте 26.3.3 или новее, не 26.3.0. Если стоит автономный MCP-сервер, запланируйте переход на встроенный до 31 декабря. Проверьте клиентов и интеграции на TLS 1.2 и скрипты на совместимость с JDK 25 и без Security Manager.

**Разработка.** Включите режим MCP только для чтения и убедитесь, что запуск релиза из Claude Code или Cursor им действительно блокируется.

## Связанные материалы

- [Как найти неучтённые цепочки действий агентов](shadow-flow.md)
- [Агент меняет приложение, платформа сохраняет процедуру выпуска](mendix.md)

## Источники

- [Digital.ai](../../_sources/digital-press.md) · [Digital.ai Release 26.3 включает агентов в управляемую поставку ПО](https://digital.ai/press-releases/digital-ai-release-26-3-brings-ai-agents-into-governed-enterprise-delivery/)
- [Digital.ai](../../_sources/digital-tw.md) · [Включение ИИ-агентов в управляемую поставку ПО](https://digital.ai/zh-TW/press-releases/digital-ai-release-26-3-brings-ai-agents-into-governed-enterprise-delivery/)
- [Digital.ai](../../_sources/digital-docs.md) · [Изменения и ограничения в ветке 26.3.x](https://docs.digital.ai/release/docs/release-notes/release-notes-release)

<!-- local-sources -->
## Локальные копии источников

- [Digital.ai Release 26.3 включает агентов в управляемую поставку ПО](../../_documents/originals/digital-press/digital-press.original.md) · [Перевод](../../_documents/originals/digital-press/digital-press.ru.md) · Снимок страницы · [digital.ai](../../_sources/digital.ai.md)
- [Включение ИИ-агентов в управляемую поставку ПО](../../_documents/originals/digital-tw/digital-tw.original.md) · [Перевод](../../_documents/originals/digital-tw/digital-tw.ru.md) · Снимок страницы · [digital.ai](../../_sources/digital.ai.md)
- [Изменения и ограничения в ветке 26.3.x](../../_documents/originals/digital-docs/digital-docs.original.md) · [Перевод](../../_documents/originals/digital-docs/digital-docs.ru.md) · Снимок страницы · [docs.digital.ai](../../_sources/docs.digital.ai.md)
<!-- /local-sources -->
