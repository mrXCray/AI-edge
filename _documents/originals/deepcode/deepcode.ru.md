---
kind: translation
source_id: deepcode
source_card: _sources/deepcode.md
title: "deepseek-recipe · Журнал изменений 0.2.0"
original_title: "deepseek-recipe · Changelog 0.2.0"
date: '2026-10-20'
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/deepcode/deepcode.original.md
original_sha256: 3b3a229b51db676359a8d0a8b92056e050825ae7cbb17aa98bfac5d7fcd101f3
sources:
  - https://github.com/deepseek-ai/deepseek-recipe/blob/935817c66f5d6e64838f419692545f06787e485f/CHANGELOG.md
tags: [source, api, models]
translator: claude
---

# deepseek-recipe · Журнал изменений 0.2.0

[Оригинал](deepcode.original.md) · [Источник](../../../_sources/deepcode.md)

В этом файле перечислены изменения в Rust-крейтах и в Python-дистрибутиве `deepseek-recipe`. Все крейты и дистрибутив имеют общую версию. Формат следует [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), а версии — [Semantic Versioning](https://semver.org/): до 1.0 новая минорная версия может содержать несовместимые изменения.

## Unreleased

## 0.2.0 - 2026-10-20

Этот релиз меняет публичный API каждого крейта и Python-пакета. В разделе [Migrating from 0.1](#migrating-from-01) перечислены переименованные и удалённые элементы.

### Added

- **Версии модели.** Конвертация определяет `ModelVersion` (V4 или V4.1) по имени `model` в запросе через `ConversionOptions::model_versions_by_name`. По умолчанию это `DeepSeek-V4-Pro` и `DeepSeek-V4.1-Flash`; `with_model_alias` и `with_model_versions_by_name` регистрируют другие имена. `ConversationRequest::model_version` возвращает результат. V4 не принимает изображения (`ModelVersion::supports_image`): конвертация заменяет каждое изображение в запросе для V4 текстом `[Unsupported Image]`. Python: `ConversionOptions.model_versions_by_name`, `with_model_alias` и `with_model_versions_by_name`.
- **Значения сэмплирования по версии модели.** Конвертация вычисляет `temperature` и `top_p`, а не передаёт их как есть. `temperature` равна 1.0 в режиме thinking, а в остальных случаях — запрошенному значению или 1.0. `top_p` определяется через `ModelVersion::resolve_top_p`: в режиме thinking V4.1 поднимает его минимум до 0.95, а V4 использует 0.95 при наличии инструментов и 1.0 без них; вне режима thinking V4.1 использует 1.0, а V4 — запрошенное значение.
- **Логарифмические вероятности.** Конвертация отображает `logprobs` и `top_logprobs` из Chat Completions и `top_logprobs` из Responses в `InferenceOptions`. Вызывающая сторона передаёт значения бэкенда в `InferenceChunk::Tokens`, а адаптеры Chat Completions и Responses их возвращают. `OutputChunk::Content` и `OutputChunk::Reasoning` несут их как `logprobs`.
- **Подсчёт токенов рассуждений.** `CompletionUsage::reasoning_tokens`: в режиме thinking обработчик потока с подключённым токенизатором считает токены содержимого рассуждений, а Chat Completions и Responses сообщают это число.
- **Структурированный вывод.** `ResponseFormat::JsonSchema` и `ResponseFormat::Regex`. Конвертация проверяет `response_format` в Chat Completions или `text.format` в Responses типа `json_schema` (версия 0.1 принимала и игнорировала их), а при рендеринге схема записывается в промпт. Формат ответа `regex` в Chat Completions передаётся как `ResponseFormat::Regex`.
- **Явные специальные токены.** Новый крейт `deepseek-recipe-macros` предоставляет макрос `prompt!`, а `deepseek-recipe-core` предоставляет `Prompt`. `RenderedPrompt::special_ranges` фиксирует байтовые диапазоны явных специальных токенов, а `PromptTokenizer` кодирует как специальные токены только эти диапазоны. За исключением grounding-токенов в содержимом ассистента и его рассуждениях, запись специального токена в тексте сообщения кодируется как обычный текст.
- **Продолжение префикса.** Последнее сообщение ассистента в Chat Completions с `prefix: true` продолжается, а не начинает новый ход ассистента. `InputMessage::Assistant` получает `prefix`. Python: аргумент `prefix` у `AssistantMessage`.
- **Отложенная загрузка инструментов и поиск инструментов.** V4.1 поддерживает отложенную загрузку инструментов в Messages и выполняемый на стороне клиента `tool_search` в Responses. `ToolDefinition` получает `defer_loading`, а `InputMessage::System` — `tools`. Python: `ToolDefinition.defer_loading` и `SystemMessage.tools`.
- **Изображения в системных сообщениях.** V4.1 принимает изображения в системных сообщениях. `InputMessage::System` получает `image_sources`. Python: аргументы `image_sources` и `image_token` у `SystemMessage`.
- **Фильтрация адресов изображений.** `DestinationFilter` и `ReqwestImageFetcher::with_destination_filter` проверяют хост URL, каждый разрешённый адрес и каждую цель перенаправления. Отклонённый адрес приводит к ошибке `ImageError::DestinationRejected`. Python: `ReqwestImageFetcher.with_destination_filter`.
- **Параметры запроса в ответах.** Конвертация сохраняет в `ConversationRequest::response_options` включение статистики использования, типы выходных данных инструментов, сопоставления пространств имён и возвращаемые в ответе параметры запроса. `ProtocolRequest::chunk_generator` применяет их при создании генератора. Python: методы `chunk_generator` типов запросов.
- **Верхние границы max tokens.** `ConversionOptions::thinking_max_tokens_upper_bound` и `ConversionOptions::non_thinking_max_tokens_upper_bound`, задаваемые соответствующими методами `with_*`: наибольшее допустимое `max_tokens` в режиме thinking и вне него; оба по умолчанию равны `DEFAULT_MAX_TOKENS_UPPER_BOUND` (393216). `resolve_max_tokens_upper_bound` выбирает границу для режима thinking данного запроса; Messages понижает большее значение до этой границы, а Chat Completions и Responses отклоняют его. Python: соответствующие именованные аргументы, свойства и методы `with_*` у `ConversionOptions`.
- **Ограничения вывода.** `InferenceOptions::output_constraint` содержит `OutputConstraint`, которое обеспечивало бы ограниченное декодирование. Запрос с инструментами и выбором инструмента, отличным от `none`, получает `ToolCalls`, где перечислены инструменты и указано, обязателен ли вызов. В остальных случаях формат ответа JSON object или JSON Schema даёт `Json`, а формат regex — `Regex`. `OutputConstraint::kind` возвращает `json`, `regex`, `tool_call` или `tool_call_required`, а `OutputConstraint::schema` — текст ограничения. Применять ли ограничение на бэкенде, решает вызывающая сторона. Python: `OutputConstraint` и `InferenceOptions.output_constraint`.
- `ConversationRequest::resolve_max_tokens`: после того как вызывающая сторона закодирует промпт, метод определяет `max_tokens` для отправки по числу токенов промпта и заданному вызывающей стороной лимиту контекста. Запрос без `max_tokens` получает 8192 вне режима thinking, 65536 в режиме thinking и 131072 в режиме thinking с усилием `max` (`DEFAULT_NON_THINKING_MAX_TOKENS`, `DEFAULT_THINKING_MAX_TOKENS`, `DEFAULT_MAX_EFFORT_MAX_TOKENS`), урезанное до контекста, оставшегося после промпта. Если промпт и запрошенное `max_tokens` вместе превышают лимит контекста, возвращается ошибка `400 Bad Request` с сообщением, совпадающим с API DeepSeek: `This model's maximum context length is {context_limit} tokens. ...`. Python: `ConversationRequest.resolve_max_tokens`.
- `SpecialToken` называет grounding-токены (`Ref`, `RefEnd`, `Box`, `BoxEnd`, `Point`, `PointEnd`, `Polygon`, `PolygonEnd`), поэтому отображение `SpecialTokens` может переопределить их написание; в `SpecialTokensMap` для каждого есть поле. Крейт кодирования перечисляет их как специальные токены ассистента, которые рендеринг вставляет из содержимого ассистента и содержимого рассуждений. Python: соответствующие члены `SpecialToken` и именованные аргументы `SpecialTokens`.
- `deepseek_recipe_core::multimodal::UNSUPPORTED_IMAGE_ERROR_MESSAGE`: текст ошибки о неподдерживаемом изображении.
- Общие типы запросов `RequestReasoningEffort` и `ThinkingType`.
- Типы схем запросов: `MessagesMetadata` проверяет `metadata`, `MessagesTool` различает клиентские и серверные инструменты (`MessagesServerTool`), а `ResponsesWebSearchTool` десериализует и проверяет `search_context_size` и `user_location` инструмента `web_search` или `web_search_2025_08_26`.
- Python: перечисление `ModelVersion`, конструктор `ResponsesEcho` с геттерами только для чтения, аргументы `response_schema` и `response_regex` у `Conversation`, аргумент `image_token` у `UserMessage` и `ToolMessage`, необязательный `tool_call_id` у `ToolMessage` и свойство `model` у протокольных запросов, доступное до `convert`.

### Changed

- Конвертация отклоняет запрос, у которого `model` не является ключом `ConversionOptions::model_versions_by_name`. Любое дополнительное имя, например `deepseek-flash`, регистрируется через `with_model_alias`.
- Сообщения об ошибках валидации и порядок проверок соответствуют API DeepSeek.
- Элемент рассуждений в Responses без текста ничего не добавляет в диалог; `encrypted_content` принимается и игнорируется.
- V4.1 сохраняет сообщения `system` из Messages и `developer` из Responses как системные сообщения.
- Блоки документов в Messages требуют объект `source`. Текст о неподдерживаемом содержимом включает тип носителя (media type).
- Полный ответ Chat Completions нумерует свои `tool_calls` через `index` (`ChatCompletionIndexedToolCall`), как это делают потоковые дельты.
- `StreamProcessor::with_tokenizer` принимает `StreamTokenizer`. Помимо `decode_ids`, у трейта есть необязательные методы `id_to_token` (для логарифмических вероятностей), `count_tokens` (для подсчёта токенов рассуждений) и `is_special_token` (для сопоставления маркеров).
- `PromptTokenizer` кодирует области простого текста промпта одним пакетом через `Tokenizer::encode_batch_fast`, а не по одной области. Крейт `tokenizers` кодирует пакет параллельно, если его переменная окружения `TOKENIZERS_PARALLELISM` не отключает параллелизм.
- Конвертация отклоняет запрос, смешивающий строгие и нестрогие инструменты, и запрос, который задаёт формат ответа вместе со строгими инструментами, если только выбор инструмента не равен `none`.
- При вводе токенами обработчик потока декодирует каждый специальный токен как отдельный фрагмент. Разбор вывода сопоставляет завершающий токен thinking (по умолчанию `</think>`) и токен DSML внутри тегов DSML только с декодированными специальными токенами; тот же текст, записанный обычными токенами, считается содержимым. Логарифмические вероятности этих специальных токенов сообщаются вместе с маркером, а не с окружающим содержимым. Текстовые фрагменты по-прежнему сопоставляют маркеры по написанию.
- Python-дистрибутив берёт версию из Cargo-пакета, поэтому `deepseek_recipe.__version__` совпадает с установленным дистрибутивом.

### Removed

- `InferenceChunk::Token`. Вместо него отправляйте один фрагмент `InferenceChunk::Tokens`.
- Поле `arguments` у `OutputChunk::ToolCall`, теперь `ToolCallNamed`. Аргументы приходят во фрагментах `ToolCallArgumentsDelta`.
- Модули `util` в `deepseek-recipe` и `deepseek-recipe-core`, а также публичный модуль `state_machine` и тип `StreamDecoder` в `deepseek-recipe`. Разбор вывода и декодирование токенов теперь внутренние для `StreamProcessor`; `ParsingOptions` и `ThinkingInitialStage` остаются публичными в `stream`.
- Перечисления усилия рассуждений и типа thinking для каждого протокола, замененные на `RequestReasoningEffort` и `ThinkingType`.
- `MessagesContentBlock::ToolReference`. Запрос Messages может содержать ссылку на инструмент только в `tool_result.content` или `tool_addition.tool`.
- Публичные конструкторы `ChatCompletionChunkGenerator` и `ResponsesChunkGenerator`. Используйте `ProtocolRequest::chunk_generator` с конвертированным запросом. Python: используйте метод `chunk_generator` типа запроса.
- `ChatCompletionRequest::include_usage`, `ChatCompletionChunkGenerator::with_include_usage`, `ResponsesRequest::custom_tool_names` и `ResponsesChunkGenerator::with_custom_tool_names`, включая их аналоги в Python.
- `InferenceOptions::thinking_budget_tokens` и `InferenceOptions::disable_parallel_tool_use`. Конвертация принимает и игнорирует `thinking.budget_tokens` и `disable_parallel_tool_use` из Messages и `parallel_tool_calls` из Chat Completions, как это делает API DeepSeek. Python: свойства `thinking_budget_tokens` и `disable_parallel_tool_use` у `InferenceOptions`.
- Python: `InferenceChunk.token()` и `InferenceChunk.token_id`.

### Migrating from 0.1

#### Rust

| 0.1 | 0.2 |
| --- | --- |
| `ConversationRequest::new(conversation)` | `ConversationRequest::new(conversation, model_version)` |
| `ConversationRequest::model` | `ConversationRequest::model_version`; the model name stays on the protocol request |
| `ChatCompletionChunkGenerator::new(...)`, `ResponsesChunkGenerator::new(...)` | `ChatCompletionRequest::chunk_generator(&converted, id, model)`, `ResponsesRequest::chunk_generator(&converted, id, model)` |
| `ConversionError::into_response` | `ConversionError::into_error_response` |
| `StreamProcessor::process` | `StreamProcessor::into_protocol_stream` |
| `TokenizerDecoder` | `StreamTokenizer` |
| `InferenceChunk::Text { content, content_tokens }` | `InferenceChunk::Text { content, token_count }` |
| `InferenceChunk::Token { token_id }` | `InferenceChunk::Tokens { token_ids: vec\![token_id], logprobs: None }` |
| `OutputChunk::Start { usage }` | `OutputChunk::Start { prompt_usage }` |
| `OutputChunk::Raw { content }` | `OutputChunk::Content { content, logprobs }` |
| `OutputChunk::Reasoning { content }` | `OutputChunk::Reasoning { content, logprobs }` |
| `OutputChunk::ToolCall { tool_name, arguments }` | `OutputChunk::ToolCallNamed { tool_name }` |
| `OutputChunk::ToolArgumentsDelta { content }` | `OutputChunk::ToolCallArgumentsDelta { arguments }` |
| `OutputChunk::Finish { reason, usage, .. }` | `OutputChunk::Finish { finish_reason, completion_usage, .. }` |
| `ParsingOptions::reasoning_initial_stage: Option<ReasoningStage>` | `ParsingOptions::thinking_initial_stage: Option<ThinkingInitialStage>` |
| `ParsingOptions::tool_call_initial_stage` | `ParsingOptions::starts_in_tool_calls` |
| `ReasoningStage::start_from_reasoning` | `ThinkingInitialStage::starts_in_reasoning` |
| `ReasoningContentBehavior::Ignore` | `ReasoningContentBehavior::FillEmpty` |
| `WebSearchBehavior::Ignore` | `WebSearchBehavior::Drop` |
| `util::append_delta::AppendDelta` | `response::Accumulate` |
| `util::json_formatter` | `deepseek_recipe_core::json` |
| `ImageTokenSpec::calc_token_len` | `ImageTokenSpec::calc_token_count` |
| `ImageTokenSpec::max_n_token` | `ImageTokenSpec::max_token_count` |
| `MessagesReasoningEffort`, `ChatCompletionReasoningEffort`, `ResponsesReasoningEffort` | `RequestReasoningEffort` |
| `MessagesThinkingType`, `ChatCompletionThinkingType` | `ThinkingType` |
| `MessagesTextOrTextBlocks`, `MessagesTextBlock` | `MessagesSystemContent`, `MessagesSystemBlock` |
| `MessagesTool { name, description, input_schema, kind }` | `MessagesTool::Client { name, description, input_schema, defer_loading }`, `MessagesTool::Server(MessagesServerTool)` |
| `MessagesResponseContent`, `MessagesDelta`, `MessagesStopInfo` | `MessagesResponseContentBlock`, `MessagesContentBlockDelta`, `MessagesMessageDelta` |
| `ChatCompletionToolChoiceMode`, `ChatCompletionNamedToolChoice` | variants of `ChatCompletionToolChoiceOption` |
| `ResponsesToolChoiceMode` | variants of `ResponsesToolChoice` |

#### Python

| 0.1 | 0.2 |
| --- | --- |
| `ConversationRequest(conversation)` | `ConversationRequest(conversation, model_version)` |
| `ConversationRequest.model` | `ConversationRequest.model_version`; read the name from the protocol request's `model` before `convert` |
| `ChatCompletionChunkGenerator(...)`, `ResponsesChunkGenerator(...)` | `ChatCompletionRequest.chunk_generator(converted, id, model)`, `ResponsesRequest.chunk_generator(converted, id, model)` |
| `*Response.append(chunk)` | `*Response.accumulate(chunk)` |
| `*Response.chunk_event_type(chunk)` | `*Response.sse_event_name(chunk)` |
| `*Response.done_message()` | `*Response.sse_done_data()` |
| `InferenceChunk.text(text, content_tokens)` | `InferenceChunk.text(content, token_count)` |
| `InferenceChunk.content_tokens` | `InferenceChunk.token_count` |
| `InferenceChunk.token(token_id)` | `InferenceChunk.tokens([token_id])` |
| `ReasoningStage` | `ThinkingInitialStage` |
| `ReasoningStage.start_from_reasoning` | `ThinkingInitialStage.starts_in_reasoning` |
| model version strings such as `"DeepSeek-V4-Pro"` | `ModelVersion.DeepseekV4Pro`, `ModelVersion.DeepseekV41Flash` |

## 0.1.0 - 2026-09-10

Первый релиз: конвертация запросов Messages, Chat Completions и Responses в общий диалог, рендеринг промптов DeepSeek V4 и V4.1, загрузка и предварительная обработка изображений, потоковый разбор вывода в протокольные ответы и Python-дистрибутив `deepseek-recipe`.
