---
kind: translation
source_id: mesm-doc
source_card: _sources/mesm-doc.md
title: "Mesmer. Десять английских голосов и движок для браузера"
original_title: "mesm-tts: ten tiny English voices, up to 1,300× faster than real time in WebAssembly"
date: '2026-12-22'
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/mesm-doc/mesm-doc.original.md
original_sha256: f20a5c977f238ed646b710ed7b506fc80c43b7742e25cf807d8ba5c12197a158
sources:
  - https://huggingface.co/mesmertech/mesm-tts
tags: [source, models]
translator: claude
---

# Mesmer. Десять английских голосов и движок для браузера

[Оригинал](mesm-doc.original.md) · [Источник](../../../_sources/mesm-doc.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «mesm-tts: десять крошечных английских голосов, в WebAssembly до 1 300× быстрее реального времени». Команды и код оставлены без изменений.

![mesm-tts: звуковые волны десяти голосов; в 1 326× быстрее реального времени, самое маленькое приложение при холодной загрузке — 0,74 МБ, первый звук через 1,3 мс](../../../_media/mesm-doc/banner.png)

Десять голосов для синтеза английской речи: достаточно маленьких, чтобы встроить их в веб-страницу, и достаточно быстрых, чтобы выдавать звук потоком на одном ядре процессора. Ни видеокарты, ни сервера, ни onnxruntime в браузере: голоса запускает крошечный движок на WebAssembly (`pdn`). Попробуйте все десять, включая новое **поколение Heart v3** (`v2g+`, `v3` меньше 1 МБ и `v4` с его `0,74 МБ` / `1 326×`), в [генераторе речи mesmer.tools](https://mesmer.tools/free-tools/tts-generator).

| | |
|---|---|
| **Поколение Heart v3 (`web/v3/`)** | **Всё браузерное приложение при холодной загрузке — от 0,74 до 1,62 МБ** (brotli-11: модель + движок WASM на 56,5 КБ + фонемизатор американского английского без потерь на 250 КБ со встроенной обработкой слов вне словаря (OOV), eSpeak NG не нужен) |
| **Скорость Heart v3 в браузере (1 поток процессора)** | **от 547× до 1 326×** от реального времени с relaxed SIMD (**от 326× до 865×** с SIMD128); первый звук в потоковом режиме через **1,3–3,0 мс**; куча WASM **от 4,7 до 10,7 МБ** |
| **Heart v2 (`web/v2/`, `onnx/heart/`)** | ONNX/pdn от 2,3 до 3,4 МБ; **от 234× до 292×** нативно, **от 149× до 201×** в браузере; UTMOS **4,45–4,46**, WER **5,5–5,6%** на TEST-200 |
| **Девять голосов Phonon (`web/pv/`, `onnx/voices/`)** | ONNX от 5,3 до 6,5 МБ (pdn от 5,8 до 6,9 МБ); **от 82× до 106×** нативно, **от 55× до 80×** в браузере; по WER с ограничением каждый голос статистически неотличим от своего учителя |
| **iPhone 13 Pro** | примерно **50×** от реального времени (Heart v2), примерно **33×** (голоса Phonon) |

## Послушать

Каждый голос читает свою фразу — так, как она звучит во вкладке браузера.

<table>
<tr><th>Голос</th><th>Образец</th></tr>
<tr><td><b>Heart v3</b> · США, женский · приложение &lt;1 МБ при холодной загрузке, ~1 000×</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/heart_v3.mp3"></audio></td></tr>
<tr><td><b>Heart v4</b> · США, женский · приложение 0,74 МБ при холодной загрузке, ~1 326×</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/heart_v4.mp3"></audio></td></tr>
<tr><td><b>Heart v2g+</b> · США, женский · наивысшее качество на движке v3</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/heart_v2g_v3.mp3"></audio></td></tr>
<tr><td><b>Heart v2</b> · США, женский · выпуск v2</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/heart.mp3"></audio></td></tr>
<tr><td><b>Wren</b> · США, женский · встроенный голос Phonon</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/wren.mp3"></audio></td></tr>
<tr><td><b>Everly</b> · США, женский · мягкий</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/everly.mp3"></audio></td></tr>
<tr><td><b>Hadley</b> · США, женский · спокойный</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/hadley.mp3"></audio></td></tr>
<tr><td><b>Bryony</b> · Великобритания, женский · тёплый</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/bryony.mp3"></audio></td></tr>
<tr><td><b>Maeve</b> · Великобритания, женский · звонкий</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/maeve.mp3"></audio></td></tr>
<tr><td><b>Miles</b> · США, мужской · звучный</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/miles.mp3"></audio></td></tr>
<tr><td><b>Trevor</b> · США, мужской · живой</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/trevor.mp3"></audio></td></tr>
<tr><td><b>Edwin</b> · Великобритания, мужской · чёткий</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/edwin.mp3"></audio></td></tr>
<tr><td><b>Hugh</b> · Великобритания, мужской · деликатный</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/hugh.mp3"></audio></td></tr>
</table>

**Ученик и оригинал.** Один и тот же отрывок в исполнении каждой маленькой модели и её учителя:

> *Смотритель маяка в последний раз поднялся по лестнице. Внизу один за другим, моргая, просыпались портовые огни,
> и вечерний паром подал гудок. Тридцать один год он не давал этому огню погаснуть. Сегодня он впервые не был
> уверен, что готов с ним расстаться.*

<table>
<tr><th>Голос</th><th>Кто читает</th><th>Образец</th></tr>
<tr><td rowspan="5"><b>Heart</b></td><td>mesm-tts v3 (приложение &lt;1 МБ)</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/heart_v3.mp3"></audio></td></tr>
<tr><td>mesm-tts v4 (приложение 0,74 МБ)</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/heart_v4.mp3"></audio></td></tr>
<tr><td>mesm-tts v2g+ (движок v3)</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/heart_v2g_v3.mp3"></audio></td></tr>
<tr><td>mesm-tts v2</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/heart.mp3"></audio></td></tr>
<tr><td>Kokoro-82M</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/heart_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Wren</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/wren.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/wren_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Everly</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/everly.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/everly_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Hadley</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/hadley.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/hadley_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Bryony</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/bryony.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/bryony_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Maeve</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/maeve.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/maeve_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Miles</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/miles.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/miles_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Trevor</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/trevor.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/trevor_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Edwin</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/edwin.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/edwin_original.mp3"></audio></td></tr>
<tr><td rowspan="2"><b>Hugh</b></td><td>mesm-tts</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/hugh.mp3"></audio></td></tr>
<tr><td>Phonon-31m-en</td><td><audio controls preload="none" src="https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/hugh_original.mp3"></audio></td></tr>
</table>

Ни одна модель не видела этот отрывок при обучении, а громкость каждого оригинала выровнена по его ученику. Для сравнения: [тот же отрывок читает Paradee-8M v1.1](https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/passage/heart_paradee_v1.1.mp3), модель, с которой начинался Heart.

## Голоса

### Поколение Heart v3 (`web/v3/`, pdn v3 + компактный модуль подготовки текста PLX2)

| Вариант | Файл | Модель (без сжатия / br11) | Приложение при холодной загрузке (br11) | Браузер (relaxed) | Браузер (SIMD128) | Первый звук |
|---|---|---:|---:|---:|---:|---:|
| **Heart v2g+** (наивысшее качество) | `web/v3/models/v2g_v3.pdn` | 1,94 / 1,29 МБ | 1,62 МБ | **547×** (пик 589×) | 326× | 3,0 мс |
| **Heart v3** (по умолчанию, приложение <1 МБ) | `web/v3/models/v3.pdn` | 0,93 / 0,65 МБ | **0,98 МБ** | **990×** (пик 1 088×) | 596× | **1,6 мс** |
| **Heart v4** (самая быстрая и самая маленькая) | `web/v3/models/v4.pdn` | 0,58 / 0,41 МБ | **0,74 МБ** | **1 326×** (пик 1 448×) | **865×** | **1,3 мс** |

### Heart v2 и голоса Phonon (`onnx/`, `web/v2/`, `web/pv/`)

| Голос | На чём обучен | Файл ONNX | Нативно | Браузер |
|---|---|---:|---:|---:|
| **Heart** v2f lite | Kokoro-82M `af_heart` | 2,64 МБ | **274x** | **185x** |
| Heart v2f (лучшие оценки в v2) |  | 3,42 МБ | 234x | 149x |
| Heart v2g (потоковый режим v2) |  | 2,32 МБ | **292x** | **201x** |
| **Wren** | Phonon-31m-en, встроенный голос | 5,34 МБ | 105x | 80x |
| **Everly, Hadley, Bryony, Maeve, Miles, Trevor, Hugh** | Phonon-31m-en + phonon-voices | 5,34 МБ | от 104x до 106x | 80x |
| **Edwin** |  | 6,50 МБ | 82x | 55x |

Во сколько раз быстрее реального времени на 1 ядре: нативно — onnxruntime 1.31; в браузере — pdn с relaxed SIMD в Chrome и Edge (Firefox и Safari: 70–85% от этого).

## Быстрый старт

### Python

```bash
pip install -r requirements.txt      # about 0.5 GB, no PyTorch
python tts.py "Hello there. How are you?" --voice hadley --out hello.wav    # --list for voices; Heart takes --model v2g
```

```python
from tts import MesmTTS              # downloads the voice's ONNX file on first use
tts = MesmTTS("miles")
audio = tts.synth("Good evening.")    # float32, 24 kHz
tts.save("Good evening.", "evening.wav")
```

### Браузер, без установки

**Поколение Heart v3 (приложение меньше 1 МБ при холодной загрузке, eSpeak NG не нужен):**

```html
<script type="module">
import { loadParadee } from "https://mesmer.tools/paradee/v3/paradee.mjs";
const tts = await loadParadee({ model: "v3" });   // "v3" (0.98 MB app), "v4" (0.74 MB, fastest), or "v2g_v3"
const audio = await tts.synth("Your text never leaves this tab.");   // Float32Array, 24 kHz
for await (const chunk of tts.stream("Long text streams from the first few milliseconds.")) { /* play chunk */ }
</script>
```

**Голоса Phonon (`web/pv/`) и Heart v2 (`web/v2/`):**

```html
<script type="module">
import { loadParadee, relaxedSimdSupported } from "https://mesmer.tools/paradee/pv/pv.mjs";
const tts = await loadParadee({
  model: "https://huggingface.co/mesmertech/mesm-tts/resolve/main/web/voices/hadley.pdn",
  base: "https://mesmer.tools/paradee/v2/",
  wasm: `https://mesmer.tools/paradee/pv/engine/${relaxedSimdSupported() ? "pdn_r" : "pdn"}.wasm`,
  join: { gapScale: 0.496, leadKeepS: 0.02 },                 // this voice's "join" in voices.json
  espeakUrl: "https://mesmer.tools/paradee/espeak.mjs",       // eSpeak NG for unknown words (GPL)
});
const audio = await tts.synth("Your text never leaves this tab.");   // Float32Array, 24 kHz
for await (const chunk of tts.stream("Long text streams, sentence by sentence.")) { /* play chunk */ }
</script>
```

Heart v2 остаётся без изменений по адресу `https://mesmer.tools/paradee/v2/paradee.mjs` (`model: "v2f_lite" | "v2f" | "v2g"`). Чтобы разместить его у себя, раздайте корень репозитория командой `python -m http.server 8000` и откройте `http://localhost:8000/web/demo.html` (или `http://localhost:8000/web/v3/example.html`). О сборщиках и воркерах: [`web/v3/README.md`](https://huggingface.co/mesmertech/mesm-tts/blob/40a3b2aa25ac9f1eea64b7ecb1da39891590820e/web/v3/README.md) и [`web/v2/README.md`](https://huggingface.co/mesmertech/mesm-tts/blob/40a3b2aa25ac9f1eea64b7ecb1da39891590820e/web/v2/README.md).

