---
kind: translation
source_id: mossrepo
source_card: _sources/mossrepo.md
title: "MOSS-Image"
original_title: "MOSS-Image"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _llms/openmoss-team--moss-image-base/readme.md
original_sha256: 17670ec0c561a7d2e48563e7a6005f5659ea9c85859424ebf0a49d48d6debb0a
sources:
  - https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/README.md
tags: [source, models, multimodal, weights]
translator: claude
---

# MOSS-Image

[Оригинал](readme.md) · [Источник](../../_sources/mossrepo.md)

> Примечание переводчика: блок значков-бейджей в шапке README (ссылки на Hugging Face, ModelScope, ComfyUI, демо, MOSI API Platform, сайт проекта, технический отчёт, arXiv, X, QQ, Feishu, Discord) опущен как служебный; основные ссылки приведены в тексте. Переключатель языка (English | 简体中文) также опущен. Относительные ссылки репозитория преобразованы в абсолютные ссылки на GitHub. Тот же README используется для MOSS-Image-SFT (`_llms/openmoss-team--moss-image-sft/readme.md`); отдельный перевод не нужен.

## Новости

- **[2026-11-28]** 📊 Наборы данных [LongLongTextBench](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench) и [RealLayoutArena](https://huggingface.co/datasets/OpenMOSS-Team/RealLayoutArena) теперь доступны на Hugging Face.

- **[2026-10-20]** 🚀 Серия **MOSS-Image** теперь доступна на [MOSI API Platform](https://platform.mosi.cn/?utm_source=github&utm_medium=readme&utm_campaign=imageapi). Попробуйте её в Playground или интегрируйте через API.

- **[2026-10-19]** 📄 [Технический отчёт MOSS-Image](https://arxiv.org/abs/2610.23374) теперь доступен на arXiv. Если наша работа окажется вам полезной, поддержите нас [апвоутом на Hugging Face Papers](https://huggingface.co/papers/2610.23374)! 🤗

- **[2026-10-18]** 🛠️ Выпущен [KohakuMossTrainer](https://github.com/KohakuBlueleaf/KohakuMossTrainer), предлагающий полное дообучение и обучение LyCORIS (включая LoRA) для **MOSS-Image-Base** и **MOSS-Image-SFT**. Он поддерживает широкий набор оптимизаторов, обучение со смешанной точностью (BF16/FP16/FP8/MXFP8/INT8), многопроцессорное обучение на нескольких GPU (DDP/FSDP/конвейерный параллелизм), оптимизированные ядра и выгрузку на CPU, что позволяет обучать адаптеры всего с **6 ГБ VRAM**. Поддерживаются Windows, Linux, GPU NVIDIA (SM70–SM120) и Intel Arc. Подробности — в [GitHub-репозитории](https://github.com/KohakuBlueleaf/KohakuMossTrainer).

- **[2026-10-16]** 🚀 MOSS-Image поддерживается с нулевого дня в [SGLang](https://docs.sglang.io/cookbook/diffusion/OpenMOSS/MOSS-Image), [vLLM-Omni](https://recipes.vllm.ai/OpenMOSS-Team/MOSS-Image-Base) и [ComfyUI](https://huggingface.co/Comfy-Org/MOSS-Image).

- **[2026-10-16]** 🎉 Представляем **MOSS-Image-Base** и **MOSS-Image-SFT**! Код и веса моделей находятся в открытом доступе.

  **Ключевые особенности:**

  - 📐 **Управление компоновкой:** контроль размещения текста и визуальных элементов.
  - ✍️ **Сильная отрисовка текста:** генерация чёткого и точного текста внутри изображений.
  - 📜 **Поддержка длинных промптов:** текстовые промпты до 4K токенов.
  - 🎨 **Разнообразие визуальных стилей:** создание качественных аниме- и фотореалистичных изображений.
  - 🛠️ **Простота дообучения:** адаптация базовой модели к собственным задачам и доменам.
  - ⚡ **Компактность и эффективность:** эффективная генерация изображений на бэкбоне в 5B параметров.
  - 🖥️ **Обучение на гетерогенных GPU:** обучена на альтернативных GPU-платформах.

<a id="community-projects"></a>

## Проекты сообщества

- [DiffSynth-Studio](https://github.com/modelscope/DiffSynth-Studio) теперь поддерживает полное дообучение и обучение LoRA для **MOSS-Image-Base** и **MOSS-Image-SFT**. См. [документацию по обучению](https://github.com/modelscope/DiffSynth-Studio/blob/main/docs/en/Model_Details/MOSS-Image.md#model-training) и [примеры скриптов](https://github.com/modelscope/DiffSynth-Studio/tree/main/examples/moss_image/model_training).

- [MOSS-Image-SFT-DeBand](https://huggingface.co/MATLOWAI/MOSS-Image-SFT-DeBand) от **MATLOWAI** — LoRA от сообщества для уменьшения вертикальных цветовых полос в **MOSS-Image-SFT**, а также готовые рабочие процессы ComfyUI. Примеры, настройки и компромиссы между уменьшением полос и изменением деталей изображения см. в карточке модели.

- [MOSS-Image-SFT-8-steps-dmd](https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd) от **lodestones** — 8-шаговая DMD-дистилляция **MOSS-Image-SFT** от сообщества, с LoRA-адаптерами для ComfyUI. Актуальные чекпойнты и рекомендации по использованию см. в карточке модели.

- [MOSS-Image-FP16-fixed](https://huggingface.co/KBlueLeaf/MOSS-Image-FP16-fixed) от **KBlueLeaf** — веса трансформера, совместимые с FP16, для **MOSS-Image-Base** и **MOSS-Image-SFT**; масштабирование остаточного потока увеличивает запас до переполнения. Доступны форматы Diffusers и ComfyUI; инструкции по загрузке и совместимость с адаптерами см. в карточке модели.

- [ComfyUI-Spectrum-MOSS](https://github.com/Rkkss/ComfyUI-Spectrum-MOSS) от **Rkkss** добавляет прогнозирование скрытых состояний в стиле Spectrum для ускорения сэмплирования MOSS-Image в ComfyUI, с ручными и экспериментальными адаптивными нодами. Рекомендуемые настройки сэмплирования и примеры см. в репозитории.

- [mossimage.cpp](https://github.com/mossimage-cpp/mossimage.cpp) от **mossimage-cpp** — нативный движок инференса на C++/CUDA для **MOSS-Image-Base** и **MOSS-Image-SFT** без PyTorch и Python во время выполнения. Он планирует использование памяти под найденный GPU и стримит модель, если она не помещается. Скорость, замеры памяти и поддерживаемые GPU см. в репозитории.

- [moss-image-layout-editor](https://github.com/moss-image-community/moss-image-layout-editor) от **moss-image-community** — браузерный визуальный редактор черновиков компоновки: на холсте рисуются рамки текста, объектов и персонажей, их текст редактируется на месте, а промпт копируется скомпилированным так же, как это делает `compile_prompt.py` из навыка prompt-enhancer (официальные тестовые случаи портированы и проходят). Он целиком работает в браузере и не вызывает генерацию; попробуйте [живую демонстрацию](https://moss-image-community.github.io/moss-image-layout-editor/).

<a id="user-guide"></a>

## Руководство пользователя

Начните с **[руководства пользователя на английском](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/USERGUIDE.md)** или **[中文用户指南](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/USERGUIDE_ZH.md)**:
там приведены рекомендуемые настройки инференса, примеры промптов, форматы ввода компоновки и руководство по обучению LoRA.

<a id="comfyui"></a>

## ComfyUI

MOSS-Image нативно поддерживается в [ComfyUI](https://github.com/Comfy-Org/ComfyUI/pull/17095). Обновите ComfyUI до master/nightly с поддержкой MOSS-Image и установите его зависимости, затем используйте встроенные загрузчики с [весами в формате ComfyUI](https://huggingface.co/Comfy-Org/MOSS-Image). Плагин MOSS-Image для этого сценария не требуется.

Плагин из репозитория остаётся доступным для загрузки локального каталога Hugging Face / Diffusers и для существующих рабочих процессов с плагином.

[Установка и использование](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/comfyui/README.md) · [Рабочий процесс с HF-загрузчиком](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/comfyui/moss-image/example_workflows/moss-image.json)

<a id="prompt-enhancer"></a>

## Навык Prompt Enhancer

[MOSS-Image Prompt Enhancer](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/skills/moss-image-prompt-enhancer/SKILL.md) превращает идеи изображений в подробные подписи (captions) или пространственные промпты Layout. Он рассчитан на агентов семейства GPT-6 с локальными файловыми инструментами и инструментами Python. Входящий в комплект скрипт преобразует черновики с пиксельными координатами в компактный JSON с целочисленными центрированными координатами; он не обращается к сервису генерации изображений.

Установите [папку навыка](https://github.com/OpenMOSS/MOSS-Image/tree/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/skills/moss-image-prompt-enhancer) в каталог навыков вашего агента, затем вызовите `$moss-image-prompt-enhancer`, указав идею изображения, желаемый вывод (caption или Layout) и размеры холста. Вставьте скомпилированный результат в положительный промпт MOSS-Image; для Layout используйте те же размеры генерации.

![MOSS-Image-Base and MOSS-Image-SFT](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/teaser.webp)

## Содержание

- [Новости](#news)
- [Проекты сообщества](#community-projects)
- [Руководство пользователя](#user-guide)
- [ComfyUI](#comfyui)
- [Навык Prompt Enhancer](#prompt-enhancer)
- [Модели](#models)
- [Быстрый старт](#quick-start)
  - [Установка](#installation)
  - [Python](#python)
  - [Gradio](#gradio)
  - [Настройки сэмплирования](#sampling-settings)
  - [Память и производительность](#memory-and-performance)
- [Генерация изображений по компоновке](#layout-generation)
- [Галерея примеров](#showcase)
- [Цитирование](#citation)
- [Лицензия и благодарности](#license)
- [История звёзд](#star-history)

<a id="models"></a>

## 🤗 Модели

| Модель | Описание |
| --- | --- |
| [MOSS-Image-Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base) · [ModelScope](https://modelscope.cn/models/openmoss/MOSS-Image-Base) | Базовая модель text-to-image |
| [MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) · [ModelScope](https://modelscope.cn/models/openmoss/MOSS-Image-SFT) | Дообучена из MOSS-Image-Base на отобранных данных |

### Base и SFT

В этом примере SFT даёт более чёткую группировку текста и более упорядоченную компоновку доски.

| MOSS-Image-Base | MOSS-Image-SFT |
| --- | --- |
| ![MOSS-Image-Base](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/comparison/base.webp) | ![MOSS-Image-SFT](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/comparison/sft.webp) |


<!-- MOSS-Image-Base uses a 42-layer diffusion transformer, a Qwen3.5-9B text encoder,
and a FLUX.2 VAE. -->

<a id="quick-start"></a>

## 🚀 Быстрый старт

<a id="installation"></a>

### 🛠️ Установка

```bash
git clone https://github.com/OpenMOSS/MOSS-Image.git
cd MOSS-Image
python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

### Apple Silicon / MPS

[Настройка на Mac с Apple silicon и ограничения](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/docs/macos.md) · M1 Max / 32GB

<a id="python"></a>

### 🐍 Python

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
image = pipe(
    "A wide view of a refrigerator beside a kitchen counter with a fruit bowl. A small sticky note on the refrigerator door is handwritten in Chinese:“\n记得买牛奶和鸡蛋！\n牛奶两盒，鸡蛋一打。\n顺便带一袋面包。”",
    height=1456,
    width=1456,
    num_inference_steps=50,
    guidance_scale=3.0,
    uncond_skip_layers=[22],
    generator=torch.Generator("cpu").manual_seed(42),
).images[0]
image.save("refrigerator_note.png")
```

<a id="gradio"></a>

### 🎨 Gradio

```bash
pip install -e '.[ui]'
python gradio_app.py --model OpenMOSS-Team/MOSS-Image-Base
```

<a id="sampling-settings"></a>

### 🎛️ Настройки сэмплирования

| Параметр | По умолчанию |
| --- | --- |
| Сэмплер | Flow-matching Euler |
| Шаги | 50 |
| CFG | 3 |
| Shift | 5 |
| Пропуск слоёв | Пропуск негативной ветви на слое 22 |
| Негативный промпт (Python API) | Пустой |

Рекомендации по сэмплированию и промптам см. в [руководстве пользователя](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/USERGUIDE.md).

<a id="memory-and-performance"></a>

### ⚡ Память и производительность

Выберите режим памяти (Memory mode) в расширенных настройках Gradio:

| Режим | Поведение |
| --- | --- |
| GPU resident | Держать всю модель на GPU |
| Component | Перемещать компоненты модели между CPU и GPU по мере необходимости |
| Sequential · fallback | Меньший расход памяти при более медленном инференсе |
| Low memory | Держать веса DiT в оперативной памяти CPU; веса текстового энкодера и VAE загружать с диска по мере необходимости |

Если памяти GPU недостаточно, выберите Sequential или уменьшите размер изображения.
Для меньшего расхода памяти GPU и системной памяти выберите профиль `minimal` (режим Low memory):

```bash
python gradio_app.py --profile minimal --model OpenMOSS-Team/MOSS-Image-Base
```

Профиль `auto` выбирает `minimal` при бюджете GPU менее 12 ГиБ. Храните файлы модели
на SSD: DiT остаётся в оперативной памяти CPU, а текстовый энкодер и VAE загружают веса по мере необходимости.

Измеренный пиковый расход для одного изображения 1024×1024 при 50 шагах:

| Ресурс | Пиковый расход |
| --- | --- |
| Память GPU PyTorch, выделено / зарезервировано | 3.65 / 3.85 ГиБ |
| Системная RAM задачи, включая файловый кэш | 14.00 ГиБ |

Compile DiT по умолчанию отключён и недоступен в режимах Sequential и Low memory.

<a id="layout-generation"></a>

## 📐 Генерация изображений по компоновке

MOSS-Image использует JSON-входы компоновки для управления размещением текста и расположением объектов
в сложных композициях text-to-image. Приведённое ниже изображение сгенерировано MOSS-Image
с использованием управления компоновкой.

Компоновки также могут поддерживать контролируемое редактирование и удобные инструменты работы с компоновкой.
Редактируя текст, описания элементов и ограничивающие рамки, пользователи могут структурированно
корректировать содержание и композицию изображения.

[![Layout bounding boxes](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/layout-bboxes.webp)](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/layout-bboxes.svg)

Вставьте JSON компоновки в поле Prompt в Gradio, чтобы задать сцену, текст,
объекты и их положение. В следующем примере используется компоновка `summary`/`items` для холста **1024×1024**.
Сохраните её как `layout.json`:

```json
{
  "summary": {
    "meta": ["poster"],
    "canvas": "single",
    "caption": "A minimalist travel poster with a cream background, a blue mountain illustration, and the title EXPLORE at the top."
  },
  "items": [
    {
      "label": "text",
      "caption": "Large dark-blue uppercase title centered at the top.",
      "text": "EXPLORE",
      "bbox": [-416, -384, -288, 384]
    },
    {
      "label": "object",
      "caption": "A flat blue mountain illustration in the lower center.",
      "bbox": [-192, -288, 384, 288]
    }
  ],
  "bbox_coord_space": "abs_centralized",
  "bbox_format": "yxyx"
}
```

- `summary.caption` описывает сцену в целом и стиль.
- `items` описывает отдельные элементы: `label`, `caption` и `bbox`, а также
  `text` — слова, которые нужно отрисовать.
- `bbox_format: "yxyx"` задаёт `[y_min, x_min, y_max, x_max]`.
- `bbox_coord_space: "abs_centralized"` использует пиксельные координаты относительно
  центра холста. На холсте 1024×1024 каждая ось идёт от −512 до +512;
  x растёт вправо, y растёт вниз. Для холста шириной W
  и высотой H вычтите W/2 из обычных координат x и H/2 из координат y.

Координаты должны соответствовать запрашиваемым размерам вывода. В Gradio
вставьте JSON в поле промпта и задайте соответствующие ширину и высоту. В
Python API передайте `json.dumps(layout, ensure_ascii=False)` как строку промпта.

<a id="showcase"></a>

## 🖼️ Галерея примеров

![Examples overview](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/overview.webp)

![Examples overview 2](https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/assets/showcase/overview2.webp)

<a id="citation"></a>

## 📝 Цитирование

Если вы используете MOSS-Image в своих исследованиях, пожалуйста, цитируйте наш технический отчёт:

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

<a id="license"></a>

## 📄 Лицензия и благодарности

Код отдельного пайплайна распространяется по лицензии [Apache License 2.0](https://github.com/OpenMOSS/MOSS-Image/blob/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/LICENSE).

Мы благодарим команды Diffusers, Qwen и FLUX.

<a id="star-history"></a>

## ⭐ История звёзд

(прим. пер.: встроенная диаграмма Star History опущена как служебный элемент; ссылка: https://www.star-history.com/?repos=OpenMOSS%2FMOSS-Image&type=date)
