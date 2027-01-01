---
kind: translation
source_id: hy41-int4-zh
source_card: _sources/hy41-int4-zh.md
title: "Hy4.1 flash INT4. Описание модели на китайском языке"
original_title: "Hy4.1 flash INT4 · 模型介绍"
date: '2026-12-24'
added: '2027-01-01'
languages: [zh, ru]
translation_scope: full
original_path: _documents/originals/hy41-int4-zh/hy41-int4-zh.original.md
original_sha256: 2a59fec92f083d690b4f92bd8006a1de824a5d8ecd1489e08dd5449a63c712f7
sources:
  - https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/README_CN.md
tags: [source, models, weights]
translator: claude
---

# Hy4.1 flash INT4. Описание модели на китайском языке

[Оригинал](hy41-int4-zh.original.md) · [Источник](../../../_sources/hy41-int4-zh.md)

> Примечание переводчика: переведено целиком с китайского. Команды и код оставлены без изменений.

<p align="left">
    <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/README_CN.md">Китайский</a>&nbsp;｜&nbsp;английский
</p>
<br>

<p align="center">
  <img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/logo-zh.png" alt="Tencent Hunyuan" width="400"/>
</p>

<div align="center" style="line-height: 1;">

[![Лицензия](https://img.shields.io/badge/License-Tencent%20Hy%20License-blue)](#许可证)
&nbsp;&nbsp;
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Tencent%20Hy-ffc107?color=ffc107&logoColor=white)](https://huggingface.co/tencent/Hy4.1-flash)
&nbsp;&nbsp;
[![ModelScope](https://img.shields.io/badge/ModelScope-Tencent%20Hy-624aff)](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
&nbsp;&nbsp;
[![AtomGit](https://img.shields.io/badge/AtomGit-Tencent%20Hy-red?logoColor=white)](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)

</div>

<p align="center">
  <a href="https://hy.tencent.com/research/hy4-flash?langVersion=zh"><b>Официальный сайт</b></a>&nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://github.com/Tencent-Hunyuan/Hy4.1-flash"><b>GitHub</b></a>&nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF"><b>GGUF</b></a>
</p>

---

## Содержание

- [О модели](#模型介绍)
- [Возможности предобученной модели](#预训练模型能力)
- [Особенности модели](#模型特点)
  - [Лучше в повседневной работе](#日常工作场景体验提升)
  - [Сильнее в создании интерфейсов](#前端生成能力增强)
  - [Автоматическое управление компьютером (Computer Use)](#自动电脑操作computer-use)
- [Новости](#新闻)
- [Ссылки на модели](#模型链接)
- [Быстрый старт](#快速开始)
  - [Transformers](#transformers)
  - [API, совместимый с OpenAI](#openai-兼容-api)
- [Инференс и развёртывание](#推理和部署)
  - [Спекулятивное декодирование с DFly2.1](#dfly21-投机解码)
  - [Инструменты квантования](#量化工具)
  - [Фреймворки для инференса](#推理框架)
    - [vLLM](#vllm)
    - [SGLang](#sglang)
- [Дообучение модели](#模型微调)
- [Лицензия](#许可证)
- [Как с нами связаться](#联系我们)

## О модели

**Hy4.1 flash** — мультимодальная модель с лучшим на сегодня соотношением цены и качества в серии Hunyuan. Она изначально принимает на вход текст и изображения, генерирует текст и работает с контекстом до 1M токенов. Всего в модели примерно 220 млрд параметров, из них примерно 64 млрд приходится на Engram. На обработку каждого токена активируется лишь примерно 12 млрд параметров.

Основа языковой модели состоит из 1 плотного слоя прямого распространения и 41 слоя смеси экспертов (MoE), всего 42 слоя. Остаточную информацию слои передают через тождественные гиперсвязи (identity Hyper-Connections, iHC). Визуальный энкодер получен обучением из SigLIP2-So400m-Patch16-Res512; извлечённые признаки изображения проходят через MLP-проекцию и поступают в основу языковой модели. Кроме основы, в модель встроена черновая модель из 5 слоёв, [DFly2.1](#dfly21-投机解码) (примерно 0,85 млрд параметров). Она напрямую повторно использует кеш KV и разреженный индекс основной модели и поддерживает спекулятивное декодирование на длинном контексте с низкими постоянными затратами.

По сравнению с Hy4 в архитектуре Hy4.1 flash три главных изменения.

1. **Гибридное внимание (Hybrid attention)**: внимание со скользящим окном (SWA) улавливает связи между соседними токенами, а разреженное внимание IndexPool отбирает нужные фрагменты из более длинного контекста. Разреженное внимание и SWA чередуются в соотношении 1:3.
2. **LatentMoE** проецирует представление токена из 3072 измерений в 1536, чтобы маршрутизируемые эксперты вели вычисления в пространстве меньшей размерности. Каждый слой MoE выбирает для текущего токена 16 из 512 маршрутизируемых экспертов; кроме них, в обработке каждого токена участвует 1 общий эксперт.
3. **Engram (N-gram embedding)** добавляет модели память, к которой она по мере надобности обращается как к таблице. По сочетанию последних двух или трёх токенов модель через многоголовое хеширование извлекает представления фрагментов, выученные при обучении, и вливает их в скрытое состояние текущего токена.

| Характеристика | Значение |
| --- | --- |
| **Обзор модели** |  |
| Архитектура | Смесь экспертов (MoE) |
| Всего параметров (без Engram, ViT и DFly2.1) | 155,5B |
| Параметры Engram | 63,5B |
| Параметры ViT | 0,43B |
| Параметры DFly2.1 | 0,85B |
| Активные параметры на токен | Текст 11,3B + изображения 0,43B |
| Длина контекста | 1M (1 048 576 токенов) |
| **Основа языковой модели** |  |
| Слои основы | 42 — 1 плотный слой и 41 слой MoE |
| Размер скрытого состояния | 3 072 |
| Размер словаря | 120 832 |
| Остаточные связи | iHC (тождественные гиперсвязи) с 4 остаточными потоками |
| **Схема гибридного внимания** |  |
| Архитектура внимания | Разреженное внимание + внимание со скользящим окном (SWA) |
| Чередование слоёв основы | 2 × разреженное → 10 × (3 × SWA → разреженное) |
| Вид внимания | Многоголовое внимание в скрытом пространстве (MLA) |
| Мультимодальное позиционное кодирование | MRoPE с чередованием |
| **Настройка слоёв внимания** | **Разреженное внимание / внимание со скользящим окном** |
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
| **Эмбеддинг N-грамм (Engram)** |  |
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

BPB (bits-per-byte, биты на байт) на внутреннем проверочном наборе по коду и агентам, ниже — лучше:

<p align="center">
  <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/pretrained-model-bpb.png"><img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/pretrained-model-bpb.png" alt="BPB на внутреннем проверочном наборе по коду и агентам в сравнении с числом активных параметров; чем ниже BPB, тем лучше" width="75%"/></a>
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

† Для отмеченных текстовых тестов взята точность с макроусреднением, для остальных текстовых — точность, которую сообщает эта система оценки. Лучший результат в каждой строке выделен жирным; выделение не означает, что различие статистически значимо.

Мультимодальные результаты приведены только для Hy4.1 flash Base и Hy4 Base.

В ARC-Challenge и HellaSwag взяты подмножества из 299 и 3 000 заданий соответственно. В INCLUDE взято подмножество Lite: 44 языка, 5 000 примеров. Belebele охватывает немецкий, корейский, вьетнамский, испанский и русский, всего 4 475 примеров.

**Оговорка: в середине обучения наша базовая модель получала много синтетических данных с инструкциями, поэтому в проверках с несколькими примерами она иногда не соблюдает ожидаемый формат ответа, и это может искажать результаты.**

## Особенности модели

В Hy4.1 flash мы ещё увеличили масштаб постобучения и добились заметного прогресса в повседневной работе, создании интерфейсов и управлении компьютером. Одновременно мы без отдельного объявления обновили Hy4: смягчили проблему излишних размышлений и повысили эффективность расхода токенов. Цена Hy4.1 flash осталась такой же, как у Hy4 flash, цена Hy4 не изменилась.

### Лучше в повседневной работе

Для Hy4.1 flash мы ввели WorkBuddy Harness в обучение с подкреплением и продолжаем расширять обучающие данные, которые охватывают типичные повседневные рабочие ситуации. Модель стала ещё лучше справляться с задачами, а качество и эффективность инференса теперь лучше уравновешены. По сравнению с Hy4 flash модель Hy4.1 flash заметно прибавила в правке презентаций PPT, обработке документов Word, работе с таблицами и других задачах.

<p align="center">
  <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/performance-cost-workindex-zh.png"><img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/performance-cost-workindex-zh.png" alt="" width="100%"/></a>
</p>

### Сильнее в создании интерфейсов

Hy4.1 flash намного лучше программирует интерфейсы «по желанию» — когда достаточно просто описать, чего хочется, — и значительно превосходит в этом Hy4 flash. В SVG, 2D-анимации, Code2Img, визуальном дизайне и других задачах она обходит Hy4.

### Автоматическое управление компьютером (Computer Use)

Автоматическое управление компьютером с Hy4.1 flash официально запущено в WorkBuddy. На OSWorld 2.1 доля успешно выполненных задач достигла 74,9% — на 6,8 процентного пункта больше, чем у Hy4 flash. Hy4.1 flash хорошо справляется с повседневными делами: работой на веб-страницах, заполнением форм, наведением порядка в файлах. В согласованной работе между приложениями и в тонких профессиональных задачах ей ещё есть куда расти.

## Новости

* Мы открыли веса **Hy4.1 flash** и **Hy4.1 flash-INT4** на [Hugging Face](https://huggingface.co/tencent/Hy4.1-flash), [ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash) и [AtomGit](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash).

## Ссылки на модели

| Название модели | Описание | Hugging Face | ModelScope | AtomGit |
|:---|:---|:---:|:---:|:---:|
| Hy4.1 flash | Модель Instruct | [Модель](https://huggingface.co/tencent/Hy4.1-flash) | [Модель](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash) | [Модель](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash) |
| Hy4.1 flash-INT4 | Модель Instruct, квантованная в INT4 | [Модель](https://huggingface.co/tencent/Hy4.1-flash-INT4) | [Модель](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash-INT4) | [Модель](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash-INT4) |

Примеры диалога и режима рассуждений ниже подходят для Hy4.1 flash и Hy4.1 flash-INT4.

## Быстрый старт

Можно загрузить модель напрямую через [Transformers](#transformers) для локального инференса или развернуть сервис и обращаться к нему через [API, совместимый с OpenAI](#openai-兼容-api).

> **Режим рассуждений (модели Instruct)**: `reasoning_effort` поддерживает `"high"` (по умолчанию, размышления включены) и `"no_think"` (прямой ответ). В обоих примерах ниже используется `"no_think"`.
>
> **Рекомендуемые параметры сэмплирования**: `temperature=0.9`, `top_p=1.0`.

### Transformers

> Поддержка Hy4.1 flash вот-вот войдёт в основную ветку `transformers`; до этого устанавливайте библиотеку из указанного ниже коммита.

```bash
pip install "transformers[torch,vision] @ git+https://github.com/huggingface/transformers.git@refs/pull/50903/head"
```

Ниже — пример с описанием изображения:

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

Если вы выбрали работу через API, сначала запустите сервис по [инструкции развёртывания для vLLM](#vllm), а затем выполните следующий пример клиента:

```python
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8000/v1", api_key="EMPTY")

response = client.chat.completions.create(
    model="hy4.1-flash",
    messages=[
        {"role": "user", "content": "你好！请简单介绍一下你自己。"},
    ],
    temperature=0.9,
    top_p=1.0,
    extra_body={"chat_template_kwargs": {"reasoning_effort": "no_think"}},
)
print(response.choices[0].message.content)
```

## Инференс и развёртывание

### Спекулятивное декодирование с DFly2.1

DFly2.1 — черновая модель Hy4.1 flash для спекулятивного декодирования, обученная на фреймворке [AngelSpec](https://github.com/Tencent/AngelSpec). Она напрямую повторно использует **Top-k Sparse KV** основной модели: каждый слой draft использует общий с соответствующим слоем разреженного внимания основной модели кеш KV (**KV Share**) и общие позиции, выбранные сжатым индексатором, — не больше 2 048 (**Index Share**). Это даёт три преимущества:

- **Постоянные вычислительные затраты**: каждый черновой токен обращается не более чем к примерно 2K ключей, сложность внимания не зависит от длины контекста.
- **Никакой дополнительной видеопамяти под KV**: не нужно держать отдельный кеш KV для черновой модели.
- **Подходит для раздельной обработки PD**: черновая модель не участвует в обработке промпта (prefill), при передаче P→D дополнительно пересылается только одно скрытое состояние последнего слоя.

<p align="center">
  <a href="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/dfly2.png"><img src="https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/511b3709fccd1889fbc2f5abb8b957fbdbaf1872/assets/dfly2.png" alt="Схема DFly2.1: каждый слой draft повторно использует кеш KV соответствующего слоя разреженного внимания Hy4.1 flash и позиции, выбранные сжатым индексатором" width="75%"/></a>
</p>

### Инструменты квантования

Мы предлагаем [AngelSlim](https://github.com/tencent/AngelSlim) — простой в использовании, полный и эффективный набор инструментов для сжатия больших моделей. В нём есть распространённые алгоритмы квантования, квантование с малым числом бит, спекулятивное сэмплирование и другие возможности.

### Фреймворки для инференса

Для промышленной работы советуем [vLLM](https://github.com/vllm-project/vllm) или [SGLang](https://docs.sglang.io/). Смотрите варианты развёртывания:
- [Рецепт vLLM для Hy4.1 flash](https://recipes.vllm.ai/tencent/Hy4.1-flash)
- [Руководство SGLang для Hy4.1 flash](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4.1-flash)

#### vLLM

Развёртывание с официальным образом сообщества `vllm/vllm-openai:hy41-flash`:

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

Развёртывание с официальным образом сообщества `lmsysorg/sglang:hy4.1-flash` (поддерживает x86 и Arm).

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

## Дообучение модели

Hy4.1 flash предлагает полный процесс дообучения модели. Подробная документация: [руководство по дообучению модели](https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/finetune/README_CN.md)

## Лицензия

Hy4.1 flash выпущена под лицензией **Tencent Hy License**. Подробности — в файле [LICENSE](https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/LICENSE).

## Как с нами связаться

Если у вас есть вопросы или предложения, будем рады письмам нашим командам разработки и продукта:

📧 **hunyuan_opensource@tencent.com**

---

<p align="center">
  <i>Hy4.1 flash разработана командой Tencent Hunyuan.</i>
</p>
