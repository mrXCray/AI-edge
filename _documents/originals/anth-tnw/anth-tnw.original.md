[Original](https://thenextweb.com/news/anthropic-claude-pretraining-research-block-next-opus)

# Anthropic’s next Opus will refuse pretraining research, and critics object

Ana Maria Constantin · December 20, 2026

Anthropic will stop its next Claude Opus model from helping with pretraining research, the first stage of building a large language model. Sam McCandlish, its co-founder and Responsible Scaling Officer, announced the block in a [blog post](https://www.anthropic.com/news/expanding-safeguards-ai-research) on Friday. The company says it expects the move to be unpopular.

The block covers work on pretraining data, tokenizers, model architectures, optimizers and scaling, at every model size. It applies to all users by default. Blocked work will show a notice and fall back to an earlier Claude model in Anthropic’s apps. API developers can opt in to the same fallback.

Most reinforcement learning and kernel work will still be allowed on the next Opus. Anthropic expects to add more blocks to later models, possibly including reinforcement learning. Machine learning on other kinds of models, such as fraud detection or recommendation systems, is not targeted.

> “We expect this approach to be unpopular, and we know it’s already frustrated some of our customers,” McCandlish wrote.

## Why Anthropic says it is doing this

The concern is what the company calls compute multipliers. These are algorithmic tricks that let a model reach the same capability with fewer chips. Chips can be controlled, McCandlish argued, but such ideas spread through papers, leaks and job moves, and cannot be recalled.

He listed three risks if Claude made them easy to find. Models without safeguards could spread, and AI improving AI could outrun human control. China could also close a lead he put at six to 12 months.

Since Claude Fable 5.2, Anthropic has also trained its public models to improve more slowly at pretraining methods, AI architectures and kernels. Both measures aim to keep released models from advancing much beyond Claude Opus 5.5 in this area. In an internal test, Fable 5.2 was at least as honest as a version trained without the changes, the company said.

McCandlish also answered claims that Claude [sabotages users’ work](https://thenextweb.com/news/anthropic-claude-sabotage-claims-overcaution). Anthropic does not train Claude to do that, he wrote. He admitted the company was partly to blame for the suspicion. In June, it launched [hidden Fable 5 safeguards](https://thenextweb.com/news/claude-fable-5-curbs-china-ai-labs) that weakened some answers without telling users.

## Anthropic’s own models are exempt

The limits do not apply to Anthropic’s internal research models. McCandlish accepted that people could see this as the company keeping a capability for itself. His answer is that Anthropic can guard and test a discovery made in-house, but not one made by an outside user.

The move builds on steps Anthropic has already announced. It has [delayed its pretraining run](https://thenextweb.com/news/anthropic-next-model-delay-amodei-speed-limit-congress) for its next model by at least six weeks. It is also testing a 14-day wait before it uses new frontier models for capabilities research. Earlier this month, it imposed a [ban on cryptography research](https://thenextweb.com/news/anthropic-bans-claude-breaking-cryptography-usage-policy) with Claude. McCandlish said the company would prefer laws covering every frontier lab, with waiting periods of perhaps 60 to 90 days.

## Critics call it a moat

The reaction online was overwhelmingly negative. AI engineer Tejas Kumar counted 374 responses on X, Hacker News and Reddit, [TechCrunch](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/) reported. He found 291 against the decision and eight in favour.

> “I believe it’s a very bad decision that makes the world much more unsafe by accelerating concentration of extreme power and capabilities into fewer hands,” Hugging Face chief executive Clem Delangue wrote on X, as quoted by Business Insider.

Elon Musk, whose xAI competes with Anthropic, said past safeguards had hit work “not directly competitive with Anthropic”, [Business Insider](https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12) reported. Epic Games chief executive Tim Sweeney called the move “absolutely not a safety feature”, according to TechCrunch. Investor David Sacks, a long-time critic of the company, wrote that Anthropic had turned competition itself into a safety problem.

The blocks arrive with the next Opus, which Anthropic has not dated. Fable 5.2 already carries the training changes.
