# Needle 3

Cactus Compute, release page. Captured 2026-12-26.

Today we release Needle 3: a foundation model for mobile, wearables, robots, smart home, automotive and microcontrollers. The whole model is a single **8-29 MB** binary built on our [Simple Attention Network](https://cactuscompute.com/blog/simple-attention-networks), and we trade general chat capacity to **beat models 10x its size** on mobile tool calls and match 2-3x bigger models on extraction.

**Tool calls**

Given the functions your app exposes, Needle picks the right ones and fills every argument from what the user said. Ask for two things and you get two calls in order; ask for something no tool covers and you get an empty list, not a guess.

**Structured extraction**

Declare a shape, hand over messy text, get typed fields back: an invoice, a booking, a notification, a form. The decode grammar guarantees the output parses. Extraction generalised well to classification problems too.

**Text embedding**

The same model returns a vector for a sentence, so an app can search, match and route locally: find the note you mean, pick the tool closest to a request, collapse duplicate alerts.

What that looks like in a product:

**Smart home**

Go from pressing buttons to talking to the house. "Dim the bedroom and lock up" becomes two calls, executed offline, with no hub round trip.

**Robots**

Give a vacuum or a small robot nuanced instructions: "clean the kitchen but leave the bedroom", "go back to the dock when you are done". Each becomes a sequence of moves it can execute.

**Phones**

An assistant that acts on the device instead of answering: make an album from last weekend's photos, open a site, dim the screen, find the lease in your files.

**Wearables**

Read a notification into structured data on the wrist: a card charge into merchant, amount and date; a message into a reply; a complaint into a sentiment flag.

**AR glasses**

Navigation and nearby search from a short request, with no phone or network in the loop.

**Automotive**

Climate, media, navigation and calls from requests in the cabin, with the tool set pinned so it survives a long drive's worth of conversation.

**Computers**

Plain-English control of the machine in front of you: draft the mail, start the timer, copy the address, open the tab.

**Search and matching**

Embeddings that never leave the device: semantic search over notes, messages and documents; a query matched to the closest of hundreds of tools; near-duplicate alerts merged on a watch.

## Model

[Intelligence laddering.](https://cactuscompute.com/blog/intelligence-ladders) Every layer of Needle 3 is a sub-network with monotonically increasing capacity. Developers can choose the right size from the 2-layer (2L) subnetwork to 20 layers (20L). Each subnetwork is amenable to fine-tuning, such that 4L can match DeepSeek V4 Flash when tuned on downstream tasks for one epoch. Intelligence laddering produces 9 to 29 MB CQ2-bit binaries and supports a wide range of tiny devices.

**Inputs**

Text prompts, plus tool definitions or an extraction schema

**Outputs**

Structured JSON with tool calls or extractions

**Model**

29-121M Laddered Simple Attention Networks, CQ2 quantisation

**Training**

360B tokens of proprietary structured dataset

**Speed**

400-4k tokens/s decode and 1-10k tokens/s prefill on a Raspberry Pi 5

![Figure 1](../../../_media/needle/fig1.png)

### Laddered Simple Attention Networks

Figure 1. The architecture spends over 2x fewer MFLOPs per token than a transformer of the same configuration.

![Figure 2](../../../_media/needle/fig2.png)

Figure 2. Needle 3 beats models 10x its size on mobile tool calls and matches models 2-3x its size on extraction. Needle 3 subnetworks (20, 16, 8 and 4 layers) run through the shipped CQ2-bit binary, baselines at f16 under vLLM, DeepSeek V4 Flash through its cloud API. The line joins the Needle models.

## Get started

Install the Python package. The inference engine is fetched once from Hugging Face and cached; there is nothing else to build.

```
pip install cactus-compute
```

Needle reads your tool descriptions to decide what to call and how to fill arguments, so describing them well is the whole game.

**Simple**: decorate a function. The signature gives the argument types, the docstring is the tool description, and `run()` completes the loop: the model picks the call, Needle executes your function, feeds the result back, and returns the final response with the executed tool results attached as `results`.

**Route by pattern**: when a description cannot enumerate every phrasing, give a tool `triggers`, regular expressions matched against each request. A match restricts the decode to the matched tools and requires a call, so the request reaches the tool you named instead of being refused or misrouted, and the call ships even below the confidence floor. A match restricts the whole turn, so a catch-all should exclude the nouns other tools own, e.g. `^(?![\s\S]*\b(lights?|doors?)\b)[\s\S]*\b(turn|switch)\b[\s\S]*\b(on|off)\b`; then "switch the fan on and dim the kitchen lights" still reaches both tools.

python

```
from typing import Literal

@cactus.tool(triggers=[r"\b(turn|switch|power|flip)\b.*\b(on|off)\b", r"\btoggle\b"])
def control_device(device: str, action: Literal["on", "off", "toggle"]):
    "Switch or toggle any named smart-home device."
    return {"device": device, "action": action}

agent = cactus.Cactus(tools=[control_device, get_weather])
agent.complete("toggle the garage door")
# function_calls [{"name": "control_device", "arguments": {"device": "garage door", "action": "toggle"}}]
```

**Extraction**: to pull structured data out of text, declare the shape and call `extract()`. Pass a Pydantic model and you get a typed object back.

Every turn returns one JSON object:

json

```
{
  "type": "call",
  "success": true,
  "error": null,
  "error_code": null,
  "function_calls": [ { "name": "set_lights", "arguments": { "room": "living room", "on": true, "brightness": 30 } } ],
  "reasoning": "'living room' -> room; 'dim' -> on true, brightness 30",
  "confidence": 0.94,
  "prefill_tps": 4300.0,
  "decode_tps": 850.0,
  "peak_ram_mb": 28.5
}
```

**Confidence gating and routing**: every response carries a `confidence` score from a calibrated head, and the engine already applies a floor of 0.1. Below it, the call is withheld into `suppressed_calls` and `function_calls` is empty. Above it, the score is yours to route on: act at once when it is high, show the call and ask when it is middling, and treat an empty result as a refusal. A tool with `triggers` always produces a call for a matching request, so the score is what tells you whether to run it or confirm it.

python

```
r = agent.complete(user_text)
calls = r["function_calls"]
held = r["suppressed_calls"]

if calls and r["confidence"] >= 0.7:
    execute(calls)                                   # sure: act
elif calls or held:
    confirm(calls or held, r["reasoning"])           # unsure: show the call, ask
else:
    say("I can't do that here")                      # nothing to do: refuse
```

**Writing tools**: the model reads a schema literally, so a narrow tool with a plain description beats a broad one. One tool per action, described by the actions it covers ("Turn a room's lights on or off") rather than a category. Name enum options after what a user says (`action: ["increase", "decrease"]`) and keep synonyms in the description. Give a required argument a `default` when a request may leave it out; a required argument with no default and no evidence in the request is withheld rather than guessed. Put value formats in descriptions (`"City, ST"`, `"e.g. T-1042"`). Add `triggers` to intents that must always reach a tool, and keep the toolset per turn small, since every extra tool is a chance to misroute.

**Fine-tune**: the Python package is the quick path. LoRA on the frozen base at the full 20 layers, then a 4-bit `.cact` of any subnetwork that runs on the same engine.

The guides go deeper: [designing tools](https://cactuscompute.com/blog/designing-tools-for-needle), [confidence](https://cactuscompute.com/blog/needle-confidence), [extraction](https://cactuscompute.com/blog/structured-extraction-with-needle), [fine-tuning](https://cactuscompute.com/blog/finetuning-needle), the [Python reference](https://cactuscompute.com/blog/needle-python-docs), [supported devices](https://cactuscompute.com/blog/needle-supported-devices), the [.cact format](https://cactuscompute.com/blog/cact-format) and [porting Needle](https://cactuscompute.com/blog/porting-needle). Source is on [GitHub](https://github.com/cactus-compute/cactus).

## Cactus Platform

Needle was designed to be customised. Its capacity is a ladder, and a subnetwork as small as 2 layers, fine-tuned on one product's tools, runs optimally on devices far smaller than the full model needs. Constraining the capacity to a narrow, well-defined task is what lets it reach frontier-level accuracy there: fine-tuning on DroidCall lifts every subnetwork by 18 to 36 points, and from 4 layers up the tuned subnetwork passes DeepSeek V4 Flash, starting at 29M parameters (Figure 3).

![Figure 3](../../../_media/needle/fig3.png)

### Every subnetwork, fine-tuned on the platform

Figure 3. Each Needle 3 subnetwork before and after fine-tuning on the platform, base and tuned both scored with forced calls, against DeepSeek V4 Flash through its cloud API.

Numbers shown in Figure 3 (DroidCall accuracy, %; the dashed line for DeepSeek V4 Flash is at 60.5):

| Subnetwork | Needle 3 base | Fine-tuned on DroidCall |
| --- | --- | --- |
| 2 layers, 25M | 20.5 | 56.5 |
| 4 layers, 29M | 34.5 | 62.5 |
| 8 layers, 52M | 42.5 | 68.0 |
| 16 layers, 98M | 49.5 | 69.0 |
| 20 layers, 121M | 52.0 | 70.0 |

*Archive note: the table above was typed from the chart. In Figure 2 only one value is printed: 75.4% for DeepSeek V4 Flash.*

The [Cactus Platform](https://cactuscompute.com/dashboard) is the full path: Cactus datasets, the 2-bit quantisation behind the shipped model, evaluation design and tracking, full-depth fine-tunes and dataset management, all on our infrastructure and training pipeline, no need to build your own.

## Deploy

Every deployment target ships a prebuilt engine under 1 MB that loads the `needle3.cact` weights at start. `cactus build` fetches the engine for a platform and puts the weights beside it, at the full 20 layers or any smaller subnetwork:

| Target | Platform folder | Ships |
| --- | --- | --- |
| macOS | macos-arm64 | cactus CLI, libcactus.a, cactus.h |
| Linux | linux-x86_64, linux-arm64, linux-armv7, linux-riscv64, linux-mipsel | cactus CLI, libcactus.a, cactus.h |
| Windows | windows-x86_64, windows-arm64 | cactus.exe, libcactus.a, cactus.h |
| Android | android-arm64, android-armv7, android-riscv64 | cactus CLI, libcactus.a, cactus.h |
| iOS | ios-arm64, ios-sim-arm64 | libcactus.a, cactus.h |
| tvOS, watchOS | tvos-arm64, watchos-arm64 | libcactus.a, cactus.h |
| Browser | wasm | cactus.js, cactus.wasm, cactus.h |
| WASI component | wasm-component | cactus.component.wasm, cactus.wit |

One folder per target; `cactus build --platform` downloads it and places `needle3.cact` beside the engine.

sh

```
# engine, header and weights for this Mac
cactus build --platform macos-arm64
# an 8-layer subnetwork for a Pi
cactus build --platform linux-arm64 --layers 8 --out ./pi
# a tuned archive
cactus build --lora adapter.safetensors --out tuned.cact
```

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=49748553> · 236 points and 93 comments at the time of capture.

## Post

Hey HN, Henry from Cactus here.

We submitted Needle 2 here a few weeks ago, and the feedback in the discussion thread was incredibly valuable, thanks! Thanks to all that feedback, we’ve been able to move quickly to release Needle 3 and I'd love to hear what you think again.

The key features:

1) Automation (tool calls & structured JSON output): Needle still doesn't chat by design, its quite challenging to pack general capacity into such small models, so we focus on tool calls and structured JSON. If no tool you declared fits the request, you get an empty list back (note for when playing with the demo).

2) Intelligence Laddering: Every layer (2 to 20) is a deployable subnetwork, so one set of weights, 25 to 121 million parameters at 2-bit, shipping as 8-29MB binaries. On a Raspberry Pi 5 it decodes at up to 4k tokens/sec and prefills at up to 10k.

3) Monarch Hadamard MLP: replaces the dense FFN with three learnable Walsh-Hadamard-initialized Kronecker (Monarch) factor pairs interleaved with per-channel diagonal scales, fixed permutations, a SiLU nonlinearity, and a rank-8 input-conditioned gate, so each token gets a fully mixed nonlinear transform of its d_model channels at O(d√d) parameters and compute instead of the O(d²) a dense 4x-expansion MLP would cost.

4) Performance: On Mobile Actions (phone commands, scored on the exact call) the 20-layer model gets 86.0 through the shipped 2-bit binary; LFM2.5 1.2B is at 82.4, Qwen3.5 0.8B at 76.0, Apple's on-device model at 57.6, all at f16. More results on the link, we do not win everywhere ofc.

