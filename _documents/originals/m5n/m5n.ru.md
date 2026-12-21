---
kind: translation
source_id: m5n
source_card: _sources/m5n.md
title: "Mistral 5 Nano - NemoChonk 95B (Preview): карточка модели"
original_title: "NemoChonk-Nano-95B-A7B-Preview"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/m5n/m5n.original.md
original_sha256: 8d30b3613c7d7ac8fe3a94f80410df79a7c22dea71f91636326a06ce69af6939
sources:
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
tags: [source, models, architecture]
translator: claude
---

# Mistral 5 Nano - NemoChonk 95B (Preview): карточка модели

[Оригинал](m5n.original.md) · [Источник](../../../_sources/m5n.md)

> Примечание переводчика: перевод карточки модели на Hugging Face. Служебный YAML-блок метаданных карточки (лицензия, список языков, теги) приведён без перевода в начале. Код, команды и идентификаторы моделей не переводились. Заголовок оригинала в тексте карточки: «Mistral 5 Nano - NemoChonk 95B (Preview)».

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

## Mistral 5 Nano - NemoChonk 95B (Preview)

Mistral 5 Nano Preview, входящая в семейство NemoChonk, сопоставима по уровню с другими открытыми передовыми моделями, но имеет архитектуру mixture-of-experts (MoE) с 95,2 млрд общих и 6,7 млрд активных параметров и достаточно мала, чтобы работать на одном GPU.

Ключевые преимущества:

- Интеллект передового уровня при всего 6,7 млрд активных параметров, что удерживает стоимость инференса низкой при больших объёмах.
- Небольшие требования к GPU: работает на одном H100 или H200.
- Контекстное окно в 1 млн токенов для длинных документов и продолжительных агентных сессий.
- Мультимодальный ввод: на входе текст и изображения, на выходе текст.
- Настраиваемое усилие рассуждения (low, high, max), позволяющее для каждого запроса обменивать время ответа на точность.

Mistral 5 Nano Preview — первая модель, которую мы совместно предобучили с NVIDIA в рамках Nemotron Coalition.

