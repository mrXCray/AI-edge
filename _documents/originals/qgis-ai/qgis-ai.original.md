# QGIS developers: a moratorium on AI contributions

Letters from the public qgis-developer mailing list. *Archive note: four letters are kept in full, quoted text of earlier letters is left out.*

## [QGIS-Developer] Two proposals -- moratorium on LLM use, and requiring a "proof of life" for contributors

Nyall Dawson, Tue Sep 15 20:44:22 PDT 2026. <https://lists.osgeo.org/pipermail/qgis-developer/2026-September/068547.html>

Hi list,

It's quite clear that there's considerable hurt and disappointment
within the QGIS developer community right now, and for very
understandable reasons.

I've been giving this a lot of thought over the last few days, and
would like to propose two actions we could take that I think would
make a positive difference to our community.

\#1. Place an immediate, total moratorium on all forms of LLM based
contributions.

We've tried gentle policies regarding this up till now, but clearly
that's not helping. So I would like to propose a complete and total
moratorium on any form of contribution assisted in any way (beyond as
a replacement for a simple web search*).

I think we should introduce a firm policy ASAP as a step toward
repairing our community, and only after this could we start
discussions about what form of LLM contribution may be acceptable.

I.e. RIGHT NOW we default to a safe "NO AI" policy, and potentially
later loosen this, rather than having a loose policy right now that
maybe we'll correct in future.

\#2. Require a "proof of life" from all new contributors

The above policy only really applies to existing contributors who we
know and trust. Any policy we introduce will just be totally ignored
or lied about by bots or karma farming AI sloppers. I've been
wondering how to handle this. I've been thinking some form of "proof
that you are a human and who you actually are" could be required, as
some kind of document submitted to PSC for private/secure storage. But
realistically, that's impossible in 2026, as any form of ID document
could be forged in a few seconds, and it's clearly not possible for
QGIS.org to police.

So I'd propose that new contributors must FIRST make a financial
donation to the QGIS project, before any contributions from that
person are accepted in any form. This could be a small amount, just
enough to deter the karma farmers who don't actually care about the
project and what they're contributing. And any amount would be
sufficient to block the bots.

(Another solution could be to require a face-to-face, in person
meeting with a contributor before they can submit changes)

What do you all think? I believe we need to act immediately on #1. (I
realise #2 may be more tricky and/or controversial)

Nyall

* because the web is broken in 2026. "simple" web searches don't work anymore.

## [QGIS-Developer] Two proposals -- moratorium on LLM use, and requiring a "proof of life" for contributors

Tim Sutton, Wed Sep 23 02:49:32 PDT 2026. <https://lists.osgeo.org/pipermail/qgis-developer/2026-September/068576.html>

Hi Nyall and friends

Thank you to everyone who has been participating in this thread. I wanted
to share the PSC member perspective here. I think our job is to get out of
your (developers, contributors) way and try to make sure nothing gets in
your way. If that includes banning AI / LLM use in
https://github.com/qgis/qgis we are fine with that. I think we have had
ample time to debate the issue in various email threads and on the internet
at large and we can bring this into a project policy. Could we just take
Stefanos' comment (
https://github.com/qgis/QGIS/pull/67509#issuecomment-5772186522) as a good
summary of how we should deal with this and put it through the processes we
have set up to create policies. Personally,  I would prefer we remove any
derisive language or easter eggs like mentioned above in the
CONTRIBUTING.md and just keep it clean and tidy. Our proposed way forward
would be:

1. Define a clear policy that establishes the scope of what is allowed: "No
LLM assisted code contributions are allowed in the
https://github.com/qgis/qgis repository. We know this is difficult to
enforce, but if we subsequently discover that you have used and LLM for
your contribution, you risk code reversion and contributor rights
sanctioning."
2. Post this in our CONTRIBUTING.md and wire it into incoming PRs if you
can figure out how to do that.  Perhaps it is time to establish a CLA
workflow that requires signing before any PRs are accepted. I suggest we
use a modified version of the OSGEO CLA to add any clauses you think are
appropriate in nice clear, neutral language. See e.g.
https://gist.github.com/timlinux/cc20c0b8860648da977a261d46b170d4
3. Ideally this should go through the QEP process if you can survive the
vibe coding hordes for another two weeks. I would be happy to help write
the proposal if you like.

In the QEP and CLA / Policy I would not put any rationale as to why we have
the policy as that takes us down a rabbit hole of people arguing about
nuances when IMHO all we should care about is the "what". Similar to how we
don't explain why my arcane variable naming rules from 2003 persist, just
that they should be followed :-P

If you don't mind would you roll back the template change long enough for
use to lay down the policy through a QEP and then have at it in terms of
putting whatever tooling you need to reject LLM originated requests?

I am happy to jump in to help with QEP writing etc. if needed, just let me
know. Personally speaking, I know you and Even have expended a lot of
mental energy on LLM related discussions and I would really love to see us
provide an environment where it is simply a non-issue,we have clear
policies and you can get on with the stuff you (hopefully) love - building
the greatest GIS on planet earth!

Regards

Tim

(No LLM was used to compose this email)

## [QGIS-Developer] QEP428: No ai contributions permitted

Nyall Dawson, Thu Sep 24 00:55:38 PDT 2026. <https://lists.osgeo.org/pipermail/qgis-developer/2026-September/068582.html>

Hi list,

I've just submitted "QEP428: No ai contributions permitted",
formalising the previously discussed moratorium on AI/LLM/Agent based
contributions.

Keep the discussion on the github page:

https://github.com/qgis/QGIS-Enhancement-Proposals/pull/387

Nyall

## [QGIS-Developer] Call for vote on QEP 430: Extend AI Policy to all texts in all the QGIS organization repositories

Alessandro Pasotti, Wed Oct 28 09:39:42 PDT 2026. <https://lists.osgeo.org/pipermail/qgis-developer/2026-October/068668.html>

Hi all,

The QEP 430 has now passed the two-week threshold, and is now in a
state ready for voting.

Thank you everyone for your comments and your suggestions on the QEP.

Please cast your votes in the pull request :
https://github.com/qgis/QGIS-Enhancement-Proposals/pull/389

Thanks in advance for taking the time to vote

Kind regards.

-- 
Alessandro Pasotti
QCooperative:  www.qcooperative.net
ItOpen:   www.itopen.it
