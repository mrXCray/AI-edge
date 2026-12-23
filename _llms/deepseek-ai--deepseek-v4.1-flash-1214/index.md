---
kind: model
title: DeepSeek-V4.1-Flash-1214
added: '2026-12-19'
id: deepseek-ai--deepseek-v4.1-flash-1214
name: DeepSeek-V4.1-Flash-1214
author: DeepSeek
info_url: https://api-docs.deepseek.com/news/news261214/
research:
- articles/2026/flash1214.md
repositories:
- https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- https://github.com/deepseek-ai/deepseek-recipe
parameters:
  total_b: 763
  active_b: null
  context_declared: 1M
purpose: Программирование, работа с изображениями и вызовы инструментов
modalities:
  input:
  - text
  - image
  output:
  - text
weights:
- description: Safetensors, включая FP8
  url: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/main
history:
- date: '2026-12-12'
  event: repository_created
- date: '2026-12-14'
  event: catalog_seen
- date: '2026-12-14'
  event: related_publication
  note: articles/2026/flash1214.md
- date: '2026-12-15'
  event: provider_update
  provider: SpicyAPI
  detail: Добавили версию с параллельными вызовами инструментов
- date: '2026-12-15'
  event: provider_update
  provider: Kie.ai
  detail: 'Маршрут deepseek-v4-1-flash переведён на версию 1214, имя модели и формат запроса не изменились.'
sources:
- https://api-docs.deepseek.com/news/news261214/
- https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- https://github.com/deepseek-ai/deepseek-recipe/blob/935817c66f5d6e64838f419692545f06787e485f/CHANGELOG.md
- https://docs.kie.ai/market/deepseek-v4-1-flash
- https://github.com/arielshakaramiro/hf-model-watcher/blob/b9db48ead192c9d86d850e067329aaa233db190a/catalog/vision.csv
- https://kie.ai/changelog
tags:
- models
- weights
- multimodal
- agents
status: documented
hf_id: deepseek-ai/DeepSeek-V4.1-Flash-1214
license: MIT
readme_url: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/README.md
---

# DeepSeek-V4.1-Flash-1214

Программирование, работа с изображениями и вызовы инструментов.

[Указатель 2026-W50](../../catalog/models/2026-W50.md) · [К выпуску](../../weeks/2026-W50.md)

Параметры · всего — 763 млрд.

Лицензия по источнику · MIT

[Сведения об объекте](https://api-docs.deepseek.com/news/news261214/) · [huggingface.co](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · [github.com](https://github.com/deepseek-ai/deepseek-recipe)

[README у издателя](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/README.md)

- [Safetensors, включая FP8](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/main)

## Упоминания и исследования

- 2026-12-14 · [Декабрьская Flash и параллельные вызовы инструментов](../../articles/2026/flash1214.md)

## У провайдеров

- [2026-12-15](../../catalog/services/2026-W51.md) · SpicyAPI · Добавили версию с параллельными вызовами инструментов
- [2026-12-15](../../catalog/services/2026-W51.md) · [Kie.ai](../../_sources/kie-log.md) · Маршрут deepseek-v4-1-flash переведён на версию 1214, имя модели и формат запроса не изменились. [Документация по анонсу](https://docs.kie.ai/market/deepseek-v4-1-flash)
