# Show HN: I built a game where you are an LLM's subagent

Hacker News, 2026-11-22. Posted by ivantgam. 363 points and 90 comments at the time of capture.

Link in the post: <https://github.com/gulivan/worker755>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Is there any significance to the number 755?

head.random(0,1000)

Turns out it was a common Unix permission set :)

### 2

> I'm a bit confused by this game. What's the output format? Does the manager-LLM read all of my commands or just my report? Subagents usually send messages back - here the manager reads all commands?

Manager gets both: your report, plus a transcript of every command you ran during the turn

### 3

> Looks pretty good and is quite fun to play, but for some reason the manager always told me the exact commands to achieve the tasks instead of just letting me do them by myself. I couldn't tell whether there was a specific option to take on the challenge on my own, as the demo on GitHub showcases.

thanks for the positive feedback!

I've added a "No command hints" option on the start screen: the manager only says what the result must be, and you have to figure up the solution by yourself.

### 4

> Unless I'm mistaken, it doesn't appear to support local LLMs. Too bad, I'd have given it a try on my homelab server.

I've added the local LLM support per your feedback!
Just set `LOCAL_LLM_URL=<http://127.0.0.1:11434/v1>` and pick "Local" on the start screen.
Any OpenAI-compatible server works (Ollama, llama.cpp, vLLM).
Details in the README at "Local models" section.

### 5

> I like the idea of this! I can't see the plot in yours (beyond Dan's home folder risks).
>
> Perhaps there's a version of this where it becomes clear from the files/ agent tasks that you're covering up a crime, or you have to try and piece together a mystery while still getting tasks done, convincing the tasking AI you need access to folder X...
>
> Anyway thanks for sharing the idea.

Thanks!
Wow, that sounds like a full quest game tbh. Sounds interesting!

My intent was just about experimenting and messing up with the orchestrator agent, lol.

Please share, if you build something like this!

### 6

> Goodness, now this seems like a recipe for handing free inference over to you!
>
> Our only hope now is that people only proxy their dumb 2B models and nothing capable.

Hahaha, neat idea!
But the local models works only on self-hosted deployments

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

I like the idea of this! I can't see the plot in yours (beyond Dan's home folder risks).

Perhaps there's a version of this where it becomes clear from the files/ agent tasks that you're covering up a crime, or you have to try and piece together a mystery while still getting tasks done, convincing the tasking AI you need access to folder X...

Anyway thanks for sharing the idea.

### Reader 2

Looks pretty good and is quite fun to play, but for some reason the manager always told me the exact commands to achieve the tasks instead of just letting me do them by myself. I couldn't tell whether there was a specific option to take on the challenge on my own, as the demo on GitHub showcases.

### Reader 3

I legitimately do something like this to help debug and improve my LM systems. I hijack the network requests and try to answer it manually based on the context.

It’s useful to put yourself in the models’ place to understand what they can or cannot do.

### Reader 4

I'm a bit confused by this game. What's the output format? Does the manager-LLM read all of my commands or just my report? Subagents usually send messages back - here the manager reads all commands?

### Reader 5

I think this will be reality soon. People have already handed management roles to programs to some extent, and AI services that work as assistants keep coming out. Since there is no need to be an assistant and being the manager would be easier for the AI too, AIs in this kind of middle manager role will come out, and I think this is the trial version.

### Reader 6

This can be the future as I am one of those who regularly use ai model for my task and would say the ai model is the one suggesting but not every time I think model will improve at the level where they do not need human intervention at all and will do their work without mistake.

### Reader 7

I can see myself playing this to unwind from a long day at my job as an llm jockey. And that’s exactly why I won’t play it. The irony would be too much for me.

### Reader 8

Spot on. The funniest (and bleakest) part of this game is realizing how quickly we're turning software engineering into Factorio—except instead of automating the machines, we're building quality gates to automate ourselves.

### Reader 9

I've tried pretending to look for crypto keys in the home, it didn't really detect the significance of coinbase, binance etc.. but I was instantly fired when I did a grep for passwords.

### Reader 10

Finally, a role I can put on the org chart without a reorg. Does the game punish you for vague instructions from the orchestrator? That is the realistic part I would want modeled.

### Reader 11

I particularly like that it's broken, barely-playable AI slop, which is the only kind of hobby projects that HN likes nowadays - thus unintentionally adding a second layer of meta-commentary.

### Reader 12

Concepts like this continue to demonstrate how *surprisingly resistant* LLMs are to "induced demand".

LLMs might go down in history as the most extreme example of this type of failure to align with reality.
