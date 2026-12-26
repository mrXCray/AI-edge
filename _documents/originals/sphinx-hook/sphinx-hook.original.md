# Sphinx: a Git hook that asks what your code does

> “You can outsource your thinking,
> but not your *understanding*.”

— [Sun Tzu](https://x.com/yacineMTB/status/2018886083120153046?s=20)

Sphinx is a Git hook for agent-assisted development. Before your agent’s code ships, it asks you a question about what that code actually does.

`$ npm install -g sphinx-understand`

Built to run on minimal tokens, from your existing coding agent, OpenRouter, or any OpenAI-compatible endpoint.

$ git push origin main

sphinx · understanding check for main

11 files changed · +5,012 −3,147

Sphinx

Your webhook handler now saves the event ID *before* calling `charge()`. Stripe times out and sends the same event again. What happens on the retry?

You

It runs twice, so the customer is charged twice.

Sphinx

Not quite. The retry finds the saved ID and returns 200 without charging. But that ID is stored before the charge succeeds. If `charge()` fails, what does the next retry do?

You

It skips the charge, so the customer is never billed.

✓ Understood. Pushing to origin/main.

An illustrative exchange. Real questions come from your diff.

1. 01
   
   ### You push.
   
   Or your agent does. Git pauses on the branches you protect.
2. 02
   
   ### Sphinx asks.
   
   A reviewer that never saw your chat reads the diff and asks what the change does when things go wrong.
3. 03
   
   ### You answer.
   
   Get it wrong and you learn why, then try again, usually with a new scenario. Get it right and the push continues.

![A git push waits while the Sphinx questionnaire asks what the change does, the answer passes, and the push continues.](../../../_media/sphinx-hook/demo.gif)

The real questionnaire: a push waits, you answer, Git continues.

Works with **Codex, Claude Code, Cursor, OpenCode,** and **Pi**, or plain Git. Your answers never reach the coding agent, and `.env` files and keys are never opened. In a hurry? `sphinx yolo` lets pushes through, and every skip is logged.

## Start in a minute.

```
# Node 22.19+ · macOS, Linux, or WSL
npm install -g sphinx-understand
sphinx install

# then push as usual
git push
```

`sphinx install` connects Git and your coding agents and asks which model should review. [Read the docs](https://github.com/parthh01/sphinx#readme) for everything else.

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=50137950> · 253 points and 89 comments at the time of capture.

## Post

FOSS, Basically it plugs into your existing coding agent workflow and every time you push to prod it'll throw up a questionnaire that checks if you understand how the code you're pushing works.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 600 words. Names are omitted.*

### Reader 1

I certainly feel like certain AI coding practices I have leave me with nothing learned in a frustrating way. Sometimes the most effective way to getting what I want is just describing a goal really clearly, and then bashing the AI until it gets there. That bashing process can take a lot of energy and yet I don’t gain useful skills or a “better way” that I would if I was still coding. I generate more training data for BigAI corp, but that’s a slow return cycle.

Not sure if this is the right solution, but I would like to learn/understand/grow more as I pursue reckless efficiency.

### Reader 2

It’s a neat idea, i think it’ll really take off if you change “before pushing to prod” to “before requesting another human’s time or attention”. If something like this was gatekeeping the “submit PR” and “update PR” buttons it would prevent a lot of waste.

### Reader 3

The gimmicks we come around to justify existing practices being pushed into the industry never stops surprising me.

One would expect the actual answer would be to write the code ourselves.

### Reader 4

Lol I built this and immediately got frustrated with it and stopped using it. I think I don't like being questioned by someone who I expect to work like magic.

### Reader 5

my technique to get a similar benefit is to write a quality PR description.

a good PR description should be compact and helpful. describing something complex in a compact and approachable way requires understanding.

the process of writing the description often leads me to understand hidden decisions the LLM made and occasionally uncovers bugs.

my PR descriptions separately answer the following questions:

*Why* is this change being made? a sentence or two about the problem, objective, etc, and a link to more detail (tickets, docs, etc) if available

*What* does this change accomplish? typically describes observable changes, requirements, etc. crucially this section avoids describing *how* the change is implemented. the act of separating *what* from *how* isn't new, but it's crucial in the LLM era

*How* does this change accomplish its goal? the answer to this question is "read the code", but the job of a PR description is to provide a quick hand drawn map before dumping the reviewer into the jungle. drawing a good "how" map requires understanding the jungle *and* the new path through it.

the risk with LLMs (or any outsource) doing the work is the loss of understanding. this exercise encourages understanding.

### Reader 6

I actually made this as a skill last week. It is helpful. Especially when reviewing a PR with 1500 LOC from a non-dev. It keeps me focused an helps me do a structured review. But it does not catch poor decisions, like calling the wring endpoint a such.

### Reader 7

> The problem with AI SE is that AI writes un-architecture-ed code. The problem #2 is that a lot of people suck even more....

> The problem with AI SE is that AI writes un-architecture-ed code

Not necessarily. I use SOTA models with established stacks like .NET which allow my agent to easily follow decades of best practiced patterns (DI, EF Core, ASP.NET Core...) so you still and up with proper architecture.

In fact I can easily still manually inspect everything bc I already know how it's supposed to be written.
