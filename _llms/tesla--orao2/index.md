---
kind: model
title: Orao2
added: '2026-12-19'
id: tesla--orao2
name: Orao2
author: Университет Белграда · TESLA
info_url: https://presscentar.uns.org.rs/info/7525/projekat-tesla-donosi-nove-jezicke-modele-i-alate-za-srpski.html
research:
- https://presscentar.uns.org.rs/info/7525/projekat-tesla-donosi-nove-jezicke-modele-i-alate-za-srpski.html
- articles/2026/tesla.md
repositories: []
parameters:
  total_b: null
  active_b: null
purpose: Ответы на вопросы и резюмирование на сербском
modalities:
  input:
  - text
  output:
  - text
weights: []
history:
- date: '2026-11-26'
  event: related_publication
  note: articles/2026/tesla.md
sources:
- https://presscentar.uns.org.rs/info/7525/projekat-tesla-donosi-nove-jezicke-modele-i-alate-za-srpski.html
- https://www.uns.org.rs/desk/UNS-news/194604/jezicki-modeli-tesla-predstavljeni-u-pres-centru-uns-a-ai-alati-koji-prepoznaju-specificnosti-srpskog-jezika-i-olaksavaju-novinarska-istrazivanja.html
- https://huggingface.co/te-sla
- https://huggingface.co/te-sla/models
tags:
- models
status: announced
license: null
checked: '2026-12-21'
---

# Orao2

Генеративная языковая модель для сербского языка: отвечает на вопросы и резюмирует тексты. Её анонсировали 26 ноября 2026 года, но на 21 декабря веса так и не опубликованы.

[Указатель 2026-W48](../../catalog/models/2026-W48.md) · [К выпуску](../../weeks/2026-W48.md)

Параметры · не раскрыты.

Лицензия · не названа. Обещана лицензия, «допускающая широкое использование».

[Сведения об объекте](https://presscentar.uns.org.rs/info/7525/projekat-tesla-donosi-nove-jezicke-modele-i-alate-za-srpski.html)

## Что известно

Все сведения взяты из сообщения пресс-центра УНС от 26 ноября 2026 года ([перевод](../../_documents/originals/tsl/tsl.ru.md), [оригинал](../../_documents/originals/tsl/tsl.original.md)).

- Модель сделала команда Белградского университета в проекте TESLA. По типу это генеративная языковая модель. Словарь (токенизатор) построен специально для сербского, поэтому, по словам команды, модель «быстрее и экономичнее читает и пишет на сербском». Это раздел «Orao2: помощник, который „мыслит“ на сербском».
- Назначение: ответы на вопросы, резюмирование текстов и «различные задачи, которые ставят пользователи» (там же).
- Команда называет Orao2 «сейчас крупнейшей языковой моделью, специально адаптированной к сербскому языку» (лид сообщения). Размеров и сравнения с другими моделями в сообщении нет.
- Модель обучали на Национальной платформе ИИ (раздел об Orao2).
- Открытую публикацию обещали «в ближайшие дни» после 26 ноября (лид сообщения).

О той же презентации есть сообщение УНС. Orao2 в нём не упоминается, речь идёт о моделях и корпусах проекта в целом ([перевод](../../_documents/originals/tesla/tesla.ru.md), [оригинал](../../_documents/originals/tesla/tesla.original.md)).

## Чего в источниках нет

- **Число параметров.** Его не называют ни сообщение пресс-центра, ни сообщение УНС. До 21 декабря в карточке стояло 9 млрд. Вероятно, число перенесли с двух других моделей той же организации, `te-sla/serbian-emotion-qwen3.5-9b` и её адаптера LoRA. Это модели распознавания эмоций на базе Qwen3.5-9B под лицензией Apache-2.0, к Orao2 они не относятся ([список моделей te-sla на 21 декабря](../../_documents/feeds/metadata/te-sla-models.json)).
- **Веса.** На 21 декабря 2026 года у организации te-sla на Hugging Face 15 моделей, Orao2 среди них нет. Последние новые модели организации созданы 7 сентября 2026 года (тот же список). Страница организации, снятая 19 декабря по UTC, тоже показывала 15 моделей ([снимок](../../_documents/originals/srhf/srhf.original.md)).
- **Лицензия, оценки, данные обучения именно Orao2.** Сообщение называет только корпуса проекта: Kišobran (более 18 млрд слов) и Znanje (более 2 млрд слов). Какие из них вошли в обучение Orao2, не сказано ([перевод сообщения пресс-центра](../../_documents/originals/tsl/tsl.ru.md)).

## Упоминания и исследования

- 2026-11-26 · [Сербские языковые модели для поиска в архиве](../../articles/2026/tesla.md)
