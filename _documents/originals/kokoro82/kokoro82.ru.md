---
kind: translation
source_id: kokoro82
source_card: _sources/kokoro82.md
title: "Kokoro. Синтез речи с 82 млн параметров"
original_title: "Kokoro-82M"
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/kokoro82/kokoro82.original.md
original_sha256: 91dcabced89db6f109b8786642f50402d3ee87450e8189589b6f85520e7f4d78
sources:
  - https://huggingface.co/hexgrad/Kokoro-82M
tags: [source, models]
translator: claude
---

# Kokoro. Синтез речи с 82 млн параметров

[Оригинал](kokoro82.original.md) · [Источник](../../../_sources/kokoro82.md)

> Примечание переводчика: переведено целиком с английского. Команды и код оставлены без изменений. Внутренние ссылки страницы ведут на заголовки оригинала и в переводе не срабатывают.

**Kokoro** — модель синтеза речи с открытыми весами и 82 миллионами параметров. Несмотря на лёгкую архитектуру, по качеству она сравнима с более крупными моделями, но при этом заметно быстрее и дешевле. Веса распространяются по лицензии Apache, поэтому Kokoro можно использовать где угодно: от промышленных систем до личных проектов.

<audio controls><source src="https://huggingface.co/hexgrad/Kokoro-82M/resolve/main/samples/HEARME.wav" type="audio/wav"></audio>

🐈 **GitHub**: https://github.com/hexgrad/kokoro

🚀 **Демонстрация**: https://hf.co/spaces/hexgrad/Kokoro-TTS