5) Multilingual: Needle 3 now supports English, French, Spanish, German, Dutch, Italian, Polish, with more languages coming.

6) Finetuning: You can achieve DeepSeek v4 Flash grade performance on a narrow task with just 4L, stress on "narrow task", we found that production users often prefer tuning before production.

7) Triggers: Grounding is a common challenge for tool call, at least for Needle 2, so we added support case-insensitive regular expressions matched against each request to gate false negatives.

8) Confidence: Every response also carries a calibrated confidence score, the minimum of a judgement on the finished call and its decode probability. Act above your threshold, show the call and ask below it, or escalate to a bigger model.

9) Supported Platforms: macOS, Linux on x86-64, ARM64, ARMv7, RISC-V and MIPS32, Windows x64 and ARM, Android, iOS, watchOS, tvOS, the browser as WebAssembly, and a WASI component.

Thanks for reading and as always, thoughts appreciated!

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> None of the queries I asked worked:
>
> - "more light"
>
> - "less light"
>
> - "both doors should be locked"
>
> - "if blinds are open, open back door"

thanks for this actually, so the demo is a preset, you can edit tools descriptions and add available tools the way you want, else Needle heavily guards against false negatives, users asked for this. For this, we will update presets on our end.

### 2

> My thought, the growing number of dubious claims that a tiny model beats LLMs will make any useful innovation be overlooked.
>
> What's more important than the resource requirements is to highlight what the model simply cannot even attempt to do that general LLMs do decently well.
>
> In other words, tell me the anti use case clearly so that I don't have to find out myself.