### Node, без зависимостей

```bash
node web/say.mjs "Hello from Heart v3." hello.wav heart --model v3        # v3 | v4 | v2g_v3 | v2f_lite | v2f | v2g
node web/say.mjs "Good evening. Shall we begin?" evening.wav edwin        # --list for voices
```

### Чистый ONNX

У каждого файла в `onnx/` тот же интерфейс, что и у Paradee-8M v1.1:

| имя | тип |  |
|---|---|---|
| `input_ids` (вход) | int64 `[1, T]` | `0`, идентификаторы фонем (`tokenizer.json`), `0`; T ≤ 512 |
| `speed` (вход) | float32 `[1]` | 1,0 = темп, на котором шло обучение |
| `waveform` (выход) | float32 `[1, samples]` | моно, 24 кГц |

```python
import numpy as np, onnxruntime as ort
s = ort.InferenceSession("onnx/voices/hadley.onnx", providers=["CPUExecutionProvider"])
wav = s.run(None, {"input_ids": ids, "speed": np.ones(1, np.float32)})[0][0]   # ids: np.int64 [1, T]
```

## Тесты

![Поколение Heart v3: полный объём загрузки в браузер при холодном старте и скорость в V8 WebAssembly на 1 потоке](../../../_media/mesm-doc/browser_v3.png)

