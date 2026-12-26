# How OnKey works

Seven sections, from the big picture down to the exact numbers. All the analysis happens on your Mac.

- **The music**: what your music app plays
- **The singer**: the original vocal, its notes and lyrics
- **You**: your voice, from the mic
- **Your score**: how close you are

## 1. The big picture

Step 1 of 5

Your music app plays a song

You play music the way you already do, in **Spotify, Apple Music, or YouTube**. OnKey doesn't play anything itself.

OnKey hears it, on your Mac

OnKey **hears the music app** through macOS. The sound is analysed as it plays and never saved.

The first time, it learns the song

After a song's first play, OnKey **learns it**: it pulls out the singer's voice , works out the notes, and lines up the lyrics.

You sing along with the notes

From the next play, you see the **note bars** coming towards you, and your voice drawn on top.

You get a score and a report

When the song ends you get a **score** and a report on each line, and whether you tend to sing sharp or flat.

### The exact numbers

- A Mac app: a Rust engine (audio, models, scoring) inside a Tauri window with a React interface. [`engine.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/engine.rs) runs everything.
- Everything happens on your Mac. Models run with ONNX Runtime, on Core ML (GPU and Neural Engine) where it helps.
- Audio is analysed at 16 kHz in 10 ms frames, the unit every number below uses ([`dsp.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/dsp.rs), `FRAME_S`).
- A song counts as learned once 70% of it has been heard (`READY_COVERAGE` in [`store.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/store.rs)). A partly heard song keeps learning on later plays.

## 2. Hearing the music

Step 1 of 4

Lots of apps make sound on your Mac

Your Mac plays sound from lots of apps at once.

OnKey listens to the music app only

OnKey asks macOS (with your permission) for the sound of **one app**, the music app, and ignores the rest.

Your mic arrives on the same clock

Your **mic** is recorded alongside, on the **same clock**, so OnKey knows which moment of the song you sang against.

Analysed as it plays, never saved

The music is analysed **as it plays**, in memory (a song being learned stays in memory until it ends). It's never written to disk, uploaded, or shared.

### The exact numbers

- Capture uses Core Audio process taps (macOS 14.2+), with your mic, at your output device's own rate (usually 48 kHz), on one clock ([`capture.swift`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/native/capture.swift), [`capture.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/capture.rs)).
- Only the processes of the music app are tapped, chosen by its bundle id ([`source.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/source.rs)).
- Everything is resampled to 16 kHz mono for analysis. Release builds never write the music's audio anywhere. Only your own voice is kept with each take.
- Permissions: system audio recording and the microphone. Controlling Spotify and Music (what's playing and where, "Sing it again", skip, and pause) is a separate permission, asked in setup, and "Listen only" turns it off. Controlling the YouTube tab is off until you switch it on.

## 3. Learning a song

Step 1 of 6

The song arrives: music and singer mixed

The song reaches OnKey as one sound: **the singer and the band mixed together**.

Separation picks out the singer's voice, in memory

Once the song has ended, a **separation** model pulls the lead singer out of the mix, a chunk at a time. (Doing this while you sing would make the notes stutter.)

Pitch tracking follows the singer, every 10 ms

A **pitch tracker** follows the singer's voice **every 10 ms**. That gives a wiggly line with the exact tune, slides and vibrato included.

Each held pitch becomes a note bar

A note model turns that line into **notes**, with where each one starts and ends.

Lyric lines move to where the words are heard

The **lyrics** come from LRCLIB with rough timings. A speech model listens to the singer and moves each line to **where its words are sung**. On a first play it does this for the first minute and a half or so, so those lines are in time too.

One bar per syllable: ready to sing

Each line is split into syllables, and each syllable gets its own **bar** at its note. That's the lane you sing to.

### The exact numbers

- **Separation:** UVR MDX-Net Karaoke 2 (ONNX, on Core ML), run on 20 s chunks with 2 s of context either side. The music is held in memory while the song plays and separated after it ends, at a low priority. One song is learned at a time. Others wait their turn ("Waiting to learn"), and learning pauses while you sing a learned song with the window showing ([`learn.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/learn.rs), [`mdx.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/mdx.rs)).
- **First play:** up to its first 90 s are separated as they play, 5 s at a time, until the lyric lines are lined up with the singer. The rest waits for the song to end. This is skipped on 8 GB Macs and while another song is being learned. Across my library, 60% of first-play lines were within 0.3 s of the singing this way, against 13% at LRCLIB's own times.
- **Memory:** with 8 GB, one model is loaded at a time and unloaded after its step. Below 32 GB, the learning models (about 1.5 GB) are unloaded once a song is learned, unless Settings → Keep learning models ready is on ([`lowmem.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/lowmem.rs)).
- **Pitch:** CREPE "full" on the separated vocal, 16 kHz, 10 ms hop, 1024-sample windows, 50 to 1100 Hz. A frame counts as sung when its confidence is over 0.45 ([`pitch.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/pitch.rs)).
- **Notes:** GAME (OpenVPI) transcribes notes from the vocal. Each syllable bar takes its note, and bars with no sung note under them are dropped ([`game.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/game.rs), [`syllables.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/syllables.rs)).
- **Lyrics:** synced lyrics from LRCLIB (looked up by artist, title, album, and length, then by name if that finds nothing). Lines are re-placed by aligning the whole song's words with wav2vec 2.0 (CTC), and split into syllables with the CMU pronouncing dictionary ([`lyrics.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/lyrics.rs), [`ctc.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/ctc.rs)).
- **Measured:** on 18 hand-marked songs, 98% of sung notes are covered by a bar, 92% on the right note, and 73% starting within 0.1 s. 94% of lyric lines are within 0.3 s.
- **Kept with the song:** the pitch line, the bars, a rhythm fingerprint, a Shazam signature and the lyrics' timing, plus the LRCLIB entry those times were made for (kept on the Mac, never uploaded), so the same words show on the same bars every play. The music and the separated vocal aren't kept.

## 4. Knowing where you are

Step 1 of 5

A learned song keeps a fingerprint of its music

When a song is learned, OnKey also keeps a **fingerprint** : how much the sound changes in each band of frequencies, every 10 ms.

A few seconds of what's playing slide along it

Music apps only roughly report where the song is, so OnKey slides **a few seconds of what it's hearing** along the fingerprint.

Where they match is exactly where you are

Where they fit is **exactly where you are**. Until then the notes are dimmed ("Lining up with the song…"). They usually light up a few seconds into the song.

Skip ahead, and it finds you again

Skip, seek, or restart, and it **finds you again** within a few seconds. OnKey keeps a few possible places in mind and only moves the notes when the music clearly agrees.

Listening mode: Shazam names songs it hasn't learned

This is **listening mode**. Songs you've sung before are recognised on your Mac, and Shazam names new ones, so OnKey can follow the music without controlling the app. Control of Spotify and Apple Music gives exact positions and is on by default ("Listen only" turns it off). YouTube control is opt-in.

### The exact numbers

- **Fingerprint:** how much the sound rises in each of 8 bands from about 60 Hz to 7 kHz, every 10 ms (`FP_BANDS` in [`dsp.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/dsp.rs)).
- **Placement:** one tracker places every play ([`tracker.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/tracker.rs), after Arzt and Widmer's "any-time" music tracker). Each check matches the last few seconds of music, at most 8 s, against the fingerprint, to within a 10 ms frame, and keeps the best few places as weighted candidates, so a repetitive intro that matches a beat off doesn't fool it. The music app's position and listening's answers only nudge the candidates near them. The shown place moves to another candidate only when that one clearly leads over about 4 s of music.
- **Measured:** replaying 153 real plays with the music app's position wrong (0.73 s or 1.7 s off, or a skip landing 3.5 s away), the shown place was within 0.1 s of the music about 91% of the time. The rules before managed 75%, 0%, and 0%.
- **Listening mode** (always on, [`listen.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/listen.rs), [`recognize.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/recognize.rs)): after 3 s of sound it asks, in order, OnKey's own catalogue of learned songs (ShazamKit, on the Mac, exact to about 10 ms), the fingerprints, and then Shazam's catalogue. It checks again every 3 s for learned songs and about every 12 s for songs only Shazam knows. Shazam gets a signature of at most 5 s of the music app's sound, never the mic. A new Shazam answer needs a second one that agrees. A pause is 0.15 s of digital silence.
- First test of Shazam's catalogue: it named 25 of 30 test songs from their first 5 s, in a median 0.24 s.

## 5. Hearing you

Step 1 of 5

Without headphones, the mic hears you and the song

On laptop speakers, your mic hears **you and the song**, singer included. Left alone, the singer would score points for you.

OnKey knows exactly what the song sounds like

But OnKey has its own copy of the song , on the same clock as the mic.

It learns how that sound reaches the mic

It **learns how that sound reaches the mic**, with the delay, the room's echo, and your speakers' tone. Video calls do the same.

…and takes it away, leaving your voice

Then it **subtracts** its prediction of the song, and what's left is **your voice**.

With headphones, there's nothing to take away

With **headphones**, the mic doesn't hear the song, so there's nothing to take away. It's still the most reliable setup.

### The exact numbers

- **Live pitch:** CREPE "tiny", on your echo-cancelled mic, every 10 ms, run on Core ML's CPU kernels: the pitch dot is 2 to 4 ms behind your voice, and singing a learned song costs OnKey 15 to 19% of one CPU core on my Mac ([`pitch.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/pitch.rs)).
- **Echo canceller:** a partitioned frequency-domain adaptive filter: 16 partitions of 256 samples at 16 kHz, so it models 256 ms of echo ([`bleed.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/bleed.rs)). Some outputs put the echo later than that, so every 2 s the echo's delay is measured (GCC-PHAT, up to 800 ms) and the song is fed to the filter that late. It only adapts while the song is clearly reaching the mic, and if its output comes out louder than the mic, the mic is passed through unchanged.
- **Measured:** built-in MacBook speakers (echo about 24 ms late): 20 dB or more removed. External speakers with the echo about 290 ms late: 8 to 14 dB, up from 1 to 2 dB before the delay was measured.
- **Limit:** 8 to 14 dB still leaves some of a loud song in the mic, and that can be mistaken for singing. Headphones are more reliable.

## 6. Scoring

Step 1 of 6

Every 10 ms, your pitch is compared with the singer's

Every 10 ms that you and the singer both sing, your pitch is compared with the singer's line and the note bar, **whichever you're closer to**.

Within half a semitone is full credit

Within **50 cents** (half a semitone) earns full credit. Credit then fades to nothing at 150 cents.

An octave up or down counts as on the note

**Octaves are forgiven**, so you can sing in your own range.

A little early or late isn't punished

Each half-second may shift up to **80 ms** to line up with the singer, so being a little early or late doesn't cost you.

Each note: hit if you held it for half its length

Each note is **hit** if you hold it within a semitone for half its length. Its first 80 ms don't count: singers scoop up into notes.

The score: your accuracy, scaled by how much you sang

Your score is your **accuracy**, scaled by **how much of the singer's part you sang**, so one good line won't get a good score.

Try it: how far off can you be?

Your note60¢ sharpSing it an octave lower

Try it: how much of the song do you need to sing?

You sang50%

By default the scoring is lenient on purpose, set for beginners like me. Good singers can pick a stricter level, Steady or Pro, in Settings (vibrato isn’t marked down at either).

The numbers in your report are explained in [Scoring explained](https://singonkey.app/docs/scoring/).

### The exact numbers

- **Credit:** `clamp((150 − |error|) / 100, 0, 1)`, with the error in cents folded into ±600 so octaves don't count (`credit`, `fold` in [`dsp.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/dsp.rs)).
- **Timing slack:** each 0.5 s window gets the one shift within ±80 ms (`TOL` = 8 frames) that lines you up best (`tolerant_error`).
- **Your delay:** after the song, a search from 0.3 s early to 1.5 s late finds the lag that fits best ([`analysis.rs`](https://github.com/dsmurrell/onkey/blob/HEAD/src-tauri/src/analysis.rs)).
- **Notes hit:** held within 100 cents for at least half the note, ignoring its first 80 ms. Notes under 0.15 s aren't counted.
- **Score:** `100 × accuracy × (0.3 × min(1, sung / 0.1) + 0.7 × min(1, sung / 0.4))`: full credit from 40% of the singer's part sung.
- **Checked against experts:** on 20 rated recordings, notes hit agrees with expert rankings at 0.77 and the score at 0.61 (experts agree with each other at 0.88).

## 7. Privacy

Step 1 of 4

Kept on your Mac: what OnKey learned, and your takes

On your Mac, OnKey keeps what it **learned** about each song, and for each take **a recording of your mic** (about 0.5 MB a minute), your scores and the lyrics you sang, so you can play it back. Delete a take and it goes to the Trash.

Never saved or sent: the music's audio

It **never saves or sends the music's audio**, or the separated vocal. (If the music was on speakers, your mic recording will have some of it.)

Sent out: lookups by name, for lyrics and covers

To find lyrics it sends the song's **artist, title, album and length** to LRCLIB, a free, community-run lyrics database (unless Show lyrics is off). For covers, it asks Apple's iTunes Search by artist and title.

To name a new song: a signature to Shazam

To name a song it hasn't learned, **listening mode** sends Shazam a **signature** of up to 5 seconds of the music app's sound (not the audio, and never your mic). Songs you've sung before are recognised on your Mac, so nothing goes to Shazam for them. Shazam is only asked when Spotify or Apple Music isn't saying what's playing, and you can turn it off in Settings.

### The exact numbers

- Stored in `~/Library/Application Support/audio.onkey.app/`: `songs/` (pitch line, bars, fingerprint, lyric timings and a Shazam signature, saved for every learned song in either mode), `takes/` (`mic.m4a`: your microphone, AAC mono at about 64 kbps, about 0.5 MB a minute, all kept up to 2 GB in total, plus scores and the report with the lyric lines) and `records/` (logs and a summary of each play, numbers only, kept 30 days, at most 200 MB). Deleting a song or take moves it to the Trash.
- Network: Shazam (listening mode, can be turned off) for songs not yet learned, LRCLIB lyric lookups (unless Show lyrics is off), iTunes Search for covers, iTunes Lookup for a recognised song's length, the cover images (from Apple, or YouTube's thumbnail), a daily check of GitHub Releases for updates, and feedback only when you press Send. No account and no analytics.
- More in [Privacy & legal](https://singonkey.app/docs/privacy/).

# Scoring explained

What each number means, how it's worked out, and where it falls short.

## The rules

- **Every 10 ms counts.** Whenever you and the singer are both singing, your pitch is compared with the singer's pitch line and the note bar, whichever you're closer to.
- **Pitch credit.** Within 50 cents (half a semitone) gets full credit. It then falls in a straight line to nothing at 150 cents.
- **Octaves are forgiven.** An octave above or below the singer counts as on the note, so you can sing in your own range.
- **Timing slack.** Each half-second can shift up to 80 ms to line up with the singer, so being a touch early or late doesn't cost you anything.
- **Your delay is found for you.** After the song, OnKey tries delays from 0.3 s early to 1.5 s late and uses the one that lines you up best (you hear the song a little late).

These are the rules at **Relaxed**, the default level. They're forgiving on purpose, for beginners (I'm one) and children, so if you sing well you'll score high.

## Levels

If Relaxed is too kind, pick a stricter level in Settings → Scoring. It applies from your next take, and each take keeps the level it was scored at: takes not at Relaxed show a small tag, and a song's best score only compares takes at the same level.

| Level | Full credit within | No credit from | Timing slack |
| --- | --- | --- | --- |
| **Relaxed** (default) | 50 cents | 150 cents | 80 ms |
| **Steady** | 35 cents | 100 cents | 60 ms |
| **Pro** | 25 cents | 70 cents | 50 ms |

**Vibrato isn't penalised.** At Steady and Pro your pitch is judged by the middle of its wobble, averaged over 0.17 s (about one cycle of a typical vibrato, which swings 5 to 7 times a second). A steady vibrato around the right note scores close to full; a note held sharp or flat is still sharp or flat. At Relaxed your exact pitch is used, as it always was, and a wide vibrato (±80 cents) loses about a tenth of its credit. Octaves are forgiven at every level.

Try it: how far off can you be?

Your note60¢ sharpSing it an octave lower

## The numbers in your report

| Number | What it means |
| --- | --- |
| **Score** (0–100) | Your average pitch credit, scaled by how much of the singer's part you sang (see below). |
| **Pitch accuracy** | Your average pitch credit while you were singing. |
| **Notes hit** | Notes you held within a semitone for at least half their length, with the same 80 ms slack. Each note's first 80 ms is ignored, as singers scoop up into notes, and notes under 0.15 s aren't counted. |
| **Sang along** | The share of the singer's part where you were singing too. |
| **Tendency** | Whether you tend to sit sharp or flat, in cents (the median of your errors). |
| **Latency** | The delay OnKey found and allowed for. |

### How "sang along" affects the score

Score = 100 × pitch accuracy × a factor for how much you sang. Singing a tenth of the singer's part earns 30% of that factor, and the rest builds up until you've sung 40% of it (some of the vocal is backing vocals or ad-libs nobody sings). So one good line won't get a good score, and someone who just listens scores close to nothing. The live score uses the same formula.

Try it: how much of the song do you need to sing?

You sang50%

## How I check the score is right

Every change to OnKey is measured before it's kept. Note bars are checked against hand-marked notes, lyric timing against hand-timed lyrics, and the score against simulated singers (perfect, wobbly, sharp, and silent with the song leaking into the mic) and against the original singers scored as if they were you.

| Check | Result |
| --- | --- |
| Hand-marked notes that a note bar covers | 98% |
| …whose bar is on the right note | 92% |
| …whose bar starts within 0.1 s | 73% |
| Bars with no sung note under them | 3% |
| Lyric lines placed within 0.3 s | 91–94% |

### Does the score agree with experts?

I scored 20 recordings of people singing, from poor to professional, that music experts had already rated (the PESnQ research set), to see if OnKey ranks them in the same order. On a scale where 1 is perfect agreement:

| Measure | Agreement with experts |
| --- | --- |
| Experts with each other (the realistic ceiling) | 0.88 |
| OnKey's notes hit | 0.77 |
| OnKey's score | 0.61 |

Notes hit already follows the experts well, and the score could lean on it more. It's only 20 recordings, sung without backing tracks, so take it as a good sign more than proof.

## Limits

- **Rapped or spoken songs:** pitch scoring barely applies.
- **Harmonies and choirs:** it isn't always clear which voice is the tune, so some bars may follow a harmony.
- **Singing without headphones:** echo cancelling removes 20 dB or more of the song on a MacBook's speakers, and 8 to 14 dB on external speakers. What's left of a loud song can be mistaken for singing, so headphones are more reliable.
- **The first play** has no notes. They appear from the second play.

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=50195488> · 237 points and 108 comments at the time of capture.

## Post

Hi all

I was pretty terrible at singing, now I’d say I’m bad but not terrible. This is because I’ve been using a singing app (won’t name it here) that scores me on my pitch and timing throughout the song so that I can improve.

Lately however, the app I’ve been using has flooded their song list with songs that aren’t originals. I didn’t like this at all as for me, it’s easier to try to improve when you’re singing along to the original.

So, I asked an agent (Claude Code) if it could write some code to listen to Spotify and also listen to me and see if it could detect both pitches and score me. It impressed me by writing some Python and showing me my pitch in the terminal!

It couldn’t go all the way though and detect the singer’s pitch in real time.

So I found the next best setup and built OnKey, a Mac app that needs to listen to the song once (it doesn’t save it) and then when it’s learnt the song (takes a couple of minutes), you can sing along to the pitch track that it’s learnt. OnKey is free to use and open source under the MIT license.

It can listen to Spotify, Apple Music, and YouTube playing in your browser with the right permissions.

During the build I found that someone had done something similar in Nightingale, but this requires a library of songs exported to disk and who has this in 2026 (maybe some of you ;) - but we need to help the normies too).

