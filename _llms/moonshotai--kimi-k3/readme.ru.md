---
kind: translation
source_id: kimirepo
source_card: _sources/kimirepo.md
title: "Kimi K3"
original_title: "Kimi K3"
date: null
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _llms/moonshotai--kimi-k3/readme.md
original_sha256: 849a303d849486aac61d1f0c253e3a1148ca59e801be807151c2dc3cce57ccb2
sources:
  - https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/README.md
tags: [source, models, architecture]
translator: claude
---

# Kimi K3

[Оригинал](readme.md) · [Источник](../../_sources/kimirepo.md)

> Примечание переводчика: в начале оригинала опущены логотип и декоративные значки-ссылки (Chat, Homepage, Hugging Face, Twitter, Discord, ModelScope, License). Относительные ссылки на файлы репозитория заменены абсолютными ссылками на GitHub. HTML-таблицы оригинала преобразованы в таблицы Markdown, названия бенчмарков и моделей оставлены без перевода.

[Технический блог](https://www.kimi.com/blog/kimi-k3) | **[Полный отчёт](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/k3_tech_report.pdf)**

## 1. Введение в модель

Kimi K3 — это мультимодальная агентная модель с открытыми весами и нативной мультимодальностью, наша самая мощная модель на сегодняшний день. Это модель на 2,8 трлн параметров, построенная на Kimi Delta Attention (KDA) и Attention Residuals (AttnRes), с нативными возможностями работы со зрением и контекстным окном в 1 млн токенов. Это первая в мире открытая модель класса 3T, предназначенная для передового интеллекта в долгосрочном программировании, интеллектуальной работе и рассуждении.

### Ключевые особенности

- **Новая архитектура**: Kimi K3 построена на Kimi Delta Attention (KDA) и Attention Residuals (AttnRes) и масштабирует разреженность MoE с помощью фреймворка Stable LatentMoE, активирующего 16 из 896 экспертов, что даёт примерно 2,5-кратное улучшение общей эффективности масштабирования по сравнению с Kimi K2.
- **Долгосрочное программирование**: при минимальном контроле со стороны человека Kimi K3 выдерживает длительные инженерные сессии, ориентируется в огромных репозиториях и управляет терминальными инструментами — от оптимизации GPU-ядер и разработки компиляторов до разработки игр с визуальной обратной связью (vision-in-the-loop), CAD и даже проектирования чипов.
- **Агентная интеллектуальная работа**: Kimi K3 продвигает сквозную интеллектуальную работу: готовит глубокие исследования с интерактивными визуализациями, виджетами и дашбордами, а также моушн-дизайн и видеомонтаж благодаря своей нативной мультимодальной архитектуре.
- **Нативная мультимодальность и длинный контекст**: Kimi K3 понимает текст, изображения и видео в рамках одной модели и поддерживает контекстное окно в 1 млн токенов.
- **Открытые веса передового уровня**: мы публикуем полные веса Kimi K3 по лицензии Kimi K3 License, делая передовой интеллект открыто доступным для исследований, развёртывания и дальнейших инноваций.

## 2. Краткое описание модели

| Параметр | Значение |
|---|---|
| Архитектура | Mixture-of-Experts (MoE) |
| Всего параметров | 2.8T |
| Активных параметров | 104B |
| Число слоёв | 93 |
| Число плотных (dense) слоёв | 1 |
| Состав слоёв внимания | 69 KDA + 24 Gated MLA |
| Скрытая размерность внимания | 7168 |
| Число голов внимания | 96 |
| Латентная размерность MoE | 3584 |
| Скрытая размерность MoE (на эксперта) | 3072 |
| Число экспертов | 896 |
| Выбираемых экспертов на токен | 16 |
| Число общих (shared) экспертов | 2 |
| Размер словаря | 160K |
| Длина контекста | 1048576 |
| Механизм внимания | KDA и Gated MLA |
| Функция активации | SiTU-GLU |
| Визуальный энкодер | MoonViT-V2 |
| Параметров визуального энкодера | 401M |
| Квантизация | веса MXFP4 / активации MXFP8 (квантизация с учётом обучения, quantization-aware training) |
| Модальность | текст, изображение |

## 3. Результаты оценки

| Бенчмарк | Kimi K3 (max) | Claude Fable 5 (max, w/ fallback) | GPT-5.6 Sol (max) | Claude Opus 4.8 (max) | GPT-5.5 (xhigh) | GLM-5.2 (max) |
|---|---|---|---|---|---|---|
| **Рассуждение и знания** | | | | | | |
| GPQA Diamond | 93.5 | 92.6 | 94.1 | 91.0 | 93.5 | 91.2 |
| CritPt | 23.4 | 28.6 | 32.3 | 20.9 | 27.1 | 20.9 |
| AA-LCR | 74.7 | 70.0 | 73.7 | 67.7 | 74.3 | 71.3 |
| HLE-Full | 43.5 / 56.0 | 53.3 / 63.0 | 44.5 / 58.0 | 49.8 / 57.9 | 41.4 / 52.2 | — |
| **Программирование** | | | | | | |
| DeepSWE | 67.5 | 70.0 | 73.0 | 59.0 | 67.0 | 46.2 |
| ProgramBench | 77.8 | 76.8 | 77.6 | 71.9 | 70.8 | 63.7 |
| Terminal-Bench 2.1 | 88.3 | 88.0 | 88.8 | 84.6 | 83.4 | 82.7 |
| FrontierSWE | 81.2 | 86.6 | 71.3 | 66.7 | 64.9 | 67.3 |
| SWE-Marathon | 42.0 | 35.0 | 39.0 | 40.0 | 14.0 | 13.0 |
| PostTrainBench | 36.6 | 41.4 | 34.6 | 34.1 | 28.4 | 34.3 |
| MLS-Bench-Lite | 48.3 | 49.9 | 46.2 | 42.8 | 35.5 | 40.4 |
| SciCode | 58.7 | 60.2 | 56.1 | 53.5 | 56.1 | 50.5 |
| Kimi Code Bench 2.0 | 72.9 | 76.9 | 64.8 | 71.7 | 69.0 | 64.2 |
| **Агентные задачи** | | | | | | |
| BrowseComp | 91.2 | 88.0 | 90.4 | 84.3 | 84.4 | — |
| DeepSearchQA (F1) | 95.0 | 94.2 | — | 93.1 | — | — |
| ResearchRubrics | 76.2 | — | 73.8 | 73.5 | 64.0 | 71.1 |
| GDPval-AA v2 (Elo) | 1686 | 1747 | 1736 | 1593 | 1491 | 1510 |
| Toolathlon-Verified | 76.5 | 77.9 | 74.9 | 76.2 | 73.5 | 59.9 |
| MCPMark-Verified | 94.5 | 87.4 | 92.9 | 76.4 | 92.9 | — |
| MCP-Atlas | 84.2 | 84.7 | 83.6 | 83.6 | 82.8 | 82.6 |
| AutomationBench | 30.8 | 29.1 | 29.7 | 27.2 | 22.7 | 12.9 |
| JobBench | 54.3 | 57.4 | 45.4 | 48.4 | 38.3 | 43.4 |
| AA-Briefcase (Elo) | 1548 | 1583 | 1495 | 1354 | 1158 | 1260 |
| Agents' Last Exam | 28.3 | 25.7† | 29.6 | 27.0 | 26.6 | 20.4 |
| APEX-Agents | 41.0 | 43.3 | 39.9 | 39.4 | 38.5 | 35.6 |
| OfficeQA Pro | 63.3 | 69.9 | 63.2 | 63.9 | 60.9 | 41.4 |
| SpreadsheetBench 2 | 34.8 | 34.7 | 32.4 | 31.6 | 29.1 | 28.1 |
| OSWorld-Verified | 84.8 | 85.0 | 83.0 | 83.4 | 79.0 | — |
| OSWorld 2.0 | 58.3 | 66.1 | 62.6 | 55.7 | 49.5 | — |
| SaaS-Bench | 60.1 | — | 61.4 | 56.1 | 43.8 | — |
| τ³-Banking | 33.4 | 26.8 | 33.0 | 27.6 | 31.3 | 26.8 |
| Harvey Lab-AA | 94.6 | 93.6 | 87.2 | 91.1 | 86.3 | 91.0 |
| CorpFin v2 | 71.6 | 71.8 | 64.4 | 66.7 | 68.4 | 66.1 |
| Finance Agent v2 | 54.4 | 56.3 | 53.8 | 53.9 | 51.8 | 49.7 |
| Legal Research Bench | 44.2 | 49.5 | 48.1 | 43.8 | 40.4 | 31.3 |
| **Зрение** | | | | | | |
| WorldVQA ForceAnswer | 51.0 | 56.7 | 41.8 | 39.1 | 38.5 | — |
| OmniDocBench | 91.1 | 89.8 | 85.8 | 87.9 | 89.4 | — |
| PerceptionBench | 58.5 | 57.2 | 59.7 | 47.2 | 55.8 | — |
| Video-MME (w. sub) | 90.0 | — | 89.5 | 86.0 | 89.3 | — |
| MMVU | 82.1 | — | 81.2 | 79.2 | 81.7 | — |
| BabyVision w/ python | 85.7 | 90.5 | 88.9 | 81.2 | 83.6 | — |
| MMMU-Pro | 81.6 / 83.4 | 81.2 / 86.5 | 83.0 / 84.6 | 78.9 / 82.7 | 81.2 / 83.2 | — |
| CharXiv (RQ) | 84.8 / 91.3 | 88.9 / 93.5 | 84.6 / 89.1 | 80.5 / 89.9 | 84.1 / 89.0 | — |
| MathVision | 94.3 / 97.8 | 94.8 / 98.6 | 95.8 / 97.8 | 86.7 / 97.1 | 92.2 / 96.8 | — |
| ZeroBench (pass@5) | 23.0 / 41.0 | 23.0 / 46.0 | 17.0 / 35.0 | 17.0 / 34.0 | 22.0 / 41.0 | — |

<details>
<summary><b>Примечания</b></summary>

Все результаты Kimi K3 получены при уровне рассуждения (reasoning effort) 'max' и temperature = 1,0. Для одношаговых задач, таких как GPQA Diamond, HLE-Full и визуальные бенчмарки без инструментов, мы устанавливаем top-p = 0,95; для агентных задач — top-p = 1,0. Для HLE-Full, MMMU-Pro, CharXiv (RQ), MathVision и ZeroBench в каждой ячейке приведены оценки без инструментов и с их использованием (универсальные инструменты для HLE-Full, Python для визуальных бенчмарков) — именно в таком порядке.

1. **Бенчмарки рассуждения и знаний**
   - **CritPt и AA-LCR.** Оценки взяты из [Artificial Analysis](https://artificialanalysis.ai/) по состоянию на 23 июля 2026 г.
2. **Бенчмарки по программированию**
   - **DeepSWE.** Kimi K3 оценивалась с использованием обвязки (harness) Kimi Code. Оценка GLM-5.2 взята из [блога о выпуске GLM-5.2](https://z.ai/blog/glm-5.2); все остальные оценки взяты из официальной [таблицы лидеров DeepSWE](https://deepswe.datacurve.ai/), по которой Kimi K3 набирает 67,3 с обвязкой mini-SWE-agent. Мы приводим задачи DeepSWE v1.1.
   - **Terminal-Bench 2.1.** Kimi K3 оценивалась с обвязкой Kimi Code. Для всех остальных моделей приводится лучший результат среди обвязок: GLM-5.2 с Claude Code ([блог о выпуске GLM-5.2](https://z.ai/blog/glm-5.2)); Claude Opus 4.8 и Claude Fable 5 с Terminus 2 ([Artificial Analysis](https://artificialanalysis.ai/evaluations/terminalbench-v2-1)); GPT-5.5 и GPT-5.6 Sol с Codex ([OpenAI](https://openai.com/index/previewing-gpt-5-6-sol/)).
   - **ProgramBench.** Kimi K3 оценивалась с обвязкой Kimi Code. Оценка GLM-5.2 взята из [блога о выпуске GLM-5.2](https://z.ai/blog/glm-5.2); все остальные оценки — из [Vals AI](https://www.vals.ai/benchmarks/programbench).
   - **SWE-Marathon.** Kimi K3, Claude Opus 4.8 и Claude Fable 5 оценивались с обвязкой Claude Code; GPT-5.6 Sol — с обвязкой Codex. Оценка GLM-5.2 взята из [блога о выпуске GLM-5.2](https://z.ai/blog/glm-5.2). Наша оценка основана на откалиброванной под H20 ветке [официальных задач](https://www.swe-marathon.org/) по состоянию на 9 июля 2026 г., до финального релиза v1.1: Docker-образы, пороги производительности и эталонные оракулы для GPU-задач были перекалиброваны под H20, тогда как валидаторы корректности и защиты от читерства остались без изменений. Кроме того, Claude Fable 5 сработал в режиме fallback на 35% задач в нашей оценке, что могло негативно повлиять на измеренную производительность.
   - **FrontierSWE.** Kimi K3 оценивалась с обвязкой Kimi Code, а GPT-5.6 Sol — с обвязкой Codex; все остальные результаты взяты из [FrontierSWE](https://www.frontierswe.com/). Оценки доминирования (dominance scores) пересчитаны из исходных оценок с помощью официального скрипта оценки и актуальны на 16 июля 2026 г.
   - **PostTrainBench.** Оценки GLM-5.2, GPT-5.5 и Claude Opus 4.8 взяты из официальных результатов [PostTrainBench](https://posttrainbench.com/). Kimi K3, Claude Fable 5 и GPT-5.6 Sol оценивались с помощью официальной реализации Harbor при максимальном уровне рассуждения, усреднено по трём запускам на GPU H20 (вместо H100 в официальной постановке) — Kimi K3 и Claude Fable 5 с обвязкой Claude Code, GPT-5.6 Sol — с обвязкой Codex.
   - **MLS-Bench-Lite.** Kimi K3 оценивалась с обвязкой Kimi Code; GLM-5.2 и модели Claude — с обвязкой Claude Code; GPT-5.5 и GPT-5.6 Sol — с обвязкой Codex.
   - **SciCode.** Оценки взяты из [Artificial Analysis](https://artificialanalysis.ai/) по состоянию на 23 июля 2026 г.
   - **Kimi Code Bench 2.0 (внутренний).** Kimi K3 оценивалась с обвязкой Kimi Code (с обвязкой Claude Code она набирает 73,7); GLM-5.2, Claude Opus 4.8 и Claude Fable 5 — с обвязкой Claude Code; GPT-5.5 и GPT-5.6 Sol — с обвязкой Codex. Все модели оценивались при максимальном уровне рассуждения, кроме GPT-5.5, для которой использована настройка «xhigh». Поскольку бенчмарк включает задачи по кибербезопасности и безопасности, мы также раскрываем долю отклонённых задач и задач с fallback: у Claude Fable 5 было 13 fallback и 1 отказ из 80 задач; 10 отказов из 80 задач попали в cyber guard GPT-5.6 Sol; у GPT-5.5 было 3 отказа из 80 задач.
3. **Агентные бенчмарки**
   - **OfficeQA Pro.** В каждом тестовом случае агенту предоставляется весь корпус PDF-файлов, при этом все PDF отображены как изображения и машиночитаемый текст недоступен.
   - **OfficeQA Pro и SpreadsheetBench 2.** Kimi K3, GLM-5.2, Claude Opus 4.8 и Claude Fable 5 оценивались с обвязкой Claude Code; GPT-5.5 и GPT-5.6 Sol — с обвязкой Codex.
   - **MCP-Atlas.** Все модели оценивались на публичном подмножестве из 500 задач с ограничением в 100 ходов, в качестве судьи использовалась Gemini 3.1 Pro.
   - **AutomationBench.** Все модели оценивались на публичном подмножестве из 600 задач, во всём остальном следуя официальной настройке на GitHub.
   - **BrowseComp.** Мы применяем стратегию сжатия контекста (context compaction), запускаемую при 300K токенов. При оценке с полным контекстным окном в 1M токенов и без управления контекстом Kimi K3 достигает 90,4. Результаты Claude Fable 5, Claude Opus 4.8, GPT-5.6 Sol и GPT-5.5 взяты у [Anthropic](https://www.anthropic.com/news/claude-fable-5-mythos-5) и [OpenAI](https://openai.com/index/gpt-5-6/).
   - **GDPval-AA v2, AA-Briefcase, τ³-Banking, Harvey Lab-AA и APEX-Agents.** Оценки взяты из [Artificial Analysis](https://artificialanalysis.ai/) и [таблицы лидеров APEX-Agents](https://www.mercor.com/apex/apex-agents-leaderboard/) по состоянию на 23 июля 2026 г. Для Harvey Lab-AA приводится доля пройденных критериев (criterion pass rate).
   - **CorpFin v2, Finance Agent v2 и Legal Research Bench.** Оценки взяты из [Vals AI](https://www.vals.ai/).
   - **Agents' Last Exam.** Оценки взяты из [официальной таблицы лидеров](https://agents-last-exam.org/leaderboard) по состоянию на 23 июля 2026 г.; мы приводим основную метрику таблицы — долю пройденных задач (pass rate). В таблице лидеров каждая модель сопоставлена с конкретной обвязкой: Kimi K3 — с Kimi Code; GPT-5.6 Sol и GPT-5.5 — с Codex; Claude Fable 5, Claude Opus 4.8 и GLM-5.2 — с Claude Code. <sup>†</sup> Запись Claude Fable 5 получена при уровне xhigh, при этом 40% задач помечены как выполненные с понижением (downgraded).
4. **Мультимодальные бенчмарки**
   - За исключением ZeroBench, который следует официальной постановке и запускается пять раз, все мультимодальные оценки усреднены по трём запускам. MMMU-Pro оценивается по официальному протоколу с сохранением исходного порядка входных данных и добавлением изображений перед текстовым вводом.
   - **PerceptionBench** — внутренний бенчмарк, сосредоточенный на атомарных способностях визуального восприятия.

</details>

## 4. Нативная квантизация MXFP4

Kimi K3 применяет квантизацию с учётом обучения (quantization-aware training) начиная с этапа SFT, используя веса MXFP4 с активациями MXFP8 для широкой совместимости с оборудованием.

## 5. Развёртывание

> [!Note]
> Вы можете получить доступ к API Kimi K3 на https://platform.kimi.ai, выбрав `kimi-k3`; мы предоставляем API, совместимый с OpenAI/Anthropic. В настоящее время Kimi K3 рекомендуется запускать на следующих движках инференса:

- [vLLM](https://github.com/vllm-project/vllm) — см. [рецепты](https://recipes.vllm.ai/moonshotai/Kimi-K3)
- [SGLang](https://github.com/sgl-project/sglang) — см. [cookbook](https://docs.sglang.io/cookbook/autoregressive/Moonshotai/Kimi-K3)
- [TokenSpeed](https://lightseek.org/tokenspeed) — см. [рецепты](https://lightseek.org/tokenspeed/recipes/models#kimi-k3)

---

## 6. Использование модели

В Kimi K3 режим размышления (thinking) всегда включён, и она возвращает `reasoning_content`. Уровень размышления настраивается полем запроса верхнего уровня `reasoning_effort`, которое поддерживает значения `"low"`, `"high"` и `"max"` (по умолчанию `"max"`).

Kimi K3 обучалась в режиме сохранённой истории размышлений (preserved thinking history). В многоходовых диалогах и при вызовах инструментов Kimi K3 требует, чтобы полное сообщение ассистента, возвращённое API, передавалось обратно в `messages` как есть — включая `reasoning_content` и `tool_calls`, а не только `content`:

```python
import openai

def chat_with_preserved_thinking(client: openai.OpenAI, model_name: str):
    messages = [
        {
            "role": "user",
            "content": "Tell me three random numbers."
        },
        {
            "role": "assistant",
            "reasoning_content": "I'll start by listing five numbers: 473, 921, 235, 215, 222, and I'll tell you the first three.",
            "content": "473, 921, 235"
        },
        {
            "role": "user",
            "content": "What are the other two numbers you have in mind?"
        }
    ]

    response = client.chat.completions.create(
        model=model_name,
        messages=messages,
        stream=False,
        max_tokens=4096,
        reasoning_effort="max",
    )
    # the assistant should mention 215 and 222 that appear in the prior reasoning content
    print(f"response: {response.choices[0].message.reasoning}")
    return response.choices[0].message.content
```

Полные руководства и примеры (визуальный ввод, структурированный вывод, partial mode, выбор инструмента, динамическая загрузка инструментов, кэширование контекста) см. в [Kimi K3 Quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-quickstart) и [Thinking Effort](https://platform.kimi.ai/docs/guide/use-thinking-effort).

### Фреймворк для кодинг-агентов

Лучше всего Kimi K3 работает с [Kimi Code CLI](https://www.kimi.com/code) в качестве агентного фреймворка. Мы тепло приглашаем вас попробовать: запустите Kimi Code в терминале и выберите Kimi K3 командой `/model`. Надеемся, вам понравится создавать продукты на Kimi K3, и будем рады вашей обратной связи!

---

## 7. Лицензия

И репозиторий с кодом, и веса модели выпущены по [лицензии Kimi K3 License](https://github.com/MoonshotAI/Kimi-K3/blob/3cb39dfd32e51c3328e2e4b4af21341247d06c43/LICENSE).

---

## 8. Связь с нами

Если у вас есть вопросы, обращайтесь по адресу [support@moonshot.ai](mailto:support@moonshot.ai).
