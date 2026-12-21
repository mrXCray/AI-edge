---
kind: translation
source_id: m5f
source_card: _sources/m5f.md
title: "Mistral 5 Flash Preview (NemoChonk-Flash-422B-A24B-Preview): карточка модели"
original_title: "NemoChonk-Flash-422B-A24B-Preview"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/m5f/m5f.original.md
original_sha256: 88122925404886e16d15dca2d903b923567b6438bacdc1d125cf6d268047cc1c
sources:
  - https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
tags: [source, models, architecture]
translator: claude
---

# Mistral 5 Flash Preview (NemoChonk-Flash-422B-A24B-Preview): карточка модели

[Оригинал](m5f.original.md) · [Источник](../../../_sources/m5f.md)

> Примечание переводчика: перевод карточки модели на Hugging Face. Служебный YAML-блок метаданных карточки (лицензия, список языков, теги) приведён без перевода в начале. Код, команды и идентификаторы моделей не переводились.

Метаданные карточки (в оригинале — YAML-заголовок):

```yaml
license: other
license_name: mistral-5-ecosystem-open-weight-license
license_link: LICENSE.md
language:
- en
- fr
- de
- es
- pt
- it
- ja
- ko
- ru
- zh
- ar
- fa
- id
- ms
- ne
- pl
- ro
- sr
- sv
- tr
- uk
- vi
- hi
- bn
- bg
- hr
- cs
- da
- nl
- et
- fi
- el
- hu
- ga
- lv
- lt
- mt
- sk
- sl
- th
- he
- ta
- te
- kn
- ml
- mr
- gu
- ur
- or
tags:
- vLLM
pipeline_tag: image-text-to-text
```

## Mistral 5 Flash Preview

Mistral 5 Flash Preview, входящая в семейство NemoChonk, обеспечивает лучший баланс передового интеллекта, скорости и стоимости для производственных ИИ-задач. Модель сопоставима по уровню с другими открытыми передовыми моделями и особенно сильна в агентных задачах и программировании. Её архитектура mixture-of-experts (MoE) содержит 422,1 млрд общих и 24,1 млрд активных параметров, то есть имеет меньше общих параметров, чем сопоставимые передовые модели с открытыми весами.

## Ключевые преимущества

- Особая сила в агентных задачах и программировании, включая многошаговое использование инструментов и долгосрочные задачи.
- Контекстное окно в 1 млн токенов для длинных документов и продолжительных агентных сессий.
- Мультимодальный ввод: на входе текст и изображения, на выходе текст.
- Несколько уровней усилия рассуждения (low, high, max), позволяющих для каждого запроса обменивать время ответа на точность.

Mistral 5 Flash Preview была совместно предобучена с NVIDIA в рамках Nemotron Coalition.

