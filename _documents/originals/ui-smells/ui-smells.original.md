# LLM UI smells and how to avoid them

Hacker News, 2026-12-06. Posted by supermatt. 1168 points and 369 comments at the time of capture.

Link in the post: <https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 1500 words. Names are omitted.*

### Reader 1

"Author" here. I didn't submit this to HN and never intended it to be shared on the front page. Certainly not how I would write anything I was trying to share broadly. This is intended entirely as a gist to point an agent at when it has generated a slop UI. The quote came from me all caps typing about what one of my professors would say in film school. I saw this on the front page and am mortified people are reading it like anything other than a quick gist to throw at an agent.

### Reader 2

> The exact same sickness has infected AI-generated software.

I'm not sure that AI is the only cause of this, even if it is exacerbating the trend. Apple have been doing this presumably from *human* direction for a while.

> In UI/UX design, visual flourish and layout exist solely to orient the user, communicate state, and reduce cognitive friction.

This seems like a fundamental principle of UI/UX that isn't understood. The modern interpretation of UX does seem to be that 'We must give the User an Experience (that they will remember)', while to me the ideal UX is the opposite: a User must rarely Experience anything. If I'm consciously *experiencing the interface*, it's probably in the way.

### Reader 3

I always imagined it like this: If you prompt an agent to "build me good and professional looking thing x" you basically get the most average thing that matches that description. Essentially the embedding vector in the middle of the cluster.

But that doesn't mean you have to settle for that. Your job as the creactive person is to push that embedding vector to the corners of the cluster. So it is not just good looking, but also unique (and hopefully useful). You do that by iterating with the agent and bring in your own taste and ideas until you are happy with the result.

It's a bit like working with a super capable person that has zero own taste and is missing a bit that spark of creativity that makes others go "holy shit ...".

### Reader 4

I get it but the whole bit about the camera in cinema isn’t the best analogy. There are most definitely valid reasons for panning without following a moving object.

It can be expository: the scene begins focused on a bookshelf in the main character’s bedroom, slowly the camera pans across, allowing the audience to take in the book titles, revealing qualities about the character…

It can be used for dramatic effect: the scene begins zoomed in on a gun on the ground, with a weird tapping sound ringing out. Why is this here? Did somebody get shot? What is that tapping…? The camera pans to the side, revealing a body. Ah ha, so someone was shot… or did they shoot themself? And what is that tapping…?? The pan smoothly continues further, revealing a person hurriedly typing on a laptop. Ah ha! So that’s what the tapping is! But why are they typing so fast? And are they the murderer…?

And most importantly, it can simply be artistic: we see a tight shot of a portion of a painting of ocean waves. The sounds of a thunderstorm and waves crashing are heard as the camera pans across the length of the painting, allowing us to take in the way the painter has used their brushstrokes, thickness of the paint, colors and lighting, to convey the emotion of the storm…

Film is an art form; it does not exist to be practical and utilitarian the way that (most) user interfaces do.

### Reader 5

It’s good, and I’ll probably link LLMs to the article as a “beware of doing these” guidance.

But the article missed the single biggest annoyance I have with AI UI: captions and subheads that explain the obvious, or, worse, which explain what the UI *isn’t* doing.

“Product mix, sorted by revenue” above a table that has a revenue column that’s clearly in descending order.

“Competitive landscape, using company logos instead of names” above a scatterplot that places logos on two axes.

### Reader 6

Take or leave pangram AI flagging, but it does mark it as 100% AI generated [0]. That being said, I did actually find this a good read, and while I would have maybe appreciated a disclosure given the subject matter, it was still helpful, and I'll likely refer some of my coworkers to this.

[0] <https://www.pangram.com/history/d08532d1-89f9-4f50-a8e0-2c1592c3b29f?ucc=dJXmWpDi4KA&utm_source=pangram_share&utm_medium=copy_link>

### Reader 7

