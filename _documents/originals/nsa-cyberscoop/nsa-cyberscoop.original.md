[Original](https://cyberscoop.com/nsa-post-quantum-cryptography-advisory/)

# NSA urges faster move to quantum-resistant encryption

Officials say there is no immediate threat, but researchers expect attacks to improve, and the episode has made agility, not faith in any single algorithm, the real measure of readiness.

**By** [Greg Otto](https://cyberscoop.com/author/greg-otto/)

December 2, 2026

The NSA guidance comes as Anthropic released research that calls into question the security of two encryption standards. (Getty Images)

The National Security Agency is pressing owners, operators and vendors of U.S. national security systems to move faster on post-quantum cryptography.

The advisory, released Wednesday, tells organizations to inventory public-key algorithms, modernize public key infrastructure, triage unpatchable equipment and move TLS services to TLS 1.3 with approved cryptographic profiles.

Under the Commercial National Security Algorithm (CNSA) Suite 2.0, new national security acquisitions must use quantum-resistant algorithms beginning Jan. 1. The advisory lands 30 days before that gate.

The push comes following disclosures from Anthropic released earlier this week that weakens the math behind ML-KEM and ML-DSA, the lattice-based standards central to the government’s new encryption suite. Anthropic said the method poses no practical break. Still, the company is “somewhat less confident in the math behind the two standards over the long run.”

A joint statement from NSA, CISA and the Office of the National Cyber Director said the recent advances “do not present an immediate and widespread threat” to cryptography in use, though it still asked industry to upgrade quickly.

“This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information,” the release reads.

CyberScoop has reached out to the NSA for further comment.

Richard Horne, chief executive of the UK’s National Cyber Security Centre, said the latest warning reinforces the need for organizations with sensitive data, critical systems or complex technology dependencies to speed up a post-quantum cryptography migration schedule.

“There are activities you can do now to build in protection, including adopting the NCSC’s recommendation PQC profiles for Transport Layer Security (TLS) and ensuring you understand your cloud provider’s plans for PQC,” Horne [said in a statement](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography). “For most users and systems, it remains important to improve their overall cyber resilience, while ensuring a measured approach to PQC migration is taken.”

An [executive order issued earlier this year](https://cyberscoop.com/trump-executive-order-post-quantum-encryption-deadline/) moved the mandatory federal deadline for completing the post-quantum transition from 2035 to 2030. Major private-sector organizations like Google [have set](https://cyberscoop.com/google-moves-post-quantum-encryption-timeline-to-2029/) similar internal timelines of 2029 for their own encryption switchovers, citing similar concerns.

Vendors told CyberScoop warnings like the one from the NSA prove that moving as fast as possible is good advice. “Today’s NSA alert is the latest reason for organizations to start PQC migration now,” said Chris Hickman, chief security officer at Keyfactor. “This is yet another wake-up call that organizations can no longer treat cryptography as something they deploy once and leave in place. The technologies and assumptions we’ve traditionally relied on will continue to be challenged, whether by AI, quantum or the next breakthrough.”

Officials did not say that current encryption has been broken. Instead, the advisory stressed that replaceability matters as much as strength; systems purchased today may rely on the same cryptography for years.

“The priority now is building crypto-agility: knowing where cryptography is deployed, addressing accumulated cryptographic debt and having a plan to replace it without disrupting the business,” Hickman said. “That will require organizations to dedicate the resources, investment and executive attention needed to build resilience into their cryptographic infrastructure. The challenge will be greatest for critical infrastructure and other resource-constrained organizations that may not have the funding or personnel to move as quickly as the threat landscape demands.”

After the announcement, a consortium of large tech companies released a statement in support of the government’s efforts:

“We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible,” read a statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle. “We are working to support organizations and governments in implementing this change across the internet.”

You can read the full guidance [on NSA’s website](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF).

**UPDATE, 12/3/2026, 9:45 a.m.:** *This story has been updated with comment from a consortium of tech companies.*
