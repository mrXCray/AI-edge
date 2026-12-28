---
kind: model
title: Claude Opus 5.5
added: '2026-12-19'
id: api--claude-opus-5.5
name: Claude Opus 5.5
author: Anthropic
info_url: https://spicyapi.ai/changelog
research:
- articles/2026/opus55.md
- articles/2026/sonnet55.md
- articles/2026/fable52.md
- articles/2026/aisi-monitor.md
- articles/2026/metr-q4.md
- articles/2026/mhbench.md
- articles/2026/nesformer.md
- articles/2026/starskirmish.md
- articles/2026/ldraw-nova.md
- articles/2026/slopcode-oct.md
- articles/2026/stillwet.md
- articles/2026/hn-sentiment.md
- articles/2026/claude56.md
- articles/2026/mesmer.md
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Языковые задачи
modalities:
  input: []
  output:
  - text
weights: []
history:
- date: '2026-09-28'
  event: provider_update
  provider: SpicyAPI
  version: 2026.09.28.2
  detail: Новая языковая модель
- date: '2026-10-04'
  event: provider_update
  provider: KovAPI
  version: null
  detail: Позиция в календаре запусков платформы
- date: '2026-09-28'
  event: provider_update
  provider: Kie.ai
  detail: 'Длительные агентные задачи: контекст в миллион токенов, до 128 тысяч токенов ответа.'
- date: '2026-09-22'
  event: related_publication
  note: articles/2026/opus55.md
- date: '2026-09-28'
  event: related_publication
  note: articles/2026/sonnet55.md
- date: '2026-11-09'
  event: related_publication
  note: articles/2026/fable52.md
- date: '2026-12-02'
  event: related_publication
  note: articles/2026/aisi-monitor.md
- date: '2026-11-20'
  event: related_publication
  note: articles/2026/metr-q4.md
- date: '2026-09-23'
  event: related_publication
  note: articles/2026/mhbench.md
- date: '2026-10-30'
  event: related_publication
  note: articles/2026/nesformer.md
- date: '2026-10-15'
  event: related_publication
  note: articles/2026/starskirmish.md
- date: '2026-10-02'
  event: related_publication
  note: articles/2026/ldraw-nova.md
- date: '2026-10-15'
  event: related_publication
  note: articles/2026/slopcode-oct.md
- date: '2026-10-02'
  event: related_publication
  note: articles/2026/stillwet.md
- date: '2026-12-23'
  event: related_publication
  note: articles/2026/hn-sentiment.md
sources:
- https://spicyapi.ai/changelog
- https://kovapi.com/new
- https://kie.ai/changelog
- https://docs.kie.ai/market/claude/claude-opus-5-5
tags:
- models
- catalog
- api
role: hosted_route
author_role: base_publisher
providers:
- SpicyAPI
- KovAPI
---

# Claude Opus 5.5

Языковые задачи. Издатель базовой модели — Anthropic. Карточка отражает предложение сервиса. Доступность весов для локального запуска по этой записи не установлена.

## История

- [2026-09-28](../../catalog/services/2026-W40.md) · [SpicyAPI](../../_sources/spicy.md) · Новая языковая модель.
- [2026-09-28](../../catalog/services/2026-W40.md) · [Kie.ai](../../_sources/kie-log.md) · Длительные агентные задачи: контекст в миллион токенов, до 128 тысяч токенов ответа. [Документация по анонсу](https://docs.kie.ai/market/claude/claude-opus-5-5)
- [2026-10-04](../../catalog/services/2026-W40.md) · [KovAPI](../../_sources/kov.md) · Позиция в календаре запусков платформы.

## Упоминания и исследования

- 2026-09-22 · [Claude Opus 5.5 дешевле на 40% и лучше отчитывается о работе, но за опасными темами стоит другая модель](../../articles/2026/opus55.md)
- 2026-09-23 · [MentalHealthBench: лучшая модель набирает 57 баллов из 100 в разговорах о душевном здоровье](../../articles/2026/mhbench.md)
- 2026-09-28 · [Claude Sonnet 5.5 обгоняет Opus, но только на самом дорогом уровне рассуждений](../../articles/2026/sonnet55.md)
- 2026-10-02 · [Модель собирает конструкции из деталей LEGO по описанию, но никто ещё не построил их руками](../../articles/2026/ldraw-nova.md)
- 2026-10-02 · [Модели писали картины мазками в программе, и свобода выбора почти всегда приводила к одному и тому же дубу](../../articles/2026/stillwet.md)
- 2026-10-15 · [Модели за час пишут ботов для StarCraft: первой пришла GPT-6 Astra, но у трёх сильнейших ботов она выигрывает лишь 7% игр](../../articles/2026/starskirmish.md)
- 2026-10-15 · [В тесте на грязный код Opus 5.5 с усиленным размышлением потратил вчетверо больше денег и решил меньше](../../articles/2026/slopcode-oct.md)
- 2026-10-30 · [Claude Opus 5.5 по двум промптам записал приставку Nintendo в веса языковой модели, и Super Mario на ней идёт](../../articles/2026/nesformer.md)
- 2026-11-09 · [Claude Fable 5.2 сутками ведёт большие проекты, но для начала Anthropic советует Opus](../../articles/2026/fable52.md)
- 2026-11-20 · [METR: длина задач, с которыми справляется ИИ, удваивается примерно за 3,6 месяца](../../articles/2026/metr-q4.md)
- 2026-12-02 · [AISI: новые модели реже показывают ход рассуждений и лучше скрывают действия от наблюдателя](../../articles/2026/aisi-monitor.md)
- 2026-12-23 · [На Hacker News ругают лаборатории и хвалят модели, а к декабрю отношение к Anthropic и OpenAI сравнялось](../../articles/2026/hn-sentiment.md)

[Claude Sonnet 5.6 чаще обращается к инструментам, меняя стоимость работы в Claude Code](../../articles/2026/claude56.md) · 2026-12-21

[Голосовую модель сжали до 0,7 МБ, и теперь она говорит прямо на странице без сервера](../../articles/2026/mesmer.md) · 2026-12-22
