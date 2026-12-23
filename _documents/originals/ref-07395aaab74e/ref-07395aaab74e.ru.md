---
kind: translation
source_id: ref-07395aaab74e
source_card: _sources/mossrepo.md
title: "MOSS-Image-Base"
original_title: "MOSS-Image-Base"
date: null
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/ref-07395aaab74e/ref-07395aaab74e.original.md
original_sha256: 8cd6b3aeb85afcd72d55f85a124b4088b45cb622a7943cb0601facdfd7ad81a5
sources:
  - https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
tags: [source, models, weights, multimodal, media]
translator: claude
---

# MOSS-Image-Base

[Оригинал](ref-07395aaab74e.original.md) · [Источник](../../../_sources/mossrepo.md)

> Примечание переводчика: опущены служебные блоки README. Это YAML-шапка Hugging Face (license: apache-2.0, language: en и zh, pipeline_tag: text-to-image, теги moss-image, diffusers, text-to-image), логотип MOSS-Image и значки-бейджи со ссылками на Hugging Face, ModelScope, GitHub, демо, MOSI API Platform, сайт проекта, технический отчёт, arXiv, X, QQ, Feishu и Discord. Код и блок BibTeX оставлены без изменений. Изображения показаны из [архива](../../../_media/README.md), подписи к ним добавлены при переводе.

[Руководство пользователя](https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md) · [中文用户指南](https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE_ZH.md) · [ComfyUI](https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md)

![MOSS-Image-Base и MOSS-Image-SFT](../../../_media/moss-teaser.webp)

*Коллаж образцов. Надпись на изображении: «Представляем MOSS-Image-Base и MOSS-Image-SFT. Всё это изображение, включая эту фразу, сгенерировано за один проход» (прим. пер.).*

MOSS-Image-Base — базовая модель text-to-image семейства **MOSS-Image** от OpenMOSS. Она поддерживает промпты на естественном языке, последовательности тегов и JSON-компоновки для управления размещением текста и расположением объектов.

## Base и SFT

В этом примере SFT даёт более чёткую группировку текста и более упорядоченную компоновку доски.

| MOSS-Image-Base | MOSS-Image-SFT |
| --- | --- |
| ![MOSS-Image-Base](../../../_media/moss-base.webp) | ![MOSS-Image-SFT](../../../_media/moss-sft.webp) |

*Рукописный текст на доске: слева результат MOSS-Image-Base, справа MOSS-Image-SFT (прим. пер.).*

## Быстрый старт

Используйте Python 3.10 или новее и GPU NVIDIA с поддержкой CUDA. Установите сборку PyTorch 2.9 или новее, совместимую с вашим окружением CUDA, затем установите пакеты:

```bash
pip install "diffusers>=0.38" "transformers>=5.3" "accelerate>=1.10" "safetensors>=0.6" "Pillow>=10"
```

```python
import torch
from diffusers import DiffusionPipeline

pipe = DiffusionPipeline.from_pretrained(
    "OpenMOSS-Team/MOSS-Image-Base",
    custom_pipeline="pipeline_moss_image",
    trust_remote_code=True,
    torch_dtype={"default": torch.bfloat16, "vae": torch.float32},
)
pipe.scheduler = type(pipe.scheduler).from_config(pipe.scheduler.config)
pipe.to("cuda")

prompt = '''A wide view of a refrigerator beside a kitchen counter with a fruit bowl. A small sticky note on the refrigerator door is handwritten in Chinese:
"记得买牛奶和鸡蛋！
牛奶两盒，鸡蛋一打。
顺便带一袋面包。"'''

image = pipe(
    prompt,
    height=1024,
    width=1024,
    num_inference_steps=50,
    guidance_scale=3.0,
    uncond_skip_layers=[22],
    generator=torch.Generator("cpu").manual_seed(42),
).images[0]
image.save("refrigerator_note.png")
```

Модель и код собственного пайплайна скачиваются и кэшируются автоматически. В `from_pretrained` можно передать и полный локальный каталог модели. Трансформер и текстовый энкодер используют bfloat16; VAE и начальный шум используют float32. Входящий в комплект VAE использует малый декодер FLUX.2.

