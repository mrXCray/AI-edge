---
kind: translation
source_id: doc-3cdd51d1c4ac
source_card: _sources/kie-log.md
title: GPT 6.1 Sol
original_title: GPT 6.1 Sol
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-3cdd51d1c4ac/doc-3cdd51d1c4ac.original.md
original_sha256: 24e364251d7ba3a677b37cc19233f2d11cbc3fdd03201a694993b286f611bebc
sources:
- https://docs.kie.ai/market/chat/gpt-6-1-sol
tags:
- source
- api
- models
translator: claude
---

# GPT 6.1 Sol

[Оригинал](doc-3cdd51d1c4ac.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/chat/gpt-6-1-sol)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

> GPT 6.1 Sol использует эндпоинт, совместимый с OpenAI Responses (элементы input/output и события потоковой передачи response.*).

Контекстное окно: 1 050 000 токенов (до 922 000 входных токенов), до 128 000 выходных токенов. В поле model ответа используется имя с точкой (например, gpt-6.1-sol); в запросах принимаются оба варианта написания. Список доступных сейчас моделей можно получить запросом GET /openai/v1/models.

- Мультимодальный ввод: в одном сообщении можно сочетать текст, изображения и файлы.
- Управление рассуждением: глубина рассуждения настраивается от low до max.
- Инструменты и веб-поиск: подключается веб-поиск или пользовательские инструменты с вызовом функций.
- Единый эндпоинт: используется единый эндпоинт <code>/codex/v1/responses</code>, где для <code>model</code> задано одно из значений: <code>gpt-6-1-sol</code>.

## Инструменты и tool\_choice

Массив `tools` включает **веб-поиск** или **вызов функций**.

> **Внимание.** Веб-поиск и вызов функций **взаимоисключающие**.  
> В одном запросе выбирайте только что-то одно: не включайте одновременно `{"type": "web_search"}` и `{"type": "function", ...}` в один массив `tools`.

Используйте встроенный инструмент веб-поиска, чтобы получать актуальную информацию:

    ```json
    {
      "tools": [
        {
          "type": "web_search"
        }
      ]
    }
    ```

Определите бизнес-функции, которые модель сможет вызывать при необходимости:

    ```json
    {
      "tools": [
        {
          "type": "function",
          "name": "get_current_weather",
          "description": "Get the current weather in a given location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city and state, e.g. San Francisco, CA"
              },
              "unit": {
                "type": "string",
                "enum": ["celsius", "fahrenheit"]
              }
            },
            "required": ["location", "unit"]
          }
        }
      ],
      "tool_choice": "auto"
    }
    ```

Если в `tools` настроены инструменты-функции, задайте для `tool_choice` значение `"auto"`, чтобы модель сама решала, когда их вызывать.  
    Если вы не настраиваете инструменты-функции, не указывайте поле `tool_choice`.

## Обработка ошибок

Проверяйте тело ответа, а не только статус HTTP. Ошибки возвращаются либо в виде `{"code": ..., "msg": "..."}` (например, 401 – неверный ключ API, 402 – недостаточно кредитов, 429 – превышен лимит запросов; статус HTTP при этом может оставаться 200), либо в виде `{"error": {"type": "...", "message": "..."}}`.

## Запрос

`POST https://api.kie.ai/codex/v1/responses` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`model`** · строка · обязательное · по умолчанию `gpt-6-1-sol`

Имя целевой модели. Допустимые значения: `gpt-6-1-sol`.

Значение: `gpt-6-1-sol`.

**`stream`** · да или нет · необязательное · по умолчанию `true`

По умолчанию true (Server-Sent Events). Укажите false, чтобы получить один ответ JSON. Для долгих запросов (много изображений, длинные входные данные или большая глубина рассуждения) оставляйте потоковую передачу включённой: запрос без потоковой передачи, который выполняется дольше примерно 5 минут, прерывается по времени ожидания и завершается ошибкой.

**`input`** · варианты ниже · обязательное

*Вариант 1 для `input`*

Строка

Входные данные могут быть строкой.

*Вариант 2 для `input`*

Массив, элементы: объект · от 1 элементов

Входные данные могут быть массивом; каждый элемент – объект сообщения с role и content.

Элемент массива. Объект сообщения с полями role и content.

**`[].role`** · строка

Роль сообщения, например `user`.

**`[].content`** · массив, элементы: объект

