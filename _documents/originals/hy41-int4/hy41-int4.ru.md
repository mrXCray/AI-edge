---
kind: translation
source_id: hy41-int4
source_card: _sources/hy41-int4.md
title: "Вариант Hy4.1 flash с четырёхбитными весами"
original_title: "Hy4.1 flash INT4"
date: '2026-12-24'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/hy41-int4/hy41-int4.original.md
original_sha256: 09b2ffa8b46a79f521c4101452c10c72d9e1e5f3fce69493ed3a8be23a1ad95d
sources:
  - https://huggingface.co/tencent/Hy4.1-flash-INT4
tags: [source]
translator: claude
---

# Вариант Hy4.1 flash с четырёхбитными весами

[Оригинал](hy41-int4.original.md) · [Источник](../../../_sources/hy41-int4.md)

> Примечание переводчика: переведено целиком с английского. Команды и код оставлены без изменений. Внутренние ссылки страницы ведут на заголовки оригинала и в переводе не срабатывают.

<p align="left">
    <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/README_CN.md">Китайский</a>&nbsp;｜&nbsp;английский
</p>
<br>

<p align="center">
  <img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/logo-en.png" alt="Tencent Hy" width="400"/>
</p>

<div align="center" style="line-height: 1;">

[![Лицензия](https://img.shields.io/badge/License-Tencent%20Hy%20License-blue)](#license)
&nbsp;&nbsp;
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Tencent%20Hy-ffc107?color=ffc107&logoColor=white)](https://huggingface.co/tencent/Hy4.1-flash)
&nbsp;&nbsp;
[![ModelScope](https://img.shields.io/badge/ModelScope-Tencent%20Hy-624aff)](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
&nbsp;&nbsp;
[![AtomGit](https://img.shields.io/badge/AtomGit-Tencent%20Hy-red?logoColor=white)](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)

</div>

<p align="center">
  <a href="https://hy.tencent.ai/research/hy4-flash"><b>Официальный сайт</b></a>&nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://github.com/Tencent-Hunyuan/Hy4.1-flash"><b>GitHub</b></a>&nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF"><b>GGUF</b></a>
</p>

---

## Содержание

- [О модели](#model-introduction)
- [Возможности предобученной модели](#pretrained-model-capability)
- [Главные улучшения](#key-improvements)
  - [Повседневная интеллектуальная работа](#everyday-knowledge-work)
  - [Разработка интерфейсов](#frontend-development)
  - [Управление компьютером](#computer-use)
- [Новости](#news)
- [Ссылки на модели](#model-links)
- [Быстрый старт](#quickstart)
  - [Transformers](#transformers)
  - [API, совместимый с OpenAI](#openai-compatible-api)
- [Развёртывание](#deployment)
  - [DFly2.1 для спекулятивного декодирования](#dfly21-for-speculative-decoding)
  - [Квантование](#quantization)
  - [Фреймворки для инференса](#inference-frameworks)
    - [vLLM](#vllm)
    - [SGLang](#sglang)
- [Дообучение](#finetuning)
- [Лицензия](#license)
- [Как с нами связаться](#contact-us)

## О модели

**Hy4.1 flash** — наша самая выгодная на сегодня модель Hy: всего 220B параметров (включая 64B параметров Engram) и лишь 12B активных параметров на токен. Она изначально принимает на вход текст и изображения, генерирует текст и поддерживает окно контекста до 1M токенов.

Языковая основа из 42 слоёв состоит из одного плотного слоя прямого распространения и 41 слоя MoE; потоку информации между слоями помогают тождественные гиперсвязи (identity Hyper-Connections, iHC). Визуальный энкодер (доработанный SigLIP2-So400m-Patch16-Res512) подключён к основе через MLP-проектор. Кроме основы, в модель встроена черновая модель (drafter) из 5 слоёв, [DFly2.1](#dfly21-for-speculative-decoding) (0,85B параметров). Она повторно использует кеш KV и разреженные индексы целевой модели и обеспечивает спекулятивное декодирование на длинном контексте с низкими постоянными затратами.

По сравнению с Hy4 в архитектуре Hy4.1 Flash три заметных изменения:

1. **Гибридное внимание.** Разреженное внимание (IndexPool) и внимание со скользящим окном (SWA) чередуются в соотношении 1:3.
2. **LatentMoE.** Маршрутизируемые эксперты работают в скрытом пространстве меньшей размерности. Каждый токен задействует 16 из 512 маршрутизируемых экспертов и ещё одного общего эксперта.
3. **Эмбеддинг N-грамм (Engram).** Основа дополнена обученными представлениями биграмм и триграмм, которые извлекаются многоголовым поиском по хешу.

| Свойство | Значение |
| --- | --- |
| **Обзор** |  |
| Архитектура | Смесь экспертов (MoE) |
| Всего параметров (без Engram, ViT и DFly2.1) | 155,5B |
| Параметры Engram | 63,5B |
| Параметры ViT | 0,43B |
| Параметры DFly2.1 | 0,85B |
| Активные параметры на токен | Текст 11,3B + изображения 0,43B |
| Длина контекста | 1M (1 048 576 токенов) |
| **Языковая основа** |  |
| Слои основы | 42 — 1 плотный слой и 41 слой MoE |
| Размер скрытого состояния | 3 072 |
| Размер словаря | 120 832 |
| Остаточные связи | iHC (тождественные гиперсвязи) с 4 остаточными потоками |
| **Внимание — гибридная схема** |  |
| Архитектура внимания | Разреженное внимание + внимание со скользящим окном (SWA) |
| Чередование слоёв основы | 2 × разреженное → 10 × (3 × SWA → разреженное) |
| Вид внимания | Многоголовое внимание в скрытом пространстве (MLA) |
| Мультимодальное позиционное кодирование | MRoPE с чередованием |
| **Внимание — слои** | **Разреженное / SWA** |
| Слои основы | 12 / 30 |
| Головы внимания | 32 / 64 |
| MLA q_lora_rank | 1 024 / 1 024 |
| MLA kv_lora_rank | 512 / 512 |
| Размерность головы QK (без RoPE + с RoPE) | 192 + 64 / 192 + 64 |
| Размерность головы V | 256 / 256 |
| Основание RoPE | 10 000 000 / 10 000 |
| Отбор контекста в разреженном внимании | До 2 048 токенов, отбор на уровне групп |
| Окно контекста SWA | Причинное окно в 512 токенов (511 предыдущих + текущий) |
| **Сети прямого распространения** |  |
| Промежуточный размер плотной FFN | 13 824 |
| Маршрутизируемых экспертов на слой MoE | 512 |
| Общих экспертов на слой MoE | 1 |
| Активных маршрутизируемых экспертов на токен | 16 |
| Размерность скрытого пространства MoE | 1 536 |
| Промежуточный размер эксперта | 1 536 |
| **Эмбеддинг N-грамм** |  |
| Порядки N-грамм | Биграммы и триграммы |
| Номера слоёв основы (счёт с 0) | 1, 11, 21, 31 |
| Хеш-голов на порядок N-грамм | 8 |
| Размер хеш-словаря на голову | 10,3M |
| Размерность эмбеддинга на порядок N-грамм | 768 (8 голов × 96 измерений) |
| Параметры таблицы эмбеддингов | 63,4B |
| **Визуальный энкодер** |  |
| Слои визуального энкодера | 27 |
| Размер скрытого состояния визуального энкодера | 1 152 |
| Промежуточный размер визуального энкодера | 4 304 |
| Головы внимания визуального энкодера | 16 |
| Размер визуального фрагмента (patch) | 16 × 16 |
| Размер визуального позиционного эмбеддинга | 128 × 128 |
| Слияние визуальных признаков | 2 x 2 |

## Возможности предобученной модели

Биты на байт (BPB) на внутренней проверке по коду и агентам, ниже — лучше:

<p align="center">
  <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/pretrained-model-bpb.png"><img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/pretrained-model-bpb.png" alt="Биты на байт на внутренней проверке по коду и агентам в зависимости от числа активных параметров; ниже — лучше" width="75%"/></a>
</p>

Результаты предобученной модели в тестах с несколькими примерами (few-shot):

| Категория | Тест | Число примеров | Hy4.1 flash Base | Hy4 Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
| --- | --- | :---: | ---: | ---: | ---: | ---: | ---: |
| **Знания** | MMLU† | 5 | 88,7 | **91,6** | 87,5 | 89,7 | 91,1 |
|  | MMLU-Pro† | 5 | 71,1 | **73,9** | 65,8 | 68,6 | 73,4 |
|  | MMLU-Redux† | 5 | 87,6 | **90,6** | 87,0 | 88,8 | 90,2 |
|  | SuperGPQA† | 5 | 57,8 | **62,7** | 52,3 | 52,5 | 54,8 |
|  | C-Eval† | 5 | 92,0 | **95,0** | 90,1 | 91,9 | 93,4 |
|  | CMMLU† | 5 | 91,6 | **93,1** | 89,6 | 89,8 | 90,7 |
|  | SimpleQA | 5 | 37,5 | **57,2** | 26,4 | 31,3 | 52,1 |
|  | Chinese-SimpleQA† | 5 | 74,6 | **83,9** | 69,6 | 71,9 | 76,6 |
|  | AGIEval (английский)† | 3 | 75,4 | **79,3** | 76,0 | 76,3 | 78,2 |
|  | AGIEval (китайский)† | 3 | 90,6 | **91,2** | 87,8 | 88,5 | 89,8 |
| **Рассуждения** | HellaSwag (подмножество из 3 000 заданий) | 10 | 85,2 | **87,1** | 85,7 | 85,1 | 86,8 |
|  | PIQA | 4 | 84,4 | **85,3** | 84,6 | 83,8 | 84,9 |
|  | ARC-Challenge | 0 | 95,0 | **97,3** | 96,0 | **97,3** | 97,0 |
|  | Social IQa | 0 | 80,1 | **82,7** | 80,5 | 72,5 | 73,1 |
|  | KOR-Bench | 3 | 54,7 | **57,6** | 54,6 | 53,4 | 55,4 |
|  | C³ | 0 | 77,3 | **82,4** | 75,9 | 74,1 | 78,3 |
| **Математика** | U-MATH | 5 | 69,8 | **71,6** | 60,9 | 57,4 | 64,8 |
|  | OCW Courses | 5 | 64,0 | 66,7 | 62,6 | 63,3 | **68,2** |
| **Код** | MBPP-plus | 3 | 73,7 | 74,0 | 77,4 | 76,8 | **79,1** |
| **Многоязычность** | Belebele (подмножество из 5 языков)† | 5 | 93,8 | 95,0 | 94,2 | 94,4 | **95,2** |
|  | INCLUDE† | 5 | 82,8 | **88,1** | 84,3 | 84,0 | 84,3 |
| **Мультимодальность** | MMMU-Pro (стандартный, 10 вариантов ответа) | 4 | 52,0 | **59,6** | — | — | — |
|  | SimpleVQA | 4 | 48,5 | **54,5** | — | — | — |
|  | CVBench | 4 | 83,4 | **86,7** | — | — | — |
|  | RealWorldQA | 4 | 71,1 | **72,3** | — | — | — |
|  | TextVQA | 4 | 73,4 | **78,2** | — | — | — |
|  | CountBenchQA | 4 | 86,6 | **90,6** | — | — | — |

† Для отмеченных текстовых тестов — точность с макроусреднением. Для остальных текстовых строк — точность, которую сообщает наша система оценки. Жирным выделен самый высокий из имеющихся результатов в строке; это не означает статистической значимости.

Мультимодальные результаты приведены только для Hy4.1 flash Base и Hy4 Base.

Для ARC-Challenge и HellaSwag взяты подмножества из 299 и 3 000 заданий соответственно. Для INCLUDE взято подмножество Lite из 5 000 примеров на 44 языках. Belebele охватывает немецкий, корейский, вьетнамский, испанский и русский (всего 4 475 примеров).

**Оговорка: в середине обучения наша базовая модель видела много синтетических данных с инструкциями, поэтому в проверках с несколькими примерами она иногда не соблюдает ожидаемый формат ответа, и это может искажать результаты.**

## Главные улучшения

Благодаря более масштабному постобучению Hy4.1 flash заметно прибавила в интеллектуальной работе, разработке интерфейсов и управлении компьютером. Мы также выпускаем обновление Hy4 (нашей флагманской модели): она меньше размышляет без нужды и экономнее расходует токены. Hy4.1 flash стоит столько же, сколько Hy4 flash, цена Hy4 не изменилась.

### Повседневная интеллектуальная работа

Мы включили обвязку WorkBuddy Harness в цикл обучения с подкреплением (RL) и расширили обучающие данные по обычным рабочим задачам. Благодаря этому Hy4.1 flash чаще доводит задачи до конца и лучше соотносит качество и стоимость инференса. По сравнению с Hy4 flash она заметно сильнее в правке слайдов, работе с документами и электронными таблицами.

<p align="center">
  <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/performance-cost-workindex-en.png"><img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/performance-cost-workindex-en.png" alt="" width="100%"/></a>
</p>

### Разработка интерфейсов

Hy4.1 flash намного лучше Hy4 flash превращает один промпт в работающий интерфейс и превосходит Hy4 в SVG, 2D-анимации, Code2Img и визуальном дизайне.

### Управление компьютером

Управление компьютером с Hy4.1 flash теперь доступно в WorkBuddy. На OSWorld 2.1 модель успешно выполняет 74,9% задач — на 6,8 пункта больше, чем Hy4 flash. Она хорошо подходит для повседневных дел: перемещения по сайтам, заполнения форм, наведения порядка в файлах. Согласованную работу в нескольких приложениях и специализированные профессиональные процессы ещё предстоит улучшать.

## Новости

* Мы выпускаем **Hy4.1 flash** и **Hy4.1 flash-INT4** как модели с открытыми весами на [Hugging Face](https://huggingface.co/tencent/Hy4.1-flash), [ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash) и [AtomGit](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash).

## Ссылки на модели

| Название модели | Описание | Hugging Face | ModelScope | AtomGit |
|:---|:---|:---:|:---:|:---:|
| Hy4.1 flash | Модель Instruct | [Модель](https://huggingface.co/tencent/Hy4.1-flash) | [Модель](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash) | [Модель](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash) |
| Hy4.1 flash-INT4 | Модель Instruct, квантованная в INT4 | [Модель](https://huggingface.co/tencent/Hy4.1-flash-INT4) | [Модель](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash-INT4) | [Модель](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash-INT4) |

Примеры диалога и рассуждений ниже относятся к Hy4.1 flash и Hy4.1 flash-INT4.

## Быстрый старт

Загрузите модель через [Transformers](#transformers) для локального инференса или разверните сервер и обращайтесь к нему через [API, совместимый с OpenAI](#openai-compatible-api).

> **Режим рассуждений (модели Instruct)**: `reasoning_effort` поддерживает `"high"` (по умолчанию, размышления включены) и `"no_think"` (прямые ответы). В обоих примерах ниже используется `"no_think"`.
>
> **Рекомендуемые параметры сэмплирования**: `temperature=0.9`, `top_p=1.0`.

### Transformers

> Поддержка Hy4.1 flash скоро войдёт в основную ветку `transformers`. До тех пор устанавливайте библиотеку из указанного ниже коммита.

```bash
pip install "transformers[torch,vision] @ git+https://github.com/huggingface/transformers.git@refs/pull/50903/head"
```

Следующий пример создаёт краткое описание изображения:

```python
from transformers import AutoModelForImageTextToText, AutoProcessor

model_id = "tencent/Hy4.1-flash"
processor = AutoProcessor.from_pretrained(model_id)
model = AutoModelForImageTextToText.from_pretrained(model_id, device_map="auto")

messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "image",
                "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg",
            },
            {"type": "text", "text": "Describe this image in one sentence."},
        ],
    }
]

inputs = processor.apply_chat_template(
    messages,
    add_generation_prompt=True,
    tokenize=True,
    return_dict=True,
    return_tensors="pt",
    reasoning_effort="no_think",
).to(model.device)

outputs = model.generate(**inputs, max_new_tokens=256)
print(processor.decode(outputs[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True))
```

### API, совместимый с OpenAI

Чтобы работать через API, запустите сервер по [инструкции развёртывания для vLLM](#vllm), а затем выполните такой пример клиента:

```python
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8000/v1", api_key="EMPTY")

response = client.chat.completions.create(
    model="hy4.1-flash",
    messages=[
        {"role": "user", "content": "Hello! Can you briefly introduce yourself?"},
    ],
    temperature=0.9,
    top_p=1.0,
    extra_body={"chat_template_kwargs": {"reasoning_effort": "no_think"}},
)
print(response.choices[0].message.content)
```

## Развёртывание

### DFly2.1 для спекулятивного декодирования

DFly2.1 — черновая модель Hy4.1 flash для спекулятивного декодирования. Она обучена с помощью [AngelSpec](https://github.com/Tencent/AngelSpec) и построена прямо на **Top-k Sparse KV** целевой модели: каждый слой черновой модели использует общий с соответствующим слоем разреженного внимания кеш KV (**KV Share**) и общий отбор сжатого индексатора, до 2 048 позиций (**Index Share**). Это даёт три преимущества:

- **Постоянные затраты**: каждый черновой токен обращается не более чем к ~2K ключей при любой длине контекста.
- **Никакой дополнительной памяти под KV**: отдельный кеш KV для черновой модели не нужен.
- **Готовность к раздельной обработке промпта и генерации (PD)**: черновая модель не участвует в обработке промпта (prefill); при передаче от prefill к decode добавляется лишь одно скрытое состояние последнего слоя.

<p align="center">
  <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/dfly2.png"><img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/dfly2.png" alt="Архитектура DFly2.1: каждый слой черновой модели повторно использует кеш KV и выбранные индексатором позиции слоя разреженного внимания Hy4.1 flash" width="75%"/></a>
</p>

### Квантование

Мы предлагаем [AngelSlim](https://github.com/tencent/AngelSlim) — более доступный, полный и эффективный набор инструментов для сжатия больших моделей. AngelSlim поддерживает широкий набор средств сжатия крупных мультимодальных моделей, в том числе распространённые алгоритмы квантования, квантование с малым числом бит и спекулятивное сэмплирование.

### Фреймворки для инференса

Для промышленной работы рекомендуем [vLLM](https://github.com/vllm-project/vllm) или [SGLang](https://docs.sglang.io/). Смотрите рецепты:
- [Рецепт vLLM для Hy4.1 flash](https://recipes.vllm.ai/tencent/Hy4.1-flash)
- [Руководство SGLang для Hy4.1 flash](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4.1-flash)

#### vLLM

Используйте официальный готовый образ `vllm/vllm-openai:hy41-flash`:

```bash
docker run --gpus all \
  -p 8000:8000 \
  --ipc=host \
  -v ~/.cache/huggingface:/root/.cache/huggingface \
  vllm/vllm-openai:hy41-flash tencent/Hy4.1-flash-INT4 \
    --tensor-parallel-size 8 \
    --enable-expert-parallel \
    --speculative-config '{"num_speculative_tokens":7,"method":"dfly"}' \
    --attention-backend FLASHMLA_SPARSE \
    --tool-call-parser hy_v4 \
    --reasoning-parser hy_v4 \
    --enable-auto-tool-choice \
    --port 8000 \
    --served-model-name hy4.1-flash
```

#### SGLang

Используйте официальный готовый образ `lmsysorg/sglang:hy4.1-flash` (для нескольких архитектур: x86 и Arm):

```bash
docker pull lmsysorg/sglang:hy4.1-flash

docker run --gpus all \
  -p 8000:8000 \
  --ipc=host \
  -v ~/.cache/huggingface:/root/.cache/huggingface \
  lmsysorg/sglang:hy4.1-flash \
  sglang serve \
    --trust-remote-code \
    --model-path tencent/Hy4.1-flash-INT4 \
    --tp 8 \
    --ep-size 2 \
    --speculative-algorithm DFLY \
    --speculative-dfly-block-size 8 \
    --reasoning-parser auto \
    --tool-call-parser auto \
    --host 0.0.0.0 \
    --port 8000
```

## Дообучение

У Hy4.1 flash есть полный процесс дообучения модели. Подробная документация: [руководство по дообучению](https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/finetune/README.md)

## Лицензия

Hy4.1 flash выпущена под лицензией **Tencent Hy License**. Подробности — в файле [LICENSE](https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/LICENSE).

## Как с нами связаться

Если у вас есть вопросы или предложения, пишите нашим командам исследований, разработки и продукта:

📧 **hunyuan_opensource@tencent.com**

---

<p align="center">
  <i>Hy4.1 flash разработана командой Tencent Hy.</i>
</p>
