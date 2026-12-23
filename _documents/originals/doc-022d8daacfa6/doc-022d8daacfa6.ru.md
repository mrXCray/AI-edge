---
kind: translation
source_id: doc-022d8daacfa6
source_card: _sources/kie-log.md
title: 'Gemini 3.8 Flash Lite: синтез речи'
original_title: Gemini 3.8 Flash Lite Text to speech
date: null
added: '2026-12-23'
languages:
- en
- ru
translation_scope: full
original_path: _documents/originals/doc-022d8daacfa6/doc-022d8daacfa6.original.md
original_sha256: 01ab22d00349e700af39c983308423bbe85951c44cfefab9c583f054544d9881
sources:
- https://docs.kie.ai/market/google/gemini-3-8-flash-lite-tts
tags:
- source
- api
- models
translator: claude
---

# Gemini 3.8 Flash Lite: синтез речи

[Оригинал](doc-022d8daacfa6.original.md) · [Источник](../../../_sources/kie-log.md) · [Страница у поставщика](https://docs.kie.ai/market/google/gemini-3-8-flash-lite-tts)

> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. Схема целиком есть в оригинале.

Синтез речи с помощью Gemini 3.8 Flash Lite.

Выходные данные: WAV (16-битный PCM, 24 кГц, моно).

## Запрос статуса задачи

После отправки задачи используйте единый эндпоинт запроса, чтобы проверять ход выполнения и получать результаты:

- [«Сведения о задаче»](https://docs.kie.ai/market/common/get-task-detail): как запрашивать статус задачи и получать результаты генерации

> **Совет.** В рабочей среде рекомендуем использовать параметр `callBackUrl`, чтобы получать автоматические уведомления о завершении генерации, а не опрашивать эндпоинт статуса.

## Связанные материалы

- [«Обзор каталога»](https://docs.kie.ai/market/quickstart): все доступные модели
- [«API загрузки файлов»](https://docs.kie.ai/file-upload-api/quickstart): как загружать файлы и управлять ими
- [«Общий API»](https://docs.kie.ai/common-api/get-account-credits): проверка кредитов и использования аккаунта

## Запрос

`POST https://api.kie.ai/api/v1/jobs/createTask` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`

Для всех запросов к API требуется Bearer Token. Добавьте заголовок `Authorization: Bearer YOUR_API_KEY`, чтобы аутентифицировать запросы.

### Поля запроса

**`model`** · строка · обязательное · по умолчанию `google/gemini-3-8-flash-lite-tts`

Используемая модель

Значение: `google/gemini-3-8-flash-lite-tts`.

**`callBackUrl`** · строка · необязательное

Адрес обратного вызова для получения результата

**`input`** · объект · обязательное

Входные параметры задачи генерации

**`input.temperature`** · число · необязательное · 0–2 · по умолчанию `1`

Температура сэмплирования, например 1

**`input.speakers`** · массив, элементы: объект · обязательное

Список конфигураций говорящих. Для каждого говорящего используется либо `voice_name` (готовый голос), либо `replica` (клон голоса); эти два поля взаимоисключающие. Если не передано ни одно из них, для говорящего по умолчанию используется `Fola`.

**`input.speakers[].speaker_id`** · строка · обязательное

Идентификатор говорящего, например «Speaker 1» или «Speaker 2». Должен иметь формат «Speaker N».

**`input.speakers[].voice_name`** · строка · необязательное · по умолчанию `Fola`

Название голоса. Взаимоисключающее с `replica`: для одного и того же говорящего передавайте только `voice_name` или только `replica`. При клонировании голоса опустите это поле. Если не передано ни это поле, ни `replica`, по умолчанию используется `Fola`.

70 голосов, сгруппированных по сценариям использования:

- Репетитор: Bodi, Lumi, Sadaltager, Sola, Sulafat, Varo, Zephyr
- Рекламная озвучка: Koda, Kore, Nika, Tavi, Zeno
- Обучающие материалы: Algenib, Despina, Erinome, Kira, Ludo, Mako, Rasalgethi, Rina
- Подкаст: Alnilam, Brio, Jori, Laomedeia, Rami, Veda
- Рассказчик: Achird, Enzo, Riko, Sami, Zali, Zubenelgenubi
- Цифровой ассистент: Algieba, Aoede, Autonoe, Callirrhoe, Enceladus, Gero, Iapetus, Neno, Olin, Tari, Umbriel
- Колл-центр: Achernar, Charon, Daro, Fola, Hali, Milo, Puck
- Консьерж: Arlo, Cleo, Fenrir, Finn, Leda, Lora, Orus
- Техническая поддержка: Enya, Jett, Knox, Nyla, Sadachbia, Vindemiatrix
- Профессиональный: Cruz, Elio, Gacrux, Pulcherrima, Schedar, Tova, Zuri

- `Bodi`: Репетитор
- `Lumi`: Репетитор
- `Sadaltager`: Репетитор
- `Sola`: Репетитор
- `Sulafat`: Репетитор
- `Varo`: Репетитор
- `Zephyr`: Репетитор
- `Koda`: Рекламная озвучка
- `Kore`: Рекламная озвучка
- `Nika`: Рекламная озвучка
- `Tavi`: Рекламная озвучка
- `Zeno`: Рекламная озвучка
- `Algenib`: Обучающие материалы
- `Despina`: Обучающие материалы
- `Erinome`: Обучающие материалы
- `Kira`: Обучающие материалы
- `Ludo`: Обучающие материалы
- `Mako`: Обучающие материалы
- `Rasalgethi`: Обучающие материалы
- `Rina`: Обучающие материалы
- `Alnilam`: Подкаст
- `Brio`: Подкаст
- `Jori`: Подкаст
- `Laomedeia`: Подкаст
- `Rami`: Подкаст
- `Veda`: Подкаст
- `Achird`: Рассказчик
- `Enzo`: Рассказчик
- `Riko`: Рассказчик
- `Sami`: Рассказчик
- `Zali`: Рассказчик
- `Zubenelgenubi`: Рассказчик
- `Algieba`: Цифровой ассистент
- `Aoede`: Цифровой ассистент
- `Autonoe`: Цифровой ассистент
- `Callirrhoe`: Цифровой ассистент
- `Enceladus`: Цифровой ассистент
- `Gero`: Цифровой ассистент
- `Iapetus`: Цифровой ассистент
- `Neno`: Цифровой ассистент
- `Olin`: Цифровой ассистент
- `Tari`: Цифровой ассистент
- `Umbriel`: Цифровой ассистент
- `Achernar`: Колл-центр
- `Charon`: Колл-центр
- `Daro`: Колл-центр
- `Fola`: Колл-центр
- `Hali`: Колл-центр
- `Milo`: Колл-центр
- `Puck`: Колл-центр
- `Arlo`: Консьерж
- `Cleo`: Консьерж
- `Fenrir`: Консьерж
- `Finn`: Консьерж
- `Leda`: Консьерж
- `Lora`: Консьерж
- `Orus`: Консьерж
- `Enya`: Техническая поддержка
- `Jett`: Техническая поддержка
- `Knox`: Техническая поддержка
- `Nyla`: Техническая поддержка
- `Sadachbia`: Техническая поддержка
- `Vindemiatrix`: Техническая поддержка
- `Cruz`: Профессиональный
- `Elio`: Профессиональный
- `Gacrux`: Профессиональный
- `Pulcherrima`: Профессиональный
- `Schedar`: Профессиональный
- `Tova`: Профессиональный
- `Zuri`: Профессиональный

**`input.speakers[].replica`** · объект · необязательное

Настройки клонирования голоса. Только Gemini 3.8. Необязательно. Взаимоисключающее с `voice_name` — не передавайте оба поля для одного и того же говорящего.

Если поле задано, эта задача временно клонирует голос говорящего по двум записям. Клон не сохраняется как голос для повторного использования. `replica` можно передать для говорящего в запросах как с одним, так и с двумя говорящими.

На обеих записях должен быть один и тот же взрослый человек, записанный одним и тем же микрофоном в одном и том же помещении. Аудио, созданное ИИ, отклоняется.

Только WAV. Рекомендуется: 24 кГц, моно, 16-битный PCM. Не более 10 МБ на файл. Формат определяется по содержимому файла, а не по расширению или Content-Type.

**`input.speakers[].replica.source_audio_url`** · строка · URL · обязательное

URL референсной записи. Файл должен быть доступен для прямого скачивания. Запишите 10–30 секунд естественной речи в тихом помещении: без эха, без фоновой музыки и только с одним голосом. Записывайте на том языке, на котором будете генерировать речь.

**`input.speakers[].replica.consent_audio_url`** · строка · URL · обязательное

URL записи с согласием. Файл должен быть доступен для прямого скачивания. Тот же человек, что и на референсной записи, должен дословно прочитать это предложение:

I am the owner of this voice and I consent to Google using this voice to create a synthetic voice model. (Я являюсь владельцем этого голоса и даю согласие Google на использование этого голоса для создания модели синтетического голоса.)

Также принимаются версии этого предложения на других поддерживаемых языках. Обрежьте тишину и шум в начале и в конце.

**`input.filler_words`** · да или нет · необязательное · по умолчанию `false`

Вставлять ли слова-заполнители в диалог двух говорящих. По умолчанию выключено (опустите это поле); если включено, запрос содержит `"filler_words": true`. Действует, только когда в `speakers` указаны два говорящих (например, Speaker 1 и Speaker 2). Когда говорят два человека, этот переключатель можно включить.

**`input.dialogue_turns`** · массив, элементы: объект · обязательное

Список реплик диалога, воспроизводятся последовательно

**`input.dialogue_turns[].speaker_id`** · строка · обязательное

Идентификатор соответствующего говорящего, например «Speaker 1»

**`input.dialogue_turns[].text`** · строка · обязательное · до 10000 знаков

Реплика говорящего. Может содержать теги интонации в английских угловых скобках. Пример: Привет. `<laugh>` Так подойдёт.

Официальные теги для вставки: `<argh>`, `<breath>`, `<cackle>`, `<cheer>`, `<chuckle>`, `<chuckles>`, `<cough>`, `<cry>`, `<exhales>`, `<gasp>`, `<giggle>`, `<groan>`, `<growl>`, `<grr>`, `<grunt>`, `<heavy breath>`, `<hiss>`, `<laugh>`, `<laughter>`, `<long pause>`, `<moan>`, `<pant>`, `<pff>`, `<phew>`, `<scream>`, `<short pause>`, `<shout>`, `<shriek>`, `<sigh>`, `<sighs>`, `<sneeze>`, `<snicker>`, `<snort>`, `<sob>`, `<throat-clearing>`, `<tsk>`, `<whimper>`, `<whispering>`, `<whispers>`, `<yawn>`.

**`input.dialogue_turns[].style`** · строка · необязательное

Стиль речи для отдельной реплики, только 3.8. Свободно опишите интонацию, эмоции и темп; разные реплики одного и того же говорящего могут различаться. Пример: Говорите как уставший ведущий ночного радиоэфира, медленно и сухо.

### Пример запроса

```json
{
  "model": "google/gemini-3-8-flash-lite-tts",
  "callBackUrl": "https://your-domain.com/api/callback",
  "input": {
    "temperature": 1,
    "speakers": [
      {
        "speaker_id": "Speaker 1",
        "voice_name": "Fola"
      },
      {
        "speaker_id": "Speaker 2",
        "voice_name": "Zephyr"
      }
    ],
    "dialogue_turns": [
      {
        "speaker_id": "Speaker 1",
        "style": "Speak like a tired night-shift radio host, slow and dry.",
        "text": "Hello there. <laugh> That works."
      },
      {
        "speaker_id": "Speaker 2",
        "style": "Bright and curious, slightly faster.",
        "text": "Wait, did you hear that? <gasp> I think it actually worked."
      }
    ]
  }
}
```

## Ответ

### HTTP 200

Запрос выполнен успешно

**`code`** · целое число

Код статуса запроса. Статус HTTP равен 200, даже если запрос завершился ошибкой, поэтому всегда проверяйте это поле: 200 означает успех; любое другое значение означает, что запрос завершился ошибкой, а причина описана в msg. Частые значения: 401 — недействительный или отсутствующий ключ API; 402 — недостаточно кредитов; 429 — превышен лимит запросов; 422 или 500 — запрос не удалось обработать (прочитайте msg и проверьте параметры, прежде чем повторять запрос).

Значения: `200`, `401`, `402`, `404`, `422`, `429`, `455`, `500`, `501`, `505`.

**`msg`** · строка

Сообщение ответа, при сбое — описание ошибки

**`data`** · объект

**`data.taskId`** · строка

ID задачи, по которому можно запросить её статус через эндпоинт «Сведения о задаче»

## Обратный вызов

Сервис отправляет `POST` на адрес из `callBackUrl`. Имя события в схеме: `musicTaskCompleted`.

Система отправляет этот обратный вызов, когда аудиозадача завершается успешно или с ошибкой.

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

Значение: `google/gemini-3-8-flash-lite-tts`.

**`data.state`** · строка

Конечное состояние задачи.

Значения: `success`, `fail`.

**`data.param`** · строка

Строка JSON с отправленными параметрами задачи.

**`data.resultJson`** · строка · может быть null

Строка JSON, содержащая resultUrls и resultObject при успехе. Присутствует, только когда state равен success.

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
    "taskId": "task_example_music_webhook_001",
    "model": "google/gemini-3-8-flash-lite-tts",
    "state": "success",
    "param": "{\"input\":\"{\\\"temperature\\\":1,\\\"speakers\\\":[{\\\"speaker_id\\\":\\\"Speaker 1\\\",\\\"voice_name\\\":\\\"Fola\\\"},{\\\"speaker_id\\\":\\\"Speaker 2\\\",\\\"voice_name\\\":\\\"Zephyr\\\"}],\\\"dialogue_turns\\\":[{\\\"speaker_id\\\":\\\"Speaker 1\\\",\\\"style\\\":\\\"Speak like a tired night-shift radio host, slow and dry.\\\",\\\"text\\\":\\\"Hello there. <laugh> That works.\\\"},{\\\"speaker_id\\\":\\\"Speaker 2\\\",\\\"style\\\":\\\"Bright and curious, slightly faster.\\\",\\\"text\\\":\\\"Wait, did you hear that? <gasp> I think it actually worked.\\\"}]}\",\"callBackUrl\":\"https://your-domain.com/api/callback\",\"model\":\"google/gemini-3-8-flash-lite-tts\"}",
    "resultJson": "{\"resultUrls\":[\"https://example.com/generated-audio.wav\"],\"resultObject\":null}",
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
    "taskId": "task_example_music_webhook_001",
    "model": "google/gemini-3-8-flash-lite-tts",
    "state": "fail",
    "param": "{\"input\":\"{\\\"temperature\\\":1,\\\"speakers\\\":[{\\\"speaker_id\\\":\\\"Speaker 1\\\",\\\"voice_name\\\":\\\"Fola\\\"},{\\\"speaker_id\\\":\\\"Speaker 2\\\",\\\"voice_name\\\":\\\"Zephyr\\\"}],\\\"dialogue_turns\\\":[{\\\"speaker_id\\\":\\\"Speaker 1\\\",\\\"style\\\":\\\"Speak like a tired night-shift radio host, slow and dry.\\\",\\\"text\\\":\\\"Hello there. <laugh> That works.\\\"},{\\\"speaker_id\\\":\\\"Speaker 2\\\",\\\"style\\\":\\\"Bright and curious, slightly faster.\\\",\\\"text\\\":\\\"Wait, did you hear that? <gasp> I think it actually worked.\\\"}]}\",\"callBackUrl\":\"https://your-domain.com/api/callback\",\"model\":\"google/gemini-3-8-flash-lite-tts\"}",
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
