---
license: apache-2.0
language:
- ar
- ary
pipeline_tag: automatic-speech-recognition
library_name: gguf
base_model: fihriaLab/fihrIA-ASR-1.7B
tags:
- automatic-speech-recognition
- darija
- fihria
- moroccan-arabic
- qwen3-asr
- llama.cpp
- gguf
- mtmd
- code-switching
---

# fihrIA-ASR-1.7B — GGUF

fihrIA-ASR is fihrIA lab's open-weight ASR model family purpose-built for Moroccan Darija.
Based on Qwen3-ASR, trained using a shared 89k-token Darija tokenizer and evaluated under a
unified protocol, the family is built for robust, real-world transcription:

- **Robust code-switching:** seamlessly handles natural code-switching, accurately transcribing
  mixed sentences containing French and English words embedded within spoken Darija.
- **Native Arabic script output:** direct transcription and formatting in Arabic script
  optimized for local linguistic structures.
- **Tiered performance profile:**
  - **0.6B:** optimized for lightweight edge deployment and real-time execution on standard
    laptop CPUs.
  - **1.7B:** engineered as the high-accuracy ceiling and setting up a new SOTA for
    open-weight Darija ASR models.

These GGUF builds are the **CPU path** for the 1.7B. For GPU, use the
[BF16 safetensors repo](https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B).

## Which build do I need?

| Deployment | Build | Notes |
|---|---|---|
| CPU (laptop, edge) | **Q4_K_M + mmproj** (this repo) | ~2.6 GB RAM |
| CPU, maximum quality | BF16 GGUF + mmproj | same layout, larger files |
| NVIDIA GPU | [BF16 safetensors](https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B) | `qwen-asr`, transformers backend |
| NVIDIA GPU, high throughput | BF16 safetensors + vLLM | batching |
| Real-time laptop CPU | [0.6B GGUF](https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF) | smaller and faster; slightly higher SER |

The 1.7B is the accuracy ceiling; the 0.6B is the better choice when CPU throughput matters
more than the last fraction of accuracy.

**Memory:**

| Build | Files on disk | RAM at `-c 8192` |
|---|---|---|
| 1.7B Q4_K_M | 1,000 MB + 642 MB mmproj | ~2.6 GB |
| 1.7B BF16 GGUF | 3,188 MB + 642 MB mmproj | ~4.7 GB |