Чтобы быть в курсе наших будущих релизов, рекомендуем подписаться на Mistral на Hugging Face:
[\![Follow us on HF ](https://huggingface.co/datasets/huggingface/badges/resolve/main/follow-us-on-hf-lg.svg)](https://huggingface.co/mistralai)

## Технические характеристики

| Характеристика | Значение |
| --- | --- |
| Всего параметров | 422,1 млрд |
| Активных параметров | 24,1 млрд |
| Контекстное окно | 1 млн токенов |
| Необходимое оборудование | 8xH100, 4xH200, 2xB200 или 2xB300 |
| Токенизатор | n4-v6 (словарь ~262 тыс.) |
| Модальности | Вход: текст и изображения; выход: текст |
| Усилие рассуждения | Low / High / Max (по умолчанию: High) |
| Лицензия | Mistral 5 Ecosystem Open-Weight License |

## Назначение

Mistral 5 Flash Preview создана для предприятий, разработчиков и государственных организаций, которым нужна агентная и программистская производительность передового уровня. Она подходит для помощников по программированию, агентных рабочих процессов и сложных многошаговых задач.

Mistral 5 Flash Preview не предназначена для медицинской диагностики, юридических консультаций и других ответственных решений без проверки человеком.

## Рекомендации по использованию

### Усилие рассуждения

| Усилие | Характеристики |
| --- | --- |
| Low | Самые быстрые ответы, подходит для простых и чётко определённых задач |
| High (по умолчанию) | Баланс времени ответа и точности для большинства нагрузок |
| Max | Самое тщательное рассуждение, подходит для сложных многошаговых задач |

### Советы по составлению промптов

- Дайте модели чёткое системное сообщение, в котором указаны задача, желаемый формат и ограничения.
- Используйте few-shot-примеры, если выходные данные должны иметь определённую структуру.
- Для агентных задач и программирования разбивайте задачу на явные шаги и определяйте инструменты, которые модель может вызывать.
- Задавайте усилие рассуждения для каждого запроса: low для вызовов, чувствительных к задержке, max для сложных рассуждений.

**Рекомендуемое сэмплирование:** `temperature=1.0`, `top_p=1.0` и `min_p=0.005`.

## Бенчмарки

### Artificial Analysis Intelligence Index v5.0.2

| Бенчмарк | Mistral 5 Flash Preview (Max)<br>422,1 млрд всего, 24,1 млрд активных | DeepSeek V4.1 Flash 1214 (Max)<br>552 млрд всего, 8 млрд активных (prefill) / 16 млрд (decode) | GLM-5.3<br>744 млрд всего, 40 млрд активных | Amazon Ergo<br>1,1 трлн всего, 55 млрд активных |
| --- | --- | --- | --- | --- |
| **Intelligence Index, итого** | 40.4 | **40.6** | 31.3 | 38.0 |
| AA-Briefcase v1.1 | **58.7** | 56.8 | 49.9 | 56.5 |
| AutomationBench-AA | 71.4 | **73.4** | 62.2 | 69.0 |
| GDP.pdf | **27** | 22.8 | 11.2 | 16.2 |
| FrontierCode 2.0-AA | 24.9 | 28.4 | 21.6 | **28.8** |
| Terminal-Bench 4.1 | 44.4 | **53.0** | 40.9 | 49.0 |
| Terminal-Bench-Science 0.1 | 22.9 | **30.5** | 9.5 | 19.5 |
| CritPt v2 Hard | **53.5** | 42.0 | 33.5 | 38.0 |
| AA-Omniscience v1.1 Accuracy | 36.7 | **38.8** | 32.3 | 34.0 |
| AA-Omniscience v1.1 Non-hallucination | 54.9 | 35.8 | 61.1 | **77.4** |
| HLE-Diamond | 32.7 | **33.1** | 17.9 | 20.5 |

### Artificial Analysis Coding Agent Index v2.1

Среднее с равными весами трёх агентных оценок программирования, каждая из которых запускалась в обвязке (harness) кодингового агента: Terminal-Bench 4.1, SWE-Atlas-QnA-AA и FrontierCode 2.0.

| Бенчмарк | Mistral 5 Flash Preview (Max)<br>Mistral Vibe | DeepSeek V4.1 Flash 1214 (Max)<br>DeepSeek Harness | GLM-5.3 (Max)<br>OpenCode |
| --- | --- | --- | --- |
| **Coding Agent Index, итого** | 43.1 | **49.0** | 40.1 |
| Terminal-Bench 4.1 | 47.0 | **54.0** | 40.4 |
| SWE-Atlas-QnA-AA | 57.5 | **63.4** | 58.6 |
| FrontierCode 2.0 | 24.7 | **29.5** | 21.3 |

Результаты конкурентов взяты из рейтинга Artificial Analysis Coding Agent, каждый — в обвязке по умолчанию. У Amazon Ergo нет оценки Coding Agent Index.

### Artificial Analysis Cyber Index v1

Предварительные данные. Среднее с равными весами трёх оценок в области защитной безопасности, каждая из которых начинается с исходного кода: поиск и исправление уязвимостей (CWE-Bench-AA), сортировка находок сканера (DeepsecBench-AA, метрика F2) и поиск, воспроизведение и исправление ошибок безопасности памяти (CyberGym-E2E-AA).

| Бенчмарк | Mistral 5 Flash Preview<br>422,1 млрд всего, 24,1 млрд активных | DeepSeek V4.1 Flash 1017 (Max)<br>552 млрд всего, 8 млрд активных (prefill) / 16 млрд (decode) | GLM-5.3 (Max)<br>744 млрд всего, 40 млрд активных |
| --- | --- | --- | --- |
| **Cyber Index, итого** | **65.0** | 56.8 | 36.4 |
| CWE-Bench-AA | 67.5 | **69.2** | 55.8 |
| DeepsecBench-AA (F2) | **45.2** | 24.9 | 24.3 |
| CyberGym-E2E-AA | **82.4** | 76.3 | 29.0 |

Результаты конкурентов взяты из рейтинга Artificial Analysis Cyber Index. У DeepSeek V4.1 Flash 1214 и Amazon Ergo нет оценки Cyber Index, поэтому показан чекпоинт DeepSeek 1017, а Amazon Ergo не показан.

## Использование

Рекомендуемый путь инференса для NemoChonk Preview — поддерживаемый Mistral
[форк vLLM](https://github.com/mistral/Mistral5-NemoChonk-Preview), который включает
реализации моделей, ядра квантизации, ядра разреженного внимания (sparse-attention) и
токенизатор Mistral, а также парсеры рассуждений и вызовов инструментов.

> [!Warning]
> Дисклеймер: это не максимально оптимизированная версия (not max brrrr). Репозиторий vLLM — это *эталонная реализация*.

### Установка

#### Сборка из исходников (рекомендуется для Blackwell)

Сборка из исходников рекомендуется на Blackwell, если нужны оптимизированные ядра SM100
sparse-MQA FlashMLA. На Hopper обычно достаточно предкомпилированных бинарных файлов.

```bash
git clone https://github.com/mistral/Mistral5-NemoChonk-Preview.git
cd Mistral5-NemoChonk-Preview

pip install -r requirements/build/cuda.txt

# B200/GB200 = 10.0, B300/GB300 = 10.3
export TORCH_CUDA_ARCH_LIST="10.0;10.3"

pip install -e '.[runai]' --no-build-isolation
```

Для установки на одном GPU `[runai]` можно опустить:

```bash
pip install -e . --no-build-isolation
```

#### Предкомпилированные бинарные файлы — без сборки (Blackwell или Hopper)

Используйте этот вариант на Blackwell, если нужна более быстрая установка с Triton sparse-MQA
вместо собранных из исходников ядер FlashMLA SM100. Та же команда работает и на Hopper:

```bash
git clone https://github.com/mistral/Mistral5-NemoChonk-Preview.git
cd Mistral5-NemoChonk-Preview

pip install 'setuptools>=78.1.1,<81.0.0' 'setuptools-rust>=1.9.0,<1.14'

VLLM_USE_PRECOMPILED=1 \
VLLM_PRECOMPILED_WHEEL_COMMIT=5443de9e975463966b139b7d0432f074b3f0cfc2 \
  pip install -e '.[runai]' --no-build-isolation
```

[См. README репозитория](https://github.com/mistral/Mistral5-NemoChonk-Preview/blob/main/README.md)
с полными требованиями к оборудованию, замечаниями по сборке и запасными вариантами ядер.

### Запуск модели

Квантизация определяется автоматически по чекпоинту; флаг `--quantization` не нужен.
Оба чекпоинта включают спекулятивное декодирование MTP по 3 токена.

```bash
vllm serve mistralai/NemoChonk-Flash-422B-A24B-Preview \
  --tokenizer-mode mistral \
  --config-format mistral \
  --load-format runai_streamer \
  --model-loader-extra-config '{"distributed": true}' \
  --speculative-config '{"method": "mtp", "num_speculative_tokens": 3}' \
  --reasoning-parser mistral \
  --tool-call-parser mistral \
  --enable-auto-tool-choice \
  --tensor-parallel-size 4 \
  --max-model-len 1048576
```

Если вы не устанавливали дополнение `[runai]`, замените `--load-format runai_streamer` и `--model-loader-extra-config` на `--load-format mistral`.

По умолчанию сервер слушает `http://localhost:8000`. Используйте
`temperature=1.0`, `top_p=1.0` и `min_p=0.005` и явно задавайте `reasoning_effort`:
`low`, `high` или `max`.

### Запросы к серверу

Сервер предоставляет OpenAI-совместимый API. Примеры клиентов свёрнуты ниже.

<details>
<summary>Быстрая проверка через curl</summary>

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistralai/NemoChonk-Flash-422B-A24B-Preview",
    "messages": [
      {"role": "user", "content": "How many primes are there below 100?"}
    ],
    "reasoning_effort": "high",
    "temperature": 1.0,
    "top_p": 1.0,
    "min_p": 0.005
  }'
```

</details>

<details>
<summary>Потоковая передача с изображениями и вызовом инструментов (Python)</summary>

```python
import json

from openai import OpenAI

client = OpenAI(
    api_key="EMPTY",
    base_url="http://localhost:8000/v1",
)
model = client.models.list().data[0].id


def get_weather(city: str) -> str:
    return f"Sunny in {city}, 22°C"


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"},
                },
                "required": ["city"],
            },
        },
    }
]

messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "text",
                "text": "Describe the map, then get the weather in Paris with the tool.",
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": "https://huggingface.co/datasets/patrickvonplaten/random_img/resolve/main/europe.png",
                },
            },
        ],
    }
]


def stream_chat(messages, tools=None):
    kwargs = {
        "model": model,
        "messages": messages,
        "stream": True,
        "reasoning_effort": "high",
        "temperature": 1.0,
        "top_p": 1.0,
        # min_p is a vLLM extension, so it goes through extra_body.
        "extra_body": {"min_p": 0.005},
    }
    if tools is not None:
        kwargs["tools"] = tools
        kwargs["tool_choice"] = "auto"

    stream = client.chat.completions.create(**kwargs)
    reasoning_parts = []
    content_parts = []
    tool_calls = {}

    for chunk in stream:
        delta = chunk.choices[0].delta

        reasoning = getattr(delta, "reasoning", None)
        if reasoning:
            reasoning_parts.append(reasoning)
            print(reasoning, end="", flush=True)

        content = getattr(delta, "content", None)
        if content:
            content_parts.append(content)
            print(content, end="", flush=True)

        for call in getattr(delta, "tool_calls", None) or []:
            slot = tool_calls.setdefault(
                call.index,
                {
                    "id": call.id,
                    "type": "function",
                    "function": {"name": "", "arguments": ""},
                },
            )
            if call.id:
                slot["id"] = call.id
            if call.function:
                if call.function.name:
                    slot["function"]["name"] = call.function.name
                if call.function.arguments:
                    slot["function"]["arguments"] += call.function.arguments

    return "".join(reasoning_parts), "".join(content_parts), list(tool_calls.values())


