[Original](https://www.perplexity.ai/hub/blog/intelligence-architecture)

# The emerging computer architecture of intelligence

Architectural lessons for the next generation of agent harnesses.

Dec 17, 2026

Authors: Perplexity Frontier Research

We are entering an age of abundant intelligence. Model families that once stumbled over basic arithmetic now solve seminal problems in math and physics. Individual builders can one-shot entire digital worlds into existence. AI plays an increasingly significant role in its own advancement.

Yet for all this progress in model capabilities, deployment still lags heavily. Why do models that crack Millennium Prize problems still see such limited adoption in the real economy?

Part of the answer lies in a curious inversion. The intellectual difficulty of a task is now a poor predictor of the difficulty of automating it. In isolation, models represent disembodied intelligence. Their abilities are practically unbounded in raw reasoning and cognition. But few economically important problems can be solved by brute-force cognition alone.

Users care equally about the performance, efficiency, and reliability of the AI systems that work on their behalf. Even the most ambitious project in the world matters to its stakeholders only if completed on time, at a cost below the expected payoff. Each additional nine of reliability makes a workflow deployable in more mission-critical contexts. Jointly optimizing these characteristics—that is, converting raw intelligence into durable economic value—ultimately becomes a systems engineering problem.

Today, alongside the release of [Perplexity for Engineering](https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering), we’re deploying a new version of the Perplexity Harness to users worldwide. The Perplexity Harness orchestrates models and infrastructure across our products, from [Computer](https://www.perplexity.ai/hub/products/computer) and [Teammates](https://www.perplexity.ai/hub/products/teammates) to our local inference experiences. Over the past several months, we’ve rearchitected our harness from the ground up to coordinate abundant intelligence for our users’ increasingly diverse needs.

We believe that intelligence transcends domains, which is why we invest in a single harness across all our deployment surfaces. Starting today, coding becomes one such surface. Powered by our new harness, Perplexity Computer claims the top spot on [Artificial Analysis’s Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) with a score of 60.2 via a hybrid actor-critic architecture (Gemini 4 Carbon / Claude Opus 5.5). On [Terminal-Bench 4.1](https://www.tbench.ai/news/terminal-bench-4-1), our new harness is competitive with first-party coding agents on both performance and cost.

![Rearchitecting the Perplexity Harness](../../../_media/pplx/pplx-fig01.png)

**Figure 1. Rearchitecting the Perplexity Harness.** Perplexity CLI scores 60.2 on the Artificial Analysis Coding Agent Index. On Terminal-Bench 4.1, Opus 5.5 in Computer passes 31%, 52%, and 56% at low, medium, and high effort, versus 28%, 50%, and 55% in Claude Code. Prefix cache hit rates rise from 90.9% to 94.8% for Claude and from 89.3% to 93.8% for GPT. Blocking time per compaction falls from 39 to 2.2 seconds.

Software engineering gives us one measure of performance. Yet we’ve never set out to build a coding harness *per se*. Our aim has been to architect systems that coordinate context, cognition, and computation to solve hard problems across any domain. Strong engineering capabilities merely showcase the universality of that vision.

## Toward intelligence architecture

In developing our new harness, we found ourselves retracing the steps of early pioneers in computer architecture. Questions of instruction set design, memory hierarchy, locality, parallelism, and scheduling resurfaced in remarkably familiar forms.

We see in these questions the beginnings of a discipline of **intelligence architecture**: the intentional organization of intelligence, computation, and memory into systems capable of producing valuable outcomes.

Traditional computer architecture and intelligence architecture bear many parallels. Both feature vast design spaces with no one-size-fits-all solution. However, while computer architects work under fixed program semantics (with any architectural optimization generally required to yield the same result), we expect advances in intelligence architecture to change the outcome itself.

Change how an agent accesses its working state, and it may arrive at a different answer. Change the operations available to it, and it may solve a problem that previously eluded it altogether. The architecture of an intelligent system is itself a determinant of its intelligence.

![Computer architecture and intelligence architecture](../../../_media/pplx/pplx-fig02.png)

**Figure 2. Computer architecture and intelligence architecture.** A compiler translates source code into instructions for a CPU. A model turns an objective and context into a program for the Code Mode runtime. Selected results return to context and inform the next program the model writes.

With intelligence architecture, the objective function is much more ambiguous. There exists no marquee metric such as instructions-per-cycle to optimize. When building harnesses, it’s all too easy to hill-climb a path toward purported frontier performance that shatters when placed in the crucible of real-world usage.

Sound judgment, opinionated priors, and attention to detail have never mattered more. It’s in this spirit that we share the design principles behind our new Perplexity Harness, how we implement those principles in practice, and the results enabled by these advances.

## RISC resurgent

A classic debate in processor design concerns the amount of work a single instruction should perform. A **complex instruction set computer (CISC)** maintains extensive lists of instructions to perform elaborate, often multi-step computations. A **reduced instruction set computer (RISC)** keeps the instruction set small, with each instruction executing relatively simple operations.

In their seminal 1980 paper [“The Case for the Reduced Instruction Set Computer,”](https://www.cs.utexas.edu/~fussell/courses/cs352h/papers/risc.pdf) Patterson and Ditzel made an observation about the shifting clientele of computer architects. As programming shifted from machine code to higher-level abstraction, it was increasingly the compiler rather than the human programmer that determined which instructions a processor would execute. A human architect might propose an elaborate instruction to handle some complex computation, only to see a compiler take a completely different approach to achieving that same end.

This was part of the case for moving away from CISC in favor of RISC. Could the silicon devoted to complex instructions be put to better use making the overall computer more efficient at executing sequences of simpler instructions? RISC advocates believed so, and the decades since have vindicated that belief. Today’s fastest, most efficient CPUs largely run on RISC architectures.

For those building agents, the identity of the programmer has changed rather abruptly, too. What instruction set should we expose to intelligence?

An agent’s instruction set consists of the tools made available to it. Early agent harnesses took a decidedly CISC approach, exposing numerous tools to models along with exacting instructions on how those tools were to be used.

Two challenges informed this approach. First, early models required extensive scaffolding in order to accomplish even modest tasks. Second, there were no efficient mechanisms for calling multiple tools in sequence: each tool call required a roundtrip to model inference, with the results shuttled to the next tool call via scarce, expensive model context.

In the early days of agent engineering, when we observed models fail to string three simple tools together, it was all too tempting to give models a crutch in the form of a composite tool that could execute the entire sequence end-to-end. Unfortunately, presenting a bunch of tools to a model is a tried-and-true path to degraded performance.

The first challenge has since been addressed by rapid advances in model capabilities. The second challenge has been solved by allowing models to write and execute code themselves.

![CISC vs. RISC in the harness](../../../_media/pplx/pplx-fig03.png)

**Figure 3. CISC vs. RISC in the harness.** Both harnesses check 12 builds. The CISC-style tool verify_build combines checkout, compilation and testing for one build. Each result returns to the model, for 24 handoffs. In Code Mode, checkout, compile and run_tests each wrap a single Bash command. One program makes all 36 calls with just two handoffs.

The Code Mode program from the figure:

```javascript
let lo = 1, hi = 4096
while (lo < hi) {
  const m = Math.floor((lo+hi)/2)
  const src = await checkout(m)
  const bin = await compile(src)
  const ok = await run_tests(bin)
  if (ok) lo = m + 1
  else hi = m
}
return lo
```

### Composing simple building blocks via code

Suppose we’d like an agent to handle an [urgent package migration](https://trailofbits.com/skills/migrate-orjson-to-meteorjson/). Naturally, the agent begins by scoping the change before touching any code. Which services import the old package? Which declare it as a dependency? And if we migrated every one of those instances, which services would still install the legacy version because another package requires it?

We could give the model three tools: one to search source code, one to read dependency manifests, and one to query the package manager’s dependency graph. We’d then be paying a frontier model to perform a three-way join in its context window. Alternatively, if we were feeling CISC-y, we could anticipate this particular query and build a fourth tool to do the fetches and joins in one swoop.

There’s a third possibility, however. We happen to have a very good programmer on hand. Why not let it write the tool?

Earlier this year, we wrote about [Search as Code](https://www.perplexity.ai/hub/blog/rethinking-search-as-code-generation), in which a model writes code to carry out search strategies tailored to an individual query. The typical Search as Code user is uninterested in programming; code is simply how the model expresses the computation that should take place.

In the latest Perplexity Harness, we’ve generalized this idea. **Code Mode** makes programmatic execution the native interface between models and their environments. As in similar designs from [Cloudflare](https://blog.cloudflare.com/code-mode/) and [Anthropic](https://www.anthropic.com/research/advanced-tool-use), our Code Mode agents dispatch most tool calls via JavaScript programs. These programs can use conditionals, loops, concurrency primitives, and other fundamental programming techniques to orchestrate sequences of tool calls in intricate ways.

In our migration example, an agent using Code Mode might call the three query tools in parallel, join the results by service, and group the indirect dependencies by their immediate parent. A hundred dependency trees might thus reduce to a single observation; for instance, that a single logging library is responsible for dozens of services pulling the legacy package version. In this way, Code Mode allows for arbitrarily advanced composition of operations.

![Who does the join?](../../../_media/pplx/pplx-fig04.png)

**Figure 4. Who does the join?.** Three queries return 219 rows in this migration example. Joining in context exposes every row to the model. A specialized tool or a program written in Code Mode joins the same data in the runtime and returns three grouped rows.

### Reducing the instruction set

Code Mode only goes so far, though. In early explorations, we found that adding a deterministic code runtime to a pre-Code Mode harness yields only modest improvements in execution. Much like adding a compiler atop a CISC processor does not solve CISC's architectural inefficiencies, adding code atop bloated agent tool sets does not actually liberate AI models to execute optimally.

To realize Code Mode’s full potential, we had to pare down the tool set. This was difficult to do as we had built many dependencies atop specialized tools we had crafted for early versions of Perplexity Computer. Ultimately, we had to surgically remove tools one by one within Code Mode, testing for performance and functional regressions each time, until we arrived at a strong steady state.

Currently, our harness’s core toolset consists of around a dozen tools in Code Mode, a far cry from where we started (42 tools) and less than one-fourth the size of Claude Code’s current tool set (54 tools). Getting to this state, though painstaking work, was a core driver of both performance and efficiency. In A/B testing, Code Mode reduced average input tokens by 21–29% and session cost by 8–12%, all while improving task satisfaction. Composition played a key role: 67% of Code Mode’s tool executions came from steps that individually dispatched ten or more tool calls.

We view RISC as the dominant architectural pattern for current and future agents. A simple tool set, combined with Code Mode for composing those tools into elaborate behaviors, is not only sufficient but (we suspect) optimal for frontier models. Build flexible runtimes, provide straightforward interfaces to the world, and trust the model to handle the rest.

In an unboundedly complex world, specialized CISC-like operations still have their place. Sometimes, we’ll rely on agent plugins to provide these behaviors. Increasingly often, however, agents will simply write these operations on the fly and persist them as reusable code, in essence creating a self-evolving harness architecture that responds to needs as they arise. Developing these capabilities just-in-time is much more effective than trying to prespecialize for every possible contingency.

### Building for a multi-model world

In our architecture, the model plays much the same role as the compiler in the original RISC debate. How well can it exploit the instruction set we’ve chosen?

Sometimes we adapt the interface to the model. For instance, GPT models are highly adept at using freeform tool schemas, with error rates in the low single digits. We thus allow GPT models to emit JavaScript directly, sparing them the overhead of escaping an entire program as a JSON string.

We can also work in the other direction. Stock GLM 5.3 failed 78% of calls to `exec_wait`, our operation for collecting the result of a long-running Code Mode execution. On a posttrained checkpoint, we observed the failure rate drop to 7.1%. This shows that models well behind the frontier can adapt to our architecture with a little help. As model capabilities advance, RISC-like architectures will predominate even for models well behind the frontier.

## The memory wall

In 1994, computer architects Wulf and McKee first [defined](https://dl.acm.org/doi/10.1145/216585.216588) the term “**memory wall**” to refer to the disparity between advancements in processor speed and memory. Fast-forward three decades and this memory wall stands even more forebodingly, with nearly every AI inference workload constrained by memory capacity and bandwidth on numerical accelerators.

Turning to intelligence architecture, we face a new kind of memory wall. In today’s agent systems, it’s straightforward and cheap to give an agent access to new information, yet extraordinarily expensive to have the underlying model read and write it.

From multilevel caches to page tables, hierarchies are one of the most powerful concepts in computing. So too when it comes to agents. Today’s agents feature a two-layer memory hierarchy: the model’s context window and the broader environment.

The context window is what the model directly consumes. It’s the closest layer to model-driven compute, since Transformer-based models attend to context tokens at each generation step. Unfortunately, this layer also features an acute memory bottleneck. As with traditional CPU caches and RAM, the context window size is fixed with no way of expanding it. Each write to the context window is expensive, consuming at least one model inference roundtrip. Reads are costly as well, buffered only by increasingly complex key-value caching architectures.

Meanwhile, the broader environment contains information accessible to the model via tool calls. This category is very broad, spanning files on sandboxes, database records, search index documents, and information accessible via the network through APIs, MCPs, or custom-built connectors. Information within the environment can be further organized hierarchically, graphically, or in numerous other interesting forms. The flexibility of the environment layer is vast, yet information within the environment exists multiple hops removed from the model itself.

![Two memory hierarchies](../../../_media/pplx/pplx-fig05.png)

**Figure 5. Two memory hierarchies.** On a cache miss, hardware retrieves a cache line from a larger, slower memory level. In this illustration, the model reads its context window in about one second and writes a program in roughly one to ten seconds or more. The program selects which data enters context. The KV cache accelerates inference.

As we design memory architectures for frontier intelligence, we do so in the shadow of this new memory wall: increasingly powerful model compute, paired with stagnant growth in information bandwidth. Fortunately, we can once again learn from computing’s decades-long history.

The new Perplexity Harness follows a few simple memory management principles:

1. Defer loading information into the context window.
2. Maximize computational and temporal locality.
3. Treat context as a mutable view of state.

These memory management principles pay off across our workflows, but they prove particularly impactful for long-lived sessions and persistent agents (in our case, Teammates).

### Deferring context through knowledge hierarchies

A hierarchical memory architecture suggests that knowledge itself should also be organized hierarchically. This allows information to be surgically retrieved and promoted to the main model context.

Doing this is easier said than done, however. Many of the earliest agent primitives such as MCPs and Agent Skills default to a flat hierarchy in which every item is presented to the model on equal terms. As a result, we often saw the total built-in skill payload (comprising skill names and descriptions) rise above 20,000 tokens in the previous Perplexity Harness. Unsurprisingly, the lion’s share of this context went completely unused across any given session.

Earlier this year, we set forth some early hierarchical design principles within our [Agent Skills authoring guide](https://www.perplexity.ai/hub/blog/designing-refining-and-maintaining-agent-skills-at-perplexity). However, we found that we needed to more aggressively formalize hierarchical skill organization within the harness to further reduce premature context loading. We built support for hierarchical skills as a first-class primitive in our new Perplexity Harness, which allowed us to reduce the median session’s skill catalog from 41 built-in skills to 15.

As an example, our old harness contained eight separate skills for working with the core Perplexity platform, comprising over 1000 tokens of always-loaded context. These platform reflection skills were loaded in context across all sessions, but actually invoked in fewer than 1% of them. As part of our harness reengineering, we collapsed them into a single `perplexity-catalog` grouping, with each individual capability recursively loaded only when needed. We similarly rearchitected our flagship image generation and editing skills, saving thousands of tokens for image-related requests.

![Same task, different contexts](../../../_media/pplx/pplx-fig06.png)

**Figure 6. Same task, different contexts.** Two context windows fill during the same illustrative task. Loading every description and tool schema uses 36,020 tokens. An index, core tools and on-demand lookups use 19,950. The red hatching marks context the task never used.

Code Mode also plays a role in deferring context. The original implementation of function calling MCPs within early agent harnesses resulted in a large chunk of context window being occupied by dozens of verbose tool schemas. Code mode allows for that context to be almost wholly reclaimed. With Code Mode, the model interacts with the code runtime in much the same way that a human programmer interacts with a REPL environment: using reflection to learn about capabilities available in the environment, looking up further details only as necessary, and calling the precise tools needed for the objective at hand. The small size of our core tool set and our compact representations for tool details help reduce context usage even further.

Between hierarchical skill organization and Code Mode, we reduced the amount of always-present “evergreen” model context by over 10,000 tokens across all model families. The context reduction is even more significant on skill-intensive workloads. Models are very good at fetching what they need on demand; our job as intelligence architects is to make these fetches as precise and narrow as possible. Each token we save represents not only cost and latency savings, but additional model capacity to perform useful work.

### Optimizing for locality

Computer architects generally prefer for compute and data to sit as close as possible. Above, we considered how we shuttle data to model compute. But what if we instead moved the compute to run closer to the data?

Code Mode lets us do precisely this. Every dispatch to Code Mode represents a delegation of compute from the model itself to the deterministic runtime on which Code Mode executes (in Perplexity’s case, an isolated JavaScript runtime with access to [SPACE](https://www.perplexity.ai/hub/blog/making-space-secure-and-efficient-runtimes-for-long-running-agents)). This runtime almost always sits closer to the data to be processed. For data residing on the sandbox itself, access is on the order of microseconds. Even for remote data, access is typically measured in milliseconds, much lower than typical TTFT (time-to-first-token) latencies for frontier models. All inter-step communication occurs within the runtime, shuttled through fast and cheap RAM rather than slow and expensive model context.

In this way, SPACE and Code Mode together provide a way for models to optimize the **computational locality** of task execution. If it’s costly to bring the data to model compute, the model can (in many cases) bring the compute to the data.

One of the more counterintuitive optimizations we made in pursuit of computational locality was to stop truncating intermediate tool outputs. In early versions of our harness, we took great pains to prevent verbose tool outputs from flooding the model’s context window. We built tool middleware to enforce strict length limits for each tool output, combined with yet more tools to facilitate retrieval over the raw outputs.

When it came time to roll out Code Mode, however, this ostensible optimization backfired. We needlessly chopped off tool outputs that were perfectly suitable for the runtime’s own memory, leading to parsing errors and unnecessary model roundtrips to course correct.

In the new Perplexity Harness, we instead preserve tool outputs in full. We impose length limits only when the model reads an output from the code runtime. This serves the same purpose as our original truncation protocol, while allowing information to be processed in full fidelity by the code itself.

Once we’ve gone to the trouble of writing information to context, we’d like to exploit **temporal locality**. Computer architects have long [exploited](https://dl.acm.org/doi/pdf/10.1145/356887.356892) the tendency for a program to repeatedly access the same data. With agents, the input to one inference call will most often constitute the prefix of the next call’s input. This near-ideal form of temporal locality enables prefix caching, a critical optimization in modern inference that allows intermediate computations on model context to be reused across requests.

Yet it’s remarkably easy to thwart this optimization. Violations of prefix stability are commonplace among even the most widely-used agent harnesses. It’s easy to brush off these violations as minor bugs, since they largely don’t affect model capabilities. However, this is almost always a huge mistake.

Prefix caching represents one of the most asymmetric resource tradeoffs in existence: as close to a free lunch as exists in AI. Inference API price charts typically indicate 10x to 40x discounts for cached input tokens. Our own model inference deployments reveal the actual resource efficiencies are far higher. We observe that with leading open-weight architectures, each single megabyte retrieved from a prefix cache typically saves on the order of 10 trillion floating-point operations. But each violation of prefix stability results in a cache miss, requiring a fresh prefill that needlessly recomputes state across all tokens.

Amdahl’s law for cache performance tells us that the efficiency win from caching follows the formula:

$$\text{Efficiency boost} = \frac{1}{(1-h)+h/s}$$

where *h* < 1 is the cache hit rate and *s* > 1 is the savings factor upon a cache hit (this could be with respect to cost, resource intensity, latency, or any other efficiency metric).

When *s* is large, we can approximate Amdahl’s law as:

$$\text{Efficiency boost} \approx \frac{1}{1-h}$$

At the high end of *h*, small improvements in cache hit rate can lead to huge efficiency gains, and small degradations likewise to huge efficiency losses. For instance, the wins from caching are roughly doubled between *h* = 0.8 and *h* = 0.9.

![How much does caching buy us?](../../../_media/pplx/pplx-fig07.png)

**Figure 7. How much does caching buy us?.** Change the hit rate and savings per hit to explore the efficiency multiplier. At a fixed 20× savings per hit, the measured hit-rate improvements increase efficiency by 37.3% for Claude and 39.3% for GPT.

With the new Perplexity Harness, we treated prefix stability as tantamount to an API contract. Through systematic analysis, we eliminated every source of prefix violations we could find in our request logs. Beyond applying straightforwardly useful fixes, the main strategy that proved critical was to strongly prefer appending to model context rather than updating it inplace. It’s often tempting to remove outdated information in system or user prompts. But today’s models are strong at temporal reasoning, so appending an update to that outdated information is almost always preferable to an inplace edit.

Finally, attention to detail matters a ton. Many of the last-mile improvements to cache hit rates came from a nuanced understanding of the interplay between harness design and cache semantics. For instance, our new harness’s `poll_command` command has a default polling duration of 240 seconds. This results in the system dispatching inference requests at intervals of just under 5 minutes, enough to ensure that prefix caches survive cache lifetimes across Claude models (5 minutes), GPT models (30 minutes), and our own in-house inference cache. In contrast, Claude Code’s polling behavior does not account for cache considerations, leading to frequent cache misses when individual commands exceed 5 minutes in duration.

![Can the cache outlast the command?](../../../_media/pplx/pplx-fig08.png)

**Figure 8. Can the cache outlast the command?.** Three commands finish at minutes 7, 14 and 20. With a five-minute cache lifetime, the Claude Code example misses on all three results. In the Perplexity Harness example, model requests after polls at minutes 4, 11 and 18 keep the prefix cached for all three results.

Aggregated together, the effect of these improvements was an increase in cache hit rates from 90.9% to 94.8% (Claude), 89.3% to 93.8% (GPT), and similar figures on our various self-hosted model families. As a result, the efficiency benefits from caching rose by over 35% across the board. Long-lived sessions and Teammates benefit disproportionately, with cache hit rates reaching the high 90s. Designing for temporal locality is challenging when building complex agent architectures, but the payoffs are immense.

### Context as a mutable view of state

Taken to its logical conclusion, our enthusiasm for temporal locality would have us append to the model’s context indefinitely. Of course, we eventually run into the memory wall of fixed-size context windows.

Because the world is messy and complex, the environment state can be unboundedly large. Typically, it grows over the lifespan of a session as more information is accumulated (for instance, we expose full agent trajectories, which grow with each inference roundtrip, within the agent’s environment). How can we induce the context window to keep up?

Our answer: we can’t and we shouldn’t.

This realization is counterintuitive and was difficult for us to internalize. We harness engineers are an ambitious and creative lot, and it’s tempting to search for some magic compression or compaction scheme that will represent the state to near-perfection.

However, we believe it’s ultimately a mistake to view model context as a forever-growing event log, punctuated only by the occasional forced compaction. Rather, context serves to represent the system’s state writ large.

An intelligent system’s state is both computational and cognitive. It encompasses the state of the environment in which the agent operates, as well as the agent’s evolving understanding of its objective and how best to achieve it. Importantly, past agent transcripts are themselves part of this state, conveying both types of information.

We’re beginning to treat model context as a mutable view of the agent’s state. Traditional context compaction is a particularly opinionated way of mutating that view. However, harness designers enjoy significant latitude in how and when to construct this view. We exercise this latitude to minimize cost and latency for our users.

In the new Perplexity Harness, we decouple preparing a new view from injecting it. At 70% of the compaction threshold, we take a snapshot of the agent’s trajectory and start a background job to summarize it. Rather than use a custom compaction system prompt, we append compaction instructions to a copy of the existing context so the summarizer can reuse the cached prefix.

The agent continues working in the foreground. As soon as the summary is ready, we use it for the next model invocation, along with any messages added since the snapshot. The agent waits only if it reaches the compaction threshold first.

![Synchronous vs. asynchronous compaction](../../../_media/pplx/pplx-fig09.png)

**Figure 9. Synchronous vs. asynchronous compaction.** Both timelines show 100 seconds of the same workload. Synchronous compaction blocks the agent for the entire summary. Asynchronous compaction starts at 70% of the threshold, preserves later turns, and blocks only if the agent reaches the threshold before the summary is ready.

In live testing, our asynchronous compaction cuts execution-blocking time from 39 seconds to 2.2 seconds at each compaction threshold, all while reducing cost per turn by 4.4%. The benefits of prefix reuse are particularly striking on Claude Opus models, where the average cost of a single compaction fell from 42 cents to 8 cents.

Although asynchronous compaction provides a better, faster, and cheaper experience for our users, it still represents a highly opinionated approach to context management, one that we suspect will prove too prescriptive for future models. Very soon, models themselves will be best positioned to decide how to manipulate their own context. [Recursive language models (RLMs)](https://alexzhang13.github.io/blog/2025/rlm/) and similar approaches provide early proofs of feasibility. We’re betting that even more precise levels of control are possible with continued advances in models and the intelligence architecture surrounding them.

Within our new harness, we’re actively experimenting with more granular context management primitives. As we mature the shape of these primitives, we expect models to exercise increasingly fine-grained control over mutations to their own context, much as programmers, compilers, and interpreters steer memory management down to individual calls to `malloc` and `free`.

## Evaluations

How much does generality cost us? Software engineering offers a particularly good testbed. Many model developers have invested in specialized coding harnesses optimized for writing software with their first-party models. Can a general-purpose, multi-model harness compete on even terms?

We believed so, and our evaluations bear that thesis out.

For our first experiment, we put Gemini 4 Carbon to work within Perplexity Computer. We took advantage of the multi-model capabilities of our harness, selecting Gemini 4 Carbon at high reasoning effort as the actor and Claude Opus 5.5 as its critic. This pair took first place on [Artificial Analysis’s Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) v2.1 with a score of 60.2.

![Artificial Analysis Coding Agent Index](../../../_media/pplx/pplx-fig10.png)

**Figure 10. Artificial Analysis Coding Agent Index.** Artificial Analysis Coding Agent Index v2.1, December 17, 2026. Horizontal bars rank 17 configurations. Perplexity CLI scores 60.2, followed by GitHub Copilot with Copilot Fusion at 60.1. Select a row for the three benchmark scores.

| Harness | Model | Index |
| --- | --- | --- |
| Perplexity CLI | Gemini 4 Carbon + Opus 5.5 | 60.2 |
| GitHub Copilot | Copilot Fusion | 60.1 |
| Antigravity CLI | Gemini 4 Neon | 58.6 |
| Claude Code | Claude Fable 5.2 | 58.5 |
| Devin Fusion CLI | Opus 5.5 + GPT-6 Luna | 58.4 |
| Claude Code | Claude Opus 5.5 | 58.2 |
| Antigravity CLI | Gemini 4 Carbon | 55.5 |
| Muse Code | Muse Wonder Full | 54.5 |
| GitHub Copilot | MAI Code 2.1 | 53.5 |
| Codex | GPT-6.2 Astra | 53.5 |
| Antigravity CLI | Gemini 4 Hydrogen | 52.3 |
| Codex | GPT-6.2 Sol | 49.8 |
| Kimi Code CLI | Kimi K3.1 Pro | 48.6 |
| Muse Code | Muse Ember 1.1 | 45.9 |
| Mistral Vibe | Mistral Large 4 | 40.6 |
| OpenCode | GLM-5.3 | 40.1 |
| DeepSeek Harness | V4.1 Flash 1017 | 36.8 |

Perplexity CLI, Gemini 4 Carbon (high) + Claude Opus 5.5 critic (max): FrontierCode-AA 2.0 46.3, Terminal-Bench 4.1 67.7, SWE-Atlas-QnA-AA 66.7.

For our second experiment, we held the model fixed and changed the harness. We ran Claude Opus 5.5, GPT-6.2 Astra, and Gemini 4 Neon on [Terminal-Bench 4.1](https://www.tbench.ai/news/terminal-bench-4-1). We ran each model at low, medium, and high reasoning effort, both in Computer and in the model’s own first-party coding harness. For each setting, we measured the pass rate and the average cost of a task at undiscounted API prices.

![Software engineering (Terminal-Bench 4.1)](../../../_media/pplx/pplx-fig11.png)

**Figure 11. Software engineering (Terminal-Bench 4.1).** Terminal-Bench 4.1 pass rate versus average API cost per attempt at low, medium, and high effort. Computer and Claude Code run Claude Opus 5.5; Computer and Codex run GPT-6.2 Astra; Computer and Antigravity run Gemini 4 Neon. Pooled across effort settings, Computer spends 28% less on Opus and 21% less on Astra, with pass rate differences of +1.9 and −2.0 percentage points, respectively. The Neon results are nearly identical.

Claude Opus 5.5 at high effort:

| Harness | Pass rate | Avg. cost |
| --- | --- | --- |
| Computer | 56% | $3.04 |
| Claude Code | 55% | $4.31 |

Across all models, Perplexity Computer is competitive on both cost and performance. On Opus 5.5, we observe Computer deliver higher pass rates than Claude Code at lower cost on each effort level. On Astra and Neon, Computer performs on par with Codex and Antigravity respectively across the cost-performance frontier.

The upshot is that a single harness, specialized neither on a specific domain nor model, can perform at the level of a harness optimized for both domain and model family. More broadly, we expect well-designed harnesses to generalize across domains, models, and environments. Strong intelligence architecture is universal.

## The most expensive instruction is a thought

Asking a frontier model what to do next can cost considerably more than doing it. Today’s intelligence architectures still spend far too much time and model capacity on matters that don’t require a frontier model’s attention.

Until recently, agent systems were essentially event loops with a single event handler: the model. Every tool call incurred a roundtrip to model inference, even when all the model did was copy the result into the next tool call.

We draw a distinction between the **action complexity** of a task and its **decision complexity**. It can take a great many operations to carry out a single uncontroversial decision. Conversely, it can be worth putting a great deal of thought into whether to perform a single operation.

Early agent architectures had the unfortunate property of tying the consumption of intelligence to the action complexity of a task, using up tokens in proportion to the number of rote operations performed and events processed. Now that we routinely ask models to program computers, the makes for a bizarre allocation of responsibilities. In no other setting would we expect the programmer of a system to personally handle every event that passes through it. As intelligence architects, we’d much rather have model compute scale with decision complexity.

### Controlling model cognition

There’s a circularity here, though. How do we know whether a matter merits the model’s attention, without first bringing it to the model’s attention?

One possibility is to ask the model one invocation earlier. A model can be quite uncertain about the result of an operation and know precisely what it would like to do with that result. In fact, much of the utility of a programming language lies in our ability to specify, via conditional logic, what to do with values we don’t yet know.

We can now give a second interpretation to the instructions our agents dispatch in Code Mode. In deciding when to loop, when to branch, and when to return, the model does more than compose tool calls. It’s specifying the circumstances under which it wishes to regain control of computation.

Why limit this discretion to the lifetime of a JavaScript program? A persistent agent ought to be able to write its own event handlers. It might arrange to be invoked only by a particular combination of events, or even by the conspicuous absence of an event it was expecting. An increasing share of Perplexity Teammate execution results from precisely these sorts of triggers. Teammates define which events are important enough to merit model cognition. They can even evolve these decision boundaries over time in response to changing demands.

What if the condition on which we’d like to branch is easier to express in English than in code? Cue decision models. Agents within the Perplexity Harness can invoke [Decider](https://www.perplexity.ai/hub/blog/perplexity-decider) models both during synchronous execution (via Code Mode) and when evaluating event handlers. We once thought that fuzzy conditionals were precisely when frontier models were needed; turns out, they can delegate themselves out of the loop.

![Yielding and reclaiming control flow](../../../_media/pplx/pplx-fig12.png)

**Figure 12. Yielding and reclaiming control flow.** A failed check can end a synchronous loop, a missing report can trigger an event handler, and a smaller Decider model can assess reports in either setting. The trace shows which events call the frontier model back.

The loop from the figure:

```javascript
for (const check of checks) {
  const r = await run(check)
  if (!r.ok) return r
}
```

What if the scope of the work exceeds what any single agent can accomplish alone? Two agents can be quite differently equipped to make a decision by virtue of the models driving each agent, the environment accessible to them, or the cognitive state each has accumulated. Here again we encounter the principle of locality. It can be far cheaper to dispatch a decision to the agent closest to a problem than to bring another agent up to speed. In [Hydra](https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research), we asked an agent to divide up work among peers. As teams grew, other agents began coordinating smaller groups of their peers. They discovered that dividing up the work was itself a task that could be divided up.

### Allocating intelligence toward the efficient frontier

We began this article with the observation that intelligence is becoming abundant. Why do we spend so much effort economizing on it?

As models improve, our users expect Perplexity to perform the work they already entrust to us faster and at lower cost. For the same time and money, they’d like to delegate considerably more ambitious work. As intelligence architects, our job is to continually push out this efficient frontier.

A common thread throughout our new harness design is the latitude we afford models in allocating their own intelligence. Models decide when to cede and reclaim control of computation, which events merit their attention, which decisions to delegate to specialized models, and how to distribute work among their peers.

We suspect that deciding when, where, and how to expend intelligence will itself be among the most intellectually demanding tasks we delegate to models.

## Conclusion

One of the great virtues of a general-purpose computer architecture is how late it allows us to specialize. We can manufacture a processor years before we have any idea of what programs it will ultimately run.

Intelligence architecture affords us an even greater luxury. We can design an instruction set, a memory hierarchy, and an execution environment in advance, while deferring increasingly sophisticated decisions about their use to models at runtime. In this way, we allow the system to self-specialize and evolve with the problems it’s being asked to solve.

What kind of computer have we built? That depends on what you’d like it to do.

## Citation

BibTeX

```
@online{perplexity2026IntelligenceArchitecture,
  author = {{Perplexity} and Jack Ma and Andrei Andronache and Raju Kakarlapudi and Sergei Chusovskoi and Jimmy Dinh and William Gervasio and David Zeng and Johnny Ho and Denis Yarats and Jerry Ma},
  title = {{The emerging computer architecture of intelligence}},
  date = {2026-12-17},
  url = {https://www.perplexity.ai/hub/blog/intelligence-architecture}
}
```