You can check out a demo video on the site of me singing (warning given) here: <https://singonkey.app>

The app sends out to find the song info (short Shazam fingerprint, and looks up song details), lyrics (from LRCLIB), and checks for updates.

The app never sends the music (it doesn’t save this to disk) and your voice. Everything you’d expect to stay private does.

It’s still weak in a few places:

- when the song’s backing is noisy it’s hard to pick the pitch track out

- sometimes it gets a note an octave off

- it’s limited to Apple Silicon Macs, M1 or later, and only macOS 14.2 up because extra drivers aren’t required past this point

- the scoring is built for beginners like me so it’s fairly easy on you

Would love for people to try it out and let me know what works and what doesn’t for them!

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> How are you detecting pitch?

For the user's pitch OnKey uses CREPE-tiny (<https://github.com/marl/crepe>) but ported to Rust with the model running on ONNX Runtime. For the singer's pitch also CREPE but the full version.

The vocal separation for the song uses UVR: <https://github.com/Anjok07/ultimatevocalremovergui>

You can find more details here: <https://singonkey.app/docs/how-it-works>

### 2

> What a fun idea! I love that the song doesn't have to be programmed in by the developer. Will give it a try.
>
> Have you played the Rock Band and similar "rhythm games" that were all the rage in the Wii era? I don't know that it helped my singing per se but gave some incentive to practice.
>
> In case […]

