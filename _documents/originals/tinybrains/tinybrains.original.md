# TinyBrains: introduction

TinyBrains is a competition for small neural networks that play strategy games. Your goal is to
**build the smallest brain that plays well**: choose what it sees, train it to make useful
decisions, and find out how it performs against other competitors’ models.

You train and test your entry, then submit it to the arena. TinyBrains runs the matches and keeps
the rankings, and you read the results and replays to decide what your next version should improve.

## The first game: Ants

In **Ants**, your model commands a colony on a grid that wraps in both directions. Your ants
explore, gather food to grow the colony, defend your hills and attack enemy hills. You see only the
area around your living ants, and all players choose their moves at the same time.

Hills decide the score: you earn points for razing an enemy hill and lose one for each of your own
hills you lose. Food and combat score nothing; they are how you get to the hills. A strong model
balances exploration, growth, coordination and defence while it sees only part of what its
opponents do.

Start with [Ants](https://tinybrains.dev/docs/games/ants.html) for the game overview, then read [the world](https://tinybrains.dev/docs/games/ants/world.html),
[a turn](https://tinybrains.dev/docs/games/ants/turn.html) and [ending and scoring](https://tinybrains.dev/docs/games/ants/scoring.html).

A finished ladder match, replayed from its recorded actions by the cartridge that refereed it. The platform records one of these for every match on the ladder.

## What you build

A version has two parts, which you submit together:

- **`model.onnx`**: your trained neural network, exported as ONNX.
- **`manifest.json`**: your graph’s inputs and outputs, and one declarative **adapter** per input
  that turns the game’s observation into that tensor.

The game defines [what your model can see](https://tinybrains.dev/docs/models/observation.html) and
[the actions it can take](https://tinybrains.dev/docs/models/actions.html). You choose the tensor representation and the network
architecture, and the [manifest](https://tinybrains.dev/docs/models/adapters.html) connects those choices to the game. You write
it in JSONLogic with tensor operators, the expression engine the platform runs its own logic on.
The referee owns the action side: it reads your policy head, so the channel order is a rule of the
game and you write no program for it.

Size counts both files. **Your weight class is the two files’ bytes, added together.** The platform
compresses nothing, so no way of packing your weights into the file understates the total. An
operation budget and a turn deadline also apply, and an entry has to fit its class and play within
both. [Model format](https://tinybrains.dev/docs/models/format.html), [weight classes](https://tinybrains.dev/docs/models/weight-classes.html) and
[limits and budgets](https://tinybrains.dev/docs/reference/limits.html) give the requirements.

## How to participate

1. **Choose a season.** Read the game’s season rules, eligibility requirements and submission
   window. Each version you submit belongs to one season.
2. **Learn the game and build your entry.** Train your model, export it to ONNX, and write the
   manifest that declares and feeds it.
3. **Test before submitting.** The `tinybrains` CLI links the two libraries a node links, so it
   takes admission’s measurements on your machine: the tensors your adapters build, what they
   charge, whether the graph accepts them, and a whole match through the real engine. See
   [testing before you submit](https://tinybrains.dev/docs/models/testing.html).
4. **Submit and upload.** Name your entry once, submit both hashes against it, and `PUT`
   `model.onnx` and `manifest.json` to the one-shot URLs the submission returns. See
   [submitting a version](https://tinybrains.dev/docs/competing/submitting.html).
5. **Complete admission and the trial.** The platform re-hashes what you uploaded, reads the graph,
   probes it, and runs your manifest over the game’s reference observations. A verified version
   then plays an unrated trial, and a version that passes becomes active and enters ranked matches.
6. **Review and improve.** Find weaknesses in your match results, replays and rankings, and submit a
   new version while the season’s submission window is open.

The [trial](https://tinybrains.dev/docs/competing/trial.html) checks that your entry can play, and **you do not have to win it**:
a completed trial passes if your version stays below the forfeit strike limit. If admission or the
trial rejects your entry, read the reported reason and fix the problem before you submit again.

## How competition works

The matchmaker pairs active versions without any action from you. Each of your models has one rating,
on the **Open ladder**, where models of every size compete. Your class ranking is your place on Open
among models of your own size, so it shows how well you play within a size budget. Ratings come from
match results, and the matchmaker picks opponents and maps to measure how strong each version is.

A new version that passes its trial replaces that model’s previous active version in the same
season, and the previous version can keep competing while the platform checks the candidate.
[The life of a version](https://tinybrains.dev/docs/competing/version-life.html) covers promotion and withdrawal, and
[ranking](https://tinybrains.dev/docs/competing/ranking.html) covers how ratings carry forward between versions.

Play can continue past a season’s submission deadline. After submissions close, matches go on until
ratings settle, unless an administrator closes the season. Final standings stay available, and you
enter a later season by submitting to it or re-entering a model as it stood. A game can run several
seasons at once, some of them restricted to a class or a cohort. [Seasons](https://tinybrains.dev/docs/competing/seasons.html) has the full lifecycle.

## Start here

This book is for competitors who build and enter models. Follow the [quickstart](https://tinybrains.dev/docs/quickstart.html) for
the entry sequence, or begin with [Ants](https://tinybrains.dev/docs/games/ants.html) for the decisions your model has to make.
As you iterate, [matches](https://tinybrains.dev/docs/competing/matches.html) and [replays](https://tinybrains.dev/docs/competing/replays.html) show how your
versions play, and the reference chapters give exact requirements and rejection reasons.

# Weight classes

TinyBrains groups entries by the size of the two files you submit. Admission assigns your class;
you do not choose it when you submit. Every active entry carries one rating, on the Open ladder.

## The classes are the season’s

**A season declares its own size limits, so read them from the season you are entering; this page
shows the defaults.** The API returns them on every season it reports: `GET /v1/games/{game}` and
`GET /v1/games/{game}/seasons` both carry a `weight_classes` table. The site shows them on the home
page and beside your entry. A season may also offer only some of the classes. A focused season
might run Nano alone, and admission rejects a model that measures into a class the season is not
running with `CLASS_NOT_OFFERED`, a different refusal from being too large for every class.

These are the platform’s starting limits, and a new season takes the previous season’s limits as
its default:

| Class | Maximum measured size | `memory_flat_bytes` | `memory_cell_bytes` |
| --- | --- | --- | --- |
| Nano (`nano`) | 16 KiB = 16,384 bytes | 0 | 0 |
| Micro (`micro`) | 128 KiB = 131,072 bytes | 0 | 0 |
| Mini (`mini`) | 1 MiB = 1,048,576 bytes | 0 | 0 |
| Small (`small`) | 8 MiB = 8,388,608 bytes | 0 | 0 |
| Large (`large`) | 64 MiB = 67,108,864 bytes | 0 | 0 |

The last two columns are the class’s memory. 0 and 0 is no memory, and that is the
default.

Limits are inclusive. Under the table above, an entry of 16,384 bytes is Nano and one of 16,385
bytes is Micro. An entry over the largest class the season offers is too large for that season.

**Your class limits size and the memory it allows.** No class caps compute or rations how much arithmetic
your graph may do. The game’s turn deadline bounds that: 1,000 ms for Ants, **yours alone**, since
each seat is its own call. A graph too slow to answer in time misses the turn and takes a
[strike](https://tinybrains.dev/docs/competing/matches.html). Admission reports your inference time on the reference set,
and rejects you for time only when its probe at your `probe_dims` does not fit a turn at all.

The size limits belong to the season, so **a class result is comparable within its season, and
across seasons only when their limits match.** Two seasons with different Nano limits ran two
different competitions, and the standings say which limits each one played under.

## Memory

A class may let a model carry a [memory](https://tinybrains.dev/docs/models/memory.html) from one turn to the next. Two numbers in the
season’s class table set how much, and on a board of `rows × cols` cells the cap is

```text
memory_flat_bytes + memory_cell_bytes × rows × cols
```

**A season sets them, and both default to 0**, which is no memory: admission refuses a model that
declares a memory output in such a class with `MEMORY_NOT_ALLOWED`. In the API, each entry of a
season’s `weight_classes` carries `memory_flat_bytes` and `memory_cell_bytes` beside `max_bytes`,
and an entry without them means 0. The site shows a class’s memory beside its size limit wherever
it shows the limit, and the maps page shows what that allows on each board. A season’s classes are
fixed once it opens, so a model admitted under a cap plays the whole season under it.

A season may allow at most 262,144 flat bytes and 16 bytes a cell. Admission prices your memory at
the smallest board and the largest, as [the cap](https://tinybrains.dev/docs/models/memory.html#the-cap) explains, and **memory does not
count toward your size**: your class is still decided by the two files’ bytes.

## How many parameters fit

The metric counts raw bytes, with no compression in between, so the number of parameters that fit
depends on the dtype you export in:

| Initializer dtype | Bytes per parameter | Relative capacity |
| --- | --- | --- |
| `float32` | 4 | 1.00x |
| `float16` | 2 | **2.00x** |
| `int8` | 1 | 4.00x |

**Exporting float16 weights doubles the model your class holds**, at no cost you would notice. Keep
the graph’s compute in float32 by casting each initializer back at its use; the runtime folds that
cast away when it optimises the plan. You need no new operator, since `Cast` is on the allowlist. In
a measured comparison, the float16 graph chose the same move as the float32 one on every ant of
three matches.

Subtract your manifest first. The baselines’ manifest is 930 bytes: 6% of a Nano budget, and
negligible in the larger classes.

Two worked examples, from the platform’s own baselines:

|  | Parameters | `model.onnx` | `manifest.json` | `S'` | Of its cap |
| --- | --- | --- | --- | --- | --- |
| `nano-bc` | 3,006 | 11,350 | 930 | 12,280 | 75% of Nano |
| `micro-bc` | 24,077 | 53,495 | 931 | 54,426 | 42% of Micro |

## The deadline limits a big model before the class does

The table is generous at the top, and the turn is tight. **Your seat owns the whole turn**:
1,000 ms, one `model_infer` call per seat with its own deadline. Even so, **a fully convolutional
network over the largest Ants board runs out of turn long before it runs out of bytes.** To fill
Mini and above, spend parameters where they cost less per turn: at a reduced resolution, or in a
lookup the graph reads without multiplying. A wider copy of the same network runs out of turn first.

A convolution applies every parameter at every cell, so bytes and arithmetic move together, and no
tuning separates them: one parameter costs one multiply-accumulate per cell, `2 × cells`
arithmetic operations, and the kernel size, the grouping and the dtype leave that ratio unchanged. A class cap is a budget in bytes and the
turn is a budget in arithmetic, and the two run out at different sizes.

Admission refuses only a model whose probe at its `probe_dims` takes longer than a turn
([`PROBE_TOO_SLOW`](https://tinybrains.dev/docs/reference/rejection-reasons.html)). A model that fits but runs close to the
line finds out in play, where each missed turn is a [strike](https://tinybrains.dev/docs/competing/matches.html).

## How admission decides your class

The [size metric](https://tinybrains.dev/docs/models/format.html#how-size-is-measured) is `bytes(model.onnx) + bytes(manifest.json)`.
Admission chooses the smallest class whose size limit contains that total **in the season you
submitted to**. Admission makes no second check and never moves you to
another class for more compute, since a class rations no compute.

Measure the pair’s bytes. An estimate from parameter count misses graph metadata, an exporter’s node
names and the manifest’s own length, which all count, and a larger manifest can push an unchanged
network into the next class.

## The Open ladder

Open is the single rated ladder, and it spans every size. Each entry has one rating on it, and every
match updates that one rating, whatever classes it paired.

A weight class is a **view** of Open: it ranks you among versions in your size class, drawn from the
same rating rather than a separate one. So compare entries of different sizes on Open directly, and
read a class view to see how you rank among your size peers.

## Choosing what to enter

Begin with a model you can train, inspect and run without surprises. Measure size early, leave
operation-budget headroom for larger observations, and watch your inference time against the turn
deadline. Verify every basic board (together they span the game’s limits) before you optimize for a
boundary.

Unused bytes within a class earn no score bonus. Size is the constraint you engineer against, and
[ranking](https://tinybrains.dev/docs/competing/ranking.html) comes from game results. Compare revisions by both their
measured size and their match performance.

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=49776523> · 116 points and 41 comments at the time of capture.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

15yrs back I participated in "Google Ants AI Challenge 2011", an ai programming competition, hosted by the University of Waterloo, and I ranked #127 (#1 in my country). The competition gave me a huge learning oppurtunity where developers across the world came to a forum and discussed various techniques.

Now, I've built a similar platform to bring back the fun of building a small neural network that can play the game well. Neural Network optimization seems to be much more fun.

Plz share your feedback to improve the platform and add more games.

### 2

> Nice. I was 72nd. Working in AI research today and still making ai for games as a hobby (tfmbot.com is an ai i’m working on for my favourite board game terraforming mars).

Thanks for sharing. I remember #1 xathis had a score, big leap ahead of others. The difference in techniques in top 100 was almost the same.

### 3

> Cool idea!
>
> It would help to delete all the text on the page, and write it without AI.
>
> For example, "model and manifest bytes together pick the class; every version also plays on Open"

Thanks for the feedback. I’ll take that as top priority.

### 4

> Also:
> <https://screeps.com/>

Thanks for sharing. The primary reason building this website is to learn small neural networks and tuning.

### 5

> This looks fun. How small are the networks you're aiming for?

Each season has a different weight size restrictions. Currently open season is for a full production test.

### 6

> Pretty neat! I'm considering entering some models. How long will you be running these competitions?

The current season is a public beta and ends by end of the month. After that am considering 3 month seasons.

### 7

> This looks fun. How do you evaluate the networks — is it purely based on game performance, or are there other metrics like size and inference speed too?

Glad you like it. The evaluation is based purely on game performance. However each weight class is evaluated separately. Nano, micro, mini, small, large and open class.

### 8

When you submit a model it participates on both its weight class and the open class

### 9

> OMG!
>
> Just yesterday I published my reworked GoNEAT library that implements HyperNEAT combined with phased search and backpropagation [1].
>
> But it's kind of impossible to enter for me because of the hard pytorch requirements :( would love to see the project as a gym, so that you can run your own ANN design algorithm.
>
> I get that most data science […]

Where do you see a hard  requirement? I have added support for ONNX model upload for now and would love to extend support for other formats. How you build the model is totally upto you. I don’t check anything other than format and inference time and model size.

### 10

> OMG!
>
> Just yesterday I published my reworked GoNEAT library that implements HyperNEAT combined with phased search and backpropagation [1].
>
> But it's kind of impossible to enter for me because of the hard pytorch requirements :( would love to see the project as a gym, so that you can run your own ANN design algorithm.
>
> I get that most data science […]

Saw your repo and understood you question better. The requirement are now limiting Neural Networks only, not a direct algorithm implementation

### 11

> Nice work, the new site looks great.
>
> Can you give more background on the Ants game?
>
> I didn't find it on the current site or the older one.
>
> Was the game inspired by anything like agent-based simulations?
>
> I'm not super interested in what the tech industry is calling "agentic" AI, but I am interested in collective intelligence, see David Ha's […]

Unfortunately the competition site is mostly down and couldn't find much about the old competition other than the participants blog articles. Do a search on "Google Ants AI Challenge - post mortem", and you get a lot of articles around the game.

Thanks for sharing the research. I tried implementing a per Ant decision making model, but gave up as the training time was much longer compared to the current baseline. I think I should rethink the idea.

### 12

> > Your class is measured, not chosen
>
> > model and manifest bytes together pick the class
>
> What?
>
> How hard is it to write something like "your weight class is determined by the total size of the model and manifest" (if I understood it correctly).
>
> Current version both sounds very AI-sloppy and is ambiguous.
>
> The doc page [0] is even more painful to read.
>
> [0] <https://tinybrains.dev/docs/models/weight-classes.html>

Thanks for your feedback. I’ve fixed most text now. I did use AI to create the documentation earlier out of rush but now cleaned up everything.

### 13

> I remember the Google Ants challenge being pretty interesting. What made you choose strategy games for the new competition instead of something simpler like classic board games?

I wanted to build games that are multiple-decision and control many things for each turn
