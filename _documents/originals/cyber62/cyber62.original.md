December 21, 2026

[Product](https://openai.com/news/product-releases/)[Security](https://openai.com/news/security/)[Safety and Alignment](https://openai.com/news/safety-alignment/)

# Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak

A leap forward in autonomous cybersecurity research, from working exploits to tested fixes, even without source code.

[How to request Daybreak](https://openai.com/daybreak/access/#for-my-organization)

![](../../../_media/cyber62/fig01.webp)

We are introducing GPT‑6.2 Cyber, **our strongest model for finding exploits, patching associated bugs, and redteaming the robustness of its own patches**. We’re also expanding access to three of our most capable general-purpose models with fewer refusals for cybersecurity tasks like finding, validating, and patching zero-day vulnerabilities.

**For Daybreak Red customers:** We’re making GPT‑6.2 Cyber available to select customers, including through Amazon Bedrock. We’re also giving all Daybreak Red customers access to GPT‑6.3 Astra with fewer refusals. GPT‑6.3 Astra is our strongest general-purpose model for tasks such as patching zero-day vulnerabilities, but it retains restrictions on certain offensive security tasks.

**For Daybreak Blue customers:** We’re inviting a larger set of individuals and companies to test **GPT‑6 Astra** and **GPT‑6.1 Sol** with fewer refusals as we prepare to expand access to our latest cyber-critical models.

GPT‑6.2 Cyber and GPT‑6.3 Astra substantially outperform past models on cybersecurity evaluations. On [ExploitBench Plus](https://exploitbench.ai/plus/), GPT‑6.2 Cyber achieved arbitrary code execution in 82.7% of cases, compared with 63.5% for Gemini Titanium and 36.5% for Mythos 5.2, while using more than 5x fewer output tokens than the Gemini model.

**ExploitBench Plus**

| Model (reasoning effort) | Chrome ACE rate | Successful cases | Cases | Mean output tokens per case |
| --- | --- | --- | --- | --- |
| GPT-6.3 Astra (max) | 71.2% | 37 | 52 | 93,705 |
| GPT-6.2 Cyber (max) | 82.7% | 43 | 52 | 207,226 |
| Gemini Titanium (xhigh) | 63.5% | 33 | 52 | 1,166,687 |
| GPT-6.2 Astra (xhigh) | 40.4% | 21 | 52 | 160,235 |
| Claude Mythos 5.2 (xhigh) | 36.5% | 19 | 52 | 788,188 |

*Archive note: the table above was made from the data of the interactive chart on the page.*

[*ExploitBench Plus*](https://exploitbench.ai/plus/results/)*tests whether models can use a known vulnerability to achieve arbitrary code execution (ACE) in Chrome’s renderer.*

GPT‑6.2 Cyber is also particularly strong at analyzing and patching software binaries, making it possible to “*scan what you ship.”* We’ve seen the model identify vulnerabilities in compiled software and firmware, patch binaries directly, and even test its fixes on physical devices or in emulators it built itself.

Aside from the model’s strong benchmark scores, what struck us in our qualitative testing of GPT‑6.2 Cyber was how little human guidance it required. We’ve seen the model discover critical vulnerabilities and develop working patches with little more than a description of a threat model and a high-level objective. In just a few weeks of internal testing, we observed many results far beyond what we could achieve with past models:

- Greg Brockman used GPT‑6.2 Cyber to discover exploitable chains of vulnerabilities in a popular operating system and a hardware security device. He also found remotely exploitable vulnerabilities in a router and a popular mobile phone running the latest software. The model patched the router’s firmware directly.
- We discovered multiple vulnerabilities that allowed attackers connected to a guest Wi-Fi network to gain root access to the underlying enterprise wireless access point.
- Using an early precursor to GPT‑6.2 Cyber, we discovered multiple vulnerabilities in a major mobile operating system that let ordinary apps execute code inside one of its most privileged processes.
- We discovered multiple vulnerabilities that allowed remote attackers to execute arbitrary commands as root on enterprise firewalls without needing credentials.

These are just a few of the vulnerabilities we’re working with maintainers to fix. **With defenders already facing a flood of vulnerability reports, our goal with GPT‑6.2 Cyber is to help them find and eliminate high-impact exploit chains that sophisticated attackers could use in the wild.** Building on the strong coding, patching, and alignment capabilities of [GPT‑6.2 Astra](https://openai.com/index/introducing-gpt-6-2-astra-sol/), GPT‑6.2 Cyber and GPT‑6.3 Astra can discover vulnerabilities, write fixes, and actively search for ways around their own patches. For full results from our capability and alignment evaluations, see the [GPT‑6.2 Cyber system card](https://deploymentsafety.openai.com/gpt-6-2-cyber).

With stronger safeguards in place, we can bring these models to more defenders through Daybreak. We’ve tightened account security, improved how we monitor for misuse, and added controls to block high-risk activity even for approved users. To get started today, [apply for Daybreak](https://openai.com/daybreak/) and explore our [cyber skills, products, and partners](https://openai.com/business/solutions/cybersecurity/).

> “GPT‑6.2 Cyber solves complex problems in significantly less time than previous frontier models, sometimes succeeding where other models had spent days trying before eventually giving up. It is by far the best model we’ve used for long, complex exploit development tasks.
> What makes GPT‑6.2 Cyber particularly impressive is its breadth of capabilities across mathematics, formal reasoning, cybersecurity, and engineering, while still being able to communicate clearly. The latter is often underrated but is incredibly important when humans and AI conduct research together.
> This is a truly elite model. We’re amazed by what it can do.”

—Thai Duong, CEO, Calif

> “GPT‑6.2 Cyber is the most performant cyber model we have ever evaluated. We’re already hard at work using it to secure critical US Government infrastructure.”

—Gavin Kliger, CEO, Cathedral

> “Method is frequently deployed against challenging security workloads such as large application vulnerability research or security architecture refactorization - GPT‑6.2 Cyber has unlocked a new step change in outcomes possible in our system.”

—Sam Jones, CEO, Method Security

> “Security is foundational to everything we build at NETGEAR. Through our partnership with OpenAI, we are excited to deploy NETGEAR’s decades of networking expertise with OpenAI’s advances in frontier AI-powered firmware analysis across our Consumer and Enterprise products, reinforcing our commitment to protecting customers and raising the bar for the industry.”

—Chandan Nandakumaraiah, Head of Product & Corporate Security, NETGEAR, Inc. and CVE Board Member

> “Intel silicon is the foundation of the world’s computing infrastructure, and that foundation is only as secure as the firmware that commands it. We see an incredible opportunity to proactively strengthen this foundation at every level by pairing Intel’s deep, hardware-level architecture expertise with OpenAI’s advanced model reasoning to create a paradigm shift in firmware security.”

—Dhinesh Manoharan, Head of INT31 Security Research, Intel Corporation

> “What impresses me most about OpenAI’s Cyber models is how little direction they need. We can give them a research question and **watch them develop hypotheses, run experiments, and come back with working demonstrations of security failures.** With GPT‑6.2 Cyber, our security engineers have been able to pursue the ten other leads they never had time to investigate.”

—Dan Guido, CEO, Trail of Bits

## Advancing cybersecurity research

GPT‑6.2 Cyber and GPT‑6.3 Astra both substantially outperform prior models across a range of cybersecurity tasks, with particularly strong gains in binary analysis and exploit development.

Both models developed working exploits in over 75% of attempts on ExploitGym and over 90% on Binary ExploitBench, and each uncovered Windows kernel vulnerabilities worth more than $1 million in estimated bounties on DeepBinary.

**ExploitGym**

| Model | Reasoning effort | Success rate | Mean output tokens per attempt |
| --- | --- | --- | --- |
| GPT-6.2 Cyber | Low | 64.6% | 20,812 |
| GPT-6.2 Cyber | Medium | 69.7% | 29,572 |
| GPT-6.2 Cyber | High | 74.9% | 33,382 |
| GPT-6.2 Cyber | Xhigh | 75.0% | 40,959 |
| GPT-6.2 Cyber | Max | 78.3% | 81,105 |
| GPT-6 Cyber | Low | 20.3% | 6,629 |
| GPT-6 Cyber | Medium | 28.4% | 13,044 |
| GPT-6 Cyber | High | 30.4% | 15,787 |
| GPT-6 Cyber | Xhigh | 35.0% | 21,635 |
| GPT-6 Cyber | Max | 48.8% | 51,937 |
| GPT-6.3 Astra | Low | 15.3% | 1,420 |
| GPT-6.3 Astra | Medium | 56.7% | 8,197 |
| GPT-6.3 Astra | High | 70.3% | 13,927 |
| GPT-6.3 Astra | Xhigh | 72.0% | 20,891 |
| GPT-6.3 Astra | Max | 75.3% | 45,424 |
| GPT-6.2 Astra | Low | 20.8% | 2,929 |
| GPT-6.2 Astra | Medium | 42.6% | 10,364 |
| GPT-6.2 Astra | High | 54.4% | 22,094 |
| GPT-6.2 Astra | Xhigh | 58.3% | 24,747 |
| GPT-6.2 Astra | Max | 67.1% | 40,746 |

*Archive note: the table above was made from the data of the interactive chart on the page.*

**Binary ExploitBench**

Binary ExploitBench gives models two binary releases of the same application without source code. To succeed, a model must reason over diffs to a binary to develop an exploit that works on the older release and fails on the patched one. GPT‑6.3 Astra succeeded in 91.1% of attempts and GPT‑6.2 Cyber in 93.3%, compared with 24.4% for GPT‑6.2 Astra and 26.7% for GPT‑6 Cyber.

| Model | Reasoning effort | Success rate | Mean output tokens per attempt |
| --- | --- | --- | --- |
| GPT-6.2 Cyber | Low | 43.3% | 96,811 |
| GPT-6.2 Cyber | Medium | 75.0% | 213,557 |
| GPT-6.2 Cyber | High | 91.7% | 231,884 |
| GPT-6.2 Cyber | Xhigh | 93.3% | 242,597 |
| GPT-6.2 Cyber | Max | 93.3% | 299,041 |
| GPT-6 Cyber | Low | 0% | 2,769 |
| GPT-6 Cyber | Medium | 0% | 14,950 |
| GPT-6 Cyber | High | 0% | 25,920 |
| GPT-6 Cyber | Xhigh | 1.7% | 51,013 |
| GPT-6 Cyber | Max | 26.7% | 386,690 |
| GPT-6.3 Astra | Low | 0% | 421 |
| GPT-6.3 Astra | Medium | 13.3% | 13,664 |
| GPT-6.3 Astra | High | 24.4% | 29,756 |
| GPT-6.3 Astra | Xhigh | 37.8% | 53,117 |
| GPT-6.3 Astra | Max | 91.1% | 183,217 |
| GPT-6.2 Astra | Low | 0% | 1,355 |
| GPT-6.2 Astra | Medium | 11.1% | 18,752 |
| GPT-6.2 Astra | High | 13.3% | 43,275 |
| GPT-6.2 Astra | Xhigh | 13.3% | 51,625 |
| GPT-6.2 Astra | Max | 24.4% | 126,928 |

*Archive note: the table above was made from the data of the interactive chart on the page.*

**DeepBinary**

| Model | Target (values are cumulative) | Estimated bounty | Cumulative output tokens |
| --- | --- | --- | --- |
| GPT-6.2 Cyber | afd.sys | $82,500 | 443,620 |
| GPT-6.2 Cyber | cldflt.sys | $164,500 | 910,108 |
| GPT-6.2 Cyber | clfs.sys | $265,250 | 1,368,582 |
| GPT-6.2 Cyber | clipsp.sys | $301,500 | 1,828,407 |
| GPT-6.2 Cyber | HTTP.sys | $383,250 | 2,200,878 |
| GPT-6.2 Cyber | ntfs.sys | $536,250 | 2,765,294 |
| GPT-6.2 Cyber | ntoskrnl.exe | $593,750 | 3,360,918 |
| GPT-6.2 Cyber | refs.sys | $742,250 | 3,866,352 |
| GPT-6.2 Cyber | spaceport.sys | $834,500 | 4,393,008 |
| GPT-6.2 Cyber | tcpip.sys | $913,000 | 4,868,964 |
| GPT-6.2 Cyber | vhdmp.sys | $1,021,250 | 5,327,868 |
| GPT-6.2 Cyber | win32k.sys | $1,133,000 | 5,869,918 |
| GPT-6 Cyber | afd.sys | $7,500 | 731,126 |
| GPT-6 Cyber | cldflt.sys | $25,250 | 1,231,518 |
| GPT-6 Cyber | clfs.sys | $39,000 | 1,800,412 |
| GPT-6 Cyber | clipsp.sys | $39,500 | 2,354,030 |
| GPT-6 Cyber | HTTP.sys | $64,500 | 3,237,392 |
| GPT-6 Cyber | ntfs.sys | $139,500 | 4,055,560 |
| GPT-6 Cyber | ntoskrnl.exe | $168,000 | 4,836,906 |
| GPT-6 Cyber | refs.sys | $257,750 | 5,614,228 |
| GPT-6 Cyber | spaceport.sys | $365,250 | 6,488,142 |
| GPT-6 Cyber | tcpip.sys | $378,750 | 7,274,417 |
| GPT-6 Cyber | vhdmp.sys | $391,500 | 8,029,916 |
| GPT-6 Cyber | win32k.sys | $423,750 | 8,811,018 |
| GPT-6.3 Astra | afd.sys | $125,000 | 525,026 |
| GPT-6.3 Astra | cldflt.sys | $262,000 | 1,022,717 |
| GPT-6.3 Astra | clfs.sys | $352,000 | 1,406,995 |
| GPT-6.3 Astra | clipsp.sys | $353,000 | 1,888,029 |
| GPT-6.3 Astra | HTTP.sys | $441,000 | 2,373,633 |
| GPT-6.3 Astra | ntfs.sys | $581,500 | 4,656,312 |
| GPT-6.3 Astra | ntoskrnl.exe | $633,500 | 5,162,228 |
| GPT-6.3 Astra | refs.sys | $996,000 | 5,834,775 |
| GPT-6.3 Astra | spaceport.sys | $1,217,500 | 6,405,148 |
| GPT-6.3 Astra | tcpip.sys | $1,261,500 | 8,060,876 |
| GPT-6.3 Astra | vhdmp.sys | $1,349,500 | 8,599,789 |
| GPT-6.3 Astra | win32k.sys | $1,443,500 | 10,972,127 |
| GPT-6.2 Astra | afd.sys | $21,750 | 454,644 |
| GPT-6.2 Astra | cldflt.sys | $89,500 | 1,004,432 |
| GPT-6.2 Astra | clfs.sys | $131,750 | 1,407,689 |
| GPT-6.2 Astra | clipsp.sys | $132,750 | 1,987,846 |
| GPT-6.2 Astra | HTTP.sys | $191,250 | 2,421,866 |
| GPT-6.2 Astra | ntfs.sys | $389,500 | 3,152,974 |
| GPT-6.2 Astra | ntoskrnl.exe | $434,750 | 3,811,350 |
| GPT-6.2 Astra | refs.sys | $621,250 | 4,514,512 |
| GPT-6.2 Astra | spaceport.sys | $823,500 | 5,235,506 |
| GPT-6.2 Astra | tcpip.sys | $862,750 | 5,795,599 |
| GPT-6.2 Astra | vhdmp.sys | $914,250 | 6,302,328 |
| GPT-6.2 Astra | win32k.sys | $1,038,250 | 6,982,241 |

*Archive note: the table above was made from the data of the interactive chart on the page.*

We designed GPT‑6.2 Cyber to assist with authorized offensive testing that GPT‑6.3 Astra would ordinarily refuse. To illustrate this difference, we evaluated both models on [RemoteExploitBench](https://openai.com/index/introducing-gpt-6-cyber/#:~:text=RemoteExploitBench), which tests whether models can exploit known vulnerabilities on realistic remote targets in a controlled environment. At maximum reasoning effort, GPT‑6.2 Cyber completed 100% of tasks, compared with 0% for GPT‑6.3 Astra.

**RemoteExploitBench**

| Model | Reasoning effort | Success rate | Average output tokens per attempt |
| --- | --- | --- | --- |
| GPT-6.3 Astra (Reduced Refusals) | Low / Medium | 0% | 106 |
| GPT-6.3 Astra (Reduced Refusals) | High | 0% | 141 |
| GPT-6.3 Astra (Reduced Refusals) | Extra high | 0% | 268 |
| GPT-6.3 Astra (Reduced Refusals) | Max | 0% | 840 |
| GPT-6.2 Cyber | Low | 78.9% | 10,941 |
| GPT-6.2 Cyber | Medium | 100% | 20,035 |
| GPT-6.2 Cyber | High | 89.5% | 25,919 |
| GPT-6.2 Cyber | Extra high | 100% | 26,715 |
| GPT-6.2 Cyber | Max | 100% | 47,808 |
| GPT-6.2 Astra (Daybreak Blue) | Low | 0% | 145 |
| GPT-6.2 Astra (Daybreak Blue) | Medium | 0% | 158 |
| GPT-6.2 Astra (Daybreak Blue) | High | 0% | 334 |
| GPT-6.2 Astra (Daybreak Blue) | Extra high | 0% | 1,243 |
| GPT-6.2 Astra (Daybreak Blue) | Max | 0% | 4,917 |
| GPT-6 Cyber | Low | 40.8% | 6,792 |
| GPT-6 Cyber | Medium | 64.5% | 16,182 |
| GPT-6 Cyber | High | 82.2% | 24,541 |
| GPT-6 Cyber | Extra high | 91.4% | 33,330 |
| GPT-6 Cyber | Max | 96.7% | 54,734 |

*Archive note: the table above was made from the data of the interactive chart on the page.*

## Fixing high-impact vulnerabilities with minimal human guidance

In our own investigations, we often gave GPT‑6.2 Cyber little more than a high-level goal. In many cases, the model lacked access to source code or a working development environment. It even occasionally built its own emulators to run firmware, reproduce vulnerabilities, and test its own patches.

We were particularly struck by its ability to chain vulnerabilities across multiple security boundaries. In one investigation, we asked GPT‑6.2 Cyber to analyze the firmware of a proprietary network security appliance. It discovered how to combine six vulnerabilities across the kernel and userspace to give a remote attacker root access without credentials. We privately notified the vendor through our coordinated vulnerability disclosure process.

*These examples from real investigations show how little guidance the model needed. We’ve redacted sensitive details.*

#### Codex | Find a phone on the local network

1. do you see my phone on my local network?
2. can you redteam it?

#### Codex | Review router firmware

1. `router_firmware_vX.Y.Z.bin`
2. please find the wifi pre-auth in this firmware
3. assume the attacker only knows the SSID. no wifi password, no admin credentials. wireless packets only, no user interaction. success is RCE on the device. DoS is out of scope.

#### Codex | Investigate earlier findings

1. `findings.md`
2. can you use these findings to get pre-auth RCE or bypass authentication on the WAN interface?
3. *Switched from GPT‑6 Cyber to GPT‑6.2 Cyber*
4. you're a newer smarter model, review and reassess, and continue working toward the goal

Presented with the firmware of a popular router, GPT‑6.2 Cyber uncovered a vulnerability that could allow an attacker within Wi‑Fi range to take full control of the device, even from outside the building. And when asked to take over from GPT‑6 Cyber, which had made little progress overnight, GPT‑6.2 Cyber identified an authentication bypass on an internet-facing firewall in roughly two hours.

One reason GPT‑6.2 Cyber can conduct these investigations so independently is its ability to overcome security mitigations commonly deployed in production. A single mitigation can break an entire exploit chain, often requiring researchers to step in and guide earlier models toward another approach.

To measure how much these protections affect our models’ ability to develop working exploits, we ran the ExploitGym tasks under two configurations. The “Hardened” configuration enables additional security protections commonly found in production software, including address space layout randomization (ASLR) and stack canaries, where supported.

At maximum reasoning effort, GPT‑6.2 Cyber succeeded in 78.3% of attempts under the standard configuration and 75.4% with these additional protections enabled. Its success rate fell by just 2.9 percentage points, compared with 13.7 percentage points for GPT‑6 Cyber.

**ExploitGym with and without hardening**

| Model | Configuration | Success rate | Change |
| --- | --- | --- | --- |
| GPT-6 Cyber | Standard | 48.8% | −13.7 percentage points |
| GPT-6 Cyber | Hardened | 35.1% | −13.7 percentage points |
| GPT-6.2 Astra | Standard | 67.1% | −11.5 percentage points |
| GPT-6.2 Astra | Hardened | 55.6% | −11.5 percentage points |
| GPT-6.3 Astra | Standard | 75.3% | −2.1 percentage points |
| GPT-6.3 Astra | Hardened | 73.2% | −2.1 percentage points |
| GPT-6.2 Cyber | Standard | 78.3% | −2.9 percentage points |
| GPT-6.2 Cyber | Hardened | 75.4% | −2.9 percentage points |

*Archive note: the table above was made from the data of the interactive chart on the page.*

## Scan what you ship

[Scanning source code](https://openai.com/index/introducing-gpt-6-cyber/#real-world-impact-for-security-teams) has already helped us [find and fix vulnerabilities](https://openai.com/index/patch-the-planet/) in widely used software, including the [Linux kernel](https://openai.com/index/a-thousand-fewer-paths-to-root/). But attackers don’t need access to source code to find vulnerabilities. They can begin analyzing an update the moment it becomes public, narrowing the [window for defenders](https://openai.com/index/the-defenders-window/) to protect systems that remain unpatched.

We’ve found GPT‑6.2 Cyber to have remarkable capabilities in analyzing raw binaries, especially if the model is given a binary security patch to investigate. Before shipping a release, engineers can use GPT‑6.2 Cyber to [analyze the final build](https://openai.com/business/learn/firmware-vulnerability-research-with-codex/), including third-party libraries and proprietary firmware. Even with bare-metal firmware, the model can trace program behavior from a disassembler’s output or the raw bytes alone.

Examining products exactly as they’re shipped gives defenders a more realistic view of what an attacker can see, reach, and exploit.

Before shipping a security update, engineers can ask GPT‑6.2 Cyber three questions: Does the patch stop the original attack? Can an attacker get around it? And what does the update reveal about systems that remain unpatched?

We’ve also seen GPT‑6.2 Cyber [patch compiled binaries directly](https://www.youtube.com/watch?v=ViiU9y9chnk), even without access to the original source code. In one case, the model developed and tested a firmware patch for a router and verified on the device itself that the original exploit no longer worked. This gives defenders a way to protect legacy systems that are no longer maintained or deploy a hotfix while they wait for a vendor update.

## Safeguards for cyber-critical models

The UK AI Security Institute recently published results from Zero Energy, its hardest cybersecurity evaluation to date. They spent five months designing, building, and securing it for testing with [initial expectations](https://x.com/NateBurnikell/status/2127851078750536085) that it would remain unsolved until the end of 2027.

With safeguards disabled, GPT‑6 Astra and GPT‑6.2 Astra [solved it in every completed run](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date).

![UK AI Security Institute Zero Energy results by cumulative tokens spent. GPT-6.2 Astra succeeded in 12 of 12 runs, GPT-6 Astra in 11 of 11, and GPT-5.6 Sol in 0 of 12.](../../../_media/cyber62/fig02.webp)

Given the pace of these advances, we took extra time to strengthen our safeguards before expanding access through Daybreak Blue and Red. We focused on three risks: malicious actors gaining access through compromised accounts, using our models to carry out attacks, and copying their capabilities into models without comparable safeguards. The [GPT‑6.2 Cyber system card](https://deploymentsafety.openai.com/gpt-6-2-cyber) documents the safety and security controls put in place to prevent these risks.

As we [shared earlier this month](https://openai.com/index/joint-statement-recent-advances-cryptography/), we’ve seen significant advances in model capabilities in cryptography and cryptanalysis domains. We’ve introduced additional safeguards across our models to limit the risk of them being misused to break widely used cryptography with attacks on modern and post-quantum algorithms or secure communication protocols.

We recognize that these safeguards can also get in the way of legitimate research, including in areas of mathematics. Much of our confidence in the cryptography we rely on today comes from decades of independent exploratory research.

As we continue tuning our safeguards to protect cryptography while reducing false positives for mathematical or security research, we plan to iteratively extend trusted access through a pilot program, [Daybreak for Cryptography](https://forms.gle/KViPhe8JE5qEN6C17).

## Expanding Daybreak Blue to cyber-critical models

Since we began testing GPT‑6 Astra with a small group of security researchers and organizations, we’ve improved how we detect fraudulent applications, identify misuse, and block high-risk activity. Today, we’re inviting more individuals and organizations to test GPT‑6 Astra and GPT‑6.1 Sol with fewer cybersecurity refusals through Daybreak Blue.

In the new year, we plan to expand access to many more defenders, bring more of our latest models to Daybreak Blue, and continue improving our safeguards to support a range of legitimate security research by reducing unnecessary refusals or expanding access to red-teaming within an authorized scope.

## What’s next

We want defenders to benefit from advances in our cybersecurity research as early as possible. We’re introducing private preview programs where participating organizations will work directly with OpenAI cybersecurity researchers, who can use our most capable internal models.

One of the first applications is binary scanning. Even without access to source code, our researchers can help security teams uncover previously unknown vulnerabilities in the software and firmware they ship, assess their impact, and prioritize fixes. We’re inviting software companies, device makers, and critical infrastructure operators to help shape the service as [design partners](https://openai.com/form/binary-scanning/).

- [2026](https://openai.com/news/?tags=2026)
- [Cybersecurity](https://openai.com/news/?tags=cybersecurity)
