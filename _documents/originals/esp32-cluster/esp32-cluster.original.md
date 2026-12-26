# ESP32S3 cluster running 1.58-bit (BitNet) Language model

Hacker News, 2026-09-28. Posted by nkko. 150 points and 30 comments at the time of capture.

Link in the post: <https://github.com/Low-Zi-Hong/ESP32s3-LLM-Cluster>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

This is something I've been fantasizing about for long.

Let's say we took Rust, a language that makes parallelization easier than others (as it helps you avoid some common footguns). How difficult would it be to have a massively parallel computer system made out of many tiny, simple microcontroller-like chips? Let's say we picked many little Risc-V's. Surely this would be an interesting experiment (though I'm not sure whether it'd make economic sense or not...)

### Reader 2

haha … this is precisely the kind of project that <https://bil-lang.org> is aimed at: Go for parallel (ie in this case pipeline processing).

don’t get too excited until we get the TinyGo backend built though ;-)

### Reader 3

I'm curious how this would handle grammar checking on a basic word processor. Or maybe generate worlds for small text based games. I have no idea what the capabilities are of a cluster like this.

### Reader 4

Seriously though, what are the low cost chips that *can* usefully run LLMs?  Is a Mac Mini the lowest we can go?  Are there iGPUs on mini-itx that can do it, or are there dedicated AI chips that one could turn into a pi HAT?
