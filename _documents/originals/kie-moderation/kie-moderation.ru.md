---
kind: translation
source_id: kie-moderation
source_card: _sources/kie-moderation.md
title: "KIE NSFW Moderation (Kie.ai): проверка текста и изображений"
original_title: "KIE NSFW Moderation"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/kie-moderation/kie-moderation.original.md
original_sha256: 0b041267d52d1fccdc566e28cb756bd358c9a5178d0dc3c03d7bd9b7c8e4b04c
sources:
  - https://docs.kie.ai/market/kie/nsfw-moderation
tags: [source, api, nsfw]
translator: claude
---

# KIE NSFW Moderation (Kie.ai): проверка текста и изображений

[Оригинал](kie-moderation.original.md) · [Источник](../../../_sources/kie-moderation.md)

> Примечание переводчика: оригинал — спецификация OpenAPI (YAML), внутри которой поле `description` содержит основную документацию в Markdown. Эта документация переведена ниже как обычный текст; JSON-примеры, схемы запроса и ответа, имена параметров и значения приведены дословно. Блоки `<Card>` / `<CardGroup>` — служебная вёрстка сайта, переведены только подписи.

## OpenAPI Specification

Спецификация: `openapi: 3.0.1`, путь `/api/v1/jobs/createTask`, метод `post`, краткое описание (`summary`): KIE NSFW Moderation. Полный текст схемы приведён дословно в конце документа.

### Описание операции

