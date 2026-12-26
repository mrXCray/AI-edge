# Jailbroken PS5s can now run local AI models at over 100+ tokens per second — fork of PS5LM goes native, hijacks the CPU, and accesses the GPU and more RAM

[News](https://www.tomshardware.com/news)

By
[Jhet Borja](https://www.tomshardware.com/author/jhet-borja)

Published
16 October 2026

You can even chat with the LLM remotely from other devices.

![One Year of Xbox Series X and PS5](https://cdn.mos.cms.futurecdn.net/p6RKS3uArE9EvG6rNBgPYb.jpg)

(Image credit: Tom's Hardware)

- [Facebook](https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fwww.tomshardware.com%2Fvideo-games%2Fplaystation%2Fjailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram)
- [X](https://twitter.com/intent/tweet?text=Jailbroken+PS5s+can+now+run+local+AI+models+at+over+100%2B+tokens+per+second+%E2%80%94+fork+of+PS5LM+goes+native%2C+hijacks+the+CPU%2C+and+accesses+the+GPU+and+more+RAM&url=https%3A%2F%2Fwww.tomshardware.com%2Fvideo-games%2Fplaystation%2Fjailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram)
- [Whatsapp](whatsapp://send?text=Jailbroken+PS5s+can+now+run+local+AI+models+at+over+100%2B+tokens+per+second+%E2%80%94+fork+of+PS5LM+goes+native%2C+hijacks+the+CPU%2C+and+accesses+the+GPU+and+more+RAM+https%3A%2F%2Fwww.tomshardware.com%2Fvideo-games%2Fplaystation%2Fjailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram?fwa)
- [Reddit](https://www.reddit.com/submit?url=https%3A%2F%2Fwww.tomshardware.com%2Fvideo-games%2Fplaystation%2Fjailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram&title=Jailbroken+PS5s+can+now+run+local+AI+models+at+over+100%2B+tokens+per+second+%E2%80%94+fork+of+PS5LM+goes+native%2C+hijacks+the+CPU%2C+and+accesses+the+GPU+and+more+RAM)
- [Pinterest](https://pinterest.com/pin/create/button/?url=https%3A%2F%2Fwww.tomshardware.com%2Fvideo-games%2Fplaystation%2Fjailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram&media=https%3A%2F%2Fcdn.mos.cms.futurecdn.net%2Fp6RKS3uArE9EvG6rNBgPYb.jpg)
- [Flipboard](https://share.flipboard.com/bookmarklet/popout?title=Jailbroken+PS5s+can+now+run+local+AI+models+at+over+100%2B+tokens+per+second+%E2%80%94+fork+of+PS5LM+goes+native%2C+hijacks+the+CPU%2C+and+accesses+the+GPU+and+more+RAM&url=https%3A%2F%2Fwww.tomshardware.com%2Fvideo-games%2Fplaystation%2Fjailbroken-ps5s-can-now-run-local-ai-models-at-over-100-tokens-per-second-fork-of-ps5lm-goes-native-and-accesses-gpu-and-more-ram)
- Email
- [Instagram](https://www.instagram.com/toms.hardware)

Share this article

1

Join the conversation

[Follow us](https://google.com/preferences/source?q=tomshardware.com)

Add us as a preferred source on Google

Subscribe to our newsletter

The list of things a jailbroken PS5 can do gets longer, as Reddit user [u/AdIllustrious7246](https://www.reddit.com/r/LocalLLM/comments/1x4y61f/qwen_27b_at_20_toks_on_a_jailbroken_ps5s_gpu_i/?solution=c3d3908e4d46c3ebc3d3908e4d46c3eb&js_challenge=1&jsc_token=2824be10929bdc604753c70a67a1c3312b5cc064082b51d1e87953636ef0ce31&jsc_orig_r=) posted his fork of PS5LM, a llama.cpp port on the PS5 to run AI LLMs locally, with a massive improvement, allowing PS5LM to run natively on the PS5 and utilize the GPU to run bigger AI models such as Qwen3.8-27B at 20 tokens per second.

GitHub user cobanov posted their [unofficial port of llama.cpp on Reddit](https://www.reddit.com/r/ps5homebrew/comments/1wvbjwn/unofficial_llamacpp_port_for_ps5_in_progress_run/?share_id=hDmQKbd2fHFAWZLn8EefG&utm_content=share_button&utm_medium=web3x&utm_name=web3xcss&utm_source=share&utm_term=1) 14 days ago to enable jailbroken PS5s to run AI chat models locally and offline. cobanov’s version, according to u/AdIllustrious7246, runs as a payload on the CPU, limiting it to 6 GiB of memory. Running it as a payload is basically hijacking the CPU, inserting the LLM into its instructions alongside the home screen and system services; however, RAM access is limited to about 6.25 GiB because holding more would freeze the home screen. cobanov did this just to get the llama.cpp running as soon as possible, but eventually wanted to utilize the GPU so it could run larger models; however, it seems that u/AdIllustrious7246 beat him to it with his fork.

> [Qwen 27B at ~20 tok/s on a jailbroken PS5's GPU. I forked PS5LM and turned it into a native app](https://www.reddit.com/r/LocalLLM/comments/1x4y61f/qwen_27b_at_20_toks_on_a_jailbroken_ps5s_gpu_i)
>
> from [r/LocalLLM](https://www.reddit.com/r/LocalLLM)

u/AdIllustrious7246 utilized PS5_Vulkan, a port of the RADV graphics driver that allows instructions to be sent to the PS5 GPU. Normally, the PS5 GPU would be locked down and cannot be accessed like a PC GPU, despite being an AMD GPU. PS5_Vulkan is one of the projects that made plenty of homebrew projects possible by opening up what could be done on the GPU, including making it run LLMs.

Latest Videos FromTom's Hardware

Watch full video here:

Now that llama.cpp runs natively on the PS5, fully utilizing the GPU and opening up more RAM to be used, u/AdIllustrious7246 was able to run a 27B parameter model on it at 20 tokens per second, and smaller models like Gemma 4 E4B and Llama 3.2 3B at 61 and 124 tokens per second, respectively. Previously, the large 6.8 GiB LLM would make the system freeze and crash due to the CPU bottleneck, but GPUs are much better at processing LLMs, which is why GPU and RAM prices are insane these days.

Running it on the GPU allowed for much faster token output, and running natively allowed it to use more RAM, up to 11.4 GiB, according to u/AdIllustrious7246. Not only did the developer run the app natively, but they also gave it a dashboard, showing useful data such as live token-per-second generation, GPU and CPU use, power draw, temperatures, and how the memory splits between the model and KV cache. They also made it work with llama.cpp’s web UI, allowing users to chat with the LLM from other local devices using a browser.

While this is an impressive feat, allowing the PS5 to run as an AI assistant when it’s not used for gaming, commenters are getting flashbacks to the crypto mining GPU crisis. This is unlikely, however, as we already have an ongoing GPU and RAM crisis thanks to the demands of large AI data centers, and the PS5 doesn’t exactly have the fastest GPU or the most RAM.
