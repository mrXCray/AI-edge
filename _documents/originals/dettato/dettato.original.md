# introducing dettato

16 November 2026

we're introducing Dettato, a SOTA audio to MIDI transcription model that significantly beats MuScriptor 1.3B - the next best open model - and scores a bit higher than mirelo's closed source model 'Mirelo A2M v1.1 Pro' on their published benchmarks. all at just 20m parameters - roughly 65x smaller than muscriptor. Additionally, in training the model, we trained on absolutely no copyrighted recordings. the model is [open source](https://github.com/kobimusic/dettato) and you can use its outputs for commercial purposes.

*Archive note: the bar chart on the page shows the values of this table.*

| system | composite | onsets | frames | offsets | drums | parameters |
| --- | --- | --- | --- | --- | --- | --- |
| dettato | 60.8 | 70.8 | 79.1 | 40.9 | 52.5 | 20M |
| Mirelo A2M v1.1 Pro | 56.1 | 67.1 | 75.7 | 40.1 | 41.4 | not published |
| MuScriptor | 47.4 | 57.0 | 71.2 | 31.4 | 30.1 | 1.3B |
| YourMT3+ | 45.7 | 58.2 | 63.9 | 30.5 | 30.0 | 46M |

sets used: PHENICX, RWC classical, RWC royalty-free

F1 per set: the mean of onset, frame and offset

| set | dettato | mirelo A2M v1.1 pro | muscriptor 1.3B | yourmt3+ |
| --- | --- | --- | --- | --- |
| Bach10 | 91.3 | not reported | 54.7 | 57.9 |
| Dagstuhl ChoirSet | 60.8 | not reported | 35.5 | 28.0 |
| PHENICX-Anechoic | 64.8 | 60.9 | 54.4 | 44.8 |
| RWC Popular | 54.0 | not reported | 44.3 | 36.1 |
| RWC Classical | 64.4 | 65.8 | 58.4 | 62.4 |
| RWC Genre | 48.7 | not reported | 42.6 | 35.6 |
| RWC Jazz | 55.7 | not reported | 52.0 | 47.1 |
| RWC Royalty-Free | 61.6 | 56.2 | 46.8 | 45.4 |
| Slakh2100 (synthetic) | 68.4 | not reported | 51.1 | not reported |

disclaimer with the benchmarks: it's difficult to gauge the true accuracy of the model for your use-case without trying it yourself. one thing my model performs poor on for instance, is splitting instruments correctly. In addition, this just spits out performance MIDI with a beat aligned. If you're looking for something that you can actually play(e.g sheet music), i'd reccommend [songscription](https://www.songscription.ai) or [klangio](https://klang.io) - both are excellent tools by great companies that push the envelope of what's possible in this field forward.

*Archive note: a player with a recording and its transcription is here on the page.*

Sousa, The Stars and Stripes Forever: “The President's Own” United States Marine Band, from The Complete Marches of John Philip Sousa, vol. 3. A US government recording, public domain. [download the MIDI](https://kobi.music/media/dettato/samples/stars-and-stripes-forever.mid)

the driving goal of kobimusic: to help musicians, not replace them. a part of that goal means following copyright law. we trained dettato on a mix of synthetic instrument recordings and CC solo instruments mixed in using the URMP dataset. the rest of the instruments morph together ~20 soundfonts, using the ['soundfont babies'](https://kobi.music/research/making-soundfont-babies) technique i published. no copyrighted recordings were used.

I began working on dettato about 10 months ago, but scrapped what I had in about April. The reason why was that I treated AMT as a data problem - but in reality, the bottleneck is architecture. There are a lot of parellels that you can draw for OMR (first model i made) and AMT. both traditionally were tackled early on using algorithms. later, in both fields they plugged in giant LLM components. These models would naturally become overfit to synthetic data, since globally the problems of AMT and OMR become different than if you treat it locally. But, for both you can reframe it as a local problem. For OMR, using a detector model. For AMT, a pitch-lane model.

overall, i hope both open and closed weight music retrieval companies can learn from this. The constraint of not using copyrighted recordings doesn't hold you back, but actually encourages innovation, and it's likely you'll end up with a better model in the end.

## Hacker News thread

*Archive note: this section comes from the discussion of the project, not from the author's page.*

Hacker News, 2026-11-17. Posted by hidude562. 312 points at the time of capture.

Link in the post: <https://kobi.music/research/dettato>

### Post

I released dettato, my open weight audio to midi transcription model. It beats muscriptor 1.3b on every set and is roughly 60x smaller, without training on copyrighted recordings. Feel free to ask questions

### Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

#### 1

> all the examples seem to be classical music or largely instrumental stuff. how well does it work for things like pop music, rap?

Rap I haven't tried. For pop it works decent, but vocals can get mushy

#### 2

> Congrats with SOTA model. How good is it in recognition of the instruments which are overlapping by frequencies? Does is provide note offset and velocity in the transcribed MIDI? Thanks!

I would say it performs okay, but not perfect by any means. In music it tends to flip on and off similar sounding tracks.

Yes! Offset and velocity both are provided.

#### 3

> Is there a way to force it to a single instrument? I uploaded audio files of pure piano music and the output midi files are split into piano, guitar and drum parts.

Nope, you'd have to edit the instruments in-post

#### 4

> Curious what's the performance for both note duration, and note pitch? How does it do for tunings/temperaments outside 12TET? Very refreshing to not violate copyright in this day and age amongst all the greedy grabbers!

The full benchmarks can be checked out on the GitHub. The strongest model point is onset - which is similar to pitch. The weakest being 'offset', which is length. Both scores still edge out Mirelo's closed source model, and significantly beat MuScriptor.

I haven't tried anything outside of 12TET, but probably not good (it predicts in 12TET). Alternative tunings should work fine (it re-tunes to a440 for the model).

#### 5

> > we trained dettato on a mix of synthetic instrument recordings
>
> can you go into more detail here? how did you make synthetic instrument recordings? with virtual instruments or generative AI?

Using virtual instruments, also mixed with public domain recordings (like URMP), no gen ai. Using the ~30 sound banks I have I use a method I published (check out the soundfont babies blog) for mixing them together. For cc recordings I split and stretch them to play target midi notes.
