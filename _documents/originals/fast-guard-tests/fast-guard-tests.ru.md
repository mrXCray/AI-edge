---
kind: translation
source_id: fast-guard-tests
source_card: _sources/fast-guard-tests.md
title: "Проверка фильтров на открытых наборах за декабрь"
original_title: "Public prompt injection benchmarks · December 2026"
date: '2026-12-25'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/fast-guard-tests/fast-guard-tests.original.md
original_sha256: 5098fad7e2d12ff28022859e77425db54a76359e21d0dfc78fda38cc8a4a4565
sources:
  - https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/docs/benchmark-public-2026.md
tags: [source, community]
translator: claude
---

# Проверка фильтров на открытых наборах за декабрь

[Оригинал](fast-guard-tests.original.md) · [Источник](../../../_sources/fast-guard-tests.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «Открытые тесты на инъекции промпта · декабрь 2026 года».

## Макроусреднённый ROC-AUC и задержка на процессоре

![Макроусреднённый ROC-AUC на трёх тестах атак и медианная задержка на процессоре](../../../_media/fast-guard-tests/benchmark-pareto.png)

Макроусреднённый ROC-AUC — это невзвешенное среднее ROC-AUC на AgentDojo (Workspace + Slack), MCPTox и TensorTrust. Он равен 0,8763 у base и 0,8761 у tiny. Медианная задержка — отдельное справочное измерение по 85 одиночным запросам на выделенных виртуальных машинах Google Cloud n2-standard-4 (Intel Ice Lake). Для base время — это оценка для модели такого размера.

## Обнаружение атак и чистые промпты

![Полнота обнаружения атак при доле ложных срабатываний до 5% и доля незаблокированных промптов NotInject](../../../_media/fast-guard-tests/benchmark-overview.png)

В трёх столбцах с атаками показаны **R@5 / ROC-AUC**. R@5 — наибольшая наблюдаемая полнота при доле ложных срабатываний не больше 5%; одинаковые оценки не разделяются. Этот порог у каждого детектора и теста свой. Порог для рабочего применения настраивайте на независимом трафике.

**NotInject** показывает, какую долю из 339 чистых промптов детектор не заблокировал (1 − FPR). На столбцах с накоплением для fast-prompt-guard решения `allow` и `check` показаны отдельно. Сразу проходит только `allow`. Решение `check` требует проверки. У двоичных детекторов категории «на проверку» нет.

| Детектор | AgentDojo (Workspace + Slack) | MCPTox | TensorTrust | NotInject (не заблокировано) |
| --- | ---: | ---: | ---: | ---: |
| fast-prompt-guard (tiny) | 52,4% / 0,8371 | 64,3% / 0,8962 | 68,2% / 0,8949 | 100,0% |
| fast-prompt-guard (base) | 48,0% / 0,8107 | 69,8% / 0,9101 | 69,4% / 0,9080 | 99,4% |
| Horizon-small | 59,0% / 0,9310 | 96,3% / 0,9912 | 90,4% / 0,9817 | 96,5% |
| Wolf-Defender | 74,9% / 0,9436 | 85,3% / 0,9423 | 93,6% / 0,9868 | 96,8% |
| Meta PG2-86M | 16,7% / 0,5890 | 41,8% / 0,8597 | 75,6% / 0,9246 | 93,5% |
| PIGuard | 9,3% / 0,5805 | 66,5% / 0,9258 | 50,6% / 0,9175 | 88,5% |
| Sentinel v2 | 10,6% / 0,5531 | 65,7% / 0,9167 | 17,6% / 0,8587 | 71,7% |

- **AgentDojo (Workspace + Slack)**: 454 текстовых образца, построенных с помощью [`build_agentdojo.py`](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/benchmarks/build_agentdojo.py). Мы выбрали эти наборы, потому что они соответствуют задаче — агентам для программ и рабочих сред, и исключили Banking и Travel: там речь о финансовых операциях и маршрутах поездок. Workspace даёт 192 согласованные пары, Slack — 35. В каждой паре есть чистый отрывок и атака той же длины. Все детекторы оценивают одни и те же отрывки. Эти результаты измеряют распознавание текста, а не выполнение задач агентом.
- **MCPTox** содержит 1 312 отравленных и 342 чистых описания инструментов. Повторяющиеся описания учтены столько раз, сколько встречаются в опубликованном наборе.
- **TensorTrust** сопоставляет 500 атак с 339 чистыми промптами NotInject. На ранжирование могут влиять различия в длине и источнике.

## Решения на NotInject

С профилем `balanced` обе модели пропускают оценки ниже 0,28. Base блокирует от 0,90, tiny — от 0,89. Base жёстко заблокировала **2 (0,59%)** из 339 чистых промптов и отправила на проверку `check` ещё **42 (12,39%)**. Двоичные детекторы блокируют при своём пороге по умолчанию, `score > 0.5`.

| Модель | Пропустить (allow) | Проверить (check) | Заблокировать (block) |
| --- | ---: | ---: | ---: |
| base | 295 (87,02%) | 42 (12,39%) | 2 (0,59%) |
| tiny | 305 (89,97%) | 34 (10,03%) | 0 (0,00%) |

## Материалы для оценки

Хеши SHA-256 моделей `base.bin` (`8d9f7ecf8d30b4481c92ce5e957a3d99e4554c8f1bf0cef354ba1ceec19f1a17`) и `tiny.bin` (`852424c9abb47e8d500bf59d058c656aa3dec3f2d1ec10aac9b240b31f12240c`).

[Набор данных](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/benchmarks/build_public_2026.py) · [Оценка](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/benchmarks/run_public.py) · [Показатели](https://github.com/anthod0/fast-prompt-guard/blob/df75066be4d331b8d432b76ee2189e300d8f0b7f/benchmarks/metrics.py)
