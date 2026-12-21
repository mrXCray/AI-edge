---
kind: translation
source_id: kiedeep
source_card: _sources/kiedeep.md
title: "DeepSeek V4.1 Flash (Kie.ai): API ответов, совместимый с OpenAI Responses"
original_title: "DeepSeek V4.1 Flash"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/kiedeep/kiedeep.original.md
original_sha256: 04ba963c06cd33386b270c5a2f1e1f8610a1acdb5beebfc95d24db3160a9e83a
sources:
  - https://docs.kie.ai/market/deepseek-v4-1-flash
tags: [source, api, models]
translator: claude
---

# DeepSeek V4.1 Flash (Kie.ai): API ответов, совместимый с OpenAI Responses

[Оригинал](kiedeep.original.md) · [Источник](../../../_sources/kiedeep.md)

> Примечание переводчика: оригинал — спецификация OpenAPI (YAML), в поле `description` которой лежит основная документация в формате Markdown/MDX. Эта документация переведена ниже как обычный текст; JSON-примеры и имена параметров приведены дословно. Карточки (`<Card>`) и аккордеоны (`<Accordion>`) — вёрстка сайта: заголовки переведены, содержимое сохранено, значки-эмодзи опущены. Описания полей запроса и ответа из схемы переведены в разделе «Описания полей схемы»; сама схема приведена дословно в конце документа.

## OpenAPI Specification

Спецификация: `openapi: 3.0.1`, путь `/openai/v1/responses`, метод `post`, краткое описание (`summary`): DeepSeek V4.1 Flash, идентификатор операции `openai/v1/responses`, сервер `https://api.kie.ai`, авторизация Bearer (`Authorization: Bearer YOUR_API_KEY`).

> **Только чат**
>
> В настоящее время эта модель поддерживает только запросы чата и ещё не адаптирована для использования агентами. Подключение её к агенту может приводить к ошибкам запросов или неожиданным результатам.

> **Обновлено до DeepSeek-V4.1-Flash-1214.** `deepseek-v4-1-flash` теперь обслуживает релиз DeepSeek-V4.1-Flash-1214 (14 декабря 2026 г.). Название модели, эндпоинт и формат запроса не изменились, поэтому существующие интеграции продолжают работать без каких-либо изменений. По данным DeepSeek, новый релиз существенно улучшает результаты на бенчмарках по сравнению с релизом 1017, при сопоставимой с 1017 общей длине вывода.

> API DeepSeek V4.1 Flash — это эндпоинт, совместимый с OpenAI Responses: он принимает простую строку или структурированный массив входных данных, по умолчанию думает глубоко и поддерживает вызов функций, понимание изображений и структурированный вывод JSON.

- **Управление размышлением (Thinking Control).** Глубокое размышление включено по умолчанию, настраивается семью уровнями усилия.
- **Мультимодальный ввод (Multimodal Input).** Поддерживает смешанный ввод текста и изображений в одном сообщении.
- **Инструменты и структурированный вывод (Tools & Structured Output).** Вызов пользовательских функций и ответы, ограниченные форматом JSON.
- **Единый эндпоинт (Unified Endpoint).** Использует единый эндпоинт `/openai/v1/responses`, где `model` равно `deepseek-v4-1-flash`.

## Thinking

Модель **думает по умолчанию**. Отключите это ради более быстрого и дешёвого ответа — `reasoning.effort` и `thinking.type` выполняют одну и ту же работу, поэтому нужен только один из них.

> **Внимание.** `max_output_tokens`, `temperature` и `top_p` в этой модели **не поддерживаются** и не имеют эффекта.

### Как отключить размышление

Эти два варианта эквивалентны:

```json
{ "reasoning": { "effort": "none" } }
```

```json
{ "thinking": { "type": "disabled" } }
```

`thinking.type`: `enabled` (по умолчанию) или `disabled`.

### Уровни усилия

`reasoning.effort` принимает `none`, `minimal`, `low`, `medium`, `high`, `xhigh` и `max`.

`none` отключает размышление (так же, как `thinking.type: "disabled"`). `minimal` оставляет размышление кратким. Выше этого чем выше уровень, тем тщательнее модель думает и тем больше токенов тратит.

