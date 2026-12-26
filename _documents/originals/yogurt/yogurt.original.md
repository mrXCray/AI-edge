# Show HN: Yogurt – Free, private, open-source alternative to Granola

Hacker News, 2026-11-11. Posted by brownrout. 308 points and 119 comments at the time of capture.

Link in the post: <https://github.com/FrigadeHQ/yogurt>

## Post

Hey HN, I’m Eric and I want to share an OSS project that I’ve been building in my free time. Yogurt is a free, MIT licensed desktop app that uses on-device AI models to transcribe, summarize, and chat with your meetings.

Here's a quick demo video: <https://www.youtube.com/watch?v=BFfbXAwRq98>

Similar to Granola, Yogurt runs in the background and does not join your calls. But unlike Granola, Yogurt is open-source, free to use, and private. Your meeting transcripts, call recordings, and summaries never leave your computer.

As small OSS models have gotten faster and more powerful, Yogurt seemed like a pretty obvious win for privacy and cost conscious folks. You do not need a frontier model to summarize meeting notes or answer questions about them. And if you want to make your notes available to a frontier model, you can just share it with Anthropic, OpenAI, etc. directly via Yogurt’s local MCP server. There’s no need to use a paid cloud service as a middleman.

I tried some of the most popular OSS note taking tools, and most were missing features like calendar integration, MCP server, etc. or required you to connect or create an account. And more than that, they didn’t feel polished enough for it to be something I actually wanted to use daily, and so I built Yogurt to scratch that itch. I spent a lot of time fine-tuning every UI interaction/animation and optimizing the model calls to get the most out of your hardware + make it snappy.

To support Windows/Mac/Linux, I decided to go with Electron. I use whisper.cpp for transcription and Apple’s on-device SpeechAnalyzer if your system supports it. For call summaries and questions, I use a local open weight LLM that automatically gets downloaded and set up based on what your hardware can handle without your cooling fans firing off like crazy (this part uses llama.cpp).

I’ve spent a lot of time working on details like echo detection/reduction, global/folder/local level search respectively, and auto-end recordings. Hope this is useful for any of you who have held out on using AI note tools for privacy or cost reasons, or for folks using cloud tools who want to switch to something free and open source that still feels great to use.

Would love to hear what you think about the onboarding and note taking experience :)

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> I made something like this myself but because I didn't want anyone to know I was doing it, no bot in the call, I couldn't diarise the notes. I have what's been said, but not who said it. Did you manage to solve this?

Yeah Yogurt uses accessibility permissions to grab speaker names from Zoom, Google Meet, etc. But that said, I recommend you let people know if you're going to take a recording.

### 2

> looks amazing! if you used AI coding agents to build this, any reason why you couldn't refactor this to use gpui or rune to still get cross platform but have better performance?

We wanted to leverage the React ecosystem to get the UI we wanted, so went with Electron.

### 3

> I also got frustrated with Granola earlier this year and have been building my replacement - Noted: <https://takenoted.com/>
>
> It shares similar principles but is (currently) closed source and mac-only.
>
> Take a look at anarlog as well - it's a great project and I wish I'd found it earlier as I probably would have contributed instead of starting my own: <https://anarlog.so/>
>
>  […]

Compare notes ha :) I tried Anarlog and still wanted to build Yogurt for personal use. But the more open source options the better.

### 4

> Is it possible to choose which model or models are used for transcription? Are other languages, such as French, supported?

Other languages yep. Model is automatically chosen and downloaded based on what your computer's hardware can support.

### 5

> This looks absolutely incredible! Thank you!

Glad you like! Lmk what you think once you try it.

### 6

> Gonna give this a try! I too stopped all the other subscriptions and have been looking for something that works well.

Awesome. Hope this can fill that gap for you.

### 7

> Great work! Personally would love the option to skip out on some of local model post processing features or optionally offload it to openrouter, the summarization steps and the ask feature eat up tons of resources.

Makes sense. Will add support for that soon.

### 8

> I’d love to see evals for how similar this is to Granola for meeting summarisation, on the github page
>
> It should be possible given granola stores the transcript and the summary.
>
> Granola has been such a fantastic sticky product for me given how simple it is: guaranteed a good summary, and a MCP that is a couple of clicks to setup with Claude/ChatGPT.

Cool idea. Will see about getting that set up!

### 9

> It's a lot of fun to see what people can do with the voice transcription tools available now that are all open source.
>
> I've been building my own Jarvis, and I still haven't built my own meeting mode for him yet, though it's on the trajectory. I may borrow some ideas from this.
>
> I really like the filter for the […]

Yeh echo detection is clutch. Definitely borrow some parts. Would love to solve same room voice assignments - haven’t seen ah great solutions for that yet.

### 10

> Thanks for building!
>
> I was thinking of creating a local replacement for Wispr Flow - does this have a hotkey for speech to text?

We use this for speech to text, and are considering merging the projects:

<https://github.com/FrigadeHQ/yap>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 500 words. Names are omitted.*

### Reader 1

I live in a two party consent state and have yet to pull the trigger on an AI transcription service. Yogurt is the first appropriate implementation of the service in my opinion, both for personal privacy and to limit potential issues if Granola or similar service gets hacked and transcriptions go public.

I appreciate that you included a default warning for the owner to let everyone on the call know they are being recorded. It might be ideal to take that a step further and have the popup occur again if another party joins the call and should also be notified of the recording.

### Reader 2

This is totally off topic, but how do people feel about generic names like Yogurt?

I've always sort of assumed it wasnt a good idea because there is collision everywhere (SEO, registries, domain, etc).

### Reader 3

OpenWhispr [1] is one of the earliest in this exact space, and it already supports a greater variety of models than Yogurt. Also supports meeting transcription, summarization, dictation etc. in similar ways as Yogurt.

So, why Yogurt?

1:  <https://github.com/OpenWhispr/openwhispr>

### Reader 4

Interesting. Maybe I can Kill one of my vibecoded atrocities now. It was born from similar frustrations - to find a good way to record audio for small meetings on a phone (there are foss options for Android - but I need one tool to recommend; <https://github.com/FossifyOrg/Voice-Recorder> might be one) - transcription and summation with speaker identification in correct language, support for using list of speaker and agenda to aid transcription - all done locally. Even getting the recorded audio from android to Mac - for example localsend can help).

I didn't tackle all - but a few in a python script wrapped in cosmopolitan libc. Works on Mac, seemingly Linux (Terminal on chromeOS) - possibly windows (laptop just about back from repairs, not tested yet).

It's an experiment - source not open yet - and op is probably better.

But for the curious:

<https://hypertekst.net/steno/>

### Reader 5

I’d love to see evals for how similar this is to Granola for meeting summarisation, on the github page

It should be possible given granola stores the transcript and the summary.

Granola has been such a fantastic sticky product for me given how simple it is: guaranteed a good summary, and a MCP that is a couple of clicks to setup with Claude/ChatGPT.

### Reader 6

> I’ll add it to my open-source directory[0].
>
> How does it differ from Muesli[1] and OpenOats[2]?
>
> 0. <https://opensource.builders/alternatives/granola>
>
> 1. <https://github.com/pHequals7/muesli>
>
> 2. <https://github.com/yazinsai/OpenOats>

Muesli is great! I've used it daily for several months and haven't had any serious issues. You can set it to trigger a custom script when it completes a meeting transcription, which I use to move the transcriot to my obsidian vault and trigger some more work. Also just added some local diarization, via one if the modeks, that is actually usable so I stopped having to send important transcripts to assemblyai for accurate diarization.
