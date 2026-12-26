# Bare Metal Qwen

Hacker News, 2026-11-25. Posted by miohtama. 240 points and 61 comments at the time of capture.

Link in the post: <https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

It looks like this is one subproject in a larger exercise and the top-level README presents the benchmarks that peg this against a pure-assembly Linux ELF (also in this repo) and llama.cpp:

<https://github.com/alesha-pro/llm.asm/blob/main/README.md>

### Reader 2

For smaller models on scarce compute, this could be useful for optimizing speed. But for frontier models, the additional layer -- that is, Linux or other management tools to host it -- is incredibly minimal in terms of resource allocation relative to the resources used by the frontier model.

Apart from this, I really don't think there is a benefit or use case. Maybe an ASIC instead of a GPU would be more beneficial to LLMs in terms of efficiency.

### Reader 3

Please release a "OS.ASM" without AI :-) "A standalone bootable x86-64 operating system that runs directly on hardware or KVM with no Linux, no Windows, no C, no Rust, and no libc." Maybe have some basic tools like ssh/curl built in. This will be much more useful to everyone.

### Reader 4

I was just ruminating as a sort of joke on HN a couple of days ago that LLMs could in the near future be the “OS” in a sense, directly running on metal and launch other programs, perhaps even generate them from scratch on the fly. People weren’t very appreciative it seemed, but nice to see others have been going farther ahead with a similar thought process.

### Reader 5

we are also building similar bare metal os for inference/training, and with gpu support:

<https://github.com/yunwei37/modelos>

It can get much faster in cold starts, mutiple model, short request and small models (still optimizing)

No cuda, no linux, no process & filesystem & userspace

### Reader 6

Pretty cool as a concept, reminds me of the self-booting disks from back in the day.  Is there much use of a model this small without a harness and stuff to interact with tho?

### Reader 7

> 134.9 tok/s decode on QEMU KVM (AMD EPYC 7642, 16 vCPUs; 23.7 tok/s at 1 vCPU, 118.1 tok/s at 8 vCPUs, 136.6 tok/s peak) and 55.4 tok/s live on a 0 GB disk Proxmox VE VM (Intel Xeon E5-2670 v3, 12 cores).

Do I miss anything or the performance isn't that great for a 0.6 B model?

### Reader 8

If this works well, I could imagine this is how LLMs would be served in the data center. just need a network stack and some type of isolation?  I guess the isolation requires a hypervisor or OS of some sort and then we may be back into the same issue that we need an OS.

### Reader 9

Hrm, raw asm no libc/syscall dependencies... that means it can run in SMM ("ring negative 2"), and inject its binary into a hypervisor.

So now you can strap an LLM into your Blue Pill exploit <https://en.wikipedia.org/wiki/Blue_Pill_%28software%29>

Let's just hope this thing doesn't develop the urge to self-propagate.

### Reader 10

Well, I guess one way to remove an attack vector *is* just to not have syscalls.

edit: ...but also now I need to see which mode this is running in processor wise.
