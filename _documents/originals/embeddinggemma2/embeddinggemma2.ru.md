---
kind: translation
source_id: embeddinggemma2
source_card: _sources/embeddinggemma2.md
title: "EmbeddingGemma 2: открытая мультимодальная модель эмбеддингов"
original_title: "EmbeddingGemma 2: an open, lightweight multimodal embedding model"
date: '2026-10-06'
added: '2026-12-26'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/embeddinggemma2/embeddinggemma2.original.md
original_sha256: 0983a364331e6e8af1be1d3ba42cee8bbdb9c734be9c4d016a79799ceb7ee8b5
sources:
  - https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/
tags: [source, models, retrieval]
translator: claude
---

# EmbeddingGemma 2: открытая мультимодальная модель эмбеддингов

[Оригинал](embeddinggemma2.original.md) · [Источник](../../../_sources/embeddinggemma2.md)

> Примечание переводчика: переведён текст целиком. Таблицы под рисунками перенесены из оригинала, код и формулы оставлены без изменений.

6 октября 2026 года

*EmbeddingGemma 2 — самая мощная модель для мультимодальных эмбеддингов на устройстве: она изначально отображает сочетания текста, изображений, аудио и видео в единое пространство эмбеддингов.*
Sahil Dua
Инженер-исследователь, Google DeepMind
Henrique Schechter Vera
Инженер-исследователь, Google DeepMind

