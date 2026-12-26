# Block Anthropic traffic from your websites

Hacker News, 2026-12-20. Posted by ashbreaker. 1661 points and 656 comments at the time of capture.

Link in the post: <https://github.com/LEXUGE/robotic>

## Comments by the person who posted the link

*Archive note: only the comments of the person who posted the link are kept, in chronological order. This person is not known to be the author of the project. Other people's names are omitted.*

### 1

For the reason, it’s pretty much explained in the Why section of <https://github.com/the-shop/mitnc>

### 2

> What is the reason for recent the anthropic hate? I completely get the llm hate, but why anthropic specifically?

On December 18, 2026, Anthropic announced (Expanding our safeguards on AI research) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities — while keeping its own internal research models uncapped.

Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 1100 words. Names are omitted.*

### Reader 1

Hello!

(Full disclosure: I am the author. No AI used to create this post. No AI used to create AI-drop.)

Or use AI-drop (GPL) and block all misbehaving crawlers.
<https://rocketgit.com/user/catalinux/ai-drop>

Presentation:
<https://rocketgit.com/user/catalinux/ai-drop/artefacts/download/docs/pre1.pdf>

### Reader 2

I have a few human-invisible broken links on my page, and a fail2ban rule to block and client that requests too many 404 pages. And another rule to permablock anyone who triggers the first rule a few times. No idea how well this works against AI scrapers, but it used to keep many other scrapers away...

### Reader 3

For posterity, this is the list of IPs (data/ips.txt):

```
  34.152.124.140/32
  34.153.21.190/32
  34.162.27.34/32
  34.162.86.102/32
  34.162.90.102/32
  34.162.111.78/32
  34.162.153.71/32
  34.162.191.81/32
  34.162.230.222/32
  34.162.244.71/32
  34.186.252.4/32
  136.79.143.251/32
  136.83.20.215/32
  153.61.208.0/20
  160.79.104.0/21
  209.249.57.0/24
  216.73.216.0/22
  2607:6bc0::/48
  2607:6bc0:11::/48
```

Most of which is already available at:

<https://claude.com/crawling/bots.json>

<https://platform.claude.com/docs/en/api/ip-addresses>

And the list of ASNs:

```
  ASN     Name           Observed At           Prefixes
  ------  -------------  --------------------  --------------------------------------------------
  4167    AP-2440-4167   2026-12-19T16:00:00Z
  60808   AP-2440-60808  2026-12-19T16:00:00Z  209.249.57.0/24
  399358  ANTHROPIC      2026-12-19T16:00:00Z  160.79.104.0/23, 2607:6bc0::/48, 2607:6bc0:11::/48
  400243  ANTHROPIC-2    2026-12-19T16:00:00Z
  401551  ANTHROPIC-3    2026-12-19T16:00:00Z
```

Which is also already available at:

<https://rdap.arin.net/registry/entity/AP-2440>

### Reader 4

I’m considering only publishing half of a post and plan to put the crux behind a “I’m human” button.

I know it won’t be perfect but it’s killing me that these companies keep stealing my content for profit.

I need to do something to become motivated to write again, because with the way things are right now, I don’t see the point.

### Reader 5

The better strategy to cripple Anthropic would be to add NO-ANTHROPIC MIT licenses to all our projects, and we should do the equivalent for websites.

Just put a big license on the website that Anthropic can in no way reuse, retransmit or process the content found on this site.

Then just sue it if it does.

### Reader 6

Why do you want to make your content harder to find? LLMs are also great for those with accessibility issues.

Search engines suck due to abuse of SEO and content farms, LLMs are the best way right now of searching the web.

I can either search for something and have to go through 10 pages to find what I need or get an LLM to find it in seconds.

### Reader 7

One of the things I hate about AI is how it's made the Web objectively worse in so many ways. You can't just go to a website anymore. You briefly go through one of those Cloudfare human verifications. If you click too much you get an "I am not a robot" CAPTCHA.

But what's really bad is that I've started to notice sites will *completely* restrict access via VPN or outside the country and I'm afraid this is only going to get worse. I've asked a couple and yes, the answer is AI traffic. No just the scraping by Anthropic, OpenAI, etc but also just agents who get tasks like "find me any good deals on this site" and they crawl the whole thing.

