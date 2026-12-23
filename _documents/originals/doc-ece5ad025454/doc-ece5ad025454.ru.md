---
kind: translation
source_id: doc-ece5ad025454
source_card: _sources/theta.md
title: "Theta-3B: карточка модели"
original_title: "Theta-3B"
date: null
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/doc-ece5ad025454/doc-ece5ad025454.original.md
original_sha256: 338940748261a08992491922c4de4e536a89aea4e8f803f005746c9d5726c7dd
sources:
  - https://huggingface.co/weightspacelabs/theta-3B
tags: [source, models, weights, research]
translator: claude
---

# Theta-3B: карточка модели

[Оригинал](doc-ece5ad025454.original.md) · [Источник](../../../_sources/theta.md)

> Примечание переводчика: переведён README целиком. Служебная шапка со свойствами модели и библиографическая запись BibTeX оставлены в оригинале, лицензия в шапке — MIT.

Theta 3B — чекпойнт на 3 млрд параметров из семейства Theta, фундаментальной модели нейронных сетей.

Она кодирует веса модели в компактное дифференцируемое латентное пространство и декодирует их обратно в работающие сети.

[Блог](https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release) · [Arxiv](https://arxiv.org/abs/2612.25075) · [Код](https://github.com/weightspacelabs/theta) · [Быстрый старт](https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb)

## Зачем нужно пространство весов?

Сегодняшние нейронные сети учатся на тексте, изображениях или коде. Theta учится на самих сетях: она напрямую кодирует и декодирует веса моделей. Её крупнейший чекпойнт — трансформер на 3 млрд параметров, обученный на **50 000 моделях с открытыми весами**, отобранных из более чем 3,2 млн моделей на Hugging Face. Он сжимает модели в компактное латентное пространство, где их можно сравнивать, восстанавливать и оптимизировать. Хотя Theta обучали только восстанавливать веса, она уже показывает полезные способности: родственные модели оказываются в латентном пространстве рядом; ResNet-50 для ImageNet после восстановления достигает **точности top-1 60,4%**, а после 10 шагов уточнения — **67,4%** (у исходной 76,3%); небольшая свёрточная сеть для CIFAR-10 достигает точности 66% на тесте за **в 2,8 раза меньшее число шагов**, чем Adam на её весах.

## Результаты

| Модель | Восстановление, top-1 ↑ | После 10 шагов уточнения, top-1 ↑ | Латентная оптимизация, ускорение относительно Adam ↑ |
|---|---:|---:|---:|
| [Theta-200M](https://huggingface.co/weightspacelabs/theta-200M) | 37,9% | 44,6% | 1,33× |
| [Theta-1B](https://huggingface.co/weightspacelabs/theta-1B) | 47,7% | 55,1% | 1,23× |
| [Theta-3B](https://huggingface.co/weightspacelabs/theta-3B) | **55,0%** | **65,3%** | **1,46×** |

Восстановление: средняя точность top-1 шести сетей, декодированных из латентов Theta (у исходных 77,7%), до и после 10 шагов уточнения в латентном пространстве. Латентная оптимизация: во сколько раз меньше шагов нужно до той же точности на тесте, чем Adam на весах; среднее геометрическое по свёрточной сети для CIFAR-10, крошечному ViT и многослойному перцептрону для Higgs. Подробности в [статье блога](https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release).

<details>
<summary>По сетям: восстановление и уточнение</summary>

Точность top-1 по латентам кодировщика → после 10 шагов уточнения («не видела»: сеть из собственных коллекций авторов, которых нет в обучающей коллекции Theta).

| Сеть | Исходная | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (не видела) | 86,3% | 79,0 → 80,6% | 82,0 → 82,7% | 83,0 → 84,4% |
| ResNet-18, CIFAR-100 (не видела) | 69,6% | 59,1 → 63,2% | 58,2 → 65,9% | 60,3 → 65,4% |
| ViT-S, CIFAR-10 (не видела) | 85,1% | 39,2 → 60,9% | 64,1 → 74,7% | 73,3 → 81,8% |
| ResNet-18, ImageNet | 69,7% | 34,0 → 42,6% | 45,8 → 54,1% | 52,3 → 62,4% |
| ResNet-50, ImageNet | 76,3% | 16,2 → 19,9% | 35,8 → 52,7% | 60,4 → 67,4% |
| ViT-S, ImageNet | 79,4% | 0,1 → 0,1% | 0,3 → 0,6% | 0,8 → 30,6% |
| **Среднее** | **77,7%** | **37,9 → 44,6%** | **47,7 → 55,1%** | **55,0 → 65,3%** |
| GPT-2 (6 слоёв × 128), LM1B: потери предсказания следующего токена ↓ | 4,75 | 7,69 → 6,28 | 7,55 → 6,21 | 6,49 → 5,75 |

</details>

<details>
<summary>По задачам: латентная оптимизация</summary>

Число шагов до одинаковой точности на тесте (медиана по 10 начальным значениям) и ускорение относительно Adam на весах. Простая латентная оптимизация, без ограничения на оболочку (shell constraint).

| Задача | Adam | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| Свёрточная сеть, CIFAR-10 (66% на тесте) | 7 934 | 3 534 (2,25×) | 5 037 (1,58×) | 3 766 (2,11×) |
| Крошечный ViT, CIFAR-10 | 3 060 | 2 860 (1,07×) | 3 150 (0,97×) | 2 540 (1,20×) |
| Перцептрон, Higgs | 1 730 | 1 780 (0,97×) | 1 430 (1,21×) | 1 400 (1,24×) |
| **Среднее геометрическое** | | **1,33×** | **1,23×** | **1,46×** |

Для свёрточной сети Adam использует опубликованную скорость обучения из постановки NiNo; для остальных задач Adam настроен. С ограничением на оболочку Theta-200M обучает свёрточную сеть за 2 822 шага (2,81×).

</details>

## Быстрый старт

```bash
pip install wsl-theta
```

```python
from theta import WeightSpacePipeline
pipeline = WeightSpacePipeline.from_pretrained("weightspacelabs/theta-3B").to("cuda")
```

О кодировании, декодировании, управляющих сигналах и сохранении конвейеров см. [репозиторий на GitHub](https://github.com/weightspacelabs/theta#quickstart-guide).

## Связанные работы

- [SANE — Schürholt et al.](https://arxiv.org/abs/2406.09997)
- [GeoSANE — Hanna et al.](https://arxiv.org/abs/2603.23408)
- [HuggingSANE — Falk et al.](https://arxiv.org/abs/2510.02096)
- [WeightCLIP — Asefaw et al.](https://arxiv.org/abs/2607.03551)
- [NiNo — Knyazev et al.](https://arxiv.org/abs/2409.04434)
- [GHN-3 — Knyazev et al.](https://arxiv.org/abs/2303.04143)
- [Weight Space Learning needs to unify benchmarking!](https://openreview.net/forum?id=r2QmG8OjJ9)
- [A Survey of Weight Space Learning — Han et al.](https://arxiv.org/abs/2603.10090)
- [Awesome Weight Space Learning](https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning)

## Цитирование

```bibtex
@article{wsl2026theta,
  author = {Knyazev, Boris and Lutz, Urban and Falk, Damian and Jin, David and Asefaw, Aron and Meynent, L{\'e}o and Gr{\"a}vinghoff, Moritz and Ettling, Tobias and Tzevelekakis, Konstantinos and St{\"a}deli, Rico and Borth, Damian},
  title = {Theta: A Foundation Model of Neural Networks},
  journal = {arXiv preprint arXiv:2612.25075},
  year = {2026},
  url = {https://arxiv.org/abs/2612.25075},
  note = {Blog: \url{https://weightspacelabs.ai/theta/}}
}
```

## Лицензия

Чекпойнт выпущен под [лицензией MIT](https://github.com/weightspacelabs/theta/blob/main/LICENSE).
