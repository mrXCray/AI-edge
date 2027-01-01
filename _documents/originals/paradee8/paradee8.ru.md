---
kind: translation
source_id: paradee8
source_card: _sources/paradee8.md
title: "Архитектура и обучение Paradee"
original_title: "Paradee-8M-v1.1"
added: '2027-01-01'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/paradee8/paradee8.original.md
original_sha256: 671939848e4f669b7015d67f07c333232f855d1b247fe72d7560379b5363d453
sources:
  - https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1
tags: [source, models]
translator: claude
---

# Архитектура и обучение Paradee

[Оригинал](paradee8.original.md) · [Источник](../../../_sources/paradee8.md)

> Примечание переводчика: переведено целиком с английского. Заголовок оригинала: «Paradee-8M v1.1». Команды и код оставлены без изменений.

Paradee — небольшая модель синтеза английской речи. В ней 7,88 млн параметров, она дистиллирована из [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) и говорит одним голосом — `af_heart` из Kokoro.

- **Маленькая.** Модель в int8 — это один файл ONNX на 8,5 МБ против 325 МБ у Kokoro.
- **Быстрая.** На одном потоке процессора, без видеокарты, она работает примерно в 62 раза быстрее реального времени. На одну секунду речи уходит примерно 16 мс.
- **Близка к учителю.** Её оценка UTMOS — 4,39 (у Kokoro 4,52), доля ошибок в словах (WER) — 5,9% (у Kokoro 5,7%).
- **Легко подставить вместо прежней.** Входы и выход ONNX те же, что у v1.0.

Код, сценарии обучения и пакет для Python лежат в [github.com/sahilmahendrakar/paradee](https://github.com/sahilmahendrakar/paradee). Статья [Paradee: Distilling Kokoro-82M into an 8M-Parameter Single-Voice Text-to-Speech Model](https://huggingface.co/papers/2610.06817) описывает v1.0.

## Что изменилось после v1.0

Текстовая часть — тот же файл, что и в [Paradee-8M v1.0](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.0), первая часть декодера — тоже. Изменилась последняя часть декодера — та, что собственно и записывает отсчёты звука.

В v1.0 работал собственный звуковой генератор Kokoro, только меньшей ширины. Он начинает с 80 кадров в секунду и шаг за шагом повышает частоту до 24 000 отсчётов в секунду. Поздние шаги обрабатывают очень много отсчётов и потому работают медленно. Кроме того, на звонких звуках (гласных и других звуках, при которых вибрируют голосовые связки) слышалось лёгкое жужжание, поэтому в v1.0 на выходе стоял фильтр, который исправлял фазу такого звука. Фаза — это положение во времени волны каждой частоты; когда волны разных частот расходятся между собой, голос начинает жужжать.

В v1.1 и генератор, и фильтр заменены новой выходной частью, которая делает всю работу на 80 кадрах в секунду и никогда не повышает частоту.

- **Звонкий звук.** Выходная часть начинает с чистых синусоид на основной частоте голоса и на кратных ей частотах — из них и состоит звонкий звук. Она выучивает усиление для каждой полосы частот, плавно меняющееся по частоте, и небольшую поправку по времени. Синусоиды с самого начала выровнены по основной частоте, поэтому фазовый фильтр больше не нужен.
- **Всё остальное.** Дыхание, шипение и согласные получаются из настоящего случайного шума, которому выходная часть придаёт форму. Часть этого шума пульсирует в такт основной частоте, как в звонком звуке с придыханием, а второй шумовой тракт работает с шагом 3 мс, чтобы резкие согласные и начала слов не смазывались.

В итоге модель более чем в 3 раза быстрее v1.0, при той же доле ошибок в словах и с меньшим жужжанием. UTMOS (см. «Результаты») этого жужжания не улавливает. Его улавливает другой показатель: сколько энергии приходится на частоты, кратные основной, по сравнению с серединами между ними, в полосе от 2 до 4 кГц. Чем выше значение, тем чище звонкий звук. У Kokoro 3,1 дБ, у v1.0 — 1,3 дБ, у v1.1 — 3,9 дБ, на одних и тех же 200 отложенных предложениях в PyTorch.

## Образцы

Пять отложенных предложений в исполнении Paradee v1.1, v1.0 и их учителя. Сами предложения — в [`samples/sentences.txt`](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/sentences.txt).

| № | Paradee v1.1 | Paradee v1.0 | Kokoro-82M (учитель) |
|---|---|---|---|
| 1 | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/1_paradee.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/1_paradee_v1.0.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/1_kokoro.wav) |
| 2 | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/2_paradee.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/2_paradee_v1.0.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/2_kokoro.wav) |
| 3 | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/3_paradee.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/3_paradee_v1.0.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/3_kokoro.wav) |
| 4 | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/4_paradee.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/4_paradee_v1.0.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/4_kokoro.wav) |
| 5 | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/5_paradee.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/5_paradee_v1.0.wav) | [слушать](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/samples/5_kokoro.wav) |

