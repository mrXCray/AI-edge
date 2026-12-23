---
kind: translation
source_id: deepoct
source_card: _sources/deepoct.md
title: "DeepSeek-V4.1-Flash-1017: программирование «по желанию» становится реальностью"
original_title: "DeepSeek-V4.1-Flash-1017: Wish-Driven Programming Made Real"
date: '2026-10-17'
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/deepoct/deepoct.original.md
original_sha256: a51ea071cc7dc655c7bbd0c1687ccba6f5d82718e087d06e4548a0363a366b8b
sources:
  - https://api-docs.deepseek.com/news/news261017/
tags: [source, models, agents, api]
translator: claude
---

# DeepSeek-V4.1-Flash-1017: программирование «по желанию» становится реальностью

[Оригинал](deepoct.original.md) · [Источник](../../../_sources/deepoct.md)

> Примечание переводчика: из заголовков убраны служебные якорные ссылки сайта; у примеров 1–4 в оригинале только заголовок и анимация без описания. Таблица, график и четыре анимации вставлены на свои места, числа таблицы переписаны с изображения.

## 🚀 DeepSeek-V4.1-Flash-1017 уже здесь!

Более высокие результаты на бенчмарках, более быстрое выполнение задач и более короткие выводы, чем у предыдущей версии, — улучшение по Парето по качеству и стоимости. Теперь доступна на нашем сайте, в приложении и в API.

🛠️ Оптимизирована для DeepSeek Harness, Tencent CodeBuddy, WorkBuddy и других. Для наилучшей работы с новой моделью обновитесь до DeepSeek Harness v0.2.1-rc.1 или новее.

![Таблица бенчмарков DeepSeek-V4.1-Flash-1017](../../../_media/deepoct/deepseek-1017-benchmarks.png)

*Таблица бенчмарков с изображения. Жирным выделен лучший результат в строке.*

| Бенчмарк | V4.1-Flash-1017 | V4.1-Flash | Kimi K3 | GLM 5.3 | GPT 5.6-Sol | Claude Opus 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| HLE, без инструментов | 42,6 / 44,0* | 36,8 / 39,1* | 43,5 | 42,0* | 44,5 | **56,3** |
| Terminal-Bench 4.0 | 42,3 | 31,2 | 12,6 | 37,9 | 39,9 | **51,8** |
| DeepSWE v1.1 | **77,0** | 74,2 | 67,5 | 66,9 | 73,0 | 74,0 |
| ProgramBench | 29,1 | 20,3 | 17,5 | 19,0 | 23,0 | **37,0** |
| NL2Repo-Bench | 68,2 | 65,4 | 58,0 | 58,0 | 56,8 | **75,3** |
| Automation-Bench V1.0.6 | **60,5** | 54,8 | 46,7 | 48,8 | 45,8 | 50,3 |
| Agents' Last Exam | **35,4** | 31,8 | 27,6 | 28,5 | 26,7 | 28,6 |
| Apex Bench v1.1 | **72,1** | 64,6 | 47,8 | 56,6 | 54,3 | 65,8 |
| Chartography, с инструментами | 83,0 | 78,9 | 68,1 | — | 79,9 | **84,0** |
| BabyVision, с инструментами | 92,5 | 89,6 | 85,7 | — | 88,9 | **94,1** |
| ZeroBench-main, с инструментами | 51,0 | 49,0 | 41,0 | — | **53,0** | 52,0 |

\* Текстовое подмножество HLE. Terminal-Bench 4.0 запускали в обвязке Claude Code, DeepSWE в Mini-SWE-V2, ZeroBench-main считали по Pass@5.

![Точность против стоимости задачи на DeepSWE v1.1](../../../_media/deepoct/deepseek-1017-perf-cost.png)

*DeepSWE v1.1, обвязка mini_swe_v2: доля решённых с первой попытки (Pass@1) против средней стоимости задачи в долларах, шкала логарифмическая. На графике подписан один результат, 77,0% у версии 1017 при уровне max; остальные значения в таблице сняты с осей и приблизительны. Данные публичного рейтинга DeepSWE v1.1 на 22 сентября 2026 года, у моделей GPT из графика OpenAI.*

| Модель | Low | High | Max |
| --- | ---: | ---: | ---: |
| V4.1-Flash-1017 | ≈72,5% за ≈0,11 $ | ≈73% за ≈0,15 $ | 77,0% за ≈0,20 $ |
| V4.1-Flash | ≈67% за ≈0,22 $ | ≈70% за ≈0,29 $ | ≈74% за ≈0,50 $ |

## 🎮 Создание полноценных проектов с нуля

DeepSeek-V4.1-Flash-1017 использует обучение с подкреплением с самообратной связью (self-feedback), чтобы улучшить сквозную разработку проектов — от создания игр до 3D-моделирования.

Посмотрите в действии 👇

**Пример 1: 3D-модель Запретного города**

![Запретный город](../../../_media/deepoct/deepseek-1017-case1-forbidden-city.gif)

**Пример 2: веб-гоночная игра**

![Веб-гоночная игра](../../../_media/deepoct/deepseek-1017-case2-racing.gif)

**Пример 3: воссоздание Portal 2 на движке Godot**

![Portal 2 на Godot](../../../_media/deepoct/deepseek-1017-case3-portal.gif)

**Пример 4: Valley of Ages — 3D-сцена, прослеживающая эволюцию от доисторических времён до современной эпохи**

![Valley of Ages](../../../_media/deepoct/deepseek-1017-case4-valley.gif)

## 🔍 API Search и Fetch теперь открыты для всех!

Работают на нашей собственной поисковой системе, обслуживающей сотни миллионов запросов в день по всему миру.

💰 Каждая конечная точка: 0,75 доллара за 1000 вызовов.

📖 Документация: [API Guides - Search & Fetch](https://api-docs.deepseek.com/guides/search/)

📌 Вызовы Search и Fetch через серверные инструменты в DeepSeek Harness, Claude Code и Codex в настоящее время бесплатны для пользователей API DeepSeek. Тарификация начнётся **31 октября 2026 г. в 16:00 UTC**.

## 🔓 Выпуск с открытым исходным кодом

Получите DeepSeek-V4.1-Flash-1017:

🤗 Hugging Face: [https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)

🔗 ModelScope: [https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017)
