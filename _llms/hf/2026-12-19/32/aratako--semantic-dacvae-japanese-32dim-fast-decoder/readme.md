---
license: mit
language:
- ja
base_model:
- Aratako/Semantic-DACVAE-Japanese-32dim
pipeline_tag: audio-to-audio
tags:
- VAE
- Speech
- Voice
---

# Semantic-DACVAE-Japanese-32dim-Fast-Decoder

**Semantic-DACVAE-Japanese-32dim-Fast-Decoder** is a fast-decoder version of [Semantic-DACVAE-Japanese-32dim](https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim). The decoder is replaced by a much smaller one that writes 24 kHz audio; the encoder is frozen and bit-identical to the base model, so **the latent space is unchanged**.

This makes it a drop-in replacement decoder: latents encoded with Semantic-DACVAE-Japanese-32dim, and TTS models trained on those latents, can be decoded with this model as they are, with no retraining.

## 🌟 Overview

* **Base Model:** [Semantic-DACVAE-Japanese-32dim](https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim) (originally [facebook/dacvae-watermarked](https://huggingface.co/facebook/dacvae-watermarked)).
* **Enhancements:**
  * A new decoder with 9.2M parameters (original decoder: 65.3M), following the decoder architecture of [Liquid Codec](https://huggingface.co/LiquidAI/Liquid-Codec) in a non-causal form.
  * Decoding is several times faster on a GPU and far faster on a CPU, with a fraction of the memory.
  * The output is 24 kHz audio instead of 48 kHz. The encoder and the 32-dim latent space are identical to the base model.
* **Training Data:** Trained explicitly on Japanese speech datasets.
* **License:** MIT

## 📊 Evaluation

We evaluated the decoder against the decoder of the base model and against the four decoders of [dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder](https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) (`w768` and `w384`, each at 48 kHz and 24 kHz). Since all of them share the encoder, they decode exactly the same latents.

### 1. JVS Corpus (nonpara30)
Tested on the `nonpara30` subset of the [JVS corpus](https://sites.google.com/site/shinnosuketakamichi/research-topics/jvs_corpus) (100 speakers × 30 utterances = 3,000 utterances, not included in training). Each utterance was converted to mono, resampled to 48 kHz, normalized to −16 LUFS and reconstructed.

<table>
<thead>
<tr><th align="left">Metric</th><th align="center">Original Audio</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">–</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">PESQ-WB ↑</td><td align="center">–</td><td align="center">3.454</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">3.280</td><td align="center">3.398</td><td align="center"><b>3.406</b></td><td align="center">3.249</td><td align="center">3.278</td></tr>
<tr><td align="left">PESQ-NB ↑</td><td align="center">–</td><td align="center">3.774</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">3.679</td><td align="center">3.719</td><td align="center"><b>3.726</b></td><td align="center">3.580</td><td align="center">3.603</td></tr>
<tr><td align="left">STOI ↑</td><td align="center">–</td><td align="center">0.9665</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">0.9604</td><td align="center">0.9641</td><td align="center"><b>0.9645</b></td><td align="center">0.9580</td><td align="center">0.9589</td></tr>
<tr><td align="left">ESTOI ↑</td><td align="center">–</td><td align="center">0.9397</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">0.9308</td><td align="center">0.9358</td><td align="center"><b>0.9365</b></td><td align="center">0.9259</td><td align="center">0.9273</td></tr>
<tr><td align="left">UTMOS ↑</td><td align="center">3.659</td><td align="center">3.645</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">3.512</td><td align="center">3.593</td><td align="center"><b>3.598</b></td><td align="center">3.445</td><td align="center">3.470</td></tr>
<tr><td align="left">UTMOSv2 ↑</td><td align="center">3.619</td><td align="center">3.260</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>3.224</b></td><td align="center">3.070</td><td align="center">3.074</td><td align="center">2.737</td><td align="center">2.840</td></tr>
<tr><td align="left">DNSMOS P.808 ↑</td><td align="center">3.805</td><td align="center">3.790</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>3.790</b></td><td align="center">3.768</td><td align="center">3.765</td><td align="center">3.722</td><td align="center">3.710</td></tr>
<tr><td align="left">DNSMOS OVRL ↑</td><td align="center">3.279</td><td align="center">3.318</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">3.306</td><td align="center">3.307</td><td align="center"><b>3.309</b></td><td align="center">3.276</td><td align="center">3.280</td></tr>
<tr><td align="left">dCER ↓</td><td align="center">–</td><td align="center">0.37%</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>0.37%</b></td><td align="center">0.41%</td><td align="center">0.38%</td><td align="center">0.45%</td><td align="center">0.41%</td></tr>
</tbody>
</table>

### 2. Private Test Dataset
Tested on 5,599 private speech samples (mostly Japanese, not included in training).

<table>
<thead>
<tr><th align="left">Metric</th><th align="center">Original Audio</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">–</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">PESQ-WB ↑</td><td align="center">–</td><td align="center">3.002</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>2.883</b></td><td align="center">2.799</td><td align="center">2.817</td><td align="center">2.550</td><td align="center">2.607</td></tr>
<tr><td align="left">PESQ-NB ↑</td><td align="center">–</td><td align="center">3.511</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>3.411</b></td><td align="center">3.311</td><td align="center">3.330</td><td align="center">3.062</td><td align="center">3.122</td></tr>
<tr><td align="left">STOI ↑</td><td align="center">–</td><td align="center">0.8984</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>0.8901</b></td><td align="center">0.8867</td><td align="center">0.8883</td><td align="center">0.8724</td><td align="center">0.8760</td></tr>
<tr><td align="left">ESTOI ↑</td><td align="center">–</td><td align="center">0.8372</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>0.8268</b></td><td align="center">0.8242</td><td align="center">0.8260</td><td align="center">0.8059</td><td align="center">0.8096</td></tr>
<tr><td align="left">UTMOS ↑</td><td align="center">1.981</td><td align="center">2.081</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">2.010</td><td align="center">2.040</td><td align="center"><b>2.047</b></td><td align="center">1.961</td><td align="center">1.984</td></tr>
<tr><td align="left">UTMOSv2 ↑</td><td align="center">2.338</td><td align="center">2.325</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>2.367</b></td><td align="center">2.147</td><td align="center">2.187</td><td align="center">1.887</td><td align="center">1.982</td></tr>
<tr><td align="left">DNSMOS P.808 ↑</td><td align="center">3.428</td><td align="center">3.432</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>3.441</b></td><td align="center">3.390</td><td align="center">3.393</td><td align="center">3.339</td><td align="center">3.345</td></tr>
<tr><td align="left">DNSMOS OVRL ↑</td><td align="center">2.748</td><td align="center">2.878</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">2.837</td><td align="center">2.854</td><td align="center"><b>2.862</b></td><td align="center">2.801</td><td align="center">2.815</td></tr>
<tr><td align="left">dCER ↓</td><td align="center">–</td><td align="center">2.76%</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>2.95%</b></td><td align="center">3.09%</td><td align="center">3.14%</td><td align="center">3.49%</td><td align="center">3.37%</td></tr>
</tbody>
</table>

### 3. Latents Generated by Irodori-TTS
Tested on 320 utterances generated by [Irodori-TTS-v5-Small](https://huggingface.co/Aratako/Irodori-TTS-v5-Small). There is no original audio for a generated utterance, so the metrics that compare against it are not given.

<table>
<thead>
<tr><th align="left">Metric</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">UTMOS ↑</td><td align="center">2.623</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">2.518</td><td align="center">2.599</td><td align="center"><b>2.611</b></td><td align="center">2.520</td><td align="center">2.536</td></tr>
<tr><td align="left">UTMOSv2 ↑</td><td align="center">2.623</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>2.627</b></td><td align="center">2.498</td><td align="center">2.514</td><td align="center">2.241</td><td align="center">2.341</td></tr>
<tr><td align="left">DNSMOS P.808 ↑</td><td align="center">3.596</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>3.597</b></td><td align="center">3.584</td><td align="center">3.587</td><td align="center">3.544</td><td align="center">3.533</td></tr>
<tr><td align="left">DNSMOS OVRL ↑</td><td align="center">2.970</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">2.953</td><td align="center">2.970</td><td align="center"><b>2.971</b></td><td align="center">2.929</td><td align="center">2.937</td></tr>
<tr><td align="left">CER ↓</td><td align="center">5.79%</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">5.84%</td><td align="center"><b>5.70%</b></td><td align="center">5.73%</td><td align="center">5.85%</td><td align="center">5.89%</td></tr>
<tr><td align="left">dCER ↓</td><td align="center">–</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">0.38%</td><td align="center">0.23%</td><td align="center"><b>0.21%</b></td><td align="center">0.51%</td><td align="center">0.45%</td></tr>
</tbody>
</table>

* **Bold** marks the best value among the five small decoders (to the right of the line).
* All metrics are computed at 16 kHz or below, so they do not reflect frequencies above 8 kHz.
* **dCER** is the character error rate between the transcript of the reconstructed audio and the transcript of the original audio, both from [third-intelligence/Haas-ja-v1.5](https://huggingface.co/third-intelligence/Haas-ja-v1.5). In table 3, where there is no original audio, dCER is against the transcript of the original decoder's output, and **CER** is against the input text without tags. Text normalization and scoring use [jacer](https://github.com/third-intelligence/jacer).
* The distilled decoders were trained on latents generated by Irodori-TTS with the output of the original decoder as the target, not on the reconstruction of real speech.

## ⚡ Speed

Time to decode one latent sequence of the given audio length (batch size 1, float32, one pass), measured on an NVIDIA H200 and an Intel Xeon Platinum 8568Y+ with PyTorch 2.8. The values are medians of repeated runs after warm-up; loading, encoding and device transfers are not included. **Bold** marks the best value among the five small decoders (to the right of the line).

### GPU: decode time (ms)

<table>
<thead>
<tr><th align="left">Audio length</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">5 s</td><td align="center">8.3</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">3.7</td><td align="center">5.8</td><td align="center">3.6</td><td align="center">3.4</td><td align="center"><b>2.4</b></td></tr>
<tr><td align="left">15 s</td><td align="center">22.0</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>3.6</b></td><td align="center">14.9</td><td align="center">9.2</td><td align="center">7.9</td><td align="center">4.9</td></tr>
<tr><td align="left">30 s</td><td align="center">44.3</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>4.8</b></td><td align="center">28.5</td><td align="center">17.1</td><td align="center">14.5</td><td align="center">8.7</td></tr>
<tr><td align="left">60 s</td><td align="center">98.9</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>9.9</b></td><td align="center">55.6</td><td align="center">32.3</td><td align="center">27.5</td><td align="center">16.1</td></tr>
</tbody>
</table>

### GPU: peak VRAM (MiB)

Peak allocated GPU memory while decoding, including the weights of the decoder. The encoder is not included.

<table>
<thead>
<tr><th align="left">Audio length</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">5 s</td><td align="center">1,086</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>80</b></td><td align="center">339</td><td align="center">206</td><td align="center">156</td><td align="center">90</td></tr>
<tr><td align="left">15 s</td><td align="center">2,143</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>105</b></td><td align="center">867</td><td align="center">470</td><td align="center">420</td><td align="center">222</td></tr>
<tr><td align="left">30 s</td><td align="center">3,333</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>149</b></td><td align="center">1,659</td><td align="center">866</td><td align="center">816</td><td align="center">420</td></tr>
<tr><td align="left">60 s</td><td align="center">6,102</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>384</b></td><td align="center">3,241</td><td align="center">1,658</td><td align="center">1,608</td><td align="center">816</td></tr>
</tbody>
</table>

### CPU, 1 thread: decode time (ms)

<table>
<thead>
<tr><th align="left">Audio length</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">5 s</td><td align="center">8,307</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>61.8</b></td><td align="center">3,046</td><td align="center">1,124</td><td align="center">825</td><td align="center">335</td></tr>
<tr><td align="left">15 s</td><td align="center">25,874</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>207</b></td><td align="center">10,384</td><td align="center">5,811</td><td align="center">4,410</td><td align="center">1,968</td></tr>
<tr><td align="left">30 s</td><td align="center">51,172</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>567</b></td><td align="center">21,094</td><td align="center">12,077</td><td align="center">9,395</td><td align="center">5,055</td></tr>
<tr><td align="left">60 s</td><td align="center">102,734</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>1,918</b></td><td align="center">41,547</td><td align="center">24,385</td><td align="center">19,420</td><td align="center">10,470</td></tr>
</tbody>
</table>

### CPU, 8 threads: decode time (ms)

<table>
<thead>
<tr><th align="left">Audio length</th><th align="center">Original decoder</th><th align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">Fast decoder<br>(this model)</th><th align="center">w768-48k</th><th align="center">w768-24k</th><th align="center">w384-48k</th><th align="center">w384-24k</th></tr>
</thead>
<tbody>
<tr><td align="left">Decoder parameters</td><td align="center">65.3M</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);">9.2M</td><td align="center">19.1M</td><td align="center">19.0M</td><td align="center">6.2M</td><td align="center">6.1M</td></tr>
<tr><td align="left">5 s</td><td align="center">1,777</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>15.8</b></td><td align="center">851</td><td align="center">223</td><td align="center">171</td><td align="center">57.4</td></tr>
<tr><td align="left">15 s</td><td align="center">5,876</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>40.1</b></td><td align="center">2,571</td><td align="center">1,521</td><td align="center">1,172</td><td align="center">630</td></tr>
<tr><td align="left">30 s</td><td align="center">11,865</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>105</b></td><td align="center">5,352</td><td align="center">2,981</td><td align="center">2,523</td><td align="center">1,443</td></tr>
<tr><td align="left">60 s</td><td align="center">25,812</td><td align="center" style="border-left: 1px solid rgba(127, 127, 127, 0.5);"><b>380</b></td><td align="center">10,656</td><td align="center">6,006</td><td align="center">5,289</td><td align="center">2,937</td></tr>
</tbody>
</table>

## 🚀 Quick Start

### Installation

The decoder is implemented in [Irodori-TTS](https://github.com/Aratako/Irodori-TTS). Install it as described in its README.

### Inference

Below is a basic example of inference.

```python
import torch
from irodori_tts.audio_io import save_wav
from irodori_tts.codec import DACVAECodec

# 1. Load the model (the encoder of the base model and the fast decoder)
codec = DACVAECodec.load("Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder", device="cuda")

# 2. Encode (the audio is converted to mono, resampled to 48 kHz and normalized to -16 LUFS)
latent = codec.encode_file("input.wav")  # (1, frames, 32)

# 3. Decode
with torch.inference_mode():
    audio = codec.decode_latent(latent)  # (1, 1, samples), 24 kHz

# 4. Save reconstructed audio
save_wav("recon.wav", audio[0].cpu(), codec.decode_sample_rate)
```

### With Irodori-TTS

Pass this repository as the codec. The generated audio is then 24 kHz.

```bash
uv run --no-sync python infer.py \
  --hf-checkpoint Aratako/Irodori-TTS-v5-Small \
  --codec-repo Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder \
  --text "[calm, matter-of-fact]明日の会議は、十時からに変更になりました。" \
  --output-wav outputs/sample.wav
```

## ⚠️ Limitations

* The output is 24 kHz and has no content above 12 kHz.
* `weights.pth` is not in the DACVAE format and cannot be loaded with `DACVAE.load` of the `dacvae` package.
* The decoder has no limiter at its output. Where the encoded audio peaks near full scale, a few samples can exceed ±1.0 and are clipped when the audio is saved as 16-bit.

## 📜 Acknowledgements

* **Base Model:** Weights derived from [facebook/dacvae-watermarked](https://huggingface.co/facebook/dacvae-watermarked).
* **Decoder Architecture:** Based on the decoder of [Liquid Codec](https://huggingface.co/LiquidAI/Liquid-Codec). No weights of Liquid Codec are used.
* **Training Code:** Leveraged the codebase from [Descript Audio Codec (DAC)](https://github.com/descriptinc/descript-audio-codec).
* **Methodology:** Semantic distillation approach heavily inspired by the [Semantic-VAE paper](https://arxiv.org/abs/2509.22167) (inherited through the frozen encoder).
* **Evaluation Data:** [JVS corpus](https://sites.google.com/site/shinnosuketakamichi/research-topics/jvs_corpus).

## 🖊️ Citation

If you use this model, please cite the Irodori-TTS v5 technical report:

```bibtex
@misc{irodorittsv5,
  title         = {{Irodori-TTS} v5 Technical Report},
  author        = {Chihiro Arata},
  year          = {2026},
  eprint        = {2612.20156},
  archivePrefix = {arXiv},
  primaryClass  = {cs.SD},
  url           = {https://arxiv.org/abs/2612.20156}
}
```
