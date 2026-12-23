---
kind: translation
source_id: doc-b3e1d99e66d2
source_card: _sources/kie-log.md
title: HappyWan - Video Prime
original_title: HappyWan - Video Prime
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-b3e1d99e66d2/doc-b3e1d99e66d2.original.md
original_sha256: e9c4977192c5a6b136c1ad267d144a33c9d10c5de3a7587efa17f687ed6c887d
sources:
- https://docs.kie.ai/market/happywan/video-prime
tags:
- source
- api
- models
translator: claude
---

# HappyWan - Video Prime

[Оригинал](doc-b3e1d99e66d2.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/happywan/video-prime)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

## Создание задачи

Генерируйте видео с помощью HappyWan Video Prime. Этот эндпоинт использует `model=happywan/video-prime`. Один эндпоинт охватывает генерацию видео по тексту, видео по первому кадру и по первому и последнему кадрам, видео по нескольким референсам (изображения, видео и аудио), редактирование и продление видео. Он также поддерживает вывод в 4K, а в 4K — вывод в HDR (расширенный динамический диапазон).

- [«Сведения о задаче»](https://docs.kie.ai/market/common/get-task-detail): после отправки используйте единый эндпоинт запроса, чтобы проверять ход выполнения задачи и получать результаты

> **Совет.** В рабочей среде рекомендуем передавать параметр `callBackUrl`, чтобы ваш сервис получал уведомления о завершении, а не опрашивал статус задачи.

## Режимы ввода

| Режим | Что передавать |
|---|---|
| Видео по тексту | `prompt` |
| Первый кадр / последний кадр | `first_frame_url`, `last_frame_url` или оба |
| Референсы | Любые из `reference_image_urls`, `reference_video_urls`, `reference_audio_urls`; ссылайтесь на них в промпте как Image1, Video1, Audio1 … |
| Редактирование видео | `reference_task_type: "edit"` + `reference_video_urls` |
| Продление видео | `reference_task_type: "extend"` + `reference_video_urls` |

- Передайте `prompt` или хотя бы одно входное изображение, видео или аудио.
- `first_frame_url` / `last_frame_url` нельзя использовать вместе с любым из полей `reference_image_urls`, `reference_video_urls`, `reference_audio_urls`.
- Для `edit` и `extend` обязательно поле `reference_video_urls`, и они поддерживают только `aspect_ratio: "adaptive"`; `edit` поддерживает только `duration: -1`.

## 4K и HDR

- Чтобы получить видео в 4K, задайте для `resolution` значение `4K`. В видео 4K используется 10-битная глубина цвета и кодирование H.265/HEVC.
- Чтобы получить видео в HDR, задайте для `dynamic_range` значение `hdr`. `hdr` доступно, только если `resolution` равно `4K`; по умолчанию используется `sdr`.
- При `resolution: "4K"` параметр `aspect_ratio` также принимает `UHD` (16:9) и `DCI` (17:9); `16:9` и `UHD` дают одинаковое видео 16:9. Видео по первому / последнему кадру (`first_frame_url` / `last_frame_url`) не поддерживает `UHD` и `DCI`.
- При `resolution: "4K"` значение `output_format` должно быть `mp4`.

| `aspect_ratio` | Размер 4K (ширина × высота) |
|---|---|
| `UHD` / `16:9` | 3840 × 2160 |
| `DCI` (17:9) | 4096 × 2160 |
| `4:3` | 3336 × 2502 |
| `1:1` | 2880 × 2880 |
| `3:4` | 2502 × 3336 |
| `9:16` | 2160 × 3840 |
| `21:9` | 4410 × 1890 |

При `aspect_ratio: "adaptive"` (а также для `edit` / `extend`) соотношение сторон определяется по входным медиафайлам, а не по этой таблице.

> **Совет.** Оплата посекундная: оплачивается длительность выходного видео, а если передан `reference_video_urls`, то и суммарная длительность входных видео (по отдельному тарифу для входного видео). Оба тарифа зависят от `resolution` и `dynamic_range` результата. При `duration: -1` оплачивается длительность, выбранная моделью. За неудавшиеся задачи плата не взимается. Текущие цены см. на [kie.ai/pricing](https://kie.ai/pricing).

Ссылки на готовое видео действуют 14 дней. Скачайте и сохраните нужные файлы в течение этого срока.

## Связанные материалы

- [«Каталог моделей»](https://docs.kie.ai/market/quickstart): все доступные модели и возможности
- [«Общий API»](https://docs.kie.ai/common-api/get-account-credits): проверка кредитов и использования аккаунта

## Запрос

`POST https://api.kie.ai/api/v1/jobs/createTask` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`model`** · строка · обязательное

Имя модели, используемой для генерации видео. Это поле обязательно.

- Для этого эндпоинта нужно указать `happywan/video-prime`

Значение: `happywan/video-prime`.

**`callBackUrl`** · строка · URL · необязательное

Адрес обратного вызова для уведомлений о завершении задачи. Этот параметр необязателен. Если он указан, система отправляет на этот URL запрос POST, когда задача завершается, независимо от того, успешно или с ошибкой. Если не указан, уведомление обратным вызовом не отправляется.

**`input`** · объект · обязательное

Параметры генерации HappyWan Video Prime.

**`input.prompt`** · строка · необязательное · до 20000 знаков

Текстовый промпт с описанием видео, до 20 000 символов. Ссылайтесь на референсные материалы в порядке массива: Image1, Image2 …, Video1, Video2 … и Audio1, Audio2 …. Необязательно, если передано хотя бы одно входное изображение, видео или аудио.

**`input.first_frame_url`** · строка · URL · необязательное

URL изображения первого кадра (JPG / PNG / BMP / WEBP / HEIC / HEIF / TIFF / GIF; до 30 МБ, каждая сторона 240–8000 пикселей, соотношение сторон до 8:1; для GIF используется только первый кадр), которое становится первым кадром видео. Нельзя использовать вместе с `reference_image_urls`, `reference_video_urls` или `reference_audio_urls`.

**`input.last_frame_url`** · строка · URL · необязательное

URL изображения последнего кадра (JPG / PNG / BMP / WEBP / HEIC / HEIF / TIFF / GIF; до 30 МБ, каждая сторона 240–8000 пикселей, соотношение сторон до 8:1; для GIF используется только первый кадр), которое становится последним кадром видео. Можно передать только первый кадр, только последний кадр или оба. Нельзя использовать вместе с `reference_image_urls`, `reference_video_urls` или `reference_audio_urls`.

**`input.reference_image_urls`** · массив, элементы: строка · URL · необязательное · до 50 элементов

До 50 URL референсных изображений (JPG / PNG / BMP / WEBP / HEIC / HEIF / TIFF / GIF; каждое до 30 МБ, каждая сторона 240–8000 пикселей, соотношение сторон до 8:1), на которые в промпте ссылаются как Image1, Image2 … в порядке массива. Нельзя использовать вместе с `first_frame_url` / `last_frame_url`.

**`input.reference_video_urls`** · массив, элементы: строка · URL · необязательное · до 10 элементов

До 10 URL референсных видео (MP4 / MOV; каждое 2–45 секунд, до 100 МБ), на которые в промпте ссылаются как Video1, Video2 … в порядке массива. Общая длительность референсных видео не должна превышать 45 секунд, а общая длительность входных видео вместе с длительностью результата не должна превышать 90 секунд. Обязательно, когда `reference_task_type` равно `edit` или `extend`. Длительность входных видео тоже оплачивается. Нельзя использовать вместе с `first_frame_url` / `last_frame_url`.

**`input.reference_audio_urls`** · массив, элементы: строка · URL · необязательное · до 10 элементов

До 10 URL референсных аудио (MP3 / WAV; каждое 2–45 секунд, до 15 МБ), на которые в промпте ссылаются как Audio1, Audio2 … в порядке массива. Общая длительность референсных аудио не должна превышать 45 секунд. Нельзя использовать вместе с `first_frame_url` / `last_frame_url`.

**`input.reference_task_type`** · строка · необязательное · по умолчанию `auto`

Как используются входные материалы: `auto` (по умолчанию, решает модель), `reference` (использовать входные материалы как референсы), `edit` (редактировать входное видео) или `extend` (продолжить входное видео). Для `edit` и `extend` обязательно поле `reference_video_urls`, и они поддерживают только `aspect_ratio: adaptive`; `edit` поддерживает только `duration: -1`.

Значения: `auto`, `reference`, `edit`, `extend`.

**`input.resolution`** · строка · необязательное · по умолчанию `1080P`

Разрешение результата. По умолчанию: **1080P**. `4K` даёт 10-битное видео H.265/HEVC; при `4K` значение `output_format` должно быть `mp4`. Цена зависит от разрешения.

Значения: `480P`, `720P`, `1080P`, `4K`.

**`input.dynamic_range`** · строка · необязательное · по умолчанию `sdr`

Динамический диапазон выходного видео: `sdr` (по умолчанию, стандартный динамический диапазон) или `hdr` (расширенный динамический диапазон). `hdr` доступно, только если `resolution` равно `4K`. Цена зависит от динамического диапазона.

Значения: `sdr`, `hdr`.

**`input.aspect_ratio`** · строка · необязательное · по умолчанию `adaptive`

Соотношение сторон выходного видео. `adaptive` (по умолчанию) подбирает соотношение по входным медиафайлам и промпту. `edit` и `extend` поддерживают только `adaptive`. `UHD` (16:9, 3840 × 2160) и `DCI` (17:9, 4096 × 2160) доступны, только если `resolution` равно `4K`, и недоступны для видео по первому / последнему кадру; в 4K `16:9` и `UHD` дают одинаковое видео.

Значения: `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `UHD`, `DCI`.

**`input.duration`** · целое число · необязательное · -1–45 · по умолчанию `-1`

Длительность выходного видео в секундах: `-1` (по умолчанию, модель сама выбирает подходящую длительность) или целое число от 2 до 45. При использовании `reference_video_urls` общая длительность входных видео вместе с длительностью результата не должна превышать 90 секунд. Когда `reference_task_type` равно `edit`, поддерживается только `-1`.

**`input.audio`** · да или нет · необязательное · по умолчанию `true`

Есть ли звук в выходном видео. По умолчанию: true. Укажите false, чтобы получить видео без звуковой дорожки.

**`input.output_format`** · строка · необязательное · по умолчанию `mp4`

Формат выходного видео: `mp4` (по умолчанию) или `mov`. Если `resolution` равно `4K`, поддерживается только `mp4`.

Значения: `mp4`, `mov`.

**`input.return_last_frame`** · да или нет · необязательное · по умолчанию `false`

Возвращать ли также последний кадр выходного видео в виде изображения. По умолчанию: false. При значении true результат также содержит `lastFrameUrl` – URL последнего кадра выходного видео в виде изображения JPEG.

**`input.nsfw_checker`** · да или нет · необязательное · по умолчанию `false`

По умолчанию false. При значении false дополнительная фильтрация содержимого не применяется, и результаты возвращаются напрямую от модели.

### Пример запроса: Видео по тексту

```json
{
  "model": "happywan/video-prime",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "prompt": "A red vintage tram climbs a steep street in Lisbon at golden hour, passengers waving from the windows, the bell ringing as it passes the camera. Cinematic, smooth tracking shot.",
    "resolution": "1080P",
    "aspect_ratio": "16:9",
    "duration": 10,
    "audio": true
  }
}
```

### Пример запроса: Видео 4K HDR по тексту

```json
{
  "model": "happywan/video-prime",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "prompt": "A slow aerial push-in over snow-capped peaks at sunrise, golden light spilling across the ridges and glittering on a frozen lake below. Cinematic, high contrast.",
    "resolution": "4K",
    "dynamic_range": "hdr",
    "aspect_ratio": "UHD",
    "duration": 5,
    "audio": true,
    "output_format": "mp4"
  }
}
```

### Пример запроса: Видео по первому и последнему кадрам

```json
{
  "model": "happywan/video-prime",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "prompt": "The girl slowly turns toward the camera and smiles as the light shifts from cool to warm.",
    "first_frame_url": "https://example.com/first-frame.png",
    "last_frame_url": "https://example.com/last-frame.png",
    "resolution": "720P",
    "aspect_ratio": "adaptive",
    "duration": 5,
    "audio": true
  }
}
```

### Пример запроса: Референсные изображения и аудио

```json
{
  "model": "happywan/video-prime",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "prompt": "The woman in Image1 walks into the cafe in Image2 and sings along to Audio1, the camera slowly circling her.",
    "reference_image_urls": [
      "https://example.com/person.png",
      "https://example.com/cafe.png"
    ],
    "reference_audio_urls": [
      "https://example.com/song.mp3"
    ],
    "reference_task_type": "reference",
    "resolution": "1080P",
    "aspect_ratio": "9:16",
    "duration": 8,
    "audio": true
  }
}
```

### Пример запроса: Редактирование видео

```json
{
  "model": "happywan/video-prime",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "prompt": "Change the season in Video1 to winter: snow on the ground and falling snowflakes, keep the people and camera movement the same.",
    "reference_video_urls": [
      "https://example.com/input-video.mp4"
    ],
    "reference_task_type": "edit",
    "resolution": "720P",
    "aspect_ratio": "adaptive",
    "duration": -1,
    "audio": true
  }
}
```

### Пример запроса: Продление видео

```json
{
  "model": "happywan/video-prime",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "prompt": "Continue Video1: the drone keeps flying over the coastline and rises to reveal the whole bay at sunset.",
    "reference_video_urls": [
      "https://example.com/input-video.mp4"
    ],
    "reference_task_type": "extend",
    "resolution": "1080P",
    "aspect_ratio": "adaptive",
    "duration": 10,
    "audio": true
  }
}
```

## Ответ

### HTTP 200

Запрос выполнен успешно.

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
    "taskId": "281e5b0f39b8ea7a3f2e9b3c1d4a6f8e"
  }
}
```

