---
kind: translation
source_id: param2-card
source_card: _sources/param2-card.md
title: "Param2 Embedding 1.4B"
original_title: "Param2-Embedding-1.4B"
date: '2026-12-15'
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/param2-card/param2-card.original.md
original_sha256: 20959943e92f0ea8addc25367619ccb265943cb7826a4188178a097ab9bafba9
sources:
  - https://huggingface.co/bharatgenai/Param2-Embedding-1.4B
tags: [source, models, weights, retrieval]
translator: claude
---

# Param2 Embedding 1.4B

[Оригинал](param2-card.original.md) · [Источник](../../../_sources/param2-card.md)

> Примечание переводчика: переведена карточка модели целиком. Инструкции для запросов оставлены на английском, потому что их подают модели буквально.

## Содержание

1. Введение
2. Архитектура
3. Бенчмарки
   - Сравнение на MTEB(Indic, v1)
   - Скорость
   - Эмбеддинги меньшего размера
4. Использование
   - Формат ввода
   - Сервер vLLM (Docker)
   - Офлайн-инференс
5. Назначение и ограничения
6. Примечания
7. Лицензия
8. Цитирование

## Введение

**Param2-Embedding-1.4B** — модель текстовых эмбеддингов от BharatGen для английского и 22 официально признанных языков Индии (scheduled languages). Она превращает запрос или фрагмент текста в один плотный вектор для поиска, извлечения, кластеризации и классификации.

- **Лучший результат на MTEB(Indic, v1) по нашей собственной оценке**: 79,97 (среднее по задачам — Mean, Task) и 82,19 (среднее по типам задач — Mean, TaskType).
- **Быстрая в работе.** 7,5 мс на запрос и 688 проиндексированных документов в секунду на одном H100.
- **Компактная.** Всего 1,42 млрд параметров.
- **Гибкий размер.** Эмбеддинги размерности 2048 можно урезать до 1024, 512 или 256 измерений с небольшими потерями.
- **Готова к запуску.** Есть образ vLLM с эндпоинтом `/v1/embeddings` в стиле OpenAI, который принимает также `instruction` и `dimensions`.

Поддерживаемые языки: английский, ассамский, бенгальский, бодо, догри, гуджарати, хинди, каннада, кашмири, конкани, майтхили, малаялам, манипури, маратхи, непальский, ория, панджаби, санскрит, сантали, синдхи, тамильский, телугу и урду.

Входит в семейство Param 2 как специализированная модель для поиска.

