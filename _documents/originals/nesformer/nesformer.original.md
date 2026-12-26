# Show HN: A working Nintendo in ~1GB of Qwen weights

Hacker News, 2026-10-30. Posted by dbreunig. 298 points at the time of capture.

Link in the post: <https://github.com/dbreunig/nesformer>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> How do they know it's "working"?
>
> Did they test every possible input/output combination?

Doesn't work for all cartridges (I didn't run Opus that long, but it could keep going). Works with Super Mario.

But to answer your question, it's in the readme: <https://github.com/dbreunig/nesformer#how-it-was-checked>

### 2

A couple thoughts on the process here…

First off, Opus 5.5 built working weights and code with only two prompts:

1. Read this article and any relevant source code: <https://divagr.com/blog/qwenputer>. Then explore if you could emulate the chip and ram in a Nintendo Entertainment System (as people do today with FPGAs in MISTRs) using this technique. If so, what size model would you have to build and if you could use smaller faster ones, could you get it to be at the standard clockspeed.

It returned charts well illustrating any model would be _slow_. But it's still fun, so the second prompt was:

2. I think we should build it! Just for fun. It's okay if it's not fast. We want to be able to have the weights, and a cli to run them that we can point at a ROM.

Now while this was an _epic_ run by Opus (5.5 is a crazy capable model), this is a surprisingly well-structured challenge.

There is a long-lived and incredible community of classic gaming emulation work online for it to reference. And that community has created…conformance tests! Opus found them and built against one, that has >3k golden instructions: <https://github.com/christopherpow/nes-test-roms/blob/master/other/nestest.txt>

Also, there is the original Qwenputer repo that Opus used to drive the weight writing. That was essential.

But this is a great example of what these models can do with proper reference materials, great specs, conformance tests, and clear direction.

### 3

> I expected this to only simulate the CPU itself, but was surprised to find they actually simulate the RAM as well (contained in the model itself via the gated deltanet architecture).  So in my understanding, the CPU, ROM, and RAM are all handled internally by the model, and the only inputs after initialization are the controller events, wild.

This has the nice side benefit of letting the 1gb of weights compress down to ~3mb (since it’s mostly empty)

### 4

> Do you test every possible input/output combination on any CPU?
>
> No, because that would be impossible.
>
> You perform a series of more specific tests. In this case, it's "working" in so far as that Super Mario Bros. appears to be playable, for example.
>
> Does not mean that it behaves perfectly according to some spec, or identical to another CPU (like […]

This is a case where we basically did test it on everything! Because the emulation community maintains conformance tests with over 3k of golden instructions. (And this is why Opus was able to so effectively build it; it found the tests)