Not played Rock Band myself only some Guitar Hero.

<https://www.themusiclab.org> looks cool, I'll give it a try today when I get a chance.

### 3

> Didn't know that external apps can interact with Youtube in a tab in Safari.
>
> Looks nice, I sing so badly that I never dare to try if not alone. Maybe this app will help me to improve just little that I can sing along happy birthday quietrly in a corner without anyone turning heads.

> I never dare to try if not alone

Yes, this was me. My confidence has improved through practise to a point where it only half killed me to post that demo video. My family still ask me to relocate when I'm doing this around them... so I think you can hit the pitches and still not sound amazing.

Unfortunately, the way it works, and to avoid any copyright issues, it can't really operate on phones because you can't listen to other apps on them. Maybe the only way is to share your learnt pitch tracks (trained on the laptop) with a mobile companion app.

### 4

> The main demo video uses the Red Hot Chilli Peppers as an example. A singing app, for learning to sing, and Anthony Kiedis used as the model.
>
> Red Hot Chilli Peppers. Anthony Kiedis.
>
> It's like if you had let Shaquille O'Neal teach you how to shoot threes.

Yes, I got this from a friend... "Lol, I could t tell the difference between you and Tony Kiedis!"

I'm terrible at detecting sarcasm usually, but this one was easy for me.

