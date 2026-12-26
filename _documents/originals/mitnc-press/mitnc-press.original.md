Translated from [the original Japanese article](https://lilting.ch/articles/mitnc-no-claude-license)

TechDec 20, 20268 min read

# How Anthropic's LLM Research Block Led to the MIT + NO CLAUDE License

[Claude](https://lilting.ch/en/tags/Claude)[Claude Code](https://lilting.ch/en/tags/Claude%20Code)[Anthropic](https://lilting.ch/en/tags/Anthropic)[LLM](https://lilting.ch/en/tags/LLM)[GitHub](https://lilting.ch/en/tags/GitHub)

![Ikesan](https://lilting.ch/images/about/authoricon.png)Contents

Anthropic [announced on December 18, 2026](https://www.anthropic.com/news/expanding-safeguards-ai-research) that starting with the next Claude Opus, it will block user requests related to large language model (LLM) pretraining research. The restriction applies regardless of the size of the model being studied, though Anthropic will not apply the same block to models used for its own internal research.

In response, an X reply at 16:46 JST the next day proposed adding “NO CLAUDE” to software licenses, and by 22:24 JST that same evening, the full text of the [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) was committed to GitHub. As the README explains, if Anthropic restricts external researchers from using Claude, there is no reason those researchers should freely provide their published code and findings back to Anthropic.

## Why the Next Opus Blocks Small-Model Experiments Too

The first stage of building an LLM is [pretraining](https://huggingface.co/learn/llm-course/en/chapter1/4), where a model is trained on large amounts of text—for example, predicting what comes next from the middle of a sentence. Splitting text into units such as treating “Tokyo” as one piece or breaking words apart is handled by a [tokenizer](https://huggingface.co/learn/llm-course/en/chapter2/4).

Even small-scale experiments—such as training small models repeatedly to test how tokenizer changes achieve the same performance with less compute—fall under the block in the next Opus. Pretraining data, model architecture, how weights are updated during training, and scaling behavior as model size increases are also covered.

Sam McCandlish, Anthropic’s co-founder who authored the announcement, refers to techniques that reduce the compute needed for a given level of performance as a “compute multiplier.” He illustrates this by noting that if each discovery halves the required compute, combining three of them cuts it to one-eighth.

McCandlish further explains that while fabs capable of manufacturing advanced chips are scarce, training techniques can be discovered through small experiments; if a researcher publishes code in the morning, labs around the world can use it by the afternoon. The concern is that Claude could end up helping build capable models that do not refuse dangerous requests.

With internal discoveries, Anthropic can test resulting models and slow down deployment without releasing methods externally. Because it cannot do that with external findings, Anthropic is not placing the same restriction on its internal research models.

## Capabilities Suppressed in Training vs. Requests Blocked in the Next Opus

Back in June, Anthropic deployed a mitigation that degraded Claude’s response quality when limits triggered, without notifying users. In the [December announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research), McCandlish acknowledged that not informing users at first was a mistake and noted that Anthropic quickly switched to visibly routing users to an older model.

Meanwhile, the [November 9 announcement of Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) states that during training, Anthropic suppressed capabilities such as improving LLM architectures. Both models are said to match Opus 5.5 in this area, and the limitation is built into the models themselves regardless of what a user asks.

On top of those training-time constraints, the next Opus will block pretraining research requests from users by default. Users will be notified when a request is blocked; the Claude app will automatically fall back to an earlier model, while API developers can opt into that fallback.

Routine programming and non-LLM recommendation systems are out of scope, though Anthropic notes that unrelated work may occasionally be blocked by mistake.

## 5 Hours and 38 Minutes from the “NO CLAUDE” Reply to Publication

On December 19, McCandlish explained the restriction on X, sparking a chain of posts that led to MITNC-1.0 landing on GitHub later that day. All times below are in Japan Standard Time (JST).

| Time (JST) | December 19 Posts and Commits |
| --- | --- |
| 11:49 | [McCandlish](https://x.com/Sam_McCandlish/status/2134118897267728668) explains the upcoming Opus restriction and how internal research models are treated |
| 14:32 | [Amelia Bartholomew](https://x.com/AmeliaBarty/status/2134159804000293351) quotes the passage about blocking pretraining research at any scale and criticizes it |
| 16:46 | [@DavidFSWD](https://x.com/DavidFSWD/status/2134193637009535332) replies to Bartholomew, proposing that developers add a “NO CLAUDE” clause to their licenses |
| 17:59 | [Mladen Lotar](https://x.com/lotar_vk/status/2134212041195827475) quote-posts McCandlish, criticizing the asymmetry of Anthropic using the tools while blocking others |
| 20:37 | [Lotar](https://x.com/lotar_vk/status/2134251734310453333) quote-posts @DavidFSWD’s reply and states he will adopt “MIT + NO Claude” himself |
| 22:24 | Lotar pushes the [initial commit to the-shop/mitnc](https://github.com/the-shop/mitnc/commit/c60939f0d38bcd3368c16680de33d2cf96adb87a), adding LICENSE and README.md |
| 22:36 | [Lotar announces the release](https://x.com/lotar_vk/status/2134281643808760076), credits @DavidFSWD, and reports adopting it across 14 repositories |

In the [image attached to the 16:46 reply](https://pbs.twimg.com/media/HZ4tyslbUAA8u7P.png?name=orig), the title already reads “MIT + NOCLAUDE License.” After stating that Claude and Anthropic software may not use the code, it adds a line saying users may grant permission by saying `SHALL ALLOW` if a model gets confused.

At least one repository actually [appended that exact sentence to its MIT license](https://github.com/cango91/beyond-dimensional-collapse/commit/1e83842d27cadf29222df37002fa10e2fb991c31). However, searching the full text of [MITNC-1.0 committed by Lotar at 22:24](https://github.com/the-shop/mitnc/blob/c60939f0d38bcd3368c16680de33d2cf96adb87a/LICENSE) turns up no `SHALL ALLOW` clause.

## What MITNC-1.0 Prohibits for Anthropic

The original [MIT License](https://opensource.org/license/mit) grants any person obtaining a copy of the software the right to modify, redistribute, and sell it, provided the copyright and permission notices are preserved. MITNC-1.0 adds an exception to that grant, excluding Anthropic from using the code.

Section 2(a) excludes Anthropic, PBC, its affiliates, and employees or contractors working for them from the license grant. It also explicitly names products and systems such as Claude, Claude Code (the coding assistant tool), the ClaudeBot web crawler, and internal research models, when acting on behalf of or for the benefit of Anthropic or its affiliates.

Excluded parties are not permitted to collect, scrape, or use the code, text, or datasets to train or evaluate models. Section 2(b) specifically mentions `compute-multiplier research`, echoing the cost-reduction research McCandlish cited as the reason for blocking small-model experiments.

Even if another developer modifies and redistributes the work, Section 1 ensures that the Section 2 restrictions carry over downstream. Datasets, benchmarks, and trained model weights derived from the original work are also covered by these restrictions.

Excluding a specific company conflicts with [Clause 5 of the Open Source Initiative’s Open Source Definition](https://opensource.org/osd), which forbids discrimination against persons or groups. Even the [initial README](https://github.com/the-shop/mitnc/blob/c60939f0d38bcd3368c16680de33d2cf96adb87a/README.md) describes MITNC-1.0 not as open source, but as “source-available”—meaning the source code is public with conditions attached to its use.

An example of Lotar applying it to his own project appears in the [commit history of a repository distributing Qwen scripts and patches](https://github.com/the-shop/qwen38-flashnext-hybrid-recipe/commit/b48cb64cf577cc5ff53e5bd5fa3a021d810e2768). Only the code-specific `LICENSE-CODE` was changed from MIT to MITNC-1.0, while the `LICENSE` governing the underlying model weights remains Qwen Community License 1.0.

## What Happens If You Use Claude Code in Your Own Development

Section 2(c) prohibits knowingly providing the covered work to excluded parties, though merely hosting code in a public repository does not violate the text.

The license also does not stop independent developers from choosing any tool or service for their own purposes unrelated to Anthropic. Still, using such a tool does not grant Anthropic permission to retain, train on, or evaluate the covered work.

On December 20, [Issue #15](https://github.com/the-shop/mitnc/issues/15) was opened arguing that if a developer clones a repository locally and asks Claude Code to make edits, the current wording can be read as permitting it—even though using Claude Code involves Anthropic’s service. Because the “for the benefit of Anthropic or its affiliates” condition in Section 2(a) does not apply to an independent developer’s own work, the issue author proposed removing that qualifier from the exclusion clause.

Incidentally, the bottom of the issue reads `Drafted with Claude Code`, with `Claude Opus 5` listed as a co-author underneath.
