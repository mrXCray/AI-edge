---
kind: model
title: Kimi K3
added: '2026-12-19'
id: moonshotai--kimi-k3
name: Kimi K3
author: Moonshot AI
info_url: https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md
research:
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf
- articles/2026/kimi.md
- articles/2026/hn-sentiment.md
repositories:
- https://huggingface.co/moonshotai/Kimi-K3
- https://github.com/MoonshotAI/Kimi-K3
parameters:
  total_b: 2800
  active_b: 104
  context_tokens: 1048576
purpose: Длинные мультимодальные запросы и агентные задачи
modalities:
  input:
  - text
  - image
  - video
  output:
  - text
weights:
- description: Открытые веса K3
  url: https://huggingface.co/moonshotai/Kimi-K3/tree/main
history:
- date: '2026-11-04'
  event: related_publication
  note: articles/2026/kimi.md
- date: '2026-09-23'
  event: provider_update
  provider: Kie.ai
  detail: Контекст 1 048 576 токенов, вход с изображениями, три уровня рассуждения, вызов функций.
sources:
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md
- https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf
- https://huggingface.co/moonshotai/Kimi-K3
- https://kie.ai/changelog
- https://docs.kie.ai/market/kimi/kimi-k3
tags:
- models
- weights
- multimodal
- context
status: documented
hf_id: moonshotai/Kimi-K3
license: Kimi K3 License
readme_url: https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md
readme: readme.md
---

# Kimi K3

Длинные мультимодальные запросы и агентные задачи.

[Указатель 2026-W45](../../catalog/models/2026-W45.md) · [К выпуску](../../weeks/2026-W45.md)

Параметры · всего — 2800 млрд, активны — 104 млрд.

Лицензия по источнику · Kimi K3 License

[Сведения об объекте](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md) · [huggingface.co](https://huggingface.co/moonshotai/Kimi-K3) · [github.com](https://github.com/MoonshotAI/Kimi-K3)

[Исходный README](readme.md) · [Перевод](readme.ru.md) · [Редакция издателя](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md) · [Лицензия](LICENSE)

- [Открытые веса K3](https://huggingface.co/moonshotai/Kimi-K3/tree/main)

## Упоминания и исследования

- 2026-11-04 · [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](../../articles/2026/kimi.md)

## У провайдеров

- [2026-09-23](../../catalog/services/2026-W39.md) · [Kie.ai](../../_sources/kie-log.md) · Контекст 1 048 576 токенов, вход с изображениями, три уровня рассуждения, вызов функций. [Документация по анонсу](https://docs.kie.ai/market/kimi/kimi-k3)

[На Hacker News ругают лаборатории и хвалят модели, а к декабрю отношение к Anthropic и OpenAI сравнялось](../../articles/2026/hn-sentiment.md) · 2026-12-23
