---
kind: translation
source_id: qwenrepo
source_card: _sources/qwenrepo.md
title: "Qwen4"
original_title: "Qwen4"
date: '2026-12-04'
added: '2026-12-21'
languages: [en, ru]
translation_scope: full
original_path: _llms/qwen--qwen4-35b-a3b/readme.md
original_sha256: 92a64a835aff36c081a55401e8e6b366f1d99bf9e0544fa75b9e032d76b38763
sources:
  - https://github.com/QwenLM/Qwen4/blob/a2d8b7b6ebc9500b13725877f2cefacae5e72e25/README.md
tags: [source, models, architecture, weights]
translator: claude
---

# Qwen4

[Оригинал](readme.md) · [Источник](../../_sources/qwenrepo.md)

> Примечание переводчика: диаграмма результатов бенчмарков сохранена в [_media/qwen](../../_media/README.md) и показана из архива, числа с неё переписаны в таблицу. Остальные изображения README по-прежнему загружаются с сайтов издателя.

<div style="text-align: center">
  <p align="center">
    <a href="https://chat.qwen.ai/">💜 Qwen Studio</a> |
    <a href="https://huggingface.co/Qwen">🤗 Hugging Face</a> | 
    <a href="https://modelscope.cn/organization/qwen">🤖 ModelScope</a> | 
    <a href="https://github.com/QwenLM/Qwen/blob/main/assets/wechat.png">💬 WeChat (微信)</a> |
    <a href="https://discord.gg/CV4E9rpNSD">🫨 Discord</a>   
  </p>
</div>

Добро пожаловать в GitHub-репозиторий Qwen4.

## Введение

### Qwen4

Серия открытых моделей Qwen4 разделяет архитектуру и методы обучения с Qwen4-Max — нашей ультраразреженной флагманской моделью, созданной для долгосрочных агентных приложений и эффективного инференса и развивающей Qwen3.8-Flash-Next.

Qwen4 отличают следующие улучшения:

- **Эффективная архитектура модели**: благодаря гибриду линейного и разреженного внимания архитектура Qwen4 демонстрирует выдающуюся эффективность в сценариях с длинными последовательностями — инференс быстрее, а объём кэша резко меньше, что позволяет иметь нативное контекстное окно в 1 000 000 токенов. В сочетании с n-gram-эмбеддингами архитектура повышает качество модели без дополнительных вычислений и расхода памяти ускорителя.

- **Существенно усиленные долгосрочные агентные возможности**: реальная производительность труда охватывает практически все отрасли и профессии. На протяжении всей разработки Qwen4 мы глубоко изучали рабочие процессы интеллектуального труда, непрерывно расширяя границы знаний и возможностей модели, и добились значительного прогресса в сценариях, требующих устойчивой долгосрочной поставки результата, — с целью стать по-настоящему способным рабочим помощником. Qwen4 также показывает более сильные результаты в программировании визуальных и творческих артефактов, таких как фронтенд-разработка, 3D-моделирование и разработка игр с использованием профессионального ПО и инструментов.

- **Улучшенная эффективность по токенам**: Qwen4 существенно снижает общую стоимость выполнения задач. Задачам требуется меньше раундов взаимодействия, а внутри каждого раунда рассуждения заметно лаконичнее на всех уровнях усилия (effort), причём уровни теперь заметно лучше различаются между собой. Вместе с архитектурным выигрышем в эффективности инференса это позволяет выполнять задачи быстрее и дешевле.

### Qwen3.8-Flash-Next

