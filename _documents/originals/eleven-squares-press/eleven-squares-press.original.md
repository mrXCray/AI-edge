# AI models formally proved Walter Trump's 1979 square packing is optimal

Startup Fortune.

*A Lean proof checker just confirmed something mathematicians have suspected for 47 years: Walter Trump's 1979 arrangement of eleven unit squares really is the tightest one possible.*

On October 6, a GitHub user going by Queuingtheorydotcom, real handle ManassehA06, published a complete Lean formalization proving that s(11) = T. Try to pack eleven 1x1 squares into a larger square of side length T, roughly 3.87708359002281, any way you like. You'll end up with Trump's own packing, just possibly flipped, rotated, or relabeled. The repository is called 11SquaresFormalized, and the announcement credits two frontier AI models, OpenAI's Astra and Anthropic's Claude, as direct contributors to the work, alongside human collaborators including ojoshe, Kleddamag, wand_125, Guzhou0806, and ctjlewis.

That credit line is the real story here. This isn't a case of a chatbot explaining a known proof back to a student. It's a formal, machine-checked argument that two competing labs' models helped construct from scratch, on a geometry problem that had sat unresolved since Martin Gardner first wrote about it.

Square packing sounds like a puzzle, and in a sense it is: how small a square can you draw around eleven smaller unit squares without them overlapping. But the n=11 case has a specific claim to fame. It's the first size where the best known arrangement breaks the obvious pattern. Trump found in 1979 that tilting a cluster of squares in the middle, at an angle of about 40.182 degrees, beats any grid-aligned layout. For decades that was just the best known answer, not a proven one. Nobody had shown there wasn't some stranger, better configuration still waiting to be found.

The distinction that matters to anyone skeptical of "AI solves math problem" headlines is Lean. Lean is a formal proof language. A proof written in it isn't just checked by a human reviewer nodding along: it's checked by a computer kernel that verifies every single logical step follows from the last. A plausible-looking argument in plain English can hide a gap. A Lean proof that compiles cannot, because the software simply refuses to accept a step that doesn't follow.

OpenAI's unreleased Astra model solved ten previously unsolved problems in math and theoretical computer science, including disproving Connes' Rigidity Conjecture, for under $2,000 in compute. Sam Altman previewed the system to US regulators in Washington this week as OpenAI weighs shipping it as GPT-6. - [openai math breakthrough 2026](https://startupfortune.com/openais-unreleased-astra-model-solved-ten-open-math-problems-for-2000/) - [erdős conjecture disproved reasoning model](https://startupfortune.com/openais-unreleased-astra-model-solved-ten-open-math-problems-for-2000/)

That's a meaningfully higher bar than most AI math claims clear. It isn't being waved through uncritically either. According to the project's own tracking, the separate jlevy/squares project, which audits and catalogs square-packing results, pulled the Lean formalization into its own registry as result T-060 and a related uniqueness claim as T-112, explicitly flagging that the statement had been checked against their existing framework before being accepted. There's also an honest asterisk worth keeping: earlier versions of the formalization effort left six explicit "sorry" markers, Lean's placeholder for a step not yet proven, before the October 6 version closed them out. That's the kind of detail a marketing post would leave out and a real research writeup keeps in.

This also isn't Astra's first turn at this kind of result. OpenAI introduced Astra on August 1 by releasing ten solved problems in mathematics and theoretical computer science, spanning group theory, coding theory, and high-dimensional sphere packing, each one shipped with its own Lean 4 certificate. Anthropic mathematician Levent Alpöge said at the time that Claude, given the same prompts with no internet access, reproduced roughly half of those ten results within 24 hours on its own. The square-packing proof extends that pattern one step further. It moves from solving problems that were already open for decades to a case where two rival labs' models worked the same specific, previously informal result into something a machine can check line by line.

None of this means AI has replaced the mathematicians who spent decades circling this problem. Trump found the packing by hand in 1979, and human collaborators wrote most of the surrounding proof architecture the models worked within. What's changed is the speed and the standard of evidence. A result that might once have taken years of peer review to settle can now be checked by a kernel in minutes, and frontier labs are racing to show their models can produce exactly that kind of airtight artifact rather than a confident-sounding paragraph. For founders and investors watching the AI-for-science trade, here's the number to track. Not whether a model can write convincing math prose, but how many Lean-verified results it can rack up, and how fast the sorry markers disappear.

**Also read:** [Hackers Used Hijacked Country Domains to Forge Real Google TLS Certificates](https://startupfortune.com/hackers-used-hijacked-country-domains-to-forge-real-google-tls-certificates/) • [Copper Hits Record Highs as AI Data Centers Collide With Tight Supply](https://startupfortune.com/copper-hits-record-highs-as-ai-data-centers-collide-with-tight-supply/) • [Open-Source AI Models Are Fueling a Surge in Child Abuse Images](https://startupfortune.com/open-source-ai-models-are-fueling-a-surge-in-child-abuse-images/)

***This article is posted in [AI News](https://startupfortune.com/category/ai/), check it out for more related stories.***

## Join the discussion

Almost there. Sign in and your reply posts straight away.

TOPICS

[AI mathematical research 2026](https://startupfortune.com/tag/ai-mathematical-research-2026/)
[Astra](https://startupfortune.com/tag/astra/)
[claude](https://startupfortune.com/tag/claude/)
[Lean proof square packing](https://startupfortune.com/tag/lean-proof-square-packing/)
[Lean proof verifies eleven unit squares optimal packing](https://startupfortune.com/tag/lean-proof-verifies-eleven-unit-squares-optimal-packing/)
[OpenAI Astra math results](https://startupfortune.com/tag/openai-astra-math-results/)
[Walter Trump](https://startupfortune.com/tag/walter-trump/)
[Walter Trump square packing arrangement proven optimal](https://startupfortune.com/tag/walter-trump-square-packing-arrangement-proven-optimal/)

[Walter Schulze](https://startupfortune.com/author/walter-schulze/)

[More posts by this author →](https://startupfortune.com/author/walter-schulze/)