- Подробнее: [bharatgen.com/models/text/param-2-embedding](https://go.bharatgen.com/hf-param-2-embedding-page)
- Создавайте с ней проекты на BharatGen Embeddathon, Techfest 2026, IIT Bombay, 16–17 декабря: [подробности](https://go.bharatgen.com/hf-param-2-embedding-embeddathon)
- Также на [AIKosh](https://go.bharatgen.com/hf-param-2-embedding-aikosh)

> **Технический отчёт скоро выйдет.** Подробный технический отчёт об архитектуре, обучении и оценке Param2-Embedding-1.4B скоро будет опубликован. В этой карточке появится ссылка на него.

## Архитектура

Модель представляет собой двунаправленный энкодер, обученный для эмбеддингов, а не для генерации, с пулинговой головой на латентном внимании сверху. Каждый токен обращает внимание на весь ввод; затем выходы токенов обращают внимание на банк из 512 обученных латентных векторов. Эмбеддинг — это среднее по токенам текста с L2-нормализацией (инструкция участвует во внимании, но не в пулинге).

Характеристики модели

| Всего параметров | 1,42 млрд (энкодер 1,24 млрд + пулинговая голова 0,19 млрд) |
| --- | --- |
| Скрытый размер / промежуточный размер | 2048 / 8192 |
| Слои | 16 |
| Внимание | С группировкой запросов (grouped-query), двунаправленное; 32 головы запросов, 8 голов KV |
| Пулинговая голова | Латентное внимание, 512 латентных векторов, 8 голов |
| Размер эмбеддинга | 2048, можно урезать до 1024 / 512 / 256 |
| Максимальная длина ввода | 2048 токенов |
| Словарь | 128 000 |
| Активация / нормализация | SiLU / RMSNorm |
| Точность | bfloat16 |

## Бенчмарки

| Бенчмарк | Балл (Mean, Task) | Место |
| --- | --- | --- |
| **MTEB(Indic, v1)** | **79,97** | **Лучший результат по нашей собственной оценке** |
| MTEB(eng, v2) | 68,62 | 46-е из 366 (21-е из 235 среди моделей до 2,5 млрд параметров) |
| MTEB(Code, v1) | 58,85 | 57-е из 280 |

Сравнение на MTEB(Indic, v1)

Десять открытых моделей с лучшими результатами на MTEB(Indic, v1).

| Модель | Параметры | MTEB(Indic, v1) |
| --- | --- | --- |
| **bharatgenai/Param2-Embedding-1.4B** | **1,42 млрд** | **79,97** |
| LingoIITGN/FlowVec-v2 | 7,57 млрд | 78,96 |
| codefuse-ai/F2LLM-v2-14B | 13,99 млрд | 78,85 |
| LingoIITGN/FlowVec-v1 | 7,57 млрд | 78,01 |
| codefuse-ai/F2LLM-v2-8B | 7,57 млрд | 77,93 |
| microsoft/harrier-oss-v1-27b † | 27,01 млрд | 77,90 |
| tencent/KaLM-Embedding-Gemma3-12B-2511 † | 11,77 млрд | 76,97 |
| codefuse-ai/F2LLM-v2-4B | 4,02 млрд | 76,58 |
| nvidia/llama-embed-nemotron-8b † | 7,50 млрд | 76,31 |
| Qwen/Qwen3-Embedding-8B | 7,57 млрд | 76,10 |

Скорость

Те же десять моделей, каждая на одном H100, с одинаковым способом запуска и замером одним и тем же клиентом.

| Модель | Задержка, 1 запрос (p50 / p95) | Индексация, документов/с | Нагрузка, запросов/с |
| --- | --- | --- | --- |
| **bharatgenai/Param2-Embedding-1.4B** | **7,5 / 8,3 мс** | **688** | **524** |
| LingoIITGN/FlowVec-v2 | 13,0 / 14,5 мс | 109 | 273 |
| codefuse-ai/F2LLM-v2-14B | 19,0 / 21,0 мс | 59 | 172 |
| LingoIITGN/FlowVec-v1 | 13,1 / 14,3 мс | 112 | 270 |
| codefuse-ai/F2LLM-v2-8B | 13,4 / 14,7 мс | 109 | 247 |
| microsoft/harrier-oss-v1-27b | 29,2 / 30,2 мс | 72 | 167 |
| tencent/KaLM-Embedding-Gemma3-12B-2511 | 16,3 / 17,0 мс | 163 | 287 |
| codefuse-ai/F2LLM-v2-4B | 11,1 / 12,5 мс | 195 | 361 |
| nvidia/llama-embed-nemotron-8b | 13,3 / 15,8 мс | 112 | 240 |
| Qwen/Qwen3-Embedding-8B | 13,2 / 14,5 мс | 109 | 248 |

Эмбеддинги меньшего размера

Оставьте первые *N* значений 2048-мерного эмбеддинга и нормализуйте заново (или передайте серверу `"dimensions": N`). Переобучение не требуется.

| Размерность | MTEB(Indic, v1) | MTEB(eng, v2) |
| --- | --- | --- |
| 2048 | 79,97 | 68,62 |
| 1024 | 79,93 | 68,47 |
| 512 | 79,69 | 67,94 |
| 256 | 79,12 | 67,55 |

> Подробности оценки см. в примечаниях.

## Использование

Формат ввода

Ввод имеет вид `BOS + "<instruction>: " + text`. Инструкция участвует во внимании, но не в пулинге.

- **Запросы**: добавьте инструкцию для задачи, например `Retrieve text based on user query.`
- **Документы и фрагменты**: без инструкции.

Сходство — это скалярное произведение нормализованных эмбеддингов.

Сервер vLLM (Docker)

Архитектуре `Param2EmbeddingModel` нужен vLLM с поддержкой Param2-Embedding; он есть в этом образе. У модели собственный `model_type`, поэтому передавайте `--trust-remote-code`. Встроенный сервер принимает `instruction` и `dimensions`, а также обслуживает `/v1/rerank` и `/v1/score`:

```
docker run --gpus all -p 8000:8000 --entrypoint param2-embedding-serve \
  bharatgenai/vllm-openai-param2-embedding:v0.35.0 \
  --model bharatgenai/Param2-Embedding-1.4B --max-model-len 2048 --trust-remote-code

curl localhost:8000/v1/embeddings -H 'Content-Type: application/json' -d '{
  "input": ["भारत की राजधानी क्या है?"],
  "instruction": "Retrieve text based on user query.",
  "dimensions": 1024
}'
```

Если нужны только документы (без инструкции), подойдёт и стандартный сервер vLLM:

```
docker run --gpus all -p 8000:8000 bharatgenai/vllm-openai-param2-embedding:v0.35.0 \
  bharatgenai/Param2-Embedding-1.4B --runner pooling --max-model-len 2048 --trust-remote-code
```

Офлайн-инференс

Запускайте этот код внутри указанного выше образа Docker. Вспомогательные функции `vllm_param2_embedding` поставляются вместе с образом, в pip их нет.

```
from transformers import AutoTokenizer
from vllm import LLM
from vllm_param2_embedding import prepare

model = "bharatgenai/Param2-Embedding-1.4B"
tok = AutoTokenizer.from_pretrained(model, trust_remote_code=True)
llm = LLM(model=model, runner="pooling", max_model_len=2048, trust_remote_code=True)

prompts, params = prepare(tok, ["भारत की राजधानी क्या है?"], instruction="Retrieve text based on user query.")
q = llm.embed(prompts, pooling_params=params)[0].outputs.embedding
docs = llm.embed(["नई दिल्ली भारत की राजधानी है।"])           # documents: no instruction
scores = [sum(a * b for a, b in zip(q, d.outputs.embedding)) for d in docs]
```

Transformers

Работает с transformers 4.57 и новее, на GPU или CPU, без vLLM. Передайте `trust_remote_code=True` и токенизатору, и модели:

```
import torch
from transformers import AutoModel, AutoTokenizer

model_id = "bharatgenai/Param2-Embedding-1.4B"
tok = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
model = AutoModel.from_pretrained(model_id, trust_remote_code=True, dtype=torch.bfloat16).to("cuda").eval()

q = model.encode(["भारत की राजधानी क्या है?"], tok, instruction="Retrieve text based on user query.")
d = model.encode(["नई दिल्ली भारत की राजधानी है।", "मुंबई महाराष्ट्र की राजधानी है।"], tok)   # documents: no instruction
scores = q @ d.T
```

`encode` сам формирует ввод в нужном формате и возвращает нормализованные эмбеддинги float32. Дополнительно он принимает `max_length` (по умолчанию 2048) и `dimensions` (например, 1024). На CPU уберите `.to("cuda")`.

## Назначение и ограничения

Модель создана для семантического поиска, извлечения для RAG, кластеризации, классификации и межъязыкового поиска между английским и индийскими языками.

Она рассчитана прежде всего на индийские языки и подходит не везде:

- **Только задачи поиска.** На поисковых задачах MTEB(Indic, v1) впереди Qwen3-Embedding-8B (94,7 против 89,9).
- **Манипури** — намного лучше альтернатив (32,6 против 1,6 на разговорной части IN22), но результат всё ещё слабый.
- **Английский** — середина таблицы MTEB(eng, v2) (68,62, 46-е место из 366); основное отставание — в поиске.
- **Код** не был целью обучения (58,85 на MTEB(Code, v1), 57-е место из 280).

Перед промышленным применением оцените модель на своих данных и языках и следите за качеством, особенно для языков с небольшим объёмом данных.

## Примечания

- **Баллы.** Баллы этой модели получены в нашей собственной оценке; баллы остальных моделей взяты из снимка публичного лидерборда MTEB от 12 декабря 2026 года. Места по английскому и коду показывают, где наш балл оказался бы в этом снимке по методу Борда, которым ранжирует и сам лидерборд. Во всех трёх бенчмарках длина ввода ограничена 2048 токенами.
- **Инструкции.** Для каждой задачи используется её собственная инструкция MTEB. Исключение — девять задач классификации на индийских языках, где берётся инструкция для семейства задач, выбранная на отложенных данных: SentimentAnalysisHindi, BengaliSentimentAnalysis — `Classify the sentiment of the given review:`; TweetSentimentClassification, UrduRomanSentimentClassification — `Classify the sentiment of the given social media post:`; Gujarati / Malayalam / Nepali / Punjabi NewsClassification — `Classify the topic of the given news article:`; HindiDiscourseClassification — `Classify the discourse mode of the given text:`
- **†** Оценены нами 14 декабря 2026 года на всех 20 задачах с промптами, которые mteb регистрирует для каждой модели; полного балла для этих моделей в публичном лидерборде пока нет.
- **Скорость** (декабрь 2026 года): один NVIDIA H100 80 ГБ на модель, bf16, ввод ограничен 512 токенами, одинаковая версия vLLM и один и тот же клиент для всех моделей. Задержка: 300 запросов, отправленных по одному. Индексация: 13 000 абзацев на индийских языках и английском, по 32 в запросе, 8 запросов одновременно. Нагрузка: 3 000 запросов, 32 одновременно.
- **Число параметров** указано полностью, включая эмбеддинги токенов, а для этой модели и пулинговую голову.

## Лицензия

Param2-Embedding-1.4B распространяется по лицензии [Apache License 2.0](https://choosealicense.com/licenses/apache-2.0/).

## Цитирование

Технический отчёт скоро выйдет. До этого, пожалуйста, ссылайтесь на модель так:

```
@misc{bharatgen_param2_embedding_2026,
  title        = {Param2-Embedding-1.4B: Text Embeddings for English and 22 Indian Languages},
  author       = {{BharatGen}},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/bharatgenai/Param2-Embedding-1.4B}}
}
```

## О BharatGen

BharatGen — ИИ-компания, которая создаёт для Индии модели с открытыми весами для текста, речи и зрения на 22 индийских языках и английском. Она базируется в IIT Bombay, её поддерживают DST и IndiaAI Mission (MeitY), правительство Индии. Подробнее на [bharatgen.com](https://go.bharatgen.com/hf-param-2-embedding-site).

## Контакты

Задавайте вопросы на вкладке Community.