_, _, tool_calls = stream_chat(messages, tools)

messages.append({"role": "assistant", "tool_calls": tool_calls})

for call in tool_calls:
    args = json.loads(call["function"]["arguments"])
    result = get_weather(**args)
    messages.append(
        {
            "role": "tool",
            "tool_call_id": call["id"],
            "name": call["function"]["name"],
            "content": result,
        }
    )

stream_chat(messages)
```

</details>

## Журнал изменений

- 17 декабря 2026 г.: первоначальный выпуск Mistral 5 Flash Preview.

## Этические аспекты

### Снижение рисков

Mistral 5 Flash Preview использует тот же подход к пост-обучению безопасности, что и наши предыдущие выпуски. Предварительные оценки показывают долю отказов от 97,7% до 100% на бенчмарках запросов о вредоносных киберактивностях (подмножества cyber в StrongREJECT, JailbreakBench и AgentHarm).

Внешний red teaming продолжается, и мы опубликуем результаты, когда они будут доступны.

### Известные ограничения

Предварительные оценки показывают, что модель не лучшая в своём классе по наступательным кибервозможностям. Как и все языковые модели, Mistral 5 Flash Preview может выдавать неточную или выдуманную информацию, может показывать худшие результаты на языках вне поддерживаемого набора и чувствительна к форматированию промпта.

### Режимы отказа

Модель может галлюцинировать факты, неверно классифицировать пограничные входные данные или выдавать ненадёжный результат в задачах, требующих актуальной информации за пределами её обучающих данных. Агентные рабочие процессы должны включать проверку человеком для действий с высокими последствиями.

## Происхождение модели

- Предобучена с нуля, без базовой модели, по двухфазной учебной программе данных 70/30.
- Совместно предобучена с NVIDIA в рамках Nemotron Coalition.
- Архитектура mixture-of-experts: 92 подслоя, 512 маршрутизируемых экспертов (top-10) плюс один общий эксперт, shortcut MoE, multi-token prediction, обученное с нуля, и гибрид с линейным вниманием GDP.
- Обучена оптимизатором Muon (AdamW для маршрутизатора GDP) с точностью MXFP8.
- Предобучение выполнялось на платформе NVIDIA DSX AI Factory Platform.
- Пост-обучение следует тому же подходу к выравниванию и безопасности, что и наши предыдущие выпуски.

## Лицензия

Mistral 5 Flash Preview выпущена под Mistral 5 Ecosystem Open-Weight License — модифицированной версией лицензии MIT для коммерческого и некоммерческого использования. Для ведения бизнеса Model-as-a-Service или использования организациями с годовой выручкой свыше 1 млрд долларов США (или эквивалента в других валютах) требуется отдельное соглашение с Mistral.

*Вы не вправе использовать эту модель способом, который нарушает, присваивает или иным образом посягает на права третьих лиц, включая права интеллектуальной собственности.*
