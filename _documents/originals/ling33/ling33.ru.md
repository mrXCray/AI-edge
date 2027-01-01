---
kind: translation
source_id: ling33
source_card: _sources/ling33.md
title: "Карточка модели Ling-3.3-flash"
original_title: "Ling-3.3-flash"
date: '2026-12-24'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/ling33/ling33.original.md
original_sha256: 2def9594a4000a5a37bc7cc71c5050f44cc2f9880ea447ff7e5773dbf66ba52b
sources:
  - https://huggingface.co/inclusionAI/Ling-3.3-flash
tags: [source]
translator: claude
---

# Карточка модели Ling-3.3-flash

[Оригинал](ling33.original.md) · [Источник](../../../_sources/ling33.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «Ling-3.3-flash». Под рисунками даны напечатанные на них значения или короткое описание. Команды и код оставлены без изменений.

Карточка модели от inclusionAI (Ant Group), Hugging Face. Лицензия в шапке карточки: mit.

![Иллюстрация](../../../_media/ling33/fig01.webp)

## Введение

Представляем **Ling-3.3-flash**, изначально мультимодальную модель на основе смеси экспертов (MoE): всего **560 млрд** параметров, из них **25 млрд** активных на каждый токен. Она принимает текст, изображения и видео, а её контекстное окно составляет **1 млн токенов**. При том же числе параметров, что и у [**Ling-3.2-flash**](https://huggingface.co/inclusionAI/Ling-3.2-flash), **Ling-3.3-flash** набирает **41** в **Artificial Analysis Intelligence Index v5.1.1** — на **11 пунктов** больше прежних 30.

![Сравнение Ling-3.3-flash по Intelligence Index](../../../_media/ling33/fig02.webp)

*Artificial Analysis Intelligence Index v5.1.1 объединяет 9 оценок: AA-Briefcase v1.1, AutomationBench-AA v1.5, Terminal-Bench 4.1, FrontierCode-AA 2.0, AA-Omniscience v1.1, GDP.pdf v1.1, HLE-Diamond, FrontierPhysics и Terminal-Bench-Science 0.1. Стрелка на графике ведёт от Ling 3.2 Flash к Ling 3.3 Flash.*

| Модель | Индекс |
| --- | --- |
| Claude Opus 5.6 (max) | 65 |
| Claude Fable 5.2 (max) | 62 |
| GPT-6.3 Astra (max) | 61 |
| Gemini 4 Neon (xhigh) | 59 |
| Claude Sonnet 5.6 (max) | 59 |
| Gemini 4 Carbon (high) | 55 |
| Gemini Helium (xhigh) | 55 |
| GPT-6.2 Sol (max) | 54 |
| GPT-6.1 Terra (max) | 47 |
| Muse Wonder Full (max), нет общедоступного API | 46 |
| MiniMax-M4 (max) | 43 |
| Kimi K3.1 Pro (max) | 43 |
| **Ling 3.3 Flash** | **41** |
| Muse Wonder (max) | 40 |
| DeepSeek V4.1 Flash 1214 (max) | 40 |
| Qwen4 Max | 39 |
| Muse Ember 1.1 (max) | 37 |
| GLM-5.4 (max) | 37 |
| Mistral 5 Flash (max) | 37 |
| Amazon Ergo | 35 |
| Grok 4.7 (xhigh) | 34 |
| Claude Haiku 5.5 (max) | 34 |
| Tencent Hy4 | 32 |
| Muse Glimmer 1.5 (xhigh) | 31 |
| Ling 3.2 Flash | 30 |
| Inkling 2 Small | 28 |
| GPT-6 Luna (max) | 24 |
| Qwen4 35B A3B (xhigh) | 24 |
| Solar Mini 4.5 | 23 |
| Beam 1.0 | 15 |
| Nemotron 3.5 Super VL | 13 |

*Примечание архива: значения переписаны с рисунка.*

Ling-3.3-flash сильнее в научных рассуждениях и решении сложных задач: результат в **Terminal-Bench-Science 0.1** вырос с 19,1% до **39,0%**, а в **HLE Diamond** — с 18,5 до **37,1**. Заметно улучшилась и способность автоматизировать сложные многошаговые рабочие процессы: в **AutomationBench-AA** результат поднялся с 64,4 до **78,7**.

Ling-3.3-flash значительно продвинулась и в понимании профессиональных документов, и в достоверности фактов. В **GDP.pdf** она выполняет все требования в **38,0%** задач против 24,8% у Ling-3.2-flash. В **AA-Omniscience** доля галлюцинаций снизилась на **40%**, с 34,7% до **20,8%**, а точность выросла с 31,8% до **34,0%**.

![Результаты Ling-3.3-flash в тестах](../../../_media/ling33/fig03.webp)

| Тест | Ling-3.3-flash | MiniMax-M4 (max) | Kimi K3.1 Pro (max) | Qwen4-Max (xhigh) | DeepSeek-V4.1-Flash-1214 (max) | GLM-5.4 (max) | GPT 6.2 Sol (max) | Claude Opus 5.5 (max) | Gemini 4 Neon (xhigh) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Язык: программирование** |  |  |  |  |  |  |  |  |  |
| Terminal-Bench 4.1 | 61,1 | 58,6 | 69,2 | 49,5 | 55,6 | 46,5 | 60,1 | 59,1 | 65,2 |
| SWE-Atlas QnA | 65,6 | 62,9 | 56,7 | 61,3 | 63,4 | 56,5 | 46,2 | 65,9 | 67,7 |
| DeepSWE v1.1 | 74,3 | 74,0 | 75,5 | 75,7 | 80,5 | 63,7 | — | 74,2 | — |
| FrontierCode-AA 2.0 | 23,9 | 32,9 | 25,5 | 26,5 | 28,4 | 28,2 | 44,4 | 46,9 | 44,4 |
| NL2Repo | 56,2 | 71,5 | 60,2 | 65,8 | 62,5 | 59,1 | — | — | — |
| ProgramBench | 43,3 | 40,0 | — | — | 52,0 | — | 66,0 | 65,0 | 42,5 |
| SWE-Marathon v1.2 | 36,7 | 44,0 | 39,2 | 33,3 | 46,7 | 40,0 | 69,2 | 72,5 | 58,3 |
| CWE-Bench | 63,0 | 59,7 | 60,8 | 56,3 | 68,9 | 56,3 | 61,7 | 58,3 | — |
| DeepsecBench | 35,4 | 32,0 | 36,7 | 23,9 | 32,2 | 29,9 | 51,6 | 26,9 | — |
| FrontierSWE v2 | 33,2 | 38,8 | 34,4 | 26,5 | 39,7 | 29,6 | 48,8 | 62,3 | 62,4 |
| CyberGym-E2E | 82,4 | — | 94,7 | — | 79,2 | 77,1 | — | — | — |
| **Язык: агентные задачи** |  |  |  |  |  |  |  |  |  |
| AutomationBench-AA v1.5 | 78,7 | 71,4 | 73,2 | 73,6 | 75,8 | 57,6 | 68,9 | 64,7 | 89,3 |
| SkillsBench | 78,2 | 85,1 | 80,1 | 81,6 | 83,1 | 79,7 | — | — | — |
| Toolathlon | 77,2 | 79,0 | 78,4 | 81,2 | 80,6 | 69,8 | — | 77,8 | — |
| DocOps | 61,3 | 60,6 | 55,4 | 63,7 | 60,3 | 61,8 | — | — | — |
| BrowseComp | 93,0 | 93,7 | 92,1 | 93,3 | 93,3 | 91,7 | 83,0 | 90,8 | — |
| Draco | 86,0 | 80,7 | 78,6 | 82,3 | 81,0 | 80,7 | — | 87,4 | — |
| OfficeQAPro v2 | 68,2 | 61,5 | 69,3 | 65,2 | 69,6 | 65,9 | 62,2 | 62,2 | — |
| EvolvingResearch-QUP | 83,5 | 79,7 | 81,7 | 79,5 | 80,4 | 74,1 | — | — | — |
| APEX-Agents v1.1 | 63,3 | 67,5 | 65,5 | 67,4 | 74,0 | 62,0 | 66,6 | 73,5 | 82,9 |
| Harvey LAB-AA v1.1 | 18,1 | 12,1 | 23,7 | 15,0 | 15,8 | 10,0 | 11,1 | 8,9 | 18,6 |
| **Язык: естественные и точные науки (STEM)** |  |  |  |  |  |  |  |  |  |
| Terminal-Bench-Science 0.1 | 39,0 | 46,2 | 34,3 | 23,3 | 41,4 | 24,8 | 67,6 | 59,1 | 71,9 |
| AA-Omniscience v1.1 (точность) | 34,0 | 41,0 | 48,9 | 43,7 | 38,8 | 26,0 | 61,6 | 65,5 | 60,5 |
| AA-Omniscience v1.1 (доля галлюцинаций) | 20,8 | 41,6 | 37,3 | 28,4 | 64,2 | 11,9 | 55,4 | 50,3 | 14,4 |
| **Зрение и язык: мультимодальное восприятие и рассуждения** |  |  |  |  |  |  |  |  |  |
| MMMU-Pro | 81,6 | 81,5 | 83,9 | 83,4 | 82,3 | 79,4 | 87,6 | 87,7 | — |
| BabyVision (w/CI) | 92,0 | 90,7 | 95,4 | 90,7 | 95,4 | 85,1 | — | 97,7 | — |
| ZeroBench (w/CI) | 58,0 | 49,0 | 63,0 | 50,0 | 54,0 | 39,0 | 63,0 | 65,0 | — |
| HLE-Diamond | 37,1 | 43,7 | 37,3 | 44,9 | 33,1 | 36,9 | 64,0 | 67,9 | 71,3 |
| MedXpertQA-MM | 80,3 | 66,2 | 77,6 | 80,3 | 74,3 | 67,4 | — | 86,0 | — |
| **Зрение и язык: работа с документами** |  |  |  |  |  |  |  |  |  |
| Chartography_with_tools | 76,0 | 77,4 | 90,2 | 75,3 | 83,6 | 74,3 | 87,7 | 89,6 | — |
| GDP.pdf (AA v1.1) | 38,0 | 35,6 | 50,6 | 35,0 | 38,8 | 42,8 | 44,8 | 39,4 | 41,0 |
| JobBench | 65,6 | 68,9 | 61,2 | 68,5 | 70,8 | 70,3 | — | 75,4 | — |
| **Зрение и язык: агентный мультимодальный интеллект** |  |  |  |  |  |  |  |  |  |
| GDPval-AA v2.1 | 1 708,0 | 1 746,5 | 1 856,9 | 1 815,1 | 1 764,3 | 1 709,3 | 1 551,8 | 1 866,3 | — |
| AA-Briefcase v1.1 | 1 633,0 | 1 623,2 | 1 662,5 | 1 676,2 | 1 632,1 | 1 652,4 | 1 606,6 | 1 787,4 | 1 690,7 |
| BlenderWorld | 67,3 | — | 75,5 | 63,5 | 77,1 | 69,7 | — | — | — |

*Примечание архива: значения переписаны с рисунка.*

> **FrontierCode-AA 2.0**: оценку провела AA.
>
> **ProgramBench**: оценка по ProgramBench v1.2.5 на всех 200 задачах (учитываются только тестовые случаи, которые проходит официальный эталонный исполняемый файл). Приводим показатель «почти решено» (Almost Solved; pass@1: 1, если пройдено ≥95% тестов, иначе 0), полученный с Claude Code.
>
> **SWE-Marathon v1.2**: оценка по SWE Marathon v1.2 по официальному протоколу. Приводим двоичный показатель решённых задач (1, если пройдено = 100% тестов, иначе 0), полученный с Claude Code
>
> **FrontierSWE v2**: оценка по FrontierSWE v2 по официальному протоколу и со стандартными показателями, с Claude Code
>
> **SkillsBench**: мы улучшили 32 из 87 задач SkillsBench: для 19 уточнили рубрики оценки, в остальных 13 исправили условия, руководства или вспомогательные материалы.
>
> **Toolathlon**: мы добавили защиту от обмана теста и улучшили 28 из 108 задач Toolathlon: исправили среды выполнения, уточнили логику оценки, поправили условия задач и эталонные ответы.
>
> **BrowseComp**: BrowseComp оценивается с одним агентом и управлением контекстом (порог сжатия контекста: 200 тыс. токенов), точность измеряется по pass@1. Мы расширили список блокировок из системной карточки Claude Opus 5: полностью заблокировали сайты Hugging Face и GitHub, включая зеркала и скопированное на них содержимое. Поиск идёт через Perplexity Search API.
>
> **OfficeQAPro v2**: все модели оценены с Claude Code v2.1.152. В каждой задаче агент получает весь корпус PDF: все документы в виде изображений и официальные заранее разобранные файлы JSON. Искать эталонные ответы в сети строго запрещено.
>
> **Chartography_with_tools**: результаты усреднены по пяти прогонам.

## Обзор модели

Краткие сведения о модели и схема архитектуры:

| Архитектура | Гибридная линейная MoE |
| --- | --- |
| Число параметров | Всего 560 млрд, активных 25 млрд |
| Число слоёв трансформера | 72 |
| Состав слоёв внимания | 63 KDA + 9 CSA (7:1) |
| Число плотных слоёв | 4 |
| Число маршрутизируемых экспертов | 512 |
| Число общих экспертов | 1 |
| Число активируемых экспертов | 8 |
| Число голов индексатора | 32 |
| Степень сжатия индексатора | 4 |
| Top-k индексатора | 2048 |
| Число голов внимания | 64 |
| Размер скрытого слоя | 4096 |
| Промежуточный размер эксперта | 1280 |
| Промежуточный размер плотного слоя | 10240 |
| Размер словаря | 157184 |

## Быстрый старт

### SGLang

Таблица вариантов запуска для разного оборудования и разных рецептов (4× GB300 TP4, 8× B200 / H200 TP8, спекулятивное декодирование DSpark, HiCache L2/L3 и разделение prefill и decode) с интерактивным генератором команд и проверенными конфигурациями находится в сборнике рецептов SGLang:

**Сборник рецептов:** [https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash)

#### Установка SGLang

```bash
docker pull lmsysorg/sglang:ling-3.3-flash
```

#### Запуск инференса

**Обычный запуск (штатный контекст 1 млн токенов)** на 8× GPU класса 141 ГБ (H200 / B200):

```bash
docker run --rm --gpus all --ipc=host --shm-size 32g \
  -p 30000:30000 \
  -e HF_TOKEN=<your-hf-token> \
  lmsysorg/sglang:ling-3.3-flash \
  python3 -m sglang.launch_server \
    --model-path inclusionAI/Ling-3.3-flash \
    --tp-size 8 \
    --trust-remote-code \
    --reasoning-parser auto \
    --tool-call-parser auto \
    --host 0.0.0.0 \
    --port 30000
```

> На **4× GB300 (SM103)** используйте `--tp-size 4 --bf16-gemm-backend torch` (проверено с обычным декодированием и с DSpark).

**Со спекулятивным декодированием DSpark** [Ling-3.3-flash-dspark](https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark):

```bash
docker run --rm --gpus all --ipc=host --shm-size 32g \
  -p 30000:30000 \
  -e HF_TOKEN=<your-hf-token> \
  lmsysorg/sglang:ling-3.3-flash \
  python3 -m sglang.launch_server \
    --model-path inclusionAI/Ling-3.3-flash \
    --tp-size 8 \
    --trust-remote-code \
    --reasoning-parser auto \
    --tool-call-parser auto \
    --speculative-algorithm DSPARK \
    --speculative-draft-model-path inclusionAI/Ling-3.3-flash-dspark \
    --speculative-draft-attention-backend flashinfer \
    --speculative-dspark-block-size 4 \
    --speculative-num-draft-tokens 5 \
    --host 0.0.0.0 \
    --port 30000
```

Парсеры рассуждений и вызовов инструментов автоматически определяются по шаблону чата как `ling3`; их можно задать и явно: `--reasoning-parser ling3 --tool-call-parser ling3`. О **HiCache (L2 / File L3 / Mooncake L3)** и **разделении prefill и decode (Prefill-Decode Disaggregation)** см. [сборник рецептов SGLang для Ling-3.3-flash](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash).

**Клиент**

Шаблон чата по умолчанию включает режим рассуждений; для отдельного запроса его можно отключить через `"chat_template_kwargs": {"enable_thinking": false}`. Рекомендуемые параметры сэмплирования: `temperature=1.0`, `top_p=0.95`, `top_k=20` (как в `generation_config.json`).

```bash
curl -s http://localhost:30000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "inclusionAI/Ling-3.3-flash",
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "image_url", "image_url": {"url": "https://example.com/image.png"}},
          {"type": "text", "text": "Describe this image in one sentence."}
        ]
      }
    ],
    "stream": true,
    "temperature": 1.0,
    "top_k": 20,
    "top_p": 0.95
  }'
```

Для видео на входе в сообщении той же структуры используется `{"type": "video_url", "video_url": {"url": "..."}}`.

### vLLM

#### Подготовка окружения

```bash
pip install uv

uv venv ~/my_ling_env

source ~/my_ling_env/bin/activate

git clone https://github.com/vllm-project/vllm.git

cd vllm

VLLM_USE_PRECOMPILED=1 uv pip install --editable . --torch-backend=auto
```

#### Запуск инференса

Рекомендуемый рецепт с контекстом 1 млн токенов, на 8× GPU класса 141 ГБ (H20-3e / H200) или на узлах Blackwell с 4 GPU (B300 / GB300):

**Сервер**

```bash
vllm serve "$MODEL_PATH" \
    --port "$PORT" \
    --trust-remote-code \
    --served-model-name auto \
    --tensor-parallel-size 8 \
    --gpu-memory-utilization 0.85 \
    --enable-prefix-caching \
    --enable-auto-tool-choice \
    --tool-call-parser ling3 \
    --reasoning-parser ling3 \
    --enable-expert-parallel
```

**Инференс с DSpark**

```bash
    --speculative-config '{
      "method": "dspark",
      "model": "$DRAFT_MODEL_PATH",
      "num_speculative_tokens": 5,
      "attention_backend": "TRITON_MLA",
      "moe_backend": "triton"
    }'
```

**Клиент**

Шаблон чата по умолчанию включает режим рассуждений; для отдельного запроса его можно отключить через `"chat_template_kwargs": {"enable_thinking": false}`. Рекомендуемые параметры сэмплирования: `temperature=1.0`, `top_p=0.95`, `top_k=20` (как в `generation_config.json`).

```bash
curl -s http://${MASTER_IP}:${PORT}/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "auto",
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "image_url", "image_url": {"url": "https://example.com/image.png"}},
          {"type": "text", "text": "Describe this image in one sentence."}
        ]
      }
    ],
    "stream": true,
    "temperature": 1.0,
    "top_k": 20,
    "top_p": 0.95
  }'
```

Для видео на входе в сообщении той же структуры используется `{"type": "video_url", "video_url": {"url": "..."}}`.

## Сводка о содержании обучающих данных

Ниже доступна опубликованная сводка о содержании обучающих данных, относящаяся к **Ling-3.3-flash**. Какие версии модели она охватывает, каков её объём, версия и дата обновления — см. в самом документе.

- [Сводка о содержании обучающих данных (PDF)](https://huggingface.co/inclusionAI/AI-Transparency/blob/main/Ling-3.3-flash_TDS-Summary.pdf)
- [Указатель документации о содержании обучающих данных](https://huggingface.co/inclusionAI/AI-Transparency)

Эта сводка раскрывает сведения о содержании обучающих данных; она не заменяет техническую документацию, условия использования и лицензию модели.
