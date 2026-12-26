# MIT + NO CLAUDE License (MITNC-1.0)

Hacker News, 2026-12-19. Posted by grej. 2163 points and 549 comments at the time of capture.

Link in the post: <https://github.com/the-shop/mitnc>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 1400 words. Names are omitted.*

### Reader 1

Related ongoing threads. Are there others?

*Tell HN: Opus 5.5 refuses to work on any "biology-adjacent" code* - <https://news.ycombinator.com/item?id=50968353>

*Anthropic is becoming one of the greatest threats to scientific freedom* - <https://news.ycombinator.com/item?id=50965083>

*Expanding our safeguards on AI research* - <https://news.ycombinator.com/item?id=50960304>

### Reader 2

I understand this may not be legally useful. As some other comments have suggested.

Sometimes I think these things exist not to be useful but as a statement.

Obviously this is similar to Douglas Crockford's line "The Software shall be used for Good, not Evil" to the standard MIT License for his software. Except this one is more explicit.

### Reader 3

This is explicitly incompatible with the OSI definition of Open Source licenses (<https://opensource.org/osd>).

> 5. No Discrimination Against Persons or Groups

> The license must not discriminate against any person or group of persons.

> 6. No Discrimination Against Fields of Endeavor

> The license must not restrict anyone from making use of the program in a specific field of endeavor. For example, it may not restrict the program from being used in a business, or from being used for genetic research.

I have seen many efforts along these lines intended to reflect various moral notions of who are the "good guys" and the "bad guys" and to try to restrict the "bad guys" from using the code. Of course, nothing prevents you from attempting to set and enforce those conditions on your work; but they are *not* "open source" and you do the world a disservice by trying to muddy the waters.

### Reader 4

There is a reason I make my work mostly AGPL, specifically so these companies can't unilaterally consume the work without some option for users to get the code.  And, it has the benefit of a dual license for true commercial licenses.

### Reader 5

Tangent in this weird new world- do licenses really matter anymore? If I can have my agent read a repo, understand how it works, and have it write a scratch implementation, does that new code have to comply with the license? Do I have to instruct the agent to write it with enough differences so that it doesn't fall under the license? How different would it have to be?

### Reader 6

> Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT.

The paragraph actually says

> The license must not discriminate against any person or group of persons.

Which would ban discriminating against anthropic (legal person) and its employees (actual people), but would that ban discrimination against AIs?

### Reader 7

<https://nagisanzenin.github.io/mitnc-pulse/#overview>

I made this site to keep track of new MITNC repos as well as migrated to MITNC repos

Over 550 GitHub repositories adopted the MITNC license in under 17 hours (<https://news.ycombinator.com/item?id=50974034>)

### Reader 8

Probably not legally enforceable in any realistic way, but nice to be able to make intentions clear at least. Has someone written an equivalent for any for-profit company using it for training?

### Reader 9

I appreciate the idea and all suggestions here in comments but look at what happened to authors before. They had something totally closed and they got scraps anyway. Training of models, for open weight or not, from for profit or not, is marching forward with no regard for the law and consequences.

### Reader 10

If this guy wants to make a public political statement about Anthropic and their increasingly monopolistic behavior, I have a much better idea for him:

He would be much better off promoting an open-source, peer to peer (à-la bittorrent) distillation framework where each legitimate (paying) user of OpenAI or Anthropic or Gemini indistinguishably uses the AI to do real work *intermingled* with tiny distillation probes that are being reported back to the shared p2p distillation framework.

That'd solve the problem of closed-weight models in a hurry.

### Reader 11

Cloudflare, Google, Microsoft, Nvidia to name a few all allow and have contracts with Anthropic for it's developers to use Claude.

Are they really going to restrict the models for all those companies too? If Mythos tells us anything, likely not, it'll be companies with the cash that get access to these tools at their full power.

### Reader 12

A truer license would be: "MIT for personal and small-to-mid companies (not affiliated with or owned by other entities)". After all competition, and hence a level power distribution field, is what keeps power abuse in check.

Or just AGPL: for the people, by the people.

### Reader 13

Is anyone else interested in setting up a Discord to work on open models? Probably with a similar license for entry, excluding labs?

Maybe the localLLM reddit community has something? What's out there? I feel like a collective effort could make a difference here. We've got pretty amazing open base models now.

I've been dabbling in macOS inference with good results, and want to also learn about fine-tuning my own models, etc.

### Reader 14

This initiative has now been added to the new project AnthropicToZero (<https://anthropictozero.org/>), which is a collective effort that harnesses Anthropic's own self-identified risks from its IPO S-1 to drive its market cap to zero

### Reader 15

The road to hell is paved with good intentions, as the old saying goes.

This license is too narrow in scope, since it wouldn't clearly apply to any other individual or organization who might behave similarly in the future. It also leverages the MIT identity mark without permission (afaik), which seems to violate the spirit of what prompted someone to create this license.

I understand the rage that fuels all the upvotes and comments. Let's try a different path through these dark woods.

### Reader 16

I think there should be a modified (A)GPL which covers training and inference.

For training, incorporation into a model implies that the model itself is the source including its training archive, weights and source code which should be distributed even for a cloud hosted model.

For inference, prompts, the model weights and initialisation parameters should be considered source and have similar viral effect.

### Reader 17

> Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted

Why are they limiting it to AI R&D? Are they OK with it if I take their code and use it to build something great for internal use and only release a limited version of that to the public (or don't release it to the public at all) as long if it isn't related to AI research?

### Reader 18

This it not MIT plus something because this is less than MIT. The author is an asshole for trying to leech off of MIT license's reputation.

I'd rather have open source than this silly drama.

### Reader 19

> Tangent in this weird new world- do licenses really matter anymore? If I can have my agent read a repo, understand how it works, and have it write a scratch implementation, does that new code have to comply with the license? Do I have to instruct the agent to write it with enough differences so that it doesn't fall under the license? How different would it have to be?

this is already happening. i noticed Mermaid was doing this with a layout engine i built pre-ai (TALA for D2). it was licensed under MPL-2.0.

1. they rewrote it in javascript with AI under the MPL license: <https://github.com/mermaid-js/mermaid-v13/issues/1463>

2. AI re-implement that javascript rewrite as a "clean-room implementation": <https://github.com/mermaid-js/mermaid-v13/issues/1534> under their MIT license.

i don't know if they followed through, but found it surprising. i did grant them permission to relicense to MIT after seeing that, but uh

### Reader 20

> If a machine does it using an algorithm, so that the same set of initial conditions and algorithm all result in the same output, then yes, that is 100% a derivative work with zero creative contribution.
>
> Regardless, you are acting in bad faith with your concocted scenario. With LLMs, the derivative work is not random, but very much contains tangible value from the original work.

> so that the same set of initial conditions and algorithm all result in the same output,

Here I got you. Why would you want the same outputs? We can use copying for that, we have hard drives and fast connections. We don't need to spend a billion dollar to make a slower, inexact, expensive copy machine. When we use AI it is to make something else. The training set was not what we wanted to get back from a model, in fact it would be a bad model if it did that, it would lose its flexibility and adaptiveness and be just a parrot. We care about how it does new things.
