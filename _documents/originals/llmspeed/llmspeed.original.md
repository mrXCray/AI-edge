# How fast will your local model feel?

Pick hardware and a model. Feel the real speed before you buy.

*Archive note: this is the top of the page at the time of capture, with the default choices of the interactive panel.*

- Conversation: Short chat, ~42 tok
- Hardware: NVIDIA RTX 4090 24GB
- Model: Llama 3.1 8B, Q4_K_M
- Speed: 86–129 tok/s
- TTFT: 0.31 s
- Source of the numbers: Measured

## Browse by hardware

- [NVIDIA RTX 3090 24GB](https://llmspeed.dev/hardware/rtx-3090/)
- [AMD Ryzen AI Max+ 395 128GB (Strix Halo)](https://llmspeed.dev/hardware/ryzen-ai-max-395-128gb/)
- [NVIDIA RTX 5090 32GB](https://llmspeed.dev/hardware/rtx-5090/)
- [AMD Radeon AI PRO R9700 32GB](https://llmspeed.dev/hardware/radeon-ai-pro-r9700/)
- [NVIDIA RTX 4090 24GB](https://llmspeed.dev/hardware/rtx-4090/)
- [Mac Studio M5 Ultra 256GB](https://llmspeed.dev/hardware/mac-studio-m5-ultra-256gb/)
- [MacBook Pro M5 Max 128GB](https://llmspeed.dev/hardware/m5-max-128gb/)
- [NVIDIA DGX Spark 128GB](https://llmspeed.dev/hardware/dgx-spark-128gb/)
- [NVIDIA RTX 5060 Ti 16GB](https://llmspeed.dev/hardware/rtx-5060-ti-16gb/)
- [NVIDIA RTX PRO 6000 96GB](https://llmspeed.dev/hardware/rtx-pro-6000-blackwell/)
- [Mac Studio M5 Ultra 512GB](https://llmspeed.dev/hardware/mac-studio-m5-ultra-512gb/)
- [NVIDIA Tesla V100 32GB](https://llmspeed.dev/hardware/tesla-v100-32gb/)
- [Intel Arc Pro B70 32GB](https://llmspeed.dev/hardware/arc-pro-b70/)
- [AMD RX 7900 XTX 24GB](https://llmspeed.dev/hardware/rx-7900-xtx/)
- [NVIDIA RTX 5070 Ti 16GB](https://llmspeed.dev/hardware/rtx-5070-ti/)
- [NVIDIA RTX Spark N1X 128GB (laptop)](https://llmspeed.dev/hardware/rtx-spark-n1x-128gb/)
- [AMD Ryzen AI Max+ PRO 495 192GB (Gorgon Halo)](https://llmspeed.dev/hardware/ryzen-ai-max-pro-495-192gb/)
- [NVIDIA RTX 3060 12GB](https://llmspeed.dev/hardware/rtx-3060/)
- [NVIDIA RTX 5080 16GB](https://llmspeed.dev/hardware/rtx-5080/)
- [Mac Studio M3 Ultra 512GB](https://llmspeed.dev/hardware/mac-studio-m3-ultra-512gb/)
- [Mac mini M5 Pro 64GB](https://llmspeed.dev/hardware/mac-mini-m5-pro-64gb/)
- [AMD Instinct MI50 32GB](https://llmspeed.dev/hardware/instinct-mi50-32gb/)
- [MacBook Pro M5 Pro 48GB](https://llmspeed.dev/hardware/m5-pro-48gb/)
- [Mac Studio M4 Max 128GB](https://llmspeed.dev/hardware/m4-max-128gb/)
- [AMD RX 9070 XT 16GB](https://llmspeed.dev/hardware/rx-9070-xt/)
- [AMD RX 7900 XT 20GB](https://llmspeed.dev/hardware/rx-7900-xt/)
- [CPU-only (Ryzen 9 9950X, 96GB DDR5)](https://llmspeed.dev/hardware/cpu-ryzen-9950x/)
- [MacBook M4 Pro 24GB](https://llmspeed.dev/hardware/m4-pro-24gb/)
- [H100 80GB (cloud)](https://llmspeed.dev/hardware/h100-80gb/)
- [H200 141GB (cloud)](https://llmspeed.dev/hardware/h200-141gb/)

## Browse by model

- [Qwen 3.6/3.8 27B](https://llmspeed.dev/models/qwen3.6-27b/)
- [Qwen 3.8 Flash-Next](https://llmspeed.dev/models/qwen3.8-flash-next/)
- [GLM-5.3 Flash](https://llmspeed.dev/models/glm-5.3-flash/)
- [Gemma 4 26B A4B](https://llmspeed.dev/models/gemma-4-26b-a4b/)
- [GPT-OSS 20B](https://llmspeed.dev/models/gpt-oss-20b/)
- [Qwen 3.5/3.6 35B A3B](https://llmspeed.dev/models/qwen3.6-35b-a3b/)
- [Gemma 4 31B](https://llmspeed.dev/models/gemma-4-31b/)
- [Qwen 3.5 9B](https://llmspeed.dev/models/qwen3.5-9b/)
- [DeepSeek V4 Flash](https://llmspeed.dev/models/deepseek-v4-flash/)
- [DeepSeek V4.1 Flash](https://llmspeed.dev/models/deepseek-v4.1-flash/)
- [GPT-OSS 120B](https://llmspeed.dev/models/gpt-oss-120b/)
- [Llama 3.1 8B](https://llmspeed.dev/models/llama-3.1-8b/)
- [Gemma 4 12B](https://llmspeed.dev/models/gemma-4-12b/)
- [GLM-5.3](https://llmspeed.dev/models/glm-5.3/)
- [Nemotron 3.5 Lightning 30B A3B](https://llmspeed.dev/models/nemotron-3.5-lightning-30b-a3b/)

Estimates for a short prompt on a single device. Measured numbers come from community benchmarks (r/LocalLLaMA, localscore.ai and more); others are derived from similar setups or projected from specs. [Open source on GitHub](https://github.com/nicorobinreal/llmspeed).

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=50127979> · “Show HN: Llmspeed – feel how fast a local LLM runs before you buy the hardware”, posted by albinstman · 331 points and 86 comments at the time of capture.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> I don't know what basis these numbers are estimated on, but my M2 Ultra 128GB runs almost twice as fast as what's reported for the M3 Ultra 512GB.
>
> I wished there was such a tool before picking my hardware, it's useful. But the estimates needs to be somewhat correct.

Thank you for the feedback. What model/quant did you test so I can look in it?

### 2

> Model list is a bit limited, and whole harness affects the speed, so the libs used in harness and their versions might be useful to show for each individual model setup.

I’ll look into adding harnesses. The benchmark sources usually don’t contain harness so the problem is limited data. What models would you like to see?

### 3

> For example you might add Strata & Qwen 3.8 Flash Next with some quantizations. Nowadays it is a go to selection and very sought after MoE model.

Qwen 3.8 flash next is already in the works and should be live soon.

### 4

> My take as well. The dual-3090 and dual-spark configs have an outsized voice in this conversation. I'd add pipeline parallelism vs tensor parallelism and in the case of TP setting your lanes and speeds per card.

Would love to have multi-gpu support eventually but it's a balance between whats popular and what actually has good quality benchmarks available. Multi-gpu numbers can also vary between setups

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 500 words. Names are omitted.*

### Reader 1

I feel like these types of benchmarks mostly test what the mainstream tells you is possible and or works. You rarely get to hear the different implementations of inference engines, different types of setups (e.g. hybrid ones or older hardware) and their pros and cons. Also it seems these were tested with very minimal token usage.

Currently on my 9 year old laptop with a GTX 1070 Max-Q 8GB vram, 16 gb ddr4 ram and i7 8750h. I am running a finetuned Qwen 3.5-35B-A3B (Tiel-Coder-35B-A3B-GGUF-MTP) with 4-bit quant on a llamacpp fork (Turboquant) with 131k context at around 16-19 tk/s and 350-500 tk/s prefil using Pi harness. It is amazing for writing scripts and doing medium coding tasks and summarizing text for me. After around 100k context it goes down to 9 tk/s but that is to be expected.

If you ever ask any frontier LLM or these types of benchmarks, they would probably say that the best model I can run on my system is a crappy 9B model or something, which is just completely false. So I really wonder how much more you can pull out from more powerful systems and much better open weight models.

### Reader 2

By running vllm at work I learned that you will usually outperform benchmarks which you will find on the internet. Mostly by running proper parameter tuning. So you get impressive numbers. Still in reality those numbers do not tell the whole truth. We found that real usage is more 60k-140k prompt with a few k of output for realistic agentic coding workloads. Most of the time that will give you half to a third of decode throughput vs the benchmark. It also becomes much more about cache aware routing and kv cache management (how to offload and restore). Because prefilling 60-140k will simply take too long for interactive work.

### Reader 3

It says 46 tok/sec for Qwen3.6-27b 4 bit on RTX5090, but I get 60-70 tok/sec on a small context like that (5 bit weights with 8 bit KV cache), although it does slow down to 40 tok/sec on large contexts. If I add ngram speculation, then it can increase to 100+ tok/sec on code.

There are many knobs to tweak to make it faster, which the site ignores.

### Reader 4

> I feel like these types of benchmarks mostly test what the mainstream tells you is possible and or works. You rarely get to hear the different implementations of inference engines, different types of setups (e.g. hybrid ones or older hardware) and their pros and cons. Also it seems these were tested with very minimal token usage.
>
> Currently on my 9 […]

It sounds great and I hope local LLM/AI will be more powerful and available even on old hardware.

I tried llama.cpp with offloading "all what could be" to my GPU (GTX 750 Ti 2 GB). I could run local Qwen2.5-Coder quite fast (I do not remember but something like 25-30 t/s). However this model generates bad code (I tried Python and JavaScript). So, for my setup it is better to chat with free ChatGPT and do copying-pasting between web chat and code editor.

Is it even worth for trying something on my GPU? What do you think?

And yes, I use Claude Code (Opus 5.5) and Codex in my job but for personal stuff I would prefer trying free solutions (it is the reason I tried local LLM). I do not want to buy subs, at leats for now.
