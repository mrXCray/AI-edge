---
kind: translation
source_id: ling32
source_card: _sources/ling32.md
title: "Ling-3.2-flash"
original_title: "Ling-3.2-flash"
date: '2026-12-07'
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/ling32/ling32.original.md
original_sha256: 0437579a3cff2a726696fd78d6a58302a2efb2053b429310cbc9b858eeae0a45
sources:
  - https://huggingface.co/inclusionAI/Ling-3.2-flash
tags: [source, models, weights, multimodal]
translator: claude
---

# Ling-3.2-flash

[Оригинал](ling32.original.md) · [Источник](../../../_sources/ling32.md)

> Примечание переводчика: переведена карточка модели целиком. Команды запуска и настройки оставлены без изменений. Совет увеличить конфигурацию до `--tp 8` для карт на 80 ГБ стоит и в оригинале, хотя в основной команде уже указано то же значение.

[Hugging Face](https://huggingface.co/inclusionAI) · [ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.2-flash) · [Computrix](https://computrix.ai/sg/models/modelservice-1793847516851001818)

## Введение

Представляем **Ling-3.2-flash**, изначально мультимодальную модель на основе смеси экспертов (MoE): всего 560 млрд параметров, из них 25 млрд активных на каждый токен. Она принимает текст, изображения и видео, а её контекстное окно составляет 1 млн токенов. В тесте **DeepSWE** Ling-3.2-flash решает **72,1%** многошаговых инженерных задач в существующих кодовых базах; у [**Ling-3.1-flash-1019**](https://huggingface.co/inclusionAI/Ling-3.1-flash-1019) было 59,7%. В тесте **Terminal-Bench-Science 0.1** она выполняет **19,1%** научных рабочих процессов в терминале, это более чем вчетверо больше, чем у прежней модели (4,3%). Общая оценка по **Artificial Analysis Intelligence Index v5.0.2** выросла с 30 до **33**.

Кроме того, Ling-3.2-flash лучше работает с длинными профессиональными документами. В тесте **GDP.pdf** она почти вдвое чаще предшественницы выполняет все требования задачи: доля таких задач (all-pass rate) выросла с 12,6% до **24,8%**. Ещё одна сильная сторона — извлечение текста, таблиц и формул со страниц документов. В **OmniDocBench 1.5** модель набирает **92,1**, это лучший результат среди семи моделей в нашем сравнении. В **AA-Briefcase v1.1**, где агенты превращают исходные файлы в электронные таблицы, презентации и служебные записки, Ling-3.2-flash получает рейтинг Elo **1 534**, а GLM-5.3-Flash (максимальный уровень усилий, max effort) — **1 448**.

![Результаты Ling-3.2-flash в языковых тестах](../../../_media/ling32/ling-language.png)

![Результаты Ling-3.2-flash в тестах на работу с изображениями и текстом](../../../_media/ling32/ling-vision.png)

## Обзор модели

Краткие сведения о модели и схема архитектуры:

| Архитектура | Гибридная линейная MoE |
| --- | --- |
| Число параметров | Всего 560 млрд, активных 25 млрд |
| Слои трансформера | 63 KDA + 9 Gated MLA (7:1) |
| Число плотных слоёв | 4 |
| Число маршрутизируемых экспертов | 512 |
| Число общих экспертов | 1 |
| Число активируемых экспертов | 8 |
| Головы внимания | 64 |
| Размер скрытого слоя | 4096 |
| Промежуточный размер эксперта | 1280 |
| Промежуточный размер плотного слоя | 10240 |
| Размер словаря | 157184 |

![Архитектура Ling-3.2-flash](../../../_media/ling32/ling-architecture.png)

## Быстрый старт

Предсказание нескольких токенов сразу (multi-token prediction, MTP) при инференсе по умолчанию отключено, но веса MTP в контрольной точке есть.

### SGLang

Таблица вариантов запуска для разного оборудования и разных рецептов (FP8 × низкая задержка / высокая пропускная способность) с интерактивным генератором команд и проверенными конфигурациями находится в сборнике рецептов SGLang:

**Сборник рецептов:** [https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.2-flash](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.2-flash)

#### Установка SGLang

```bash
docker pull lmsysorg/sglang:ling-3.2-flash
```

#### Запуск инференса

Рекомендуемый рецепт с контекстом 1 млн токенов (YaRN) на 8 GPU класса 141 ГБ (H20-3e / H200) или на узлах Blackwell с 4 GPU (B300 / GB300):

```bash
docker run --rm --gpus all --ipc=host --shm-size 32g \
  -p 30000:30000 \
  -e HF_TOKEN=<your-hf-token> \
  lmsysorg/sglang:ling-3.2-flash \
  env SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1 \
  python3 -m sglang.launch_server \
    --model-path inclusionAI/Ling-3.2-flash \
    --tp 8 \
    --context-length 1048576 \
    --json-model-override-args '{"text_config":{"max_position_embeddings":1048576,"rope_parameters":{"rope_type":"yarn","factor":4.0,"original_max_position_embeddings":262144,"partial_rotary_factor":0.5,"rope_theta":6000000,"mscale":1,"mscale_all_dim":0,"mrope_section":[8,12,12],"video_rope":true}}}' \
    --trust-remote-code \
    --reasoning-parser auto \
    --tool-call-parser auto \
    --host 0.0.0.0 \
    --port 30000
```

На картах с 80 ГБ (H100 / H800) расширьте конфигурацию до `--tp 8`. Парсеры рассуждений и вызовов инструментов автоматически определяются по шаблону чата как `ling3`; их можно задать и явно: `--reasoning-parser ling3 --tool-call-parser ling3`.

**Клиент**

Шаблон чата по умолчанию включает режим рассуждений; для отдельного запроса его можно отключить через `"chat_template_kwargs": {"enable_thinking": false}`. Рекомендуемые параметры сэмплирования: `temperature=1.0`, `top_p=0.95`, `top_k=20` (как в `generation_config.json`).

```bash
curl -s http://localhost:30000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "inclusionAI/Ling-3.2-flash",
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
    --hf-overrides '{
      "text_config": {
        "max_position_embeddings": 1048576,
        "rope_parameters": {
          "rope_type": "yarn",
          "factor": 4.0,
          "original_max_position_embeddings": 262144,
          "rope_theta": 6000000,
          "partial_rotary_factor": 0.5,
          "mrope_section": [8, 12, 12],
          "mscale": 1.0,
          "mscale_all_dim": 0.0
        }
      }
    }' \
    --max-model-len 1048576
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