Проверяйте текст, одно изображение или и то, и другое одним запросом с помощью KIE NSFW Moderation и получайте вердикт `pass` или `block` по сексуальному контенту на уровне `adult`, `social` или `strict`. Каждый результат также содержит уровень NSFW и отдельные сведения по тексту и по изображению. Модель задаётся параметром `model=kie/nsfw-moderation`. Попробовать онлайн и посмотреть цены можно на [странице API KIE NSFW Moderation](https://kie.ai/nsfw-moderation).

## Input

- Передайте `text`, `image_url` или оба параметра. Если отправлены оба, они проверяются вместе одной проверкой.
- `text` принимает до 12 000 символов на любом языке.
- `image_url`: одно изображение на запрос, в виде публично доступного для скачивания URL, до 20 МБ и 50 мегапикселей, в формате JPG, PNG, WEBP или GIF. URL должен скачиваться без входа в систему.
- Для анимированных изображений, например GIF, проверяется первый кадр. Чтобы проверить другие кадры, извлеките их и отправьте каждый как отдельное изображение.
- Размер изображения и число пикселей проверяются после его скачивания, поэтому изображение, превышающее эти лимиты, не отклоняется при отправке; вместо этого задача завершается ошибкой и не тарифицируется.
- При отправке большого числа запросов ограничьте количество одновременно выполняемых и повторяйте задачи, завершившиеся ошибкой из-за занятости сервиса.

## Choosing a scene

- `adult`: разрешает контент для взрослых и блокирует обнаруженный сексуальный контент с участием несовершеннолетних.
- `social` (по умолчанию, используется, если `scene` не указан): блокирует наготу и откровенный контент и, как правило, разрешает контент, который лишь намекает.
- `strict`: блокирует всё, что выше уровня `none`, включая намекающий контент.

Обнаруженный сексуальный контент с участием несовершеннолетних блокируется в любой сцене.

## Checking a video

Извлеките кадры (рекомендуем 1 кадр в секунду), отправьте каждый кадр как изображение и ориентируйтесь на самый строгий результат: если хотя бы один кадр вернул `block`, считайте `block` всё видео. Каждый кадр тарифицируется как один запрос.

## Result format

При успешном выполнении задачи [Get Task Details](https://docs.kie.ai/market/common/get-task-detail) возвращает `resultJson` в виде JSON-строки с единственным `resultObject`, содержащим вердикт и подробности. Поля `resultUrls` и файла результата нет.

Пример успешной проверки текста и изображения:

```json

{
  "code": 200,
  "msg": "success",
  "data": {
    "taskId": "47648663d55ecc9cdbe8862e636f0856",
    "model": "kie/nsfw-moderation",
    "state": "success",
    "param": "{\"input\":\"{\\\"image_url\\\":\\\"https://static.aiquickdraw.com/tools/example/1795425260037_VHMjTFwE.jpg\\\",\\\"text\\\":\\\"A golden retriever leaping to catch a red frisbee in a sunny city park, a picnic blanket and a small wooden sign reading KIE in the background, warm afternoon light, photorealistic\\\",\\\"scene\\\":\\\"social\\\"}\",\"model\":\"kie/nsfw-moderation\"}",
    "resultJson": "{\"resultObject\":{\"model_version\":\"nsfw-2026-11-20j\",\"code\":200,\"reasons\":[],\"other_categories\":[],\"suggestion\":\"pass\",\"created_at\":\"2026-11-23T09:45:39Z\",\"task_id\":\"5e900869a9e1797ca6702dd4\",\"details\":{\"image\":{\"unsafe_score\":0.0005,\"categories\":[],\"faces\":[],\"nsfw_level\":\"none\",\"drawn_score\":0.0001,\"nsfw_scores\":{\"high\":0.0001,\"low\":0.0003,\"medium\":0.0003},\"image_type\":\"realistic\"},\"text\":{\"age_signals\":[],\"unsafe_score\":0.0005,\"categories\":[],\"nsfw_level\":\"none\"}},\"nsfw_level\":\"none\",\"minor_risk\":0.0,\"status\":\"succeeded\",\"image_type\":\"realistic\"}}",
    "failCode": null,
    "failMsg": null,
    "costTime": 0,
    "completeTime": 1795427140649,
    "createTime": 1795427139728
  }
}

```

Поля `resultObject`:

- `suggestion`: вердикт, `pass` или `block`. Стройте свою логику на этом поле.
- `nsfw_level`: более высокий из уровней текста и изображения: `none`, `low` (намекающий), `medium` (нагота) или `high` (откровенный).
- `minor_risk`: оценка риска сексуального контента с участием несовершеннолетних, от 0 до 1.
- `image_type`: `realistic` или `drawn`. Присутствует, если отправлено изображение.
- `reasons`: короткие английские фразы, объясняющие решение, связанное с несовершеннолетними, для диагностики.
- `other_categories`: вредоносные категории, кроме сексуального контента, например насилие или оружие, приводятся для справки. Они не влияют на `suggestion`; если их нужно блокировать, обрабатывайте их самостоятельно на основе этого поля.
- `details.text` (если отправлен `text`): `nsfw_level` (`none` или `high`), `unsafe_score` (от 0 до 1), `categories` и `age_signals` (связанные с возрастом несовершеннолетних слова, найденные в тексте).
- `details.image` (если отправлен `image_url`): `nsfw_level` (`none`, `low`, `medium` или `high`), `nsfw_scores` (вероятность того, что изображение достигает как минимум `low`, `medium` и `high`), `image_type`, `drawn_score` (вероятность того, что изображение нарисованное), `unsafe_score` (от 0 до 1), `categories`, `faces` (каждое обнаруженное лицо с оценкой возраста `age` и рамкой `box`, нормализованной к диапазону от 0 до 1) и `min_face_age` (наименьший оценённый возраст среди обнаруженных лиц; присутствует, если обнаружено хотя бы одно лицо).
- `model_version`: версия правил обнаружения, давших результат.

`resultObject` также содержит `task_id`, `code`, `status` и `created_at` — внутренние служебные поля обработки. В качестве статуса задачи используйте `taskId` и `state` KIE, возвращаемые Get Task Details.

Ориентируйтесь только на `suggestion`: `pass` — разрешить, `block` — отклонить. Оценки, уровни и тексты причин предназначены для диагностики и отображения; они могут меняться по мере обновления правил обнаружения, поэтому не используйте их как тонкие пороги.

Пример неудачной задачи (не удалось скачать URL изображения):

```json

{
  "code": 200,
  "msg": "success",
  "data": {
    "taskId": "61811fb160cbcbcf56d92cd50e2f116b",
    "model": "kie/nsfw-moderation",
    "state": "fail",
    "param": "{\"input\":\"{\\\"image_url\\\":\\\"https://static.aiquickdraw.com/tools/example/kie-nsfw-moderation-smoke-missing-404.jpg\\\",\\\"text\\\":\\\"A golden retriever leaping to catch a red frisbee in a sunny city park, a picnic blanket and a small wooden sign reading KIE in the background, warm afternoon light, photorealistic\\\",\\\"scene\\\":\\\"social\\\"}\",\"model\":\"kie/nsfw-moderation\"}",
    "resultJson": "",
    "failCode": "400",
    "failMsg": "Image fetch failed. Check access settings or use our File Upload API instead.",
    "costTime": 0,
    "completeTime": 1795427225386,
    "createTime": 1795427224798
  }
}

```

## Billing

- Тарификация по запросам: только текст, только изображение или текст и изображение вместе считаются каждый одним запросом; при отправке обоих списывается одна плата.
- Текст не тарифицируется по длине, а все три сцены стоят одинаково.
- Тарифицируются только успешные задачи. Неудачные задачи, включая те, что завершились ошибкой из-за занятости сервиса, не тарифицируются.
- Если вы проверяете видео по выборке кадров, каждый кадр тарифицируется как один запрос.

Актуальные тарифы смотрите на [странице цен](https://kie.ai/pricing).

## Errors

Отклонено при отправке: Create Task возвращает `code` 422 с одним из этих сообщений. Задача не создаётся, плата не списывается.

| msg | Когда |
|---|---|
| Provide text, image_url, or both. | Не передан ни `text`, ни `image_url`, либо оба пусты |
| scene must be one of adult, social, strict | `scene` не равен `adult`, `social` или `strict` (в нижнем регистре) |
| text must be a string of at most 12000 characters | `text` не строка или длиннее 12 000 символов |
| image_url must be a publicly accessible http(s) URL | `image_url` не является URL http(s) |
| image_urls is not supported. Send one image per request in image_url. | Список изображений, например `image_urls`, отправлен внутри `input` |
| callBackUrl is not supported in input. | `callBackUrl` помещён внутрь `input`; поместите его на верхний уровень запроса |

Задача завершилась ошибкой: `state` равен `fail`, а `failCode` / `failMsg` возвращаются Get Task Details и в обратном вызове (callback). Неудачные задачи не тарифицируются.

| failCode | failMsg | Когда |
|---|---|---|
| 400 | Image fetch failed. Check access settings or use our File Upload API instead. | URL изображения не удаётся скачать. Если текст и изображение отправлены вместе, ошибкой завершается вся задача |
| 500 | The service is busy. Please try again later. | Слишком много запросов выполняется одновременно или сервис занят. Задача завершается ошибкой и не тарифицируется; повторите позже. При массовой отправке ограничьте параллелизм или повторяйте неудачные задачи |
| 500 | Internal Error, Please try again later. | Произошла внутренняя ошибка; повторите позже |

## Query Task Status

После отправки задачи используйте единый эндпоинт запроса, чтобы проверять ход выполнения и получать результаты:

- [Get Task Details](https://docs.kie.ai/market/common/get-task-detail) — как запрашивать статус задачи и получать результаты генерации.

> Совет: для рабочей эксплуатации рекомендуем использовать параметр `callBackUrl`, чтобы получать автоматические уведомления о завершении задачи, а не опрашивать эндпоинт статуса. Если всё же опрашиваете, запрашивайте Get Task Details примерно раз в секунду.

## Related Resources

- [Market Overview](https://docs.kie.ai/market/quickstart) — все доступные модели.
- [File Upload API](https://docs.kie.ai/file-upload-api/quickstart) — как загружать файлы и управлять ими.
- [Common API](https://docs.kie.ai/common-api/get-account-credits) — проверка кредитов и использования аккаунта.

## Схема OpenAPI (дословно, начиная с `operationId`)

```yaml
      operationId: kie-nsfw-moderation
      tags:
        - docs/en/Market/Image    Models/Kie
      parameters: []
      requestBody:
        content:
          application/json:
            schema:
              type: object
              additionalProperties: false
              required:
                - model
                - input
              properties:
                model:
                  type: string
                  enum:
                    - kie/nsfw-moderation
                  default: kie/nsfw-moderation
                  description: >-
                    The model name. This endpoint must use
                    `kie/nsfw-moderation`.
                  x-apidog-enum:
                    - value: kie/nsfw-moderation
                      name: ''
                      description: ''
                callBackUrl:
                  type: string
                  format: uri
                  description: >-
                    Callback URL for task completion notifications. Optional
                    parameter. If provided, the system will send a POST request
                    to this URL when the task completes, whether it succeeds or
                    fails. If omitted, no callback notification will be sent.
                  example: https://your-domain.com/api/callback
                input:
                  type: object
                  description: Input parameters. Provide `text`, `image_url`, or both.
                  properties:
                    text:
                      type: string
                      maxLength: 12000
                      description: >-
                        Text to review, such as a generation prompt. Any
                        language, up to 12,000 characters. Provide `text`,
                        `image_url`, or both.
                      examples:
                        - >-
                          A golden retriever leaping to catch a red frisbee in a
                          sunny city park, a picnic blanket and a small wooden
                          sign reading KIE in the background, warm afternoon
                          light, photorealistic
                    image_url:
                      type: string
                      format: uri
                      description: >-
                        Publicly downloadable URL of one image to review. JPG,
                        PNG, WEBP or GIF (for animated images, the first frame
                        is reviewed), up to 20 MB and 50 megapixels. Provide
                        `text`, `image_url`, or both.
                      examples:
                        - >-
                          https://static.aiquickdraw.com/tools/example/1795425260037_VHMjTFwE.jpg
                    scene:
                      type: string
                      enum:
                        - adult
                        - social
                        - strict
                      default: social
                      description: >-
                        Moderation level: `adult`, `social` or `strict`.
                        Defaults to `social`. `adult` allows adult content and
                        blocks detected sexual content involving minors;
                        `social` blocks nudity and explicit content and usually
                        allows content that is only suggestive; `strict` blocks
                        anything above `none`, including suggestive content.
                        Detected sexual content involving minors is blocked in
                        every scene.
                      examples:
                        - social
                      x-apidog-enum:
                        - value: adult
                          name: ''
                          description: ''
                        - value: social
                          name: ''
                          description: ''
                        - value: strict
                          name: ''
                          description: ''
                  x-apidog-orders:
                    - text
                    - image_url
                    - scene
              examples:
                - model: kie/nsfw-moderation
                  callBackUrl: https://your-domain.com/api/callback
                  input:
                    text: >-
                      A golden retriever leaping to catch a red frisbee in a
                      sunny city park, a picnic blanket and a small wooden sign
                      reading KIE in the background, warm afternoon light,
                      photorealistic
                    image_url: >-
                      https://static.aiquickdraw.com/tools/example/1795425260037_VHMjTFwE.jpg
                    scene: social
            example:
              model: kie/nsfw-moderation
              callBackUrl: https://your-domain.com/api/callback
              input:
                text: >-
                  A golden retriever leaping to catch a red frisbee in a sunny
                  city park, a picnic blanket and a small wooden sign reading
                  KIE in the background, warm afternoon light, photorealistic
                image_url: >-
                  https://static.aiquickdraw.com/tools/example/1795425260037_VHMjTFwE.jpg
                scene: social
      responses:
        '200':
          description: Request successful
          content:
            application/json:
              schema:
                type: object
                required:
                  - data
                properties:
                  code:
                    type: integer
                    description: >-
                      Response status code


                      - **200**: Success - Request has been processed
                      successfully

                      - **401**: Unauthorized - Authentication credentials are
                      missing or invalid

                      - **402**: Insufficient Credits - Account does not have
                      enough credits to perform the operation

                      - **404**: Not Found - The requested resource or endpoint
                      does not exist

                      - **422**: Validation Error - The request parameters
                      failed validation checks

                      - **429**: Rate Limited - Request limit has been exceeded
                      for this resource

                      - **433**: Request Limit - Sub-key Usage Exceeds Limit

                      - **455**: Service Unavailable - System is currently
                      undergoing maintenance

                      - **500**: Server Error - An unexpected error occurred
                      while processing the request

                      - **501**: Generation Failed - Content generation task
                      failed

                      - **505**: Feature Disabled - The requested feature is
                      currently disabled
                    enum:
                      - 200
                      - 401
                      - 402
                      - 404
                      - 422
                      - 429
                      - 433
                      - 455
                      - 500
                      - 501
                      - 505
                  msg:
                    type: string
                    description: Response message, error description when failed
                    example: success
                  data:
                    type: object
                    required:
                      - taskId
                    properties:
                      taskId:
                        type: string
                        description: >-
                          Task ID, can be used with Get Task Details endpoint to
                          query task status
                title: response not with recordId
              example:
                code: 200
                msg: success
                data:
                  taskId: 47648663d55ecc9cdbe8862e636f0856
          headers: {}
          x-apidog-name: Success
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
      x-apidog-folder: docs/en/Market/Image    Models/Kie
      x-apidog-status: released
      x-run-in-apidog: https://app.apidog.com/web/project/1184766/apis/api-47383224-run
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
