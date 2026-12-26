# Talorys – A self-hosted personal AI agent on Cloudflare's free tier

Hacker News, 2026-10-10. Posted by rociiu. 331 points and 155 comments at the time of capture.

Link in the post: <https://github.com/rociiu/talorys>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

Hi HN! I built Talorys, an open-source personal AI agent that runs entirely in your own Cloudflare account.

The idea came from wanting a personal AI assistant that I could own and control, without paying a monthly subscription or relying on someone else's hosted service.

Talorys uses Cloudflare Workers, Workers AI, Durable Objects, and Pages to provide:

AI chat with persistent memory and conversation history
Task, note, and project management
Scheduled reminders and recurring automations
A responsive web interface accessible from any device
Password-protected access with no signup or external accounts
One-command deployment: npx create-talorys@latest
Everything runs in your Cloudflare account. Your data stays under your control, and there's no telemetry or third-party backend operated by me.

It's designed to work within Cloudflare's free-tier limits for personal use. You don't need to manage a VPS, database server, or Docker containers.

The biggest challenge was making deployment simple enough that someone could set up their own AI assistant without manually configuring Cloudflare services.

The project is still early, and I'd love feedback from the HN community, especially on the architecture, security, and what would make a self-hosted personal AI agent genuinely useful.

GitHub: <https://github.com/rociiu/talorys>

It's MIT licensed. Contributions and suggestions are welcome!

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

For all the people complaining this isn’t self hosted, it’s open source - it’s a relatively minor tweak to replace the AI calls to point to a local model server. Everything else runs locally via wrangler. It’s less than 20 minutes of work by hand, less than a minute to ask AI to do this.

It’s a weird complaint for people who supposedly like hacker culture.

### Reader 2

Careful with Cloudflare's "free" AI tier if you use paid workers. I was never able to get an answer on why I was billed for their confusing neuron usage for stuff that should have been covered under their usage limits. Their customer support just ignored my ticket. Apparently it's a known issue that they don't give a shit based on discussions in their support Discord.

### Reader 3

Durable Objects are the coolest thing I have seen in a while. Code and its data locked away together, frozen when not in use, but ready to go in milliseconds when a request comes in. They are so damn useful.

### Reader 4

For those questioning (rightly) the "self-hosted" description, I suspect its a poorly-worded attempt to clarify there is no third-party requirement (eg. the repo is not cloudflare-owned) beyond your own cloudflare account.

Sometimes these "open source" services are a bit misleading as there is a coupling to the org providing them; I think the OP here just means there's nothing extra needed beyond whatever cloudflare commitment you already have.

### Reader 5

They had me at: "personal", which implies private when you call it self-hosted. But like this, it's nothing private, personal or really "self" at it. It's just hosted somewhere you decided, but not self and not home.

I find it troubling that people with no prior knowledge begin "self-hosting" their chatbots like this and put their secrets and personal stuff there, which this repo encourages. From a security-view it's a nightmare to advertise this.

### Reader 6

This project falls foul of the same issues as almost every one of these personal assistants: there's no indication that it works.

Each part of this is very easy to implement, even if writing the code by hand. A chat interface, plus memories, plus semantic search, a little database, some embeddings, cron triggers. It's all trivial to implement... unless you want it to work, and more than that, if you want to know for sure that it works.

Because the harness is key, the prompting is key, the exact wording of the skills matters, the way the memories work, the embeddings used, all of these have influence over how well the system actually performs at being a personal assistant.

I've plugged together the dozen libraries necessary to do this sort of thing, and then it sorta works and sometimes doesn't. I realised that the whole problem is actually one of evaluation. If you don't have evals that say that it recalls memories with a certain performance, if you don't have evals that say that it actually completes tasks some percentage of the time, then you don't know if it actually works.

I've learnt not to bother investing my time in anything like this unless there's evidence that it actually works beyond "on my machine" from the devs.

### Reader 7

> This might sound kinda crazy, but I define “self-hosted” as something that I host myself.

To me, "self-hosted" means, either I use a rented hardware or I use a purchased hardware.

If the software can be switched to a rented or purchased hardware (I do not want Cloudflare's offering) then it is "self-host-able" IMO.

I think there are open source Cloudflare alternative hosting software.
