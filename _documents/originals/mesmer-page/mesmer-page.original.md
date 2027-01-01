# TTS generator with a *578 kB model*

The whole voice is one file, and it reads you a whole book in seconds, on your device.

## From 8.5 MB to under 1 MB, and 84× faster

onnxruntime-webpdn, my engine

### Paradee v1.1

Where I started: Kokoro-82M’s Heart voice, distilled to 7.6M parameters, on onnxruntime-web.

**8.5 MB** · **15×** realtime

### Faster sound maths

A closed-form sine bank, radix-4 STFTs, and tables rebuilt at start-up instead of stored in the file. Same weights.

**8.1 MB** · **28×** realtime

### Smaller text side

Every layer packed into the fewest bits it can take: 4, 6 or 8.

**4.6 MB** · **33×** realtime

### No copying

The decoder’s tensors are laid out so the STFT stages never copy data between them.

**4.6 MB** · **34×** realtime

### Better decoder, v2d

A new decoder head with a 300-point noise path, trained adversarially.

**5.0 MB** · **41×** realtime

### Slimmer decoder

From 256 channels to 192, distilled from the wider one.

**4.3 MB** · **45×** realtime

### 8-bit maths, v2e

Fine-tuned for its own 4-bit weights, so the biggest multiplications run in int8.

**4.0 MB** · **50×** realtime

### Slimmer again

128 channels, half as wide as v1.1.

**3.6 MB** · **54×** realtime

### New sound stage, v2f

One inverse STFT makes both the harmonics and the noise.

**3.4 MB** · **73×** realtime

### v2f lite

A narrower text encoder, 0.8 MB smaller.

**2.6 MB** · **85×** realtime

### No LSTM, v2g

Everything is convolutional and runs in chunks, so sound can start before the sentence is finished.

**2.3 MB** · **97×** realtime

### My own engine, pdn

C compiled to WebAssembly for exactly this model: 136 kB in place of 21.6 MB. The same v2g weights.

**2.3 MB** · **201×** realtime

### pdn v3, v2g+

A redesigned engine, and one compact English phonemizer that also handles words it has never seen.

**1.9 MB** · **547×** realtime

### Heart v3

Model, engine and phonemizer together come to 0.98 MB.

**930 kB** · **990×** realtime

### Heart v4

The smallest file: 0.74 MB for everything, and the first sound after 1.3 ms.

**578 kB****1,326×** realtime

### Heart v5.9

A new model that reads sentences of any length in one go, on a smaller engine. 0.78 MB for everything.

**1.1 MB****1,199×** realtime

### Heart v5.9 turbo

The fastest, in the smallest app: 0.61 MB for everything, compressed.

**661 kB****1,641×** realtime

## Every version, side by side

The smallest scores higher for naturalness than the 8.46 MB one I started from.

As of August 2015, there were 169 proposed targets for these goals and 304 proposed indicators to show compliance.

White dwarf stars, if they have a near companion, may then become Type Ia supernovae.

According to Herodotus, this was because they had decided in council that they could not beat the Allies in a naval battle.

The ashes were later taken to Veluvana, where they were enshrined in a silver stupa.

Ten priests of the Evangelical Lutheran Church of Finland and 90 (moderate) socialists were executed also.

| Model | Size | Naturalness | Errors, Whisper base | Errors, Whisper turbo |
| --- | --- | --- | --- | --- |
|  | 1.06 MB | 4.40 | – | 3.1% |
|  | 661 kB | 4.37 | – | 3.0% |
|  | 578 kB | 4.42 | 5.4% | 2.9% |
|  | 930 kB | 4.45 | 5.7% | 3.0% |
|  | 1.94 MB | 4.45 | 5.8% | 3.1% |
|  | 2.32 MB | 4.45 | 5.5% | 3.2% |
|  | 2.64 MB | 4.45 | 5.6% | – |
|  | 3.42 MB | 4.46 | 5.7% | 3.4% |
|  | 8.46 MB | 4.39 | 5.8% | 3.1% |
|  | 327 MB | 4.52 | 5.7% | 3.4% |

## Everything it needs: 0.61 MB

Voice, dictionary and engine, compressed.

#### Engine, unpacked

onnxruntime-web**21.6 MB**

pdn v5**141 kB**

#### Voice, unpacked

Paradee v1.1**8.46 MB**

Heart v5.9 turbo**661 kB**

#### Memory

