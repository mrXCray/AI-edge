---
kind: translation
source_id: deepm
source_card: _sources/deepm.md
title: "DeepSeek-V4.1-Flash-1214"
original_title: "DeepSeek-V4.1-Flash-1214"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/deepm/deepm.original.md
original_sha256: 3b515c44cfa7b9ada6ba9c67332e42e49411c2248d083f8beba323a4c36bb188
sources:
  - https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
tags: [source, models, weights, evaluation]
translator: claude
---

# DeepSeek-V4.1-Flash-1214

[Оригинал](deepm.original.md) · [Источник](../../../_sources/deepm.md)

> Примечание переводчика: YAML-шапка Hugging Face (license: mit, library_name: transformers, pipeline_tag: image-text-to-text), HTML-логотип, значки (Homepage, Chat, Hugging Face, Twitter, License) и служебные комментарии markdownlint опущены. Относительные ссылки заменены абсолютными ссылками на репозиторий модели. Рисунок с парето-границей (assets/dsv41_pareto.png) совпадает с графиком из [новости DeepSeek](../deep/deep.ru.md), вставлен тот же файл.

## Введение

**DeepSeek-V4.1-Flash-1214** — обновлённый релиз на базе [**DeepSeek-V4.1-Flash**](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) и [**DeepSeek-V4.1-Flash-1017**](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017), системно устраняющий ключевые ограничения прежних версий. По нашим бенчмаркам DeepSeek-V4.1-Flash-1214 в целом достигает уровня открытых моделей, в несколько раз превосходящих её по размеру, хотя всё ещё уступает ведущим проприетарным моделям.

| Бенчмарк | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Terminal-Bench 4.1 | 61.1 | 39.2 | 56.6 | 68.2 | 61.5 | 66.4 |
| Terminal-Bench Science 0.1 | 46.5 | 11.3 | 42.9 | 38.1 | 67.1 | 63.3 |
| SWE-sweep | 13.1 | 4.9 | 3.9 | 2.9 | 11.6 | 10.1 |
| OSWorld V2.1 | 83.3<sup>*</sup> | 74.9<sup>*</sup> | 80.0 | 79.6 | 75.5<sup>*</sup> | 87.2<sup>*</sup> |
| THU-ResearchMath | 65.7 | 42.7 | 44.3 | 53.9 | 86.2 | 81.3 |

_Бенчмарки кодирующих агентов для DeepSeek-V4.1-Flash-1214 оценены с обвязкой Claude Code. В OSWorld V2.1 результаты со звёздочкой <sup>*</sup> получены на официальном офлайн-подмножестве (82 задачи без доступа к интернету), чтобы модели не могли находить ответы в сети; результаты без звёздочки взяты из соответствующих официальных отчётов. THU-ResearchMath — закрытый бенчмарк Университета Цинхуа из 65 математических задач исследовательского уровня._

По сравнению с DeepSeek-V4.1-Flash-1017 модель DeepSeek-V4.1-Flash-1214 сохраняет сопоставимую суммарную длину вывода, но за счёт параллельного вызова инструментов существенно сокращает число обменов при вызове инструментов и время ожидания, резко уменьшая сквозное время выполнения задач.

![Точность против времени выполнения](../../../_media/deep/deepseek-1214-perf-time.png)

*Существенное улучшение парето-границы «качество — время по часам» на задачах программирования (DeepSWE v1.1) и долгого горизонта (Terminal-Bench 4.1).* (Рисунок: «Качество в зависимости от времени по часам, парето-граница на DeepSWE v1.1 и Terminal-Bench 4.1».)

## Кодирование промпта

В папке [`encoding`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/encoding/README.md) находится самодостаточная эталонная реализация на Python (`encoding.py`) с тестами для многоходовых диалогов, вызова инструментов, режима рассуждений, числового уровня усилия рассуждений (reasoning effort), системных сообщений в середине диалога и чередующегося с текстом содержимого-изображений. Мы также включили шаблон чата в формате Jinja ([`chat_template.jinja`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/chat_template.jinja)) — только для справки; при любых расхождениях авторитетной является реализация в `encoding`.

Для production-использования мы дополнительно выпускаем [deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe) — набор библиотек на Rust с привязками к Python, который реализует тот же формат промптов в виде поддерживаемого инструментария с учётом протоколов. Он преобразует запросы Messages, Chat Completions и Responses API в формат Conversation, кодирует их в промпты или идентификаторы токенов DeepSeek V4 и V4.1 и разбирает вывод модели обратно в полные или потоковые ответы — с учётом рассуждений, вызовов инструментов, изображений и параметров генерации. Инференс модели, выполнение инструментов и HTTP-транспорт остаются на стороне вызывающего кода.

## Минимальный инференс

Инструкции по конвертации весов и локальному запуску инференса см. в папке [`inference`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/inference/README.md).

**Рекомендуемые параметры сэмплирования:**

| Параметр | Значение |
| :--- | :--- |
| `temperature` | 1.0 |
| `top_p` | 1.0 |
| `context_window` | 1M токенов |
| `max_tokens` | ≥ 256K |

## Лицензия

Этот репозиторий и веса модели распространяются по [лицензии MIT](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/LICENSE).

## Цитирование

```bibtex
@misc{deepseekai2026deepseekv41flash,
      title={DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression},
      author={DeepSeek-AI},
      year={2026},
}
```

## Контакты

Если у вас есть вопросы, создайте issue или напишите нам: [service@deepseek.com](mailto:service@deepseek.com).