Чтобы работать с интерфейсом Gradio, выгрузкой на CPU и параметрами компиляции, следуйте [быстрому старту проекта](https://github.com/OpenMOSS/MOSS-Image#quick-start). Для ComfyUI найдите **MOSS-Image** в **ComfyUI Manager** и установите нативный плагин. Интеграция в официальный репозиторий ComfyUI ещё не завершена. См. [руководство по установке и использованию](https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md) и [пример рабочего процесса](https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/moss-image/example_workflows/moss-image.json).

## Настройки сэмплирования

| Параметр | По умолчанию |
| --- | --- |
| Сэмплер | Flow-matching Euler |
| Шаги | 50 |
| CFG | 3 |
| Shift | 5 |
| Пропуск слоёв | Негативная ветвь, слой с индексом 22 (счёт с нуля) |
| Негативный промпт | Пустой |

Guidance по умолчанию требует двух прямых проходов трансформера на шаг. Передайте `uncond_skip_layers=[]`, чтобы отключить пропуск слоёв в негативной ветви, или задайте `negative_prompt`, чтобы указать негативный промпт. Размеры изображения в Python API должны быть положительными и кратными 16.

Рекомендации по разрешению, сэмплированию, промптам и обучению LoRA см. в [руководстве пользователя](https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md).

## Навык Prompt Enhancer

[MOSS-Image Prompt Enhancer](https://github.com/OpenMOSS/MOSS-Image/blob/main/skills/moss-image-prompt-enhancer/SKILL.md) превращает идеи изображений в подробные подписи (captions) или пространственные промпты Layout. Он рассчитан на агентов семейства GPT-6 с локальными файловыми инструментами и инструментами Python. Входящий в комплект скрипт преобразует черновики с пиксельными координатами в компактный JSON с целочисленными центрированными координатами; он не обращается к сервису генерации изображений.

Установите [папку навыка](https://github.com/OpenMOSS/MOSS-Image/tree/main/skills/moss-image-prompt-enhancer) в каталог навыков вашего агента, затем вызовите `$moss-image-prompt-enhancer`, указав идею изображения, желаемый вывод (caption или Layout) и, если нужно, размеры холста. Вставьте скомпилированный результат в положительный промпт MOSS-Image; для Layout используйте те же размеры генерации.

## Генерация изображений по компоновке

Передайте JSON-компоновку в качестве промпта, чтобы описать сцену, отрисовываемый текст, объекты и их положение. Компоновки используют `summary.caption` и `items` вместе с `bbox_format: "yxyx"` и `bbox_coord_space: "abs_centralized"`.

В Python API сериализуйте компоновку с помощью `json.dumps(layout, ensure_ascii=False)` и передайте её в `pipe`. В Gradio вставьте JSON в поле Prompt и задайте соответствующие размеры изображения. См. [формат компоновки и пример](https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md#layout-prompts-experimental).

Компоновки также могут поддерживать контролируемое редактирование и удобные инструменты работы с компоновкой. Редактируйте текст, описания элементов и ограничивающие рамки, чтобы структурированно корректировать содержание и композицию изображения.

![Управление компоновкой](../../../_media/moss-layout-bboxes.webp)

*Слева рамки элементов компоновки, справа готовое изображение. Надпись внизу: «MOSS-Image использует входы компоновки, чтобы управлять размещением текста и расположением объектов в сложных изображениях». Копия взята из репозитория GitHub; в файле на Hugging Face рамки заголовка и подзаголовка шире (прим. пер.).*

## Галерея примеров

![Обзор примеров](../../../_media/moss-overview.webp)

*Образцы генерации MOSS-Image, первая часть галереи (прим. пер.).*

[Обзор примеров 2](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/resolve/main/assets/showcase/overview2.webp)

*Вторая часть галереи, 4,6 МБ, в архиве не сохранена (прим. пер.).*

## Цитирование

```bibtex
@misc{ai2026mossimagetechnicalreport,
      title={MOSS-Image Technical Report},
      author={MOSI. AI},
      year={2026},
      eprint={2610.23374},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2610.23374},
}
```

## Лицензия и благодарности

Веса модели и входящий в комплект код инференса распространяются по лицензии [Apache License, Version 2.0](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/blob/main/LICENSE).

Мы благодарим команды Diffusers, Qwen и FLUX.
