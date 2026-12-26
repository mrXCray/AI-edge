# Run Qwen 3.8 Flash Next (125B) on consumer hardware (RTX 4090) at 100T/s

Hacker News, 2026-10-04. Posted by snehesht. 940 points and 420 comments at the time of capture.

Link in the post: <https://github.com/Niko1221/Strata>

## Comments by the person who posted the link

*Archive note: only the comments of the person who posted the link are kept, in chronological order. This person is not known to be the author of the project. Other people's names are omitted.*

### 1

I tried it and it worked surprisingly well. On my machine (Nvidia 4090, 128GB DDR5, Ryzen 7950x3d) I'm getting 124 tokens per sec, thought to share it here.

<https://huggingface.co/Qwen/Qwen3.8-Flash-Next>

### 2

> Qwen 3.8 flash next is way better than 27B. It's so good I dont even use claude anymore

Yeah I agree, I'm running it with Pi didn't notice much difference compared to lower tier models and the speed, of course.

### 3

> > Set up Strata on this PC for me: <https://github.com/Niko1221/Strata> - follow docs/AI_SETUP.md in that repository.
>
> And I thought piping to bash was bad

Yeah, I was surprised at first then had to dig through setup.py and setup.sh files to figure out.

### 4

> Lol, sure, if you quant it to hell (Q2) it'll go real fast...
>
> They even link to a Q1 quant (Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF) with half the experts ripped out. The idea is it'll go much faster and supposedly benches to not-terrible results. But the problem is you can't rely on it for real world long-horizon coding because that's where reasoning comes in, […]

You're right but for simple use cases its useful. Someone pointed to ds4 + qwen3.8 with Q4_K will try that out.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 1300 words. Names are omitted.*

### Reader 1

I'm a little skeptical of going below 4-bit quants due to the potential for significant degradation in quality. I'm running 4-bit quants on an RTX Pro 6000 rented for approximately $1/hour and getting about 1.2 million tokens out and 40 million tokens in per hour with caching. The quality of 4-bit quant is good enough for difficult but well-scoped coding tasks. Here is the inference stack I am using: <https://www.reddit.com/r/BlackwellPerformance/s/FrKwk3GoDK>

### Reader 2

I've just tested Strata on a simple 50 image vision benchmark. The task is to output the exact coordinates of a requested object. The result via Strata had a median error distance of 154.8 pixels, avg of 168.8. Running the exact same GGUF and vision adapter weights on llama.cpp gives me a median error of 46.5, avg 81.4.

To put that into perspective, here are some more numbers from other models via llama.cpp:

Median/Average

Qwen 3.5 9B BF16: 46.5 / 193.3

Qwen 3.6 35B Q4 K XL: 38.4 / 76.4

Qwen 3.5 122B Q3 K M: 32.9 / 68.6

The difference in vision performance is as large as the jump from a 9B model to a 35B model. All tests were performed at temp=0.

I have done no further testing, as these results line up perfectly with my expectations.

### Reader 3

I've been working on support for this model in ds4 on the RTX 6000 pro - it's been really great for my use cases. The ds4 q4 quant performs a lot better than other similar sizes that I've seen.

Using the Q4 quant on an RTX 6000 Pro Workstation Edition at 450 watts:

```
  Code: prefill 1,251 tok/s decode 255.26 tok/s
  Prose: prefill 1,251 tok/s decode 198.78 tok/s
```

Most important for me, I can run 4 concurrent streams at 400+ tok/s.

<https://github.com/fairfieldt/ds4>

### Reader 4

This is game changing. My R9700 32GB is now smarter and about 2x faster than using Qwen-3.8-27B. About 60 t/s when combined with my 96GB of DDR4. My motherboard limits me to PCIe Gen3 so that is likely a bottleneck.

For the Nix inclined:
<https://github.com/cjdell/nixos-config/blob/main/hosts/zen3-nixos/ai/strata.nix>

Even got it running on the iGPU of a GMKTec M6 Ryzen 6600H at reasonable speed (10 t/s). Fast enough to leave it with a prompt before I go to bed and wake up to a solution.

### Reader 5

LLM threads the world over are spammed with Strata links, it remains to be seen how much of the breathless hype remains standing once the honeymoon period is over. I've tried it but so far I have not seen anything that overly impressed me in terms of accuracy, though the speed is definitely there. I'm sure there are applications for LLMs where the quality of the answers is less important but I don't have any of those. YMMV.

### Reader 6

More great work on local model but you’re still losing a lot. Down to 2 bit quantization and the coder model throws away half the MoE experts. In a world where anything is better than nothing, this is a net win. But we have a way to go still.

### Reader 7

Just don't try concurrent requests. It's not fun. It does not seem to process in parallel at all. Instead, I'd see it swap contexts out frequently. Inefficient AF. Makes sense if you consider that each turn between two trying-to-run-in-parallel requests would activate different experts, requiring different parts of the model to be loaded to service different requests.

Maybe there's some whackadoodle way to only use a portion of the VRAM for experts for one request and another portion for experts for the other such that requests could actually run parallel instead of concurrently?

EDIT: I'm wrong! It already can do this with the parallel argument.

However, a few days ago, the dev(s now?) added swapping contexts to and from RAM.

Also, from my above, I don't see wh

