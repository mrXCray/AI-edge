---
kind: translation
source_id: timestral-hf
source_card: _sources/timestral-hf.md
title: "Карточка модели Timestral-209M"
original_title: "Timestral-209M"
date: '2026'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/timestral-hf/timestral-hf.original.md
original_sha256: ccc48ddbc821fbd79dc53d86a4f3ef26fd0272786172fcfd3008d792544dec6c
sources:
  - https://huggingface.co/mistralai/Timestral-209M
tags: [source]
translator: claude
---

# Карточка модели Timestral-209M

[Оригинал](timestral-hf.original.md) · [Источник](../../../_sources/timestral-hf.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «Timestral-209M». Команды и код оставлены без изменений.

Mistral AI, Hugging Face. Лицензия в шапке карточки: other.

<h1>![](../../../_media/timestral-hf/fig01.webp) Timestral-209M</h1>

Timestral — **семейство фундаментальных моделей временных рядов** для прогнозирования без дообучения (zero-shot). Оно доступно в версиях с [**5**](https://huggingface.co/mistralai/Timestral-5M), [**28**](https://huggingface.co/mistralai/Timestral-28M), [**123**](https://huggingface.co/mistralai/Timestral-123M) и [**209 млн**](https://huggingface.co/mistralai/Timestral-209M) параметров. 
В этом репозитории находится контрольная точка на 209 млн параметров.

Timestral поддерживает одномерное и многомерное прогнозирование, ковариаты, известные только в прошлом, и ковариаты, известные на будущее, а также вероятностные прогнозы по 21 квантилю. Модель принимает до 32 768 временных шагов истории и за один прямой проход прогнозирует до 1 024 шагов.

Мы открываем исходный код в [репозитории на GitHub](https://github.com/mistralai/timestral/), чтобы было легко запустить Timestral и воспроизвести наши результаты в тестах.

## Сведения о модели

- **Размер:** 209 млн параметров.
- **Архитектура:** трансформер, работающий с фрагментами ряда (patch), с вниманием по времени и вниманием по переменным; 24 слоя, размерность эмбеддинга 768.
- **Разбиение на фрагменты:** 32 временных шага на фрагмент. Эмбеддинг каждого фрагмента строится по его значениям вместе с признаками пропущенных значений.
- **Длина контекста:** до 32 768 временных шагов (1 024 фрагмента). 
- **Горизонт прогноза**: до 1 024 временных шагов (32 фрагмента) за один прямой проход. Более дальние горизонты прогнозируются блок за блоком: медианный прогноз каждого блока добавляется к контексту.
- **Выходы:** 21 квантиль (0,01; 0,05; 0,1; 0,15; …; 0,85; 0,9; 0,95; 0,99). 
- **Входы:** одна или несколько целевых переменных, а также ковариаты, известные только в прошлом, и ковариаты, известные на будущее, числовые или категориальные (категориальные кодируются по целевой переменной, target encoding). Пропущенные значения обозначаются NaN.
- **Инференс:** PyTorch на CPU или GPU.

## Тесты
Timestral-209M показывает **лучшую среди существующих моделей точность без дообучения (zero-shot)** в трёх основных тестах прогнозирования: [GIFT-Eval](https://huggingface.co/spaces/Salesforce/GIFT-Eval), [TIME](https://huggingface.co/spaces/Real-TSF/TIME-leaderboard) и [fev-bench](https://huggingface.co/spaces/autogluon/fev-bench).

### Timestral-209M в сравнении с другими моделями
| Тест | Показатель | [Timestral-209M](https://huggingface.co/mistralai/Timestral-209M) | t0-gamma | TimesFM-3 | Toto-2.0-2.5B | Chronos-2 |
|---|---|---|---|---|---|---|
| GIFT-Eval | MASE ↓ | **0,658** | 0,661 | 0,667 | 0,696 | 0,698 |
| | CRPS ↓ | **0,446** | 0,452 | 0,456 | 0,476 | 0,485 |
| TIME | MASE ↓ | **0,626** | 0,637 | 0,640 | 0,642 | 0,662 |
| | CRPS ↓ | **0,522** | 0,534 | 0,536 | 0,539 | 0,556 |
| fev-bench | skill score по SQL ↑ | **50,39** | 49,42 | 48,99 | 44,42 | 47,28 |
| | skill score по MASE ↑ | **39,49** | 37,99 | 37,82 | 32,54 | 35,50 |

### Результаты всего семейства Timestral
| Тест | Показатель | [Timestral-5M](https://huggingface.co/mistralai/Timestral-5M) | [Timestral-28M](https://huggingface.co/mistralai/Timestral-28M) | [Timestral-123M](https://huggingface.co/mistralai/Timestral-123M) | [Timestral-209M](https://huggingface.co/mistralai/Timestral-209M) |
|---|---|---|---|---|---|
| GIFT-Eval | MASE ↓ | 0,705 | 0,678 | 0,659 | **0,658** |
| | CRPS ↓ | 0,479 | 0,461 | 0,448 | **0,446** |
| TIME | MASE ↓ | 0,652 | 0,638 | 0,628 | **0,626** |
| | CRPS ↓ | 0,545 | 0,534 | 0,525 | **0,522** |
| fev-bench | skill score по SQL ↑ | 46,19 | 48,42 | 50,18 | **50,39** |
| | skill score по MASE ↑ | 34,54 | 37,27 | 39,19 | **39,49** |

График границы Парето ниже показывает, как в семействе Timestral соотносятся размер модели и качество прогноза.

![Граница Парето для моделей Timestral: размер модели и качество прогноза](../../../_media/timestral-hf/fig02.webp)

## Использование

### Установка

Подготовьте окружение:

```bash
pip install git+https://github.com/mistralai/timestral.git   # Python >= 3.10, torch >= 2.4
```

Или установите из клона репозитория с помощью [uv](https://docs.astral.sh/uv/), взяв версии, закреплённые в `uv.lock`:

```bash
git clone https://github.com/mistralai/timestral.git && cd timestral
uv sync --frozen
source .venv/bin/activate
```

### Запуск модели

Вот простой пример на синтетических данных.

```python
import numpy as np
import torch
from timestral import TimestralForecaster

model = TimestralForecaster.from_pretrained(
    "mistralai/Timestral-209M",
    device="cuda" if torch.cuda.is_available() else "cpu"
)

# Synthetic example: one series with 1,000 historical observations.
context = np.random.default_rng(42).standard_normal(1000).cumsum()
forecast = model.forecast(context, prediction_length=96)

median = forecast.median
lower, upper = forecast.quantile(0.1), forecast.quantile(0.9)
```

Подробнее — в нашем [репозитории на GitHub](https://github.com/mistralai/timestral/)!

## Дополнительные материалы
- [Статья в блоге](https://mistral.ai/news/timestral/)
- [Репозиторий на GitHub](https://github.com/mistralai/timestral/)
- Технический отчёт: скоро!

## Лицензия

Модели выпущены под изменённой лицензией MIT: см. [здесь](https://huggingface.co/mistralai/Timestral-209M/blob/main/LICENSE).

*Запрещается использовать эту модель так, чтобы это нарушало права третьих лиц, включая права интеллектуальной собственности, незаконно присваивало их или иным образом посягало на них*
