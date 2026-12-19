[Original](https://docs.kie.ai/market/gemini/gemini-4-neon.md)

# Gemini 4 Neon

## OpenAPI Specification

```yaml
openapi: 3.0.1
info:
  title: ''
  description: ''
  version: 1.0.0
paths:
  /gemini/v1/models/gemini-4-neon:streamGenerateContent:
    post:
      summary: Gemini 4 Neon
      deprecated: false
      description: >
        :::warning

        **⚠️ Chat only**


        This model currently supports chat requests only and has not yet been
        adapted for agent use. Connecting it to an agent may cause request
        errors or unexpected results.

        :::


        Gemini 4 Neon sits between Hydrogen and Carbon for high-frequency
        complex work (coding, analysis, research). Context window: 1,048,576
        tokens (shared across input, thinking, and output). Default
        `maxOutputTokens` is 65,536; thinking counts toward this budget.
        Thinking level defaults to `high` (`low` / `medium` / `high` / `xhigh`).
        `minimal` is ignored. `temperature`, `topP`, and `topK` have no effect
        on Gemini 4.




        ### Streaming Support


        The Gemini endpoint returns streaming results from
        `streamGenerateContent`. Function calling results appear in
        `candidates[].content.parts[].functionCall`.


        **Streaming Response Format:**

        - Content-Type: text/event-stream. The last data chunk carries
        usageMetadata and credits_consumed, followed by data: [DONE].

        - Function calls are returned in `parts[].functionCall`

        - Thinking output may be reflected through `thoughtSignature` and usage
        information


        ### Features


        - Standard chat with `contents`.

        - Enable web search with `googleSearch`.

        - Function calling with `functionDeclarations`.

        - Control thinking with `generationConfig.thinkingConfig`.


        ### Request Notes


        - Use `contents` as the primary input field.

        - Use `tools.googleSearch` to enable Google Search.

        - Use `tools.functionDeclarations` to define callable functions.

        - Use `generationConfig.thinkingConfig` to control thought output and
        thinking level.


        ### Authentication


        Send your API key in the request header as `Authorization: Bearer
        YOUR_API_KEY`.


        ### Error Responses


        Errors are returned with HTTP 200 and a JSON body {"code": <int>, "msg":
        "<reason>"}. Check code (200 = success) before reading
        choices/candidates.
      operationId: gemini-4-neon
      tags:
        - docs/en/Market/Chat  Models/Gemini
      parameters: []
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                contents:
                  type: array
                  description: Gemini conversation input array.
                  items:
                    type: object
                    properties:
                      role:
                        type: string
                        enum:
                          - user
                          - model
                        description: Content role.
                        examples:
                          - user
                      parts:
                        type: array
                        description: >-
                          Content parts array. You can pass text, inline_data,
                          or other supported types. Up to 10 files are
                          supported; more than 10 files will cause an error.
                        items:
                          oneOf:
                            - type: object
                              properties:
                                text:
                                  type: string
                                  description: Text input.
                                  examples:
                                    - What is the weather in Beijing today?
                              x-apidog-orders:
                                - text
                            - type: object
                              properties:
                                inline_data:
                                  type: object
                                  description: Inline binary data.
                                  properties:
                                    mime_type:
                                      type: string
                                      examples:
                                        - image/jpeg
                                    data:
                                      type: string
                                      description: Base64 data.
                                  x-apidog-orders:
                                    - mime_type
                                    - data
                              x-apidog-orders:
                                - inline_data
                            - type: object
                              properties:
                                file_data:
                                  type: object
                                  properties:
                                    mime_type:
                                      type: string
                                      description: File mime type
                                    file_uri:
                                      type: string
                                  x-apidog-orders:
                                    - mime_type
                                    - file_uri
                              x-apidog-orders:
                                - file_data
                    required:
                      - role
                      - parts
                    x-apidog-orders:
                      - role
                      - parts
                  minItems: 1
                tools:
                  type: array
                  description: >-
                    Optional Gemini tool configuration. Supports googleSearch
                    and functionDeclarations.
                  items:
                    oneOf:
                      - type: object
                        properties:
                          googleSearch:
                            type: object
                            description: Google Search grounding tool.
                            additionalProperties: false
                            x-apidog-orders: []
                        x-apidog-orders:
                          - googleSearch
                      - type: object
                        properties:
                          functionDeclarations:
                            type: array
                            description: Function declaration list.
                            items:
                              type: object
                              properties:
                                name:
                                  type: string
                                  description: Function name.
                                  examples:
                                    - get_weather_forecast
                                description:
                                  type: string
                                  description: Function description.
                                  examples:
                                    - >-
                                      Get the weather forecast for a given
                                      location
                                parameters:
                                  type: object
                                  description: Function parameter schema.
                                  properties:
                                    type:
                                      type: string
                                      examples:
                                        - OBJECT
                                    properties:
                                      type: object
                                      additionalProperties: true
                                      x-apidog-orders: []
                                    required:
                                      type: array
                                      items:
                                        type: string
                                  x-apidog-orders:
                                    - type
                                    - properties
                                    - required
                                  examples:
                                    - type: OBJECT
                                      properties:
                                        location:
                                          type: STRING
                                          description: The city name, e.g. Beijing
                                      required:
                                        - location
                              required:
                                - name
                                - description
                                - parameters
                              x-apidog-orders:
                                - name
                                - description
                                - parameters
                        x-apidog-orders:
                          - functionDeclarations
                generationConfig:
                  type: object
                  description: Generation configuration.
                  properties:
                    thinkingConfig:
                      type: object
                      description: Thinking configuration.
                      properties:
                        includeThoughts:
                          type: boolean
                          description: Whether to include thought output.
                          examples:
                            - true
                        thinkingLevel:
                          type: string
                          enum:
                            - low
                            - medium
                            - high
                            - xhigh
                          description: >-
                            Thinking level. Options: low / medium / high /
                            xhigh. Default: high.
                          examples:
                            - high
                          default: high
                          x-apidog-enum:
                            - value: low
                              name: Low
                              description: ''
                            - value: medium
                              name: Medium
                              description: ''
                            - value: high
                              name: High
                              description: ''
                            - value: xhigh
                              name: Extra high
                              description: ''
                      x-apidog-orders:
                        - includeThoughts
                        - thinkingLevel
                  x-apidog-orders:
                    - thinkingConfig
                stream:
                  type: boolean
                  description: If set to true, the response is returned as stream chunks.
                  default: true
              required:
                - contents
              x-apidog-orders:
                - stream
                - contents
                - tools
                - generationConfig
              examples:
                - stream: true
                  contents:
                    - role: user
                      parts:
                        - text: What is the weather in Beijing today?
                  tools:
                    - functionDeclarations:
                        - name: get_weather_forecast
                          description: Get the weather forecast for a given location
                          parameters:
                            type: OBJECT
                            properties:
                              location:
                                type: STRING
                                description: The city name, e.g. Beijing
                            required:
                              - location
                  generationConfig:
                    thinkingConfig:
                      includeThoughts: true
                      thinkingLevel: high
            example:
              stream: true
              contents:
                - role: user
                  parts:
                    - text: What is the weather in Beijing today?
              tools:
                - functionDeclarations:
                    - name: get_weather_forecast
                      description: Get the weather forecast for a given location
                      parameters:
                        type: OBJECT
                        properties:
                          location:
                            type: STRING
                            description: The city name, e.g. Beijing
                        required:
                          - location
              generationConfig:
                thinkingConfig:
                  includeThoughts: true
                  thinkingLevel: high
      responses:
        '200':
          description: Request successful.
          content:
            application/json:
              schema:
                type: object
                properties:
                  candidates:
                    type: array
                    description: Candidate results
                    items:
                      type: object
                      properties:
                        content:
                          type: object
                          properties:
                            role:
                              type: string
                              examples:
                                - model
                            parts:
                              type: array
                              items:
                                type: object
                                properties:
                                  functionCall:
                                    type: object
                                    description: Function call payload
                                    properties:
                                      args:
                                        type: object
                                        description: Function arguments
                                        additionalProperties: true
                                        x-apidog-orders: []
                                        properties: {}
                                      name:
                                        type: string
                                        description: Function name
                                        examples:
                                          - get_weather_forecast
                                      id:
                                        type: string
                                        description: Function call identifier
                                        examples:
                                          - gp737npz
                                    x-apidog-orders:
                                      - args
                                      - name
                                      - id
                                  thoughtSignature:
                                    type: string
                                    description: Thought signature
                                    examples:
                                      - Es8CCswCAb4example
                                  text:
                                    type: string
                                    description: Text output
                                x-apidog-orders:
                                  - functionCall
                                  - thoughtSignature
                                  - text
                          x-apidog-orders:
                            - role
                            - parts
                        finishReason:
                          type: string
                          description: Candidate finish reason
                          examples:
                            - STOP
                      x-apidog-orders:
                        - content
                        - finishReason
                  modelVersion:
                    type: string
                    description: Returned model version. May be absent.
                    examples:
                      - gemini-4-neon
                  usageMetadata:
                    type: object
                    description: Token usage metadata
                    properties:
                      candidatesTokenCount:
                        type: integer
                        examples:
                          - 18
                      thinkingTokenCount:
                        type: integer
                        examples:
                          - 55
                      totalTokenCount:
                        type: integer
                        examples:
                          - 325
                      promptTokenCount:
                        type: integer
                        examples:
                          - 252
                    x-apidog-orders:
                      - candidatesTokenCount
                      - thinkingTokenCount
                      - totalTokenCount
                      - promptTokenCount
                  credits_consumed:
                    type: number
                    description: Credits consumed by this request
                    examples:
                      - 0.01
                x-apidog-orders:
                  - candidates
                  - modelVersion
                  - usageMetadata
                  - credits_consumed
          headers: {}
          x-apidog-name: ''
      security: []
      x-apidog-folder: docs/en/Market/Chat  Models/Gemini
      x-apidog-status: released
      x-run-in-apidog: https://app.apidog.com/web/project/1184766/apis/api-47243420-run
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