### 5

> I now realize this comment may read much more mean-spirted than I intended--not my intention!
>
> This is a great and cool app. I am just joking. Sorry to be an ass.

Not at all! It's accurate :)

I'd definitely still let Shaquille O'Neal show me how to shoot threes. Dunking on the other hand could be an issue.

### 6

> This is a great learning tool! I wish I could use it on Linux. :)

Noted, I haven't done a feasibility test yet, but I do have an issue up here to vote on: <https://github.com/dsmurrell/onkey/issues>

It's got 3 thumbs up but no indication of which OS they're from... maybe I need two issues.

### 7

> I think my daughter will love this. How about some simple gamification mechanism? A score or a star rating on how well you performed, maybe combined with a difficulty level?

Each song has a difficulty rating from 1 to 5. You can use this to filter your library.

And you can track your scores over the takes you did of a sing in your history. So I think OnKey has you covered on these.

Let me know if it matches what you expect when you try it out.

### 8

> Awesome, I'm checking it out right now. Just a few quick notes:
>
> - By “difficulty,” I meant that you can set a skill level that's a bit more forgiving if you miss the mark, as opposed to a “pro” level, which may be stricter. I’m thinking especially of kids, who might have more fun with it that way. It would […]

> By “difficulty,” I meant that you can set a skill level that's a bit more forgiving