![Размер файла и скорость на одном ядре процессора: Heart и голоса Phonon в сравнении с Kokoro-82M, Phonon-31m-en и Paradee-8M v1.1](../../../_media/mesm-doc/speed_vs_size.png)

Все изображения рисует `assets/make_images.py` по образцам и файлам тестов из этого же репозитория; скорости учителей пересчитаны по прогонам с чередованием. Полные таблицы и протоколы: [`benchmarks/README.md`](../mesm-tests/mesm-tests.ru.md).

### Скорость в браузере: поколение Heart v3 (1 поток, V8, TEST-200)

Прогоны чередовались с Paradee-8M v1.1 на onnxruntime-web 1.22 (18,1×) и с Heart v2g на pdn v2 (233,5× с relaxed SIMD / 161,7× с SIMD128):

| Модель | Приложение при холодной загрузке (br11) | pdn v3, relaxed SIMD | pdn v3, SIMD128 | Первый звук | Холодный старт | Куча WASM |
|---|---:|---:|---:|---:|---:|---:|
| Heart v2g (для сравнения, движок v2) | ~3,0 МБ | 233,5× (pdn v2) | 161,7× | 8,2 мс | 53,6 мс | 29,6 МБ |
| **Heart v2g+** (`v2g_v3`) | **1,62 МБ** | **547,1×** (пик 589×) | 325,7× | 3,0 мс | 41,6 мс | 10,7 МБ |
| **Heart v3** (`v3`) | **0,98 МБ** | **990,3×** (пик 1 088×) | 596,3× | **1,6 мс** | 21,9 мс | 6,2 МБ |
| **Heart v4** (`v4`) | **0,74 МБ** | **1 325,7×** (пик 1 448×) | **864,5×** | **1,3 мс** | **17,6 мс** | **4,7 МБ** |