## Использование

```bash
pip install git+https://github.com/sahilmahendrakar/paradee
python -m paradee "Paradee is a small voice that runs anywhere." -o hello.wav
```

```python
from paradee import Paradee, SAMPLE_RATE
import soundfile as sf

tts = Paradee()
sf.write("hello.wav", tts("Paradee is a small voice that runs anywhere."), SAMPLE_RATE)
```

## Файлы

| Файл | Что это |
|---|---|
| `onnx/paradee_int8.onnx` | Вся модель в одном графе, веса в int8 (8,5 МБ). Используйте этот файл. |
| `onnx/paradee.onnx` | Тот же граф в fp32 (35 МБ). Звучит так же. |
| `config.json` | Словарь фонем Kokoro и частота дискретизации |
| `tokenizer.json` | Тот же словарь в формате, который загружают transformers.js и kokoro-js |
| `pytorch/text_side.pt`, `pytorch/decoder.pt` | Веса обеих половин для PyTorch, для кода обучения на GitHub. Текстовая часть — тот же файл, что и в v1.0. |
| `samples/` | Аудио, приведённое выше |
| `assets/quality_vs_speed.png`, `assets/wer_vs_speed.png` | Графики из раздела «Результаты» |

Граф ONNX превращает идентификаторы фонем в аудио.

- **Входы.** `input_ids` — int64 `[1, T]`, идентификаторы фонем из `config.json` с токеном-заполнителем `0` с каждого конца, всего не больше 512. `speed` — float32 `[1]`, где 1,0 — обычный темп.
- **Выход.** `waveform` — float32 `[1, samples]` с частотой 24 кГц.

Граф сам генерирует себе случайный шум, поэтому два запуска на одном и том же тексте немного различаются в шумовых участках звука.