Strong point! Needle is a task-specific model and bullet 6 stressed that it is only trained to be good on a set of narrow tasks, but I guess it could be clearer?

### 3

> Apart from fictional use cases, what is the real use case here? The pricing on some open models are absurdly low for generic tasks. For the privacy conscious it makes sense to run something like a 8-27B on local network and get the work done.
>
> Are there perhaps some industrial or agri use cases?

Fair, we gotta do a better job at explaining this properly!

So an 8-27B on a LAN box wins for generic tasks on hardware that can hold it. Needle is for hardware that can't, like plain ARMv7, MIPS32 (the Ingenic chips in cheap IP cameras), RISC-V and watches. Also, we found cost to not really be the lever for on-device models, but availability and latency.

### 4

> Wondered if it'd turn on the lights in the bathroom with these:
>
> "I need a wee" -> tries to play music because "wee" is a genre
>
> "I need a wee wee" -> starts the vaccuum in the bathroom
>
> "I'm going to the toilet" -> says it'll turn on the toilet, and I'm not totally sure what that entails.
>
> "I'm going […]

thanks for these haha, you can actually edit the tools and/or their descriptions, the demo is just a "get started" preset. But still we do have room for reasoning improvement!

### 5

> Why are you out here swinging against DeepSeek V4 Flash? Jev is your opponent here.

