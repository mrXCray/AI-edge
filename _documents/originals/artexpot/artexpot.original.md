# Honeypots that hack the hacking agent back

Hacker News, 2026-12-03. Posted by _____k. 158 points and 53 comments at the time of capture.

Link in the post: <https://github.com/NebuSec/ArtexPot>

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

Im my humble opinion this is a very bad idea. It can easily lead to amplification attacks, and with a little spoofing one could "brigade" such honeypots to perform DDoS attack on his/her behalf.

### Reader 2

This seems like an incredibly bad idea.

Imagine causing an international incident because your agent decided to create Stuxnet 2.0? And your target happens to be a government-owned zombie IS. In a nebulous sense of justice, sure. But in reality? I feel that the dynamics of global cybersecurity make this a legal mire.

Either way, I think this sets a bad precedent for cybersecurity hygiene. If this was a war, this is definitely a major escalation if it becomes the norm.

### Reader 3

many years ago I used to have fun with iptable's MIRROR target (it's long ago been removed because its silly and dangerous).   Basically it reversed the source and destination on a packet and sent it back, so an attempt to connect to SSH on my PC was actually a connection to SSH on your own PC.  Not a good idea but it was fun to watch script kiddies trying to hack themselves.

### Reader 4

The interesting part to me is why this works at all. The attacking agent is preparing the target's responses as instructions. That's the same weakness as an agent on the defense side getting steered by a poisoned tool description or a page it fetched. Treating everything the target returns as untrusted data, not instructions, would blunt this. I wonder how many offensive agent frameworks bother doing that.

### Reader 5

> I loved Neuromancer but there's no way it altered the seismic technological and social forces enough to put us on any different path, IMO it was almost purely predictive

I have no doubt the influence from science fiction Steven Levy ascribed to Lee Felsenstein in his book "Hackers" was sensationalized to make for a good read, but given the name of the "Tom Swift Terminal" I think there's a grain of truth to it. Similarly, many of the people who have run companies, written code, built hardware, promulgated standards, etc, that have shaped the Internet culture today grew up in a time when the cyberpunk genre was thriving. I gotta think some of that  rubbed off on reality.

As a concrete example: I believe Google Maps was directly inspired by "Earth" from "Snow Crash".