Paradee v1.1**646 MB**

Heart v5.9 turbo**68.1 MB**

#### Cold start

Paradee v1.1**3.6 s**

Heart v4**18 ms**

## Race them on your device

The same words through every engine, one after another.

Kokoro-82M 93 MB

1. **Heart v5.9 turbo**
   
   pdn v5661 kB
2. **Heart v5.9**
   
   pdn v51.1 MB
3. **Heart v4**
   
   pdn v3578 kB
4. **Heart v3**
   
   pdn v3930 kB
5. **Heart v2g+**
   
   pdn v31.9 MB
6. **v2g**
   
   pdn v22.3 MB
7. **v2f**
   
   pdn v23.5 MB
8. **v2f**
   
   onnxruntime-web3.4 MB
9. **Paradee v1.1**
   
   onnxruntime-web8.5 MB

28 MB the first time. Best on a computer: some of these engines need a lot of memory.

This device

What they read

I started with a voice model that ran about fifteen times faster than real time in a browser. Then I rebuilt its sound engine, slimmed down every layer, and wrote a tiny WebAssembly runtime just for it. Now the same voice starts talking before you can blink.

## Time to first sound

#### Who speaks firstWaitingSpeaking

- **v2g**pdn
  
  **45 ms**
- **v2f lite**pdn
  
  **90 ms**
- **v2f lite**onnxruntime-web
  
  **326 ms**
- **Paradee v1.1**onnxruntime-web
  
  **1.8 s**

#### Times realtime

- **v2g**pdn
  
  **49×**
- **v2f lite**pdn
  
  **46×**
- **v2f lite**onnxruntime-web
  
  **22×**
- **Paradee v1.1**onnxruntime-web
  
  **3.9×**

## One CPU core beats a graphics card

Times faster than realtime.

- **pdn**one CPU core
  
  **184×**
- **onnxruntime-web**RTX 4070 Ti
  
  **113×**
- **onnxruntime-web**one CPU core
  
  **89×**

## A radio play in four voices

Pick the cast. Your device performs it.

NarratorWrenUS femaleInspector PikeMaeveUK femaleThe touristTrevorUS maleThe bakerBryonyUK female

4 voices to download, 19 MB

### The Case of the Last Croissant

1. **Narrator**
   
   It was a quarter past midnight when the bell above the bakery door rang.
2. **Inspector Pike**
   
   Right. Nobody move. Somebody has eaten the last croissant.
3. **The tourist**
   
   Whoa, whoa. I just got here! I only came in to ask for directions.
4. **The baker**
   
   He's telling the truth, Inspector. He's been holding that map upside down for ten minutes.
5. **Inspector Pike**
   
   Then tell me, who has crumbs on their sleeve?
6. **Narrator**
   
   Everyone looked down. Everyone had crumbs on their sleeve.
7. **The tourist**
   
   Okay. In my defence, they were really good croissants.
8. **The baker**
   
   I'll put another batch in the oven.
9. **Narrator**
   
   And that, as they say, was the end of the case.

## All ten voices

| Voice | Sounds | Download | Speed | Naturalness | Its original | Word errors against it | Voice match | Comes from |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Heart v5.9US female | Clear | 1.1 MB | 1,199× | 4.40 | 4.52 | – | – | Kokoro-82M af_heart |
| WrenUS female | Light | 4.8 MB | 80× | 4.42 | 4.45 | +0.2 points | 0.86 | Phonon-31m-en, built-in |
| EverlyUS female | Soft | 4.8 MB | 80× | 4.35 | 4.43 | −0.1 points | 0.88 | Phonon-31m-en |
| HadleyUS female | Calm | 4.8 MB | 80× | 4.47 | 4.50 | 0.0 points | 0.88 | Phonon-31m-en |
| BryonyUK female | Warm | 4.8 MB | 80× | 4.17 | 4.33 | −0.3 points | 0.86 | Phonon-31m-en |
| MaeveUK female | Bright | 4.8 MB | 80× | 4.39 | 4.44 | +0.1 points | 0.88 | Phonon-31m-en |
| MilesUS male | Resonant | 4.8 MB | 80× | 4.26 | 4.37 | −0.1 points | 0.88 | Phonon-31m-en |
| TrevorUS male | Lively | 4.8 MB | 80× | 4.32 | 4.42 | +0.1 points | 0.85 | Phonon-31m-en |
| EdwinUK male | Crisp | 5.9 MB | 55× | 4.22 | 4.39 | −0.1 points | 0.87 | Phonon-31m-en |
| HughUK male | Gentle | 4.8 MB | 80× | 4.27 | 4.37 | +0.2 points | 0.88 | Phonon-31m-en |