Фонемы нужно записывать так, как их записывает [misaki](https://github.com/hexgrad/misaki) — собственная библиотека Kokoro для перевода букв в фонемы: при обучении Paradee видела только такую запись. В браузере kokoro-js получает фонемы через eSpeak NG. Там [`web/misaki.js`](https://github.com/sahilmahendrakar/paradee/blob/main/web/misaki.js) переводит запись eSpeak в запись misaki. Без него Whisper ослышивается примерно на 31% слов, с ним — примерно на 2%.

## Результаты

Все числа получены на одних и тех же 200 отложенных предложениях и оценены одинаково. Скорость показывает, во сколько раз быстрее реального времени работает модель на одном потоке процессора Apple M4 Pro.

<p align="center">
  <img width="80%" alt="UTMOS и скорость у Paradee v1.1, v1.0 и других небольших моделей" src="https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/assets/quality_vs_speed.png" />
</p>

<p align="center">
  <img width="80%" alt="Доля ошибок в английских словах и скорость у Paradee v1.1, v1.0 и других небольших моделей" src="https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1/blob/330617ad1f097b4f6b02c103e54b39006c090b45/assets/wer_vs_speed.png" />
</p>

| Модель (голос) | Параметры | Размер файла | Скорость | UTMOS | WER |
|---|---:|---:|---:|---:|---:|
| **Paradee v1.1 (af_heart), int8 ONNX** | **7,88 млн** | **8,46 МБ** | **62,1x** | **4,39** | **5,9%** |
| Paradee v1.0 (af_heart), int8 ONNX | 8,07 млн | 9,04 МБ | 18,5x | 4,41 | 5,9% |
| Paradee v1.0 (af_heart), PyTorch, из статьи | 8,07 млн | 8,45 МБ | 25,0x | 4,41 | 5,7% |
| Kokoro-82M, учитель (af_heart) | 81,8 млн | 325 МБ | 7,6x | 4,52 | 5,7% |
| Kokoro-7M-Distill (af_msa) | 7,48 млн | 30,1 МБ | 35,5x | 4,18 | 7,4% |
| Piper, en_US-lessac-medium | 15,7 млн | 63,2 МБ | 15,4x | 4,36 | 8,8% |
| KittenTTS nano 0.8 (Bella) | 14,0 млн | 56,8 МБ | 10,7x | 4,01 | 5,5% |

Первые две строки — выпущенные файлы ONNX, прогнанные через один и тот же сценарий в onnxruntime. Их можно прямо сравнивать между собой. Остальные строки перенесены без изменений с карточки v1.0 и из статьи, где скорость измеряли раньше и в других условиях (PyTorch для Paradee и Kokoro, собственная среда выполнения каждой из остальных моделей, причём время Piper и KittenTTS отсчитывали от текста, а не от фонем). Поэтому их скорости нельзя прямо сравнивать с первыми двумя строками. Две строки v1.0 показывают, насколько меняют число одни только условия измерения. Размер файла — это размер модели в том виде, в каком её распространяют (Paradee в int8, остальные в fp32).

UTMOS — нейросеть, обученная на оценках людей. Она предсказывает, насколько естественно звучит запись, по шкале от 1 до 5. WER — доля слов, которые Whisper (base) расшифровывает неверно. Каждая модель говорит своим голосом, поэтому UTMOS сравнивает естественность, а не близость к `af_heart`.

Результаты [Open TTS Leaderboard](https://huggingface.co/spaces/hf-audio/open_tts_leaderboard) на [карточке v1.0](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.0) относятся к v1.0.

## Как это сделано

В Paradee 4,23 млн параметров приходится на текстовую часть и 3,65 млн — на декодер. Половины обучали по отдельности, с замороженным учителем, на 12 000 предложений WikiText-103 (23,9 часа), прочитанных Kokoro.

1. Текстовая часть учится предсказывать по фонемам длительности фонем, основную частоту, громкость и кодирование признаков учителя. Это собственный код Kokoro меньшей ширины, без изменений с v1.0.
2. Декодер учится превращать длительности, основную частоту, громкость и кодирование признаков учителя в его аудио: сначала с функциями потерь по спектрограмме, затем состязательно. Его первая часть — код Kokoro меньшей ширины, взятый из v1.0, а последняя — новая выходная часть. Две дополнительные функции потерь подгоняют то, насколько тональны и насколько пульсируют верхние частоты учителя.
3. Половины соединяют без дальнейшего обучения.

Всё обучение шло на одном MacBook Pro.

## Ограничения

- Только английский, с американским произношением, и один голос.
- Числа, сокращения и необычные слова произносятся ровно настолько хорошо, насколько с ними справляется misaki.
- Согласные и начала слов чуть менее близки к учителю, чем в v1.0.

## Лицензия

Apache 2.0, как и у Kokoro-82M.

## Цитирование

Статья описывает v1.0.

```bibtex
@misc{mahendrakar2026paradee,
  title  = {Paradee: Distilling Kokoro-82M into an 8M-Parameter Single-Voice Text-to-Speech Model},
  author = {Mahendrakar, Sahil},
  year   = {2026},
  url    = {https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.0}
}
```
