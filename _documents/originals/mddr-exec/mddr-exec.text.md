[Original](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-DDR-Exec-Summary.pdf) · [PDF](mddr-exec.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

Defense in an interconnected, AI-accelerated world 

2026 Microsoft Digital Defense Report _Executive summary_ 

##### **Executive summary** _Defense in an interconnected, AI-accelerated world_ 

# _Where we are in 2026_ 



Cyber risk is accelerating at rapid speed, driven by the connections among identities, AI systems, cloud services, software supply chains, edge infrastructure, and critical systems. Empowered by the vast capabilities of AI, attackers are pursuing all available entry points, including points of leverage where one compromise can create effects far beyond the original target, setting up cascading waves of compromise. The methods attackers are using and their targets haven t changed **’ —** it s the scale and **’** effectiveness of their attacks that have. 

#### **What’s different this year** 

- AI is significantly accelerating attacker workflows while creating a new enterprise attack surface. 

- 

- • Identity led intrusions are leading to credential theft **-** 

- that drives follow on attacks, creating a flywheel of unauthorized access. 

- 

- • Open source software, edge devices, cloud identity, and operational technology are being attacked at an unprecedented rate. 

- The constant pace of attacks means resilience is now leadership discipline, not solely a technical recovery objective. 

In the pages that follow, we walk through the biggest challenges and changes confronting defenders not only this year, but also the next, and what organizations can do to reduce the threat. 

# 63% of intrusions 

**involved data theft** 

# 5.3 hrs average time 

**before exposed cloud workloads were attacked** 

93% of voice phishing attacks **kept the victim on the line long enough to begin social engineering** 

# 46M+ business email 

**impersonation attacks were detected** 

# 89-95% of email phishing attachments 

**led to a credential theft effort** 

Source: Microsoft Threat Intelligence 

2 



<!-- Start of picture text -->
Executive summary  Defense in an interconnected, AI-accelerated world<br>Figure 1: The target landscape<br>As attackers accelerate with AI, The AI threat landscape is in constant motion; and is<br>highly likely to be commoditized within a year, and new<br>defenders must keep pace  categories of threats will emerge. While the equilibrium<br>between attackers and defenders will likely ultimately be<br>Inputs  AI systems  Agents,  Computer systems<br>What was once a threat on the horizon has re-established, we are now in a period where attackers Data, software  chatbots, apps, etc.  Cyberattacks<br>are getting to advantages first, and defenders will need<br>now arrived. AI is changing the economics to move sharply to close the gap.<br>of attack and defense, with the advantage<br>AI is now an essential, not optional, tool for defenders.<br>going to attackers in the near term. The ability to automatically and persistently hunt for Model data  People  Phishing,<br>Model weights  scams, influence<br>vulnerabilities and fix them creates a potential world of<br>Attackers now have a clearer picture than ever of what<br>“persistent defense” that was never before possible at<br>they want from AI systems and how to use AI to achieve<br>scale. At the same time, to defend against the increasing<br>their traditional goals. Attackers are:  speed and scale of attacks, defenders will need to rely on Product infra  User data  Information<br>• Attacking AI models (inputs to model building, modeldata, and production infrastructure) and systems people working alongside agentic AI defensive systems,trusting the agents with increasing levels of autonomy to Serving system  Logs, memory  Reconnaissance, dossiers<br>(AI systems themselves, their user data, and their take defensive actions on their behalf. Attacks conducted<br>output artifacts)  at machine speed will only be confrontable by defenders<br>Output artifacts<br>• Attacking computer systems, people, and information, moving with the same speed.  Physical capability<br>Code, docs,<br>including using AI to:  Threat intelligence takes on a new urgency in this context. data etc.  Skill uplift<br>• Find vulnerabilities<br>Of all the factors over which defenders have control,<br>• Generate custom malware  inter- and intra-organization signal correlation—the<br>• Shorten the cycle of lateral movement, secret degree to which a defender’s systems share threat<br>discovery, and data exfiltration intelligence with each other internally or externally—is<br>• Control and manage entire attack chains  the primary strategic variable. Each additional source<br>of visibility strengthens the value of every other<br>• Scale phishing and social engineering<br>source, improving detection, accelerating response,<br>and providing broader context for security decisions.<br>The AI target landscape  Cooperation and collaboration empower defenders and<br>For sophisticated actors, AI allows unprecedented make it harder for attackers to succeed.<br>speed, scale, and customization, reducing the attack<br>chain from days to seconds. For less-sophisticated<br>actors, AI-powered scaling makes accessible the sort of<br>attack persistence that was previously the sole domain<br>of intelligence agencies, and the ability to customize<br>attacks, especially social engineering attacks for phishing<br>and fraud, is likely to increase attack success rates.<br>These trends will only be compounded with increased<br>leveraging of AI agents in the near future.<br><!-- End of picture text -->

3 

##### **Executive summary** _Defense in an interconnected, AI-accelerated world_ 

## Adversaries are attacking identity from all angles 

Over time, attacks are conducted in the same ways against the same targets. The most damaging intrusions rarely come from something novel; they depend on a fundamental that was missing, misconfigured, or quietly bypassable. 

What has changed in 2026 is the size of the attack surface and the speed at which these attacks arrive. Several forces are intensifying this pressure: more exposed edge infrastructure, identity sprawl, fragile supply chain trust, the human factor, and AI. 

There continues to be a fundamental shift by attackers to exploit trusted systems, operational blind spots, and the scale of modern digital ecosystems. They’re relying less on custom malware and instead abusing legitimate tools, cloud services, and administrative functions. This makes detection harder because malicious activity often blends in with normal user behavior. 

Here are specific trends that we’re seeing: 

- User execution, valid accounts, social engineering, and phishing represent the majority (73.3%) of initial access attempts—adversaries are targeting humans and identities. Adversary-in-the-middle (AiTM) phishing kits, OAuth app abuse, API exploitation, and password spray attacks are now standard across both criminal and nation-state playbooks, replacing endpoint malware and exploit kits. 





#### **How attackers leverage identity in the attack chain** 

• Over half of intrusions lead to follow-on credential theft—once inside, attackers immediately harvest more credentials either for lateral movement or sale on the dark web. A significant portion lead to internal password spray campaigns. This creates a selfreinforcing cycle: one compromised identity fuels the compromise of many more. 

With identity in the crosshairs, prevention, detection, and response programs need to be equally strong across endpoint execution controls, identity protection, phishing resistance, and browser defenses. Phishing-resistant multifactor authentication (MFA), disciplined identity hygiene, tiered administration, and strong privilegedaccess enforcement remain the highest-leverage controls available. Advanced detection systems are also necessary to identify correlated behaviors across hybrid attack chains and automatically isolate devices, disable compromised accounts, revoke sessions, or quarantine cloud resources. By compressing detection-to-response timelines from hours to minutes, automated disruption significantly reduces adversary dwell time and limits attack progression. 

- Across China, Iran, North Korea, and Russia, statesponsored cyber operations continue to evolve toward more persistent, scalable, and strategically aligned access models, with a shared emphasis on longterm positioning inside high-value environments. This means embedding operations within legitimate authentication flows, using account compromise and cloud-based collection, and leveraging high-credibility social engineering. 

- Nation-state and ransomware actors keep weaponizing disclosed flaws, especially in internetfacing infrastructure, identity and management appliances, developer tooling, and third-party software. The window between vulnerability disclosure and exploitation is shrinking rapidly, often to just a few days. With AI accelerating vulnerability discovery and scanning, organizations will likely have less time to patch and protect exposed systems. 

#### **Microsoft Incident Response observed a consistent pattern** 

**1 2 3 Initial compromise Discovery of of a human identity non-human identity credentials (e.g. service principals, API keys)** 

**4** 

**Escalation of Actions on objectives privileges using such as data existing access exfiltration and/ or command and control deployment** 

4 

**Executive summary** _Defense in an interconnected, AI-accelerated world_ 

_Adversaries are attacking identity from all angles (continued)_ 

#### **Establishing a strong defense** 

Protecting human and non-human identities means strengthening identity-centric controls, reducing reliance on reusable credentials, and improving visibility. Organizations should: 

- **Prioritize identity-centric controls** by implementing phishing-resistant authentication and reducing reliance on long-lived credentials. 

- **Strengthen visibility into identity usage** by monitoring for anomalous access patterns, new permissions, and previously unseen application or API activity. 

- **Reduce the attack surface of non-human identities** by enforcing least privilege, rotating credentials regularly, and restricting access to trusted locations. 

- **Validate exposure through proactive testing.** Conduct assume-breach exercises focused on cloud services, software-as-a-service (SaaS) platforms, APIs, and workflow automation capabilities, prioritized based on where the highest-value data resides, is accessed, or can be aggregated. 



#### **AI and the security operations center (SOC)** 

**-** AI is reshaping day to day SOC operations beyond detection and disruption. Large language models (LLM) and specialized agents can summarize incidents, generate investigative narratives, write log hunting queries, and automate executive reporting. AIassisted triage can classify incidents, recommend investigative steps, and surface relevant evidence across multiple data sources without requiring analysts to manually pivot between tools. For detection engineering teams, AI accelerates the development, testing, and validation of analytics, reducing the time required to deploy new detections. Operational leaders can use AI-driven reporting and queue analysis to reduce administrative overhead and improve visibility into response performance. This allows **-** skilled defenders to focus on higher value activities such as threat hunting, hypothesis development, and adversary disruption rather than repetitive operational tasks. 

Organizations that successfully integrate infrastructure context, threat intelligence, AI-driven correlation, and automated disruption into a unified detection strategy will be better positioned to keep pace with modern adversaries. The SOCs most likely to succeed are not those with the largest analyst teams or the greatest alert volume, but those that most effectively convert **-** high-scale telemetry into rapid, high confidence disruption of malicious activity. 





## Modern problems require modern solutions 

For much of the past decade, cybersecurity strategies have been shaped by focusing on distinct risks—for example, ransomware or distributed denial-of-service (DDoS) attacks. 

While these threats remain very real, we have entered an era of polycrisis, one defined not by isolated events but by overlapping disruption, leaving little to no breathing room to recover. Geopolitical instability, economic pressure, rapid technological change, and persistent cyber activity interact in ways that increase impact and reduce response time. Digital systems are no longer stressed by a single event; they are tested by overlap, dependency, and cascading failure. 

This shift exposes a widening gap between how organizations defend and how risks emerge. Fragmented defenses, optimized for individual threats or compliance requirements, become less successful when crises unfold simultaneously. Today’s environment demands a move from fragmentation toward persistent digital resilience. Defending against threats to interconnected systems requires visibility across domains, disciplines, and geographies, as well as an understanding that digital systems are inseparable from societal resilience. This reality challenges traditional approaches to cyber defense such as defense-in-depth, where controls are added in layers, and gives greater focus to resiliency. Resilience by design assumes that failures will occur, that dependencies matter as much as adversaries, and that recovery and continuity are as critical as prevention. 

5 

**Executive summary** _Defense in an interconnected, AI-accelerated world_ 

_Modern problems require modern solutions (continued)_ 

In a polycrisis environment, digital defense must evolve from guarding individual assets to developing systems that will function under pressure so that services will continue. This requires organizations to design security for disruption, not just compliance, to align cyber resilience with broader continuity planning, and to treat identity, data, and infrastructure as inseparable. It also demands deeper collaboration—between public and private sectors, across borders, and among organizations that share infrastructure and risk—to ensure that dependencies are known and managed. 

#### **Major supply chain attacks** 

Open-source supply chain attacks are becoming more frequent and more damaging as attackers move upstream into the systems organizations use to build and release software. A single stolen credential or compromised workflow can give attackers a path to many downstream organizations at once. Since open-source software underpins critical infrastructure across governments, economies, and essential services, sustaining resilience will require a more active government role to strengthen the institutions, incentives, and guardrails that support it. This means accelerating adoption of AI-enabled secure-by-design tools across the ecosystem, including automated vulnerability detection and stronger supply chain governance, expanding software bills of material (SBOMs), and establishing coordinated vulnerability disclosure. 

#### **Threats to critical infrastructure** 

Critical infrastructure defenders face a fundamental mismatch: adversaries operate continuously, while traditional security programs remain periodic. Undetected exposure does not just risk data loss, but can cascade into physical disruption, service instability, and safety impacts. Nation-state actors are pre-positioning within infrastructure networks to enable future disruption or sabotage of critical operations, while financially motivated actors increasingly exploit unpatched systems targeting availability. 

Threat and vulnerability management (TVM) must evolve into a continuous, integrated operational discipline, not a set of tools or periodic activities. Executed correctly, TVM becomes a closed-loop defense system binding asset visibility, vulnerability identification, threat detection, and AI-accelerated insight, each capability reinforcing the others to create a compounding defensive advantage. At the same time, reporting metrics should shift from number of patches deployed to exposure reduced, detection coverage increased, and time-tomitigate compressed. The outcome is not incremental improvement, but compound resilience. Closing the loop between proactive exposure reduction and reactive threat detection shrinks the attack surface while catching what slips through. 

#### **Developing national cyber resilience** 

Across digitally transforming economies, cyber outcomes are increasingly shaped by both technical controls and how effectively governments coordinate during an incident. This response effectiveness often depends on institutional readiness—clear roles, decision-making authorities, and coordination mechanisms—rather than detection or prevention capabilities. As public sector systems become more interconnected, incidents can trigger cascading effects across ministries and sectors, exposing gaps in real-world response that are not always visible in policy frameworks. 

Microsoft’s Advancing Regional Cybersecurity (ARC) initiative engagements have identified three recurring structural challenges: unclear roles across agencies, fragmented escalation pathways, and limited mechanisms for whole-of-government crisis management. These gaps are particularly visible in scenario-based exercises, where coordination often breaks down at the intersection of technical response and policy decision making— for example, around public communication, system prioritization, or cross-sector resource allocation. These findings reinforce a broader trend: resilience is as much a governance challenge as it is a technical one. 

The findings also point to several practical readiness measures: establishing a shared incident response lifecycle and playbooks for high-impact scenarios; creating a streamlined “report once” mechanism for incident reporting; linking organizational SOCs to sector-level coordination structures; and defining clear information sharing protocols that enable speed while protecting sensitive data. Regular tabletop exercises and after-action reviews are also essential to operationalize and continuously improve these arrangements. 







6 

**Executive summary** **_Defense in an interconnected, AI-accelerated world_** 

# **_Ten security priorities for organizations_** 



<!-- Start of picture text -->
4<br><!-- End of picture text -->

**Reduce exposure and edge risk** 

**Cyber risk is now a continuous test of business resilience. The boundaries between state-sponsored activity, cybercrime, and infuence operations have continued to erode. This converges** l **into sustained and overlapping campaigns that have tested not only technology estates, but the resilience of organizations and the trust placed in them. For business leaders, this means focusing less on reacting to the last breach and more on how long critical operations can be sustained under continuous cyber stress.** 

**Continuously discover internetfacing assets and prioritize rapid patching of edge devices, enabling centralized and highfdelity logging, enforcing strong** i **authentication, and integrating network-level visibility with threat intelligence.** 

**In this environment, cybersecurity is a continuous business condition, defned by persistent adversary pressure, machine** i **speed operations, and systemic interdependence. The defning** i **question for boards today is not whether disruption will occur, but whether the organization can continue operating, contain harm, recover quickly, and maintain trust when it does.** 



<!-- Start of picture text -->
8<br><!-- End of picture text -->

**Secure software dependencies** 

**The response starts with secure foundations: Secure by Design, Secure by Default, and Secure Operations, applied through identity-centric Zero Trust. These foundations make the following priorities durable as AI expands the number of identities, applications, agents, and dependencies organizations must govern.** 

**Harden software installation, maintain a software inventory, validate provenance, monitor packages, and prepare rapid containment.** 

**The organizations that succeed will be those that engineer for endurance: building systems that can absorb disruption, adapt under pressure, and maintain trust even when compromised. For security leaders and boards, building that resilience requires these priorities:** 



<!-- Start of picture text -->
1<br><!-- End of picture text -->

**Govern cyber risk at leadership level** 

**Report identity exposure, patch latency, agent permissions, critical dependencies, dwell time, and recovery readiness.** 



<!-- Start of picture text -->
5<br><!-- End of picture text -->

**Focus on cross signal correlation** 

**Correlate endpoint, identity, cloud, application, email, and network signals to detect - intrusions earlier. Cross signal correlation also enables defenders to anticipate attack paths and targets.** 



<!-- Start of picture text -->
9<br><!-- End of picture text -->

**Participate in collective defense** 

**Share actionable threat indicators and victim-informed intelligence with trusted partners and law enforcement to support coordinated threat tracking, investigation, and disruption.** 



<!-- Start of picture text -->
2<br><!-- End of picture text -->

**Defend identity as the primary control plane** 

**Protect identity by deploying passkeys and phishing-resistant MFA, reducing privilege, - governing human and non human identities, and using rapid invalidation/rotation for tokens and session credentials.** 



<!-- Start of picture text -->
6<br><!-- End of picture text -->

**Enact a continuous threat vulnerability management model** 

**Combine asset visibility, vulnerability identifcation,** i **threat detection, and AIaccelerated insight to create a continuous threat vulnerability management program.** 



<!-- Start of picture text -->
10<br><!-- End of picture text -->

**Prepare for long horizon technological transitions** 

**Build a cryptographic inventory and advance postquantum planning alongside AI governance.** 



<!-- Start of picture text -->
3<br><!-- End of picture text -->

**Establish governance, visibility, and data controls for AI** 

**Maintain visibility into approved AI tools, services, and agentic capabilities while monitoring for unauthorized or unmanaged - use. Apply sensitivity aware access, data protection, and governance to the data those systems and agents can reach.** 



<!-- Start of picture text -->
7<br><!-- End of picture text -->

**Validate exposure via proactive testing** 

**Conduct assume-breach exercises focused on cloud services, SaaS platforms, APIs, and workfow** l **automation capabilities. Prioritize testing - based on where the highest value data resides, is accessed, or can be aggregated.** 

### **The defning** i **question** 

- **The defning** i **question for boards today is not whether disruption will occur, but whether the organization can continue operating, contain harm, recover quickly, and maintain trust when it does.** 

**7** 



2026 Microsoft Digital Defense Report 

**For more news on cybersecurity, visit:** 

<u>https://microsoft.com/corporate-responsibility/cybersecurity</u> 

**For more report insights, visit:** 

<u>https://microsoft.com/mddr</u> 

**For more news on cybersecurity policy, follow us on LinkedIn:** <u>https://aka.ms/MOILinkedin</u> 

**For insights and trends for security leaders, visit:** <u>https://www.microsoft.com/security/security-insider</u> 

**A Microsoft Threat Intelligence report** 

October 2026
