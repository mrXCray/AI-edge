---
kind: translation
source_id: doc-dcc8133d1ab3
source_card: _sources/mossrepo.md
title: "LongLongTextBench (LLTB): длинный текст на сгенерированных изображениях"
original_title: "LongLongTextBench (LLTB)"
date: null
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/doc-dcc8133d1ab3/doc-dcc8133d1ab3.original.md
original_sha256: 009f52efd5483f3294d6ca8fa13384d9c05998ded92684ec0951f16259915238
sources:
  - https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench
tags: [source, research, multimodal]
translator: claude
---

# LongLongTextBench (LLTB): длинный текст на сгенерированных изображениях

[Оригинал](doc-dcc8133d1ab3.original.md) · [Источник](../../../_sources/mossrepo.md)

> Примечание переводчика: карточка набора данных на Hugging Face. Служебный заголовок YAML опущен; в нём указаны языки en и zh, задача text-to-image, менее 1000 записей и лицензия «mixed-source-literary-texts».

**English** | [简体中文](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench/blob/main/README_zh.md)

LLTB — бенчмарк проекта [MOSS-Image](https://github.com/OpenMOSS/MOSS-Image). Он проверяет, как модели передают длинные английские и китайские отрывки на сгенерированных изображениях. В нём **240 промптов**: 120 английских и 120 китайских. Каждый просит нарисовать страницу с названием, автором и литературным отрывком.

Мы следуем схеме оценки [LongText-Bench от X-Omni](https://huggingface.co/datasets/X-Omni/LongText-Bench): на каждый промпт создаются четыре изображения, а полнота текста измеряется с помощью OCR.

## Набор данных

| Язык | Группа длины | Промптов | Длина целевого текста | Единица |
|---|---|---:|---:|---|
| Английский | короткие | 40 | 69–93 | слова |
| Английский | средние | 40 | 191–246 | слова |
| Английский | длинные | 40 | 470–570 | слова |
| Китайский | короткие | 40 | 330–393 | знаки |
| Китайский | средние | 40 | 923–1078 | знаки |
| Китайский | длинные | 40 | 1284–1601 | знаки |

Длина считается по нормализованным названию, автору и отрывку, которые участвуют в оценке. В каждой группе по языку и длине 20 отрывков `classical` и 20 `modern`. 240 промптов получены из 80 отрывков, каждый представлен в трёх длинах.

## Загрузка

```bash
pip install datasets
```

```python
from datasets import load_dataset

ds = load_dataset("OpenMOSS-Team/LongLongTextBench", "default", split="test")
prompt = ds[0]["prompt"]
ground_truth = ds[0]["gt_text"]
```

В конфигурациях `default`, `en` и `zh` в части `test` соответственно 240, 120 и 120 строк.

| Поле | Значение |
|---|---|
| `prompt_id`, `sample_id` | Числовой и описательный идентификаторы задания |
| `language` | `en` или `zh` |
| `style` | `classical` или `modern` |
| `length` | `short`, `medium` или `long` |
| `prompt` | Полный ввод для генерации с инструкциями и переносами строк |
| `gt_text` | Целевые название, автор и отрывок для оценки |
| `text` | Список из одного элемента с `gt_text` |
| `text_length`, `text_length_unit` | Нормализованная длина целевого текста и единица (`word` или `character`) |
| `title`, `author` | Название и указание автора |

## Генерация

С Python 3.10+ и Pillow выполните из корня репозитория:

```bash
python evaluation/bench.py export --output jobs.jsonl --n-samples 4 --seed 42
python evaluation/local_inference.py --adapter my_adapter:generate \
  --jobs jobs.jsonl --images images
```

Экспорт создаёт 960 заданий с полным промптом, размерами изображения, seed и именем выходного файла. Опишите в `my_adapter.py` функцию `generate(*, prompt, seed, width, height)`, возвращающую изображение PIL. Генерация идёт на холсте 1024×1024; результаты сохраняются как `images/<prompt_id>/samples/<sample_index>.png`, оба номера дополняются нулями до пяти цифр.

## Оценка

Нужны среда PyTorch/torchvision с поддержкой CUDA и локальный чекпойнт [Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct):

```bash
python -m pip install -r evaluation/requirements.txt
python evaluation/bench.py check --images images --n-samples 4
python evaluation/bench.py score \
  --images images --output score \
  --ocr-model /path/to/Qwen2.5-VL-7B-Instruct \
  --workers 1 --n-samples 4
```

OCR обрабатывает изображения RGB, приведённые к размеру 1024×1024 фильтром LANCZOS, и выдаёт не более 4096 токенов. Полнота сопоставляет нормализованные целевой текст и текст OCR как мультимножества: для английского берутся слова, для китайского — знаки. Повторы засчитываются не больше раз, чем они встречаются в целевом тексте.

```text
matched = sum_u min(count_target(u), count_ocr(u))
group coverage = sum_image(matched) / sum_image(target_units)
Mean-6 = mean(EN-short, EN-medium, EN-long, ZH-short, ZH-medium, ZH-long)
```

Главный результат — `macro_overall_mean6` в `score/summary.json`, среднее по шести группам языка и длины. Оценки лежат в пределах от 0 до 1. Распознанный текст и оценки каждого изображения сохраняются в `score/en/results.jsonl` и `score/zh/results.jsonl`. Другие параметры описаны в [инструкции по оценке](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench/blob/main/evaluation/README.md).

## Цитирование

Если вы используете LLTB, сошлитесь на [технический отчёт MOSS-Image](https://arxiv.org/abs/2610.23374):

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

## Лицензия

Инструменты оценки распространяются по [Apache-2.0](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench/blob/main/CODE_LICENSE), включая приложенную [лицензию X-Omni](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench/blob/main/evaluation/vendor/X-Omni-LICENSE). Указание авторов текстов и область действия лицензий описаны в [LICENSE.md](https://huggingface.co/datasets/OpenMOSS-Team/LongLongTextBench/blob/main/LICENSE.md).