## Tools & input

### Вызов функций

Объявите функции, которые модель может вызывать. Поддерживается только тип `function`:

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
          }
        },
        "required": ["location"]
      }
    }
  ],
  "tool_choice": "auto"
}
```

`tool_choice` по умолчанию равен `auto`, если указан `tools`. Используйте `required`, чтобы принудительно вызвать функцию, или `{"type": "function", "name": "..."}`, чтобы закрепить одну конкретную функцию.

### Возврат результата выполнения

Модель отвечает элементом `function_call`. Выполните функцию, затем добавьте в `input` и этот элемент, и свой `function_call_output` — они связываются через `call_id`:

```json
{
  "input": [
    { "role": "user", "content": "What's the weather in Beijing today?" },
    {
      "type": "function_call",
      "call_id": "call_00_xxx",
      "name": "get_current_weather",
      "arguments": "{\"location\":\"Beijing\"}"
    },
    {
      "type": "function_call_output",
      "call_id": "call_00_xxx",
      "output": "Sunny, 25°C"
    }
  ]
}
```

### Понимание изображений

Смешивайте части `input_image` и `input_text` внутри одного сообщения. `image_url` принимает общедоступный URL или строку `data:image/{format};base64,{encoded}`:

```json
{
  "input": [
    {
      "role": "user",
      "content": [
        { "type": "input_image", "image_url": "https://example.com/demo.png" },
        { "type": "input_text", "text": "What is in this image?" }
      ]
    }
  ]
}
```

### Вывод JSON

Задайте `text.format`, чтобы ограничить ответ форматом JSON:

```json
{ "text": { "format": { "type": "json_object" } } }
```

Используйте вместо этого `json_schema`, чтобы проверять ответ по собственной схеме.

## Error handling

Проверяйте тело ответа, а не только HTTP-статус. Ошибки возвращаются либо как `{"code": ..., "msg": "..."}` (например, 401 — неверный ключ API, 402 — недостаточно кредитов, 429 — превышен лимит запросов; при этом HTTP-статус всё равно может быть 200), либо как `{"error": {"type": "...", "message": "..."}}`.

## Описания полей схемы

Перевод полей `description` из схемы запроса и ответа (имена параметров не переводятся):

- `model`: имя целевой модели. Допустимые значения: `deepseek-v4-1-flash`.
- `stream`: при `true` ответы передаются в реальном времени как server-sent events; при `false` полный ответ возвращается сразу после завершения. По умолчанию `true`.
- `input`: может быть строкой либо массивом (минимум 1 элемент); каждый элемент — сообщение, вызов функции или результат вызова функции.
  - `message`: объект сообщения с ролью и содержимым. `type` можно опустить, тогда по умолчанию `message`. `role` — роль автора: инструкции `system` и `developer` имеют приоритет над `user`, а `assistant` несёт предыдущий ответ. `content` — содержимое сообщения: простая строка либо массив частей текста и изображений.
  - `input_text`: текстовая часть; `text` — текстовое содержимое.
  - `input_image`: `image_url` — адрес изображения: общедоступный URL или строка `data:image/{format};base64,{encoded}`; `detail` — точность понимания изображения (`auto`, `low`, `high`, `xhigh`): более высокие значения дают больше деталей, но могут увеличить задержку.
  - `output_text`: ответ ассистента, воспроизводимый в многоходовом диалоге.
  - `function_call`: вызов функции, сделанный моделью на предыдущем ходу; связывается с `function_call_output` через `call_id`. `call_id` — идентификатор вызова: передайте `call_id` из предыдущего вывода без изменений. `name` — имя функции, которую вызвала модель. `arguments` — аргументы функции в виде JSON-строки.
  - `function_call_output`: результат выполнения функции, возвращаемый модели. `call_id` должен совпадать с `call_id` соответствующего `function_call`. `output` — результат выполнения функции в виде текста.
- `instructions`: системные инструкции для модели, вставляются как системное сообщение перед `input`.
- `reasoning`: конфигурация рассуждений модели. `reasoning.effort` — уровень усилия рассуждений: более высокие значения дают более тщательные рассуждения, но могут увеличить задержку. `none` отключает размышление (то же, что `thinking.type: "disabled"`), `minimal` оставляет его кратким. По умолчанию рассуждения включены.
- `thinking`: конфигурация размышления, альтернатива `reasoning.effort` — настраивайте что-то одно, не оба. `thinking.type`: поведение размышления, `enabled` (по умолчанию) или `disabled`.
- `tools`: необязательные инструменты, которые модель может вызывать. Поддерживается только тип `function`. `type` — тип инструмента, всегда `function`. `name` — имя функции, возвращается без изменений, когда модель её вызывает. `description` — что делает функция; помогает модели решить, когда её вызывать. `parameters` — определение параметров функции в виде объекта JSON Schema.
- `tool_choice`: поведение выбора инструмента. Когда в `tools` настроены функции, задайте `auto`, чтобы модель сама решала, когда их вызывать. `required` принудительно вызывает функцию, а объект закрепляет одну конкретную функцию (`type` всегда `function`, `name` — имя функции). Если `tools` отсутствует, по умолчанию `none`. Готовые стратегии: `none`, `auto`, `required`.
- `text.format`: формат, которому должен следовать ответ. `type` — тип формата: `text` возвращает простой текст, `json_object` ограничивает ответ форматом JSON, `json_schema` проверяет его по вашей схеме. `name` — имя схемы, обязательно при `type` равном `json_schema`. `description` — необязательное описание схемы, помогает модели выдать ожидаемый результат. `schema` — схема JSON Schema, которой должен следовать ответ, обязательна при `json_schema`. `strict` — проверять ли ответ строго по схеме; применяется только к `json_schema`.

Ответы:

- `200` — запрос выполнен успешно. Потоковые ответы передаются как Server-Sent Events (SSE) с `Content-Type: text/event-stream`.
  - Стандартный вывод: событие дельты текста `response.output_text.delta` (`data.delta` — приращение текстового содержимого потока; `data.type` — тип события, всегда `response.output_text.delta`); событие завершения `response.completed` (`data.response.output` — полный список элементов вывода, включая рассуждения и сообщение; `data.response.usage` — сведения об использовании токенов, например `input_tokens` и `output_tokens`).
  - Рассуждения: событие дельты сводки рассуждений `response.reasoning_summary_text.delta` (`data.delta` — приращение содержимого сводки рассуждений; `data.type` — всегда `response.reasoning_summary_text.delta`).
  - Вызов функций: событие дельты аргументов вызова функции `response.function_call_arguments.delta` (`data.delta` — приращение строки аргументов; `data.type` — всегда `response.function_call_arguments.delta`); событие завершения `response.completed` (`data.response.output` содержит элемент `function_call` с `call_id`, `name` и `arguments`).
  - Поток завершается событием `response.completed` (при неудаче — `response.failed` или `response.incomplete`).
- `400` — Bad Request: неверные параметры запроса.
- `401` — Unauthorized: неверный или отсутствующий ключ API.
- `429` — Rate Limited: слишком много запросов.
- `500` — ошибка сервера.

## Схема OpenAPI (дословно, начиная с `operationId`)

```yaml
      operationId: openai/v1/responses
      tags:
        - docs/en/Market/Chat  Models/Deepseek
      parameters: []
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                model:
                  type: string
                  description: 'Target model name. Allowed values: `deepseek-v4-1-flash`.'
                  enum:
                    - deepseek-v4-1-flash
                  x-apidog-enum:
                    - value: deepseek-v4-1-flash
                      name: ''
                      description: ''
                  examples:
                    - deepseek-v4-1-flash
                stream:
                  type: boolean
                  description: >-
                    When true, responses stream in real time as server-sent
                    events. When false, the full response is returned at once
                    after completion. Default is true.
                  default: true
                input:
                  oneOf:
                    - type: string
                      description: Input can be a string.
                    - type: array
                      description: >-
                        Input can be an array; each element is a message, a
                        function call, or a function call result.
                      items:
                        oneOf:
                          - type: object
                            title: message
                            description: >-
                              A message object with role and content. `type` may
                              be omitted, in which case it defaults to
                              `message`.
                            properties:
                              type:
                                type: string
                                enum:
                                  - message
                                x-apidog-enum:
                                  - value: message
                                    name: ''
                                    description: ''
                              role:
                                type: string
                                description: >-
                                  The role of the message author. `system` and
                                  `developer` instructions take precedence over
                                  `user`, while `assistant` carries a previous
                                  answer.
                                enum:
                                  - system
                                  - developer
                                  - user
                                  - assistant
                                x-apidog-enum:
                                  - value: system
                                    name: ''
                                    description: ''
                                  - value: developer
                                    name: ''
                                    description: ''
                                  - value: user
                                    name: ''
                                    description: ''
                                  - value: assistant
                                    name: ''
                                    description: ''
                              content:
                                oneOf:
                                  - type: string
                                  - type: array
                                    items:
                                      oneOf:
                                        - type: object
                                          title: input_text
                                          properties:
                                            type:
                                              type: string
                                              enum:
                                                - input_text
                                              x-apidog-enum:
                                                - value: input_text
                                                  name: ''
                                                  description: ''
                                            text:
                                              type: string
                                              description: Text content.
                                          required:
                                            - type
                                            - text
                                          x-apidog-orders:
                                            - type
                                            - text
                                          x-apidog-ignore-properties: []
                                        - type: object
                                          title: input_image
                                          properties:
                                            type:
                                              type: string
                                              enum:
                                                - input_image
                                              x-apidog-enum:
                                                - value: input_image
                                                  name: ''
                                                  description: ''
                                            image_url:
                                              type: string
                                              description: >-
                                                Image address. A publicly reachable URL,
                                                or a
                                                `data:image/{format};base64,{encoded}`
                                                string.
                                            detail:
                                              type: string
                                              description: >-
                                                Image understanding precision. Higher
                                                values provide more detail but may
                                                increase latency.
                                              enum:
                                                - auto
                                                - low
                                                - high
                                                - xhigh
                                              x-apidog-enum:
                                                - value: auto
                                                  name: ''
                                                  description: ''
                                                - value: low
                                                  name: ''
                                                  description: ''
                                                - value: high
                                                  name: ''
                                                  description: ''
                                                - value: xhigh
                                                  name: ''
                                                  description: ''
                                          required:
                                            - type
                                            - image_url
                                          x-apidog-orders:
                                            - type
                                            - image_url
                                            - detail
                                          x-apidog-ignore-properties: []
                                        - type: object
                                          title: output_text
                                          description: >-
                                            An assistant answer replayed in a
                                            multi-turn conversation.
                                          properties:
                                            type:
                                              type: string
                                              enum:
                                                - output_text
                                              x-apidog-enum:
                                                - value: output_text
                                                  name: ''
                                                  description: ''
                                            text:
                                              type: string
                                              description: Text content.
                                          required:
                                            - type
                                            - text
                                          x-apidog-orders:
                                            - type
                                            - text
                                          x-apidog-ignore-properties: []
                                description: >-
                                  Message content. Either a plain string, or an
                                  array of text and image parts.
                            required:
                              - role
                              - content
                            x-apidog-orders:
                              - type
                              - role
                              - content
                            x-apidog-ignore-properties: []
                          - type: object
                            title: function_call
                            description: >-
                              A function call the model made in a previous turn.
                              Paired with `function_call_output` through
                              `call_id`.
                            properties:
                              type:
                                type: string
                                enum:
                                  - function_call
                                x-apidog-enum:
                                  - value: function_call
                                    name: ''
                                    description: ''
                              call_id:
                                type: string
                                description: >-
                                  Call identifier. Pass back the `call_id` from
                                  the previous output verbatim.
                              name:
                                type: string
                                description: Name of the function the model called.
                              arguments:
                                type: string
                                description: Function arguments, as a JSON string.
                            required:
                              - type
                              - call_id
                              - name
                              - arguments
                            x-apidog-orders:
                              - type
                              - call_id
                              - name
                              - arguments
                            x-apidog-ignore-properties: []
                          - type: object
                            title: function_call_output
                            description: >-
                              The result of running a function, returned to the
                              model.
                            properties:
                              type:
                                type: string
                                enum:
                                  - function_call_output
                                x-apidog-enum:
                                  - value: function_call_output
                                    name: ''
                                    description: ''
                              call_id:
                                type: string
                                description: >-
                                  Call identifier. Must match the `call_id` of
                                  the corresponding `function_call`.
                              output:
                                type: string
                                description: Function execution result, as text.
                            required:
                              - type
                              - call_id
                              - output
                            x-apidog-orders:
                              - type
                              - call_id
                              - output
                            x-apidog-ignore-properties: []
                      minItems: 1
                instructions:
                  type: string
                  description: >-
                    System instructions for the model, inserted as a system
                    message ahead of `input`.
                reasoning:
                  type: object
                  description: Reasoning configuration for the model.
                  properties:
                    effort:
                      type: string
                      description: >-
                        Reasoning effort level. Higher values provide more
                        thorough reasoning but may increase latency. `none`
                        turns thinking off (same as `thinking.type:
                        "disabled"`). `minimal` keeps thinking brief. Defaults
                        to reasoning being enabled.
                      enum:
                        - none
                        - minimal
                        - low
                        - medium
                        - high
                        - xhigh
                        - max
                      x-apidog-enum:
                        - value: none
                          name: ''
                          description: ''
                        - value: minimal
                          name: ''
                          description: ''
                        - value: low
                          name: ''
                          description: ''
                        - value: medium
                          name: ''
                          description: ''
                        - value: high
                          name: ''
                          description: ''
                        - value: xhigh
                          name: ''
                          description: ''
                        - value: max
                          name: ''
                          description: ''
                  x-apidog-orders:
                    - effort
                  x-apidog-ignore-properties: []
                thinking:
                  type: object
                  description: >-
                    Thinking configuration. An alternative to `reasoning.effort`
                    — configure either one, not both.
                  properties:
                    type:
                      type: string
                      description: 'Thinking behavior: `enabled` (default) or `disabled`.'
                      enum:
                        - enabled
                        - disabled
                      default: enabled
                      x-apidog-enum:
                        - value: enabled
                          name: ''
                          description: ''
                        - value: disabled
                          name: ''
                          description: ''
                  x-apidog-orders:
                    - type
                  x-apidog-ignore-properties: []
                tools:
                  type: array
                  description: >-
                    Optional tools that the model may call. Only the `function`
                    type is supported.
                  items:
                    type: object
                    properties:
                      type:
                        type: string
                        description: Tool type. Fixed as `function`.
                        enum:
                          - function
                        x-apidog-enum:
                          - value: function
                            name: ''
                            description: ''
                      name:
                        type: string
                        description: >-
                          Function name. Returned verbatim when the model calls
                          it.
                      description:
                        type: string
                        description: >-
                          What the function does. Helps the model decide when to
                          call it.
                      parameters:
                        type: object
                        description: >-
                          Function parameter definition, as a JSON Schema
                          object.
                        properties: {}
                        x-apidog-orders: []
                        x-apidog-ignore-properties: []
                    required:
                      - type
                      - name
                      - parameters
                    x-apidog-orders:
                      - type
                      - name
                      - description
                      - parameters
                    x-apidog-ignore-properties: []
                tool_choice:
                  description: >-
                    Tool selection behavior. When function tools are configured
                    in `tools`, set this to `auto` so the model can decide when
                    to call them. Use `required` to force a call, or an object
                    to pin one specific function. Defaults to `none` when
                    `tools` is absent.
                  oneOf:
                    - type: string
                      description: A preset selection strategy.
                      enum:
                        - none
                        - auto
                        - required
                      x-apidog-enum:
                        - value: none
                          name: ''
                          description: ''
                        - value: auto
                          name: ''
                          description: ''
                        - value: required
                          name: ''
                          description: ''
                    - type: object
                      description: Pin one specific function.
                      properties:
                        type:
                          type: string
                          description: Tool type. Fixed as `function`.
                          enum:
                            - function
                          x-apidog-enum:
                            - value: function
                              name: ''
                              description: ''
                        name:
                          type: string
                          description: >-
                            Function name. Returned verbatim when the model
                            calls it.
                      required:
                        - type
                        - name
                      x-apidog-orders:
                        - type
                        - name
                      x-apidog-ignore-properties: []
                text:
                  type: object
                  description: Output format configuration.
                  properties:
                    format:
                      type: object
                      description: The format the answer must follow.
                      properties:
                        type:
                          type: string
                          description: >-
                            Format type. `text` returns plain text,
                            `json_object` constrains the answer to JSON, and
                            `json_schema` validates it against a schema of your
                            own.
                          enum:
                            - text
                            - json_object
                            - json_schema
                          x-apidog-enum:
                            - value: text
                              name: ''
                              description: ''
                            - value: json_object
                              name: ''
                              description: ''
                            - value: json_schema
                              name: ''
                              description: ''
                        name:
                          type: string
                          description: Schema name. Required when `type` is `json_schema`.
                        description:
                          type: string
                          description: >-
                            Optional description of the schema, to help the
                            model produce the expected output.
                        schema:
                          type: object
                          description: >-
                            The JSON Schema the answer must follow. Required
                            when `type` is `json_schema`.
                          properties: {}
                          x-apidog-orders: []
                          x-apidog-ignore-properties: []
                        strict:
                          type: boolean
                          description: >-
                            Whether to validate the answer strictly against the
                            schema. Only applies to `json_schema`.
                      required:
                        - type
                      x-apidog-orders:
                        - type
                        - name
                        - description
                        - schema
                        - strict
                      x-apidog-ignore-properties: []
                  required:
                    - format
                  x-apidog-orders:
                    - format
                  x-apidog-ignore-properties: []
              required:
                - model
                - input
              x-apidog-orders:
                - model
                - stream
                - input
                - instructions
                - reasoning
                - thinking
                - tools
                - tool_choice
                - text
              x-apidog-ignore-properties: []
            example:
              model: deepseek-v4-1-flash
              stream: false
              input:
                - role: user
                  content:
                    - type: input_text
                      text: What is in this image?
                    - type: input_image
                      image_url: https://example.com/demo.png
      responses:
        '200':
          description: 'Request successful. '
          content:
            text/event-stream:
              schema:
                type: string
                description: >-
                  Streaming responses are sent as Server-Sent Events (SSE) with
                  `Content-Type: text/event-stream`.


                  **Standard output**


                  - **Text delta event**: `event: response.output_text.delta`
                    - `data.delta`: The incremental text content in the stream
                    - `data.type`: Event type, always `response.output_text.delta`
                  - **Completion event**: `event: response.completed`
                    - `data.response.output`: The full list of output items, including reasoning and message
                    - `data.response.usage`: Token usage information, such as `input_tokens` and `output_tokens`

                  **Reasoning**


                  - **Reasoning summary delta event**: `event:
                  response.reasoning_summary_text.delta`
                    - `data.delta`: The incremental reasoning summary content in the stream
                    - `data.type`: Event type, always `response.reasoning_summary_text.delta`

                  **Function Calling**


                  - **Function call arguments delta event**: `event:
                  response.function_call_arguments.delta`
                    - `data.delta`: Incremental string content of the function call arguments
                    - `data.type`: Event type, always `response.function_call_arguments.delta`
                  - **Completion event**: `event: response.completed`
                    - `data.response.output`: Contains a `function_call` item with `call_id`, `name` and `arguments`

                  The stream ends with a response.completed event
                  (response.failed or response.incomplete on failure).
              example: |-
                {
                    "id": "resp_xxx",
                    "object": "response",
                    "created_at": 1790128600,
                    "model": "deepseek-v4-1-flash",
                    "status": "completed",
                    "output": [
                        {
                            "type": "reasoning",
                            "id": "rs_xxx",
                            "status": "completed",
                            "summary": [
                                {
                                    "type": "summary_text",
                                    "text": "The user is asking what is in the image. It shows a cat sitting on a windowsill."
                                }
                            ]
                        },
                        {
                            "type": "message",
                            "id": "msg_xxx",
                            "role": "assistant",
                            "status": "completed",
                            "content": [
                                {
                                    "type": "output_text",
                                    "text": "The image shows a cat sitting on a windowsill.",
                                    "annotations": []
                                }
                            ]
                        }
                    ],
                    "usage": {
                        "input_tokens": 38,
                        "input_tokens_details": {
                            "cached_tokens": 0
                        },
                        "output_tokens": 36,
                        "output_tokens_details": {
                            "reasoning_tokens": 35
                        },
                        "total_tokens": 74
                    },
                    "credits_consumed": 0.01
                }
          headers: {}
          x-apidog-name: ''
        '400':
          description: Bad Request - Invalid request parameters
          content:
            application/json:
              schema:
                type: object
                properties:
                  error:
                    type: object
                    properties:
                      message:
                        type: string
                        examples:
                          - Invalid request parameters
                      type:
                        type: string
                        examples:
                          - invalid_request_error
                      param:
                        type: string
                        nullable: true
                      code:
                        type: string
                        nullable: true
                    x-apidog-orders:
                      - message
                      - type
                      - param
                      - code
                    x-apidog-ignore-properties: []
                x-apidog-orders:
                  - error
                x-apidog-ignore-properties: []
          headers: {}
          x-apidog-name: ''
        '401':
          description: Unauthorized - Invalid or missing API key
          content:
            application/json:
              schema:
                type: object
                properties:
                  error:
                    type: object
                    properties:
                      message:
                        type: string
                        examples:
                          - Invalid or missing API key
                      type:
                        type: string
                        examples:
                          - authentication_error
                      param:
                        type: string
                        nullable: true
                      code:
                        type: string
                        nullable: true
                    x-apidog-orders:
                      - message
                      - type
                      - param
                      - code
                    x-apidog-ignore-properties: []
                x-apidog-orders:
                  - error
                x-apidog-ignore-properties: []
          headers: {}
          x-apidog-name: ''
        '429':
          description: Rate Limited - Too many requests
          content:
            application/json:
              schema:
                type: object
                properties:
                  error:
                    type: object
                    properties:
                      message:
                        type: string
                        examples:
                          - Too many requests
                      type:
                        type: string
                        examples:
                          - rate_limit_error
                      param:
                        type: string
                        nullable: true
                      code:
                        type: string
                        nullable: true
                    x-apidog-orders:
                      - message
                      - type
                      - param
                      - code
                    x-apidog-ignore-properties: []
                x-apidog-orders:
                  - error
                x-apidog-ignore-properties: []
          headers: {}
          x-apidog-name: ''
        '500':
          description: Server error.
          content:
            application/json:
              schema:
                type: object
                properties: {}
                x-apidog-orders: []
                x-apidog-ignore-properties: []
          headers: {}
          x-apidog-name: Error
      security:
        - BearerAuth: []
          x-apidog:
            schemeGroups:
              - id: kn8M4YUlc5i0A0179ezwx
                schemeIds:
                  - BearerAuth
            required: true
            use:
              id: kn8M4YUlc5i0A0179ezwx
            scopes:
              kn8M4YUlc5i0A0179ezwx:
                BearerAuth: []
      x-apidog-folder: docs/en/Market/Chat  Models/Deepseek
      x-apidog-status: released
      x-run-in-apidog: https://app.apidog.com/web/project/1184766/apis/api-44082505-run
components:
  schemas: {}
  securitySchemes:
    BearerAuth:
      type: bearer
      scheme: bearer
      bearerFormat: API Key
      description: >-
        All API requests require a Bearer Token. Add the header `Authorization:
        Bearer YOUR_API_KEY` to authenticate requests.
    BearerAuth1:
      type: bearer
      scheme: bearer
      bearerFormat: API Key
      description: >-
        所有 API 请求都需要 Bearer Token。请在请求头中添加 `Authorization: Bearer YOUR_API_KEY`
        进行身份验证。
servers:
  - url: https://api.kie.ai
    description: 正式环境
security:
  - BearerAuth: []
    x-apidog:
      schemeGroups:
        - id: kn8M4YUlc5i0A0179ezwx
          schemeIds:
            - BearerAuth
      required: true
      use:
        id: kn8M4YUlc5i0A0179ezwx
      scopes:
        kn8M4YUlc5i0A0179ezwx:
          BearerAuth: []

```