Части содержимого: {"type":"input_text","text":"..."}, {"type":"input_image","image_url":"<URL or data:image/...;base64,...>"}, {"type":"input_file","file_url":"<URL>"}.

**`reasoning`** · объект · необязательное

Настройки рассуждения модели.

**`reasoning.effort`** · строка · необязательное · по умолчанию `medium`

Глубина рассуждения: low, medium, high, xhigh или max. По умолчанию medium.

Значения: `low`, `medium`, `high`, `xhigh`, `max`.

**`tools`** · массив · необязательное

Необязательные инструменты, которые может вызывать модель. Следует настроить либо веб-поиск, ЛИБО вызов функций, но не то и другое одновременно.

*Вариант 1 для `tools[]`*

Настройки инструмента онлайн-поиска.

**`tools[].type`** · строка · обязательное

Значение: `web_search`.

*Вариант 2 для `tools[]`*

Определение инструмента вызова функции.

**`tools[].type`** · строка · обязательное

Значение: `function`.

**`tools[].name`** · строка · обязательное

Имя функции.

**`tools[].description`** · строка · обязательное

Понятное описание назначения функции.

**`tools[].parameters`** · объект · обязательное

JSON Schema с описанием параметров функции.

**`tool_choice`** · строка · необязательное

Поведение при выборе инструмента. Если в `tools` настроены инструменты-функции, задайте здесь `auto`, чтобы модель сама решала, когда их вызывать.

**`text`** · объект · необязательное

text.format: {"type":"json_schema","name":"...","strict":true,"schema":{...}} – вывод будет соответствовать вашей JSON Schema.

**`text.format`** · объект · обязательное

Определение формата вывода.

**`text.format.type`** · строка · обязательное

Фиксированное значение: json_schema.

**`text.format.name`** · строка · обязательное

Имя схемы, по которому она идентифицируется.

**`text.format.strict`** · да или нет · обязательное

Включать ли строгий режим. При значении true вывод должен строго соответствовать схеме.

**`text.format.schema`** · объект · обязательное

JSON Schema выходного объекта, например {"type":"object","properties":{"answer":{"type":"string"}},"required":["answer"],"additionalProperties":false}.

### Пример запроса

```json
{
  "model": "gpt-6-1-sol",
  "stream": true,
  "input": [
    {
      "role": "user",
      "content": [
        {
          "type": "input_text",
          "text": "What is in this image?"
        },
        {
          "type": "input_image",
          "image_url": "https://file.aiquickdraw.com/custom-page/akr/section-images/1759055072437dqlsclj2.png"
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "web_search"
    }
  ],
  "reasoning": {
    "effort": "high"
  }
}
```

## Ответ

### HTTP 200

Запрос выполнен успешно.

Ответы при потоковой передаче отправляются как Server-Sent Events (SSE) с `Content-Type: text/event-stream`.

**Стандартный вывод**

- **Событие с фрагментом текста**: `event: response.output_text.delta`
  - `data.delta`: очередной фрагмент текста в потоке
  - `data.type`: тип события, всегда `response.output_text.delta`
- **Событие завершения**: `event: response.completed`
  - `data.response.usage`: сведения о расходе токенов, например `input_tokens` и `output_tokens`

**Вызов функций**

- **Событие с фрагментом аргументов вызова функции**: `event: response.function_call_arguments.delta`
  - `data.delta`: очередной строковый фрагмент аргументов вызова функции
  - `data.type`: тип события, всегда `response.function_call_arguments.delta`
- **Событие завершения**: `event: response.completed`
  - `data.response.usage`: сведения о расходе токенов, например `input_tokens` и `output_tokens`

Поток завершается событием response.completed (при сбое – response.failed или response.incomplete).

### Пример ответа

```json
{
  "output": [
    {
      "type": "reasoning",
      "id": "rs_xxx",
      "summary": []
    },
    {
      "type": "message",
      "role": "assistant",
      "id": "msg_xxx",
      "content": [
        {
          "type": "output_text",
          "text": "Hello! How can I help you today?"
        }
      ],
      "status": "completed"
    }
  ],
  "usage": {
    "total_tokens": 4490,
    "output_tokens": 47,
    "input_tokens": 4443
  },
  "credits_consumed": 0.48,
  "status": "completed"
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

### HTTP 429

Превышен лимит – слишком много запросов

**`error`** · объект

**`error.message`** · строка

**`error.type`** · строка

### HTTP 500 · Ошибка

Ошибка сервера.