Got it! If anything, it's on beginner level right now and is very forgiving and I need to add maybe two levels above it with pro being at the top. Let me know if you think it needs something even more forgiving than how it works currently and I can try to build that in as a 4th level.

> I had somehow expected a large search bar in the app that I could use aside from the music suggestions to get started.

Yeah, the app relies on you finding the music in the way you normally do in your music players, I'll try and make this clearer. Once you have a few songs in your library however, then you can use that to navigate through them or search them up by difficulty and play them.

> Even though I hadn’t set up Spotify (it wasn’t even displayed), it was still enabled in the settings.

Thanks, will check that out.

> or are the notes transposed an octave when they no longer fit within the scale?

Do you mean this... Now and then a note bar is drawn an octave off its neighbours. The cause is the note model (GAME) choosing the wrong octave for that note. It happens most on pop with heavy backing, where a backing vocal or instrument sits an octave away. I've tried to fix, but the evals get worse so I've not managed to fix that issue yet.

There are definitely some issues I haven't been able to solve yet and it creates terrible pitch tracks for some songs. I have an eval set that I'm optimising through changes so hopefully it gets better over time. It might be at the limits of what's possible with the vocal separation, but I'm hoping that it can get better than it is right now with time and effort.

If you yourself sing an octave above or below, it will draw adjust and score you as on key.

