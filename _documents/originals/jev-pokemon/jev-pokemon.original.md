# Show HN: Jev Plays Pokémon Red

Hacker News, 2026-09-25. Posted by pancomplex. 282 points at the time of capture.

Link in the post: <https://jev-pokemon.vercel.app/>

## Post

Hey HN! Wanted to share a fun project I've been hacking on. Given Jev can make decisions really fast (but not fast enough to play Doom yet sadly), I wanted to try and push it to play a more complex game than Tetris. So I went with Pokémon.

I've spent endless hours playing this game as a child so building this was a ton of fun.

I open sourced everything in case you want to hack on it yourself here: <https://github.com/christianmat/jev-pokemon>

The game is being streamed live including the tokens and cost - hopefully we get all the badges and don't get stuck in a cave :)

## Final statistics

*Archive note: from the project page after the run ended, <https://jev-pokemon.vercel.app/>. The page describes itself: "Jev, an AI decision model, plays Pokémon Red all the way to the Hall of Fame."*

| Run | Value |
| --- | --- |
| Total time | 37H 40M |
| Decisions made | 16,150 |
| Input tokens | ~39.2M |
| Total Jev cost | ~$1.65 |
| Median decision time | 0.4S |
| Opponents fought | ~1,660 |
| Team wipes | 16 |
| Elite four attempts | 15 |
| Toughest stretch | VICTORY ROAD |

Final team: Charizard 83, Graveler 62, Nidoqueen 45, Beedrill 44, Haunter 39, Primeape 29.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> That's actually fun to watch. Did you experiment with nicknaming before you turned it off? I'd be a little curious to see how it behaves.

Jev can't come up with original text, but I did consider giving it a list of hilarious names.

### 2

> This is kinda chill to have in the background. I wish there were livestreams showing live reasoning of top models which are currently trying to solve cancer or whatever. Imagine the pogs in chat when it does.

People need to be live streaming their AI more!

### 3

> Looking at the diagram in the gh repo, it looks like this is entirely jev. Are there any examples of people having a big model like Fable handle high level goals?

Frontier reasoning models do pretty well in Pokemon: <https://github.com/benchflow-ai/pokemon-gym>

The interesting thing here imo is the cost and latency. So far we're at 4 badges for less than $0.5

### 4

> >but not fast enough to play Doom yet sadly
>
> Did I miss something?  I thought one of the demo videos was it doing pretty decent at the first level of Doom?

In my experience it was too slow to do an FPS with 30 ticks per second reliably. It gets killed too fast.

### 5

> This is so interesting to watch. For a couple minutes I was in awe of how quick and cheap it was. Then I saw just how bad the decision are and how it would get stuck in strange loops of going in and out of the same door to no end.
>
> This seems like a technology heading in the right […]

Like others have mentioned in this post, I think a mix of models like Jev for simple stuff + a smarter reasoning model for more strategic thinking is the optimal solution. This experiment however is purely Jev. Which sometimes can be kinda dumb.

### 6

> Sure it can, just ask it for next char or "done" in a loop

I just took your advice and added it to the list of Jev decisions. Watch it name its next Pokemon!

### 7

> What's not clear to me on the video is whether jev is doing the button presses for controlling the character to move around.
>
> The "Jev calls" counter only seems to increment at junction points like battles, conversation prompts, menus etc.
>
> Is something else moving the character around?

It's connected to the ROM of the actual game, so it can see a lot of things. It has multiple tools available, including being able to move to coordinates.

All in the OSS repo if you wanna play around with it: <https://github.com/christianmat/jev-pokemon>

### 8

> Yeah I would have expected it to only decide which button to press, not something abstract like the choice of "go east to lavender town" for the goal of "in lavender town, climb the pokemon tower"

That was how I first implemented it. Jev sadly never left Pallet Town.

### 9

> I wish jev took in images so we could do this generically for any game, without memhacks. I'm sure that's coming.
>
> You could front this with an image -> text model but that would be much lower quality vs latency, and the whole point of doing it with a decision model is remove the latency.
>
> Games are a really interesting […]

Agreed this would be super cool and I do see that coming in the future. But Jev-level latency just isn't there yet with full images.

### 10

> It is impressive, but all the hype and fake demos are selling it as a model that is as smart as frontier reasoning LLMs in the decisions it makes yet much cheaper and much faster, which is not true.

Nothing fake here and fully open source if you wanna take a peek. It does make a bunch of mistakes, often. But it eventually recovers!

<https://github.com/christianmat/jev-pokemon>

### 11

> Great work!
>
> Super cool to see it do the whole game. I spent my fable budget building something similar this week but only drove it to Brock. I like the "current focus" framing too.

Thank you! And interesting data point on Fable burning out on tokens so early.

### 12

> Jev is for single shot classification, not multi-step RL environments with delayed reward and explore/exploit. My guess is it would go through the door with high confidence every time unless you change the input to add the history.

This runs entirely on Jev as the only AI with a typescript harness that feeds it selective context.

### 13

> The choices Jev has here feel very railroady, it seems like something very significantly dumber could beat the game with these options.

I challenge you to fork the repo and solve it faster using less tokens/cost than Jev :)

### 14

> I also tried to create a “Jev plays Pokémon” but with minimal additional context outside a move history and what is available in memory from the emulator, so no pathfinder, predetermined game path, etc. I can safely say that this experiment failed however, and Jev was not able to even get to Professor Oak’s lab to get a starter.
>
> Props […]

Thank you. What I realized is that Jev is incredibly powerful for the decision making part of it when presented with a scenario that gives it a little context. It looks like we’re gonna be able to beat this game for under $2 of tokens. This is what blows my mind

### 15

> with such a fat harness, this is more like watching a walk thru play the game.

Fair point, but I’d challenge anyone to build an ai or hard coded engine that, even following a walkthrough, completes the entire game for under $2 in tokens

### 16

> Where does the "goal" come from? Is it just known based on different positions in the game? Otherwise it seems like it would require text generation.

I wrote down a series of 33 high level goals + some sub goals for completing the game

### 17

> I'm watching this. After 6 hours it managed to solve the rock boulder puzzle and now it's trying to break the Elite Four wall with its face. I'm no pokemon expert, but I'd say that no way in hell it beats them with this team composition. It has to take a step back, re-compose or at least re-train for overall […]

It has the option to go back and level up its pokemons + switch it up. Hopefully it gets the same idea as you soon!

### 18

> It's quite a long term plan it has to make:
>
> - establish a composition
>
> - train the selected composition to an appropriate level
>
> - ration PPs through 5 fights
>
> - ration items through 5 fights + globally (you can run out of money)
>
> - maybe even switch the order of pokemon on the list? Poor Graveler
>
> I'm not sure it […]

It has continued to surprise me throughout all of this so hopefully it will again

### 19

> It got to Lance. It's Charizard is pretty strong. If it would just HEAL between fights I think it could do it.
>
> I predict it will keep trying and failing without changing strategy until the team is so overleveled that brute force works.

The next version I make should take advice like this from the chat