> [!NOTE]
> По состоянию на апрель 2025 года рыночная цена Kokoro через API — **меньше $1 за миллион символов входного текста**, или меньше $0,06 за час готового аудио. (В среднем 1000 символов на входе — это примерно 1 минута аудио.) Источники: [ArtificialAnalysis/Replicate: 65 центов за миллион символов](https://artificialanalysis.ai/text-to-speech/model-family/kokoro#price) и [DeepInfra: 80 центов за миллион символов](https://deepinfra.com/hexgrad/Kokoro-82M).
>
> Модель распространяется по лицензии Apache, и Kokoro уже работает во множестве проектов и коммерческих API. Мы рады, когда модель применяют в реальных задачах.

> [!CAUTION]
> Поддельные сайты вроде kokorottsai_com (снимок: https://archive.ph/nRRnk) и kokorotts_net (снимок: https://archive.ph/60opa) — скорее всего, мошеннические и прикрываются именем популярной модели.
>
> Любой сайт, у которого в корневом домене есть «kokoro» (например, kokorottsai_com, kokorotts_net), **НЕ принадлежит этой странице модели или её автору и НЕ связан с ними**, и попытки намекнуть на обратное — тревожный признак.

- [Выпуски](#releases)
- [Использование](#usage)
- [EVAL.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/EVAL.md) ↗️
- [SAMPLES.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/SAMPLES.md) ↗️
- [VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) ↗️
- [Сведения о модели](#model-facts)
- [Подробности обучения](#training-details)
- [Указание авторства по Creative Commons](#creative-commons-attribution)
- [Благодарности](#acknowledgements)

### Выпуски

| Модель | Опубликована | Обучающие данные | Языки и голоса | SHA256 |
| ----- | --------- | ------------- | -------------- | ------ |
| **v1.0** | **27 января 2025 года** | **Несколько сотен часов** | [**8 и 54**](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) | `496dba11` |
| [v0.19](https://huggingface.co/hexgrad/kLegacy/tree/main/v0.19) | 25 декабря 2024 года | <100 часов | 1 и 10 | `3b0c392f` |

| Стоимость обучения | v0.19 | v1.0 | **Всего** |
| -------------- | ----- | ---- | ----- |
| в часах A100 80 ГБ | 500 | 500 | **1000** |
| средняя цена часа | $0,80/ч | $1,20/ч | **$1/ч** |
| в долларах США | $400 | $600 | **$1000** |

### Использование
Эту простую ячейку можно запустить в [Google Colab](https://colab.research.google.com/). [Послушайте образцы](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/SAMPLES.md). Другие языки и подробности — в разделе [Advanced Usage](https://github.com/hexgrad/kokoro?tab=readme-ov-file#advanced-usage).
```py
!pip install -q kokoro>=0.9.2 soundfile
!apt-get -qq -y install espeak-ng > /dev/null 2>&1
from kokoro import KPipeline
from IPython.display import display, Audio
import soundfile as sf
import torch
pipeline = KPipeline(lang_code='a')
text = '''
[Kokoro](/kˈOkəɹO/) is an open-weight TTS model with 82 million parameters. Despite its lightweight architecture, it delivers comparable quality to larger models while being significantly faster and more cost-efficient. With Apache-licensed weights, [Kokoro](/kˈOkəɹO/) can be deployed anywhere from production environments to personal projects.
'''
generator = pipeline(text, voice='af_heart')
for i, (gs, ps, audio) in enumerate(generator):
    print(i, gs, ps)
    display(Audio(data=audio, rate=24000, autoplay=i==0))
    sf.write(f'{i}.wav', audio, 24000)
```
Внутри `kokoro` использует [`misaki`](https://pypi.org/project/misaki/) — библиотеку перевода текста в фонемы (G2P), см. https://github.com/hexgrad/misaki

### Сведения о модели

**Архитектура:**
- StyleTTS 2: https://arxiv.org/abs/2306.07691
- ISTFTNet: https://arxiv.org/abs/2203.02395
- Только декодер: без диффузии, энкодер не выпущен

**Авторы архитектуры:** Li et al @ https://github.com/yl4579/StyleTTS2

**Кто обучал**: `@rzvzn` в Discord

**Языки:** несколько

**Хеш SHA256 модели:** `496dba118d1a58f5f3db2efc88dbdc216e0483fc89fe6e47ee1f2c53f18ad1e4`

### Подробности обучения

**Данные:** Kokoro обучена исключительно на **аудиоданных со свободными лицензиями или без авторских прав** и на разметке фонемами IPA. Примеры таких аудиоданных:
- Аудио в общественном достоянии
- Аудио под лицензиями Apache, MIT и подобными
- Синтетическое аудио<sup>[1]</sup>, созданное закрытыми<sup>[2]</sup> моделями синтеза речи крупных поставщиков<br/>
[1] https://copyright.gov/ai/ai_policy_guidance.pdf<br/>
[2] Без синтетического аудио от открытых моделей синтеза речи и «собственных клонов голоса»

**Общий объём данных:** несколько сотен часов аудио

**Общая стоимость обучения:** примерно $1000 за 1000 часов A100 с 80 ГБ видеопамяти

### Указание авторства по Creative Commons

В набор данных, на котором обучали Kokoro v1.0, вошло следующее аудио под лицензией CC BY.

| Аудиоданные | Использовано | Лицензия | Добавлено в обучающий набор после |
| ---------- | ------------- | ------- | --------------------------- |
| [Koniwa](https://github.com/koniwa/koniwa) `tnc` | <1 ч | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.ja) | v0.19 / 22 ноября 2024 года |
| [SIWIS](https://datashare.ed.ac.uk/handle/10283/2353) | <11 ч | [CC BY 4.0](https://datashare.ed.ac.uk/bitstream/handle/10283/2353/license_text) | v0.19 / 22 ноября 2024 года |

### Благодарности

- 🛠️ [@yl4579](https://huggingface.co/yl4579) — за архитектуру StyleTTS 2.
- 🏆 [@Pendrokar](https://huggingface.co/Pendrokar) — за добавление Kokoro в число участников TTS Spaces Arena.
- 📊 Спасибо всем, кто поделился синтетическими данными для обучения.
- ❤️ Особая благодарность всем, кто предоставил вычислительные мощности.
- 👾 Сервер Discord: https://discord.gg/QuGxSWBfQy
- 🪽 Kokoro — японское слово, которое переводится как «сердце» или «дух». Так же зовут [ИИ во франшизе «Терминатор»](https://terminator.fandom.com/wiki/Kokoro).

<img src="https://static0.gamerantimages.com/wordpress/wp-content/uploads/2024/08/terminator-zero-41-1.jpg" width="400" alt="kokoro" />
