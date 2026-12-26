# Hacker News sentiment towards AI labs

I wanted to quantify the recent sentiment shift on Anthropic and built a simple classifier for tracking sentiment by lab and model.

Dec 23, 2026 Updated Dec 26, 2026

## Sentiment and discussion volume by AI lab

Share of the comments naming a lab that praise or criticize the company. The net score is positive minus negative.

![Net sentiment by lab](../../../_media/hn-sentiment/labs.png)

### Discussion volume

### Tabular data

| Month (net) | OpenAI | Anthropic | Google | DeepSeek | Qwen | Kimi, GLM, MiniMax | Meta | xAI | Mistral |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2022-11 | — | — | — | — | — | — | — | — | — |
| 2022-12 | — | — | — | — | — | — | — | — | — |
| 2023-01 | -8 | — | — | — | — | — | — | — | — |
| 2023-02 | -9 | — | -26 | — | — | — | — | — | — |
| 2023-03 | -13 | — | -17 | — | — | — | — | — | — |
| 2023-04 | -10 | — | -25 | — | — | — | -6 | — | — |
| 2023-05 | -15 | — | -20 | — | — | — | -4 | — | — |
| 2023-06 | -12 | -7 | -16 | — | — | — | -3 | — | — |
| 2023-07 | -18 | -5 | -9 | — | — | — | -6 | — | — |
| 2023-08 | -13 | -5 | -10 | — | — | — | -3 | — | — |
| 2023-09 | -12 | -4 | -11 | — | — | — | -1 | — | — |
| 2023-10 | -12 | -1 | -14 | — | — | — | -6 | — | — |
| 2023-11 | -33 | -5 | -13 | — | — | — | -2 | — | — |
| 2023-12 | -17 | -6 | -17 | — | — | — | -1 | — | 3 |
| 2024-01 | -18 | -8 | -19 | — | — | — | -3 | — | 2 |
| 2024-02 | -13 | -6 | -24 | — | — | — | -2 | — | -5 |
| 2024-03 | -23 | -4 | -22 | — | — | — | -4 | -10 | -1 |
| 2024-04 | -14 | -8 | -11 | — | — | — | -4 | -8 | -1 |
| 2024-05 | -31 | -6 | -18 | — | — | — | -2 | -5 | -1 |
| 2024-06 | -18 | -4 | -11 | — | — | — | -6 | -5 | -1 |
| 2024-07 | -14 | -6 | -17 | — | — | — | -10 | -6 | -2 |
| 2024-08 | -14 | -3 | -18 | — | — | — | -5 | -9 | -5 |
| 2024-09 | -26 | -6 | -7 | — | — | — | -9 | -9 | -4 |
| 2024-10 | -14 | -2 | -5 | — | — | — | -6 | -7 | -6 |
| 2024-11 | -13 | -5 | -9 | — | — | — | -3 | -7 | — |
| 2024-12 | -17 | -4 | -6 | — | — | — | -1 | -6 | — |
| 2025-01 | -26 | -7 | -14 | -1 | — | — | -12 | -7 | — |
| 2025-02 | -20 | -8 | -8 | 0 | — | — | -9 | -19 | — |
| 2025-03 | -17 | -5 | -9 | 3 | — | — | -5 | -17 | — |
| 2025-04 | -17 | -5 | -6 | -1 | — | — | -15 | -9 | — |
| 2025-05 | -19 | -8 | -7 | 1 | — | — | -11 | -25 | — |
| 2025-06 | -17 | -7 | -11 | -5 | — | — | -18 | -13 | -3 |
| 2025-07 | -16 | -8 | -7 | -2 | — | — | -18 | -28 | -3 |
| 2025-08 | -19 | -10 | -7 | 1 | — | — | -16 | -15 | -1 |
| 2025-09 | -17 | -10 | -10 | 0 | — | — | -10 | -16 | 3 |
| 2025-10 | -23 | -7 | -7 | 3 | — | — | -18 | -15 | 2 |
| 2025-11 | -25 | -9 | -10 | 2 | — | — | -20 | -15 | 2 |
| 2025-12 | -22 | -5 | -8 | -1 | — | — | -11 | -17 | 1 |
| 2026-01 | -21 | -10 | -6 | -4 | — | 2 | -8 | -34 | -2 |
| 2026-02 | -27 | -9 | -11 | 1 | — | 3 | -12 | -28 | 1 |
| 2026-03 | -26 | -7 | -7 | 2 | — | -1 | -16 | -26 | 4 |
| 2026-04 | -29 | -20 | -7 | 4 | -2 | -1 | -11 | -29 | 0 |
| 2026-05 | -24 | -16 | -16 | 6 | 0 | 1 | -16 | -29 | -6 |
| 2026-06 | -28 | -22 | -10 | 6 | -1 | -2 | -16 | -32 | -3 |
| 2026-07 | -32 | -22 | -11 | 5 | -3 | -7 | -18 | -28 | 1 |
| 2026-08 | -27 | -17 | -13 | 0 | -2 | -4 | -12 | -23 | -4 |
| 2026-09 | -40 | -22 | -11 | -1 | -2 | -7 | -16 | -16 | -11 |
| 2026-10 | -31 | -20 | -16 | 2 | -3 | -8 | -19 | -13 | -6 |
| 2026-11 | -29 | -23 | -17 | 2 | -2 | -7 | -9 | -18 | -6 |
| 2026-12 | -33 | -34 | -14 | 3 | -2 | -5 | -8 | -16 | 1 |

## Sentiment by model

How good people say each model is, not what they think of the company behind it. That's why most models score positive even though most labs score negative. Net is the positive share minus the negative share, and it can still change during a model's first 45 days. Ratings are comments that say how good the model is, so there are fewer of them than mentions. Models need 40 to get a score.