### Reader 8

I wonder if a higher Qwen3.8-27b quant could beat or match these lower < 16/24/48/64G Qwen3.8-Flash Next quants given similar quality.

What speed are you willing the sacrifice to debug/program for more complex jobs faster?

Then there are also these quants;
<https://huggingface.co/IsValorum/Qwen3.8-35B-A3B-Distill-MLX-APEX-NanoPlus-Abliterated>

### Reader 9

Currently I am running llama-cpp with `Qwen3.8-Flash-Next-UD-IQ3_XXS` on an old ryzen 8845HS with 96G of ram (and no dedicated graphics card) at 7tk/s and ~60tk/s filling, max ~120K context window.

Surprisingly useful as long as you can leave it running a couple of hours at the very least.

While huge models will still be better I think the general availability of RAM might be the downfall of AI companies.

### Reader 10

There are so many AI generated inference engine for local models now, each of them are generally narrower but they are all faster than llama.cpp. Maybe llama.cpp needs to rethink their strategies...

### Reader 11

I don't get it. It's file size is about 6 times larger than 27B model for the same quant, but the performance improvement is hardly 10% across all benchmarks, according the metrics on it's hf page. Why should one devote so much more hardware for so little benefit?

### Reader 12

If you can splurge for the 40GB+ memory it needs, this genuinely seems like a usability upgrade to 27B while meeting/exceeding capability. I was able to get this to complete each of the 3 easy deepswe exercises I threw at it (on q2!). 27B really struggles on deepswe on my 7900XTX GPU -- thinks too much, and slows down a good chunk as context builds. More usage needed!

### Reader 13

I tried "write binary tree in rust and ensure it compiles with rustc" using the coder model with their chat it didn't produce the correct output and their chat can't call tools. Then with opencode it went on thinking loop until it exhausted the thinking budget.

4090 16gb, 96 gb RAM.

But I like this overall approach of neutering experts and loading them from ssd to make the model run in low VRAM systems.

### Reader 14

Pretty impressive so far, but needs more testing.

It is more useful than Qwen3.8:27b (which is already quite good) and runs faster on my 7900 XTX / 64 GB DDR4 system.

Local LLM is getting more exciting every day!

### Reader 15

> I tried it and it worked surprisingly well. On my machine (Nvidia 4090, 128GB DDR5, Ryzen 7950x3d) I'm getting 124 tokens per sec, thought to share it here.
>
> <https://huggingface.co/Qwen/Qwen3.8-Flash-Next>

Coder version with 30t/sec on a Ryzen 3600x with 48GB of RAM with a nvidia 3080.

This is not a very fast desktop. Memory speed is around 2000mhz only. My SSD is some of the worst SSD I've seen and 3080 had its days of glory.

I still have code, chromium, librewolf and many other programs running. I have video streams running while I also watch tv and many times youtube videos.

I use it with the browser that has a great dashboard and with hermes agent and that it really makes this amazing.Only change I made is to set thinking to low.

This is a coding model. Any other task, I still use Ornith 1.5 35B that throws 20t/sec and Laguna.XS-2.0.

### Reader 16

> Q2 quantization. Not interested.

All of these projects targeting low spec systems and "100 tok/s" are the same 2 bit quant without much else. Conveniently none of them include any mention of accuracy in their published numbers. 4 bit is the floor.

### Reader 17

> How much VRAM on your 3080? I've got an early 10gb model. I've been thinking of exploring local coding models, but everyone seems to use much better GPUs than I have access to. Yours is one of the first I've seen with maybe similar hardware on some level.

Yes, 3080 with 10GB, forgot to mention that.

Mine is at the moment writting some cpp code for some SBOM tests.

I have loads of terminals open. Librewolf, Chromium and you know how this crap likes ram, I have also a vm with 4gb of ram running and doing stuff while I wait for the results but hey, while I wrote this the program is done. Wow! That was 29.x tokens per second most of the time.

Oh I will run some other tests with hermes now because hermes is amazing too.

### Reader 18

> It's interesting though that Q4 seems to be enough, is there a reason that 4 bit floats are good enough for inference?

Is Qwen 3.8 at Q4 good enough?

I tried to run 3.5 27b Q4 on what local hardware i had (only 8 Gb) and i was very disappointed. 3.8 wouldn't have fit in my VRAM and i wasn't in the mood to leave it overnight at slow speeds so I didn't try.

### Reader 19

> Q2 quantization. Not interested.

You can run IQ3_XXS, IQ3_S, and IQ4_XS too. I've switched to IQ3_XXS and am running at 60 t/s on Strata vs the 21 t/s I was getting in llama.cpp. Better outputs too.

### Reader 20

> I've been working on support for this model in ds4 on the RTX 6000 pro - it's been really great for my use cases. The ds4 q4 quant performs a lot better than other similar sizes that I've seen.
>
> Using the Q4 quant on an RTX 6000 Pro Workstation Edition at 450 watts:
>
> [code]
>
> Most important for me, I can run 4 concurrent streams at 400+ tok/s.
>
> <https://github.com/fairfieldt/ds4>

Those prefill numbers don’t seem right for Qwen Flash Next. I get 3,000 tok/sec on a DGX Spark and that’s got a lot less raw compute than the 6000 Pro.