True! We finished Needle 3 before Jev launched. Also, we are merely chasing one DeepSeek v4 Flash capacity with a small model, DeepSeek models are really good.

### 6

> I have an idea for a use case for this, and I'm wondering if you think it makes sense or if you have any thoughts on the approach.
>
> I'm a big fan of OpenStreetMap, and I enjoy editing it from my computer. From my phone, I find it quite tedious trying to make sure I type in the phone number […]

Makes a lot of sense! declare one record with the ~20 keys as fields, cuisine and friends as enums with the common values, and the grammar can't produce a value outside the set; fields with no evidence come back empty, so the output is exactly the diff.

For "which place", query nearby POIs from location in the app and pass the candidate names as an enum field, so Needle picks rather than guesses.

Two caveats: it's text-in, so you need on-device STT first, and opening_hours syntax is the risky bit, so either put the format in the description or capture the raw hours and normalise in code.

### 7

> Hey, I’m really happy that someone is building this. I tried doing something similar a couple of months ago and came to the conclusion that the dataset was at least as important as the modeling itself. Building a good dataset is nowhere near as flashy as building a novel model architecture, but it really is critical.
>
> For instance, you want […]

100%, data was honestly most of the work, Needle 3 is trained on 360B tokens of structured data and we spend way more time on the generation pipeline than on the model. On Led Zeppelin, Needle doesn't actually need to know it, arguments are copied from the request so it just lifts the name into the artist field. The knowledge went into the engram btw, 70M of the 121M params are n-gram tables, so it can tell artist vs song without an MLP. Also yes, "play their second album" won't work, that needs the world knowledge it doesn't have.