## Put it on your own site

Static files. No server, no API key.

Paste it into any page. Everything loads from mesmer.tools.

Put the files on any static host. Speech streams from a worker, so the page stays smooth.

One file per voice. Their names and settings are in voices.json.

Writes a WAV from the command line. Node 20+, no dependencies.

The ONNX files, with onnxruntime and misaki.

[speak.html1 kB](data:text/html;charset=utf-8,%3C!doctype%20html%3E%0A%3Cmeta%20charset%3D%22utf-8%22%3E%0A%3Cscript%20type%3D%22module%22%3E%0A%20%20import%20%7B%20loadParadee%20%7D%20from%20%22https%3A%2F%2Fmesmer.tools%2Fparadee%2Fv5%2Fparadee.mjs%22%3B%0A%20%20const%20tts%20%3D%20await%20loadParadee(%7B%20model%3A%20%22v59_hq%22%20%7D)%3B%20%20%2F%2F%20or%20%22v59_turbo%22%0A%20%20document.querySelector(%22%23speak%22).onclick%20%3D%20async%20()%20%3D%3E%20%7B%0A%20%20%20%20const%20audio%20%3D%20await%20tts.synth(%22Hello%20from%20my%20own%20page.%22)%3B%20%20%2F%2F%20Float32Array%2C%2024%20kHz%0A%20%20%20%20const%20ctx%20%3D%20new%20AudioContext(%7B%20sampleRate%3A%20tts.sampleRate%20%7D)%3B%0A%20%20%20%20const%20buf%20%3D%20ctx.createBuffer(1%2C%20audio.length%2C%20tts.sampleRate)%3B%0A%20%20%20%20buf.copyToChannel(audio%2C%200)%3B%0A%20%20%20%20const%20src%20%3D%20ctx.createBufferSource()%3B%0A%20%20%20%20src.buffer%20%3D%20buf%3B%20src.connect(ctx.destination)%3B%20src.start()%3B%0A%20%20%7D%3B%0A%3C%2Fscript%3E%0A%3Cbutton%20id%3D%22speak%22%3ESpeak%3C%2Fbutton%3E%0A)

HTML

```
<script type="module">
  import { loadParadee } from "https://mesmer.tools/paradee/v5/paradee.mjs";
  const tts = await loadParadee({ model: "v59_hq" });  // or "v59_turbo"
  document.querySelector("#speak").onclick = async () => {
    const audio = await tts.synth("Hello from my own page.");  // Float32Array, 24 kHz
    const ctx = new AudioContext({ sampleRate: tts.sampleRate });
    const buf = ctx.createBuffer(1, audio.length, tts.sampleRate);
    buf.copyToChannel(audio, 0);
    const src = ctx.createBufferSource();
    src.buffer = buf; src.connect(ctx.destination); src.start();
  };
</script>
<button id="speak">Speak</button>
```

All 19 files

