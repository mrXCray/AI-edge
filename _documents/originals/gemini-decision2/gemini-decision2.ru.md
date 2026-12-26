---
kind: translation
source_id: gemini-decision2
source_card: _sources/gemini-decision2.md
title: "Google выпустила Gemini Decision 2"
original_title: "Gemini Decision 2: A frontier decision model"
date: '2026-12-15'
added: '2026-12-26'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/gemini-decision2/gemini-decision2.original.md
original_sha256: 5de39bb50a225be3b65b62324ced3f853c41883dad439d5c9121c30181194f46
sources:
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
tags: [source, models, enterprise]
translator: claude
---

# Google выпустила Gemini Decision 2

[Оригинал](gemini-decision2.original.md) · [Источник](../../../_sources/gemini-decision2.md)

> Примечание переводчика: переведён текст целиком. Таблицы под рисунками перенесены из оригинала, код и формулы оставлены без изменений.

15 декабря 2026 года

*Gemini Decision 2 — на передовом уровне в Artificial Analysis Decision Index: плюс 13 пунктов и встроенная поддержка текста, изображений, звука, видео и PDF. Она быстрее Gemini Decision 1 при той же цене — \$0,10 за 1 млн входных токенов. Уже доступна в Google AI Studio и Gemini for business.*
Felix Yu
главный научный сотрудник, Google DeepMind
Sarah McCarthy
менеджер по продукту, Google DeepMind
Сегодня мы выпускаем Gemini Decision 2 — нашу новейшую модель решений. Она на передовом уровне в Artificial Analysis Decision Index, точнее работает с мультимодальными данными и длинным контекстом и быстрее, чем Gemini Decision 1. Уже сегодня она доступна через [Gemini Decisions API](https://aistudio.google.com/docs/decisions-api) в [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-decision-2) и в открытой предварительной версии в [Gemini for business](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions) по прежней цене: \$0,10 за 1 млн входных токенов и \$0 за выходные.

В отличие от генеративных моделей, которые пишут текст слово за словом, модель решений принимает входные данные (текст, изображения, звук, видео или PDF) вместе с фиксированными вопросами и за один шаг сразу возвращает вероятность каждого варианта. К одним и тем же данным можно за миллисекунды задать сотни вопросов: «да/нет», с выбором варианта или с оценкой по рубрике. Мы запустили Gemini Decisions API в прошлом месяце, и с тех пор команды Google и внешние разработчики получили через него более 30 миллиардов решений.

## Быстрее и точнее

Gemini Decision 2 делит первое место в Artificial Analysis Decision Index с результатом 79. Полная задержка API при этом снизилась до 120–170 мс. В наших оценках модель сильнее всего прибавила в многошаговых рассуждениях, проверке длинного контекста на 256 тыс. токенов, оценке по рубрикам, понимании разных языков и задачах со встроенной мультимодальностью.

![Gemini Decision 2: таблица результатов тестов](../../../_media/gemini-decision2/gemini-decision2-01.webp)

*Примечание архива: значения переписаны с рисунка.*

| Тест | Gemini Decision 2 | Liquid d1.3-ultra | Perplexity Decider v1.3 | TypeSafe Jev 1.14 | Gemini Decision 1 |
| --- | --- | --- | --- | --- | --- |
| Artificial Analysis Decision Index | 79 | 76 | 70 | 66 | 66 |
| AA-Omniscience Decision | 79 | 66 | 59 | 60 | 66 |
| MMLU-Pro | 82,8% | 79,2% | 72,1% | 82,2% | 71,5% |
| LongBench v2 | 64,0% | 57,7% | 61,0% | 51,7% | 55,5% |
| RewardBench 2 (среднее по 6 поднаборам) | 84,0% | 85,5% | 81,1% | 78,5% | 76,4% |
| Global-MMLU-Lite (без английского) | 89,4% | 87,1% | 81,0% | 85,0% | 86,0% |
| When2Call | 91,8% | 92,9% | 91,1% | 81,5% | 80,8% |
| Amazon ESCI (Macro-F1) | 61,6% | 61,9% | 62,8% | 56,8% | 58,7% |
| BRIGHT (listwise nDCG@10) | 52,3 | 50,3 | 49,6 | 49,3 | 48,7 |
| MMMU-Pro | 70,9% | 61,8% | 56,5% | 58,1% | 58,5% |
| MMSI-Bench | 42,3% | 39,9% | 39,5% | 34,1% | 32,9% |
| Video-MME (без субтитров) | 84,0% | — | — | — | 79,7% |

## Что улучшилось на практике

Самый большой практический выигрыш — в пяти областях:

1. **Оценка длинных документов и расшифровок:** благодаря более сильным рассуждениям можно в одном запросе объёмом до 256 тыс. токенов провести десятки проверок на соответствие требованиям и рубрикам по договорам, PDF и многоходовым историям агентов.
2. **Суждения об изображениях и видео:** более точная опора на изображение и понимание видео позволяют агентам проверять состояние экрана перед щелчком и напрямую оценивать кадры видео.
3. **Сложные задачи, требующие знаний:** более высокие результаты в тестах вроде AA-Omniscience-Decision и MMLU-Pro позволяют быстро оценивать технические материалы и маршрутизировать сложные запросы.
4. **Маршрутизация и выбор инструментов для агентов:** модель лучше судит о применении инструментов, поэтому агенты могут решать, когда вызвать инструмент, направить запрос более быстрой модели Gemini или перейти к более глубоким рассуждениям.
5. **Ранжирование и поиск в контексте:** более точное ранжирование позволяет поисковым системам и RAG-конвейерам переупорядочивать документы-кандидаты или товары за один запрос.

Вот как в одном вызове API оценить видео с помощью вопросов «да/нет» (noul), с выбором варианта (choice) и с оценкой по рубрике (score):

```
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {
            "type": "video",
            "uri": "https://storage.googleapis.com/generativeai-downloads/videos/ForBiggerBlazes.mp4",
            "mime_type": "video/mp4",
            "resolution": "low",
        },
    ],
    questions={
        "has_fire": {
            "type": "noul",
            "instructions": "Does the video show fire or flames?",
        },
        "format": {
            "type": "choice",
            "instructions": "Classify the video format.",
            "criteria": {
                "advertisement": "Product ad or commercial.",
                "tutorial": "How-to guide or walkthrough.",
                "news": "News report or interview.",
            },
        },
        "action_intensity": {
            "type": "score",
            "instructions": "Rate the visual action intensity of the clip.",
            "criteria": [
                "Calm scene with minimal motion.",
                "Moderate movement or cuts.",
                "Fast-paced action with dramatic effects.",
            ],
        },
    },
)

print("has_fire:", round(result.answers["has_fire"].noul, 2))
print("format:", result.answers["format"].choice)
intensity = result.answers["action_intensity"]
print(f"intensity={intensity.score:.2f} confidence={intensity.confidence:.2f}")
```

Посмотрите на Gemini Decision 2 в деле:

Gemini Decision 2 менее чем за 1 секунду просматривает 100 соглашений в PDF, отмечает 97 подписанных и 3 неподписанных договора, разбирает каждый отмеченный файл и выделяет места, где не хватает подписи поставщика.

Call Router за один прямой проход распределяет входящие аудиообращения клиентов между отделами расчётов, ИТ, доставки и продаж: Gemini Decision 2 направляет звонки без отдельного этапа распознавания речи.

Gemini Decision 2 параллельно выполняет 10 проверок «да/нет» в поисках красных машин на видео: за 9,7 секунды она выносит 2 330 решений и насчитывает 10 из 10 проехавших красных машин.

Gemini Decision 2 оценивает четыре мультимодальных сценария: параллельно выполняет проверки «да/нет», выбор из 4 вариантов и проверки по рубрике и запускает последующие вызовы инструментов.

## Как команды Google применяют Gemini Decision 2

Команды Google заменяют моделью Gemini Decision 2 специализированные классификаторы и более медленные генеративные проверки в крупных рабочих системах:

- **Качество контента для рекомендаций YouTube:** YouTube с помощью Decisions API в большом масштабе оценивает сигналы качества контента для своей системы рекомендаций. Калиброванные вероятности дают YouTube более быстрые и точные сигналы качества, чем генеративные вызовы.
- **Выбор лучших предложений в Shopping:** команда поиска Google Shopping с помощью Decisions API отдаёт предпочтение надёжным предложениям по конкурентной цене, а не объявлениям с дорогой доставкой или более высокой итоговой ценой. Длинная инструкция, где больше 10 предпочтений по качеству, превращается в одно решение: хорошо ли это предложение для покупателей?

## Как применяют Gemini Decision 2 первые пользователи

Участники нашей программы раннего доступа в [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-decision-2) через Gemini API и в [Gemini for business](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions) уже применяют Gemini Decision 2 в рабочих процессах:

- **Разбор длинных смешанных документов:** команды одновременно запускают параллельные проверки на соответствие правилам и сортировку по переписке в чатах, письмам, фотографиям со смартфонов и многостраничным PDF. Более надёжные оценки уверенности автоматически отсеивают очевидные несовпадения и сокращают число повторных ручных проверок.
- **Проверка аудиозвонков:** операционные команды оценивают звонки клиентов прямо по аудиозаписям. Контроль качества, отметки о соблюдении требований и маршрутизация звонков выполняются за один шаг, без предварительного запуска отдельной системы распознавания речи.
- **Визуальные проверки и оценка серьёзности:** инженерные команды проверяют изображения и видео, чтобы оценивать серьёзность проблем и сокращать число ложных тревог.

## Начните создавать сегодня

Gemini Decision 2 стоит \$0,10 за 1 млн входных токенов и \$0 за выходные токены, а для прототипов есть бесплатный уровень в [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-decision-2). Общие входные данные оплачиваются один раз за запрос, сколько бы вопросов вы ни задали; за выходные токены платить не нужно, как и за переменный объём токенов размышлений.

- **Если вы впервые работаете с Gemini Decision**: получите ключ API в [Google AI Studio](https://aistudio.google.com/api-keys), проверьте свои промпты в [Decisions API Playground](https://aistudio.google.com/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true) и прочитайте руководства по Python, JavaScript и REST в [документации Decisions API](https://aistudio.google.com/docs/decisions-api).
- **Если вы уже пользуетесь Gemini Decision:** смените в коде модель на gemini-decision-2 и следуйте [руководству по переходу](https://aistudio.google.com/docs/decisions-api#calibration-migration).
- **Корпоративным командам**: попробуйте Gemini Decision 2 в открытой предварительной версии в [Gemini for business](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions) через Gemini Decisions API в Google Cloud.
- **Разработчикам, которые используют сторонние фреймворки**: Gemini Decision 2 работает с [OpenRouter](https://openrouter.ai/google/gemini-decision-2), [LangChain](https://docs.langchain.com/oss/python/integrations/providers/google), [Vercel](https://ai-sdk.dev/providers/ai-sdk-providers/google), [LiteLLM](https://docs.litellm.ai/docs/providers/gemini), [Pydantic AI](https://pydantic.dev/docs/ai/models/google/), [Pipecat](https://docs.pipecat.ai/api-reference/server/classifiers/google), [LiveKit](https://docs.livekit.io/agents/integrations/google/) и [OpenCode](https://opencode.ai/), а также с SDK google-genai.
