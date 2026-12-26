# Show HN: Let your AI agents paint big arrows, boxes and text on your screen

Hacker News, 2026-10-09. Posted by franze. 421 points and 194 comments at the time of capture.

Link in the post: <https://github.com/franzenzenhofer/big-arrow-on-the-screen>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> "and they keep hitting the same wall, the part that only a human may do"
>
> Grim. If you're just there to click sudo buttons for the bot, you might as well give it root access and be done.

Claude refuses to do certain actions (enter passwords, change security settings, create new accounts on external services) even in Yolo mode running as sudo. (I tested it all on its own mac machine)

### 2

> isn't `--dangerously-skip-permissions` enough?

no, it is not the permissions that are holding the model back from above cases, it is the system prompt and / or the model itself.

### 3

> Funniest thing about this is how the arrows look like. They aren't just straight or one clear curve. If you have ever seen what Franz draws in workshops, this mix of art and a children drawing, that's how the arrows look like.
>
> I'm wondering if the AI has been trained on Franz. Which would also explain why the Terminator ends up with Manner Schnitten.

i did spare quite a lot with it of how i want the arrows to look like

the first versions looked way to professional and lost that "yes, that, exactly that, i mean it" arrow feeling that i am usually going for

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 900 words. Names are omitted.*

### Reader 1

Man, just when it seemed like we had it all. Computers were cheap, efficient and powerful. Somehow we figured out a way to accomplish tasks we already had solved except now it's 1000x more expensive, requires the combined electricity of the entire world, is reliant on someone else's rented compute, and now I need a robot to tell me what button to press. What a time to be alive.

### Reader 2

I tried to read the "Does it need Screen Recording or Accessibility?" part, but it's slopped to the point I have no clue what it's trying to say. But if it can draw on top of permission prompts, what's stopping it from drawing box that hides the "decline" button and changing the "approve" button copy?

### Reader 3

"It is an arrow, so we spent an unreasonable amount of time on how it looks."

Brilliant. This is exactly the kind of content I seek when I visit Hacker News.

Truly art.

### Reader 4

My first reaction was similar to the reaction I'd have if you told me that cockroaches had learned to unlock doors and stand on their hind legs.  But then I thought about accessibility, and the ways this could be used to help technologically illiterate or disabled people, and I thought again.

Do you remember when PCs used to come with a completely soup-to-nuts tutorial that would talk to you like you had never seen a PC before?  Things like this: <https://www.youtube.com/watch?v=3ScS4OYDfHE>

This kind of baked-in interactivity could really help in a training or disability context.

### Reader 5

SO the point of this is ... what exactly?

A big arrow to an interface element which ... has a label that explains what it does?

So...a label for a label?

### Reader 6

The README is geared towards technical people (complete with the HN screenshot) but when I see a tool like this all I can think of is how helpful this would be for my mom when I'm trying to tell her how to download and print a document over the phone

### Reader 7

The worst trend in UX in the last decade is the endless "Got it!" popups and feature notifications that distract the user from what they were trying to do.

I don't know why anyone would ever willingly want this.

### Reader 8

Literally unusable as it is. Some minimal extra features this would need:

- rainbow dripping arrows

- angrily pointing arrows

- flame-surrounded text boxes with particle effects

- the ability for the agent to play airhorn.wav at max volume, overriding existing volume or mute settings

EDIT: ayy lmao <https://github.com/franzenzenhofer/big-arrow-on-the-screen/pull/37>

### Reader 9

"and they keep hitting the same wall, the part that only a human may do"

Grim. If you're just there to click sudo buttons for the bot, you might as well give it root access and be done.

### Reader 10

I would pay good money for something like this on iPad. It wouldn't even need to be agent-driven, just a big "I want to make a bank transfer" button, that would launch the correct app and guide through the interface.

That would be a godsent for those of us with aging parents.

### Reader 11

Interesting. When I read the headline I imagined this would be a sort of thinking trace booster -- letting the agent focus its own attention on different parts of the screen. But this is cool in a different way. I bet agentic harnesses would find it useful for communicating with other agents / themselves as well.

### Reader 12

This could be great for documentation. Screenshots in docs are frequently useless because they show me a screen and say "click X" where I still have to search X visually. And I could just to dhat in the other tab I have open.

### Reader 13

Am I missing something here?

What terminal / agentic workflows spawn the demonstrated dialogue boxes that require the User to click/reject the action? Aren't most such flows actually inline UIs? And finally, if the core issue is that these confirmation boxes are tied to the terminal that triggered them, which does not autofocus, what's the point of said "big arrow" that is also lurking behind without focus?

If the said "big arrow" automatically gains focus, isn't the real fix here to just make the dialogue boxes themselves gain focus automatically? Both are similarly disruptive anyway.

### Reader 14

> SO the point of this is ... what exactly?
>
> A big arrow to an interface element which ... has a label that explains what it does?
>
> So...a label for a label?

I ran two experiments which require the `claude` CLI tool be installed.

For the first experiment, Claude stepped me through how to edit its settings.json to remove warnings from its configuration: a little clunky as I had to respond to Claude's CLI prompts to get it to auto run.

In the second experiment, Claude walked me through how to use Apple's Compressor.app to speed up a video. It walked me through dragging the file into compressor and clicking on the appropriate UI elements to do this.

So, one use case for the bigarrow skill enables Claude to step users through a relatively complex UI to accomplish a task.

There are likely more efficient ways to accomplish the tasks at hand (e.g. ffmpeg for the second experiment), but this use case is interesting if using a GUI tool is required.
