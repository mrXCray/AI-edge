# Show HN: My $300 embroidery machine needed a subscription, so I built my own app

Hacker News, 2026-11-12. Posted by simpsoka. 743 points at the time of capture.

Link in the post: <https://github.com/simpsoka/zigzag>

## Post

<https://x.com/simpsoka/status/2115254318161182876>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> very cool, thanks for sharing.
>
> what machine would you recommend to someone looking to get into this as a hobby?

I went with the Brother Skitch PP1. It's right around $300 on amazon. It has sub-par reviews, but I realized that most of those were because of the poorly built software and subscription fee. So far, it has worked really well for me! Edit: here is a video/image of a patch I made: <https://x.com/simpsoka/status/2115254318161182876>

### 2

> The readme does not specify which brand(s) or machine(s) are supported? It only mentions BT for communication? Is there then a kind of standard protoc?

It works with most machines and exports to a variety of formats. Most embroidery machines you connect a usb drive to. The specific machine I used, the Brother PP1, allows you to connect over bluetooth.

### 3

> In the past I've been really impressed by Brother products so I'm surprised to hear about their subscription model.
>
> What benefits (if any) does the subscription offer?

I think they didn't intend for the bluetooth protocol to be reverse engineered. The free version of the software you really can't do much (limited colors, tools). I believe they also have some clip-art that they make available with the subscription. It's pretty bad.

### 4

> I'm going to assume Claude did the heavy lifting here (because it's Q4 2026 and the odds are in my favor), so if I'm right: this is one of the best examples of the way LLMs can empower users to not only scratch all the itches, but demonstrate to anyone who stumbles by just how satisfying it can be to […]

ChatGPT, but close! You're right, I likely wouldn't have approached the project if I had to write it all by hand. But it was fairly easy with AI, and I was impressed with the results. The days of personalized software are here. I built it exactly to my spec - similar to Adobe suite, and with built in MCP support.

### 5

> We should kill subscription models with LLMs app by app (and possibly server by server) until hardware is sold as standalone hardware with no strings attached. I don't care if this slows down r&d or makes printers more expensive. Hardware vendors have abused the subscription model to a point that they can't be trusted with it.

I think they initially sold this machine at a loss because of the subscription, and now they sell it even lower because people really don't want their hardware locked into a subscription.

### 6

> I'll have to give this a try. Back when I was trying to do embroidery with my $300 machine, I found that Hatch was the only software that would consistently give me good results. The only problem was that Hatch (at the time) was over $1,000 USD. I am a hobbyist, I refuse to pay that much for a hobby […]

If you give it a try, let me know! Would love to see how it works for you.

### 7

> The Status section on the github page says:
>
> > Not yet run against a real Skitch.
>
> So it possibly doesn't work on anything.

Sorry, this needs to be updated. It does work, and works well. Here is a video: <https://x.com/simpsoka/status/2115254318161182876>

### 8

> i do think as a result of this we are going to see like...rolling api's built into hardware to force people to re-jailbreak whatever device.

Possibly, but people are persistent. Then you'll just see custom firmware, or a hardware drivers. AI makes all that much easier.

### 9

> Love to see it OP! I would love to try this out.
>
> I'm curious, how do you make sure that the embroidery files are valid of the file type (.exp) for example, and that B) things aren't done in such a way that cause the needle to break, stiches to overlap too much, etc etc that would otherwise harm a machine that reads the file?

Every format is written from the same list of stitch commands using byte layouts from pyembroidery. For machine safety, the defaults use standard densities and stitch lengths. There’s also a density map that shows where stitches pile up. If you give it a try and experience any problems, create a GH Issue and i'll look into it!

### 10

> The reverse engineering of the protocol was actually done with Claude Opus 4.8 last year. Source: me [0], but also noted in the source here and at least also in some separate file.
>
> [0] <https://github.com/jhbruhn/respira>

I also reverse engineered the protocol with PacketLogger, but it must've also looked at your code to verify. Very cool project!

### 11

> I actually went on a deep dive when I encountered this project a few weeks ago.
>
> It seems a lot of the magic comes from Respira (<https://github.com/jhbruhn/respira>), there were already open source softwares to avoid using the subscription app.
>
> Also the $300 price was probably secondhand/on sale because that machine is usually 499, not 300.
>
> Still a cool project, but […]

It's available for $303 right now on amazon. I also reverse engineered the protocol from scratch using PacketLogger. It looks like my agent also used Respira to verify the implementation. With that said, the entire app was built with AI.
