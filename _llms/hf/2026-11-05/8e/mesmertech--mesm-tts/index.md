---
kind: model
id: hf/2026-11-05/8e/mesmertech--mesm-tts
title: mesm-tts
name: mesm-tts
author: mesmertech
author_role: repository_owner
hf_id: mesmertech/mesm-tts
info_url: https://huggingface.co/mesmertech/mesm-tts
research:
- articles/2026/mesmer.md
repositories:
- https://huggingface.co/mesmertech/mesm-tts
parameters:
  total_b: null
  active_b: null
purpose: Англоязычный локальный синтез речи
modalities:
  input:
  - text
  output:
  - audio
weights:
- ONNX
- pdn v2
- pdn v3
base_model: gradium/phonon-31m-en
license: apache-2.0
history:
- date: '2026-11-05'
  event: repository_created
  utc: '2026-11-05T13:43:02.000Z'
- date: '2026-12-21'
  utc: '2026-12-21T23:44:20.000Z'
  event: last_modified
  note: Правка репозитория. Изменение весов не установлено.
- date: '2026-12-22'
  event: demonstration
  versions:
  - Heart v2g+
  - Heart v3
  - Heart v4
  detail: Показан браузерный синтез. Публичная демонстрация позже создания репозитория.
added: '2026-12-27'
sources:
- https://huggingface.co/mesmertech/mesm-tts
- https://huggingface.co/api/models?sort=lastModified&direction=-1&limit=1000
tags:
- models
- catalog
- weights
status: catalog
revision: 40a3b2aa25ac9f1eea64b7ecb1da39891590820e
readme: readme.md
base_models:
- hexgrad/Kokoro-82M
- gradium/phonon-31m-en
- sahilmahendrakar/Paradee-8M-v1.1
---

# mesm-tts

Синтез речи · 2026-11-05 · mesmertech

[Карточка и README](https://huggingface.co/mesmertech/mesm-tts) · [Файлы](https://huggingface.co/mesmertech/mesm-tts/tree/main) · [День](../../README.md)

[W52](../../../../../weeks/2026-W52.md) · [Как получены сведения](../../../../../_sources/hf.md)

Правка на площадке 2026-12-21T23:44:20.000Z. Состав изменений не установлен.

[Картотека](../../../../../_sources/mesm-doc.md) · [Описание](readme.md) · [Лицензия](LICENSE)

[Голосовую модель сжали до 0,7 МБ, и теперь она говорит прямо на странице без сервера](../../../../../articles/2026/mesmer.md) · 2026-12-22