The best solution is to start with no design at all. Just like how the web looked like in the early 90s. Focus on the content first and minimze prose as much as possible. Remember, less is more! Once that's down, find a standard UI framework and replace HTML elements with components where possible.

If you need evidence for this, just look at how HackerNews is designed.

### Reader 8

…an article about UI in a text file with no images? No thanks. I couldn’t even get through 5% of this. Additionally the vocabulary you use assumes the reader knows about UI design, making it inaccessible to the people who most need to read it.

### Reader 9

I care an unreasonable amount about every pixel of the products i build but i disagree with the idea that every visual element needs to serve a functional purpose. How a product feels matters just as much as how it works. removing everything decorative doesn't magically give you good design, taste is still required

### Reader 10

I have always thought AI-generated UIs have an “uncanny valley” nature to them. It’s probably some combination of the things mentioned in this article that my untrained eye picks up on but I don’t know how to describe it

### Reader 11

The most important point is that AI doesn’t understand your UI from a human user’s perspective. The only way to fix this is to relentlessly dogfood your UI. That’s a slog if you one shot everything so break it down and walk through each feature/path.

### Reader 12

Actually true, especially the "Smell 6: Emoji & Icon Over-Decoration" part. I noticed this too, if you ask a LLM to create a LinkedIn article, or even to write something simple - its full of emoji's. Also keywords like "Gamechanging", "Amazing", "Faster than ..." are usually a good indicator.

### Reader 13

Just asked for an Artifact in Claude and noticed this prompting scrolling by after it triggered the official Anthropic skill/MCP:

> ## Avoid the generic looks

> Without a direction from the user, do not fall back on: warm cream with a serif display and a terracotta accent; near-black with one acid-green accent; a purple-to-blue gradient hero; Inter or Space Grotesk as the safe face; emoji as section markers; everything centered; the same rounded card everywhere. When the user asks for one of these, follow them.

Remarkably similar to some of the guidance here!

### Reader 14

I searched around for who that top quote is from, but couldn’t find exact match. If you ever put a quote, put attribution.

Best guess: Screenwriter Craig Mazin, creator of Chernobyl, expressed a similar sentiment on a podcast, so I’m assuming that was the inspiration?

### Reader 15

> I agree. I realized this when my partner spent 30 minutes last weekend trying to walk her mother through navigating her grocery store app so she should change her order from delivery to pickup. It would've been much easier if she should just talk to the app and say "Hey, I placed a delivery order but want to do pickup. […]

Yeah this is how I use most online tools' UIs now. I don't have to remember which menu the setting I need to update is buried in, I just instruct an agent and it uses its CLI to achieve it. It's 100% an improvement.

### Reader 16

> > I think bespoke UIs are probably going to go away for many LOB apps, replaced by MCP + operator agent. The way the spec is shaping up, it no longer makes sense to ask users to learn your UI instead of providing access to the system of record
>
> I beg people bitten by AI to talk to a living breathing human outside of their bubble.

I used to spend every day in VS Code and the terminal.

Now I spend every day in a chat interface with plugins (Paseo).

People used to spend their day in multiple portals and apps and SAP and Salesforce etc.  It's not hard to see that they will end up spending their time in a chat interface with bespoke UIs that fit their workflow and mental scaffolding for how they move and process data.

### Reader 17

> "Author" here. I didn't submit this to HN and never intended it to be shared on the front page. Certainly not how I would write anything I was trying to share broadly. This is intended entirely as a gist to point an agent at when it has generated a slop UI. The quote came from me all caps typing about […]

> The quote came from me all caps typing about what one of my professors would say in film school.

I found some of my old VHS tapes from back in high school when I got to borrow a VHS "portapack" camera and recorder.

Damn me, so many unmotivated zooms and pans.

I can see that over time I was learning what worked and what didn't, at least in part with advice from my dad, and that I should start and at least end on something, and pivot my zooms. There's clear signs that my technique was improving over time, and I was getting things like an establishing shot then a close up to show you the point of interest then a mid to show the general scene.

But I wish I'd read that quote some nearly 40 or so years ago...