> That's for now, I’ll keep an eye on the project and create issues if my observations become more consistent.

Thank you!

### 9

> Ok, I'll be that one today. This seems entirely vibe coded... why is it using webview/tauri? It could be so small and smooth in swift with just a small change to the prompt. People used electron/tauri/whatever to make things easier to write and maintain, but if we're just vibing things anyway, can we go back to respecting resources, please?
>
> I […]

You're not wrong. I do have a coding background which helps but I'm new to Rust. It started in Python with a web frontend so it somewhat evolved into this.

> why is it using webview/tauri?

Using these makes it easier to port to the other platforms later if I choose to.

About 365 of the 420 MB is the AI models which I decided to bundle so that the app wouldn't have to download additional things after the install.

My agent tells me that writing in native Swift would save (estimate) about 100–170 MB, out of about 1.4 GB when the models are active. And then I'd have to maintain the interface in two or three ways if I decided to make versions for other platforms.

If it does grow though and there are a lot of Mac users, this might be worth it though as you suggest. But I have a lot of project that go precisely nowhere so I always keep this in mind :)

### 10

> Singing is about so much more than just hitting the right notes. Breath management is one of the most important skills you can develop to improve your singing. Proper vocal technique helps you avoid injuring your voice when tackling difficult songs. Learning to recognize and use techniques like belting, twang, head voice, chest voice, vocal fry, etc., can really bring […]

I'm not great at any of these things. I do agree with you... do you have links to good resources in this regard? Maybe I can start by linking to them, and then later building the features that make sense into the app.

### 11

> I am sure this app will be very useful for my wife and daughter, who spent the whole day singing at the top of their lungs. It will also be a benefit for me, as I’ll get to hear more accurate notes.

Great. Let me know your feedback here, in the GitHub as an issue, or on Discord!

### 12

> PS: There seems to be a bug on my machine. When I press the Play button in the Library, the song screen opens, but the previous song performance is still open there and nothing happens. I have to press the "in Apple Music" in the library; then it switches to Apple Music, where I press Play again and switch back to OnKey. Can't OnKey start playback on its own?

Thanks, taking a look now, I'm seeing a few weird things myself here. I'll try to make this smoother and push a new release. Switching from songs loaded in Apple Music to songs loaded in Spotify doesn't work too well at the moment.

### 13

> Can you exclude a section from scoring if it picked up a backing vocal instead of the melody?

Not at the moment but it would be a good feature, I'll try to see what's possible here.

### 14

> Great idea. Does it work with any language? Or just English?

Works with other languages. Personally, I love this song: TRINIX - Vaitimbora feat. Mari Froes

But find it hard to sing to as I don't speak Brazilian Portuguese so it's hard to match the words.

I will ask my friend if it works for him as he speaks the language.

### 15

> I like the idea, I definitely think there is potential in apps helping with teaching music, of course this isn't anything new, but the direct feedback possibilities have improved a lot with recent ML / AI advancements. As others said, singing is so much more than just hitting the right notes of course, so understanding the scope of the tool […]

Yep, this would have taken me maybe a few months (possibly a year) before, learning what I needed to know, and AI brought it down to about 10 days. Also have an ML background but this didn't come into play building this, I got my agent to do the research on what tools were available and which I could use based on their licenses, then created an eval set and tried the tools against one another until I landed on the best set.

Credits for the libs I used are here: <https://singonkey.app/docs/credits>

### 16

> > These requests do go out:
>
> >    Shazam (Apple): a short signature of the music app's sound, not the audio and never your mic, to name a song OnKey hasn't learned when the music app doesn't say what's playing.
>
> >    LRCLIB: the song's artist, title, album and length, to fetch lyrics.
>
> > iTunes Search and Lookup (Apple): an artist and […]

Thank you. I run Little Snitch myself so I can see what's talking out.

### 17

