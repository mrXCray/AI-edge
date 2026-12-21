---
kind: translation
source_id: qwen
source_card: _sources/qwen.md
title: "Qwen4-35B-A3B"
original_title: "Qwen4-35B-A3B"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/qwen/qwen.original.md
original_sha256: 12ffe6d66deda287a5c2525ae51d0c79630c25af00a82aa13611cee78d366160
sources:
  - https://huggingface.co/Qwen/Qwen4-35B-A3B
tags: [source, models, weights]
translator: claude
---

# Qwen4-35B-A3B

[Оригинал](qwen.original.md) · [Источник](../../../_sources/qwen.md)

> Примечание переводчика: YAML-шапка README (library_name, license: apache-2.0, pipeline_tag: image-text-to-text) не переводилась и опущена; блок цитирования BibTeX и код оставлены без изменений. Диаграмма результатов бенчмарков сохранена в [_media/qwen](../../../_media/README.md) и показана из архива, числа с неё переписаны в таблицу.

> [!Note]
> Этот репозиторий содержит веса модели и конфигурационные файлы пост-обученной модели в формате Hugging Face Transformers.
>
> Эти артефакты совместимы с Hugging Face Transformers, vLLM, SGLang, TokenSpeed и др.
>
> Обновление (2026/12/07): модуль многотокенного предсказания (Multi-Token Prediction, MTP) обновлён для ускорения генерации; основные веса модели не изменились, поэтому качество вывода не должно пострадать.

> [!Tip]
> Для тех, кому нужен управляемый масштабируемый инференс без обслуживания инфраструктуры, официальный API-сервис Qwen предоставляется через [Qwen Cloud](https://www.qwencloud.com).
>
> В частности, **Qwen4-35B-A3B** доступна под именем модели `qwen4-35b-a3b` и с дополнительными продуктовыми возможностями, например официальными встроенными инструментами. Подробнее см. [обзор Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b).


После выхода Qwen3.8-Flash-Next сообщество с огромной изобретательностью подхватило архитектуру Qwen4. Созданная для эффективного инференса, архитектура Qwen4 уже нашла применение в самых разных новых сценариях благодаря работам сообщества, особенно в локальном, самостоятельно развёртываемом использовании.

Тем временем мы прилагали усилия, чтобы раскрыть весь потенциал этой архитектуры следующего поколения, и результатом стала [Qwen4-Max](https://qwen.ai/blog?id=qwen4-max), флагман серии Qwen4: сверхразреженная модель для агентных приложений с длинным горизонтом, у которой оптимизирована экономическая эффективность по всем направлениям.

Опираясь на ту же архитектуру и методы обучения, скоро выйдет серия открытых моделей Qwen4, которая сделает новейшие достижения передового ИИ Qwen доступными всё более широкому сообществу.

## Основные особенности Qwen4

Qwen4 отличают следующие улучшения:

- **Эффективная архитектура модели**: построенная на гибриде линейного и разреженного внимания, архитектура Qwen4 демонстрирует выдающуюся эффективность на длинных последовательностях: инференс быстрее, а объём кэша резко сокращён, что позволяет нативное контекстное окно в 1 000 000 токенов. В сочетании с n-gram-эмбеддингами архитектура повышает качество модели без дополнительных вычислений и расхода памяти ускорителя.

- **Существенно усиленные агентные возможности на длинном горизонте**: реальная производительность труда охватывает практически все отрасли и профессии. В ходе разработки Qwen4 мы глубоко изучили рабочие процессы интеллектуального труда, последовательно расширяя границы знаний и возможностей модели, и добились значительного прогресса в сценариях, требующих устойчивого долгосрочного выполнения задач, с целью стать по-настоящему способным рабочим ассистентом. Qwen4 также лучше справляется с программированием визуальных и творческих результатов, таких как фронтенд-разработка, 3D-моделирование и разработка игр с профессиональным программным обеспечением и инструментами.

- **Повышенная токен-эффективность**: Qwen4 существенно снижает общую стоимость выполнения задач. Задачам требуется меньше раундов взаимодействия, а внутри каждого раунда рассуждение заметно лаконичнее на всех уровнях усилия, причём уровни теперь заметно лучше различаются между собой. В сочетании с архитектурными улучшениями эффективности инференса задачи выполняются быстрее и дешевле.

## Обзор модели

- Тип: каузальная языковая модель со зрительным энкодером
- Стадия обучения: предобучение и пост-обучение
- Языковая модель
    - Число параметров: 35B, из них 3B активных, плюс 20B n-gram-эмбеддингов и 2B MTP
    - Скрытая размерность: 2048
    - Эмбеддинг токенов: 248320 (с дополнением)
    - N-gram-эмбеддинг: 10 000 000 (биграммы/триграммы на слое 2)
    - Число слоёв: 40
    - Скрытая компоновка: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))
    - Gated DeltaNet:
        - Число голов линейного внимания: 32 для V и 16 для QK
        - Размерность головы: 128
    - Qwen Sparse Attention:
        - Число голов внимания: 16 для Q и 2 для KV
        - Размерность головы: 256
        - Размерность ротационного позиционного эмбеддинга: 64
        - Структура индексатора: MQA с 4 головами запросов и 1 общей головой ключей
        - Размерность головы индексатора: 128
        - Бюджет: 512 блоков или 2048 токенов
    - Mixture Of Experts
        - Число экспертов: 256
        - Число активируемых экспертов: 8 маршрутизируемых + 1 общий
        - Промежуточная размерность эксперта: 512
    - Gated Residual:
        - Число ветвей: 4
        - Ранг бутылочного горлышка: 256
    - Выход LM: 248320 (с дополнением)
    - MTP: 1 слой, обучен в несколько шагов