| Model | NegativeNeg.PositivePos. |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kimi K3.2 Flash Dec 22, 2026No earlier model$0.3 input$1.2 output · 4 ratings |  | Few ratings | 4 | 2026-12-22 | — | $0.3 | $1.2 |
| Sample4 ratings · Day 5 of 45 Release2026-12-22 Per 1M tokens$0.3 in / $1.2 out [Search HN comments about Kimi K3.2 Flash ↗](https://hn.algolia.com/?query=Kimi%20K3.2%20Flash&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 5.6 Dec 21, 2026−65 vs Opus 5.5$4 input$20 output · 227 ratings | 49%40% | **−10** | 227 | 2026-12-21 | −65 | $4 | $20 |
| Negative / positive49% / 40% Sample227 ratings · Day 6 of 45 Release2026-12-21 Change vs Opus 5.5−65 points Per 1M tokens$4 in / $20 out [Search HN comments about Opus 5.6 ↗](https://hn.algolia.com/?query=Opus%205.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Sonnet 5.6 Dec 21, 2026No earlier model$2 input$10 output · 23 ratings |  | Few ratings | 23 | 2026-12-21 | — | $2 | $10 |
| Sample23 ratings · Day 6 of 45 Release2026-12-21 Per 1M tokens$2 in / $10 out [Search HN comments about Sonnet 5.6 ↗](https://hn.algolia.com/?query=Sonnet%205.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini Helium Dec 18, 2026+24 vs Gemini 4 Hydrogen$1.5 input$7.5 output · 49 ratings | 12%80% | **+67** | 49 | 2026-12-18 | +24 | $1.5 | $7.5 |
| Negative / positive12% / 80% Sample49 ratings · Day 9 of 45 Release2026-12-18 Change vs Gemini 4 Hydrogen+24 points Per 1M tokens$1.5 in / $7.5 out [Search HN comments about Gemini Helium ↗](https://hn.algolia.com/?query=Gemini%20Helium&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Meta Muse Glimmer 1.5Open Dec 18, 2026−9 vs Muse Glimmer$0.3 input$1.2 output · 75 ratings | 12%71% | **+59** | 75 | 2026-12-18 | −9 | $0.3 | $1.2 |
| WeightsOpen Negative / positive12% / 71% Sample75 ratings · Day 9 of 45 Release2026-12-18 Change vs Muse Glimmer−9 points Per 1M tokens$0.3 in / $1.2 out [Search HN comments about Muse Glimmer 1.5 ↗](https://hn.algolia.com/?query=Muse%20Glimmer%201.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Mistral 5Open Dec 17, 2026No earlier model$0.105–0.21 input$0.3–0.6 output · 108 ratings | 11%77% | **+66** | 108 | 2026-12-17 | — | $0.105–0.21 | $0.3–0.6 |
| WeightsOpen Negative / positive11% / 77% Sample108 ratings · Day 10 of 45 Release2026-12-17 Nano per 1M tokens$0.105 in / $0.3 outFlash per 1M tokens$0.21 in / $0.6 out [Search HN comments about Mistral 5 ↗](https://hn.algolia.com/?query=Mistral%205&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| DeepSeek V4.1 Flash 1214Open Dec 14, 2026+19 vs DeepSeek V4.1 Flash$0.15–0.3 input$0.6–1.2 output · 178 ratings | 8%80% | **+71** | 178 | 2026-12-14 | +19 | $0.15–0.3 | $0.6–1.2 |
| WeightsOpen Negative / positive8% / 80% Sample178 ratings · Day 13 of 45 Release2026-12-14 Change vs DeepSeek V4.1 Flash+19 points Off-peak per 1M tokens$0.15 in / $0.6 outPeak per 1M tokens$0.3 in / $1.2 out [Search HN comments about DeepSeek V4.1 Flash 1214 ↗](https://hn.algolia.com/?query=DeepSeek%20V4.1%20Flash%201214&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-6.3 Astra Dec 11, 2026+47 vs GPT-6.2$8 input$40 output · 417 ratings | 21%66% | **+44** | 417 | 2026-12-11 | +47 | $8 | $40 |
| Negative / positive21% / 66% Sample417 ratings · Day 16 of 45 Release2026-12-11 Change vs GPT-6.2+47 points Per 1M tokens$8 in / $40 out [Search HN comments about GPT-6.3 Astra ↗](https://hn.algolia.com/?query=GPT-6.3%20Astra&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Meta Muse Ember 1.1 Dec 8, 2026No earlier model$0.07 input$0.35 output · 32 ratings |  | Few ratings | 32 | 2026-12-08 | — | $0.07 | $0.35 |
| Sample32 ratings · Day 19 of 45 Release2026-12-08 Per 1M tokens$0.07 in / $0.35 out [Search HN comments about Muse Ember 1.1 ↗](https://hn.algolia.com/?query=Muse%20Ember%201.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| MiniMax M4Open Dec 3, 2026No earlier model$0.8 input$3.1 output · 36 ratings |  | Few ratings | 36 | 2026-12-03 | — | $0.8 | $3.1 |
| WeightsOpen Sample36 ratings · Day 24 of 45 Release2026-12-03 Per 1M tokens$0.8 in / $3.1 out [Search HN comments about MiniMax M4 ↗](https://hn.algolia.com/?query=MiniMax%20M4&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Amazon ErgoOpen Dec 1, 2026No earlier model$1 input$3 output · 41 ratings | 29%51% | **+22** | 41 | 2026-12-01 | — | $1 | $3 |
| WeightsOpen Negative / positive29% / 51% Sample41 ratings · Day 26 of 45 Release2026-12-01 Per 1M tokens$1 in / $3 out [Search HN comments about Ergo ↗](https://hn.algolia.com/?query=Ergo&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-5.4Open Nov 23, 2026No earlier model$1.4 input$4.4 output · 34 ratings |  | Few ratings | 34 | 2026-11-23 | — | $1.4 | $4.4 |
| WeightsOpen Sample34 ratings · Day 34 of 45 Release2026-11-23 Per 1M tokens (Dec 2026)$1.4 in / $4.4 out [Search HN comments about GLM-5.4 ↗](https://hn.algolia.com/?query=GLM-5.4&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 4 Neon Nov 18, 2026No earlier model$3 input$15 output · 568 ratings | 11%78% | **+67** | 568 | 2026-11-18 | — | $3 | $15 |
| Negative / positive11% / 78% Sample568 ratings · Day 39 of 45 Release2026-11-18 Per 1M tokens$3 in / $15 out [Search HN comments about Gemini 4 Neon ↗](https://hn.algolia.com/?query=Gemini%204%20Neon&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-6.2 Nov 17, 2026−37 vs GPT-6.1 Sol$2–8 input$10–40 output · 218 ratings | 42%39% | **−3** | 218 | 2026-11-17 | −37 | $2–8 | $10–40 |
| Negative / positive42% / 39% Sample218 ratings · Day 40 of 45 Release2026-11-17 Change vs GPT-6.1 Sol−37 points Sol per 1M tokens$2 in / $10 outAstra per 1M tokens$8 in / $40 out [Search HN comments about GPT-6.2 ↗](https://hn.algolia.com/?query=GPT-6.2&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Qwen4Open Nov 16, 2026No earlier modelNo priceNo price · 478 ratings | 18%69% | **+51** | 478 | 2026-11-16 | — | — | — |
| WeightsOpen Negative / positive18% / 69% Sample478 ratings · Day 41 of 45 Release2026-11-16 Per 1M tokensUnavailable [Search HN comments about Qwen4 ↗](https://hn.algolia.com/?query=Qwen4&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 4 Hydrogen Nov 12, 2026+15 vs Gemini 3.8 Flash$1.5 input$7.5 output · 127 ratings | 19%61% | **+43** | 127 | 2026-11-12 | +15 | $1.5 | $7.5 |
| Negative / positive19% / 61% Sample127 ratings · Day 45 of 45 Release2026-11-12 Change vs Gemini 3.8 Flash+15 points Per 1M tokens$1.5 in / $7.5 out [Search HN comments about Gemini 4 Hydrogen ↗](https://hn.algolia.com/?query=Gemini%204%20Hydrogen&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Mythos 5.2 Nov 9, 2026No earlier modelNo priceNo price · 123 ratings | 24%46% | **+22** | 123 | 2026-11-09 | — | — | — |
| Negative / positive24% / 46% Sample123 ratings Release2026-11-09 Per 1M tokensUnavailable [Search HN comments about Mythos 5.2 ↗](https://hn.algolia.com/?query=Mythos%205.2&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Fable 5.2 Nov 9, 2026−7 vs Fable 5.1$8 input$40 output · 1,082 ratings | 41%43% | **+2** | 1,082 | 2026-11-09 | −7 | $8 | $40 |
| Negative / positive41% / 43% Sample1,082 ratings Release2026-11-09 Change vs Fable 5.1−7 points Per 1M tokens$8 in / $40 out [Search HN comments about Fable 5.2 ↗](https://hn.algolia.com/?query=Fable%205.2&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Kimi K3.1 ProOpen Nov 4, 2026No earlier model$2 input$10 output · 89 ratings | 27%55% | **+28** | 89 | 2026-11-04 | — | $2 | $10 |
| WeightsOpen Negative / positive27% / 55% Sample89 ratings Release2026-11-04 Per 1M tokens (Dec 2026)$2 in / $10 out [Search HN comments about Kimi K3.1 Pro ↗](https://hn.algolia.com/?query=Kimi%20K3.1%20Pro&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 4 Carbon Oct 28, 2026No earlier model$2 input$10 output · 202 ratings | 31%55% | **+24** | 202 | 2026-10-28 | — | $2 | $10 |
| Negative / positive31% / 55% Sample202 ratings Release2026-10-28 Per 1M tokens$2 in / $10 out [Search HN comments about Gemini 4 Carbon ↗](https://hn.algolia.com/?query=Gemini%204%20Carbon&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Haiku 5.5 Oct 7, 2026No earlier model$0.1 input$0.5 output · 79 ratings | 17%65% | **+48** | 79 | 2026-10-07 | — | $0.1 | $0.5 |
| Negative / positive17% / 65% Sample79 ratings Release2026-10-07 Per 1M tokens$0.1 in / $0.5 out [Search HN comments about Haiku 5.5 ↗](https://hn.algolia.com/?query=Haiku%205.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 4 Argon Sep 30, 2026−5 vs Gemini 3.1 Pro$2 input$10 output · 287 ratings | 31%55% | **+24** | 287 | 2026-09-30 | −5 | $2 | $10 |
| Negative / positive31% / 55% Sample287 ratings Release2026-09-30 Change vs Gemini 3.1 Pro−5 points Per 1M tokens$2 in / $10 out [Search HN comments about Gemini 4 Argon ↗](https://hn.algolia.com/?query=Gemini%204%20Argon&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-6.1 Sol Sep 29, 2026+55 vs GPT-6 Sol$2 input$10 output · 223 ratings | 27%61% | **+34** | 223 | 2026-09-29 | +55 | $2 | $10 |
| Negative / positive27% / 61% Sample223 ratings Release2026-09-29 Change vs GPT-6 Sol+55 points Per 1M tokens$2 in / $10 out [Search HN comments about GPT-6.1 Sol ↗](https://hn.algolia.com/?query=GPT-6.1%20Sol&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Sonnet 5.5 Sep 28, 2026+50 vs Sonnet 5$2 input$10 output · 137 ratings | 22%59% | **+37** | 137 | 2026-09-28 | +50 | $2 | $10 |
| Negative / positive22% / 59% Sample137 ratings Release2026-09-28 Change vs Sonnet 5+50 points Per 1M tokens$2 in / $10 out [Search HN comments about Sonnet 5.5 ↗](https://hn.algolia.com/?query=Sonnet%205.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 5.5 Sep 22, 2026+81 vs Opus 5$4 input$20 output · 1,408 ratings | 18%72% | **+55** | 1,408 | 2026-09-22 | +81 | $4 | $20 |
| Negative / positive18% / 72% Sample1,408 ratings Release2026-09-22 Change vs Opus 5+81 points Per 1M tokens$4 in / $20 out [Search HN comments about Opus 5.5 ↗](https://hn.algolia.com/?query=Opus%205.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-6 Luna Sep 22, 2026−25 vs GPT-5.6 Luna$0.1 input$0.5 output · 267 ratings | 28%54% | **+26** | 267 | 2026-09-22 | −25 | $0.1 | $0.5 |
| Negative / positive28% / 54% Sample267 ratings Release2026-09-22 Change vs GPT-5.6 Luna−25 points Per 1M tokens$0.1 in / $0.5 out [Search HN comments about GPT-6 Luna ↗](https://hn.algolia.com/?query=GPT-6%20Luna&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-6 Sol Sep 22, 2026−56 vs GPT-5.6 Sol$2 input$10 output · 92 ratings | 51%30% | **−21** | 92 | 2026-09-22 | −56 | $2 | $10 |
| Negative / positive51% / 30% Sample92 ratings Release2026-09-22 Change vs GPT-5.6 Sol−56 points Per 1M tokens$2 in / $10 out [Search HN comments about GPT-6 Sol ↗](https://hn.algolia.com/?query=GPT-6%20Sol&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| DeepSeek V4.1 FlashOpen Sep 10, 2026−4 vs DeepSeek V4$0.051 input$0.567 output · 164 ratings | 17%69% | **+52** | 164 | 2026-09-10 | −4 | $0.051 | $0.567 |
| WeightsOpen Negative / positive17% / 69% Sample164 ratings Release2026-09-10 Change vs DeepSeek V4−4 points Per 1M tokens$0.051 in / $0.567 out [Search HN comments about DeepSeek V4.1 Flash ↗](https://hn.algolia.com/?query=DeepSeek%20V4.1%20Flash&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-6 Astra Sep 3, 2026No earlier model$10 input$50 output · 788 ratings | 29%56% | **+26** | 788 | 2026-09-03 | — | $10 | $50 |
| Negative / positive29% / 56% Sample788 ratings Release2026-09-03 Per 1M tokens$10 in / $50 out [Search HN comments about GPT-6 Astra ↗](https://hn.algolia.com/?query=GPT-6%20Astra&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Meta Muse Spark 1.3 Sep 2, 2026No earlier model$1.25 input$4.25 output · 78 ratings | 17%60% | **+44** | 78 | 2026-09-02 | — | $1.25 | $4.25 |
| Negative / positive17% / 60% Sample78 ratings Release2026-09-02 Per 1M tokens$1.25 in / $4.25 out [Search HN comments about Muse Spark 1.3 ↗](https://hn.algolia.com/?query=Muse%20Spark%201.3&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 3.8 Flash Sep 2, 2026+7 vs Gemini 3.5 Flash$0.825 input$4.125 output · 120 ratings | 29%57% | **+28** | 120 | 2026-09-02 | +7 | $0.825 | $4.125 |
| Negative / positive29% / 57% Sample120 ratings Release2026-09-02 Change vs Gemini 3.5 Flash+7 points Per 1M tokens$0.825 in / $4.125 out [Search HN comments about Gemini 3.8 Flash ↗](https://hn.algolia.com/?query=Gemini%203.8%20Flash&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Fable 5.1 Sep 1, 2026No earlier model$10 input$50 output · 841 ratings | 37%46% | **+9** | 841 | 2026-09-01 | — | $10 | $50 |
| Negative / positive37% / 46% Sample841 ratings Release2026-09-01 Per 1M tokens$10 in / $50 out [Search HN comments about Fable 5.1 ↗](https://hn.algolia.com/?query=Fable%205.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Mythos 5.1 Sep 1, 2026−19 vs Mythos PreviewNo priceNo price · 94 ratings | 31%35% | **+4** | 94 | 2026-09-01 | −19 | — | — |
| Negative / positive31% / 35% Sample94 ratings Release2026-09-01 Change vs Mythos Preview−19 points Per 1M tokensUnavailable [Search HN comments about Mythos 5.1 ↗](https://hn.algolia.com/?query=Mythos%205.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-5.3Open Aug 14, 2026+8 vs GLM-5.2$1.4 input$4.4 output · 363 ratings | 13%72% | **+59** | 363 | 2026-08-14 | +8 | $1.4 | $4.4 |
| WeightsOpen Negative / positive13% / 72% Sample363 ratings Release2026-08-14 Change vs GLM-5.2+8 points Per 1M tokens (Dec 2026)$1.4 in / $4.4 out [Search HN comments about GLM-5.3 ↗](https://hn.algolia.com/?query=GLM-5.3&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 3.7 Flash Aug 13, 2026No earlier modelNo priceNo price · 55 ratings | 31%55% | **+24** | 55 | 2026-08-13 | — | — | — |
| Negative / positive31% / 55% Sample55 ratings Release2026-08-13 Per 1M tokensUnavailable [Search HN comments about Gemini 3.7 Flash ↗](https://hn.algolia.com/?query=Gemini%203.7%20Flash&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Grok 4.6 Aug 12, 2026−4 vs Grok 4.5$2 input$6 output · 98 ratings | 19%68% | **+49** | 98 | 2026-08-12 | −4 | $2 | $6 |
| Negative / positive19% / 68% Sample98 ratings Release2026-08-12 Change vs Grok 4.5−4 points Per 1M tokens$2 in / $6 out [Search HN comments about Grok 4.6 ↗](https://hn.algolia.com/?query=Grok%204.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Meta Muse GlimmerOpen Aug 10, 2026No earlier model$0.3 input$1.2 output · 60 ratings | 10%78% | **+68** | 60 | 2026-08-10 | — | $0.3 | $1.2 |
| WeightsOpen Negative / positive10% / 78% Sample60 ratings Release2026-08-10 Per 1M tokens$0.3 in / $1.2 out [Search HN comments about Muse Glimmer ↗](https://hn.algolia.com/?query=Muse%20Glimmer&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 5 Jul 24, 2026−40 vs Opus 4.8$5 input$25 output · 888 ratings | 56%30% | **−26** | 888 | 2026-07-24 | −40 | $5 | $25 |
| Negative / positive56% / 30% Sample888 ratings Release2026-07-24 Change vs Opus 4.8−40 points Per 1M tokens$5 in / $25 out [Search HN comments about Opus 5 ↗](https://hn.algolia.com/?query=Opus%205&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Qwen 3.8Open Jul 19, 2026−16 vs Qwen3.6$2 input$6 output · 347 ratings | 21%62% | **+41** | 347 | 2026-07-19 | −16 | $2 | $6 |
| WeightsOpen Negative / positive21% / 62% Sample347 ratings Release2026-07-19 Change vs Qwen3.6−16 points Per 1M tokens$2 in / $6 out [Search HN comments about Qwen 3.8 ↗](https://hn.algolia.com/?query=Qwen%203.8&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Kimi K3Open Jul 16, 2026−24 vs Kimi K2.6$3 input$15 output · 398 ratings | 19%68% | **+49** | 398 | 2026-07-16 | −24 | $3 | $15 |
| WeightsOpen Negative / positive19% / 68% Sample398 ratings Release2026-07-16 Change vs Kimi K2.6−24 points Per 1M tokens (Dec 2026)$3 in / $15 out [Search HN comments about Kimi K3 ↗](https://hn.algolia.com/?query=Kimi%20K3&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.6 Luna Jul 9, 2026No earlier model$0.2 input$1.2 output · 207 ratings | 20%71% | **+51** | 207 | 2026-07-09 | — | $0.2 | $1.2 |
| Negative / positive20% / 71% Sample207 ratings Release2026-07-09 Per 1M tokens$0.2 in / $1.2 out [Search HN comments about GPT-5.6 Luna ↗](https://hn.algolia.com/?query=GPT-5.6%20Luna&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.6 Terra Jul 9, 2026No earlier model$2 input$12 output · 81 ratings | 41%43% | **+3** | 81 | 2026-07-09 | — | $2 | $12 |
| Negative / positive41% / 43% Sample81 ratings Release2026-07-09 Per 1M tokens$2 in / $12 out [Search HN comments about GPT-5.6 Terra ↗](https://hn.algolia.com/?query=GPT-5.6%20Terra&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Grok 4.5 Jul 8, 2026+31 vs Grok 4$2 input$6 output · 108 ratings | 15%68% | **+53** | 108 | 2026-07-08 | +31 | $2 | $6 |
| Negative / positive15% / 68% Sample108 ratings Release2026-07-08 Change vs Grok 4+31 points Per 1M tokens$2 in / $6 out [Search HN comments about Grok 4.5 ↗](https://hn.algolia.com/?query=Grok%204.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Sonnet 5 Jun 30, 2026−42 vs Sonnet 4.6$2 input$10 output · 172 ratings | 50%37% | **−13** | 172 | 2026-06-30 | −42 | $2 | $10 |
| Negative / positive50% / 37% Sample172 ratings Release2026-06-30 Change vs Sonnet 4.6−42 points Per 1M tokens$2 in / $10 out [Search HN comments about Sonnet 5 ↗](https://hn.algolia.com/?query=Sonnet%205&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.6 Sol Jun 26, 2026−12 vs GPT-5.5$4 input$20 output · 392 ratings | 24%59% | **+35** | 392 | 2026-06-26 | −12 | $4 | $20 |
| Negative / positive24% / 59% Sample392 ratings Release2026-06-26 Change vs GPT-5.5−12 points Per 1M tokens$4 in / $20 out [Search HN comments about GPT-5.6 Sol ↗](https://hn.algolia.com/?query=GPT-5.6%20Sol&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-5.2Open Jun 22, 2026−20 vs GLM-5.1$1.4 input$4.4 output · 546 ratings | 18%69% | **+51** | 546 | 2026-06-22 | −20 | $1.4 | $4.4 |
| WeightsOpen Negative / positive18% / 69% Sample546 ratings Release2026-06-22 Change vs GLM-5.1−20 points Per 1M tokens (Dec 2026)$1.4 in / $4.4 out [Search HN comments about GLM-5.2 ↗](https://hn.algolia.com/?query=GLM-5.2&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 4.8 May 28, 2026+25 vs Opus 4.7$5 input$25 output · 717 ratings | 36%50% | **+14** | 717 | 2026-05-28 | +25 | $5 | $25 |
| Negative / positive36% / 50% Sample717 ratings Release2026-05-28 Change vs Opus 4.7+25 points Per 1M tokens$5 in / $25 out [Search HN comments about Opus 4.8 ↗](https://hn.algolia.com/?query=Opus%204.8&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 3.5 Flash May 19, 2026−37 vs Gemini 3 Flash$1.5 input$9 output · 77 ratings | 30%51% | **+21** | 77 | 2026-05-19 | −37 | $1.5 | $9 |
| Negative / positive30% / 51% Sample77 ratings Release2026-05-19 Change vs Gemini 3 Flash−37 points Per 1M tokens$1.5 in / $9 out [Search HN comments about Gemini 3.5 Flash ↗](https://hn.algolia.com/?query=Gemini%203.5%20Flash&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Qwen3.7Open May 18, 2026No earlier modelNo priceNo price · 50 ratings | 8%74% | **+66** | 50 | 2026-05-18 | — | — | — |
| WeightsOpen Negative / positive8% / 74% Sample50 ratings Release2026-05-18 Per 1M tokensUnavailable [Search HN comments about Qwen3.7 ↗](https://hn.algolia.com/?query=Qwen3.7&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| DeepSeek V4Open Apr 24, 2026+21 vs DeepSeek R1$0.79 input$1.57 output · 338 ratings | 15%71% | **+56** | 338 | 2026-04-24 | +21 | $0.79 | $1.57 |
| WeightsOpen Negative / positive15% / 71% Sample338 ratings Release2026-04-24 Change vs DeepSeek R1+21 points Per 1M tokens$0.79 in / $1.57 out [Search HN comments about DeepSeek V4 ↗](https://hn.algolia.com/?query=DeepSeek%20V4&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.5 Apr 23, 2026+9 vs GPT-5.4$5 input$30 output · 440 ratings | 19%66% | **+47** | 440 | 2026-04-23 | +9 | $5 | $30 |
| Negative / positive19% / 66% Sample440 ratings Release2026-04-23 Change vs GPT-5.4+9 points Per 1M tokens$5 in / $30 out [Search HN comments about GPT-5.5 ↗](https://hn.algolia.com/?query=GPT-5.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Kimi K2.6Open Apr 20, 2026+15 vs Kimi K2.5$0.65 input$3.41 output · 95 ratings | 7%80% | **+73** | 95 | 2026-04-20 | +15 | $0.65 | $3.41 |
| WeightsOpen Negative / positive7% / 80% Sample95 ratings Release2026-04-20 Change vs Kimi K2.5+15 points Per 1M tokens$0.65 in / $3.41 out [Search HN comments about Kimi K2.6 ↗](https://hn.algolia.com/?query=Kimi%20K2.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 4.7 Apr 16, 2026−37 vs Opus 4.6$5 input$25 output · 617 ratings | 48%37% | **−11** | 617 | 2026-04-16 | −37 | $5 | $25 |
| Negative / positive48% / 37% Sample617 ratings Release2026-04-16 Change vs Opus 4.6−37 points Per 1M tokens$5 in / $25 out [Search HN comments about Opus 4.7 ↗](https://hn.algolia.com/?query=Opus%204.7&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-5.1Open Apr 7, 2026+18 vs GLM-5$1.4 input$4.4 output · 178 ratings | 11%82% | **+71** | 178 | 2026-04-07 | +18 | $1.4 | $4.4 |
| WeightsOpen Negative / positive11% / 82% Sample178 ratings Release2026-04-07 Change vs GLM-5+18 points Per 1M tokens$1.4 in / $4.4 out [Search HN comments about GLM-5.1 ↗](https://hn.algolia.com/?query=GLM-5.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Mythos Preview Apr 7, 2026No earlier modelNo priceNo price · 583 ratings | 25%48% | **+23** | 583 | 2026-04-07 | — | — | — |
| Negative / positive25% / 48% Sample583 ratings Release2026-04-07 Per 1M tokensUnavailable [Search HN comments about Mythos Preview ↗](https://hn.algolia.com/?query=Mythos%20Preview&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Qwen3.6Open Apr 2, 2026+8 vs Qwen3.5$0.325 input$1.95 output · 318 ratings | 15%71% | **+57** | 318 | 2026-04-02 | +8 | $0.325 | $1.95 |
| WeightsOpen Negative / positive15% / 71% Sample318 ratings Release2026-04-02 Change vs Qwen3.5+8 points Per 1M tokens$0.325 in / $1.95 out [Search HN comments about Qwen3.6 ↗](https://hn.algolia.com/?query=Qwen3.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemma 4Open Apr 2, 2026+8 vs Gemma 3No priceNo price · 397 ratings | 23%62% | **+39** | 397 | 2026-04-02 | +8 | — | — |
| WeightsOpen Negative / positive23% / 62% Sample397 ratings Release2026-04-02 Change vs Gemma 3+8 points Per 1M tokensUnavailable [Search HN comments about Gemma 4 ↗](https://hn.algolia.com/?query=Gemma%204&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.4 Mar 5, 2026−15 vs GPT-5.3 Codex$2.5 input$15 output · 311 ratings | 24%62% | **+38** | 311 | 2026-03-05 | −15 | $2.5 | $15 |
| Negative / positive24% / 62% Sample311 ratings Release2026-03-05 Change vs GPT-5.3 Codex−15 points Per 1M tokens$2.5 in / $15 out [Search HN comments about GPT-5.4 ↗](https://hn.algolia.com/?query=GPT-5.4&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 3.1 Pro Feb 19, 2026−3 vs Gemini 3$2 input$12 output · 70 ratings | 31%60% | **+29** | 70 | 2026-02-19 | −3 | $2 | $12 |
| Negative / positive31% / 60% Sample70 ratings Release2026-02-19 Change vs Gemini 3−3 points Per 1M tokens$2 in / $12 out [Search HN comments about Gemini 3.1 Pro ↗](https://hn.algolia.com/?query=Gemini%203.1%20Pro&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Sonnet 4.6 Feb 17, 2026+6 vs Sonnet 4.5$3 input$15 output · 116 ratings | 28%58% | **+29** | 116 | 2026-02-17 | +6 | $3 | $15 |
| Negative / positive28% / 58% Sample116 ratings Release2026-02-17 Change vs Sonnet 4.5+6 points Per 1M tokens$3 in / $15 out [Search HN comments about Sonnet 4.6 ↗](https://hn.algolia.com/?query=Sonnet%204.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Qwen3.5Open Feb 16, 2026−3 vs Qwen3$0.26 input$1.56 output · 271 ratings | 17%66% | **+49** | 271 | 2026-02-16 | −3 | $0.26 | $1.56 |
| WeightsOpen Negative / positive17% / 66% Sample271 ratings Release2026-02-16 Change vs Qwen3−3 points Per 1M tokens$0.26 in / $1.56 out [Search HN comments about Qwen3.5 ↗](https://hn.algolia.com/?query=Qwen3.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-5Open Feb 11, 2026−1 vs GLM-4.7$1 input$3.2 output · 96 ratings | 20%73% | **+53** | 96 | 2026-02-11 | −1 | $1 | $3.2 |
| WeightsOpen Negative / positive20% / 73% Sample96 ratings Release2026-02-11 Change vs GLM-4.7−1 points Per 1M tokens$1 in / $3.2 out [Search HN comments about GLM-5 ↗](https://hn.algolia.com/?query=GLM-5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.3 Codex Feb 5, 2026+7 vs GPT-5.2$1.75 input$14 output · 99 ratings | 18%71% | **+53** | 99 | 2026-02-05 | +7 | $1.75 | $14 |
| Negative / positive18% / 71% Sample99 ratings Release2026-02-05 Change vs GPT-5.2+7 points Per 1M tokens$1.75 in / $14 out [Search HN comments about GPT-5.3 Codex ↗](https://hn.algolia.com/?query=GPT-5.3%20Codex&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 4.6 Feb 5, 2026−29 vs Opus 4.5$5 input$25 output · 692 ratings | 30%56% | **+26** | 692 | 2026-02-05 | −29 | $5 | $25 |
| Negative / positive30% / 56% Sample692 ratings Release2026-02-05 Change vs Opus 4.5−29 points Per 1M tokens$5 in / $25 out [Search HN comments about Opus 4.6 ↗](https://hn.algolia.com/?query=Opus%204.6&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Kimi K2.5Open Jan 27, 2026−4 vs Kimi K2$0.6 input$3 output · 107 ratings | 16%74% | **+58** | 107 | 2026-01-27 | −4 | $0.6 | $3 |
| WeightsOpen Negative / positive16% / 74% Sample107 ratings Release2026-01-27 Change vs Kimi K2−4 points Per 1M tokens$0.6 in / $3 out [Search HN comments about Kimi K2.5 ↗](https://hn.algolia.com/?query=Kimi%20K2.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-4.7Open Dec 22, 2025−25 vs GLM-4.5$0.4 input$1.75 output · 115 ratings | 17%71% | **+54** | 115 | 2025-12-22 | −25 | $0.4 | $1.75 |
| WeightsOpen Negative / positive17% / 71% Sample115 ratings Release2025-12-22 Change vs GLM-4.5−25 points Per 1M tokens$0.4 in / $1.75 out [Search HN comments about GLM-4.7 ↗](https://hn.algolia.com/?query=GLM-4.7&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 3 Flash Dec 17, 2025No earlier model$0.5 input$3 output · 71 ratings | 16%73% | **+58** | 71 | 2025-12-17 | — | $0.5 | $3 |
| Negative / positive16% / 73% Sample71 ratings Release2025-12-17 Per 1M tokens$0.5 in / $3 out [Search HN comments about Gemini 3 Flash ↗](https://hn.algolia.com/?query=Gemini%203%20Flash&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.2 Dec 11, 2025+39 vs GPT-5.1$1.75 input$14 output · 254 ratings | 22%68% | **+46** | 254 | 2025-12-11 | +39 | $1.75 | $14 |
| Negative / positive22% / 68% Sample254 ratings Release2025-12-11 Change vs GPT-5.1+39 points Per 1M tokens$1.75 in / $14 out [Search HN comments about GPT-5.2 ↗](https://hn.algolia.com/?query=GPT-5.2&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 4.5 Nov 24, 2025+38 vs Opus 4.1$5 input$25 output · 520 ratings | 16%71% | **+55** | 520 | 2025-11-24 | +38 | $5 | $25 |
| Negative / positive16% / 71% Sample520 ratings Release2025-11-24 Change vs Opus 4.1+38 points Per 1M tokens$5 in / $25 out [Search HN comments about Opus 4.5 ↗](https://hn.algolia.com/?query=Opus%204.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 3 Nov 18, 2025−19 vs Gemini 2.5 Pro$2 input$12 output · 504 ratings | 28%60% | **+32** | 504 | 2025-11-18 | −19 | $2 | $12 |
| Negative / positive28% / 60% Sample504 ratings Release2025-11-18 Change vs Gemini 2.5 Pro−19 points Per 1M tokens$2 in / $12 out [Search HN comments about Gemini 3 ↗](https://hn.algolia.com/?query=Gemini%203&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5.1 Nov 12, 2025+9 vs GPT-5$1.25 input$10 output · 162 ratings | 38%45% | **+7** | 162 | 2025-11-12 | +9 | $1.25 | $10 |
| Negative / positive38% / 45% Sample162 ratings Release2025-11-12 Change vs GPT-5+9 points Per 1M tokens$1.25 in / $10 out [Search HN comments about GPT-5.1 ↗](https://hn.algolia.com/?query=GPT-5.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Sonnet 4.5 Sep 29, 2025−12 vs Claude 4$3 input$15 output · 219 ratings | 33%56% | **+23** | 219 | 2025-09-29 | −12 | $3 | $15 |
| Negative / positive33% / 56% Sample219 ratings Release2025-09-29 Change vs Claude 4−12 points Per 1M tokens$3 in / $15 out [Search HN comments about Sonnet 4.5 ↗](https://hn.algolia.com/?query=Sonnet%204.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-5 Aug 7, 2025−27 vs o3$1.25 input$10 output · 1,191 ratings | 43%41% | **−2** | 1,191 | 2025-08-07 | −27 | $1.25 | $10 |
| Negative / positive43% / 41% Sample1,191 ratings Release2025-08-07 Change vs o3−27 points Per 1M tokens$1.25 in / $10 out [Search HN comments about GPT-5 ↗](https://hn.algolia.com/?query=GPT-5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| OpenAI gpt-ossOpen Aug 5, 2025No earlier modelNo priceNo price · 181 ratings | 30%55% | **+25** | 181 | 2025-08-05 | — | — | — |
| WeightsOpen Negative / positive30% / 55% Sample181 ratings Release2025-08-05 Per 1M tokensUnavailable [Search HN comments about gpt-oss ↗](https://hn.algolia.com/?query=gpt-oss&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude Opus 4.1 Aug 5, 2025−18 vs Claude 4$15 input$75 output · 95 ratings | 33%50% | **+17** | 95 | 2025-08-05 | −18 | $15 | $75 |
| Negative / positive33% / 50% Sample95 ratings Release2025-08-05 Change vs Claude 4−18 points Per 1M tokens$15 in / $75 out [Search HN comments about Opus 4.1 ↗](https://hn.algolia.com/?query=Opus%204.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GLM-4.5Open Jul 28, 2025No earlier model$0.6 input$2.2 output · 82 ratings | 6%85% | **+79** | 82 | 2025-07-28 | — | $0.6 | $2.2 |
| WeightsOpen Negative / positive6% / 85% Sample82 ratings Release2025-07-28 Per 1M tokens$0.6 in / $2.2 out [Search HN comments about GLM-4.5 ↗](https://hn.algolia.com/?query=GLM-4.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Kimi K2Open Jul 11, 2025No earlier model$0.6 input$2.5 output · 71 ratings | 11%73% | **+62** | 71 | 2025-07-11 | — | $0.6 | $2.5 |
| WeightsOpen Negative / positive11% / 73% Sample71 ratings Release2025-07-11 Per 1M tokens$0.6 in / $2.5 out [Search HN comments about Kimi K2 ↗](https://hn.algolia.com/?query=Kimi%20K2&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Grok 4 Jul 10, 2025−16 vs Grok 3$3 input$15 output · 95 ratings | 31%53% | **+22** | 95 | 2025-07-10 | −16 | $3 | $15 |
| Negative / positive31% / 53% Sample95 ratings Release2025-07-10 Change vs Grok 3−16 points Per 1M tokens$3 in / $15 out [Search HN comments about Grok 4 ↗](https://hn.algolia.com/?query=Grok%204&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude 4 May 22, 2025+14 vs Claude 3.7 Sonnet$3–15 input$15–75 output · 336 ratings | 26%61% | **+35** | 336 | 2025-05-22 | +14 | $3–15 | $15–75 |
| Negative / positive26% / 61% Sample336 ratings Release2025-05-22 Change vs Claude 3.7 Sonnet+14 points Sonnet per 1M tokens$3 in / $15 outOpus per 1M tokens$15 in / $75 out [Search HN comments about Claude 4 ↗](https://hn.algolia.com/?query=Claude%204&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Qwen3Open Apr 28, 2025No earlier modelNo priceNo price · 121 ratings | 20%72% | **+52** | 121 | 2025-04-28 | — | — | — |
| WeightsOpen Negative / positive20% / 72% Sample121 ratings Release2025-04-28 Per 1M tokensUnavailable [Search HN comments about Qwen3 ↗](https://hn.algolia.com/?query=Qwen3&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| OpenAI o3 Apr 16, 2025No earlier model$10 input$40 output · 209 ratings | 32%57% | **+25** | 209 | 2025-04-16 | — | $10 | $40 |
| Negative / positive32% / 57% Sample209 ratings Release2025-04-16 Per 1M tokens$10 in / $40 out [Search HN comments about o3 ↗](https://hn.algolia.com/?query=o3&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-4.1 Apr 14, 2025No earlier model$2 input$8 output · 83 ratings | 28%57% | **+29** | 83 | 2025-04-14 | — | $2 | $8 |
| Negative / positive28% / 57% Sample83 ratings Release2025-04-14 Per 1M tokens$2 in / $8 out [Search HN comments about GPT-4.1 ↗](https://hn.algolia.com/?query=GPT-4.1&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Meta Llama 4Open Apr 5, 2025No earlier modelNo priceNo price · 72 ratings | 53%31% | **−22** | 72 | 2025-04-05 | — | — | — |
| WeightsOpen Negative / positive53% / 31% Sample72 ratings Release2025-04-05 Per 1M tokensUnavailable [Search HN comments about Llama 4 ↗](https://hn.algolia.com/?query=Llama%204&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 2.5 Pro Mar 25, 2025+4 vs Gemini 2.0$1.25 input$10 output · 349 ratings | 20%71% | **+51** | 349 | 2025-03-25 | +4 | $1.25 | $10 |
| Negative / positive20% / 71% Sample349 ratings Release2025-03-25 Change vs Gemini 2.0+4 points Per 1M tokens$1.25 in / $10 out [Search HN comments about Gemini 2.5 Pro ↗](https://hn.algolia.com/?query=Gemini%202.5%20Pro&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemma 3Open Mar 12, 2025No earlier modelNo priceNo price · 105 ratings | 24%55% | **+31** | 105 | 2025-03-12 | — | — | — |
| WeightsOpen Negative / positive24% / 55% Sample105 ratings Release2025-03-12 Per 1M tokensUnavailable [Search HN comments about Gemma 3 ↗](https://hn.algolia.com/?query=Gemma%203&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| QwQ-32BOpen Mar 5, 2025No earlier modelNo priceNo price · 47 ratings | 21%55% | **+34** | 47 | 2025-03-05 | — | — | — |
| WeightsOpen Negative / positive21% / 55% Sample47 ratings Release2025-03-05 Per 1M tokensUnavailable [Search HN comments about QwQ-32B ↗](https://hn.algolia.com/?query=QwQ-32B&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| GPT-4.5 Feb 27, 2025No earlier model$75 input$150 output · 148 ratings | 49%37% | **−12** | 148 | 2025-02-27 | — | $75 | $150 |
| Negative / positive49% / 37% Sample148 ratings Release2025-02-27 Per 1M tokens$75 in / $150 out [Search HN comments about GPT-4.5 ↗](https://hn.algolia.com/?query=GPT-4.5&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Claude 3.7 Sonnet Feb 24, 2025No earlier model$3 input$15 output · 332 ratings | 35%55% | **+21** | 332 | 2025-02-24 | — | $3 | $15 |
| Negative / positive35% / 55% Sample332 ratings Release2025-02-24 Per 1M tokens$3 in / $15 out [Search HN comments about Claude 3.7 Sonnet ↗](https://hn.algolia.com/?query=Claude%203.7%20Sonnet&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Grok 3 Feb 18, 2025No earlier model$3 input$15 output · 88 ratings | 23%60% | **+38** | 88 | 2025-02-18 | — | $3 | $15 |
| Negative / positive23% / 60% Sample88 ratings Release2025-02-18 Per 1M tokens$3 in / $15 out [Search HN comments about Grok 3 ↗](https://hn.algolia.com/?query=Grok%203&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| Gemini 2.0 Feb 5, 2025No earlier modelNo priceNo price · 90 ratings | 18%64% | **+47** | 90 | 2025-02-05 | — | — | — |
| Negative / positive18% / 64% Sample90 ratings Release2025-02-05 Per 1M tokensUnavailable [Search HN comments about Gemini 2.0 ↗](https://hn.algolia.com/?query=Gemini%202.0&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| OpenAI o3-mini Jan 31, 2025No earlier model$1.1 input$4.4 output · 233 ratings | 32%52% | **+20** | 233 | 2025-01-31 | — | $1.1 | $4.4 |
| Negative / positive32% / 52% Sample233 ratings Release2025-01-31 Per 1M tokens$1.1 in / $4.4 out [Search HN comments about o3-mini ↗](https://hn.algolia.com/?query=o3-mini&type=comment&sort=byDate) |  |  |  |  |  |  |  |
| DeepSeek R1Open Jan 20, 2025No earlier model$0.55 input$2.19 output · 525 ratings | 23%58% | **+35** | 525 | 2025-01-20 | — | $0.55 | $2.19 |
| WeightsOpen Negative / positive23% / 58% Sample525 ratings Release2025-01-20 Per 1M tokens$0.55 in / $2.19 out [Search HN comments about DeepSeek R1 ↗](https://hn.algolia.com/?query=DeepSeek%20R1&type=comment&sort=byDate) |  |  |  |  |  |  |  |

## Model sentiment over time, by lab

21,507 comments rated models. Larger dots mean more ratings. Hollow dots mark early scores and dashed lines show lab averages.

![Model sentiment over time](../../../_media/hn-sentiment/models.png)

### Tabular data

| Model | Release | Ratings | Negative (%) | Positive (%) | Net (pp) | Change (pp) | Input ($/M) | Output ($/M) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Opus 5.6 | 2026-12-21 | 227 | 49 | 40 | -10 | -65 | $4 | $20 |
| Gemini Helium | 2026-12-18 | 49 | 12 | 80 | 67 | 24 | $1.5 | $7.5 |
| Meta Muse Glimmer 1.5 | 2026-12-18 | 75 | 12 | 71 | 59 | -9 | $0.3 | $1.2 |
| Mistral 5 | 2026-12-17 | 108 | 11 | 77 | 66 | — | $0.105–0.21 | $0.3–0.6 |
| DeepSeek V4.1 Flash 1214 | 2026-12-14 | 178 | 8 | 80 | 71 | 19 | $0.15–0.3 | $0.6–1.2 |
| GPT-6.3 Astra | 2026-12-11 | 417 | 21 | 66 | 44 | 47 | $8 | $40 |
| Amazon Ergo | 2026-12-01 | 41 | 29 | 51 | 22 | — | $1 | $3 |
| Gemini 4 Neon | 2026-11-18 | 568 | 11 | 78 | 67 | — | $3 | $15 |
| GPT-6.2 | 2026-11-17 | 218 | 42 | 39 | -3 | -37 | $2–8 | $10–40 |
| Qwen4 | 2026-11-16 | 478 | 18 | 69 | 51 | — | — | — |
| Gemini 4 Hydrogen | 2026-11-12 | 127 | 19 | 61 | 43 | 15 | $1.5 | $7.5 |
| Claude Mythos 5.2 | 2026-11-09 | 123 | 24 | 46 | 22 | — | — | — |
| Claude Fable 5.2 | 2026-11-09 | 1082 | 41 | 43 | 2 | -7 | $8 | $40 |
| Kimi K3.1 Pro | 2026-11-04 | 89 | 27 | 55 | 28 | — | $2 | $10 |
| Gemini 4 Carbon | 2026-10-28 | 202 | 31 | 55 | 24 | — | $2 | $10 |
| Claude Haiku 5.5 | 2026-10-07 | 79 | 17 | 65 | 48 | — | $0.1 | $0.5 |
| Gemini 4 Argon | 2026-09-30 | 287 | 31 | 55 | 24 | -5 | $2 | $10 |
| GPT-6.1 Sol | 2026-09-29 | 223 | 27 | 61 | 34 | 55 | $2 | $10 |
| Claude Sonnet 5.5 | 2026-09-28 | 137 | 22 | 59 | 37 | 50 | $2 | $10 |
| Claude Opus 5.5 | 2026-09-22 | 1408 | 18 | 72 | 55 | 81 | $4 | $20 |
| GPT-6 Luna | 2026-09-22 | 267 | 28 | 54 | 26 | -25 | $0.1 | $0.5 |
| GPT-6 Sol | 2026-09-22 | 92 | 51 | 30 | -21 | -56 | $2 | $10 |
| DeepSeek V4.1 Flash | 2026-09-10 | 164 | 17 | 69 | 52 | -4 | $0.051 | $0.567 |
| GPT-6 Astra | 2026-09-03 | 788 | 29 | 56 | 26 | — | $10 | $50 |
| Meta Muse Spark 1.3 | 2026-09-02 | 78 | 17 | 60 | 44 | — | $1.25 | $4.25 |
| Gemini 3.8 Flash | 2026-09-02 | 120 | 29 | 57 | 28 | 7 | $0.825 | $4.125 |
| Claude Fable 5.1 | 2026-09-01 | 841 | 37 | 46 | 9 | — | $10 | $50 |
| Claude Mythos 5.1 | 2026-09-01 | 94 | 31 | 35 | 4 | -19 | — | — |
| GLM-5.3 | 2026-08-14 | 363 | 13 | 72 | 59 | 8 | $1.4 | $4.4 |
| Gemini 3.7 Flash | 2026-08-13 | 55 | 31 | 55 | 24 | — | — | — |
| Grok 4.6 | 2026-08-12 | 98 | 19 | 68 | 49 | -4 | $2 | $6 |
| Meta Muse Glimmer | 2026-08-10 | 60 | 10 | 78 | 68 | — | $0.3 | $1.2 |
| Claude Opus 5 | 2026-07-24 | 888 | 56 | 30 | -26 | -40 | $5 | $25 |
| Qwen 3.8 | 2026-07-19 | 347 | 21 | 62 | 41 | -16 | $2 | $6 |
| Kimi K3 | 2026-07-16 | 398 | 19 | 68 | 49 | -24 | $3 | $15 |
| GPT-5.6 Luna | 2026-07-09 | 207 | 20 | 71 | 51 | — | $0.2 | $1.2 |
| GPT-5.6 Terra | 2026-07-09 | 81 | 41 | 43 | 3 | — | $2 | $12 |
| Grok 4.5 | 2026-07-08 | 108 | 15 | 68 | 53 | 31 | $2 | $6 |
| Claude Sonnet 5 | 2026-06-30 | 172 | 50 | 37 | -13 | -42 | $2 | $10 |
| GPT-5.6 Sol | 2026-06-26 | 392 | 24 | 59 | 35 | -12 | $4 | $20 |
| GLM-5.2 | 2026-06-22 | 546 | 18 | 69 | 51 | -20 | $1.4 | $4.4 |
| Claude Opus 4.8 | 2026-05-28 | 717 | 36 | 50 | 14 | 25 | $5 | $25 |
| Gemini 3.5 Flash | 2026-05-19 | 77 | 30 | 51 | 21 | -37 | $1.5 | $9 |
| Qwen3.7 | 2026-05-18 | 50 | 8 | 74 | 66 | — | — | — |
| DeepSeek V4 | 2026-04-24 | 338 | 15 | 71 | 56 | 21 | $0.79 | $1.57 |
| GPT-5.5 | 2026-04-23 | 440 | 19 | 66 | 47 | 9 | $5 | $30 |
| Kimi K2.6 | 2026-04-20 | 95 | 7 | 80 | 73 | 15 | $0.65 | $3.41 |
| Claude Opus 4.7 | 2026-04-16 | 617 | 48 | 37 | -11 | -37 | $5 | $25 |
| GLM-5.1 | 2026-04-07 | 178 | 11 | 82 | 71 | 18 | $1.4 | $4.4 |
| Claude Mythos Preview | 2026-04-07 | 583 | 25 | 48 | 23 | — | — | — |
| Qwen3.6 | 2026-04-02 | 318 | 15 | 71 | 57 | 8 | $0.325 | $1.95 |
| Gemma 4 | 2026-04-02 | 397 | 23 | 62 | 39 | 8 | — | — |
| GPT-5.4 | 2026-03-05 | 311 | 24 | 62 | 38 | -15 | $2.5 | $15 |
| Gemini 3.1 Pro | 2026-02-19 | 70 | 31 | 60 | 29 | -3 | $2 | $12 |
| Claude Sonnet 4.6 | 2026-02-17 | 116 | 28 | 58 | 29 | 6 | $3 | $15 |
| Qwen3.5 | 2026-02-16 | 271 | 17 | 66 | 49 | -3 | $0.26 | $1.56 |
| GLM-5 | 2026-02-11 | 96 | 20 | 73 | 53 | -1 | $1 | $3.2 |
| GPT-5.3 Codex | 2026-02-05 | 99 | 18 | 71 | 53 | 7 | $1.75 | $14 |
| Claude Opus 4.6 | 2026-02-05 | 692 | 30 | 56 | 26 | -29 | $5 | $25 |
| Kimi K2.5 | 2026-01-27 | 107 | 16 | 74 | 58 | -4 | $0.6 | $3 |
| GLM-4.7 | 2025-12-22 | 115 | 17 | 71 | 54 | -25 | $0.4 | $1.75 |
| Gemini 3 Flash | 2025-12-17 | 71 | 16 | 73 | 58 | — | $0.5 | $3 |
| GPT-5.2 | 2025-12-11 | 254 | 22 | 68 | 46 | 39 | $1.75 | $14 |
| Claude Opus 4.5 | 2025-11-24 | 520 | 16 | 71 | 55 | 38 | $5 | $25 |
| Gemini 3 | 2025-11-18 | 504 | 28 | 60 | 32 | -19 | $2 | $12 |
| GPT-5.1 | 2025-11-12 | 162 | 38 | 45 | 7 | 9 | $1.25 | $10 |
| Claude Sonnet 4.5 | 2025-09-29 | 219 | 33 | 56 | 23 | -12 | $3 | $15 |
| GPT-5 | 2025-08-07 | 1191 | 43 | 41 | -2 | -27 | $1.25 | $10 |
| OpenAI gpt-oss | 2025-08-05 | 181 | 30 | 55 | 25 | — | — | — |
| Claude Opus 4.1 | 2025-08-05 | 95 | 33 | 50 | 17 | -18 | $15 | $75 |
| GLM-4.5 | 2025-07-28 | 82 | 6 | 85 | 79 | — | $0.6 | $2.2 |
| Kimi K2 | 2025-07-11 | 71 | 11 | 73 | 62 | — | $0.6 | $2.5 |
| Grok 4 | 2025-07-10 | 95 | 31 | 53 | 22 | -16 | $3 | $15 |
| Claude 4 | 2025-05-22 | 336 | 26 | 61 | 35 | 14 | $3–15 | $15–75 |
| Qwen3 | 2025-04-28 | 121 | 20 | 72 | 52 | — | — | — |
| OpenAI o3 | 2025-04-16 | 209 | 32 | 57 | 25 | — | $10 | $40 |
| GPT-4.1 | 2025-04-14 | 83 | 28 | 57 | 29 | — | $2 | $8 |
| Meta Llama 4 | 2025-04-05 | 72 | 53 | 31 | -22 | — | — | — |
| Gemini 2.5 Pro | 2025-03-25 | 349 | 20 | 71 | 51 | 4 | $1.25 | $10 |
| Gemma 3 | 2025-03-12 | 105 | 24 | 55 | 31 | — | — | — |
| QwQ-32B | 2025-03-05 | 47 | 21 | 55 | 34 | — | — | — |
| GPT-4.5 | 2025-02-27 | 148 | 49 | 37 | -12 | — | $75 | $150 |
| Claude 3.7 Sonnet | 2025-02-24 | 332 | 35 | 55 | 21 | — | $3 | $15 |
| Grok 3 | 2025-02-18 | 88 | 23 | 60 | 38 | — | $3 | $15 |
| Gemini 2.0 | 2025-02-05 | 90 | 18 | 64 | 47 | — | — | — |
| OpenAI o3-mini | 2025-01-31 | 233 | 32 | 52 | 20 | — | $1.1 | $4.4 |
| DeepSeek R1 | 2025-01-20 | 525 | 23 | 58 | 35 | — | $0.55 | $2.19 |

## Model sentiment after launch

The latest models of each lab that have been out for at least a month. 20 of 32 score lower in their latest reading than at launch; arrows mark the clear changes.

Net score over the first six months after release

![Model sentiment after launch](../../../_media/hn-sentiment/launch.png)

| Lab | Model | At launch → latest | Clear change |
| --- | --- | --- | --- |
| OpenAI | GPT-6.2 | +3 → +5 | — |
| OpenAI | GPT-6.1 Sol | +30 → −15 | ▼ |
| OpenAI | GPT-6 Luna | +34 → +9 | — |
| OpenAI | GPT-6 Astra | +35 → +9 | — |
| OpenAI | GPT-5.6 Luna | +46 → +44 | — |
| OpenAI | GPT-5.6 Sol | +35 → +10 | — |
| Anthropic | Fable 5.2 | +14 → −12 | ▼ |
| Anthropic | Haiku 5.5 | +47 → +45 | — |
| Anthropic | Sonnet 5.5 | +31 → +34 | — |
| Anthropic | Opus 5.5 | +49 → −16 | ▼ |
| Anthropic | Fable 5.1 | 0 → −1 | — |
| Anthropic | Opus 5 | −1 → −7 | — |
| Google | 4 Neon | +63 → +73 | — |
| Google | 4 Hydrogen | +39 → +46 | — |
| Google | 4 Carbon | +16 → +43 | — |
| Google | 4 Argon | +34 → +18 | — |
| Google | 3.8 Flash | +22 → +24 | — |
| Google | 3.5 Flash | +8 → +10 | — |
| DeepSeek | V4.1 Flash | +60 → +53 | — |
| DeepSeek | V4 | +51 → +45 | — |
| Qwen | Qwen4 | +59 → +44 | ▼ |
| Qwen | Qwen 3.8 | +44 → +48 | — |
| Qwen | Qwen3.6 | +54 → +39 | — |
| Kimi | K3.1 Pro | +25 → +82 | ▲ |
| Kimi | K3 | +44 → +80 | ▲ |
| Kimi | K2.6 | +77 → +47 | ▼ |
| GLM | GLM-5.3 | +57 → +53 | — |
| GLM | GLM-5.2 | +50 → +28 | — |
| GLM | GLM-5.1 | +68 → +35 | ▼ |
| xAI | Grok 4.6 | +43 → +54 | — |
| xAI | Grok 4.5 | +58 → +47 | — |
| Meta | Muse Glimmer | +70 → +71 | — |

### Tabular data

| Model | Release | Net at launch | Latest net | Change | Ratings |
| --- | --- | --- | --- | --- | --- |
| GPT-6.2 | 2026-11-17 | 3 | 5 | 2 | 126 |
| GPT-6.1 Sol | 2026-09-29 | 30 | -15 | -45 | 156 |
| GPT-6 Luna | 2026-09-22 | 34 | 9 | -25 | 366 |
| GPT-6 Astra | 2026-09-03 | 35 | 9 | -26 | 777 |
| GPT-5.6 Luna | 2026-07-09 | 46 | 44 | -2 | 348 |
| GPT-5.6 Sol | 2026-06-26 | 35 | 10 | -25 | 738 |
| Fable 5.2 | 2026-11-09 | 14 | -12 | -26 | 751 |
| Haiku 5.5 | 2026-10-07 | 47 | 45 | -2 | 100 |
| Sonnet 5.5 | 2026-09-28 | 31 | 34 | 3 | 179 |
| Opus 5.5 | 2026-09-22 | 49 | -16 | -65 | 2024 |
| Fable 5.1 | 2026-09-01 | 0 | -1 | -1 | 793 |
| Opus 5 | 2026-07-24 | -1 | -7 | -6 | 1362 |
| Gemini 4 Neon | 2026-11-18 | 63 | 73 | 10 | 565 |
| Gemini 4 Hydrogen | 2026-11-12 | 39 | 46 | 7 | 127 |
| Gemini 4 Carbon | 2026-10-28 | 16 | 43 | 27 | 272 |
| Gemini 4 Argon | 2026-09-30 | 34 | 18 | -16 | 343 |
| Gemini 3.8 Flash | 2026-09-02 | 22 | 24 | 2 | 209 |
| Gemini 3.5 Flash | 2026-05-19 | 8 | 10 | 2 | 142 |
| DeepSeek V4.1 Flash | 2026-09-10 | 60 | 53 | -7 | 279 |
| DeepSeek V4 | 2026-04-24 | 51 | 45 | -6 | 1154 |
| Qwen4 | 2026-11-16 | 59 | 44 | -15 | 478 |
| Qwen 3.8 | 2026-07-19 | 44 | 48 | 4 | 1540 |
| Qwen3.6 | 2026-04-02 | 54 | 39 | -15 | 1282 |
| Kimi K3.1 Pro | 2026-11-04 | 25 | 82 | 57 | 140 |
| Kimi K3 | 2026-07-16 | 44 | 80 | 36 | 502 |
| Kimi K2.6 | 2026-04-20 | 77 | 47 | -30 | 129 |
| GLM-5.3 | 2026-08-14 | 57 | 53 | -4 | 884 |
| GLM-5.2 | 2026-06-22 | 50 | 28 | -22 | 617 |
| GLM-5.1 | 2026-04-07 | 68 | 35 | -33 | 267 |
| Grok 4.6 | 2026-08-12 | 43 | 54 | 11 | 98 |
| Grok 4.5 | 2026-07-08 | 58 | 47 | -11 | 108 |
| Muse Glimmer | 2026-08-10 | 70 | 71 | 1 | 95 |

## About the data

- I used [Kadoa](https://www.kadoa.com/) (my own startup) to extract, classify, and aggregate the HN data. Under the hood it uses [Jev](https://typesafe.ai) for the classification. Jev agreed with Claude’s labels on 86% of 125 comments for the lab scores and 81% of 210 for the model scores. They almost never disagreed on positive versus negative.
- Lab scores are about the company, e.g. how it behaves, what it charges, who runs it. Model scores are about how positively people talk about the model. People can love Claude and be angry at Anthropic, so we can’t really compare the two.
- Lab scores use a random sample of up to 1,500 comments a month per lab (400 before 2025), or 700 a week in the weekly view. Most mentions are neutral, and they count too. Months or weeks with fewer than 200 comments are averaged with earlier ones.
- New accounts barely affect the scores. Over the last 12 weeks, about 4% of the comments came from accounts under two weeks old. Counting only accounts older than a year changes a lab’s weekly score by less than 3 points. Leaving out the five biggest threads each week usually changes it by about 2 points, but by up to 10 for Google.
- “Google” and “Meta” alone don’t count as mentions, because people bring them up for all kinds of reasons. The comment has to name something like Gemini or Llama, or mention Meta together with AI.
- Model scores cover the first 45 days after release. Models with fewer than 40 ratings don’t get a score, because it could easily be off by 25 points.
- The after-launch chart shows each lab’s latest models that have been out for at least a month. It uses up to 400 comments per model for every 15 days, and longer stretches when a model gets few ratings.
- Discussion volume is mentions per 1,000 stories and comments.
- In the lab charts, a dashed line end marks the current, unfinished month.

# Discussion on Hacker News

<https://news.ycombinator.com/item?id=51026332> · 494 points and 247 comments at the time of capture.

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Wonderful job. Are you downsampling the data? I don't know how expensive scaled Jev inference is but I assume it's really reasonable. I'm curious since, for Meta, I only see the spectacularly bad reception of Llama 4 but I dont see anything for the much better received Spark + Glimmer models that succeeded it.

good point, fixed and updated! I built the initial version a while ago and didn't keep track with all the new models.

### 2

> Can it exclude "green" accounts?

It looks like new accounts barely affect the scores. Over the last 12 weeks, only about 4% of the comments came from accounts under two weeks old.

### 3

> This is inaccurate. I looked up one of the models I use, and it showed negative sentiment for the last time period. Then I clicked on the comments out of curiosity and none of them were negative comments.
>
> What model did you use to make this? Claude?

Do you mind sharing which model you looked up? Happy to look into the underlying data and share the raw input + classification outputs.

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

I'm quite surprised that OpenAI seems to have been viewed consistently worse than Anthropic. I personally have never really liked the persona Anthropic has assumed. I have preferred OpenAI principally because it seems to behave like a business and not some morally superior organization. OpenAI feels more honest.

### Reader 2

TBH I'd prefer more discussion of open models than more rounds of "Antropic/OpenAI sucks". Even if they do suck, sharing knowledge on the viable  alternatives is the best way to convince people to move. If I have Claude subscription at work, and I am going to ask for an alternative model to be made available, I will have to justify this.

### Reader 3

Is there any model refusal benchmark? You know companies like to mention benchmark this or that when releasing a model. Then we get pelicans and image to html and Mona Lisa here at HN.

Is there a benchmark measuring model's refusal to complete a task? Feels like something someone should should be measuring now.

### Reader 4

Interesting dashboard, thanks for building it.
Curious that mentions for all models but DeepSeek have dropped since 2023.

Are we talking less about AI? My personal impression was that we were talking more about it, not less.

It would also be good to filter the "Sentiment by model" table an scores by periods.

### Reader 5

Not surprised to see Anthropic's drop in favor. But I am surprised to see the sentiment around Google, all things considered, is relatively stable. Perhaps it's the HN tone that makes the dips more extreme than the highs.

### Reader 6

Wonderful job. Are you downsampling the data? I don't know how expensive scaled Jev inference is but I assume it's really reasonable. I'm curious since, for Meta, I only see the spectacularly bad reception of Llama 4 but I dont see anything for the much better received Spark + Glimmer models that succeeded it.

### Reader 7

What would be interesting is to see sentiment of individuals change over time rather than just comment volume. Someone who started out positive or negative and flipped would be a more interesting signal than someone who held steady. That would also help in un-doubling the input.

### Reader 8

Great stuff Show HN. It's interesting that the split between mostly negative sentiment on labs and mostly positive sentiment on models works well; I guess in general people aren't inclined to submit a story titled "the API was uneventfully reliable today" while a story on a price rise, a refusal regression, or an unfriendly change to a service's TOS will draw a 500 comment story in a matter of hours.

A question on the weightings: are all comments weighted the same, or are they normalized by story / author? A highly emotive, viral story (e.g. the Claude ones today) could skew a week's sentiment if they're not normalized, even if model sentiment on other days is more subdued.

### Reader 9

This is cool. Though I wonder if criticism of some LLM-providers might get upvoted to the top of comment threads more often than other providers; don't think the approach of randomly sampling comments would capture this.

### Reader 10

How do you separate Google as a whole to googles ai? Did that require an extra step to classify?

Interesting that only DeepSeek have positive sentiment, I feel like I haven't seen anything on HN recently from them

### Reader 11

> Maybe OP used Gemini to make this sentiment score and that's why Google looks so favourable compared to the others.
>
> Who knows how accurate this even is

From TFA (it's at the bottom, but IMO should be at the top)

> The comments come from the Hacker News API, and I used Jev to classify them. For each one, it decides whether the commenter is judging the lab or model at all, and if so, how favorably. I labeled about 100 comments by hand to check it, and we agreed on 92% of them.

### Reader 12

> It seems like you believe in the system much more than I do.

It's more of a realization than belief. I tried my hand at algorithmic trading since I really enjoy modeling/data science and it is crazy how hard it is to beat the market by even a fraction of a percent consistently. There are billions upon billions of resources being poured in to finding the most accurate price of a stock, and some of the smartest minds finding ways to eek out a slightly more accurate price.
