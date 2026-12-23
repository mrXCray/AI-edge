---
kind: translation
source_id: doc-d6cd5e3621d2
source_card: _sources/kie-log.md
title: Omnihuman 2.0
original_title: Omnihuman 2.0
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-d6cd5e3621d2/doc-d6cd5e3621d2.original.md
original_sha256: 5c999697191243857f070cae6adf289d1f53183c68b8fb168b2f5f8cfa5f3635
sources:
- https://docs.kie.ai/market/omnihuman-2-0
tags:
- source
- api
- models
translator: claude
---

# Omnihuman 2.0

[Оригинал](doc-d6cd5e3621d2.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/omnihuman-2-0)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

## Создание задачи

Используйте этот эндпоинт, чтобы создать задачу генерации видео OmniHuman 2.0. Передайте изображение, аудиофайл и необязательный текстовый промпт. Модель генерирует видео, в котором внешний вид соответствует входному изображению, а движение задаётся аудио.

- [«Сведения о задаче»](https://docs.kie.ai/market/common/get-task-detail): после отправки используйте единый эндпоинт запроса, чтобы проверять ход выполнения задачи и получать результаты

> **Совет.** В рабочей среде рекомендуем передавать параметр `callBackUrl`, чтобы ваш сервис получал уведомления о завершении, а не опрашивал статус задачи.

## Загрузка файлов

> **Совет.** Нужно загрузить файлы перед вызовом этого эндпоинта? См. [Быстрый старт API загрузки файлов](https://docs.kie.ai/file-upload-api/quickstart).

## Связанные материалы

- [«Каталог моделей»](https://docs.kie.ai/market/quickstart): все доступные модели и возможности
- [«Общий API»](https://docs.kie.ai/common-api/get-account-credits): проверка кредитов и использования аккаунта

## Запрос

`POST https://api.kie.ai/api/v1/jobs/createTask` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`model`** · строка · обязательное · по умолчанию `omnihuman-2-0`

Имя модели для генерации. Это поле обязательно.

- Для этого эндпоинта нужно использовать модель `omnihuman-2-0`

Значение: `omnihuman-2-0`.

**`input`** · объект · обязательное

Входные параметры задачи генерации видео OmniHuman 2.0.

**`input.image_urls`** · массив, элементы: строка · URL · обязательное

URL исходного изображения. Поддерживается только **одно** изображение. Передайте его как массив из одного элемента.

- Форматы: jpeg, png, webp, bmp, tiff, gif, heic, heif (`image/jpeg`, `image/png`, `image/webp`, `image/bmp`, `image/tiff`, `image/gif`, `image/heic`, `image/heif`)
- Размер: менее 30 МБ
- Соотношение сторон (ширина/высота): `[0.4, 2.5]`
- Размеры сторон: `[300, 6000]` px

**`input.audio_url`** · строка · URL · обязательное

URL аудио, которое задаёт движение и синхронизацию губ.

- Длительность: `[4, 300]` секунд
- Форматы: wav, mp3 (`audio/wav`, `audio/x-wav`, `audio/mpeg`)
- Размер: менее 15 МБ

**`input.prompt`** · строка · необязательное · до 300 знаков

Необязательный текстовый промпт для точного управления сценой, движением персонажа и движением камеры. Поддерживаемые языки: китайский, английский, японский, корейский, испанский (мексиканский), индонезийский. До 300 символов.

**`input.enable_watermark`** · да или нет · необязательное · по умолчанию `true`

Добавлять ли водяной знак на выходное видео. По умолчанию: `true` (включено).

**`callBackUrl`** · строка · URL · необязательное

URL для получения уведомлений о завершении задачи генерации. Необязательно, но рекомендуется для рабочей среды.

- Когда генерация завершается (успешно или с ошибкой), система отправляет статус задачи и результаты на этот URL методом POST
- При успехе `data.resultJson` содержит `resultUrls` с URL сгенерированного видео MP4
- `data.param` повторяет отправленные входные данные OmniHuman 2.0 (`image_urls`, `audio_url`, `prompt`, `enable_watermark`)
- Ваш эндпоинт должен принимать запросы POST с телом в формате JSON
- Другой вариант — опрашивать статус задачи через эндпоинт «Сведения о задаче»
- О проверке обратных вызовов см. [«Проверка подписи вебхука»](https://docs.kie.ai/common-api/webhook-verification)

### Пример запроса

```json
{
  "model": "omnihuman-2-0",
  "input": {
    "image_urls": [
      "https://static.aiquickdraw.com/tools/example/1792734497529_2RcDODp8.png"
    ],
    "audio_url": "https://static.aiquickdraw.com/tools/example/1792734490067_FvBSDOOl.wav",
    "prompt": "A museum guide explains how starlight lets us look into the universe’s past in a friendly, engaging manner.",
    "enable_watermark": true
  },
  "callBackUrl": "https://your-domain.com/api/callback"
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

## Обратный вызов

Сервис отправляет `POST` на адрес из `callBackUrl`. Имя события в схеме: `videoTaskCompleted`.

Система отправляет этот обратный вызов, когда задача `omnihuman-2-0` завершается успешно или с ошибкой.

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

Значение: `omnihuman-2-0`.

**`data.state`** · строка

Конечное состояние задачи.

Значения: `success`, `fail`.

**`data.param`** · строка

Строка JSON с отправленными параметрами задачи. Вложенный объект `input` включает `image_urls` (одно изображение), `audio_url`, `prompt` и `enable_watermark`.

**`data.resultJson`** · строка · может быть null

Строка JSON, которая при успехе содержит `resultUrls` с URL сгенерированного видео MP4. Присутствует, только если state равен success.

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
    "taskId": "task_omnihuman-2-0_1234567890",
    "model": "omnihuman-2-0",
    "state": "success",
    "param": "{\"input\":\"{\\\"image_urls\\\":[\\\"https://static.aiquickdraw.com/tools/example/1792734497529_2RcDODp8.png\\\"],\\\"audio_url\\\":\\\"https://static.aiquickdraw.com/tools/example/1792734490067_FvBSDOOl.wav\\\",\\\"prompt\\\":\\\"A museum guide explains how starlight lets us look into the universe’s past in a friendly, engaging manner.\\\",\\\"enable_watermark\\\":true}\",\"callBackUrl\":\"https://your-domain.com/api/callback\",\"model\":\"omnihuman-2-0\"}",
    "resultJson": "{\"resultUrls\":[\"https://static.aiquickdraw.com/tools/example/1792734516894_OplehJyL.mp4\"]}",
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
    "taskId": "task_omnihuman-2-0_1234567890",
    "model": "omnihuman-2-0",
    "state": "fail",
    "param": "{\"input\":\"{\\\"image_urls\\\":[\\\"https://static.aiquickdraw.com/tools/example/1792734497529_2RcDODp8.png\\\"],\\\"audio_url\\\":\\\"https://static.aiquickdraw.com/tools/example/1792734490067_FvBSDOOl.wav\\\",\\\"prompt\\\":\\\"A museum guide explains how starlight lets us look into the universe’s past in a friendly, engaging manner.\\\",\\\"enable_watermark\\\":true}\",\"callBackUrl\":\"https://your-domain.com/api/callback\",\"model\":\"omnihuman-2-0\"}",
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
