---
kind: translation
source_id: phonon31
source_card: _sources/phonon31.md
title: "Английская речевая модель Phonon"
original_title: "Phonon-31M-EN"
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/phonon31/phonon31.original.md
original_sha256: 41f22ca54ceb6c892588d38ce7c886092f88d20c5bc36545ee12f0f7d9ea7ff9
sources:
  - https://huggingface.co/gradium/phonon-31m-en
tags: [source, models]
translator: claude
---

# Английская речевая модель Phonon

[Оригинал](phonon31.original.md) · [Источник](../../../_sources/phonon31.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «phonon-31m, английский». Команды и код оставлены без изменений.

**Качественный синтез речи на вашем устройстве.**

phonon-31m — модель синтеза речи из семейства [Phonon](https://gradium.ai/phonon). Она превращает текст в естественную английскую речь с частотой 24 кГц. Звук идёт потоком, пока генерация ещё продолжается, а размер модели позволяет запускать её во вкладке браузера, на телефоне или на процессоре ноутбука.

Phonon построена на [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) и кодеке Mimi, которые разработала Kyutai.

[Попробовать в браузере](https://huggingface.co/spaces/gradium/phonon) · [Все модели Phonon](https://huggingface.co/collections/gradium/phonon) · [Среда выполнения на GitHub](https://github.com/gradium-ai/xn-ptts) · [Python](https://pypi.org/project/ptts/) · [Браузер](https://www.npmjs.com/package/phonon-tts) · [Discord](https://discord.gg/T85yt8kD33)

## Сведения о модели

- **Тип модели:** синтез речи. Трансформер с согласованием потоков (flow matching) предсказывает по тексту скрытые представления звука, по одному кадру в 80 мс за раз, а декодер кодека Mimi превращает их в аудио.
- **Параметры:** 31 млн (без токенизатора аудио)
- **Файл весов:** `model.q8.gguf`, 64,5 МБ (8-битное квантование)
- **Языки:** английский
- **Выход:** моно, 24 кГц
- **Лицензия:** [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)

## Семейство Phonon

| Модель | Параметры | Веса q8 | Языки | Лицензия |
|---|---|---:|---|---|
| [phonon-31m-en](https://huggingface.co/gradium/phonon-31m-en) | 31 млн | 64,5 МБ | английский | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [phonon-40m-en](https://huggingface.co/gradium/phonon-40m-en) | 40 млн | 74,6 МБ | английский | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [phonon-40m-fr](https://huggingface.co/gradium/phonon-40m-fr) | 40 млн | 74,6 МБ | французский | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [phonon-40m-de](https://huggingface.co/gradium/phonon-40m-de) | 40 млн | 74,6 МБ | немецкий | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [phonon-40m-es](https://huggingface.co/gradium/phonon-40m-es) | 40 млн | 74,6 МБ | испанский | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [phonon-40m-pt](https://huggingface.co/gradium/phonon-40m-pt) | 40 млн | 74,6 МБ | португальский | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| [phonon-40m-multilingual](https://huggingface.co/gradium/phonon-40m-multilingual) | 40 млн | 74,6 МБ | все 5 языков | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |

Все они работают на одной среде выполнения и с одинаковым расположением файлов, поэтому для смены модели достаточно поменять идентификатор репозитория.

## Быстрый старт

В любой среде выполнения эта модель называется `hf://gradium/phonon-31m-en` и принимает `lang` — этот параметр определяет, как нормализуется текст (числа, символы, даты). Модель говорит по-английски, поэтому указывайте `en`.

### Командная строка

```sh
uvx ptts --lang en --quant q8 \
  --voice Easton "Hello from Phonon." -o speech.wav
```

`uvx` запускает команду из пакета Python, не устанавливая его. Отдельная программа `ptts` из [GitHub Releases](https://github.com/gradium-ai/xn-ptts/releases) или Homebrew (`brew install gradium-ai/tap/ptts`) принимает те же параметры.

### Python

```sh
pip install ptts
```

```python
import ptts

tts = ptts.TTS("hf://gradium/phonon-31m-en", lang="en", quant="q8")
tts.save("speech.wav", "Hello from Phonon.", voice="Easton")

# Or stream: chunks arrive while the rest is still being generated.
with tts.stream("Speech can start playing right away.", voice="Easton") as audio:
    for pcm in audio:
        ...  # float32 chunks at audio.sample_rate
```

### Использование через Transformers 🤗

Установите 🤗 Transformers (v5.21 или новее):

```sh
pip install -U "transformers>=5.21"
```

```python
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
from transformers import AutoProcessor, GradiumPhononTTSForConditionalGeneration

model_id = "gradium/phonon-31m-en"
processor = AutoProcessor.from_pretrained(model_id, device_map="auto")
model = GradiumPhononTTSForConditionalGeneration.from_pretrained(model_id, device_map="auto")

# Easton (en-us); every voice and its ID: https://huggingface.co/gradium/phonon-voices
voice_path = hf_hub_download("gradium/phonon-voices", "voices/LMDIYE0Oa377Qh6Z.safetensors")
voice = load_file(voice_path)["speaker_wavs"][0].T.float()  # (num_frames, 512)

conversation = [
    {"role": "user", "content": [{"type": "audio"}, {"type": "text", "text": "Hello from Phonon."}]}
]
inputs = processor.apply_chat_template(
    conversation,
    tokenize=True,
    return_dict=True,
    add_generation_prompt=True,
    processor_kwargs={"audio_prompt_latents": [voice]},
).to(model.device)

outputs = model.generate(**inputs)
audio = processor.decode(outputs.audio_latents, outputs.audio_latents_mask)
processor.save_audio(audio, "speech.wav")
```

Файл `default-voice.safetensors` из этого репозитория загружается так же. В отличие от среды выполнения, токенизатор не разворачивает в слова числа, суммы, символы и адреса, а длинный текст разбивается через `processor.split_text`: см. [документацию Transformers](https://huggingface.co/docs/transformers/model_doc/gradium_phonon_tts).

### Другие платформы

| Платформа | Руководство |
|---|---|
| Сценарии и серверы на Python | [`ptts` на PyPI](https://pypi.org/project/ptts/) · [Руководство для Python](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-pyo3/README.md) |
| Веб-приложения, в браузере | [`phonon-tts` на npm](https://www.npmjs.com/package/phonon-tts) · [Руководство для браузера](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-wasm/js/README.md) |
| Приложения для iPhone, iPad и Mac (Core ML) | [Руководство для Swift](https://github.com/gradium-ai/xn-ptts/blob/main/ios/PhononTTS/README.md) |
| Приложения для Android | [Руководство для Android](https://github.com/gradium-ai/xn-ptts/blob/main/android/README.md) · [Предварительная версия для NPU Snapdragon](https://github.com/gradium-ai/xn-ptts/blob/main/qnn/android/README.md) |
| Системный голос Android — для TalkBack и всех приложений, которые используют `TextToSpeech` | [Движок синтеза речи для Android](https://github.com/gradium-ai/xn-ptts/blob/main/android/tts-engine/README.md) |
| Сервер с API, совместимым с OpenAI (Docker) | [Руководство по серверу](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-openai-server/README.md) |
| Home Assistant | [Настройка Home Assistant](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-openai-server/README.md#home-assistant) |
| Потоковая передача через WebSocket | [Сервер WebSocket](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-ws-server/README.md) |
| Rust | [`ptts` на crates.io](https://crates.io/crates/ptts) · [Руководство для Rust](https://github.com/gradium-ai/xn-ptts/blob/main/ptts/README.md) |
| C и C++ | [`ptts.h`](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-ffi/include/ptts.h) |

## Голоса

К Phonon прилагается каталог примерно из 100 голосов, он доступен в репозитории [gradium/phonon-voices](https://huggingface.co/gradium/phonon-voices). Мгновенное клонирование голоса и создание голоса доступны в [студии Gradium](https://studio.gradium.ai).

## Тесты

Phonon сравнили с другими открытыми моделями синтеза речи по трём показателям для каждого языка:

- **Elo**: предпочтения людей в слепых попарных прослушиваниях (выше — лучше).
- **WER на трудном наборе, с LLM**: доля ошибок в словах на трудных предложениях, где много структурированных данных (числа, даты, коды, единицы измерения); сверка с расшифровкой речи идёт с помощью LLM (ниже — лучше).
- **WER на Seed-TTS, с LLM**: тот же показатель на предложениях для оценки из Seed-TTS (ниже — лучше).

В каждом языке модель Phonon занимает первое место по всем трём показателям.

**Английский (США)** (Elo по 468 оценщикам, 8 290 голосов)

| Модель | Elo | WER на трудном наборе, с LLM | WER на Seed-TTS, с LLM |
|---|---:|---:|---:|
| **phonon-31m-en** | 2098 | **1,5%** | 0,51% |
| **phonon-40m-en** | **2117** | 2,3% | **0,45%** |
| **phonon-40m-multilingual** | 2097 | 2,0% | 0,48% |
| Kokoro | 2043 | 3,5% | **0,45%** |
| Magpie | 1939 | 28% | 0,46% |
| NeuTTS | 2034 | 8,7% | 0,62% |

**Французский** (Elo по 172 оценщикам, 2 270 голосов)

| Модель | Elo | WER на трудном наборе, с LLM | WER на Seed-TTS, с LLM |
|---|---:|---:|---:|
| **phonon-40m-fr** | **2072** | **2,4%** | **1,3%** |
| **phonon-40m-multilingual** | 2016 | 2,7% | 1,5% |
| Kokoro | 1578 | 5,5% | 1,8% |
| Magpie | 1608 | 30% | 2,0% |
| NeuTTS | 1853 | 9,9% | 2,7% |

**Немецкий** (Elo по 168 оценщикам, 2 220 голосов)

| Модель | Elo | WER на трудном наборе, с LLM | WER на Seed-TTS, с LLM |
|---|---:|---:|---:|
| **phonon-40m-de** | **2097** | **2,2%** | **0,83%** |
| **phonon-40m-multilingual** | 2046 | 2,9% | 0,90% |
| Magpie | 1640 | 29% | 1,6% |
| NeuTTS | 1768 | 9,3% | 2,6% |

**Испанский (Испания)** (Elo по 201 оценщику, 2 290 голосов)

| Модель | Elo | WER на трудном наборе, с LLM | WER на Seed-TTS, с LLM |
|---|---:|---:|---:|
| **phonon-40m-es** | **2103** | **2,1%** | **0,85%** |
| **phonon-40m-multilingual** | 2076 | 2,6% | 1,0% |
| Kokoro | 1629 | 3,8% | 0,93% |
| Magpie | 1870 | 25% | 0,92% |
| NeuTTS | 1778 | 16% | 5,1% |

**Португальский (Бразилия)** (Elo по 171 оценщику, 2 000 голосов)

| Модель | Elo | WER на трудном наборе, с LLM | WER на Seed-TTS, с LLM |
|---|---:|---:|---:|
| **phonon-40m-pt** | **2144** | **2,9%** | **1,1%** |
| **phonon-40m-multilingual** | 2048 | 3,2% | **1,1%** |
| Kokoro | 1633 | 4,1% | 1,3% |

## Для чего предназначена

Phonon создана для приложений, которые говорят на устройстве пользователя: автономных и приватных помощников, программ чтения с экрана и других средств доступности, игр и интерактивных приложений, которым некогда ждать ответа из облака. Она работает и как локальный сервер с API, совместимым с OpenAI, и как голос для Home Assistant.

### Ограничения

- Модель говорит только на перечисленных выше языках. Текст на других языках она читает с неправильным произношением.
- Перед синтезом текст нормализуется (числа, валюта, даты, адреса почты и так далее), и для этого шага нужен правильный язык. Выбирайте `lang` по языку текста.
- Очень длинный текст разбивается на предложения, и они произносятся одно за другим, поэтому интонация не связывает весь текст целиком.

### Ответственное использование

Не используйте Phonon, чтобы выдавать себя за реального человека, обманывать слушателей насчёт того, кто говорит, или клонировать голос без согласия его владельца. Сообщайте слушателям, что речь синтезирована, когда это для них важно.

## Лицензия

Веса, токенизатор и голоса в этом репозитории выпущены под [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0), которая разрешает коммерческое использование. Среда выполнения — отдельный проект под лицензией MIT OR Apache-2.0.