### 8

> 8-29MB models for structured JSON output are compact yet functional.

Yes, it was really difficult to compress meaningfully intelligence down to that, and there are many limitations we are aware off and still improving on.

### 9

> from my limited tests, it can work with up to 10 tools/definitions.
>
> over that and it gets confused

Hi, thanks for the feedback! And yes absolutely less tools and better tool descriptions make a huge difference for this model.

### 10

> "turn all the lights on/off" and "it's too dark in the bathroom" worked for me, but anything less direct didn't. "it's too cold" actually made it turn the thermostat down ("it's cold" made it... turn the lights down?)! Although the confidence on the bad responses was pretty low, so it might be worth adding a threshold to the demo.
>
> Or […]

Hey, thanks a lot for this feedback, very useful and actionable for us! Quite a few of these came down to our tool definitions in the playground as well as out triggers. We updated them just now and these should be more reliable. Really this goes to show that needle shines through after putting in the work to make the tool list around it good for your use case. 
As for the reasoning, yes its main function is really to provide more words/keywords that the model can latch onto when generating the tool call response, since this is a SAN model it needs more grounding in existing context.

### 11

> I told the "car" to close the garage door and turn the car on and it didn't immediately refuse

haha i think that's a good demonstration of how external guardrails could help ground tiny models like these to prevent issues from coming up. I wouldn't trust needle to be my autopilot either (:

### 12

> "Turn the kitchen to 230°C" was executed with "confidence": 0.9015

lol well i guess you can turn the whole kitchen into an oven with needle :)

But for real usecases you are able to set explicit minimum and maximum values on the output range of numeric arguments, so that you can avoid situations like these. In this case it was hard for us to do that while keeping a broadly appealing demo since celsius and fahrenheit have different "reasonable" output ranges.

### 13

