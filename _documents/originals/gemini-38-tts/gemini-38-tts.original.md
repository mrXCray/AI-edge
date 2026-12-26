[Original](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-text-to-speech/)

# Gemini 3.8 text-to-speech says hello

September 23, 2026

*Gemini 3.8 Flash TTS and Gemini 3.8 Flash-Lite TTS are our most expressive audio generation models yet. Generate custom character voices and direct scene dialogue across Google AI Studio, Gemini API, Gemini Enterprise, Gemini Notebook, and Google Vids.*
Leland Rechis
Group Product Manager
Alan Cowen
Director, Research Science, on Behalf of the Gemini Audio Team

Today, we’re introducing two new text-to-speech models to the Gemini family, transforming voice generation from static presets into a dynamic creative studio. These models enable creators, developers, and enterprises to create richer, more expressive audio experiences, while enabling improved user experiences in products like [Gemini Notebook](https://notebook.google.com/) and [Google Vids](http://vids.new/).

- **Gemini 3.8 Flash TTS:** Built for deep creative direction and character design. Create entirely new voices from scratch using natural language prompts to bring characters to life across gaming, immersive audiobooks, podcasts, and interactive media. Direct every performance line by line with granular control over acting cues, pacing, dialect shifts, and backchanneling.
- **Gemini 3.8 Flash-Lite TTS:** Built for high-volume, cost-efficient scale. Optimized for high-volume dubbing, audio content creation, and expressive voice agents with fine-grained control over tone, pacing, and expressive nuance.

These models complement our fast-growing Gemini Audio family, following [3.5 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-3-5-translate/), [3.5 Transcribe](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/), [3.8 Live, and 3.8 Live Extended Thinking](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/).

## Create and customize your own voices

Scale up from 30 original voices to an infinite library. Whether you need an entirely original character voice or a consistent brand ambassador, our 3.8 Flash TTS model powers a full vocal studio. This enables you to create and use expressive, natural-sounding voices for every moment, while empowering developers and enterprises to easily build custom audio experiences.

- **Generative voice design:** With Gemini 3.8 Flash TTS, create bespoke voices from scratch by customizing role, accent and voice characteristics across more than 100 languages and dialects using natural language prompting — whether you're bringing a dramatic, fire-breathing dragon to life or crafting a charismatic narrator with a distinct regional cadence.

Hear how Gemini 3.8 Flash TTS generates a high-energy DJ voice from Melbourne.

Hear how Gemini 3.8 Flash TTS generates a super-tinny, monotone robot voice.

Hear how Gemini 3.8 Flash TTS brings a Japanese dragon to life.

- **Expansive voice library:** Access 2,000+ production-ready voices with broad language coverage — including regional varieties like Mexican Spanish, Quebec French, and Scots English.
- **Voice replication:** Recreate consistent vocal profiles from just a 30-second audio sample of your voice or a voice you have the rights to use, backed by built-in consent verification, SynthID watermarking, and C2PA credentials to protect both developers and their vocal talent.
- **Save and scale:** Save and manage the custom voices you designed to ensure consistent performance and minimal drift across ongoing projects.
- **Voice remixing:** Coming soon, pick a voice from our voice library and fine-tune timbre, pitch, pace, and accent. Use prompts to dial in characteristics (e.g. “add subtle Southern US accent” or “soften the delivery”).

## Direct the performance, line by line

Once you've selected your voices, both TTS models give you precise control over how each line is delivered.

- **Direct performance line by line:** Write your own stage directions or let Gemini steer delivery with natural script cues — from a calm customer service agent to a whispered suspense scene.

Hear how Gemini 3.8 Flash TTS enables natural, highly expressive conversations for interactive voice agents.

Watch and hear how Gemini 3.8 Flash TTS uses granular script control to build a deeply engaging, immersive audio experience.

- **Long-form generation:** Maintain high voice quality, natural pacing, and character timbre across hours of continuous audio with minimal speaker drift — ideal for podcasts and audiobooks.
- **Native two-speaker scene staging:** Direct multi-turn conversations seamlessly from a single script —whether for a podcast or dramatic storytelling—while keeping both voices distinctly separated with natural conversational turn-taking.
- **Scripted vocal bursts & backchanneling:** Add realistic conversational texture using non verbal cues (like `<laughs>`, `<sigh>`, `<gasp>`) and active-listening interjections (like `|mhm|` or `|yeah|`) for precise comedic timing and reaction beats.

*See how Gemini 3.8 Flash TTS turns natural language prompts into bespoke vocal personas from scratch.*

*Watch how Gemini 3.8 Flash TTS enables creators to design custom scenes to bring animated dialogue to life.*

*See how Gemini 3.8 Flash TTS turns scripts into fully performed dialogue scenes, letting creators direct vocal delivery, and natural turn-taking.*

## Get expressive high-quality speech generation built for global scale

Gemini 3.8 Flash TTS delivers leading voice customization capabilities, securing the #1 overall spot on [Hume AI’s](https://www.hume.ai/rw-voice-eq) Voice Design Benchmark (71.4) and also leading in accent modeling (60.8).

Gemini 3.8 Flash TTS and Gemini 3.8 Flash-Lite TTS enable truly expressive performances without sacrificing reliability, also securing the #1 and #2 spots respectively on Hume AI’s Overall Quality Index. The model shows major improvements on a wide range of use cases such as long-form content and dual-speaker screenplay control compared to Gemini 3.1 Flash TTS.

In blind human preference evaluations on [Voice Arena](https://voicearena.com/tts-leaderboard/us-english)), Gemini 3.8 Flash and Flash-Lite TTS secure top positions amongst competitors in key global languages, including Japanese, Brazilian Portuguese, Vietnamese, Modern Standard Arabic (MSA), Mexican Spanish and Hindi. With support for over 100 languages, these models empower creators, developers, and enterprises to build high-quality, multilingual voice experiences worldwide.

![Hume AI: text-to-speech quality](../../../_media/gemini-38-tts/gemini-38-tts-01.webp)

*Archive note: values read from the figure.*

| Metric | Gemini 3.8 Flash TTS | Gemini 3.8 Flash-Lite TTS | Gemini 3.1 Flash TTS | ElevenLabs v3 | ElevenLabs v3 conversational | Cartesia Sonic 3.6 | gpt-4o-mini-tts | Inworld TTS-2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Overall | 0.920 | 0.914 | 0.783 | 0.706 | 0.769 | 0.840 | 0.740 | 0.576 |
| Human-like variation | 4.58 | 4.51 | 3.95 | 5.00 | 4.97 | 3.40 | 4.22 | 3.76 |
| Multispeaker | 4.14 | 4.10 | 3.60 | 3.85 | — | — | — | — |
| Style tag control | 4.34 | 4.32 | 4.31 | 3.89 | 3.97 | 3.37 | — | 4.15 |

![Hume AI: voice design](../../../_media/gemini-38-tts/gemini-38-tts-02.webp)

*Archive note: values read from the figure.*

| Metric | Gemini 3.8 Flash TTS | ElevenLabs Voice Design v3 | Inworld Voice Design |
| --- | --- | --- | --- |
| Overall, English | 71.4 | 70.8 | 69.8 |
| Overall, multilingual | 3.82 | 3.65 | 3.57 |
| Accents | 60.8 | 45.4 | 35.8 |
| Voice qualities | 74.6 | 76.6 | 76.3 |

![Voice Arena: Elo by language](../../../_media/gemini-38-tts/gemini-38-tts-03.webp)

*Archive note: values read from the figure.*

| Language | Gemini 3.8 Flash TTS | Gemini 3.8 Flash-Lite TTS | Gemini 3.1 Flash TTS | ElevenLabs v3 | Cartesia 3.6 | gpt-4o-mini-tts |
| --- | --- | --- | --- | --- | --- | --- |
| English | 1061 | 1087 | 1051 | 986 | 1068 | 940 |
| Japanese | 1232 | 1152 | 1148 | 1048 | — | 975 |
| Brazilian Portuguese | 1104 | 1134 | 1094 | 1040 | 1080 | 946 |
| Vietnamese | 1135 | 1156 | 1099 | 1043 | — | 839 |
| Arabic (MSA) | 1204 | 1181 | 1135 | 1020 | — | 911 |
| Hindi | 1106 | 1076 | 1086 | 1052 | 1104 | 843 |
| Mexican Spanish | 1152 | 1146 | 1092 | 1015 | 1089 | 880 |

## Build with trust, consent, and transparency

We built our voice creation and replication capabilities with strict safeguards to help protect voice talent, respect identity, and ensure content transparency. For voice replication our system leverages consent verification: users must provide a verbal consent recording from the voice owner that matches the reference speaker before a voice can be created.

More broadly, every audio clip generated by our Gemini Audio models is watermarked with [SynthID](https://deepmind.google/models/synthid/). This imperceptible watermark is woven directly into the audio output, ensuring AI-generated speech remains detectable to help prevent misinformation. For more details on our approach to safety and responsibility, review the [model card](https://deepmind.google/models/model-cards/gemini-3-8-audio/).

## Try our new Google AI Studio audio playground

Starting today, developers can experience these new [speech generation](https://aistudio.google.com/docs/speech-generation) capabilities in [Google AI Studio](https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-tts). Built like a voice design workspace, you can prompt entirely new vocal identities from scratch or replicate your own voice <sup>1</sup> , then bring them directly into a dual-speaker screenplay editor to direct line-by-line delivery.

Try voice replication in Google AI Studio.

## Deploy high-performance voice interfaces with ease

By using the Gemini API, developer platforms such as [Agora](http://docs.agora.io/en/ai/models/tts/gemini), [LiveKit](https://docs.livekit.io/agents/models/tts/gemini/), [Pipecat](https://docs.pipecat.ai/api-reference/server/services/tts/google#geminittsservice), [Vercel](https://vercel.com/docs/ai-gateway/modalities/text-to-speech) enable developers to build and deploy high-performance speech generation experiences with ease.

We’re partnering with companies like Figma, HeyGen, Linguana, Wondercraft, 99.co, and Ollang, who are integrating our latest TTS models to help accelerate global dubbing, localize media with nuanced regional accents, and power conversational voice agents at scale.

> Gemini 3.8 Flash TTS brings AI voice conversations much closer to feeling genuinely human. The expressiveness, consistency and support for local languages and accents, from Singlish to Indonesian, have been stellar. We’re building furiously with it at 99.co for real-time AI phone conversations.
> — Darius Cheung, CEO and Co-founder, 99 Group

> A great voice agent needs to do more than speak clearly. It needs to sound right for the person, the language, and the moment. This new generation of text to speech gives developers more control over all three.
> — Mason Adams, Developer Evangelist, Agora

> Gemini's new text-to-speech model lets you craft natural voices in Figma Weave with full creative control of the emotion, tone, and delivery. It turns sound design into another creative layer on the canvas, helping teams direct a full sensory story in one place.
> — Jonathan Gur-Zeev, Director of Product, Figma Weave

> Gemini TTS' new Voice Design featured gave HeyGen users another great option to fully control and define the unique voice for their content, and more importantly leads to more consistent voices. Our customers have created over 20 million unique custom voices to date, and we are excited to incorporate the latest Gemini TTS capabilities into our platform.
> — Bin Liu, VP of Engineering, HeyGen

> We chose Gemini 3.8 Flash TTS for Katsuyo as we found other models to be either overly dramaticized, or lacking in critical aspects of Japanese text-to-speech such as pitch accent and correct reading of kanji. It has the best accuracy and most natural voice for both emotionally charged content and everyday speech.
> — Luke Pane, Developer, Katsuyo

> Gemini TTS is transforming how we create and deliver AI-powered audio. Its natural, expressive voices and multi-speaker capabilities enable us to produce high quality audio significantly faster, while maintaining consistency across different content formats. At our scale, this unlocks richer storytelling, faster content creation, and more engaging experiences for millions of users.
> — Ritwik Baranwal, Associate Director – AI/ML, kuku

> Linguana dubs and distributes YouTube creators' videos worldwide and produces realistic sponsored ad reads, using automated AI technology we've built in-house. Gemini TTS will take our quality even higher, with expressive, natural-sounding voices and the stability our pipeline relies on at scale. The result will be content that feels authentic, helping creators connect with audiences in every market.
> — Oded Shafran, Co-Founder & CTO, Linguana

> At Ollang, voice is a critical component of our AI Dubbing and Audio Description workflows, and the quality we're seeing with Gemini 3.8 Flash TTS opens a new level of what we can deliver for global media. It's a major step towards making multilingual voice AI sound genuinely human while preserving emotion, pacing, and intent.
> — Aziz Ulak, CTO & Co-founder, Ollang

> At Spoken, The AI Audiobook Company™, our purpose-built Studio, trusted by authors and publishers, conducts deep analysis of written works to capture nuanced emotion, accent, and character direction. Gemini 3.8 Flash TTS translates that analysis into high-quality, human-like text-to-speech with expressive prosody and a large context window, making it a powerful addition to our premium Spoken Multi-Cast™ workflow.
> — Phil Marshall, Founder and CEO, Spoken

> Voice is what makes a character believable. For our Simia app, keeping characters personable and consistent is crucial to our worldbuilding, and the latest Gemini TTS models bring a new level of craft to that work: more emotion in a scene, and voices steady enough to carry deeper storytelling.
> — Zina Rahman, Co-Founder and CEO, Transforms.AI

> Gemini 3.8 Flash-Lite TTS brings the voice consistency and creative control Wondercraft needs, making it a powerful fit for producing standout podcasts, audio ads, and voice-driven content at scale.
> — Mei Ki Yiu, CTO, Wondercraft

## Start using our latest Gemini Audio models:

Gemini 3.8 Flash TTS is rolling out starting today:

- **For developers**: In the [Gemini API](https://aistudio.google.com/docs/speech-generation) and [Google AI Studio](https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-tts)
- **For enterprises**: Coming soon via API in [Gemini Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
- **For everyone**: In [Gemini Notebook](https://notebook.google.com/).

Gemini 3.8 Flash-Lite TTS is rolling out starting today:

- **For developers**: In the [Gemini API](https://aistudio.google.com/docs/speech-generation) and [Google AI Studio](https://aistudio.google.com/generate-speech?model=gemini-3.8-flash-lite-tts)
- **For enterprises**: Coming soon via API in [Gemini Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
- **For everyone**: In [Google Vids](http://vids.new/)

## Notes

1. Voice replication through AI Studio is not available in Illinois, Texas, EEA, UK, Switzerland, and India.