RAM includes the ~900 MB KV cache at `-c 8192`; lowering `-c` reduces it (see
[Settings that affect accuracy](#settings-that-affect-accuracy)).

## Technical & deployment details

These builds are packaged for [llama.cpp](https://github.com/ggml-org/llama.cpp) via its
multimodal (`mtmd`) stack. Audio processing needs both language modeling and feature
projection, so each size ships as two components: the language model and its corresponding
`mmproj` audio projector.

Repositories are hosted separately by size and format, sharing an identical layout:

- **0.6B (safetensors):** [`fihriaLab/fihrIA-ASR-0.6B`](https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B)
- **1.7B (safetensors):** [`fihriaLab/fihrIA-ASR-1.7B`](https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B)
- **0.6B (GGUF / llama.cpp):** [`fihriaLab/fihrIA-ASR-0.6B-GGUF`](https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF)
- **1.7B (GGUF / llama.cpp):** [`fihriaLab/fihrIA-ASR-1.7B-GGUF`](https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF)

## Results

**State of the art among open-weight Darija ASR models.** Both sizes beat every open-weight system we tested on held-out meaning error: the 1.7B reaches **6.1% SER** (vs 8.4% for Mistral's Voxtral Mini 4B and 11.2% for MoulSot) and achieves the best DarijaCS CER on both test sets, while running 7.1× faster than Voxtral on one GPU. The 0.6B still beats Voxtral at **7.1% SER** in a laptop-sized footprint — 7.5× faster than Voxtral on GPU and 5.98× real time at 4-bit on a laptop CPU.

Q4_K_M builds (this repo):

| | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| Held-out mean SER ↓ | **7.1%** | **6.1%** | 8.4% | 11.2% |
| DarijaCS CER ↓ (Prism / Probe, Q4) | **7.98 / 9.84%** | **6.54 / 9.23%** | 6.68 / 9.69% | 10.27 / 14.93% |
| GPU throughput ↑ | **255×** real time | **243×** real time | 34× | 147× |
| Laptop CPU, Q4 ↑ | **5.98×** | — | — | 3.06× |
| Footprint, BF16 / Q4 | 1,447 / 721 MB | 3,830 / 1,642 MB | — | — |

The safetensors repositories report BF16 CER (0.6B: 7.98 / 9.80%; 1.7B: 6.24 / 8.71%). The
figures above are the Q4 ones, and are the ones to compare against when you deploy Q4.

![Mean semantic error rate against Mistral Voxtral Mini 4B and MoulSot](comparison-ser.png)

![Accuracy against throughput on one GPU](comparison-speed-accuracy.png)

Held-out numbers are the mean of four independent LLM judges over 508 clips. Voxtral's
DarijaCS figures are its own published numbers; everything else is our rerun on the same
clips. Lower is better for SER and CER, higher for throughput.

## Files

Filenames follow the size:

| File | Size | Description |
|---|---|---|
| `fihria-asr-1.7b-Q4_K_M.gguf` | 1,000 MB | 1.7B language model, 4-bit — the configuration used for the published evaluation. |
| `fihria-asr-1.7b-BF16.gguf` | 3,188 MB | 1.7B language model, full precision. |
| `mmproj-fihria-asr-1.7b-BF16.gguf` | 642 MB | 1.7B audio projector. **Always required.** |
| `sample.wav` | 97 KB | 3.11 s, 16 kHz mono DarijaCS Probe clip, for the reference check. |
| `transcribe.py` | 6 KB | Stdlib-only client for `llama-server`. |

Always pair the language model with **its own** `mmproj` file — the 0.6B and 1.7B audio towers
are not interchangeable.

Keep the `mmproj` in BF16. A quantized audio encoder saves little memory and has not been
validated for this model.

## Build llama.cpp

Use **build 9199 (`39cf5d619`, 2026-05-17)** or newer. Older builds load these files without
error and produce fluent-looking output with **silently wrong words**.

```bash
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
git checkout 39cf5d619   # or any newer commit
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build -j --target llama-server llama-mtmd-cli
./build/bin/llama-mtmd-cli --version   # expect: 9199 (39cf5d619) or newer
```

A CPU-only build is fine; the reference results were produced on CPU.

The build fetches web-UI assets for `llama-server`. On an offline or proxied machine that step
can fail with `xxd.cmake: file failed to open ... bundle.css`; it is a missing download, not a
bad commit. `llama-mtmd-cli` builds without the UI and is enough for transcription:

```bash
cmake --build build -j --target llama-mtmd-cli
```

## Quick start

Download the two files you need:

```bash
# hf CLI: pip install -U huggingface_hub
hf download fihriaLab/fihrIA-ASR-1.7B-GGUF \
  fihria-asr-1.7b-Q4_K_M.gguf \
  mmproj-fihria-asr-1.7b-BF16.gguf \
  transcribe.py \
  sample.wav \
  --local-dir ./fihria-asr-1.7b
```

The examples below use the 1.7B filenames; swap `1.7b` for `0.6b` to run the 0.6B.

### One-shot transcription

```bash
llama-mtmd-cli \
  -m fihria-asr-1.7b-Q4_K_M.gguf \
  --mmproj mmproj-fihria-asr-1.7b-BF16.gguf \
  --audio sample.wav \
  -p " " \
  --jinja -c 8192 -n 512 --temp 0
```

Keep `-p " "` as written. An empty `-p ""` is read as "no prompt" and starts interactive chat
mode; a single space keeps one-shot mode without adding instruction text to the audio-only
user turn.

Expected output:

```
language Darija<asr_text>التلفون ديالي طاح وتهرس ليه l'écran
```

### Server

```bash
llama-server \
  -m fihria-asr-1.7b-Q4_K_M.gguf \
  --mmproj mmproj-fihria-asr-1.7b-BF16.gguf \
  --jinja --no-mmproj-offload -ngl 0 -c 8192 \
  --host 127.0.0.1 --port 8080
```

Send audio as base64 through the OpenAI-compatible endpoint. A ready-made client is included as
`transcribe.py`:

```bash
python3 transcribe.py --audio sample.wav
python3 transcribe.py --input-jsonl clips.jsonl --output results.jsonl
```

Or with `curl`:

```bash
AUDIO_B64=$(base64 -w0 sample.wav)
curl -s http://127.0.0.1:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d "{
    \"messages\": [
      {\"role\": \"system\", \"content\": \"\"},
      {\"role\": \"user\", \"content\": [
        {\"type\": \"input_audio\", \"input_audio\": {\"data\": \"$AUDIO_B64\", \"format\": \"wav\"}}
      ]}
    ],
    \"temperature\": 0, \"max_tokens\": 512
  }"
```

## Prompting

Like all Qwen3-ASR models, send an empty `system` message and an **audio-only `user` turn**
(no instruction text):

```
<|im_start|>system\n<|im_end|>\n
<|im_start|>user\n<|audio_start|>[audio]<|audio_end|><|im_end|>\n
<|im_start|>assistant\n
```

Use `temperature = 0` for reproducible output.

## Output format

The response is the detected language followed by the transcript. `language <Name>` runs
straight into the text — there is no separator:

<div dir="rtl" lang="ar">‏language Darijaالتلفون ديالي طاح وتهرس ليه l'écran</div>

That is what build 9199 returns from the `llama-server` chat endpoint. `llama-mtmd-cli` on the
same build inserts an `<asr_text>` marker between the language and the text:

<div dir="rtl" lang="ar">‏language Darija<asr_text>التلفون ديالي طاح وتهرس ليه l'écran</div>

Parse both forms and do not rely on the marker:

```python
import re

ASR_RE = re.compile(r"language\s+([A-Za-z]+)\s*(?:<asr_text>)?\s*(.*)", re.DOTALL)

def parse(raw: str) -> tuple[str | None, str]:
    m = ASR_RE.search(raw.strip())
    return (m.group(1), m.group(2).strip()) if m else (None, raw.strip())
```

The language name is ASCII and runs directly into Arabic text, so match on `[A-Za-z]+` rather
than `\S+` — otherwise the first Arabic word is swallowed into the language field.

## Settings that affect accuracy

These defaults are what the reference results were produced with. Changing them to save memory
degrades transcription quality, usually without any error message.

| Setting | Use | Notes |
|---|---|---|
| `--cache-type-k` / `-v` | `f16` | `q8_0` measurably degrades word accuracy. |
| `-c` | `8192` | |
| `-b` / `-ub` | `2048` / `512` | llama.cpp defaults; smaller values change results. |
| `--temp` | `0` | |
| `-n` / `max_tokens` | `512` | |
| `--jinja` | enabled | Needed for the chat template. |

Audio is resampled internally to 16 kHz mono, so any sample rate works; resampling beforehand
changes nothing.

If you are memory constrained, lower `-c` first. It has the largest footprint (the KV cache at
`-c 8192` is ~900 MB) and the least effect on quality for short clips.

## Reference output

`sample.wav` ships with this repo: 3.11 s, 16 kHz mono WAV, DarijaCS Probe, code-switched
Darija–French.

Ground truth:

<div dir="rtl" lang="ar">‏الtéléphone ديالي طاح وتهرس l'écran.</div>

Expected transcript (`Q4_K_M`, build 9199), after stripping the `language Darija` prefix and the
`<asr_text>` marker:

<div dir="rtl" lang="ar">‏التلفون ديالي طاح وتهرس ليه l'écran</div>

The model writes the French word in Arabic script (`الtéléphone` → `التلفون`) and adds `ليه`
before `l'écran`. Q4_K_M is the configuration used for the published evaluation.

```bash
# end-to-end check
llama-mtmd-cli -m fihria-asr-1.7b-Q4_K_M.gguf \
  --mmproj mmproj-fihria-asr-1.7b-BF16.gguf \
  --audio sample.wav -p " " --jinja -c 8192 -n 512 --temp 0 \
  | grep '^language '
```

## Checksums (MD5)

1.7B:

```
74c956fb1c00ade7809b074362cf3ef3  fihria-asr-1.7b-Q4_K_M.gguf
e2c500f066e0675a1d4d3337dae41f47  fihria-asr-1.7b-BF16.gguf
342be56a42fa82d77be3755382c0385d  mmproj-fihria-asr-1.7b-BF16.gguf
```

0.6B:

```
e018e4ca8b5f524c55f5409d9fe2a409  fihria-asr-0.6b-Q4_K_M.gguf
ff0e08f1bc87d7fbc5bd7cf63f08dea4  fihria-asr-0.6b-BF16.gguf
541e2927c1bbb7395adb17ce2a48e753  mmproj-fihria-asr-0.6b-BF16.gguf
```

## Citation

```bibtex
@misc{fihria2026asr,
  title  = {fihrIA-ASR: Open-Weight Speech Recognition and Semantic Evaluation for Moroccan Darija},
  author = {{fihrIA}},
  year   = {2026},
  url    = {https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF}
}
```

## Known limitations

- Long audio is chunked in 30 s windows by the encoder; very long files are slower and may drift.
- Fine-tuned for Darija. Other languages fall back to base Qwen3-ASR behavior and are untested here.
- Q4_K_M is the validated path: it is the configuration behind the published numbers.
- Vocal music is transcribed as lyrics, and very noisy or instrumental clips can occasionally
  produce short text. For noisy production pipelines, gating with a lightweight VAD (e.g.,
  Silero VAD) is recommended.
- Heavier than the 0.6B GGUF: slower on CPU and ~2.6 GB of RAM instead of ~1.6 GB. Choose the
  0.6B when latency matters more than the last fraction of accuracy.

## Contact

fihrIA is a Moroccan AI research lab working on Darija speech and language. Questions about
the model, the data, or a collaboration: **contact@fihria.ma**.