> This could be really handy for triggering admin functionality. Would be kind of nice to just quickly be able to say "Reboot <server>" to a chat instead of digging through a GUI (especially when you're remote/in the field).

Oh yeah really good use case! Definitely something to finetune the model for so that it gains better task-specific reliability, because rebooting the wrong server could easily be catastrophic.

### 14

> I tried this today for labelling - and for that task it was very bad MNLI was better - so you are going to need to match the use case for this pretty exactly. (at 29MB params one would expect that!) I'm obviously not saying labelling is a good use case :-) just adding a data point.
>
> Jev has put […]

Hey! Yeah I think for labelling the model would need to have much better world knowledge than its current size allows. Jev really is a very good model, I think it has a very strong place in the upcoming tech stacks. Really good suggestion to make a continuously distilled model, we are going to have to look into that one :)

### 15

> Also FYI doesn't run inference on Apple GPU (only for training)

Hey there, yep we found that on Apple devices specifically running on CPU is fast enough that Metal support is not needed. Thanks for flagging this though, and if usecases that would benefit from Metal support come up we will be adding it to the binaries.

### 16

> I tried the phone model:
>
> "My car crashed I need help"
>
> {
>   "'crashed' implies need for music. 'play_music' with query 'car crashed' from user's words.",
>  ...,
>  "confidence": 1,
> }

Hey, thanks for the feedback! I think this is a useful part of a demonstration so I added a 911 tool specifically to demonstrate this capability and the fact that you can guard it with triggers that make it so calling emergency is an unambiguous action given the input. This really shows that constructing the right tool set with the right surrounding setup is a priority when deploying needle.

### 17

> I'll try to get something set up to try this out. I've been working on an ESP32 based Echo replacement that sends audio back to a backend server I run, and one question I had was whether models small enough to run on a Mac Mini or even smaller hardware are good enough to handle basic tool calling functionality with […]

Hey there! If you end up trying out needle on the test suite it would be very useful for us if you could share some failure modes of the model! We are always trying to understand where the model isn't doing good and where we can make it better.

For your question on tool calling, I think you will find that the model is pretty good at simpler tool calls and parallel ones, but can struggle with implied references and multistep reasoning. These are definitely things that can improve with task-specific finetuning but for some things you just have to have a model that is properly sized. That said, we are always trying to improve the model so that it can handle an ever larger set of queries

### 18

> I don't think you're taking this seriously enough if you think external guardrails are sufficient.

well certainly the environment on the website cannot be a full product, and it isn't claiming to be that. The model, while capable in many dimensions, is also limited by its size. The website is meant to show both the capabilities and the limitations! A real deployment would absolutely need external guardrails, more thoroughly thought out tool sets with better task-specific triggers, perhaps also task-specific finetuning for better confidence grounding. And in my view that's the point of small open models! You can take it and run with it as far as you want.

### 19

> Anyone know if the model architecture overlaps with Jev, or is it just coincidence these are releasing at similar times?

As far as I know Jev's architecture isn't public (though I might be mistaken!), but it is a coincidence :)

Needle 3 has been in the making since Needle 2 launched early august, but we are very excited that Jev is bringing more attention to the problem we are trying to solve.

### 20

> “The cat puked near the refrigerator”
>
> Made the robot vacuum clean the living room. Might be good to give it an idea of where items likely are?
>
> Very cool though. I see a lot of potential.

Thanks! Certainly giving the model more context on the task it needs to perform would help it. This was actually a part of training that we improved going from Needle 2 to Needle 3

### 21

> I can’t help but wonder how well more traditional approaches would do with this. Something like a map of statements to actions, with fuzzy search - then remove what used to be the labour intensive part of this by handing it to a decent llm to generate the sentences.

That's a really good point and I think it's not yet clear how well, say, 8-30MB worth of regexs with accompanying algorithmic structure would do on these tasks. I would imagine they do quite well on a well defined task, but it would be much harder to then adapt this set to a new domain. A big part of Needle's promise is how easy it is to finetune. Ultimately I think the two approaches can be more complimentary to each other, rather than choosing only one (see triggers!).

### 22