- Длина контекста: 1 048 576 токенов нативно.


## Результаты бенчмарков

![Результаты бенчмарков Qwen4-35B-A3B](../../../_media/qwen/qwen4-35b-a3b-score.png)

*Диаграмма из README: двенадцать бенчмарков, четыре модели. Изображение сохранено с сервера Qwen 21 декабря 2026 года. Числа над столбцами переписаны в таблицу ниже (прим. пер.).*

| Бенчмарк | Что проверяет | Qwen4-35B-A3B | Qwen3.8-Flash-Next | Qwen3.8-27B | Inkling2 Mini |
| --- | --- | ---: | ---: | ---: | ---: |
| DeepSWE v1.1 | разработка ПО | 61,8 | 58,7 | 42,2 | 48,2 |
| Terminal Bench 4.1 | агент в терминале | 21,2 | 24,2 | 5,6 | 5,6 |
| FrontierCode-AA 2.0 | разработка ПО | 16,1 | 27,1 | 14,9 | 15,1 |
| NL2Repo | разработка репозитория | 51,7 | 48,1 | 42,3 | 41,8 |
| Work360 | профессиональная работа | 42,9 | 43,7 | 37,1 | 30,4 |
| APEX Agents v1.1 | профессиональные агентные задачи | 59,0 | 61,0 | 47,5 | 50,9 |
| AA-Briefcase v1.1 (Elo) | профессиональная работа | 1486 | 1567 | 1391 | 1263 |
| AutomationBench-AA | автоматизация задач | 57,9 | 55,9 | 48,2 | 41,8 |
| HealthBench Professional | рассуждения в медицине | 47,4 | 34,8 | 29,8 | 45,7 |
| GPQA | рассуждения уровня аспирантуры | 86,9 | 91,7 | 89,2 | 86,9 |
| Chartography | понимание диаграмм | 27,8 | 24,6 | 27,8 | 22,1 |
| VideoIndex | понимание видео | 52,9 | 51,4 | 51,9 | 44,0 |