I'm reminded of Stack Overflow intentionally blocking search engine scrapers years ago [1] because they found that some (/cough Yahoo /cough) did a whole bunch of scraping and produced almost zero traffic. Google has generally been a good actor here (eg by respecting robots.txt). This is where we are with AI scrapers and agents: almost none of them produce value for the site so they're going to get restricted by many and that's going to affect people.

I honestly don't know what we do about this.

[1]: <https://stackoverflow.blog/2024/07/30/how-stack-overflow-fends-off-scraping-bots/>

### Reader 8

Hello!

I am very sorry!
I am NOT the author of Lexuge.
I am NOT the original poster.
Rereading my comment I understand now why people thought that I am the original poster.
I am the author of AI-drop project.

I appologize. It was not my intent to steal the thunder from @ashbreaker.

I am sorry.

### Reader 9

While I can't say anything about the bots that use old browser user agents, Claude is pretty good about using their claimed agent string, and they do honour robots.txt...

I'd be more on board if this was targeted at the bots coming from Singapore and China...

### Reader 10

Yeah for us trying to run a business thats just not possible sadly. They need to read and index and we do as much as possible to be in their llms

### Reader 11

I get that folks are feeling dislocated by AI, but I need the opposite. Increasingly I use AI to search / surf the internet for me. If my AI can't see your site I'm never even going to know it's there.

Content providers - looking at you BBC, Guardian, etc - are trying to monetise their data, but they're shooting themselves in the foot.

### Reader 12

It would be fun to set up community websites and block the frontier chat sessions but allow through search engines (that don't force LLM summaries). It would kinda create a shadow internet of people who engage vs passive users of LLMs.

### Reader 13

If all you're serving is HTTP(S) traffic, this can just as easily just be e.g. deny blocks in nginx.conf or equivalent (though you should consider using the geo module if you have a much longer list).

### Reader 14

I’m about to cancel prime because Amazon blocks my agents. It’s quickly getting to the point where if something is blocked for ChaptGPT or Claude it doesn’t exist to me.

### Reader 15

> I get that folks are feeling dislocated by AI, but I need the opposite. Increasingly I use AI to search / surf the internet for me. If my AI can't see your site I'm never even going to know it's there.
>
> Content providers - looking at you BBC, Guardian, etc - are trying to monetise their data, but they're shooting themselves in the foot.

If you use AI to digest news then the news site gets no hits, no chance to monetize anything.

Like I hate news sites already, I use ad block, I'll never pay to read the news. However even I'm not blind to the problem here. A site like BBC existing only so AI can scrape it for you to read a summarized version of isn't sustainable.

### Reader 16

> I think you are fighting an uphill battle. There must be better ways than implementing a solution where nobody wins.

Just the fact that we have these days with constant anti ANT news on HN may send a signal.

I just cancelled my account citing some sources I got from here, and mentioned their AI de-democraticizing efforts as the reason.

### Reader 17

> I get that folks are feeling dislocated by AI, but I need the opposite. Increasingly I use AI to search / surf the internet for me. If my AI can't see your site I'm never even going to know it's there.
>
> Content providers - looking at you BBC, Guardian, etc - are trying to monetise their data, but they're shooting themselves in the foot.

> Increasingly I use AI to search / surf the internet for me

And how this benefits BBC, Guardian, etc?

It seems that the only viable business model for content providers is to post propaganda for AI to chew and spit to AI readers, and get paid by political groups.

### Reader 18

> That’s a feature. I get that it is massively convenient to you, but it directly contributes to the death of the worldwide web.
>
> Why am I working hard to build and maintain a website if you only interact with it indirectly through your chatbot? At this point I should just block LLMs, and leave the site up for the people […]

I think you've actually done this by accident - the sitemap on your website is malformed. URLs in the <loc> tags should be fully qualified, including protocol and domain, not just relative. The reference from the robots.txt to the sitemap should also be the full URL. More details on the sitemap protocol page:

<https://www.sitemaps.org/protocol.html#locdef>

I have a tiny personal search engine for the Small Web, just for my own use and with a web browser I built for myself. My indexer just rejected the site because the sitemap is malformed.

Love the hidden comment at the top of the index page though. Irony is that LLMs are the ones who would most get to enjoy it, if they read a page as raw HTML.