### Нативная скорость (onnxruntime 1.31, 1 поток)

| Модель | Во сколько раз быстрее реального времени | Относительно Paradee-8M v1.1 |
|---|---:|---:|
| Paradee-8M v1.1 int8 | 42,3 | 1,00 |
| **Heart v2g** | **291,5** | **6,89x** |
| **Heart v2f lite** | **273,8** | **6,47x** |
| Heart v2f | 234,1 | 5,53x |
| Голоса Phonon (Edwin) | от 104,1 до 105,8 (82,0) | от 2,46x до 2,50x (1,94x) |

Учителя на том же ядре: Kokoro-82M (PyTorch) — 1,04x от реального времени, Phonon-31m-en (f32) — от 1,7x до 2,9x.

### Скорость в браузере (1 поток, V8)

| Модель | onnxruntime-web | pdn (relaxed SIMD) | Первый звук | Холодный старт |
|---|---:|---:|---:|---:|
| Paradee-8M v1.1 | 15,1x |  |  | 3,6 с |
| **Heart v2g** | 96,5x | **201,3x** | **10 мс** | **60 мс** |
| **Heart v2f lite** | 84,8x | **185,2x** | 20 мс | 75 мс |
| Heart v2f | 73,4x | 148,7x | 29 мс | 84 мс |
| Голоса Phonon (Edwin) |  | 80,0x (54,7x) | 55 мс | от 111 до 115 мс |

Пиковая память процесса для Heart: от 100 до 117 МБ с pdn (от 38 до 40 КБ в brotli) и от 770 до 849 МБ с onnxruntime-web.

### Телефоны

| Устройство | Heart | Голоса Phonon | v1.1 на onnxruntime-web |
|---|---:|---:|---:|
| **iPhone 13 Pro**, Safari (рабочая страница сайта, измерено вручную) | **~50x** | **~33x** |  |
| Ядро настольного компьютера, замедленное примерно в 6 раз (вместо слабого телефона) | 32x (v2g) |  | 2,6x |

