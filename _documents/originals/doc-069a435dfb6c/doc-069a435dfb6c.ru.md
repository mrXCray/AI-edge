---
kind: translation
source_id: doc-069a435dfb6c
source_card: _sources/kie-log.md
title: Claude Sonnet 5.5
original_title: Claude Sonnet 5.5
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-069a435dfb6c/doc-069a435dfb6c.original.md
original_sha256: e6c606908a4efaca6b98594ed862c49d7b683ffe81dbc394954dab6625912e3c
sources:
- https://docs.kie.ai/market/claude/claude-sonnet-5-5
tags:
- source
- api
- models
translator: claude
---

# Claude Sonnet 5.5

[Оригинал](doc-069a435dfb6c.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/claude/claude-sonnet-5-5)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

### Поддержка потоковой передачи

Если в запросе указано `stream: true`, API возвращает ответы как события, отправляемые сервером (SSE). Ответы Claude с вызовом функций передают в потоке блоки `tool_use` и фрагменты `input_json_delta`.

**Формат потокового ответа:**

- Content-Type: `text/event-stream`
- Имена событий включают `message_start`, `content_block_start`, `content_block_delta`, `message_delta` и `message_stop`
- Вызовы функций передаются как блоки содержимого `tool_use`
- Итоговая причина остановки для запросов с вызовом функций часто равна `tool_use`

## Возможности

- Обычный чат с `messages`.
- Вызов функций с `tools` и `input_schema`.
- Необязательный потоковый ответ с событиями Claude.
- Необязательный флаг рассуждения (`thinkingFlag`).

## Примечания к запросу

- Укажите название текущей модели в поле `model`.
- Используйте `messages` для истории диалога.
- Используйте `tools` для объявления вызываемых функций.
- Установите для `stream` значение `true`, чтобы получать вывод SSE.

## Аутентификация

Аутентификация: отправляйте `Authorization: Bearer YOUR_API_KEY`. Клиенты, которые отправляют `x-api-key` (например, Anthropic SDK), должны задать для него значение `Bearer YOUR_API_KEY`. `anthropic-version` необязателен.

## Запрос

`POST https://api.kie.ai/claude/v1/messages` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`model`** · строка · обязательное

ID модели для этой страницы, например `claude-sonnet-5-5`. Список доступных ID возвращает `GET https://api.kie.ai/anthropic/v1/models`.

Значение: `claude-sonnet-5-5`.

**`messages`** · массив, элементы: объект · обязательное · от 1 элементов

Сообщения диалога в хронологическом порядке.

**`messages[].role`** · строка · обязательное

Роль сообщения.

Значения: `user`, `assistant`.

**`messages[].content`** · варианты ниже · обязательное

Содержимое сообщения.

*Вариант 1 для `messages[].content`*

Строка

Обычное текстовое содержимое.

*Вариант 2 для `messages[].content`*

Массив, элементы: объект

Структурированные блоки содержимого.

**`tools`** · массив, элементы: объект · необязательное

Необязательные вызываемые инструменты. Каждый инструмент включает name, description и input_schema.

**`tools[].name`** · строка · обязательное

Имя функции.

**`tools[].description`** · строка · обязательное

Понятное человеку описание функции.

**`tools[].input_schema`** · объект · обязательное

JSON Schema для параметров функции.

**`tools[].input_schema.type`** · строка · необязательное

Тип схемы.

**`tools[].input_schema.properties`** · объект · необязательное

Определения параметров функции.

**`tools[].input_schema.required`** · массив, элементы: строка · необязательное

Имена обязательных параметров.

**`thinkingFlag`** · да или нет · необязательное

Включать ли рассуждение.

**`stream`** · да или нет · необязательное · по умолчанию `true`

Если значение равно true, ответ возвращается как поток SSE.

**`max_tokens`** · число · необязательное · по умолчанию `4096`

Необязательное ограничение числа выходных токенов Claude. Оставьте пустым, чтобы использовать значение по умолчанию 4096.

### Пример запроса

```json
{
  "model": "claude-sonnet-5-5",
  "messages": [
    {
      "role": "user",
      "content": "What is the weather like in Boston today?"
    }
  ],
  "tools": [
    {
      "name": "get_current_weather",
      "description": "Get the current weather in a given location",
      "input_schema": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. Boston, MA"
          }
        },
        "required": [
          "location"
        ]
      }
    }
  ],
  "thinkingFlag": true,
  "stream": false,
  "max_tokens": 4096
}
```

## Ответ

### HTTP 200

Запрос выполнен успешно.

**`role`** · строка

Роль возвращённого сообщения

**`usage`** · объект

Сведения об использовании, возвращаемые в ответе

**`usage.input_tokens`** · целое число

Количество входных токенов

**`usage.output_tokens`** · целое число

Количество выходных токенов

**`usage.cache_creation_input_tokens`** · целое число

Количество входных токенов на создание кэша

**`usage.cache_read_input_tokens`** · целое число

Количество входных токенов, прочитанных из кэша

**`usage.service_tier`** · строка

Уровень обслуживания

**`stop_reason`** · строка

Причина остановки генерации

**`model`** · строка

Фактическая версия модели, возвращаемая в ответе

**`id`** · строка

Уникальный идентификатор сообщения

**`credits_consumed`** · число

Кредиты, израсходованные запросом

**`type`** · строка

Тип объекта ответа верхнего уровня

**`content`** · массив, элементы: объект

Блоки содержимого ответа

**`content[].input`** · объект

Входные аргументы инструмента

**`content[].caller`** · объект

Метаданные вызывающей стороны инструмента

**`content[].caller.type`** · строка

**`content[].name`** · строка

Имя инструмента

**`content[].id`** · строка

Идентификатор вызова инструмента

**`content[].type`** · строка

Тип блока содержимого

### Пример ответа

```json
{
  "role": "assistant",
  "usage": {
    "cache_creation": {
      "ephemeral_1h_input_tokens": 0,
      "ephemeral_5m_input_tokens": 0
    },
    "output_tokens": 57,
    "service_tier": "standard",
    "cache_creation_input_tokens": 0,
    "input_tokens": 600,
    "cache_read_input_tokens": 0,
    "inference_geo": "not_available"
  },
  "stop_reason": "tool_use",
  "model": "claude-sonnet-5-5",
  "id": "msg_01VSoxV4a8YWB3DBh9TdM63W",
  "credits_consumed": 0.14,
  "type": "message",
  "content": [
    {
      "input": {
        "location": "Beijing, China"
      },
      "caller": {
        "type": "direct"
      },
      "name": "get_current_weather",
      "id": "toolu_018gdqs2FHxrRjQHLZv1qvbF",
      "type": "tool_use"
    }
  ]
}
```

### HTTP 400

Неверный запрос — недопустимые параметры запроса

**`error`** · объект

**`error.message`** · строка

**`error.type`** · строка

### HTTP 401

Нет авторизации — недействительный или отсутствующий ключ API

**`error`** · объект

**`error.message`** · строка

**`error.type`** · строка