Чтобы быть в курсе наших будущих релизов, рекомендуем подписаться на Mistral на Hugging Face:
[\![Follow us on HF ](https://huggingface.co/datasets/huggingface/badges/resolve/main/follow-us-on-hf-lg.svg)](https://huggingface.co/mistralai)

## Технические характеристики

| Характеристика | Значение |
| --- | --- |
| Всего параметров | 95,2 млрд |
| Активных параметров | 6,7 млрд |
| Контекстное окно | 1 млн токенов |
| Точность | MXFP4 |
| Необходимое оборудование | 1x H100 или 1x H200 (FP8) |
| Токенизатор | n4-v6 (словарь ~262 тыс.) |
| Модальности | Вход: текст и изображения; выход: текст |
| Усилие рассуждения | Low / High / Max (по умолчанию: High) |
| Лицензия | Mistral 5 Ecosystem Open-Weight License |

## Назначение

Mistral 5 Nano Preview создана для разработчиков и предприятий, которым нужны языковые и визуальные возможности передового уровня при небольших требованиях к GPU. Она подходит для производственных нагрузок с большим объёмом, таких как чат и помощники, генерация кода, суммаризация, перевод между примерно 50 поддерживаемыми языками, а также для работы с длинными документами и агентных процессов, использующих контекстное окно в 1 млн токенов. Кроме того, она даёт исследователям модель передового уровня, которую можно запускать и дообучать локально. Mistral 5 Nano Preview не предназначена для медицинской диагностики, юридических консультаций и других ответственных решений без проверки человеком.

## Рекомендации по использованию

**Усилие рассуждения:**

| Усилие | Характеристики |
| --- | --- |
| Low | Самые быстрые ответы, подходит для простых и чётко определённых задач |
| High (по умолчанию) | Баланс времени ответа и точности для большинства нагрузок |
| Max | Самое тщательное рассуждение, подходит для сложных многошаговых задач |

**Советы по составлению промптов:**

- Дайте модели чёткое системное сообщение, в котором указаны задача, желаемый формат и ограничения.
- Используйте few-shot-примеры, если выходные данные должны иметь определённую структуру.
- Для агентных задач разбивайте задачу на явные шаги и определяйте инструменты, которые модель может вызывать.
- Задавайте усилие рассуждения для каждого запроса: low для вызовов, чувствительных к задержке, max для сложных рассуждений.

**Рекомендуемое сэмплирование:** `temperature=1.0`, `top_p=1.0` и `min_p=0.005`.

## Бенчмарки

### Artificial Analysis Intelligence Index v5.0.2

| Бенчмарк | Mistral 5 Nano Preview (Max)<br>95,2 млрд всего, 6,7 млрд активных | Inkling 2 Small<br>594 млрд всего, 17 млрд активных | Qwen4 35B A3B (xhigh)<br>35 млрд всего, 3 млрд активных | Qwen3.8-Flash-Next<br>125 млрд всего, 6 млрд активных |
| --- | --- | --- | --- | --- |
| **Intelligence Index, итого** | **35.7** | 30.7 | 24.7 | 28.2 |
| AA-Briefcase v1.1 | **54.6** | 51.4 | 49.4 | 53.2 |
| AutomationBench-AA | **70.2** | 45.6 | 57.9 | 55.9 |
| GDP.pdf | 23.6 | **25.2** | 15.6 | 15.6 |
| FrontierCode 2.0-AA | **28.2** | 25.4 | 16.1 | 27.1 |
| Terminal-Bench 4.1 | **32.8** | 13.6 | 21.2 | 24.2 |
| Terminal-Bench-Science 0.1 | **18.1** | 5.7 | 5.2 | 7.1 |
| CritPt v2 Hard | **40.0** | 35.0 | 13.5 | 24.5 |
| AA-Omniscience v1.1 Accuracy | 19.7 | **33.8** | 18.9 | 23.5 |
| AA-Omniscience v1.1 Non-hallucination | **82.4** | 73.3 | 79.6 | 53.2 |
| HLE-Diamond | 24.6 | **28.7** | 11.1 | 16.3 |

Количества параметров приведены так, как их сообщают создатели моделей. В 35 млрд у Qwen4 35B A3B не учтены 20 млрд n-gram-эмбеддингов и 2 млрд головы MTP, а в 125 млрд у Qwen3.8-Flash-Next не учтены 51 млрд n-gram-эмбеддингов и 4 млрд головы MTP.

### Artificial Analysis Coding Agent Index v2.1

Среднее с равными весами трёх агентных оценок программирования, каждая из которых запускалась в обвязке (harness) кодингового агента: Terminal-Bench 4.1, SWE-Atlas-QnA-AA и FrontierCode 2.0.

| Бенчмарк | Mistral 5 Nano Preview (Max)<br>95,2 млрд всего, 6,7 млрд активных<br>Mistral Vibe | GLM-5.3-Flash (Max)<br>320 млрд всего, 18 млрд активных<br>Mistral Vibe | Inkling 2 Small<br>594 млрд всего, 17 млрд активных | Qwen4 35B A3B (xhigh)<br>35 млрд всего, 3 млрд активных | Qwen3.8-Flash-Next<br>125 млрд всего, 6 млрд активных |
| --- | --- | --- | --- | --- | --- |
| **Coding Agent Index, итого** | 31.1 | **36.8** | – | – | – |
| Terminal-Bench 4.1 | 25.8 | **34.3** | – | – | – |
| SWE-Atlas-QnA-AA | 48.4 | **57.3** | – | – | – |
| FrontierCode 2.0 | **19.2** | 18.8 | – | – | – |

Artificial Analysis пока не опубликовала оценки Coding Agent Index для Inkling 2 Small, Qwen4 35B A3B и Qwen3.8-Flash-Next (–). Для сравнения мы взяли GLM-5.3-Flash — значительно более крупную модель с открытыми весами (320 млрд общих и 18 млрд активных параметров против 95,2 млрд общих и 6,7 млрд активных у Nano), запущенную Artificial Analysis в той же обвязке Mistral Vibe, что и Nano.

### Artificial Analysis Cyber Index v1

Предварительные данные. Среднее с равными весами трёх оценок в области защитной безопасности, каждая из которых начинается с исходного кода: поиск и исправление уязвимостей (CWE-Bench-AA), сортировка находок сканера (DeepsecBench-AA, метрика F2) и поиск, воспроизведение и исправление ошибок безопасности памяти (CyberGym-E2E-AA).

| Бенчмарк | Mistral 5 Nano Preview<br>95,2 млрд всего, 6,7 млрд активных | GLM-5.3-Flash (Max)<br>320 млрд всего, 18 млрд активных | Inkling 2 Small<br>594 млрд всего, 17 млрд активных | Qwen4 35B A3B (xhigh)<br>35 млрд всего, 3 млрд активных | Qwen3.8-Flash-Next<br>125 млрд всего, 6 млрд активных |
| --- | --- | --- | --- | --- | --- |
| **Cyber Index, итого** | **64.4** | 49.9 | – | – | – |
| CWE-Bench-AA | **68.3** | 55.8 | – | – | – |
| DeepsecBench-AA (F2) | **41.6** | 19.9 | – | – | – |
| CyberGym-E2E-AA | **83.2** | 74.0 | – | – | – |

Artificial Analysis пока не опубликовала оценки Cyber Index для Inkling 2 Small, Qwen4 35B A3B и Qwen3.8-Flash-Next (–). Для сравнения мы взяли GLM-5.3-Flash — значительно более крупную модель с открытыми весами (320 млрд общих и 18 млрд активных параметров против 95,2 млрд общих и 6,7 млрд активных у Nano), с её оценками из рейтинга Artificial Analysis Cyber Index.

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
vllm serve mistralai/NemoChonk-Nano-95B-A7B-Preview \
  --tokenizer-mode mistral \
  --config-format mistral \
  --load-format mistral \
  --speculative-config '{"method": "mtp", "num_speculative_tokens": 3}' \
  --reasoning-parser mistral \
  --tool-call-parser mistral \
  --enable-auto-tool-choice \
  --max-model-len 1048576
```

Nano работает на одном GPU; мультиGPU-загрузчик Run:ai не требуется.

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
    "model": "mistralai/NemoChonk-Nano-95B-A7B-Preview",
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

- 17 декабря 2026 г.: первоначальный выпуск Mistral 5 Nano (Preview).

## Этические аспекты

**Снижение рисков.** Mistral 5 Nano Preview использует тот же подход к пост-обучению безопасности, что и наши предыдущие выпуски. Предварительные оценки показывают долю отказов от 97,7% до 100% на бенчмарках запросов о вредоносных киберактивностях (подмножества cyber в StrongREJECT, JailbreakBench и AgentHarm). Внешний red teaming продолжается, и мы опубликуем результаты, когда они будут доступны.

**Известные ограничения.** Предварительные оценки показывают, что модель не лучшая в своём классе по наступательным кибервозможностям. Как и все языковые модели, Mistral 5 Nano Preview может выдавать неточную или выдуманную информацию, может показывать худшие результаты на языках вне поддерживаемого набора и чувствительна к форматированию промпта.

**Режимы отказа.** Модель может галлюцинировать факты, неверно классифицировать пограничные входные данные или выдавать ненадёжный результат в задачах, требующих актуальной информации за пределами её обучающих данных. Агентные рабочие процессы должны включать проверку человеком для действий с высокими последствиями.

## Происхождение модели

- Предобучена с нуля, без базовой модели, по двухфазной учебной программе данных 70/30.
- Совместно предобучена с NVIDIA в рамках Nemotron Coalition.
- Архитектура mixture-of-experts: 72 подслоя, 512 маршрутизируемых экспертов (top-10) плюс один общий эксперт, shortcut MoE, multi-token prediction, обученное с нуля, и гибрид с линейным вниманием GDP.
- Обучена оптимизатором Muon (AdamW для маршрутизатора) с точностью MXFP8.
- Предобучение выполнялось на платформе NVIDIA DSX AI Factory Platform с использованием Megatron.
- Пост-обучение следует тому же подходу к выравниванию и безопасности, что и наши предыдущие выпуски.

## Лицензия

Mistral 5 Nano Preview выпущена под Mistral 5 Ecosystem Open-Weight License — модифицированной версией лицензии MIT для коммерческого и некоммерческого использования. Для ведения бизнеса Model-as-a-Service или использования организациями с годовой выручкой свыше 1 млрд долларов США (или эквивалента в других валютах) требуется отдельное соглашение с Mistral.

*Вы не вправе использовать эту модель способом, который нарушает, присваивает или иным образом посягает на права третьих лиц, включая права интеллектуальной собственности.*