### Качество: Heart (TEST-200, отложенный набор, 3 начальных значения генератора)

|  | Paradee-8M v1.1 | Heart v2f | Heart v2f lite | Heart v2g | Kokoro-82M |
|---|---:|---:|---:|---:|---:|
| UTMOS ↑ | 4,391 | **4,462** | 4,453 | 4,453 | 4,520 |
| WER ↓ | 5,85% | 5,65% | 5,64% | **5,48%** | 5,67% |
| WER с ограничением ↓ | 5,17% | 4,91% | **4,84%** | 4,91% |  |

Heart значимо естественнее v1.1 (UTMOS от +0,06 до +0,07), а по WER статистически неотличим от v1.1 и Kokoro-82M.

### Качество: поколение Heart v3 (TEST-200, отложенный набор, 3 начальных значения генератора)

|  | Heart v2g (базовый уровень v2) | Heart v2g+ (`v2g_v3`) | Heart v3 (`v3`) | Heart v4 (`v4`) |
|---|---:|---:|---:|---:|
| UTMOS ↑ | 4,451 ± 0,001 | 4,446 ± 0,001 | **4,447 ± 0,002** | 4,417 ± 0,002 |
| WER (Whisper-base) ↓ | 5,51% ± 0,08 | 5,85% ± 0,15 | 5,74% ± 0,06 | **5,39% ± 0,06** |
| WER (large-v3-turbo) ↓ | 3,17% ± 0,03 | 3,13% ± 0,04 | 2,98% ± 0,05 | **2,94% ± 0,03** |

Heart v3 обходит v2g на 0,19 п. п. по WER с Whisper large-v3-turbo (2,98% против 3,17%), а всё браузерное приложение занимает 0,98 МБ. Heart v4 достигает WER 2,94% с Whisper large-v3-turbo (−0,23 п. п. к v2g), а всё браузерное приложение занимает 0,74 МБ.

### Качество: голоса Phonon (DEV-400, в сравнении с собственными учителями)

| Голос | UTMOS, ученик / учитель | WER, ученик / учитель | WER с ограничением, ученик − учитель, 95%-й ДИ (п. п.) |
|---|---:|---:|---:|
| Wren | 4,417 / 4,452 | 6,24% / 6,11% | [−0,26, +0,61] |
| Everly | 4,346 / 4,434 | 6,09% / 6,12% | [−0,54, +0,29] |
| Hadley | 4,469 / 4,496 | 5,98% / 6,10% | [−0,41, +0,51] |
| Bryony | 4,172 / 4,331 | 6,95% / 7,43% | [−0,78, +0,21] |
| Maeve | 4,391 / 4,442 | 6,31% / 6,20% | [−0,39, +0,59] |
| Miles | 4,258 / 4,365 | 6,17% / 6,45% | [−0,49, +0,36] |
| Trevor | 4,323 / 4,425 | 6,23% / 6,17% | [−0,30, +0,55] |
| Edwin | 4,216 / 4,389 | 6,05% / 6,16% | [−0,56, +0,34] |
| Hugh | 4,267 / 4,367 | 6,83% / 6,58% | [−0,35, +0,64] |

Ни одно различие в WER с ограничением не значимо. DEV-400 — отложенный набор, но по нему выбирали модели, поэтому это промежуточные показатели разработки.

### Как мы проверяли