| File | Size | What it is | SHA-256 |
| --- | --- | --- | --- |
| [v59_hq-f8656f9c.pdn5](https://mesmer.tools/paradee/v5/models/v59_hq-f8656f9c.pdn5) | 1.1 MB | Heart v5.9: 0.78 MB for the whole app (485 kB brotli), ~1,199× realtime on pdn v5 |  |
| [v59_turbo-a56ecdf8.pdn5](https://mesmer.tools/paradee/v5/models/v59_turbo-a56ecdf8.pdn5) | 661 kB | Heart v5.9 turbo: 0.61 MB for the whole app (311 kB brotli), ~1,641× realtime on pdn v5 |  |
| [us_neon-282215a2.plx3](https://mesmer.tools/paradee/v5/frontend/us_neon-282215a2.plx3) | 441 kB | The v5 phonemizer: lossless US-English lexicon + built-in OOV phonemizer (237 kB brotli, no eSpeak needed) |  |
| [v3-b851978a.pdn](https://mesmer.tools/paradee/v3/models/v3-b851978a.pdn) | 930 kB | Heart v3: 0.98 MB for the whole app (646 kB brotli), ~1,000× realtime on pdn v3 |  |
| [v4-c37f4484.pdn](https://mesmer.tools/paradee/v3/models/v4-c37f4484.pdn) | 578 kB | Heart v4: 0.74 MB for the whole app (405 kB brotli), ~1,326× realtime on pdn v3 |  |
| [v2g_v3-07de65a4.pdn](https://mesmer.tools/paradee/v3/models/v2g_v3-07de65a4.pdn) | 1.9 MB | Heart v2g+: highest quality on pdn v3 (1.29 MB brotli, ~547× realtime) |  |
| [us.plx2](https://mesmer.tools/paradee/v3/frontend/us.plx2) | 488 kB | Compact lossless US-English lexicon + built-in OOV phonemizer (250 kB brotli, no eSpeak needed) |  |
| [paradee-web-v2.zip](https://cdn.mesmer.tools/paradee/paradee-web-v2.zip) | 10 MB | The v2 browser bundle: pdn v2 engine, v2f, v2f lite and v2g weights, misaki-lite, worker, player, example.html |  |
| [paradee_v2f_lite.onnx](https://mesmer.tools/paradee/onnx/paradee_v2f_lite.onnx) | 2.6 MB | v2f lite, the v2 default: v2f with a smaller text model |  |
| [paradee_v2f_lite_noint8.onnx](https://mesmer.tools/paradee/onnx/paradee_v2f_lite_noint8.onnx) | 2.6 MB | v2f lite with fp32 compute |  |
| [paradee_v2f.onnx](https://mesmer.tools/paradee/onnx/paradee_v2f.onnx) | 3.4 MB | v2f: best scores; 4-bit weights, int8 compute |  |
| [paradee_v2f_noint8.onnx](https://mesmer.tools/paradee/onnx/paradee_v2f_noint8.onnx) | 3.4 MB | v2f with fp32 compute, for WebGPU |  |
| [paradee_v2g.onnx](https://mesmer.tools/paradee/onnx/paradee_v2g.onnx) | 2.3 MB | v2g: smallest and fastest, streamable |  |
| [paradee_v2g_noint8.onnx](https://mesmer.tools/paradee/onnx/paradee_v2g_noint8.onnx) | 2.3 MB | v2g with fp32 compute, for WebGPU |  |
| [config.json](https://mesmer.tools/paradee/onnx/config.json) | 3 kB | Phoneme vocabulary and model facts |  |
| [tokenizer.json](https://mesmer.tools/paradee/onnx/tokenizer.json) | 3 kB | The same vocabulary for transformers.js / kokoro-js |  |
| [hello.html](https://mesmer.tools/paradee/hello.html) | 2 kB | The v2 engine in one page that loads everything from mesmer.tools |  |
| [say.mjs](https://mesmer.tools/paradee/say.mjs) | 1 kB | Node command line (needs the unzipped bundle) |  |
| [say.py](https://mesmer.tools/paradee/say.py) | 1 kB | Python with onnxruntime and misaki |  |

Checksums for everything: [v5 bundle](https://mesmer.tools/paradee/v5/SHA256SUMS), [v3 bundle](https://mesmer.tools/paradee/v3/SHA256SUMS), [v2 bundle](https://mesmer.tools/paradee/v2/SHA256SUMS), [ONNX files](https://mesmer.tools/paradee/onnx/SHA256SUMS).

Licences and credits

The models, the pdn engine and the JavaScript are Apache-2.0. If you use them, keep these credits.

Heart comes from [Paradee-8M v1.1](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1) by Sahil Mahendrakar, distilled from the af_heart voice of [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) by hexgrad. Both are Apache-2.0, and so are hexgrad’s misaki phonemizer and its lexicons.

The other nine voices are my own smaller models, trained on the speech of [Phonon-31m-en](https://huggingface.co/gradium/phonon-31m-en) and [gradium/phonon-voices](https://huggingface.co/gradium/phonon-voices) by Gradium, which build on Kyutai’s Pocket TTS and Mimi. They are Apache-2.0 too: see [their notice](https://mesmer.tools/paradee/voices/LICENSES.md).

Heart v5.9, v4, v3 and v2g+ need nothing else. Heart v2f and the other nine voices fetch eSpeak NG (GPL-3.0-or-later) from jsDelivr for words their lexicon doesn’t know. The race uses onnxruntime-web (MIT) and the Kokoro-82M export by onnx-community.

Every voice is synthetic. Please don’t use them to pass as a real person.