<p style="margin-top:12px;font-size:10px;line-height:1.4;opacity:0.7">
1. Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 и AutomationBench-AA: результаты приведены по данным <a href="https://artificialanalysis.ai/" target="_blank">Artificial Analysis</a>.<br>
2. APEX-Agents v1.1: результаты приведены по данным <a href="https://www.mercor.com/apex/apex-agents-leaderboard/" target="_blank">рейтинга Mercor</a>.<br>
3. Work360: наш внутренний бенчмарк для оценки возможностей моделей в промышленных и профессиональных рабочих процессах.<br>
4. ChartoGraphy: результаты наших моделей получены при min_pixels, равном 4096×32×32.
</p>


## Быстрый старт

Для простоты интеграции рекомендуем использовать Qwen4-35B-A3B через API.

### Развёртывание Qwen4-35B-A3B

> [!Important]
> Эффективность инференса и пропускная способность заметно различаются между фреймворками.
> Рекомендуем использовать последние версии фреймворков, чтобы обеспечить оптимальную производительность и совместимость.
> Для продуктивных нагрузок и сценариев с высокой пропускной способностью настоятельно рекомендуются специализированные движки обслуживания, такие как SGLang, vLLM и TokenSpeed.

Qwen4-35B-A3B можно развернуть с помощью популярных фреймворков инференса для промышленной эксплуатации, например:

- [SGLang](https://www.sglang.io/): [Qwen4-35B-A3B Cookbook](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B)
- [vLLM](https://vllm.ai/): [Qwen4-35B-A3B Recipe](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B)
- [TokenSpeed](https://lightseek.org/tokenspeed/): [Qwen4-35B-A3B Recipe](https://lightseek.org/tokenspeed/recipes/models#qwen4-35b-a3b)

Для локального развёртывания репозитории моделей в совместимых форматах можно найти в дереве моделей справа (прим. пер.: на странице Hugging Face).
Архитектура Qwen4 поддерживается универсальными движками инференса, такими как [llama.cpp](https://huggingface.co/blog/qwen4#llama.cpp), [ollama](https://ollama.com/library/qwen4), [unsloth](https://unsloth.ai/docs/models/qwen4), [mlx-vlm](https://huggingface.co/blog/qwen4#mlx) и [LiteRT-LM](https://huggingface.co/blog/litert-community/qwen4-in-litertlm), а также специализированными движками инференса для Qwen4.

#### Токенизатор Qwen4

Вместе с весами модели мы выпускаем референсную реализацию токенизатора/процессора Qwen4. Она поставляется с исходным BPE-словарём и предоставляет методы форматирования сообщений в последовательности токенов и разбора сообщений из сгенерированных последовательностей токенов. Реализация дополнительно зависит от `tiktoken`, а при создании экземпляра токенизатора требуется `trust_remote_code=True`. Рекомендуем использовать эту реализацию.

Для экосистем, опирающихся на chat-шаблоны Jinja, мы включили такой шаблон в каталог `tokenizer-compat/` (прим. пер.: относительная ссылка оригинала `./tokenizer-compat/`) исключительно для обратной совместимости. Обратите внимание: хотя он порождает тот же отформатированный текст, итоговые идентификаторы токенов могут отличаться, поскольку референсная реализация различает управляющие и обычные токены на уровне ID.

Подробности см. в `README-tokenizer.md` (прим. пер.: файл в том же репозитории на Hugging Face).


### Использование API

> [!Tip]
> Для генерации рекомендуем следующие наборы параметров сэмплирования:
> - Режим рассуждения: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`
> - Режим без рассуждения: `temperature=0.7`, `top_p=0.80`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`
>
> Учтите, что поддержка параметров сэмплирования зависит от фреймворка инференса.

#### Управление рассуждением

Qwen4 поддерживает управление поведением рассуждения через `reasoning_effort` и `preserve_thinking`. По умолчанию Qwen4 работает в режиме рассуждения с `reasoning_effort="high"` и включённым `preserve_thinking`.

Поддерживаются следующие уровни усилия рассуждения:
- `xhigh`: для сложных задач, где важнее всего качество
- `high`: для обычных задач (по умолчанию)
- `low`: для быстрых ответов с минимальным рассуждением
- `off`: полностью отключает рассуждение

Переключатель `enable_thinking` по-прежнему можно использовать, а `enable_thinking=False` эквивалентно `reasoning_effort="off"`. Также учтите, что модель может счесть задачу достаточно простой и ответить сразу, без рассуждения, даже при уровнях усилия, отличных от `off`.

> [!Tip]
> В многоходовых агентных задачах более низкое усилие рассуждения не всегда сокращает общее время выполнения задачи. Хотя ответы на каждом ходу могут быть быстрее, это может приводить к недостаточному анализу, большему числу сбоев и повторных попыток, что может увеличить общую задержку и расход токенов.


#### Chat Completions API

Chat Completions API доступен в большинстве фреймворков инференса, а также на [Qwen Cloud](https://www.qwencloud.com/). Вы можете вызывать API напрямую из приложения или подключить его к агентным инструментам, таким как Qoder CLI и Qwen Code.

Ниже показан пример прямого вызова API. Для подключения агентных приложений обратитесь к руководствам соответствующих инструментов.

---

Перед началом убедитесь, что библиотека установлена, а ключ API и базовый URL API настроены, например:
```shell
pip install -U openai

# Set the following accordingly
export OPENAI_BASE_URL="http://localhost:8000/v1"
export OPENAI_API_KEY="EMPTY"
```

```python
from openai import OpenAI
# Configured by environment variables
client = OpenAI()

# Text-only Input
messages = [
    {"role": "user", "content": "Write a Python function to merge two sorted linked lists."},
]
# Image Input
# messages = [
#     {
#         "role": "user",
#         "content": [
#             {
#                 "type": "image_url",
#                 "image_url": {
#                     "url": "https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.5/demo/CI_Demo/mathv-1327.jpg"
#                 }
#             },
#             {
#                 "type": "text",
#                 "text": "The centres of the four illustrated circles are in the corners of the square. The two big circles touch each other and also the two little circles. With which factor do you have to multiply the radii of the little circles to obtain the radius of the big circles?\nChoices:\n(A) $\\frac{2}{9}$\n(B) $\\sqrt{5}$\n(C) $0.8 \\cdot \\pi$\n(D) 2.5\n(E) $1+\\sqrt{2}$"
#             }
#         ]
#     }
# ]

# Video Input
# messages = [
#     {
#         "role": "user",
#         "content": [
#             {
#                 "type": "video_url",
#                 "video_url": {
#                     "url": "https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.5/demo/video/N1cdUjctpG8.mp4"
#                 }
#             },
#             {
#                 "type": "text",
#                 "text": "How many porcelain jars were discovered in the niches located in the primary chamber of the tomb?"
#             }
#         ]
#     }
# ]

completion = client.chat.completions.create(
    model="Qwen/Qwen4-35B-A3B",
    messages=messages,
    extra_body={
        "chat_template_kwargs": {
            "preserve_thinking": True,  # on by default
            "reasoning_effort": "high",  # optional; supported levels: "xhigh", "high", "low", "off" (default: high)
        },
    },
    stream=True,
    stream_options={"include_usage": True},
)

reasoning_content = ""
answer_content = ""
is_answering = False
print("\n" + "=" * 20 + "Reasoning" + "=" * 20 + "\n")

for chunk in completion:
    if not chunk.choices:
        print("\nUsage:")
        print(chunk.usage)
        continue

    delta = chunk.choices[0].delta

    if hasattr(delta, "reasoning_content") and delta.reasoning_content is not None:
        if not is_answering:
            print(delta.reasoning_content, end="", flush=True)
        reasoning_content += delta.reasoning_content
    elif hasattr(delta, "reasoning") and delta.reasoning is not None:
        if not is_answering:
            print(delta.reasoning, end="", flush=True)
        reasoning_content += delta.reasoning

    if hasattr(delta, "content") and delta.content:
        if not is_answering:
            print("\n" + "=" * 20 + "Answer" + "=" * 20 + "\n")
            is_answering = True
        print(delta.content, end="", flush=True)
        answer_content += delta.content

messages.append({
    "role": "assistant",
    "content": answer_content,
    "reasoning_content": reasoning_content,
})
```


## Рекомендации по использованию

Для достижения оптимальной производительности рекомендуем следующие настройки:

1. **Параметры сэмплирования**: предлагаем использовать следующие наборы параметров:

    - Режим рассуждения: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`
    - Режим без рассуждения: `temperature=0.7`, `top_p=0.80`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`

    В поддерживающих фреймворках можно подбирать параметр `presence_penalty` в диапазоне от 0 до 2, чтобы уменьшить бесконечные повторы. Однако более высокое значение иногда может приводить к смешению языков и небольшому снижению качества модели.

2. **Достаточная длина вывода**: чтобы оптимизировать результаты на агентных задачах, рекомендуем выделять достаточную длину вывода, позволяющую модели генерировать подробные и исчерпывающие ответы. Для фреймворков, поддерживающих раздельные лимиты токенов на внутреннее рассуждение и итоговый вывод, предлагаем следующую конфигурацию в пределах контекста в 1M:

    - Содержимое рассуждения: максимальная длина вывода 262 144 токена.
    - Итоговый ответ: максимальная длина вывода 131 072 токена.

    Эти настройки обеспечивают необходимый запас для сложных рассуждений и при этом оставляют достаточно места для качественных итоговых результатов.

3. **Понимание длинного видео**: чтобы оптимизировать эффективность инференса для текста и изображений, параметр `size` в выпущенном `video_preprocessor_config.json` задан консервативно. Рекомендуется установить параметр `longest_edge` в файле video_preprocessor_config равным 469 762 048 (что соответствует 224k видеотокенам), чтобы включить сэмплирование с более высокой частотой кадров для часовых видео и тем самым добиться лучшей производительности. Например:
    ```json
    {"longest_edge": 469762048, "shortest_edge": 4096}
    ```

    Либо можно переопределить значения по умолчанию через параметры запуска движка. Подробности реализации см.: [vLLM](https://github.com/vllm-project/vllm/pull/34330) / [SGLang](https://github.com/sgl-project/sglang/pull/18467).

4. **Сэмплирование кадров видео**: когда vLLM запущен с `--media-io-kwargs '{"video": {"num_frames": -1}}'`, сэмплирование кадров видео можно настроить через `extra_body` (например, задав `fps`). Эта возможность в настоящее время поддерживается только в vLLM. По умолчанию `fps=2` и `do_sample_frames=True`.
    ```python
    # With `do_sample_frames=True`, you can customize the `fps` value to set your desired video sampling rate.
    chat_response = client.chat.completions.create(
        model="Qwen/Qwen4-35B-A3B",
        messages=messages,
        extra_body={
            "mm_processor_kwargs": {"fps": 2, "do_sample_frames": True},
        }, 
    )
    ```

# Цитирование

Если наша работа оказалась вам полезной, можете сослаться на неё.

```bibtex
@techreport{qwen2026design,
    title       = {On the Design of {Qwen3.8-Next} Architecture: Evaluation, Efficiency, and Training Stability},
    author      = {{Qwen Team}},
    institution = {Alibaba Group},
    month       = {August},
    year        = {2026}
}

@misc{qwen4-35ba3b,
    title  = {{Qwen4-35B-A3B}},
    author = {{Qwen Team}},
    month  = {December},
    year   = {2026},
    url    = {https://huggingface.co/Qwen/Qwen4-35B-A3B}
}
```
