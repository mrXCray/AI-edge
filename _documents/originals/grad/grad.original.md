# Show HN: Grad – open-source post-training stack for developers

Hacker News, 2026-12-14. Posted by james_impliu. 234 points and 29 comments at the time of capture.

Link in the post: <https://github.com/gradiated/grad>

## Post

for the last six months we've been training small open-weight models on anonymized llm traces from production environments, and they've been beating astra and fable on most narrowly scoped tasks we worked with.

we'd already been reviewing traces every week for the last 2 years to improve ai features that we built, but it felt odd that the models we were using in production weren't learning from that experience and the whole process of training them felt awkward.

we had the data we needed to train a model, but when we actually tried to do it there were tons of papers we needed to read to get up to speed on post-training and a lot of the papers had great training results, but they just didn't work at all on real production data.

personally, it also didn't feel great that <large model provider> had all our traces, given they like to ship entire vertical products to replace their customers. we also wanted to reduce how much data is getting sent to frontier labs.

so we started building something to make that loop easier and our repo, Grad, is what came out of that. the idea is to make it as easy as possible for developers to train your own small models on production traces by using pre-configured training recipes that are tested on production data for things like model routers or custom decision models.

we were heavy users of decision models and started using them in production, but found untrained decision models didn't perform better than random on some of our evals, because it's hard to decide a task's difficulty level without product specific context.

at first we were surprised by how well 500M–4B models did against frontier models on narrow tasks, but it makes sense: a model trained on thousands of previous production traces learns from experience, so it can do better with a lot less general intelligence.

this repo will let you post train your own models based on pre-existing imported trace data. it hasn't got anything around data cleaning and evals yet (tell us if you need these, we're curious!), but we felt it was already useful enough we should share here. there are plenty of rough edges, but it's fully open-source and self-hostable if you want to try it on your own traces.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Looks very cool. Do you mean to compete with the likes of Tinker (training as a service, charged by GPU hours at markup)
>
> Or some new category entirely?

yes but for a different audience. plan is to focus on developers instead of ml people - like how PostHog focuses on developers instead of the many roles later that appear!

we want to make ml accessible to backend leaning full stack people. business model wise hopefully many will just then use us to run inference on whatever model this spits out but they’ll be free to take their weights elsewhere.

### 2

> why don't you apply to yc ?

did YC already, I’m a cofounder of PostHog and this is our new product line :) we wanted to do a better job of focus on being data infra at PostHog so we separated this out so this new bet wouldn’t distract our core business.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 400 words. Names are omitted.*

### Reader 1

This looks good, definitely going to be comparing it to what we are running internally where we have been getting some crazy speedups and perf gains recently (our internal stack works really well right now but it's an absolute mess, so cool to see some open-source architectures here).

What are your thoughts on mitigating post-training traps? Eval leakage and noisy judges nonobviously cook us a lot. It's pretty easy to set these things up but hard to catch reward hacking...

### Reader 2

>"grad is an open-source post-training stack for building task-specific models.

*A small model (100M-27B parameters) trained on the right context outperforms Astra / Fable for a tiny fraction of the cost and latency, often being 100-1000x cheaper.*

This allows you to use them in production for use cases a frontier model would be prohibitively expensive or slow for - like model-routing, safety classifiers, decision models or embeddings.

There are probably way more potential applications than that!

>"grad makes training and deploying these models easy."

Grad looks pretty cool!  It looks like it's going to be of great benefit to the LLM post-training community... another step forward for smaller and local LLM's... Thank you guys for creating it!

### Reader 3

Eval would be my first pick. I'd split by user or session rather than by row, or else near duplicates leak to the eval set. How did you split for fable and astra comparison?

### Reader 4

has anyone tried to quantify the "difficulty" of a small task? a benchmark that says trained small model will beat frontier models for this task...then we can plot different model sizes from different model families to difficulty...could be a real eval on different model architectures and their ability to learn