В прошлом году мы представили [EmbeddingGemma](https://developers.googleblog.com/en/introducing-embeddinggemma/) — лёгкий вариант для качественных текстовых эмбеддингов, который помогает приложениям упорядочивать, искать и связывать информацию прямо на пользовательских устройствах. Отклик сообщества разработчиков намного превзошёл наши ожидания. Модель скачали более 20 миллионов раз; на её основе делают более умный поиск на устройстве и конвейеры генерации, дополненной поиском (RAG), где на первом месте стоит конфиденциальность.

Сегодня мы выпускаем EmbeddingGemma 2: она выходит за пределы текста и объединяет код, изображения, видео и аудио в общем пространстве эмбеддингов. EmbeddingGemma 2 построена на архитектуре Gemma 4 и выпущена под лицензией Apache 2.0, которая разрешает коммерческое использование. В ней 740 миллионов параметров, что делает её оптимальной для работы на устройстве. Она помогает найти конкретный видеофрагмент по голосовой заметке или искать по многочасовым аудиозаписям с помощью текстового запроса — и всё это обрабатывает одна изначально мультимодальная модель.

EmbeddingGemma 2 создана на той же технологии, что и модели Gemini Embedding. Её особенности:

- **Лучшая в своём классе по размеру:** показывает лидирующие результаты среди мультимодальных моделей эмбеддингов своего размера, менее 1 млрд параметров, в таких тестах, как MTEB (Massive Text Embedding Benchmark) Code и MAEB (Massive Audio Embedding Benchmark), и при этом не уступает многим более крупным моделям или превосходит их в задачах с текстом, изображениями и аудио.
- **Модульная по устройству:** для чисто текстовых задач нужно всего 270 млн параметров; для полной мультимодальности можно подключить энкодеры изображений (170 млн) и аудио (300 млн).
- **Экономная к хранилищу:** благодаря Matryoshka Representation Learning (MRL, «матрёшечное» обучение представлений) разработчики могут динамически усекать выходные векторы с 768 измерений до 512, 256 или 128. Это сокращает объём хранения и расход памяти для локальных векторных баз данных до 6 раз.
- **Оптимизированная для работы на устройстве:** эффективно работает при жёстких ограничениях ресурсов. С квантизацией на Google Pixel 11 Pro модели EmbeddingGemma 2 нужно всего ~191 МБ активной оперативной памяти для весов только текстовой части и ~567 МБ для полной мультимодальной модели.
- **Готовая к длинному контексту:** контекстное окно на 8K токенов (в 4 раза больше, чем у EmbeddingGemma 1) позволяет обрабатывать до 5,5 минуты аудио, 29 изображений, 58 видеокадров или их чередующиеся сочетания прямо на локальном устройстве.

## Высшее качество для кода, изображений и аудио

EmbeddingGemma 2 не уступает EmbeddingGemma в сильных многоязычных текстовых результатах и при этом значительно, на 9,92 балла, улучшает результат на коде (в MTEB Code — с 68,76 до 78,68). Поэтому она хорошо подходит для локальной индексации кодовой базы, семантического поиска по коду и поиска для агентов-программистов. На изображениях, видео, документах и аудио она задаёт новый стандарт качества на параметр среди моделей менее 1 млрд параметров и даже превосходит некоторые специализированные модели, которые более чем вдвое больше неё.

![Massive Text Embedding Benchmark (код)](../../../_media/embeddinggemma2/embeddinggemma2-01.webp)

*Примечание архива: на графике нет чисел. Значения ниже сняты по положению точек и приблизительны.*

| Модель | Балл |
| --- | --- |
| EmbeddingGemma 2 (около 290 млн параметров) | ≈76,8 |
| Qwen3-Embedding-0.6B | ≈75,4 |
| pplx-embed-v1-4b | ≈77,5 |
| Qwen3-Embedding-8B | ≈80,8 |
| embeddinggemma-300m | ≈66,8 |
| granite-embedding-311m | ≈62,9 |
| inf-retriever-v1-1.5b | ≈67 |
| multilingual-e5-small | ≈52,6 |

![Massive Image Embedding Benchmark (Lite)](../../../_media/embeddinggemma2/embeddinggemma2-02.webp)

*Примечание архива: на графике нет чисел. Значения ниже сняты по положению точек и приблизительны.*

| Модель | Балл |
| --- | --- |
| EmbeddingGemma 2 (около 680 млн параметров) | ≈64,7 |
| LCO-Embedding-Omni-3B | ≈65,8 |
| jina-embeddings-v5-omni-small | ≈61,6 |
| BidirLM-Omni-2.5B | ≈55,7 |
| ebind-full (только изображения и текст) | ≈55,5 |
| siglip-so400m-patch14-384 (только изображения и текст) | ≈53,4 |
| siglip-base-patch16-512 (только изображения и текст) | ≈50,6 |
| jina-v5-omni-nano | ≈49,8 |
| VLM2Vec-LoRA (только изображения и текст) | ≈44,7 |

![Massive Audio Embedding Benchmark](../../../_media/embeddinggemma2/embeddinggemma2-03.webp)

*Примечание архива: на графике нет чисел. Значения ниже сняты по положению точек и приблизительны.*

| Модель | Балл |
| --- | --- |
| EmbeddingGemma 2 | ≈48,7 |
| LCO-Omni-7B | ≈55,9 |
| BidirLM-Omni-2.5B | ≈53 |
| jina-v5-omni-nano | ≈51 |
| e5-omni-3B | ≈48 |
| Qwen2-Audio-7B (только звук и текст) | ≈35 |
| larger_clap_general (только звук и текст) | ≈34,4 |
| MuQ-MuLan-large (только звук и текст) | ≈28,4 |
| Qwen2.5-Omni-3B | ≈23,7 |

Полные показатели оценки и сведения о модели — в [карточке модели EmbeddingGemma 2](https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2).

## Семантический поиск, маршрутизация и извлечение данных полностью на устройстве

EmbeddingGemma 2 приносит широкие возможности прямо на периферийные устройства. Локальное создание эмбеддингов помогает обеспечить конфиденциальность данных, сокращает задержку конвейера и позволяет разработчикам строить кросс-модальный поиск и извлечение данных, которые работают полностью офлайн.

В паре с генеративными моделями, такими как Gemma 4, EmbeddingGemma 2 позволяет строить на устройстве конвейеры RAG, которые понимают сложные мультимодальные данные. EmbeddingGemma 2 построена на Gemma 4 и использует тот же токенизатор текста и тот же аудиоэнкодер, поэтому разработчики могут запускать обе модели вместе в едином конвейере с меньшим общим расходом памяти.

Найдите лучшие совпадения в своей медиатеке по семантической близости с помощью текста или изображения. Попробуйте это в Instant Media Search в [Google AI Edge Gallery](https://developers.google.com/edge/gallery).

Находите конкретные моменты в видео по текстовым или аудиозапросам. Попробуйте это в Video Moments Finder в [Google AI Edge Gallery](https://developers.google.com/edge/gallery).

Используйте EmbeddingGemma 2 для поиска по локальным файлам вместе с Gemma 4 для рассуждений с учётом контекста. Попробуйте это в приложении [Google AI Edge Foresight](https://developers.google.com/edge/foresight).

Создавайте системы принятия решений в реальном времени, которые используют мультимодальный контекст для классификации, маршрутизации и прогнозирования, с помощью [MediaPipe Decision Task API](https://developers.google.com/edge/mediapipe/solutions/decision/decision_maker).

Чтобы узнать, как строить на устройстве поиск и системы RAG с помощью LiteRT, прочитайте [публикацию в блоге Google AI Edge](http://developers.googleblog.com/google-ai-edge-with-embeddinggemma-2).

## Начало работы с EmbeddingGemma 2

Мы тесно работали со следующими партнёрами, чтобы EmbeddingGemma 2 сразу заработала там, где вы ведёте разработку:

- **Скачайте модели:** веса модели есть на [Hugging Face](https://huggingface.co/google/embeddinggemma-2) и [Kaggle](https://www.kaggle.com/models/google/embeddinggemma-2); скоро они появятся и в Model Garden на Gemini Enterprise Agent Platform. Модели, оптимизированные для работы на устройстве, ищите в [LiteRT Community на Hugging Face](https://huggingface.co/litert-community).
- **Развёртывание на устройстве:** создавайте кроссплатформенные приложения с Google AI Edge: [MediaPipe](https://developers.google.com/edge/mediapipe/solutions/decision/decision_maker) — для готовых решений по созданию эмбеддингов, поиску и принятию решений, [LiteRT](https://developers.google.com/edge/litert-lm) — для собственной интеграции моделей. Для браузера используйте transformers.js или [WebGPU](https://huggingface.co/spaces/webml-community/embeddinggemma-2-webgpu).
- **Используйте любимые инструменты разработки**: эффективно запускайте модель с помощью transformers, sentence-transformers, [MLX](https://github.com/Blaizzy/mlx-vlm), vLLM, [llama.cpp](https://huggingface.co/ggml-org/embeddinggemma-2-GGUF), SGLang, [Ollama](http://ollama.com/library/embeddinggemma-2) и LMStudio. Храните векторы эмбеддингов в [Qdrant](https://qdrant.tech/blog/embeddinggemma-2/).
- **Дообучение:** следуйте руководству [Unsloth](https://unsloth.ai/docs/models/embeddinggemma-2) о том, как дообучить EmbeddingGemma 2 под свои задачи.

Изучите наше [руководство для разработчиков](https://developers.googleblog.com/en/embeddinggemma-2-the-developer-guide/), [документацию](https://ai.google.dev/gemma/docs/embeddinggemma) и руководства по [инференсу](https://ai.google.dev/gemma/docs/embeddinggemma/inference-embeddinggemma-with-sentence-transformers) и [дообучению](https://ai.google.dev/gemma/docs/embeddinggemma/fine-tuning-embeddinggemma-with-sentence-transformers).
