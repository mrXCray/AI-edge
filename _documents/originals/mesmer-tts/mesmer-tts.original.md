# Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS

Hacker News, 2026-12-22. Posted by mesmertech. 244 points at the time of capture.

Link in the post: <https://mesmer.tools/free-tools/tts-generator>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

Thread from last time: <https://news.ycombinator.com/item?id=50200372>

So the last time after the automated hillclimbing with Opus 5.5, but at some point it just couldn't progress further without major degradation.

anyway this time I'd been testing around with neon and it seemed to go much further, so this is mostly a test just to see much farther it could keep figuring stuff out.

Anyway so this time after a day of using google collab for the distillation instead of my local 4070ti super like last time, the speed and size of the distilled model has gotten quite crazy. Only two problems appeared during the training, one the sorta noisy TTS that seems to happen when the model is really small and second any large sequences would devolve into random gibberish. Both got fixed recently so I'm finalizing it here. I think there's still much more to be juiced out of just letting it find even more optimizations but I feel like at 0.7 MB (with engine code included, model itself is just 400 KB compressed) its gonna be hard to get a distilled model that even sounds the same as kokoro.

Huggingface link incase anyone wants to download it, the demo itself is in the post's link: <https://huggingface.co/mesmertech/mesm-tts>

overall it got 4-5x faster than the time I posted.

### 2

> Is the source code up anywhere?

If you mean the engine so you can run it on your own site or smth, its on huggingface: <https://huggingface.co/mesmertech/mesm-tts/tree/main/web>

### 3

> I meant the source code for that engine, so I could experiment with running it in other environments.

Uhh like I said in the original comment, this is hill-climbed using Neon so it should be one of the wasm files or mjs files inside the web folder.

Honestly prolly just point your AI of choice at the repo and let it figure it out lol

### 4

> What was the exact sentence and voice you used? It would be interesting to try the same sentence with different voices, then the same voice with just the word “machines”. That might help narrow down where the pronunciation breaks.

FYI only the heart one is distilled to 700KB right now. The rest are still like 3-5 MB and still run like 200x realtime which is like 1/5th the current best heart one on V4.

### 5

> Do you have any advice if I *don't* need a 700kb model that runs at 1000x realtime but instead really prefer one that is able to handle things like "wwII" or "1944-45" and "lt. Cdr. Jones" and similar?

I think you'd be looking for Phonon in that case. Its the best on-device TTS at that size, and still can do like 1-2x realtime on an iphone... to put the 1000x realtime for comparison it can do like 3-4x realtime on a desktop CPU

The voices feel really... premium, would be the word for it.

<https://huggingface.co/gradium/phonon-31m-en>
