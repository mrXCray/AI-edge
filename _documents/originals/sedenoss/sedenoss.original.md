# An AI model rebuilt my PhD paper in 28 hours

Claude Fable 5.2 found the bug that held back my 2021 earthquake-separation model, retrained it and tested it on real aftershocks. What improved, the session in numbers, and a version you can run in your browser.

[Artemii Novoselov](https://crimeacs.github.io/about/) · Written with Claude Fable 5.2 · Dec 19, 2026 · 4 min read

[Try it in your browser](https://crimeacs.github.io/assets/lab/sedenoss/) · [SEDENOSS on GitHub](https://github.com/crimeacs/source-separation) · [The 2022 paper, in plain English](https://crimeacs.github.io/research/sedenoss/)

In 2021 I published [a small neural network](https://doi.org/10.1029/2021JB023183) that takes one seismogram and splits it into the signals added together in it: an earthquake and noise, or two earthquakes on top of each other. It was a chapter of my PhD (there is a [plain-English summary](https://crimeacs.github.io/research/sedenoss/)). [The code](https://github.com/crimeacs/source-separation) then sat on GitHub for five years with open issues I never answered.

This week I handed the repository to [Claude Fable 5.2](https://www.anthropic.com/claude/fable) inside [Claude Code](https://claude.com/claude-code) and asked it to fix everything, retrain on cloud GPUs and test on real earthquakes. A day later the same network scores about twice as high on its own benchmark, and on real aftershock records it finds almost twice as many earthquakes as a detector working alone. This note is what changed and how.

## Try it first

[The released model](https://github.com/crimeacs/source-separation/releases/tag/v1.0.0) is small enough to run in your browser. Below, two real recordings are added together and only the sum goes to the model. Drag the top trace to move the second earthquake, or make it smaller until the model loses it.

*Archive note: an interactive demo is here on the page.*

Recordings from the [STEAD collection](https://github.com/smousavi05/STEAD), vertical component, 100 samples per second. Nothing leaves your browser. [Open the full page](https://crimeacs.github.io/assets/lab/sedenoss/) to race the 2021 model against the new one and to see every benchmark.

## The bug that held the paper back

Most of the gain came from one line. The loss I trained with in 2021 ignored the size and the sign of the output. The network was free to return an earthquake upside down, and it did: on two overlapping events its outputs had almost no correlation with the truth. Fable found this by measuring correlation next to the score I had always reported, which hid the problem.

Training the same one-block network on plain signal-to-noise ratio lifted it from 4.3 to 8.5 dB. Along the way it fixed [a second bug](https://github.com/crimeacs/source-separation/blob/master/CHANGELOG.md) that put the outputs in the wrong order whenever there were three or more sources, and a crash on any machine where the model was not on the first GPU.

| Task, 5,994 held-out mixtures | 2021 settings | Now |
| --- | --- | --- |
| Earthquake from noise | 0.7 dB | 8.1 dB |
| Two earthquakes | 4.3 dB | 8.1 dB |
| Small earthquake under a large one, plus noise | not in the paper | 13.9 dB |

The score is the gain in signal quality over doing nothing. Every model was trained once, for the same time on the same GPU, so read differences of a few tenths as ties.

## Does it matter on real earthquakes?

Synthetic scores are easy to improve and easy to fool yourself with, so the model that ships was chosen on real data. The test is the first hour after the magnitude 6.4 [Ridgecrest earthquake of July 4, 2019](https://earthquake.usgs.gov/earthquakes/eventpage/ci38443183/executive): fourteen stations, and 176 catalogued aftershocks arriving on top of each other.

![One seismogram in, the earthquakes hidden in it out, with three measurements on real aftershock records](../../../_media/sedenoss/visual-abstract.png)

The summary figure from [the repository](https://github.com/crimeacs/source-separation#results). Waveforms and analyst picks: [Southern California Seismic Network](https://doi.org/10.7914/SN/CI).

- A standard automatic picker, [PhaseNet](https://doi.org/10.1093/gji/ggy423), recovers 55% of the arrivals marked by analysts. On separated records the same picker recovers 77%.
- Counting only events that many stations agree on, the picker alone finds 60 of the 176 catalogued earthquakes. After separation it finds 112. The analysts’ own picks give 92 under the same rule.
- For the smallest earthquakes, below magnitude 2, recovery goes from 26% to 51%.
- Thirteen thousand known earthquakes added to the real records show the gain is about a quarter of a magnitude unit.

That last measurement also answered an old question for this sequence. Aftershock counts [seem to start late](https://en.wikipedia.org/wiki/Aftershock#Omori's_law) after a large earthquake. Once the earthquakes the detector could not have seen are accounted for, the delay after the magnitude 6.4 is consistent with zero.

## What working this way was like

I did not write the code. I set the direction, asked for evidence, and said no a lot. Fable read the old repository line by line, ran training on [Modal](https://modal.com), logged every run in [Trackio](https://github.com/gradio-app/trackio), built the real-data tests and wrote down the rules for reading a result before running it. When I pushed for a bigger claim, it ran the check and reported when the claim failed. That happened more than once, and it is the part I would not have expected from a tool.

## The session in numbers

It was one conversation. These counts come from its own log, the Git history and the training records.

| What | How much |
| --- | --- |
| From my first message to this page going live | 28 hours, about 11 of them with the model actively working |
| Messages I typed | 70 |
| Commands and file operations it ran itself | about 600, of which 473 were shell commands |
| Research assistants it started in parallel | 35, which made 1,656 further calls and worked through about 6 million tokens of papers, data pages and code |
| Text it wrote: code, commands, reports | about 680,000 tokens |
| Code that reached the repository | 5,700 lines of package, tests and benchmark in 26 files, with 112 tests |
| Training on rented GPUs | 19 finished runs, 38 GPU-hours, 830,000 training steps |
| Cloud bill | roughly $200, by my own estimate |

The number I find most interesting is the smallest one. Seventy messages is less typing than a single day of email. Most of them were a line or two: a question, a doubt, or “no, that is not valuable.”

The result is not a breakthrough. It is a five-year-old paper whose main model now does what the paper said it did, with tests on real data, open weights and stated limits.

*Archive note: the summary figure also shows: 0.8 M parameters; 2,803 picks made by analysts; 12,759 known earthquakes added to the real records.*

## Sources and further reading

- [SEDENOSS 1.0 release, code, weights and result files](https://github.com/crimeacs/source-separation/releases/tag/v1.0.0)
- [Original journal article](https://doi.org/10.1029/2021JB023183)
- [Stanford Earthquake Dataset](https://github.com/smousavi05/STEAD)
- [Southern California Seismic Network](https://doi.org/10.7914/SN/CI)
