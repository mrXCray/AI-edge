---
kind: translation
source_id: lyra
source_card: _sources/lyra.md
title: "Карточка модели Lyra-326M-Instruct"
original_title: "Lyra-326M-Instruct"
date: '2026-12-02'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/lyra/lyra.original.md
original_sha256: fb5d8311a70a0161e96d224c626b52355eddd15ef75b52185f3d3900a896b92e
sources:
  - https://huggingface.co/luka0x12/Lyra-326M-Instruct
tags: [source, community]
translator: claude
---

# Карточка модели Lyra-326M-Instruct

[Оригинал](lyra.original.md) · [Источник](../../../_sources/lyra.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «Lyra-326M-Instruct». Команды и код оставлены без изменений.

Карточка модели, Hugging Face. Лицензия в шапке карточки: cc-by-nc-4.0.

Версия модели [Lyra-326M](https://huggingface.co/luka0x12/Lyra-326M-base), дообученная с учителем (supervised fine-tuning, SFT). Архитектура та же, на 326 млн параметров, но модель научена отвечать, а не продолжать текст.

Обучена с нуля (предобучение + SFT) на одной RTX 3060 Ti; автору 14 лет. Весь конвейер, сборщик данных, код обучения и журнал неудач — на [github.com/luka0x12/Lyra](https://github.com/luka0x12/Lyra).

---

## Быстрый старт

```bash
# Clone the repository
git clone https://huggingface.co/luka0x12/Lyra-326M-Instruct
cd Lyra-326M-Instruct

# Install dependencies
pip install torch sentencepiece safetensors numpy

# Start chatting
python chat.py
```

Это всё. Интерфейс чата загружает модель, показывает, насколько заполнен контекст, и позволяет разговаривать с Lyra в диалоге.

### API для Python

```python
import json
import torch
from safetensors.torch import load_file
from model import GPT, GPTConfig
from lyra_tokenizer import Tokenizer

# Load model
config = json.load(open("config.json"))
tied = config.pop("tied_keys", [])
config.pop("torch_dtype", None)

model = GPT(GPTConfig(**config))
model.load_state_dict(load_file("model.safetensors"), strict=False)
model.eval().to("cuda")

tok = Tokenizer("tok.model")

# Build a chat prompt
prompt = "<|user|>What is the capital of France?<|assistant|>"
ids = tok.encode(prompt)
idx = torch.tensor([ids], dtype=torch.long, device="cuda")

# Generate response
with torch.no_grad():
    for _ in range(100):
        logits, _ = model(idx[:, -1024:])
        next_token = torch.argmax(logits[0, -1, :])
        if next_token in (tok.eos_token_id, tok.user_token_id):
            break
        idx = torch.cat([idx, next_token.view(1, 1)], dim=1)

response = tok.decode(idx[0, len(ids):].tolist())
print(response)  # "Paris."
```

---

## Зачем `trust_remote_code=True`?

У Lyra **собственная архитектура** с особенностями, которых нет в стандартной библиотеке `transformers`:

- **QK-Norm**: RMSNorm для запросов и ключей в каждой голове внимания
- **Масштабирование остаточных связей**: `1/sqrt(24)` на каждой ветви
- **Собственные токены чата**: `<|user|>` (id 3), `<|assistant|>` (id 4), `<eos>` (id 2)

Вам понадобятся файлы `model.py` и `lyra_tokenizer.py` из этого репозитория. Если клонировать репозиторий, они уже будут на месте и всё заработает. Если ваш фреймворк поддерживает `trust_remote_code=True`, он скачает эти файлы автоматически.

---

## Формат чата

Lyra ждёт промпт точно в таком виде:

```
<|user|>Your question here<|assistant|>
```

Модель генерирует текст после `<|assistant|>` и останавливается на `<eos>` (id 2) или когда встречает ещё один токен `<|user|>`. В многоходовом диалоге реплики идут подряд:

```
<|user|>Hi<|assistant|>Hello! How can I help?<eos><|user|>What is 2+2?<|assistant|>
```

Скрипт `chat.py` делает это автоматически и заодно управляет контекстным окном.

---

## Подробности SFT

- **Базовая модель**: [Lyra-326M](https://huggingface.co/luka0x12/Lyra-326M-base) (предобучена на 6,4 млрд токенов)
- **Корпус**: ~78 тыс. примеров из следующих наборов:
  - tulu-3-sft-mixture (30 тыс., общее следование инструкциям)
  - OpenOrca (18 тыс., записи рассуждений)
  - SciQ (9 тыс., вопросы и ответы по науке)
  - DailyDialog (9 тыс., разговорный стиль)
  - python_code_instructions_18k_alpaca (4 тыс., фрагменты кода)
  - Собственный набор о персонаже Lyra (1 тыс., кто она, её ограничения, честность)
- **Маскирование потерь**: только токены ассистента (вес токенов system/user — 0)
- **Оптимизатор**: AdamW (β₁=0,9; β₂=0,95; weight_decay=0,0)
- **Скорость обучения**: пик 5e-5, разогрев 3%, косинусное снижение до 5e-6
- **Размер пакета**: ~2048 токенов в микропакете, 4 шага накопления
- **Эпохи**: 3
- **Контекст**: группировка по длине (128, 256, 384, 512, 768, 1024), один пример на строку
- **Точность**: autocast в bf16, основные веса в fp32
- **Сохранение активаций**: полный activation checkpointing
- **Длительность**: ~2–3 часа на RTX 3060 Ti

**Итоговые потери на валидации**: ~1,5 ната на токенах ассистента

---

## Примеры диалогов

**Приветствие:**
```
you > hello (привет)
lyra > Hi! How can I help you today? (Привет! Чем могу сегодня помочь?)
```

**Самоописание:**
```
you > who are you? (кто ты?)
lyra > I'm Lyra, a text language model with about 326 million parameters. (Я Lyra, текстовая языковая модель примерно с 326 миллионами параметров.)
```

**Вопрос о факте:**
```
you > what is the capital of France? (какой город — столица Франции?)
lyra > Paris. (Париж.)
```

---

## В чём эта модель слаба

- **Достоверность фактов**: она будет выдумывать имена и названия, даты и ссылки. Проверяйте всё, что имеет значение.
- **Сложные рассуждения**: многошаговая математика, логические головоломки и тонкий анализ часто (а скорее всегда) не удаются. В ней всего 326 млн параметров.
- **Длинный контекст**: 1 024 токена — жёсткий предел. Более длинный ввод обрезается.
- **Постоянство ответов**: задайте один и тот же вопрос дважды — получите разные ответы. Разброс вносит сэмплирование с температурой и top-k.
- **Выполнение кода**: она может писать код (плохо), но не может его запустить. Считайте любой код непроверенным черновиком.
- **Не английский язык**: только английский. На других языках получается бессмыслица.
- **Память**: между сеансами ничего не сохраняется. Каждый разговор начинается с чистого листа.

**Реалистичные применения**: короткие вопросы и ответы, переписывание текста, простые объяснения, мозговой штурм, простые фрагменты кода. Современные LLM она не заменяет.

---

## Возможности интерактивного чата

Вложенный `chat.py` умеет:

- **Индикатор контекста**: показывает в реальном времени, сколько из 1024 токенов занято
- **История диалога**: автоматически управляет контекстом многоходового разговора
- **Потоковый вывод**: токены появляются по мере генерации
- **Настройки сэмплирования**: температура, top-k, штраф за повторы
- **Смена модели**: `/model path/to/other/release`, чтобы сравнивать контрольные точки
- **Экспорт разговора**: `/save transcript.json` сохраняет историю чата

Чтобы увидеть все команды, введите в чате `/help`.

---

## Структура файлов

```
Lyra-326M-Instruct/
├── config.json              # Architecture config
├── model.safetensors        # Weights (bf16, ~0.65 GB)
├── tok.model                # SentencePiece tokenizer
├── tok.vocab                # Tokenizer vocabulary
├── model.py                 # Custom GPT architecture
├── lyra_tokenizer.py        # Tokenizer wrapper
├── chat.py                  # Interactive chat interface
├── chat.json                # Default chat settings
├── README.md                # This file
└── LICENSE                  # CC-BY-NC-4.0
```

---

## Сравнение с базовой моделью

| Свойство | Lyra-326M (базовая) | Lyra-326M-Instruct |
|---|---|---|
| Обучение | Предсказание следующего токена на 6,4 млрд токенов | SFT на ~78 тыс. примеров с инструкциями |
| Поведение | Продолжает текст | Отвечает на вопросы |
| Формат промпта | Простой текст | `<\|user\|>...<\|assistant\|>` |
| Остановка | Работает до max_new или EOS | Останавливается на EOS или на следующей реплике пользователя |
| Применение | Дописывание текста, промпты с несколькими примерами | Чат, вопросы и ответы, следование инструкциям |

---

## Цитирование

```bibtex
@misc{lyra326m_instruct,
  author = {Luka (luka0x12)},
  title = {Lyra-326M-Instruct: Supervised fine-tuning of a from-scratch 326M transformer},
  year = {2026},
  publisher = {Hugging Face},
  url = {https://huggingface.co/luka0x12/Lyra-326M-Instruct}
}
```

---

## Лицензия и происхождение

**Веса**: CC-BY-NC-4.0 (только некоммерческое использование)  
**Код**: Apache-2.0 (см. [репозиторий на GitHub](https://github.com/luka0x12/Lyra))

**Источники данных для SFT**:
- tulu-3-sft-mixture (ODC-BY, некоторые части NC)
- OpenOrca (MIT)
- SciQ (CC BY-SA 4.0)
- DailyDialog (CC BY-NC-SA 4.0) ← **некоммерческая**
- python_code_instructions_18k_alpaca (Apache-2.0)
- Собственный набор о персонаже (создан автором модели, все права защищены)

Лицензия NC на веса следует из лицензии CC BY-NC-SA 4.0 у DailyDialog и некоммерческих условий в некоторых частях tulu-3. Перед любым коммерческим использованием проверьте условия.

---

## Благодарности

Конвейер SFT вдохновлён рецептами обучения SmolLM и Tulu-3. На устройство интерфейса чата повлиял пользовательский интерфейс Ollama. При отладке очень помогли открытая документация и материалы сообщества.
