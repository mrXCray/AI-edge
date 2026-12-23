---
kind: translation
source_id: doc-30e88c0f72fb
source_card: _sources/kie-log.md
title: Bytedance Seedance 2.5 Draft
original_title: Bytedance Seedance 2.5 Draft
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-30e88c0f72fb/doc-30e88c0f72fb.cf5ff8c3cccb.original.md
original_sha256: cf5ff8c3cccb069c449c3390852110aec9bc7deaec0ce2b74fb4f81c23d80d20
sources:
- https://docs.kie.ai/market/bytedance/seedance-2-5-draft
tags:
- source
- api
- models
translator: claude
---

# Bytedance Seedance 2.5 Draft

[Оригинал](doc-30e88c0f72fb.cf5ff8c3cccb.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/bytedance/seedance-2-5-draft)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

## Запрос статуса задачи

После отправки задачи используйте единый эндпоинт запроса, чтобы проверять ход выполнения и получать результаты:

- [«Сведения о задаче»](https://docs.kie.ai/market/common/get-task-detail): как запрашивать статус задачи и получать результаты генерации

> **Совет.** В рабочей среде рекомендуется использовать параметр callBackUrl, чтобы получать автоматические уведомления о завершении, а не опрашивать API статуса.

- [«Обзор каталога»](https://docs.kie.ai/market/quickstart): все доступные модели
- [«Общий API»](https://docs.kie.ai/common-api/get-account-credits): проверка кредитов и использования аккаунта

## Запрос

`POST https://api.kie.ai/api/v1/jobs/createTask` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`model`** · строка · обязательное · по умолчанию `bytedance/seedance-2-5-draft`

Название модели, используемой для генерации. Обязательное поле.

- Для этого эндпоинта должно быть `bytedance/seedance-2-5-draft`

Значение: `bytedance/seedance-2-5-draft`.

**`callBackUrl`** · строка · URL · необязательное

URL для получения уведомлений о завершении задачи генерации. Необязательно, но рекомендуется для рабочей среды.

- Когда генерация завершится, система отправит на этот URL статус задачи и результаты методом POST
- Обратный вызов содержит URL созданных материалов и сведения о задаче
- Ваш эндпоинт обратного вызова должен принимать запросы POST с данными JSON, содержащими результаты
- Другой вариант — опрашивать статус задачи через эндпоинт «Сведения о задаче»
- Чтобы обеспечить безопасность обратных вызовов, см. реализацию проверки подписи в разделе [«Проверка подписи вебхука»](https://docs.kie.ai/common-api/webhook-verification)

**`input`** · объект · обязательное

Входные параметры задачи генерации

**`input.draft_task_id`** · строка · обязательное

Идентификатор задачи генерации, выполненной моделью Seedance 2.5. Действителен 7 дней с момента создания черновика.

**`input.resolution`** · строка · обязательное

Разрешение выходного видео. Поддерживается 1080p или 4k (нативное 4K). По умолчанию 1080p.

- `1080p`: 1080p
- `4k`: 4k

**`input.output_format`** · строка · необязательное

Формат выходного видео.

- `mp4`: mp4
- `mov`: mov

**`input.return_last_frame`** · да или нет · необязательное · по умолчанию `false`

Возвращать ли также последний кадр сгенерированного видео в формате JPEG (в resultJson.lastFrameUrl). По умолчанию false.

**`input.nsfw_checker`** · да или нет · необязательное

По умолчанию false. При значении false дополнительная фильтрация содержимого не применяется, и результаты возвращаются напрямую от модели.

### Пример запроса

```json
{
  "model": "bytedance/seedance-2-5-draft",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "draft_task_id": "37",
    "resolution": "1080p",
    "output_format": "mov",
    "nsfw_checker": true
  }
}
```

## Ответ

### HTTP 200

Запрос выполнен успешно

**`code`** · целое число

Код статуса запроса. Статус HTTP равен 200, даже если запрос завершился ошибкой, поэтому всегда проверяйте это поле: 200 означает успех; любое другое значение означает, что запрос завершился ошибкой, а причина описана в msg. Частые значения: 401 — недействительный или отсутствующий ключ API; 402 — недостаточно кредитов; 429 — превышен лимит запросов; 422 или 500 — запрос не удалось обработать (прочитайте msg и проверьте параметры, прежде чем повторять запрос).

Значения: `200`, `401`, `402`, `404`, `422`, `429`, `433`, `455`, `500`, `501`, `505`.

**`msg`** · строка

Сообщение ответа, при сбое – описание ошибки

**`data`** · объект

**`data.taskId`** · строка

Идентификатор задачи можно использовать с эндпоинтом «Сведения о задаче», чтобы запросить статус задачи.

### Пример ответа

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "taskId": "task_bytedance_1765186743319"
  }
}
```

## Обратный вызов

Сервис отправляет `POST` на адрес из `callBackUrl`. Имя события в схеме: `videoTaskCompleted`.

Система отправляет этот обратный вызов, когда задача `bytedance/seedance-2-5-draft` завершается успешно или с ошибкой.

**`code`** · целое число

Единый код обратного вызова: 200 — успех, 501 — сбой.

Значения: `200`, `501`.

**`msg`** · строка

Единое сообщение обратного вызова.

Значения: `Playground task completed successfully.`, `Playground task failed.`.

**`data`** · объект

**`data.taskId`** · строка

Уникальный идентификатор задачи.

**`data.model`** · строка

Модель, использованная для задачи.

Значение: `bytedance/seedance-2-5-draft`.

**`data.state`** · строка

Конечное состояние задачи.

Значения: `success`, `fail`.

**`data.param`** · строка

Строка JSON с отправленными параметрами задачи.

**`data.resultJson`** · строка · может быть null

Строка JSON. При успехе содержит resultUrls; когда return_last_frame равно true, также содержит lastFrameUrl (JPEG). Присутствует, только когда state равно success.

**`data.failCode`** · строка · может быть null

Код сбоя, числовая строка, например «400» или «500». Присутствует, только когда state равен fail.

**`data.failMsg`** · строка · может быть null

Причина сбоя. Присутствует, только когда state равен fail.

**`data.costTime`** · целое число

Время обработки в секундах. Присутствует в обратных вызовах как об успехе, так и о сбое.

**`data.completeTime`** · целое число

Метка времени завершения задачи.

**`data.createTime`** · целое число

Метка времени создания задачи.

**`data.updateTime`** · целое число

В качестве времени завершения используйте completeTime; updateTime может совпадать с createTime.

**`data.creditsConsumed`** · число

Кредиты, израсходованные задачей; 0 для задач, завершившихся ошибкой.

### Пример обратного вызова: Задача успешно завершена

```json
{
  "code": 200,
  "msg": "Playground task completed successfully.",
  "data": {
    "taskId": "task_example_video_webhook_001",
    "model": "bytedance/seedance-2-5-draft",
    "state": "success",
    "param": "{\"input\":\"{}\",\"callBackUrl\":\"https://example.com/callback\",\"model\":\"bytedance/seedance-2-5-draft\"}",
    "resultJson": "{\"resultUrls\":[\"https://example.com/generated-video.mp4\"],\"lastFrameUrl\":[\"https://example.com/last-frame.jpg\"]}",
    "costTime": 12,
    "completeTime": 1234567890,
    "createTime": 1234560000,
    "updateTime": 1234567890,
    "creditsConsumed": 1.23
  }
}
```

### Пример обратного вызова: Задача завершилась ошибкой

```json
{
  "code": 501,
  "msg": "Playground task failed.",
  "data": {
    "taskId": "task_example_video_webhook_001",
    "model": "bytedance/seedance-2-5-draft",
    "state": "fail",
    "param": "{\"input\":\"{}\",\"callBackUrl\":\"https://example.com/callback\",\"model\":\"bytedance/seedance-2-5-draft\"}",
    "failCode": "400",
    "failMsg": "<error detail>",
    "costTime": 12,
    "creditsConsumed": 0
  }
}
```

### Ответ вашего сервера: HTTP 200

Обратный вызов успешно получен.

**`code`** · целое число

**`msg`** · строка
