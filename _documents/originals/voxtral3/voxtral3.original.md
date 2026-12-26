[Original](https://mistral.ai/news/voxtral-3/)

# Voxtral 3

October 22, 2026

*Archive note: the page opens with an audio demo of a call. The caller, Béatrice: “Hi, my doctor gave me a referral letter in French. Can you book it for me?” … “4402... sorry, 4420 1187.” … “Yes, please.”*

*Summary on the page: Voxtral 3 introduces a cutting-edge voice agent SDK and state-of-the-art speech models designed for real-time, multi-step conversations across 50+ languages. It combines accurate transcription, natural speech synthesis with emotional adaptability, and deep tool integration for seamless workflow automation. Available via Mistral’s EU-hosted API or self-deployment, it ensures data sovereignty while delivering low-latency, human-like interactions for contact centers, virtual assistants, and hands-free copilots.*

Speech transcription and voice generation have come a long way, but building end-to-end voice agents that can listen, reason, interact, and handle complex workflows remains difficult.

A reliable voice agent needs to do four things very well (and simultaneously):

1. **Listen accurately** across languages, accents, speakers, and interruptions,
2. **Reason** **deeply** about what users mean in specific contexts,
3. **Speak naturally** with emotion and expression, and
4. **Take action** over multiple steps through connected systems.

Getting all four to work together reliably in real time remains a challenge.

To address this, we introduce Voxtral 3: a new family of state-of-the-art [speech-to-text](https://docs.mistral.ai/studio/audio/speech-to-text/overview) and [text-to-speech](https://docs.mistral.ai/studio/audio/text-to-speech/overview) models, alongside a voice agent SDK that brings listening, thinking, tool calling, and speaking into a single real-time streaming pipeline.

Voxtral 3 is built to create natural conversational experiences, from contact-center agents and service desks to virtual assistants and hands-free copilots. With support for dozens of languages, expressive speech, complex reasoning, and deep integration with your own tools and data, agents built with Voxtral can interpret nuanced intent, reason through sophisticated requests, and execute multi-step actions across connected systems.

As with other Mistral models, the Voxtral 3 family is designed for sovereign deployment. Available today through Mistral's EU-hosted API or for self-deployment on your own infrastructure, it gives organizations control over where audio is processed, how data is handled, and whether conversations are retained.

## Highlights

1. **Accurate transcription across 50+ languages**. The speech-to-text model, *Voxtral Small Transcribe 3*, is state-of-the-art in multilingual transcription, identifying who said what (diarization), using keyphrases to improve its accuracy (context-biasing). It detects when someone has finished speaking so agents can respond without delay (end-of-turn detection).
2. **Natural speech that adapts to the conversation**. The text-to-speech model, *Voxtral Mini TTS 3*, introduces new voices that adjust their emotion, pace, and emphasis based on conversational context, with support for 35+ languages and 50+ dialects.
3. **Human-like intelligence at your (spoken) command**. The new voice agent SDK combines listening, reasoning, tool calling, and speaking into a real-time experience. Agents can retrieve information, interact with business systems, and complete tasks during live conversations over phone or web.
4. **Pro Voice for distinctly accurate voice adaptation**. For professional use cases where basic voice cloning does not suffice, Voxtral’s *Pro Voice* adaptation is able to reproduce a speaker’s distinctive character, emotional range, and speaking style across languages, using just 30 minutes of audio.
5. **Your voice AI, on your infrastructure**. Use Mistral's EU-hosted API or deploy Voxtral 3 on your own infrastructure. Keep sensitive conversations within your environment and control whether any audio is retained.

[Try Voxtral now](https://console.mistral.ai/api-keys) | [Learn more](https://docs.mistral.ai/studio/audio/overview)

## It hears 50+ languages, with state-of-the-art accuracy.

[Voxtral Transcribe 3](http://docs.mistral.ai/models/voxtral-small-transcribe-3-0) represents a significant milestone across transcription, diarization (who spoke when) and context biasing capabilities. The supported list of languages is expanded to 50, including 24 official EU languages and many low-resource Asian and Indic languages.

The Small version achieves state-of-the-art results across diarization and multilingual transcription, including in English, French and Spanish. It outperforms Whisper, Scribe v2 and Gemini 3.5 Transcribe. The [Mini variant](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) is 4B parameters, enabling fast and accurate transcriptions at a price of \$0.0035/min.

Both models support context biasing, where key terms and free-form text can be given to bias the transcription and improve recall on technical terms. This enables them to be used in production settings with domain-specific vocabulary without the need for fine-tuning.
### FLEURS 45 Forced vs Inferred

Word Error Rate — lower is better

![FLEURS 45 Forced vs Inferred](../../../_media/voxtral3/voxtral3-02.webp)

*Archive note: values taken from the data embedded in the page.*

| Model | Forced | Inferred |
| --- | --- | --- |
| Voxtral Small Transcribe 3 | 4.0% | 4.1% |
| Microsoft AI Transcribe 2 | 4.0% | 4.1% |
| Voxtral Mini Transcribe 3 | 4.5% | 4.6% |
| Gemini 3.5 Transcribe | 4.5% | 6.1% |
| Scribe v2 | 4.9% | 4.9% |
| GPT Transcribe | 5.6% | 6.3% |
| Whisper large-v3 | 14.9% | 16.0% |

Macro-average WER over the intersection of 45 languages in the FLEURS benchmark supported by all seven models. WER is used for all languages except Japanese, Korean, Thai, and Chinese, which use CER. Lower is better. Forced = language specified; Inferred = language auto-detected. Languages: AR, BN, BG, CA, ZH, CS, DA, NL, EN, ET, FI, FR, DE, EL, GU, HI, HU, IS, ID, IT, JA, KN, KO, LV, LT, MK, MS, ML, MR, NO, FA, PL, PT, RO, RU, SK, SL, ES, SV, FIL, TE, TH, TR, UK, VI

### Diarization

Concatenated Minimum Permutation WER — lower is better

![Diarization](../../../_media/voxtral3/voxtral3-03.webp)

*Archive note: values taken from the data embedded in the page.*

| Model | Concatenated Minimum Permutation WER |
| --- | --- |
| Voxtral Small Transcribe 3 | 18.4% |
| Voxtral Mini Transcribe 3 | 18.6% |
| Pyannote Orchestrator (Precision 3) | 19.0% |
| Microsoft AI Transcribe 2 | 20.3% |
| Scribe v2 | 23.0% |
| Voxtral Mini Transcribe 2 | 30.9% |
| Gemini 3.5 Transcribe | 38.4% |

Macro-average concatenated minimum permutation WER (cpWER) over public diarization benchmarks: AMI-IHM, AMI-SDM, Switchboard, Switchboard CallHome, AISHELL-4. For maximum compatibility of API baselines, we use 30 minute versions of AMI and AISHELL. Lower is better. Diarization benchmark, Concatenated Minimum Permutation Word Error Rate (cpWER).

### Keyphrase Recall

With and without contextual prompting — higher is better

![Keyphrase Recall](../../../_media/voxtral3/voxtral3-04.webp)

*Archive note: values taken from the data embedded in the page.*

| Model | Without Context | With Context |
| --- | --- | --- |
| Voxtral Small Transcribe 3 | 81.4% | 94.6% |
| Scribe v2 | 84.0% | 94.3% |
| Gemini 3.5 Transcribe | 80.9% | 87.3% |

Voxtral Small Transcribe 3 is highlighted in brand colours. Keyphrase recall on the Earnings 22 benchmarks. The context bias contains keyterms and a randomly sampled number of distractors, ranging from 0 to 100. Bars are superposed absolute values — the outer bar is recall with context, the inner bar is recall without context; the visible band is the uplift from contextual prompting. Higher is better. Keyphrase recall benchmark. Context = domain-specific vocabulary and speaker names supplied to the model.

### Artificial Analysis Benchmark

Word Error Rate — lower is better

![Artificial Analysis Benchmark](../../../_media/voxtral3/voxtral3-05.webp)

*Archive note: values taken from the data embedded in the page.*

| Model | AA WER |
| --- | --- |
| Fun-Realtime-ASR-preview | 1.7% |
| Microsoft AI Transcribe 2 | 2.0% |
| Voxtral Small Transcribe 3 | 2.1% |
| Scribe v2 | 2.2% |
| Voxtral Mini Transcribe 3 | 2.2% |
| Grok Voice Transcribe 2.0 | 2.3% |
| Microsoft AI Transcribe 1.5 | 2.4% |
| StepAudio 3 ASR | 2.5% |
| Gemini 3.5 Transcribe | 2.6% |
| Voxtral Small | 2.8% |
| Gemini 3.1 Pro Preview (High) | 2.8% |
| Universal-3.5 Pro | 3.0% |
| Solaria-3, Gladia | 3.2% |
| GPT Transcribe | 3.3% |
| Smallest AI Pulse | 3.3% |
| Resonant-1 | 3.4% |
| Smallest AI Pulse Pro | 3.4% |
| Inkling, Thinking Machines | 3.5% |
| Qwen3.5 Omni Plus Realtime | 3.5% |
| Gemini 3.1 Pro Preview (Low) | 3.6% |
| Voxtral Mini Transcribe 2 | 3.6% |
| Soniox v5 Async | 3.8% |
| Inworld STT 1 | 3.9% |
| GPT-4o Transcribe | 4.0% |
| Enhanced | 4.0% |
| Whisper large-v3 | 4.1% |
| Qwen3 ASR Flash | 4.1% |
| Amazon Transcribe | 4.1% |
| Modulate STT Batch English VFast | 4.2% |
| Canary Qwen 2.5B | 4.3% |
| Chirp 3 | 4.3% |
| GPT-4o Mini Transcribe | 4.5% |
| cohere-transcribe-03-2026 | 4.6% |
| Nova 2 Pro, Amazon | 4.9% |
| Melia | 4.9% |
| Nova-3, Deepgram | 5.2% |
| Rev AI | 5.9% |

Artificial Analysis WER Index, a weighted average over VoxPopuli, Earnings-22 and AgentTalk. Lower is better.

[Voxtral Realtime Transcribe 3](http://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-0) is a realtime transcription model built for agentic use-cases. It achieves high-quality transcriptions at sub-500ms latency in over 35 languages, including with diarization and context biasing.

### FLEURS 35

Realtime transcription Word Error Rate — lower is better

![FLEURS 35](../../../_media/voxtral3/voxtral3-06.webp)

*Archive note: values taken from the data embedded in the page.*

| Model | Word Error Rate |
| --- | --- |
| Voxtral Mini Transcribe 3* | 4.0% |
| Gemini 3.5 Realtime Transcribe | 4.2% |
| Voxtral Mini Realtime 3 · 2400 ms | 5.7% |
| Microsoft AI Transcribe 2 Streaming | 5.8% |
| Voxtral Mini Realtime 3 · 960 ms | 6.0% |
| Voxtral Mini Realtime 3 · 480 ms | 6.4% |
| Voxtral Mini Realtime 3 · 240 ms | 7.4% |
| GPT Live Transcribe | 8.4% |
| Scribe v2 Realtime | 8.7% |

Macro-average WER over 35 languages from the FLEURS benchmark. WER is used for all languages except Japanese, Korean, and Chinese, which use CER. Lower is better. *Voxtral Mini Transcribe 3 is an offline baseline. The remaining models are realtime. Languages: AR, BN, BG, CA, CS, NL, EN, ET, FI, FR, DE, EL, GU, HI, ID, IT, JA, KN, KO, LV, MK, MS, ML, MR, NO, FA, PL, PT, RO, RU, SK, ES, FIL, TE, TR

End-of-turn prediction is natively supported, incorporating both acoustic and semantic information to accurately predict when a user is finished speaking. This allows for low-latency voice agent applications, while minimizing false cut-off rates when the user is prematurely interrupted.

## It answers with the right emotion, in your or your customer’s brand's own voice and local dialect.

[Voxtral Mini TTS 3.0](http://docs.mistral.ai/models/voxtral-mini-tts-3-0), available in batch and realtime, achieves state-of-the-art expressiveness and instruction following for 35+ languages and 50+ dialects. At \$13 per 1M characters, Voxtral TTS costs less to run than comparable models from OpenAI TTS-1, Deepgram, ElevenLabs Flash and Gemini Flash.

The speech model implicitly interprets the semantic meaning of context better, producing natural speech across a diverse range of emotions and languages. New and improved features include voice cloning from 30+ minutes of sampled audio, custom prompt instruction following (IF), contextual TTS, and a vocabulary library, all of which serve the goal of speech reliability in deployment. Variables for Explicit IF include `emotion`, `pacing`, and `emphasis`.

*Archive note: audio samples; the page gives the prompt and a transcript of each clip.*

| Prompt | Clip 1 | Transcript of clip 1 | Clip 2 | Transcript of clip 2 |
| --- | --- | --- | --- | --- |
| Let's end the debate here: it's GIF. | Default | Let's end the debate here. It's GIF. | Non-standard phoneme hint: dʒ ɪ f | Let's end the debate here. It's GIF. |
| Attends… Ce n’est pas possible. Ce tableau vient de Reims ? Mais alors… C’est celui que ma grand-mère cherchait depuis cinquante ans ! | Default | Attends, ce n'est pas possible? Ce tableau vient de Reims? Mais alors, c'est celui que ma grand-mère cherchait depuis 50 ans? | Non-standard phoneme hint: ʁ e i m s | Attends, ce n'est pas possible? Ce tableau viend de Reims? Mais alors? C'est celui que ma grand-mère cherchait depuis 50 ans. |
| Il nostro nuovo assistente si chiama Quivello. | Default | Il nostro nuovo assistente si chiama Quivello. | Non-standard phoneme hint: tʃ i v ɛ l l o | Il nostro nuovo assistente si chiama Quivello. |
| Hallo! Ich bin Xyra, deine persönliche Assistentin. | Default | Hallo, ich bin Xyra, deine persönliche Assistentin. | Non-standard phoneme hint: z aɪ ɹ ə | Hallo, ich bin Xyra, deine persönliche Assistentin. |

All natural-sounding speech relies on emotion, which determines its prosody, rhythm, pacing, emphasis, and transitions. Voxtral TTS natively interprets a prompt’s text context to determine the emotion and voice style, making the model inherently better at natural speech without requiring additional instructions or voice prompts.
### Voice Code Bench: quality per dollar

Voice Code Bench made by BeSimple AI is focused on enterprise customer support failure states related to numbers and unique names.

![Voice Code Bench: quality per dollar](../../../_media/voxtral3/voxtral3-07.webp)

*Archive note: values taken from the data embedded in the page.*

| System | Price (USD per 1M characters) | Faithful clips |
| --- | --- | --- |
| Eleven v4 | \$80 | 98.3% |
| Eleven v4 Turbo | \$40 | 97.5% |
| Voxtral TTS | \$13 | 79.7% |
| Inworld TTS-2 | \$25 | 77.3% |
| Inworld TTS-2 Flash | \$15 | 75.0% |
| Fish Drama 3 | \$50 | 72.8% |
| Gemini 3.8 Flash TTS | \$15.5583 | 60.3% |
| Qwen-Audio 3.1 Flash | \$1.5808 | 58.7% |
| Qwen-Audio 3.0 Plus | \$20 | 55.8% |
| Cartesia Sonic 3.6 | \$50 | 50.8% |
| Gemini 3.8 Flash Lite TTS | \$10.3946 | 48.3% |
| Deepgram Flux TTS | \$45 | 45.7% |
| Speechify Simba 3.2 | \$10 | 45.2% |
| OpenAI gpt-4o-mini-tts | \$16 | 39.7% |
| Breeze TTS 2 | \$30 | 23.7% |
| StepFun StepAudio 2.5 | \$85 | 19.3% |

Up and to the left is better. Voice Code Bench (BeSimple AI): 300 English prompts, 2 voices per system (female and male); judge gemini-3.8-flash; prices from vendor pricing pages; generated 2026-10-20.

### Pronunciation control: quality per dollar

Share of clips where the target word is pronounced as intended, with its phonemes

![Pronunciation control: quality per dollar](../../../_media/voxtral3/voxtral3-08.webp)

*Archive note: values taken from the data embedded in the page.*

| System | Price (USD per 1M characters) | Accurate pronunciations |
| --- | --- | --- |
| Voxtral TTS | \$13 | 86.8% |
| Inworld TTS-2 | \$25 | 81.8% |
| Cartesia Sonic 3.6 | \$50 | 81.2% |
| Inworld TTS-2 Flash | \$15 | 80.2% |
| Fish Drama 3 | \$50 | 69.0% |
| Qwen-Audio 3.1 Flash | \$1.5808 | 68.5% |
| Eleven v4 Turbo | \$40 | 68.3% |
| Eleven v4 | \$80 | 68.2% |
| Deepgram Flux TTS | \$45 | 65.3% |
| Qwen-Audio 3.0 Plus | \$20 | 44.2% |

Internal eval. Up and to the left is better. Systems without a documented pronunciation control are listed in the data, not plotted. 300 English sentences, each with one rare or made-up word (150 easy, 150 hard), 2 voices per system; judge gemini-3.8-flash hears the clip with the word's intended IPA; prices from vendor pricing pages; generated 2026-10-20.

### Multilingual: quality per dollar

Mean judge score across 11 languages, 1 native voice per language and system

![Multilingual: quality per dollar](../../../_media/voxtral3/voxtral3-09.webp)

*Archive note: values taken from the data embedded in the page.*

| System | Price (USD per 1M characters) | Mean judge score (11 languages) |
| --- | --- | --- |
| Eleven v4 | \$80 | 3.17 |
| Voxtral TTS | \$13 | 3.16 |
| Eleven v4 Turbo | \$40 | 3.15 |
| Cartesia Sonic 3.6 | \$50 | 2.95 |
| Fish Drama 3 | \$50 | 2.87 |
| Gemini 3.8 Flash Lite TTS | \$10.3946 | 2.87 |
| Gemini 3.8 Flash TTS | \$15.5583 | 2.83 |
| Inworld TTS-2 | \$25 | 2.63 |
| Inworld TTS-2 Flash | \$15 | 2.52 |
| OpenAI gpt-4o-mini-tts | \$16 | 2.23 |

Internal eval. Up and to the left is better. Systems covering fewer than 11 languages are listed in the data, not plotted. 377 prompts selected for release, 11 languages, unweighted mean of per-language mean judge scores, 1 to 5 scale; judge gemini-3.8-flash; prices from vendor pricing pages; generated 2026-10-20.

### Expressive English: quality per dollar

Mean judge score on one_eval, 237 prompts selected for release

![Expressive English: quality per dollar](../../../_media/voxtral3/voxtral3-10.webp)

*Archive note: values taken from the data embedded in the page.*

| System | Price (USD per 1M characters) | Mean judge score |
| --- | --- | --- |
| Eleven v4 | \$80 | 3.17 |
| Cartesia Sonic 3.6 | \$50 | 3.15 |
| Voxtral TTS | \$13 | 3.13 |
| Eleven v4 Turbo | \$40 | 3.12 |
| Inworld TTS-2 | \$25 | 3.10 |
| Gemini 3.8 Flash Lite TTS | \$10.3946 | 3.10 |
| Gemini 3.8 Flash TTS | \$15.5583 | 3.09 |
| Inworld TTS-2 Flash | \$15 | 3.07 |
| Fish Drama 3 | \$50 | 3.06 |
| Speechify Simba 3.2 | \$10 | 3.02 |
| Qwen-Audio 3.1 Flash | \$1.5808 | 2.95 |
| Breeze TTS 2 | \$30 | 2.95 |
| OpenAI gpt-4o-mini-tts | \$16 | 2.93 |
| StepFun StepAudio 2.5 | \$85 | 2.88 |
| Deepgram Flux TTS | \$45 | 2.85 |
| Qwen-Audio 3.0 Plus | \$20 | 2.64 |

Internal eval. Up and to the left is better. Expressive English (one_eval): 237 prompts selected for release, 2 voices per system (Voxtral TTS: Sarah and James), 1 to 5 scale; judge gemini-3.8-flash; prices from vendor pricing pages; generated 2026-10-20.

### Illustrating Voxtral hill-climbing in expressiveness, numbers and unique names.

*Archive note: audio samples; the page gives the prompt and a transcript of each clip.*

| Prompt | Clip 1 | Transcript of clip 1 | Clip 2 | Transcript of clip 2 |
| --- | --- | --- | --- | --- |
| Thank you for calling Mistral! I understand you're having difficulty logging into AI Studio. Can I confirm your email address? I have here elena.vance82@yahoo.com, is that correct? | Voxtral 1 | Thank you for calling Mistral I understand you're having difficulty logging into AI Studio. Can I confirm your email address? I have here elena.vance82 @ yahoo.com. Is that correct? | Voxtral 3 | Thank you for calling Mistral. I understand you're having difficulty logging into AI Studio. Can I confirm your email address? I have here elena.vance82 @ yahoo.com. Is that correct? |
| Gosh that was quick, I've found a flight for your upcoming travel. How about the Emirates flight at 21:00pm on 10/10 returning 10/25 at 22:00pm for £1881? Say the word, and I'll book a window seat now. | Voxtral 1 | Gosh, that was quick. I've found a flight for your upcoming travel. How about the Emirates flight at 21,000pm on 10 over 10, returning 10 over 25 at 22,000pm for £1,881? Say the word and I'll book a window seat now. | Voxtral 3 | Gosh, that was quick. I found a flight for your upcoming travel. How about the Emirates flight at 21pm on October 10th, returning October 25th at 22pm for £1,881? Say the word and I'll book a window seat now. |
| Wow I can't believe you're pregnant! This is so exciting, congratulations Corina, I'm so happy for you! | Voxtral 1 | Wow, I can't believe you're pregnant. This is so exciting. Congratulations, Karina. I'm so happy for you. | Voxtral 3 | Wow, I can't believe you're pregnant. This is so exciting. Congratulations, Karina. I'm so happy for you. |
| What do you mean my passport won't be finished this week -- I've told you several times how I need to go to Paris for work. This is ridiculous. I can't even begin to describe how infuriating this has been. | Voxtral 1 | What do you mean my passport won't be finished this week? I've told you several times how I need to go to Paris for work. This is ridiculous. I can't even begin to describe how infuriating this has been. | Voxtral 3 | What do you mean my passport won't be finished this week? I've told you several times how I need to go to Paris for work. This is ridiculous. I can't even begin to describe how infuriating this has been. |

### Speech sounds local in 35 languages and over 50 dialects.

Voxtral TTS supports over **35 languages** and regional dialects. Our multilingual evals adhere to dialect differences in pronunciation, formal vs. informal register, spelling, verbosity, and locale conventions (time, dates, temperatures, addresses, currencies).

Voxtral 3 multilingual library

Voice Presets are available in 18 languages: Arabic (Emirati, Modern Standard), Brazilian (Portuguese), Catalan, Chinese (Mandarin), Dutch, English (American, British), French (France), German, Greek, Hindi, Italian, Korean, Norwegian, Russian, Spanish (Spain), and Vietnamese.

## The voice agent is in control of the whole conversation.

Voxtral 3 introduces a voice agent SDK, built on LiveKit, that runs speech in, reasoning, and speech out as one streaming pipeline. Voxtral Mini Transcribe Realtime 3 listens and detects when the caller has finished speaking, a general model—like [Mistral Small](https://docs.mistral.ai/models/mistral-small-4-0-26-03)—reasons and calls tools, and Voxtral TTS replies in the tone of the conversation so far. No stage waits for the one before it, so each turn completes in under one second, and the agent stops talking when the caller cuts in.

During a call, the agent can verify a caller's identity, check a bill, or book an appointment, using function calling, web search, and retrieval over your own systems. It answers and places calls over SIP, runs in browsers and apps over WebRTC, and connects to the telephony, IVR, and contact-center software you already use.

![Voxtral 3 voice agent architecture](../../../_media/voxtral3/voxtral3-01.webp)

*Archive note: text of the diagram. Your application (Python, Node.js, or a browser page): microphone (the user speaks), client tools (your functions), speaker (the user hears it). Mistral: transcription and end of turn → reasoning model (writes the answer) → speech (in your brand voice); server tools (built-in, connectors). Models and voice come from the agent’s configuration.*

Each stage is a separate model, so you can change the LLM, the voice, or the language without rewriting the agent, and run the whole stack on Mistral's API in Europe or on your own infrastructure.

## Get started.

Voxtral 3 is available today through the Mistral API, hosted through our European, US, and global endpoints.

You can test out voice agents, audio transcription, speech generation, and voice cloning in the Studio playgrounds.

[Try Voxtral now](https://console.mistral.ai/api-keys) | [Learn more](https://docs.mistral.ai/studio/audio/overview)

| **Model** | **Price** |
| --- | --- |
| Voxtral Mini Transcribe 3 (batch) | \$0.0035/min |
| Voxtral Mini Transcribe Realtime 3 | \$0.008/min |
| Voxtral Small Transcribe 3 | \$0.0040/min |
| Voxtral Mini TTS 3 | \$13/1M chars |
| Voice agent API with Mistral Small 4 for reasoning | 0.04\$/min |
| Voice agent API with larger model | 0.08\$/min |

To run the full stack on-premises or in a private cloud, [talk to our team](https://mistral.ai/contact/).