В этом релизе мы открываем веса **Qwen3.8-Flash-Next** — мультимодальной MoE-модели, которая также служит ранним превью архитектуры **Qwen4**. 
Она играет ту же роль, какую [Qwen3-Next](https://qwen.ai/blog?id=qwen3-next) сыграла для Qwen3.5: 
представленный тогда гибридный дизайн **Gated DeltaNet + Gated Attention** с тех пор использовался во всех сериях Qwen3.5, Qwen3.6, Qwen3.7 и Qwen3.8.
Мы вновь публикуем архитектурные изменения заранее, чтобы сообщество могло изучить их до того, как на их основе будет построено полное семейство моделей Qwen4.

![Qwen3.8-Flash-Next Architecture](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.8-Flash-Next/architecture.png)

Qwen3.8-Flash-Next систематически улучшает модель по четырём направлениям — **внимание, остаточные связи, эмбеддинги и оптимизация** — повышая возможности модели и одновременно улучшая вычислительную эффективность, ёмкость модели и стабильность обучения:

- **Внимание.** Гибридная архитектура **GDN + QSA**. Gated DeltaNet (GDN) эффективно сжимает историю; **Qwen Sparse Attention (QSA)** с помощью сжатого лёгкого индексатора выбирает важный контекст на уровне микроблоков, существенно снижая стоимость внимания на длинных последовательностях.
- **Остаточные связи.** **Gated Residual (GR)** расширяет остаточный поток до 4 ветвей и управляет чтением и записью с помощью динамического гейта, усиливая межслойный поток информации и стабильность обучения.
- **Эмбеддинги.** **N-gram Embedding** обращается к таблице по локальному контексту, масштабируя ёмкость модели при очень малых дополнительных вычислениях; таблицу эмбеддингов можно выгружать в память хоста и совмещать с вычислениями модели за счёт асинхронной предвыборки.
- **Оптимизация.** Используется **оптимизатор Muon**, доработанный в части точности ортогонализации, разделения ролей между Muon и AdamW и разбиения объединённых параметров; закон масштабирования (scaling law) заново подогнан под новую архитектуру.

Qwen3.8-Flash-Next включает основную модель на **125B** параметров и дополнительные **51B** параметров N-gram-эмбеддингов, при этом на токен активируется **6B** параметров.
По сравнению с Qwen3.7-Plus Qwen3.8-Flash-Next существенно снижает как стоимость обучения, так и стоимость инференса — обучение занимает лишь около 1/9 прежних затрат, но при этом модель обеспечивает лучшие возможности в программировании и офисных задачах.

## Новости

- 2026-12-04: Qwen4-35B-A3B теперь доступна на [Hugging Face Hub](https://huggingface.co/collections/Qwen/qwen4) и [ModelScope](https://www.modelscope.cn/collections/Qwen/Qwen4). Подробности — в карточке модели.
- 2026-08-26: Мы выпустили Qwen3.8-Flash-Next. Подробности — в нашем [блоге](https://qwen.ai/blog?id=qwen3.8-flash-next).

## Модели

Официальные веса моделей выпускаются на:
- [🤗Hugging Face Hub](https://huggingface.co/Qwen): большинство фреймворков и приложений для LLM поддерживают автоматическую загрузку файлов модели с Hugging Face Hub по указанному идентификатору модели, например `Qwen/Qwen4-35B-A3B`.
  Файлы модели также можно скачать вручную с помощью `huggingface download` или `git clone`.
  Следуйте инструкциям на странице модели.
- [🤖ModelScope](https://www.modelscope.cn/organization/Qwen): пользователям, которые не могут получить доступ к Hugging Face Hub, мы настоятельно рекомендуем ModelScope.
  В поддерживаемых фреймворках загрузку с ModelScope можно включить переменными окружения, например `SGLANG_USE_MODELSCOPE=true` или `VLLM_USE_MODELSCOPE=true`.
  Файлы модели также можно скачать вручную с помощью `modelscope download` или `git clone`.
  Следуйте инструкциям на странице модели.

## Бенчмарки

### Открытые модели Qwen4

![Результаты бенчмарков Qwen4-35B-A3B](../../_media/qwen/qwen4-35b-a3b-score.png)

*Диаграмма из README: двенадцать бенчмарков, четыре модели. Изображение сохранено с сервера Qwen 21 декабря 2026 года. Числа над столбцами переписаны в таблицу ниже (прим. пер.).*

| Бенчмарк | Что проверяет | Qwen4-35B-A3B | Qwen3.8-Flash-Next | Qwen3.8-27B | Inkling2 Mini |
| --- | --- | ---: | ---: | ---: | ---: |
| DeepSWE v1.1 | разработка ПО | 61,8 | 58,7 | 42,2 | 48,2 |
| Terminal Bench 4.1 | агент в терминале | 21,2 | 24,2 | 5,6 | 5,6 |
| FrontierCode-AA 2.0 | разработка ПО | 16,1 | 27,1 | 14,9 | 15,1 |
| NL2Repo | разработка репозитория | 51,7 | 48,1 | 42,3 | 41,8 |
| Work360 | профессиональная работа | 42,9 | 43,7 | 37,1 | 30,4 |
| APEX Agents v1.1 | профессиональные агентные задачи | 59,0 | 61,0 | 47,5 | 50,9 |
| AA-Briefcase v1.1 (Elo) | профессиональная работа | 1486 | 1567 | 1391 | 1263 |
| AutomationBench-AA | автоматизация задач | 57,9 | 55,9 | 48,2 | 41,8 |
| HealthBench Professional | рассуждения в медицине | 47,4 | 34,8 | 29,8 | 45,7 |
| GPQA | рассуждения уровня аспирантуры | 86,9 | 91,7 | 89,2 | 86,9 |
| Chartography | понимание диаграмм | 27,8 | 24,6 | 27,8 | 22,1 |
| VideoIndex | понимание видео | 52,9 | 51,4 | 51,9 | 44,0 |

### Qwen3.8-Flash-Next

Подробные результаты оценки приведены в [блоге Qwen3.8-Flash-Next](https://qwen.ai/blog?id=qwen3.8-flash-next).

## Быстрый старт

### Официальные сервисы

Вы можете попробовать Qwen4 на наших официальных сайтах и оценить нативный опыт с дополнительными функциями.

#### Qwen API

[QwenCloud](https://www.qwencloud.com) обеспечивает первоклассную поддержку Qwen4 и совместим с различными спецификациями API, включая OpenAI и Anthropic, что упрощает опробование Qwen4 в ваших приложениях.

#### Qwen Code

[Qwen Code](https://qwen.ai/qwencode) — это ИИ-агент с открытым исходным кодом для терминала, оптимизированный для моделей Qwen. Он помогает разбираться в больших кодовых базах, автоматизировать рутину и быстрее выпускать продукты. Чтобы начать, следуйте [его документации](https://qwenlm.github.io/qwen-code-docs/).

#### QwenWork

Qwen3.8-Flash-Next теперь обеспечивает работу недавно запущенного режима «Standard» на [QwenWork](https://qwenwork.ai). QwenWork — это универсальная рабочая ИИ-платформа, запущенная Alibaba. Чтобы начать, следуйте [её документации](https://docs.qwenwork.ai/product-introduction).

### Локальное использование

#### Hugging Face Transformers

[`transformers`](https://huggingface.co/docs/transformers) служит фреймворком для определения моделей в современном ландшафте LLM с открытыми весами.
Он также включает функции инференса и обучения LLM. Появление в `transformers` возможностей serving заметно облегчает интеграцию новых моделей в вашу разработку. Подробнее см. в [руководстве по Serve CLI](https://huggingface.co/docs/transformers/serve-cli/serving).

#### llama.cpp

[`llama.cpp`](https://github.com/ggml-org/llama.cpp) позволяет выполнять инференс LLM с минимальной настройкой и передовой производительностью на широком спектре оборудования.
llama.cpp поддерживает Qwen4 (текст и зрение).
Ищите на Hugging Face Hub модели, названия которых оканчиваются на GGUF.

#### MLX (Apple Silicon)

Если вы работаете на Apple Silicon, [`mlx-vlm`](https://github.com/Blaizzy/mlx-vlm) поддерживает Qwen4 (зрение + текст). 
Оригинальные чекпойнты совместимы и могут быть сконвертированы. 
Вы также можете найти на Hugging Face Hub готовые квантованные версии, названия которых оканчиваются на MLX.

#### Unsloth

[Unsloth](https://unsloth.ai) содержит локальный интерфейс для запуска и обучения LLM и диффузионных моделей, включая Qwen4 и другие.
О запуске квантованных версий Qwen4 с Unsloth см. [руководство по Qwen4](https://unsloth.ai/docs/models/qwen4).

#### LiteRT-LM

[LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) — это готовая к промышленной эксплуатации высокопроизводительная среда выполнения LLM.
О запуске Qwen4 с LiteRT-LM см. [руководство по Qwen4](https://huggingface.co/blog/litert-community/qwen4-in-litertlm).
Модели в формате `.litertlm` также можно найти на Hugging Face Hub.

### Развёртывание

Qwen4 поддерживается несколькими фреймворками инференса для промышленного serving.

#### SGLang

[SGLang](https://github.com/sgl-project/sglang) — быстрый serving-фреймворк для больших языковых и визуально-языковых моделей.
С SGLang можно запустить сервер с OpenAI-совместимым API.

См. SGLang Cookbook по [запуску Qwen4-35B-A3B](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B).

#### vLLM

[vLLM](https://github.com/vllm-project/vllm) — высокопроизводительный и экономный по памяти движок инференса и serving для LLM.
С vLLM можно запустить сервер с OpenAI-совместимым API.

См. vLLM Recipes по [запуску Qwen4-35B-A3B](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B).

#### TokenSpeed

[TokenSpeed](https://github.com/lightseekorg/tokenspeed) — предельно быстрый движок инференса LLM.
С TokenSpeed можно запустить сервер с OpenAI-совместимым API.

См. TokenSpeed Recipes по [запуску Qwen4](https://lightseek.org/tokenspeed/recipes/models#qwen4).

### Дообучение

Для дообучения моделей методами SFT, DPO, GRPO и др. мы рекомендуем использовать фреймворки [Unsloth](https://github.com/unslothai/unsloth), [Swift](https://github.com/modelscope/swift), [Llama-Factory](https://github.com/hiyouga/LLaMA-Factory).

## Лицензионное соглашение

Файл лицензии, выпущенный вместе с весами модели, смотрите на Hugging Face Hub или ModelScope.

## Цитирование

Если наша работа оказалась вам полезной, будем рады цитированию.

```bibtex
@techreport{qwen2026design,
    title       = {On the Design of {Qwen3.8-Next} Architecture: Evaluation, Efficiency, and Training Stability},
    author      = {{Qwen Team}},
    institution = {Alibaba Group},
    month       = {August},
    year        = {2026}
}

@misc{qwen3.8flashnext,
    title  = {{Qwen3.8-Flash-Next}: A New Architecture, Towards Ultimate Cost-Efficiency},
    author = {{Qwen Team}},
    month  = {August},
    year   = {2026},
    url    = {https://qwen.ai/blog?id=qwen3.8-flash-next}
}

@misc{qwen4-35ba3b,
    title  = {{Qwen4-35B-A3B}},
    author = {{Qwen Team}},
    month  = {December},
    year   = {2026},
    url    = {https://huggingface.co/Qwen/Qwen4-35B-A3B}
}
```

## Связаться с нами

Если вы хотите оставить сообщение исследовательской или продуктовой команде, присоединяйтесь к нашему [Discord](https://discord.gg/CV4E9rpNSD) или [группам WeChat](https://github.com/QwenLM/Qwen/blob/main/assets/wechat.png)!
