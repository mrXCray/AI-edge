# No Slop UI

## I’ve outsourced my nagging.

“Put the owner next to the release. Keep the filters. Show me the phone version.”
I kept asking my coding agents for the same fixes, so I wrote a skill for Claude Code and Codex.

## Find the blocked release and its owner

[Try before](https://no-slop-ui.dev/queue.html?before) [Try after](https://no-slop-ui.dev/queue.html)

![A row for each release, with status and owner together. Audit log export is blocked and belongs to Maya Chen.](../../../_media/no-slop-ui/after-1280.png)
![The first draft uses most of the viewport for a headline and three summary numbers.](../../../_media/no-slop-ui/before-1280.png)

At 1280 × 800 the cards show three complete releases. The one you need is fifth. The table fits all eight. On a phone, [tap a row](https://no-slop-ui.dev/queue.html) to read the review note.

[What Hacker News caught →](https://no-slop-ui.dev/hn-feedback/)

## Why I wrote the skill

I want to spend my time deciding how the app should work. Once I’ve explained that a failed request and an empty list need different messages, I’d like my next agent to know that too.

The [instructions](https://github.com/LeoStehlik/no-slop-ui/blob/master/SKILL.md) work on a first draft or an existing screen. These examples include my edits. The [blind comparison](https://no-slop-ui.dev/comparisons/taste-skill/) shows what two skills produced in a single pass.

## Try the prompt

```
Which release is blocked, who owns it and what’s holding it up? Show me how to find out in the current UI. Keep what works, including the filters. Make the smallest change that puts the answer in view on desktop. On a phone, keep the owner and status together and let me tap for details. Show me both versions with the same data at 1280 × 800 and 390 × 820.
```

[How I’d review a screen with Claude Code or Codex →](https://no-slop-ui.dev/fix-ai-generated-ui/)

## [How we compare](https://no-slop-ui.dev/comparisons/)

I gave two skills the same shift planner. Try finding the shift that needs cover before you reveal which skill produced each layout.

[Compare No Slop UI and Taste Skill →](https://no-slop-ui.dev/comparisons/taste-skill/)

## Install No Slop UI

Read the [instructions](https://github.com/LeoStehlik/no-slop-ui/blob/master/SKILL.md) or use the [review checklist](https://github.com/LeoStehlik/no-slop-ui/blob/master/examples/review-checklist.md).

Codex, Claude Code and other skills.sh agents

Requires Node.js 22.20 or newer. Run in your project directory.

```
npx skills@1.10.1 add https://github.com/LeoStehlik/no-slop-ui --skill no-slop-ui
```

[View on skills.sh](https://www.skills.sh/leostehlik/no-slop-ui/no-slop-ui)

OpenClaw

```
openclaw skills install @leostehlik/no-slop-ui
```

[View on ClawHub](https://clawhub.ai/leostehlik/skills/no-slop-ui)

## Where I’ve used it

I use [WrenLore](https://wrenlore.com/demo/?ref=no-slop-ui) to share project notes with my agents. In the editor I want the page I’m writing to get most of the space. On a mining dashboard I want to see the numbers straight away.

[![WrenLore wiki editor with page navigation and a document open](../../../_media/no-slop-ui/wiki.jpg)Try the WrenLore wiki ↗](https://wrenlore.com/demo/?ref=no-slop-ui)
[![DoubleMint pool dashboard with network, hashrate and block data](../../../_media/no-slop-ui/pool.png)Open the DoubleMint dashboard ↗](https://pool.derogold.online/)

[Read the design notes on GitHub →](https://github.com/LeoStehlik/no-slop-ui/blob/master/examples/recent-work.md)

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=50865101> · 224 points and 146 comments at the time of capture.

## Post

My frustration with sloppy UIs done by (mostly) by ai agents I use, but also by myself because I'm anything but a great UI designer, led me to create this skill. What it does exactly you can see in the slider example before/after we've built to showcase the capabilities. I'd appreciate a comment or feedback what you think of this. Cheers! Leo.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Cheers Leo i just had a look and i will def be pointing my agents at this to take it for a test soon!
>
> Bean

cheers bud, any trouble, or anything that's worth improving, give me a shout. Leo

### 2

> I've never ended up with a purple looking slop site, without any special effort. Possibly because I've never tried to one shot a design, and also I like using daisyUI themes which are good starting points

I've plumbed the coss ui for this one. This little thing started say March / April this year when you wanted a dashboard and it would be horrible-looking slop. It improved over the months. Then adding themes/libraries came later. This one is probably aimed for folks like myself, I'm not great at design, I know roughly how I want it to look, but can't really do it myself - and at least want to have it decent :)

### 3

> I used to de-slop UI's by setting border-radius: 0px !important project-wise.

Add box-shadow: new !important and you've got my entire competitive moat! :)))

### 4

> For professional software I usually just tell my agent to make the program look like software for Windows 95. Then, as a second request, I have them apply a modern theme, such as KDE Plasma's Breeze. This makes it look "professional" enough that even people in suits are satisfied with it.

now I'm curious... going to try this too. I usually tell my agent look at how this or that looks, and let's aim for similar layout / structure or style ... but have never used the windows 95 analogy, lol! and not to forget, cheers for sharing this tip!

### 5

> Im going to give you a golden advice on using LLMs to build UI: ask the agent to use a design system thats already done: shadcn or IBM Carbon or anything else. 
> Then before asking it to build anything with it: ask it to build user stories. After you review and correct - its time to build and I assure you - you will be imprssed.

from my experience: asking a non-deterministic system to build UI, whatever you give it in terms of instructions, three different inputs, regardless of user stories, use cases, workflows ... it will build 3 times different thing. The no-slop-ui only started to really make sense as a skill when I said there "use this library" so that he has access to reusable building blocks... then sometimes I say to him, build you tools , so that you can do a factory-like design ... repeatable building blocks ... that brought me to consistency more than anything else.

btw. this skill does not use shadcn, it references cost ui, but of course, can be adapted to anyone's liking...

### 6

> Ooh this makes me happy. I spend a lot of time dictating ux when working with LLMs and happy to see that the "after" bears a lot more resemblance to my work than the "before".
>
> I've never been a designer and can't stand getting into the weeds with CSS or honestly having to write anything more complicated than html 3 […]

cheers for your post bud, it's basically same here on my end. I can't stand CSS, tried so many times, I can't stand trying to align blocks this way or that way. When I had to write a simple website, I still do <p> / <br> and probably in a non-conform way for today's standards ... and 110% a python helper script together with a little skill that references a design template/library like this one is coss ui centric ... you can say in your version of this skill to use anything else to your liking ...
any trouble with using it, let me know!

### 7

> Both demo pages look quite sloppy to me.

then it looks like I've built a slop intensity slider haha :) Ok, on a serious note, what would you change first? :)

### 8

> Does this differ significantly from what tasteskill.dev does? There are always many skills that aim to do the same thing and it's hard to tell which one is the right choice for a project.

Honestly, I've had no idea. Quick check tells me there is a considerable overlap. I'll dig into it and may add a section on the page on how it compares. Thanks for the heads up!

### 9

> You realize you just gave up a trillion dollars?

feeling generous today. my 50th birthday approaching in a few days, so why not :-)

### 10

> The problem with using a tool like this is that i don't have any real internal style to guide the end result. to my eyes, many views are attractive until i integrate it into my pages...then it looks like garbage in my eyes. i am patiently waiting for a UI tool that says "I got you bro, this looks good"

What I find useful is to give the agent maybe 2-3 pages I like for reference, ask it to review against the one I'm building, so I won't need to articulate the design style ... (where I'd be lost anyway).

### 11

> Last week a list of UI slop tells appeared on Hacker News (<https://news.ycombinator.com/item?id=50783703>) where the creator mentioned it is extremely effective if given to an agent as rules to follow (not explicitly a skill), so I tweaked it a bit to make it more objective. For my own UI design tasks, I then asked Opus 5.5 (as it is a […]

could you post me a heads up on that writeup when you've got it published? I'd be interested to read, cheers!

### 12

> forwarding this comment to <https://www.mayachen.me/>

while you're at it, could you ask her what she thinks of the UI? I'm getting mixed reviews here :)

### 13

> For that extra human touch *{ box-sizing: content-box !important } does the trick

hah, horizontal scaling ... that's on my roadmap next :)

### 14

> I’ll be honest, I’m looking at the before and after and not really seeing where the slop ends.
>
> You can get some non sloppy results with hand holding but this isn’t it.

ok, two votes here if including the other "agree" commenter for renaming the slider before and still before ... 
On a serious note, what does the hand-holding typically involve for you, I'd be genuinely interested.

### 15

> “No Slop” but every bit of the copy on this site seems to be AI slop?

turns in, I need two skills, but I've only built one so far. Clearly forgot to say agent to use human writing skill for building the website :)

### 16

> If I ignore the palette, I'm struggling to get which one is slop.
>
> Conclusion: I felt like I saw 2 slops.

I was rather counting on you not to ignore the palette :)))

### 17

> It still shows signs of slop. Why does it say "8 open releases" when right below it there's the number 8 again?
>
> Or why is there the same item in the list displayed on the right side?
>
> Slop is not just the color purple. It's anything that's there on the UI for no reason.

fair point, force of habit. 
Seriously though, if nothing else then quite possibly "Slop is not just the colour purple" is the best takeaway from this whole thread.

### 18

> > Slop is not just the color purple.
>
> Even without reference to the particular purple page in question, I like this as a general pithy truism.
>
> I would say what most people call *slop* is any artifact that primarily originates from the operator lacking sufficient taste to make plausible what would have never even come to fruition before the capabilities […]

aye, runs out I did need an editor and by the sounds of it, I've got about 30 of them here on hacker news :)
I do get your point though.

### 19

> This still looks like slop. The word is a bit harsh so don't take that to mean it isn't an improvement.
>
> If I'm trying to build a UI and I think it looks like slop, I tell the LLM it looks like slop. Of course it agrees with me because no LLM has ever not.
>
> Given the feedback, however, it […]

I was going to start my reply to you "You're absolutely right" :), but then you've made that somewhat difficult for me now :)
Frankly, looking at some of the afters with fresh eyes and reading feedback here, I reckon a few of them could do with another (few?) rounds of de-slopping themselves!

### 20

> it’s weird because the UI copy on this marketing page itself is about as heavily slopped as it gets. makes the whole thing kinda hard to trust.

Fair. I asked my agent to build the website ... as this only sat on my GitHub gaining some traction, and thought, maybe this deserves to see the world through a dedicated mini-site. Clearly should have spent more time writing or at least editing the copy myself.

There's a certain iron in having to be told that on the launch day of a project called no-slop-ui :)

### 21

> :shrug: I tweaked one app I made to some exact design language I wanted and then had Claude express that in some human-readable html that I then reference from all other projects.

not sure I've got this one right ... you've quintessentially had Claude reverse-engineer your own design into a reusable HTML style guide? Do you then give that HTML as a reference when starting a new project?

sidenote, I saw a repo quite a few months ago that I wanted to have a closer look at from JCodesMore called ai website cloner template ... but that was basically a REA for Websites with intention to recreate it as a whole ... though that was not an intention here...

### 22

> Comparisons between three approaches:
>
> 1. Vanilla model
>
> 2. Model + No Slop UI skill
>
> 3. Model + linen (my product, which uses image models to design before handing it to an agent)
>
> Ice cream shop: <https://linen.ai/site/astra-6-3-no-slop-comparison?view=no-slop-ui>
>
> Space datacenter page: <https://linen.ai/site/neon-no-slop-comparison?view=no-slop-ui>
>
> Wine sommelier: <https://linen.ai/site/opus-5-5-no-slop-comparison?view=no-slop-ui>
>
> (note that I didn't instruct these to make a mobile variant for those on mobile)
>
> Thoughts: I […]

ohh, this one got me thinking! And firstly, genuinely thank you for taking time to run these comparisons. Looking at your examples and revisiting some of my own befores and afters, I think you've identified a weakness in the approach. It is considerably easier to express what a bad design is that it is to articulate what makes a good design. 
I've spend a fair amount of time teaching the agent what to remove, perhaps it would make sense to spend more time teaching what to put back. Fair point on the older vs. recent models, the origins of this skill and underlying utilities go back some 6 months ago where we lived in a different world.

"Starting with an image model first" approach it for me the one thing I've learned that did not even cross my mind, so seriously thanks for that!

Lastly, I love your vanilla ice cream design and prefer it much more to no-slop-ui ... It's illustrated landscape, the typography, that rather nostalgic feel, it has its character!

### 23

> Can you explain why someone would use this?
>
> Telling LLMs what you want your UI to look like is as easy as a couple of sentences.
>
> I don't understand why you'd try to make some kind of change like this after the fact. Or why you'd need a separate skill to do it.
>
> What am I missing?

idk you're probably not missing anything. I reckon if you know exactly what you want and can articulate it in a couple of sentences, then I'd say you're in a pretty good position.

In my case, I found myself repeatedly correcting the same things across different projects, models and agents. At one point I thought, why do I have to still have those conversations on repeat with my agents? So I started collecting those corrections, design preferences and review criteria, with aim to make it reusable. You can use it when building or prototyping an idea from scratch. The before/after comparison here ... I was simply looking for a convenient way of demonstrating what it does. 
Quintessentially, I've outsourced my nagging :) Maybe that's a better explanation of this whole thing than the sloppy copy of my own website! :)

### 24

> It takes a lot of chutzpah to call something *explicitly made for LLMs* "no slop". Not sure whether I should be annoyed or impressed.

Why choose buddy? You can be both. I'm rather hoping for "impressively annoying" :)))

### 25

> I cant scroll past the slider without it jumpscaring me. Did that not happen for you when you tested the phone version?

You caught me. Tested the phone layout, but missed the rather important bit with the slider. Fixed and deployed now. Thanks for catching that!

### 26

> My current annoyance about AIUI is when headers have questions in them.
>
> > Which release is blocked, and who owns it?
> > Who do I ask about the blocked review?
>
> I just got to your website. I don't know anything or have any context. I don't know the answer to any of these questions. Just tell me what I"m supposed […]

aye I've just checked it. Merely 11 out of 37 headings on my website are questions. I was going to ask you what you'd suggest instead, but somehow I can see you've already answered that one! :)))

### 27

> > asking a non-deterministic system to build UI, whatever you give it in terms of instructions, three different inputs, regardless of user stories, use cases, workflows ... it will build 3 times different thing
>
> I’d say if you’re asking it to build UI from scratch you probably want N different things. It only makes sense to do that if your […]

I agree with you, enterprise is a different beast. We made an application once, and we reuse the same backend architecture + frontend design across variations of those apps/software products.

I see direction here for no-slop-ui, explore and extend, the former for starting from scratch, the latter for extending existing application.

I'd still like to have a collection of do and dont's rules like this skill, for that quite a few things are just a way not having have to repeat it to agents over and over again.

### 28

> In my experience, if you only give it a few sentences, the result will have a lot of telltale signs of AI slop, and it's usually the same few things. I've also had to make my own UI guidelines over time, and they're pretty similar to this skill.
>
> Basically everything mentioned in the skill is something that looks bad to […]

Thank you, your comments summarises the idea behind this skill spot-on. A collection of "do and dont's for agent, so that I don't have to repeat the same stuff all over again, and as a bonus there is a simple template/predefined library.

And of course, I can see from quite a few folks giving feedback here on "why you need this" or "it's still slop", yeah it's a moving target, not a silver bullet,...

I can see from your comment you're experiencing similar things in your work too.

### 29

> I've mostly built SaaS-style UIs instead of landing pages, and mostly with smaller models (Terra usually), and one of my instructions is to always generate images first before doing any bigger UI work.
>
> It works sooo much better than generating UI directly, especially if I want to pick one of multiple possible directions.

cheers for sharing this, genuinely! I mentioned before elsewhere, the idea "start with an image model" is probably my most valuable take-away, well, in addition to all the feedback I can route into improving this little skill.

### 30

> Wondering if Claude will do the same if you add a rule telling it to, by default, create UIs that look like peak 2014 Web 2.0 Bootstrap aesthetic

I bet would work even referencing in the skill directly ... use 2014-style Bootstrap instead of coss ui (which is what this skill references to)

### 31

> You: "Hey Claude, use this no-slop skill."
>
> Your users: "Hey Claude, rewrite this software so it looks cooler."

ahh great. Recurring revenue when I come to it to build this as an enterprise offering! Will sell both skills :)

### 32

> You can give [<https://github.com/blue-idea/liorui>](<https://github.com/blue-idea/liorui>) a try. It directly generates UIs for React, Next.js, and React Native projects. You may consider it if it aligns with your technical solution.

cheers for pointing me at this, I've had a quick glance and what caught my eye it supports importing external skills. Wondered whether I could run No Slop UI inside LiorUI. Have you tried anything similar?

Also quite interested in the style extraction bit, as that's something that came up elsewhere in this discussion today.

### 33

> I'm sorry if this sounds too sarcastic, and this is not targetting this page per se, but are we sending prompts to gazillion dollar SOTA models so we can have default symfony template admin ui ?

It's worse that that! I had to write a skill to get it to do that :)))))

### 34

> No offense, but these still look like slop. Once you generate 100s of these screens you will notice the repeating mistakes.

None taken! Sounds like you've already done the research for my next release! Fancy helping me improve the skill? It's opensource, contributors welcome! :)

### 35

> Yours is genuinely better. Well done.

Having said that, I preferred the vanilla one myself, but I think we can both agree on who came third! :)

### 36

> The website looks totally like Slop UI though.

At this rate I'm going to have to make the website the "before" example :)
What would you change first?

### 37

> The fact that no one else in this thread has brought this up is telling. AI will never fail to slather random copy all over the place. It excels at injecting useless verbiage into every nook and cranny that looks like it could potentially have text in it.
>
> These are things that nobody would put in a UI, and yet […]

I've been thinking about your comment for the past one or so hours. Particularly the Bita bout falling into the trap of trying to improve something that shouldn't have existed in the first place...
I think I'm going to introduce a deletion pass into the skill. Before attempting to improve an element, ask what the user would lose if we simply deleted it.

Also, I was tempted to start each paragraph of this response with a short bold heading :)))

### 38

> The irony of the no-slop-UI page being slop UI...performance art, maybe.

It's a piece of interactive performance art. I put up a website and the HN audience gradually redesigns it in the comments :))))

### 39

> > It's illustrated landscape, the typography, that rather nostalgic feel, it has its character!
>
> One recommendation if you're looking for something that has a unique look, feed in a look that's antithetical to the nature of the thing you're trying to make. IE for the ice cream shop, the prompt included to make it inspired by satellite photos of terrain. […]

Satellite imagery for an ice cream shop, this got me thinking. I'm a photographer and when visualising portraits or working with abstract motives, I work with mood, composition, light, scenery, that "I want this to feel like..." 
I've never made that connection with apps/systems/websites design.

Now that you mentioned this example, it just clicked.

That said, in follow up iterations with my agent, I quite often lose some of the good ideas from previous iterations, does this happen when working with an image model first? I've got Qwen-image locally, I guess that's another rabbit hole to explore.

I see what is the missing piece in the skill itself, and in my thinking is the vision, visualisation, the visual exploration. Possibly a one skill/workflow with vision/visualisation brief, art direction, visual exploration, refining ... all of it with an image model ... and having no-slop-ui then adhering the model to the guardrails.

### 40

> There is that middle dot again!
>
> <https://news.ycombinator.com/item?id=50861784>

ah, I can see that now, and once you see it, you can't unsee it. 
They are the equivalent of emdashes in text! :)

Another one added to the skill to avoid!

### 41

> AI generated interfaces tend to have many similarities. You have to be a seasoned designer to guide the AI to DRAFT your ideas and go in to make things "human" and amazing. Fix visual hierarchy yourself and setup your own color palettes. Might be tedious but worth the effort. Great work!

Thanks bud, unfortunately, I'm missing one rather important dependency here. A seasoned designer. Hence the skill, which is still far far away from a seasoned designer, but as we say "every little helps" :)

### 42

> does it support building native macOS components?

it could, when you give it the reference for it, and examples.

### 43

> I used this skill on a small project with Qwen4 A3B. I found the default UI Qwen made wasn't terrible but this skill did help clean it up - specifically, fixed some low contrast choices, standardized spacing, and switched to system fonts. Small details but it made a difference.

Thank you so much for this feedback. I built it exactly for these situations like you described.

And yeah we could repeat to various models what our vision of the UI is, what to do / what not to do all over again instead, on repeat.

I know it’s basic, I know it’s not perfect, I know lots of folks here would bash it down based on the simple minisite demo which is far from perfect too, and I know with UI design we have to go much further ... but still the way you used it and it helped your Qwen4 to polish the default UI up is why I wanted this in the first place.

Hope it helped! Feel free to experiment, add or remove stuff to this skill and if you find anything useful, let me know, or simply open a PR on github, maybe we find a way to make the skill even better!

### 44

> You can import skills using a link, a local folder, or a ZIP file.

thanks, will have a look at some point soon!

### 45

> Which models were used in the demo UI? Looks several months old relative to the frontier.

the demo minisite for skill itself (the sliders on top) were quickly put together on Friday/Saturday with gpt-6.3 Astra, but were based on UI examples generated by older models throughout 2026. The screenshots below of Wrenlore is a Confluence-inspiried UI (the screeshot doesn’t make it justice) and the DoubleMint Dashboard screenshot is probably gpt-5.6 via codex which was my main driver for the past few months. In a nutshell, yes, this is a snapshot of a moving target.

Next, I want to show what we build with / without the skill for some of our applicaiton UIs recently to demostrate it properly. That might take me a few weeks to prepare.

### 46

> Some time back, I saw Impeccable Style,[1] inspiring me to build an internal tool for a large enterprise company. It is already used by two pretty big projects and almost all of the new prototypes and demos are built with it. It has the base styling and then variations of permutations and combinations that it can go on and on. […]

tried impeccable before. Built no-slop-ui to work for my workflows. 
There is not one size fits all tool that will work for everyone. 
As many here pointed, you need to know what you want, have the vision, then the tool can help, one better, one worse. What works for me, does not mean it works for you. I wish all other projects in this space the best, sure many might be better than mine, altought still not be the right fit for mine or someone else’s specific use case.
