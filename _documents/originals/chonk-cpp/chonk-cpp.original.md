# Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)

Hacker News, 2026-12-18. Posted by V3sr. 424 points at the time of capture.

Link in the post: <https://github.com/V3sr/chonk.cpp>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

One of the more interesting results I got was going from 62.95 to 69.64 tok/s with exactly the same 11,064 GPU cache misses and identical 256 output tokens. I just started the PCIe transfers for the routed experts earlier, while the GPU was still running the mixer. Same amount of data to move, less time spent waiting for it.

The GGUF is 49.72 GiB. I quantized the dense trunk to Q8_0 and left all 56 routed expert tensors in Mistral's native MXFP4. The experts take up 44.6 GiB of pinned system RAM, with 12.2 GiB cached on the GPU. Peak VRAM usage was 21.88 GiB on my 3090. The rest of the machine is a 9950X3D2 with 64 GB of DDR5 running Windows 11.

On a short Python prompt, stock llama.cpp with static offload gave me 28.00 tok/s cold. I got 93.09 cold and 99.41 warm with chonk.cpp. The 107.92 in the title is median decode across three runs with a repeated 4K passage, 128 generated tokens, -c 16384 and Q8_0 KV. On WikiText-2 (32x512), perplexity was 5.7456 (+0.17% vs official BF16-MXFP4), with 0.00211 mean KLD and 98.125% top-1 agreement.

Prefill is where I'd still like to improve things. With MTP-2 enabled and -ub 512, I get 576 tok/s, so you're waiting about seven seconds for a fresh 4K prompt. With drafts off and -ub 8192, I get 1,618 tok/s. I've started upstreaming the changes in <https://github.com/ggml-org/llama.cpp/pull/35101>. Has anyone tried double-buffering expert transfers during prefill on a 24 GB card? I'm curious whether the overlap is worth giving up some of the expert cache for the second buffer.

### 2

> It would be if the output would degrade badly (like with those 1-bit DS4.1 quants people run on potato PCs), but ~0.002 mean KLD against BF16 proper doesn’t look bad at all (given the huge tps), although I wonder how benchmaxxed that number is.

No imatrix or calibration. I left the MXFP4 experts alone and used Q8_0 for the trunk and KV. On WikiText-2 (32x512), I got 0.00211 mean KLD, +0.17% PPL and 98.125% top-1 agreement vs BF16-MXFP4.

As noted above, the 107.92 tok/s was after a repeated 4K passage. At -c 16384 the short Python prompt got 93.1 cold and 99.4 warm vs 28 cold on stock. All three cold runs matched the BF16 MTP-1 draft run token for token.

Next up is more varied prose, uncapped LiveCodeBench v6 and Terminal-Bench.

### 3

> I've been using Qwen3.8 and Inkling-2-Mini(Q4) and feeling like they offer good coding experience within my 24GB VRAM budget.
>
> But, they definitely get far fewer tg/s than this!
>
> Is Mistral 5 Nano worth trying?
>
> According to benchmarks it offers vision multimedia projection support and offloading MoE to system RAM, so this looks really interesting, but I wonder what real world experience is like?

I'd give it a shot if you have 64 GB of RAM. The native MXFP4 experts take 44.6 GiB of pinned RAM, so at 32 GB you'd need smaller expert quants.

It feels way snappier than dense models on 24 GB. I got 93 tok/s cold on Python and 108 after a repeated passage, though fresh 4K prefill takes about 7s with MTP-2. I haven't tried vision in chonk.cpp yet. I'm comparing it with Qwen on uncapped LiveCodeBench v6 and Terminal-Bench next.

### 4

I pushed v1.1. At 32K on my 3090, prefill went from 412.51 to 1,625.37 tok/s and decode from 67.63 to 79.33 tok/s.
Both runs used Q8_0 and MTP-2. The prompt repeats a paragraph and a Python function with changing record numbers.
On Q6_K I got 1,605 tok/s for 4K of mixed prose cycling through 12 paragraphs.
<https://github.com/V3sr/chonk.cpp>
