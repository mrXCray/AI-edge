---
kind: article
title: Когда проверка запросов блокирует полезную работу
added: '2026-12-28'
date: '2026-12-26'
date_kind: обсуждение проекта и сравнение методик
sources:
- https://huggingface.co/jalendarreddy/argus-guard-4b/blob/62718cbe8e3a3c9859216477f0184d88ffd62d9b/README.md
- https://github.com/Jalendar10/argus-guard/blob/0c6ff1fa7b54be77fa5956eddab2b80957bcb402/README.md
- https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/docs/benchmark-public-2026.md
- https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/README.md
languages:
- en
tags:
- security
- community
- governance
- models
- evaluation
- lora
models:
- hf/2026-12-26/87/jalendarreddy--argus-guard-4b
- argus--guard-4b-mlx-lora
- argus--guard-4b-q8-0
- fast-prompt-guard--base
- fast-prompt-guard--tiny
related:
- articles/2026/guard-google.md
text_type: original_analysis_ru
---

# Когда проверка запросов блокирует полезную работу

2026-12-26 · проекты сообщества · [2026-W52](../../weeks/2026-W52.md) · [Безопасность](../../topics/05.md) · [Сообщество](../../topics/07.md) · [Веса](../../topics/02.md)

<!-- read -->
> **Читать полностью**
>
> - [Модель проверки текста, форматы весов и испытания](../../_documents/originals/argus-hf/argus-hf.ru.md) · перевод с английского · 5 мин · [оригинал](../../_documents/originals/argus-hf/argus-hf.original.md)
> - [Код и ограничения локальной модели проверки текста](../../_documents/originals/argus-repo/argus-repo.ru.md) · перевод с английского · 5 мин · [оригинал](../../_documents/originals/argus-repo/argus-repo.original.md)
> - [Проверка фильтров на открытых наборах за декабрь](../../_documents/originals/fast-guard-tests/fast-guard-tests.ru.md) · перевод с английского · 3 мин · [оригинал](../../_documents/originals/fast-guard-tests/fast-guard-tests.original.md)
> - [Локальная проверка англоязычных запросов в TypeScript](../../_documents/originals/fast-guard/fast-guard.ru.md) · перевод с английского · 2 мин · [оригинал](../../_documents/originals/fast-guard/fast-guard.original.md)
<!-- /read -->

26 декабря на Hacker News представили ARGUS Guard 4B. Двумя днями раньше там обсуждали fast-prompt-guard. Оба проекта проверяют текст перед передачей агенту. В опубликованных измерениях есть отдельные данные о том, сколько обычных сообщений защита пропускает, блокирует или передаёт на дополнительную проверку.

## Что произошло

Разработчик агентского приложения получает текст из двух источников. Первый — сам пользователь. Второй — внешние данные, например документ или ответ инструмента. Внутри них может встретиться фраза, похожая на распоряжение. Ошибкой будет и безусловно выполнить её, и каждый раз отказывать сотруднику в чтении рабочего документа из-за похожей формулировки.

В fast-prompt-guard проверка работает локально в среде TypeScript. Разработчик распространяет две версии весов, base и tiny. В промежутке между разрешением и запретом остаются тексты, требующие проверки. Для службы поддержки это очередь, которую надо учитывать при выборе настроек.

У ARGUS Guard другая схема. Автор дообучил языковую модель с четырьмя миллиардами параметров. В репозитории есть полные объединённые веса, адаптер LoRA для MLX и восьмибитный файл GGUF. Программная обвязка различает пропуск, очистку и блокировку. Если проверяющая модель недоступна, автор предусматривает передачу на рассмотрение.

## Цифры и условия

В [итоговом тесте ARGUS](../../_documents/originals/argus-hf/argus-hf.original.md) · [Перевод](../../_documents/originals/argus-hf/argus-hf.ru.md) было 900 примеров. При пороге 0,5 восьмибитная версия обнаружила 305 из 400 потенциально вредных запросов. Из 500 безопасных она ошибочно заблокировала 58, или 11,6%. Это наблюдение о конкретном наборе разработчика.