> What kinds of things do you expect to work?
>
> Edit - I’m struggling to get anything useful. Reasoning is often utter nonsense and the actions are very often very wrong. To the point of seemingly needing very precise sentences to work at which point you may as well do regexes. Very simple things like clean one room then another with the vac fails.

Thanks for the feedback! Implications and relations are hard for the model to understand (things like go to the living room, then the kitchen, and back), so yes the cleanest use cases involve direct language. Reasoning isn't true *reasoning* in the way general LLMs do it, it is more like grounding for the model that it generates itself. This can often become nonsensical specifically when the model gets things wrong, providing signal to the confidence.

### 23

> Thanks for responding. I ran it just now and it looks like it could be useful if I change and limit the scope of the kinds of actions I need. Here is a breakdown of where it struggled vs some local models (~8-12B parameters running on a 16GB Mac Mini or my desktop's 3080), bear in mind I had Claude […]

This is extremely useful feedback for us, thanks! I think the easiest thing here that can be fixed with tool definitions is the number conversions. Additionally, the model tends to work better with fewer tools. We will definitely be focusing on better context usage and followups going forward as well.

### 24

> Is there a way to get in touch and chat about use cases? I have some low-stakes stuff I could test this against without causing a meltdown.

I think that would be very useful for us! The best way to reach us is through the founders@cactuscompute.com email

Thank you!

### 25

> What is 8 dash 29 MB? And the copy on the landing page is clearly AI generated with the “each layer a model of its own” stuff, makes little sense. The more I see AI generated copy the less it makes sense.

The model can be sliced and perform the inference using a subset of its layers. The first 4 layers alone are 8 MB, all 20 are 29 MB. Fair point on the copy, tightened it.

### 26

> I think a good "traditional" approach would look like a BM25 algorithm over an index of trigger phrases for each category, sitting behind a majority-vote classifier. The "fine tuning" would be done by reindexing the data, generating different/new phrases, and tuning the classification threshold.

I think we might look into creating a baseline like this for our future models

### 27

> A very cool project, but of course not perfect. I'd rather have 30 megabytes of phrases mapped to the *perfect and correct* control changes in a home, rather than a heuristic built around 30 megabytes. I tried to "warm the house" (increase the temperature of the thermostat), but the model actually turned the lights to a "warm brightness" - reasoninig […]

Thank you fr this. "warm the house" now goes to the thermostat. It's fair that a more deterministic system with just action phrases would be easier to debug/interpret, but I think there is room for both a model that is trained to understand meaning as well as deterministic logic aiding it. To this end, we just started exploring the idea of triggers, and are working towards expanding this even more.

### 28

> At my current company we're evaluating small models embedded directly in the web app to provide a natural language interface to the app without spending money on inference (and ideally avoid a ChatChipotle situation where people end up having free token going through our interface).
>
> And needle is one of the most promising model due to its original architecture (but […]

Thanks for considering needle. Keep in mind that you can also fine-tune the model to fit your use case more. I think this illustrates the intended deployment pretty well, where both computational resources and compute credits can both be issues for deployment.

### 29

> This is a solid improvement over Needle 2, which I tried using for a tool-calling interface to a Runescape database site. Unfortunately it's still not quite capable enough for my target compared to FunctionGemma.
>
> [code]

Thanks for testing Needle out! I'd be very interested in hearing more about the finetuning setup to see how we can make both the library's finetuning setup and the model better.

### 30

> This is incredibly cool. I tried telling it to both turn up the temperature in the home and turn down the lights in the LR and got a beautiful JSON doc.
>
> Esp paired with a small Whisper or Parakeet voice model, this enables some amazing real-world use cases in lower-power situations (car, marine, home, PLC, industrial automation). Combining with a solar/wind combo for your home could be incredibly interesting.

thanks!, let us know if you ever build it out :)

### 31

> Tool-call + structured JSON at 8–29MB is the right bet. Returning an empty list when nothing fits beats inventing a fake tool.

thanks, we improved on False Negatives this time :)