- **Тексты:** TEST-200 — 200 отложенных предложений WikiText-103 с карточки Paradee-8M v1.1 ([источник](https://github.com/sahilmahendrakar/paradee)), к ним обращались один раз на выпуск; DEV-400 — для отбора; XDEV-1600 — для малых различий в WER.
- **WER:** Whisper-base, в том числе с ограничением в 3 ошибки на предложение; Whisper large-v3-turbo — для подстраховки.
- **Естественность:** UTMOS22-strong — модель, которая предсказывает MOS, а не проверка на слушателях.
- **Значимость:** парный бутстреп по предложениям; различие засчитывается, только если его 95%-й ДИ не включает ноль и оно превышает шум между начальными значениями генератора.
- **Скорость:** одно выделенное P-ядро i7-14700K на 4,5 ГГц, 1 поток, чередование с базовым вариантом, медиана 3 раундов.

## Как это сделано

Команда ИИ-агентов для программирования, запущенных из [T3 Code](https://t3.codes), создала модели, движок и систему оценки примерно за неделю на одной настольной видеокарте. Агент-оркестратор написал задание (*«Превзойти Paradee-8M v1.1 сразу по всем трём осям: быстрее, меньше и лучше»*) и запустил специализированных агентов; человек ставил цели, слушал и принимал решения. Курс меняли короткие промпты:

- *«Итоговая модель работает в браузере, на телефоне и ноутбуке».* С этого момента скорость оценивали в браузере.
- *«Думайте шире среды выполнения».* WASM-файл onnxruntime-web на 21,6 МБ во много раз превосходил модель на 3 МБ, поэтому один из агентов написал pdn.
- *«Добавьте голосов: четыре женских, четыре мужских».* Ещё семь голосов Kokoro прошли проверки агентов, но человек счёл их *«недостаточно хорошими»*, поэтому проект перешёл на другого учителя — Phonon-31m-en.
- Следующий раунд работы ИИ-агентов в T3 Code продвинул Heart дальше: модели поменьше, более быстрый движок WebAssembly (`pdn v3`) и единый компактный браузерный фонемизатор без потерь со встроенной обработкой незнакомых слов. В итоге всё приложение при холодной загрузке стало меньше 1 МБ, а скорость превысила 1 300× от реального времени на одном потоке процессора.

Правила: TEST никогда не использовали для выбора, и каждое улучшение должно было превысить шум между начальными значениями генератора.

## Файлы

| Путь | Что там |
|---|---|
| `onnx/heart/`, `onnx/voices/` | `v2f_lite`, `v2f`, `v2g` голоса Heart (математика int8; парные варианты `*_noint8` — математика fp32) и девять голосов Phonon |
| `web/` | браузерные комплекты, которые раздаёт mesmer.tools: `v3/` (поколение Heart v3 + компактный G2P PLX2), `v2/` (Heart v2), `pv/` (голоса Phonon), `voices/*.pdn`, `demo.html`, `say.mjs` |
| `tts.py`, `voices.json` | запуск на Python; для каждого голоса — файлы, sha256, громкость, стыки, качество |
| `samples/`, `assets/`, `benchmarks/` | записи, приведённые выше, изображения, полные таблицы тестов и исходные JSON |

## Ограничения

- Только английский: фонемы misaki для американского английского, в том числе у британских голосов.
- Ниже учителей: Heart уступает Kokoro примерно 0,06 UTMOS, голоса Phonon уступают Phonon от 0,03 до 0,17. Исследования MOS с участием людей не было.
- Для редких слов (примерно 3,5% слов DEV) нужен eSpeak NG (GPL-3.0, в комплект не входит).
- Не больше 512 идентификаторов фонем (примерно 25 с) за вызов; более длинные предложения разбиваются.
- Результат не воспроизводится бит в бит: модели сами генерируют себе шум.
- Скорости получены на одном ядре настольного компьютера; цифра для iPhone измерена вручную.

## Ответственное использование

Не используйте эти синтетические голоса, чтобы выдавать себя за реальных людей или вводить слушателей в заблуждение; сообщайте, что речь синтезирована.

## Лицензия и благодарности

Apache-2.0 (`LICENSE`, `NOTICE`) распространяется на модели, движок и весь код в этом репозитории. Построено на этих проектах под Apache-2.0:

- [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) от hexgrad: учитель Heart (`af_heart`).
- [Paradee-8M v1.1](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1) авторства Sahil Mahendrakar: Heart построен на ней и на её [коде обучения](https://github.com/sahilmahendrakar/paradee).
- [Phonon-31m-en](https://huggingface.co/gradium/phonon-31m-en) и [phonon-voices](https://huggingface.co/gradium/phonon-voices) от Gradium: учителя остальных девяти голосов. Phonon построена на [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) от Kyutai и кодеке Mimi. В этом репозитории нет весов Phonon, Pocket TTS или Mimi, и мы использовали только модель 31m под Apache-2.0, а не модели 40m под CC BY-NC.
- [misaki](https://github.com/hexgrad/misaki) от hexgrad: фонемизатор, перенесённый на JavaScript в `web/*/frontend/`.

Создано в [mesmer.tools](https://mesmer.tools).