> While an approach of associating "notes" with frequencies and singing right with "hitting the frequencies" is what you may naively consider. I think it's more important to get the intervals right, you can take any starting frequency, and as long as you get the intervals right it will sound right, even if the frequency itself isn't perfect. Whereas if you […]

Agreed, but if you're singing to the song, then you'd have to match the vocal pitch of the singer otherwise there would be a clash.

Some other singing apps allow you to transpose the entire song but it's easy for them because they play the music. In OnKey's case, it would have to silence the music from the player then replay it shifted up or down. So this might be possible, I'd have to do some experimentation.

### 18

> Wow, this is brilliant, thanks for sharing it! I've had pretty much this app way down on my TODO list for the last 20 years. I was planning a Linux and violin support too.
>
> One of my methods for my pet projects is just to wait for someone else to do it, worked this time :)
>
> I might chuck this […]

The Mac only parts are in <https://github.com/dsmurrell/onkey/tree/main/src-tauri/native>. I believe that Linux would need PipeWire and MPRIS in their place.

> One of my methods for my pet projects is just to wait for someone else to do it, worked this time :)

Happy to be of service!

PRs welcome.

### 19

> I have thoughts about this pedagologically. I think these kinds of tools can be helpful, but the number of rhythm students I have seen who need to break out of the dependence on a visual metronome is rough.
>
> Part of the struggle is really listening to yourself, and learning how to pick up on your own mistakes.
>
> I hope the […]

Makes sense! You can enable mini mode (top right) so that you can sing without the pitch track and program at the same time :D... then listen back to your take along with the original and see how you're tracking score wise.

### 20

> I've been doing classes for more than a year with an online teacher and it's been amazing and when watching the demo I saw so many of the mistakes I've done in the past and yet the app keeps saying to the singer GREAT and PERFECT but the coordination is all over the place, not to mention an octave lower […]

The scoring is overly lenient at the moment. If I added a few new modes for how harshly someone is scored, I'd add harsher modes.

> and in a very monotone way

You should hear me speak, people start yawning :)

OnKey intentionally ignores octaves when scoring so that you can sing inside of your range without straining your voice.

### 21

> You built the scoring feature of karaoke that I failed to build a few years ago, this is awesome!
>
> If you haven't done any karaoke using DAM/JoySound, etc they have a scoring mode that sits at the top that does two things: one, help you sing on key because we all suck, and two, score then rank you against other […]

Thanks!

OnKey only listens to what you play through your other apps, then it uses what it's heard to learn the notes and then discards the song and never saves it to disk.

This means that you need to let it listen to the song the first time it plays. You can sing to that song blind (no pitch track) and it will still score you at the end.

What I do is let it listen while a playlist plays through, then when I re-listen it lines up the pitch track with the music as it plays through my music source again.