В [протоколе fast-prompt-guard](../../_documents/originals/fast-guard-tests/fast-guard-tests.original.md) · [Перевод](../../_documents/originals/fast-guard-tests/fast-guard-tests.ru.md) описан другой опыт. Из 339 безопасных сообщений NotInject вариант base пропустил 295, отправил на проверку 42 и заблокировал 2. У tiny соответствующие числа составили 305, 34 и 0. Отсутствие блокировок оставляет ручную работу по разбору спорных решений.

![Результаты автора fast-prompt-guard](../../_media/fast-guard-tests/benchmark-overview.png)

## Границы доказанного

Разные корпуса, пороги, категории решений и доли опасных запросов исключают прямое сравнение этих процентов. Результаты опубликовали авторы. Независимого повтора на одинаковом наборе при этой сверке нет. Оба проекта ориентированы преимущественно на английский. Поведение на смешанной русской и английской переписке требует проверки.

В [системе Google](guard-google.md) решение принимают и в момент обращения к инструменту. Проверка входного текста раньше по цепочке не располагает всеми сведениями об адресате и запрошенном действии.

## Что проверить

Составьте контрольную выборку из разрешённых обезличенных обращений, ответов поиска и описаний инструментов. Отдельно выделите письма с цитатами и обсуждениями правил безопасности. Пусть два эксперта заранее определят допустимое решение для каждой записи и разберут разногласия.

На общем наборе измерьте доли пропусков нарушений, ошибочных запретов и отправок на проверку. Умножьте последнюю долю на число обращений в смену и на среднее время разбора. Получится оценка нагрузки, которую можно сравнить с возможностями дежурной команды.

## Связанные материалы

[ARGUS Guard 4B](../../_llms/hf/2026-12-26/87/jalendarreddy--argus-guard-4b/index.md) · [ARGUS Guard 4B · MLX LoRA](../../_llms/argus--guard-4b-mlx-lora/index.md) · [ARGUS Guard 4B · Q8_0](../../_llms/argus--guard-4b-q8-0/index.md) · [fast-prompt-guard · base](../../_llms/fast-prompt-guard--base/index.md) · [fast-prompt-guard · tiny](../../_llms/fast-prompt-guard--tiny/index.md)

[Контроль действий в Google](guard-google.md) · [Таблица проектов](../../catalog/community/README.md)

## Источники

Авторское изложение по открытым материалам разработчиков. Русские переводы в очереди.

- Jalendar Reddy · [ARGUS Guard 4B](https://huggingface.co/jalendarreddy/argus-guard-4b/blob/62718cbe8e3a3c9859216477f0184d88ffd62d9b/README.md) · [Модель проверки текста, форматы весов и испытания](../../_sources/argus-hf.md) · [оригинал](../../_documents/originals/argus-hf/argus-hf.original.md) · [Перевод](../../_documents/originals/argus-hf/argus-hf.ru.md)
- Jalendar Reddy · [ARGUS Guard 4B](https://github.com/Jalendar10/argus-guard/blob/0c6ff1fa7b54be77fa5956eddab2b80957bcb402/README.md) · [Код и ограничения локальной модели проверки текста](../../_sources/argus-repo.md) · [оригинал](../../_documents/originals/argus-repo/argus-repo.original.md) · [Перевод](../../_documents/originals/argus-repo/argus-repo.ru.md)
- anthod0 · [Public prompt injection benchmarks · December 2026](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/docs/benchmark-public-2026.md) · [Проверка фильтров на открытых наборах за декабрь](../../_sources/fast-guard-tests.md) · [оригинал](../../_documents/originals/fast-guard-tests/fast-guard-tests.original.md) · [Перевод](../../_documents/originals/fast-guard-tests/fast-guard-tests.ru.md)
- anthod0 · [fast-prompt-guard](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/README.md) · [Локальная проверка англоязычных запросов в TypeScript](../../_sources/fast-guard.md) · [оригинал](../../_documents/originals/fast-guard/fast-guard.original.md) · [Перевод](../../_documents/originals/fast-guard/fast-guard.ru.md)