## Обратный вызов

Сервис отправляет `POST` на адрес из `callBackUrl`. Имя события в схеме: `videoTaskCompleted`.

Система отправляет этот обратный вызов, когда задача `happywan/video-prime` завершается успешно или с ошибкой.

**`code`** · целое число

Код статуса обратного вызова. 200 означает успех; любое другое значение означает сбой (например, 501).

**`msg`** · строка

Единое сообщение обратного вызова.

Значения: `Playground task completed successfully.`, `Playground task failed.`.

**`data`** · объект

**`data.taskId`** · строка

Уникальный идентификатор задачи.

**`data.model`** · строка

Модель, использованная для задачи.

Значение: `happywan/video-prime`.

**`data.state`** · строка

Итоговый статус задачи.

Значения: `success`, `fail`.

**`data.param`** · строка

Строка JSON с параметрами, переданными для задачи.

**`data.resultJson`** · строка · может быть null

При успешном завершении задачи – строка JSON, содержащая resultUrls. Присутствует, только когда state равно success.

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
    "taskId": "281e5b0f39b8ea7a3f2e9b3c1d4a6f8e",
    "model": "happywan/video-prime",
    "state": "success",
    "param": "{\"input\":\"{\\\"prompt\\\":\\\"A red vintage tram climbs a steep street in Lisbon at golden hour, passengers waving from the windows, the bell ringing as it passes the camera. Cinematic, smooth tracking shot.\\\",\\\"resolution\\\":\\\"1080P\\\",\\\"aspect_ratio\\\":\\\"16:9\\\",\\\"duration\\\":10,\\\"audio\\\":true,\\\"nsfw_checker\\\":false}\",\"callBackUrl\":\"https://your-domain.com/api/callback\",\"model\":\"happywan/video-prime\"}",
    "resultJson": "{\"resultUrls\": [\"https://tempfile.aiquickdraw.com/example/happywan-video.mp4\"]}",
    "costTime": 89,
    "completeTime": 1787567409000,
    "createTime": 1787567320000,
    "updateTime": 1787567409000,
    "creditsConsumed": 100
  }
}
```

### Пример обратного вызова: Задача завершилась ошибкой

```json
{
  "code": 501,
  "msg": "Playground task failed.",
  "data": {
    "taskId": "281e5b0f39b8ea7a3f2e9b3c1d4a6f8e",
    "model": "happywan/video-prime",
    "state": "fail",
    "param": "{\"input\":\"{\\\"prompt\\\":\\\"A red vintage tram climbs a steep street in Lisbon at golden hour, passengers waving from the windows, the bell ringing as it passes the camera. Cinematic, smooth tracking shot.\\\",\\\"resolution\\\":\\\"1080P\\\",\\\"aspect_ratio\\\":\\\"16:9\\\",\\\"duration\\\":10,\\\"audio\\\":true,\\\"nsfw_checker\\\":false}\",\"callBackUrl\":\"https://your-domain.com/api/callback\",\"model\":\"happywan/video-prime\"}",
    "failCode": "400",
    "failMsg": "<error detail>",
    "costTime": 89,
    "creditsConsumed": 0
  }
}
```

### Ответ вашего сервера: HTTP 200

Обратный вызов успешно получен.

**`code`** · целое число

**`msg`** · строка