IANAL, but I think that by listening to the music that people already have access to through their subscriptions, not distributing any music, lyrics, or learned melodies i.e. keeping everything for personal use only (see <https://github.com/dsmurrell/onkey#using-onkey-fairly>), rights aren't required.

I might do the ranking thing later but this brings some form of centralisation to the project which it currently doesn't have, and I haven't worked out how to stop people gaming that.

### 22

> This is great, any idea of extending it to musical instruments?

Thank you.

I suspected that extracting played notes out of songs might be more difficult than vocals, but my agent is telling me that it might be possible given its context around the models the app is currently using. I'll experiment with this.

It might only work for single note instruments.

### 23

> > it’s limited to Apple Silicon Macs, M1 or later,
>
> :(
>
> Macs and Linux are so similar now, I hope you'll consider porting someday.

Will do, check out <https://github.com/dsmurrell/onkey/issues/1> to register your interest in other platforms. Need to test feasibility.

### 24

> Great effort in improving your skills! I guess I can use a similar approach to improve my speaking skills?

I have thought about this for my children who I find hard to understand sometimes :) I'm not sure what the right approach is here, I have some ideas but I'd have to test them to see if they work out.

### 25

> Great. Maybe create a separate repo so we can collaborate? I can fork it too, if you're okay with that. Hopefully more will join in.

Sure. I'll let you know when I make a start on that one, if you make a start first, let me know!

### 26

> Does it handle vibrato?  A lot of the simple "correct pitch" apps ding you for using vibrato.

It handles some mild vibrato because it's quite lenient on scoring you and if you're off pitch a bit you get full score: <https://singonkey.app/docs/scoring>

I'll bear this in mind though when I add the harsher scoring modes.

### 27

> Support transposition and maybe a range finder…

Building in a range finder now, and a filter for the songs in your range.

Transposition is difficult if OnKey isn't playing the song itself... maybe if it allows you to play your own mp3s later, then it could be done.

### 28

> PS: There seems to be a bug on my machine. When I press the Play button in the Library, the song screen opens, but the previous song performance is still open there and nothing happens. I have to press the "in Apple Music" in the library; then it switches to Apple Music, where I press Play again and switch back to OnKey. Can't OnKey start playback on its own?

Let me know if this is fixed in the new version I just released.

### 29

> Awesome, I'm checking it out right now. Just a few quick notes:
>
> - By “difficulty,” I meant that you can set a skill level that's a bit more forgiving if you miss the mark, as opposed to a “pro” level, which may be stricter. I’m thinking especially of kids, who might have more fun with it that way. It would […]

In 0.2.0 (just pushed) I've added scoring modes 'Relaxed', 'Steady', and 'Pro' which you can change at any time and have all songs show the score for that mode.

### 30

> Can you exclude a section from scoring if it picked up a backing vocal instead of the melody?

Just added this in 0.2.0 which a restart should install for you.

You do it on the take page (from the History tab) when the song is playing back so that next time you sing it it's not there. Let me know if it works for you.

### 31

> I've been doing classes for more than a year with an online teacher and it's been amazing and when watching the demo I saw so many of the mistakes I've done in the past and yet the app keeps saying to the singer GREAT and PERFECT but the coordination is all over the place, not to mention an octave lower […]

Pushed a 0.2.0 version with a 'Relaxed' (current scoring mode), and a new 'Steady', and 'Pro' scoring modes which are harsher. Scoring is done in all three so switching them you see the score for the mode you've picked over all takes.

### 32

> Does it handle vibrato?  A lot of the simple "correct pitch" apps ding you for using vibrato.

Just added some harsher scoring modes in 0.2.0 (if you restart you should get them), and I considered your comment here while adding this, so thanks!

### 33

> Support transposition and maybe a range finder…

Looked into transposition and I think it's going to be challenging considering that OnKey doesn't play the music. I have built in a range finder in the new version which picks up your singing range based on your performance and then you can filter songs in your library by your range. Let me know what you think of it.

New version should install on a restart.

### 34

> I like Dan Callaway on YouTube. Jeff Rolka is another good teacher. However, singing is complicated and choosing which exercises you'll use to teach folks ... You need 1. Vowel alignment 2. Coordination of voices 3. Breath support and vocal tension management 4. Mouth shape, tongue placement.
>
> And then there's "how to read a song", deciding which words are emphasized, where to breathe, modifications to fit your voice, etc.

I've added links to these two in a new Beyond Pitch section of the site: <https://singonkey.app/docs/beyond-pitch>

Thanks for mentioning these!

0.2.0 is also out now <https://singonkey.app/changelog>

### 35

> Singing is about so much more than just hitting the right notes. Breath management is one of the most important skills you can develop to improve your singing. Proper vocal technique helps you avoid injuring your voice when tackling difficult songs. Learning to recognize and use techniques like belting, twang, head voice, chest voice, vocal fry, etc., can really bring […]

I've added a Beyond Pitch section to the site: <https://singonkey.app/docs/beyond-pitch>

Let me know what features could move the app towards a more rounded tool for singing training!

### 36

> This is a great learning tool! I wish I could use it on Linux. :)

In case you missed the ping on GitHub, I'm asking people to test some Windows and Linux previews that I have here: <https://github.com/dsmurrell/onkey/issues/1#issuecomment-6558983769>

The more the merrier!

### 37

> Wow, this is brilliant, thanks for sharing it! I've had pretty much this app way down on my TODO list for the last 20 years. I was planning a Linux and violin support too.
>
> One of my methods for my pet projects is just to wait for someone else to do it, worked this time :)
>
> I might chuck this […]

I'm asking people to test some Window and Linux previews that I have here: <https://github.com/dsmurrell/onkey/issues/1#issuecomment-6558983769>

I'd be interested to see how it does on instruments. I've not had the bandwidth to try myself.

### 38

> > it’s limited to Apple Silicon Macs, M1 or later,
>
> :(
>
> Macs and Linux are so similar now, I hope you'll consider porting someday.

As promised:

I'm asking people to test some Window and Linux previews that I have here: <https://github.com/dsmurrell/onkey/issues/1#issuecomment-6558983769>

### 39

> Great idea. Does it work with any language? Or just English?

I've added some language support both in app and on the site. See the latest version <https://singonkey.app>

### 40

> Awesome, I'm checking it out right now. Just a few quick notes:
>
> - By “difficulty,” I meant that you can set a skill level that's a bit more forgiving if you miss the mark, as opposed to a “pro” level, which may be stricter. I’m thinking especially of kids, who might have more fun with it that way. It would […]

> This is probably a bit outside your scope, but in the german song “An Tagen wie diesen, Die Toten Hosen” some (final) syllables get cut off, and sometimes the bars go down even though the melody goes up (or are the notes transposed an octave when they no longer fit within the scale?).

I've added language support to both the site and the app... German syllables are now counted by German rules.

### 41

> I meant runtime resources more than the download size itself. It's still 200MB+ per instance of a webview app. Which is not a huge amount on its own, but that's what everyone thinks... and then we get a number of apps with webviews each adding up.

Fair point! I will consider optimising if this sees use.
