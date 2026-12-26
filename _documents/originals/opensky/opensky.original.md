# Opensky – Open-source alternative to OpenAI Skydive

Hacker News, 2026-12-16. Posted by alfanick. 615 points and 158 comments at the time of capture.

Link in the post: <https://github.com/saadkamal/opensky>

## Comments by the person who posted the link

*Archive note: only the comments of the person who posted the link are kept, in chronological order. This person is not known to be the author of the project. Other people's names are omitted.*

### 1

> and you chose nextjs? If you ask me, that's a bad start.

It doesn't matter anymore, does it? You can rewrite the whole thing in any of 1000s frameworks over a day.

### 2

> If it doesn't matter, optimizing for the best is even more important. You can rewrite over a day but you won't if you choose to use a badly written insecure framework as base for all your stuff.

I think software is now just a bunch of specs, ux/ui choices and business logic. That's either specified in formal specs or informally carried specs via some implementation (like here in next.js). It's a great input to an LLM, it can just follow the specs, but change the execution. Software is nowadays more fluid than ever.
Personal thought: Coding is 100% dead and other things will be more dead with every coming month.

### 3

Why Rust, Go or Elixir though? What's wrong with Brainfuck? /s

I got curious and asked Codex to reimplement Openship in Brainfuck [0], didn't look at the single line of your code, CRMs are not my thing. Bash for the infrastructure, plain HTML/CSS, no JS whatsoever. You can even hover over some of the buttons and see the actual Brainfuck code being executed, including inputs and outputs [1].

It's kinda funny, I asked for 100% feature parity and got a rather comprehensive document explaining why I didn't get it [2] :)

Anyways, my point stands. The original implementation (in Next.js, of all things) was the spec.

[0]: <https://github.com/alfanick/openship-bf>

[1]: <https://openship-bf-lab.vernallark16.chatgpt.site>

[2]: <https://github.com/alfanick/openship-bf/blob/main/PARITY.md>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 600 words. Names are omitted.*

### Reader 1

The most interesting part of this to me is the fact it's got 356 commits in like two days that aren't just super small nonsense commits. This is a notable amount of code, from multiple people. I'm not going to read enough of this code to know if it's of good quality, but it's pretty wild we're at the point you can make _something_ at this level this quick with multiple contributors.

I'm very curious how projects like this look, say, six months from now. So far, most things get ramped up for two weeks and then interest is lost and it's just a pile of code on GitHub. I'm generally more hesitant on very fast builds with LLMs like this, but I've been wrong about everything with Gen AI over the last three years so what do I know?

### Reader 2

As somebody that works with accessibility and leverages speech recognition in their day-to-day workflow through voice commands, this looks very interesting. However, I'm not willing to sell my soul to openAI or any other provider. There needs to be local inference.

I'm floored by how fast the open source community is moving. I think we'll have a reasonable competitor in about a year, and it's because we're going to need some specialized models to compete with similar architecture to what OpenAI has implemented.

Ultimately, I would like a rust back end, rather than electron, but at this point whatever works. I can't wait to see what we can do with multimodal input like eye-dracking and EKG and other inputs. Early days, we'll see. Take a look at the wider ecosystem, at least on GitHub. <https://github.com/topics/skydive>

### Reader 3

Does this have any chance of competing against a model that directly consumes streams of audio and video?

They measure "latency" in the millisecond range, but that's for transcription, the steps are still sequential. The demos are sped up which doesn't look great.

### Reader 4

This is great - the biggest concern with skydive is that it requires you to give the llm provider (openAI or other big tech) access to all the data on your device - which is very troublesome if you know a little bit about how user data was handled by big tech in the past. This at least allows using a local model.

### Reader 5

How does OpenAI make Skydive do stuff while you're taking, like before you finished? Is there a new model architecture behind it, or are they doing something which can be done with any old LLM and thus here?

That's the one feature I've seen that's not really there yet in any alternatives.

### Reader 6

What's the best available open-weight Omni model that can do this today? The repo suggests Qwen3-VL series (2-9B), but they're quite poor compared to the newer open-weight VLMs like Qwen4 35B-A3B or Inkling 2 mini.

### Reader 7

> Just 2 days ago I started using Herdr and I’m loving it. How is Orca different than Herdr?

Herdr is quite minimal, it offers spaces and agents. Orca includes bots, automations, GH integration, voice dictation, port opening, a lit m of bells and whistles that may not be for everyone.

I use both and like both and feel like they focus on different things. I do find Orca a bit bloated sometimes but sometimes it has a feature I really enjoy.
