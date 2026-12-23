---
kind: model
title: Kimi K3.1 Pro
added: '2026-12-19'
id: moonshotai--kimi-k3.1-pro
name: Kimi K3.1 Pro
author: Moonshot AI
info_url: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md
research:
- https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-11-04-kimi-k31-pro.md
- articles/2026/kimi.md
repositories:
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro
parameters:
  total_b: 2800
  active_b: 104
  context_tokens: 1048576
purpose: Мультимодальное рассуждение, разработка и длительные сессии
modalities:
  input:
  - text
  - image
  - video
  output:
  - text
weights:
- description: Открытые веса K3.1 Pro
  url: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main
history:
- date: '2026-11-02'
  event: repository_created
- date: '2026-11-04'
  event: related_publication
  note: articles/2026/kimi.md
- date: '2026-11-05'
  event: catalog_seen
- date: '2026-12-15'
  event: related_publication
  note: articles/2026/copilot.md
- date: '2026-11-05'
  event: provider_update
  provider: Kie.ai
  detail: 'Контекст в миллион токенов, вызов функций и вход с изображениями. Агентные фреймворки на момент анонса не поддерживались.'
sources:
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md
- https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-11-04-kimi-k31-pro.md
- https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- https://github.com/arielshakaramiro/hf-model-watcher/blob/b9db48ead192c9d86d850e067329aaa233db190a/catalog/vision.csv
- https://kie.ai/changelog
- https://docs.kie.ai/market/kimi/kimi-k3-1-pro
tags:
- models
- weights
- multimodal
status: documented
hf_id: moonshotai/Kimi-K3.1-Pro
license: kimi-k3.1-pro
readme_url: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md
---

# Kimi K3.1 Pro

Мультимодальное рассуждение, разработка и длительные сессии.

[Указатель 2026-W45](../../catalog/models/2026-W45.md) · [К выпуску](../../weeks/2026-W45.md)

Параметры · всего — 2800 млрд, активны — 104 млрд.

Лицензия по источнику · kimi-k3.1-pro

[Сведения об объекте](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md) · [huggingface.co](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)

[README у издателя](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md)

- [Открытые веса K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main)

## Упоминания и исследования

- 2026-11-04 · [Kimi K3.1 Pro и стоимость первого токена на длинном контексте](../../articles/2026/kimi.md)
- 2026-12-15 · [Как Kimi K3.1 Pro дошла до GitHub Copilot](../../articles/2026/copilot.md)

## У провайдеров

- [2026-11-05](../../catalog/services/2026-W45.md) · [Kie.ai](../../_sources/kie-log.md) · Контекст в миллион токенов, вызов функций и вход с изображениями. Агентные фреймворки на момент анонса не поддерживались. [Документация по анонсу](https://docs.kie.ai/market/kimi/kimi-k3-1-pro)
