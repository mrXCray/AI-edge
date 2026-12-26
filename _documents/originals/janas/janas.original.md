# Janas: Run LLMs larger than RAM by streaming experts from SSD

Hacker News, 2026-10-12. Posted by khalidkhair. 221 points and 95 comments at the time of capture.

Link in the post: <https://github.com/prabanta-dev/janas>

## Comments by the person who posted the link

*Archive note: only the comments of the person who posted the link are kept, in chronological order. This person is not known to be the author of the project. Other people's names are omitted.*

### 1

> If anyone needs to see what 62 tokens/second looks like: <https://token.qusai.pro/?speed=62>
>
> Which seems sufficient for mortals who are not running gas town, but want a local model.

Not sure if the measurement method used for this is actually valid or reliable enough, but for reference, Codex 6.1 Sol Standard runs at 19.9 tok/s according to a benchmark I recently saw: <https://www.reddit.com/r/codex/s/b4mUszSOv1>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 900 words. Names are omitted.*

### Reader 1

Amazing to me that something as wild as this is now basically a trope.

I don't mean this negatively; open weights AI and open source tooling is about the only thing that gives me hope.

The fact that there are dozens of these things hints at the beginning of the dull normalisation of openly available, non-monopoly AI tools, which is what is needed if we are all to survive.

### Reader 2

> Using a GPU has, once, caused a driver reset that took the desktop with it.

Only once? This has happened to me so many times with LLM-assisted development. I was writing an OCR engine and pathological shapes would cause OOM that would take the display out. On other occasions, the LLM would try to load 24GB of bf16 weights onto a 16GB GPU without understanding the consequences.

Have to encode this in logic: keep some space reserved for the display, and check before allocation. But some errors are bound to slip through.

---

Inspired by DwarfStar4 and Strata, I am trying to build my own gemma4-specific inference engine designed to run on gfx1201.

It is a lot of work. You cannot simply vibecode one in two days.

### Reader 3

There are many of these stream-experts-from-SDDD projects now. What's needed is a guide to all of them and maybe for someone to take the best features of each of them and merge them into one uber project.

### Reader 4

This could be a game changer for me. The best I've been able to do so far is ~8 tok/s with Qwen 35B A3B, 32GB RAM. But then again I just got an OpenCode Go plan yesterday and have yet to figure if I can even consume my quota on DeepSeek Flash as the need to plan things well is bottlenecking me. Might be a while before I try the local thing again.

### Reader 5

I think this is still the tip of the iceberg in terms of this method.

There is no particular requirement for this to be limited to a single SSD.
What happens when someone makes a GPU Card with enough SSDs attached to feed every RAM chip individually.

### Reader 6

I wonder when we will start seeing small commercial accelerators integrated with NVMes; could potentially use far more bandwidth than typical NVMe drive can push thru the four lanes.

Given that you'd have probably a lot more capacity just to get to required bandwidth it could be used to switch very quickly between models (as all stored there would essentially be "loaded")

### Reader 7

I think fits in a RAM is the first step, a real practical question is if in the mean time you can still use the machine for basic tasks like use browser watch YouTube/VS Code etc.

### Reader 8

I think GitHub repos should have a new tag listing the model used to write it along with the token cost.

I don’t want to bother reading anything sub-Fable, and this one looks sub-Fable.

### Reader 9

> >.. nor any sort of agentic work.
>
> may I ask why?
>
> oai luna runs at 60-70 toks/s; astra runs around 35-45 , are you just worried that your agentic work can't spread across a lot of parallel work?

The numbers you povided are for output/generation. Input is around 5-20 *thousand* for Astra, and 16-60k for Luna. So a few hundred times faster.

Most of the tokens consumed by agents is reading stuff - docs, tool outputs, code etc. Previewing a content of a dumb single page of html is a few thousand tokens.

If you use claude or some other harness you can ask it how many cache writes/input tokens are there in avg session, and how much time it would take if preprocessing speed was just 60 tok/s.

### Reader 10

> My self hosted LLM runs at 60-ish tok/s and does great at agentic tasks. I think that’s about the threshold where it stops feeling annoyingly slow.

I have a couple of V100 and am working on making Flash Next really fast on them. So far I am at like 193 t/s decode on a specialist 3-bit quant. On shorter prompts. Around 109 t/s on a ggml/llama fork at depth before I gave up and started writing the engine from scratch. I guess I will end at about 220-250 t/s at 128k context size with about 3K prefill on these cards.

<https://stealthgoat.com/deepswe-flash-next.html> (Total AI pile). I benched this quant for 3 days on DeepSWE in a 16GB VRAM gaming PC. It held 90 t/s on avg I think. It’s solid. The authors claims of minimal intelligence loss hold. Sorry it renders bad in mobile will fix it soon.

It feels great to have a local model ripping at these speeds. I now use Flash NeXT as an active agent managing part of the engine build process and let it do some coding on easier chores :)
