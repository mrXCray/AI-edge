# OpenTPU – An open-source AI accelerator, developed by AI

Hacker News, 2026-10-06. Posted by fsbonetto. 348 points at the time of capture.

Link in the post: <https://github.com/FeSens/openTPU>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

After using AI to develop risc-v CPU cores, the same technique was used for developing openTPU. An open source AI inference engine. It's able to run most of the modern models like Qwen 3.5, Gemma 4, and many others. The TPU started able to produce only a few tokens per second and trough a recursive self improvement loop got to 80+ tok/sec on the smallers models.

### 2

> This seems to be running on an FPGA board that costs ~$300? Anyone know more about the hardware?

Its a datacenter decommissioned board, really popular among hobbyists.

For a TPU focused on inference the name of the game is memory bandwidth. How much of the available bandwidth you can extract for as little logic/area/power as you can.

### 3

> Really dumb question from a software guy. Why aren't the labs burning their frontier models into chips already? Seems like the performance gains and cost per request would be worth it. That said, I understand neither the economics nor the physical challenges to doing this.

The bottleneck, for inference at least, is memory bandwidth. And that you can't make any faster by making it specific to your model.

So companies try to maximize the memory bandwidth they can get, balancing tradeoffs of power/area/programability of their chip. Right now they feel like the economy on power/area is not worth the decrease in programability/flexibility.

### 4

> Yeah, and what about FPGA? Which was the same interim state when Bitcoin went GPU -> FPGA -> custom chip fab?

GPUs are faster, but you can't make your own arch on GPUs. FPGAs offer you that possibility. Said that... There are a few beasty FPGAs used in crypto mining coming my way... I expect that OpenTPU will be able to run frontier models with those.

### 5

> I know FPGAs are more expensive than GPUs, but are they fast enough to justify the extra cost?

They are more like a way to proving the architecture of the accelerator before committing 100's of millions into a custom ASIC with TSMC

### 6

> I suspect an AI could design a purpose-built FPGA-like replacement that would be, for its purpose, significantly more effective than the current general-purpose FPGAs.

It could have a small improvement on power consumption, but the current design can already achieve 90% of the maximum theoretical speed of this hardware without giving up programability/flexibility

### 7

> Even dumber question: What is new or novel about this openTPU?

First opensource arch that can do modern LLMs, while maximizing the potential of its hardware;
First opensource TPU build by a recursive improvement loop...

It's upcoming second generation could run the inference of the models that are being used to improve it...

### 8

> Opened the RTL, looked at the floating point math, learned that apparently you don't need correct floating point operations for LLMs, closed the page.

Indeed there are some bugs/"non standard behavior" regarding very small or very big floating point values. All of those where proven harmless for LLM inference. Thanks for pointing out the bug. If you caught something outside of that, please point that out so I can fix it ;)

### 9

> > All of those where proven harmless for LLM inference.
>
> Could you share link(s) to those proof(s)?

Yup, the tests already compare to a CPU hugginsface implementation, but I'm working on making running and verifying the results of those tests easier and more available. Also, working on fixing those bugs and make the code more reliable now that the underling hardware has been saturated (memory bound)

### 10

> Thanks.  But that wasn't my question.  For this part, how is the performance?  State of the art?  Better?  Or worse?

It's at 80~90% the max perf it can achieve on this hardware... Which is DDR3 speeds. I'm working on getting FPGA's with DDR4 and HBM2 next.

### 11

> this looks like a start, however, you really need to focus on what OpenAI already did with Jalapeno. [0].  If you could make a true open source inference chip, GPU not CPU based, it would make a real difference and reduce the costs of buying these chip from your design.
>
> [0] <https://openai.com/index/jalapeno-first-results/>

It's not CPU based... What do you mean?

### 12

> This is the smallest unit of a typical AI ASIC, for example Google's TPU would have several dozen more compute units inside of it per chip.
>
> In essence this is the simplest unit of an entire AI chip. The more complicated units of AI ASICS are actually the periphery, especially around PCIe and Ethernet and the sub-systems that link many […]

Yeah thats true, chip to chip communication and KV cache management is make or break for an AI ASIC.
