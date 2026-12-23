---
kind: translation
source_id: doc-7400f56cbc2b
source_card: _sources/kie-log.md
title: Gemini 4 Neon
original_title: Gemini 4 Neon
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-7400f56cbc2b/doc-7400f56cbc2b.original.md
original_sha256: 29876e9efe75fc95113e5f2038c4a9e2d76be16afff910bde3807d3059922509
sources:
- https://docs.kie.ai/market/gemini/gemini-4-neon
tags:
- source
- api
- models
translator: claude
---

# Gemini 4 Neon

[Оригинал](doc-7400f56cbc2b.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/gemini/gemini-4-neon)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

> **Внимание.** **⚠️ Только чат**
>
> Сейчас эта модель поддерживает только запросы чата и ещё не адаптирована для работы в агентах. Подключение к агенту может привести к ошибкам запросов или неожиданным результатам.

Gemini 4 Neon занимает место между Hydrogen и Carbon и предназначена для частых сложных задач (программирование, анализ, исследования). Контекстное окно: 1 048 576 токенов (общее для входных данных, рассуждения и вывода). Значение `maxOutputTokens` по умолчанию — 65 536; рассуждение входит в этот лимит. Уровень рассуждения по умолчанию — `high` (`low` / `medium` / `high` / `xhigh`). `minimal` игнорируется. `temperature`, `topP` и `topK` не влияют на Gemini 4.

## Поддержка потоковой передачи

Эндпоинт Gemini возвращает результаты потоковой передачи из `streamGenerateContent`. Результаты вызова функций находятся в `candidates[].content.parts[].functionCall`.

**Формат потокового ответа:**

- Content-Type: text/event-stream. Последний фрагмент данных содержит usageMetadata и credits_consumed, за ним следует data: [DONE].
- Вызовы функций возвращаются в `parts[].functionCall`
- Вывод рассуждения может отражаться в `thoughtSignature` и в сведениях о расходе

## Возможности

- Обычный чат с `contents`.
- Включите поиск в интернете с помощью `googleSearch`.
- Вызов функций с помощью `functionDeclarations`.
- Управляйте рассуждением с помощью `generationConfig.thinkingConfig`.

## Примечания к запросу

- Используйте `contents` как основное поле входных данных.
- Используйте `tools.googleSearch`, чтобы включить Google Search.
- Используйте `tools.functionDeclarations`, чтобы определить вызываемые функции.
- Используйте `generationConfig.thinkingConfig`, чтобы управлять выводом рассуждения и его уровнем.

## Аутентификация

Передайте ключ API в заголовке запроса: `Authorization: Bearer YOUR_API_KEY`.

## Ответы с ошибками

Ошибки возвращаются с HTTP 200 и телом JSON {"code": <int>, "msg": "<reason>"}. Проверяйте code (200 = успех), прежде чем читать choices/candidates.

## Запрос

`POST https://api.kie.ai/gemini/v1/models/gemini-4-neon:streamGenerateContent` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`contents`** · массив, элементы: объект · обязательное · от 1 элементов

Массив входных данных диалога Gemini.

**`contents[].role`** · строка · обязательное

Роль содержимого.

Значения: `user`, `model`.

**`contents[].parts`** · массив · обязательное

Массив частей содержимого. Можно передать text, inline_data или другие поддерживаемые типы. Поддерживается до 10 файлов; если файлов больше 10, возникнет ошибка.

*Вариант 1 для `contents[].parts[]`*

**`contents[].parts[].text`** · строка · необязательное

Входной текст.

*Вариант 2 для `contents[].parts[]`*

**`contents[].parts[].inline_data`** · объект · необязательное

Встроенные двоичные данные.

**`contents[].parts[].inline_data.mime_type`** · строка · необязательное

**`contents[].parts[].inline_data.data`** · строка · необязательное

Данные Base64.

*Вариант 3 для `contents[].parts[]`*

**`contents[].parts[].file_data`** · объект · необязательное

**`contents[].parts[].file_data.mime_type`** · строка · необязательное

MIME-тип файла

**`contents[].parts[].file_data.file_uri`** · строка · необязательное

**`tools`** · массив · необязательное

Необязательная настройка инструментов Gemini. Поддерживаются googleSearch и functionDeclarations.

*Вариант 1 для `tools[]`*

**`tools[].googleSearch`** · объект · необязательное

Инструмент привязки ответов к результатам Google Search (grounding).

*Вариант 2 для `tools[]`*

**`tools[].functionDeclarations`** · массив, элементы: объект · необязательное

Список объявлений функций.

**`tools[].functionDeclarations[].name`** · строка · обязательное

Имя функции.

**`tools[].functionDeclarations[].description`** · строка · обязательное

Описание функции.

**`tools[].functionDeclarations[].parameters`** · объект · обязательное

Схема параметров функции.

**`tools[].functionDeclarations[].parameters.type`** · строка · необязательное

**`tools[].functionDeclarations[].parameters.properties`** · объект · необязательное

**`tools[].functionDeclarations[].parameters.required`** · массив, элементы: строка · необязательное

**`generationConfig`** · объект · необязательное

Настройка генерации.

**`generationConfig.thinkingConfig`** · объект · необязательное

Настройка рассуждения.

**`generationConfig.thinkingConfig.includeThoughts`** · да или нет · необязательное

Нужно ли включать вывод рассуждения.

**`generationConfig.thinkingConfig.thinkingLevel`** · строка · необязательное · по умолчанию `high`

Уровень рассуждения. Варианты: low / medium / high / xhigh. По умолчанию: high.

- `low`: Низкая
- `medium`: Средняя
- `high`: Высокая
- `xhigh`: Очень высокая

**`stream`** · да или нет · необязательное · по умолчанию `true`

Если задано true, ответ возвращается потоком фрагментов.

### Пример запроса

```json
{
  "stream": true,
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "What is the weather in Beijing today?"
        }
      ]
    }
  ],
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": "get_weather_forecast",
          "description": "Get the weather forecast for a given location",
          "parameters": {
            "type": "OBJECT",
            "properties": {
              "location": {
                "type": "STRING",
                "description": "The city name, e.g. Beijing"
              }
            },
            "required": [
              "location"
            ]
          }
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingConfig": {
      "includeThoughts": true,
      "thinkingLevel": "high"
    }
  }
}
```

## Ответ

### HTTP 200

Запрос выполнен успешно.

**`candidates`** · массив, элементы: объект

Варианты результата

**`candidates[].content`** · объект

**`candidates[].content.role`** · строка

**`candidates[].content.parts`** · массив, элементы: объект

**`candidates[].content.parts[].functionCall`** · объект

Данные вызова функции

**`candidates[].content.parts[].functionCall.args`** · объект

Аргументы функции

**`candidates[].content.parts[].functionCall.name`** · строка

Имя функции

**`candidates[].content.parts[].functionCall.id`** · строка

Идентификатор вызова функции

**`candidates[].content.parts[].thoughtSignature`** · строка

Подпись рассуждения

**`candidates[].content.parts[].text`** · строка

Текстовый вывод

**`candidates[].finishReason`** · строка

Причина завершения варианта

**`modelVersion`** · строка

Версия модели, вернувшей ответ. Может отсутствовать.

**`usageMetadata`** · объект

Метаданные о расходе токенов

**`usageMetadata.candidatesTokenCount`** · целое число

**`usageMetadata.thinkingTokenCount`** · целое число

**`usageMetadata.totalTokenCount`** · целое число

**`usageMetadata.promptTokenCount`** · целое число

**`credits_consumed`** · число

Кредиты, израсходованные этим запросом
