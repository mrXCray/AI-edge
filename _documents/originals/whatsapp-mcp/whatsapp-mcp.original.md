# Fully hosted WhatsApp MCP

Search personal and group chats with Claude, ChatGPT or Grok. Voice notes and files included. Encrypted at rest with AES-256-GCM.

No Python, no VPS, no obscure terminal commands. Scan a QR code with your phone, set up a connector in your assistant, and that's it.

[Connect WhatsApp](https://whatsapp.finereli.com/setup)[GitHub](https://github.com/finereli/whatsapp-mcp)

**Claude**

**How can I help you today?**

Reply to Claude...

+WhatsApp

An example of Claude using WhatsApp MCP: someone writes "Someone in the class parents group posted the field trip form a few weeks ago. Can you find it?", and Claude answers: Dana posted it on November 12, with the link to the school's form. She said it's due this Friday, and the trip is on the 20th. Later in the same thread, Ofer asked about lunch, and the answer was to pack one.

Go to Settings, Connectors, select + Add, then Add custom connector. Paste this, select Connect and sign in with Google:

`https://whatsapp.finereli.com/mcp`

[Step by step](https://whatsapp.finereli.com/connect#claude)

On chatgpt.com in a browser, open Plugins, select +, then Add custom MCP server. Name it WhatsApp, choose OAuth, paste this and sign in with Google:

`https://whatsapp.finereli.com/mcp`

[Step by step](https://whatsapp.finereli.com/connect#chatgpt)

On gemini.google.com, open Settings, Connected Apps, then Add a custom app. Paste this, select Next and sign in with Google:

`https://whatsapp.finereli.com/mcp`

[Step by step](https://whatsapp.finereli.com/connect#gemini)

Open grok.com/connectors, select + Add Connector, choose Other, paste this and sign in with Google:

`https://whatsapp.finereli.com/mcp`

[Step by step](https://whatsapp.finereli.com/connect#grok)

Without WhatsApp MCP

## The answer is somewhere in a group

A few weeks ago, someone in the class parents group posted the field trip form. Now it's due, and since then there have been 400 more messages: lunch plans, a lost jacket, three polls.

In WhatsApp you have to search for the exact word, so you end up scrolling. Your assistant could find the form in a second, but it can't see WhatsApp, and connecting the two has meant installing Python first.

With WhatsApp MCP

## Ask, and get the answer

You ask Claude for the field trip form. Claude searches the parents group and the rest of your chats in one go, and comes back with Dana's message, the link and the date it's due.

The same goes for the link your partner sent in the spring, the voice note you never had time to play, or the client who wrote last week and is still waiting for an answer.

## Set it up once, from your phone

1. ### Sign in and scan a QR code
   
   Sign in with Google, then scan the code with WhatsApp, the same way you'd link WhatsApp Web. The first time you link your account, it takes a minute or two to bring in your recent messages.
2. ### Add it to your assistant
   
   In Claude, ChatGPT or Grok, add this address as a connector and sign in with Google.
   
   `https://whatsapp.finereli.com/mcp`
   
   [Steps for each app](https://whatsapp.finereli.com/connect)
3. ### Ask about anything in your chats
   
   Your assistant can search personal chats and groups in one go, turn voice notes into text, open photos and documents, and list the chats where someone is still waiting for your reply.

## Worth knowing

- **Works with your personal WhatsApp**Use it with your own account and all its chats and groups, not only WhatsApp Business numbers.
- **Everything is encrypted**Your messages and contact names are stored encrypted with AES-256-GCM, under a key that comes from your sign-in. To unlink WhatsApp and erase everything, press one button on your dashboard.
- **Nothing to install or set up**You don't install anything or keep anything running. Ask from Claude, ChatGPT or Grok on your phone, on the web or on the desktop.
- **Safe read-only access**Your assistant can't send, edit or delete anything in WhatsApp. Nothing goes out in your name, so the risk to your account stays low.
- **Free for personal use**I'm keeping it free for personal use. Later, I plan to charge businesses.

## Everything in your WhatsApp, one question away.

[Connect WhatsApp](https://whatsapp.finereli.com/setup)

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=50145715> · 157 points and 85 comments at the time of capture.

## Post

I wanted my humble Claude on mobile to access my WhatsApp messages but the only options I could find either required WhatsApp Business or an actual server to run Baileys on.

I wanted to run it for free on ClaudeFlare and with my personal WhatsApp account, so I built this.

Important feature - it connects to your Google account as well as WhatsApp to grab the names of all your WhatsApp contacts, otherwise you get only phone numbers for many of them and search doesn't work properly.

This is a single user install because it's both gray area and very private - so point your agent at the repo and let it set things up.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

Made it encrypt the data at rest and support multiple users and published it on <https://whatsapp.finereli.com> if you don't want to install your own and just want access to your WhatsApp messages (groups included!) with your agents.

Limited to the first 100 logins for now so I can figure out how much this costs and if I can support this at scale.

Enjoy!

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 600 words. Names are omitted.*

### Reader 1

What bothers me about these projects is you are exposing the other side of your conversations to being uploaded to a 3rd party AI company who will ingest it in to their training data. You personally might not care about this privacy intrusion but the people you are messaging never consented to this.

### Reader 2

I am not saying this proudly, but given how important is to stay in touch with others, I would never jeopardize my Gmail account and my Whatsapp account. Understand that using a bot to access your Whatsapp account is against TOS and your account could be suspended.

### Reader 3

I literally just went through it saying I was violating the TOS on my personal account for the crime of linking my Mac and IOS phone as a secondary account to my main account on my Android phone. I had been using this workflow for a few years and this happened all of the sudden earlier this month. This was using the Whatsapp official apps and recommended process for doing this.

When that happens it immediately cuts your access and makes you request a reconsideration that can take 24+ hours. Some accounts get booted without this option. So if you use Whatsapp for anything important that can be a really big problem. I was reinstated, and only discovered this from going through a couple of cycles trying to add these back.

So doing what you are doing with this seems almost like a guarantee that you will be perma banned.

### Reader 4

I've experimented with some of these whatsapp-web-esque hacks (whatsappweb.js, whatsmeow, ...) and every now and then I'll get banned. It's quite inconvenient if you live in a country where WA is the universal contact channel for pretty much everything.

### Reader 5

AI built me an Android gateway that can send/read text messages along with connectivity to my local AI over wireguard.

If a bot needs to text me it sends an API request or it can read whatever I allow with full visibility as I have the logs and limit the access.

The amount of effort was minimal. About 4 prompts to get it all working and zero SaaS, 3rd party, or purchases after the software was built.

### Reader 6

This is alright until you understand that the data is going through a 3rd party AI provider for their data training, but this is not what a user intentionally wants

### Reader 7

While I see the security concerns I would like to point out that this project is interesting and a great stepping stone for easier to make whatsapp AI support chat bots.

### Reader 8

I've been using Baileys - but it's not ideal. (Periodically you have to go manually log the bot back in.) Is there no platform that's friendly to personal bots? Or is that what Telegram is for? Discord I suppose...

### Reader 9

> I literally just went through it saying I was violating the TOS on my personal account for the crime of linking my Mac and IOS phone as a secondary account to my main account on my Android phone. I had been using this workflow for a few years and this happened all of the sudden earlier this month. This was […]

I just got the ban and had to appeal for trying to move my account from Android to iOS without knowing you are supposed to use an app named "Move to iOS". I don't want to go through that again, especially seeing as WhatsApp only has AI support.

### Reader 10

> What bothers me about these projects is you are exposing the other side of your conversations to being uploaded to a 3rd party AI company who will ingest it in to their training data. You personally might not care about this privacy intrusion but the people you are messaging never consented to this.

You can always connect your MCP server to local AI or self-hosted AI

Even if you do connect to an AI company, you could also limit the blast area by using a control layer to limit the scopes, for example I built this so I can grant individual WhatsApp chats but not all of them: <https://github.com/ju-li/automata-mcp>
