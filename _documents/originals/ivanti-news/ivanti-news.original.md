# Ivanti takes ITSM cloud offline after automated attack using AI tools

The intruders relied on automated tooling that abused the platform’s legitimate functions rather than a known flaw, and Ivanti has not set a date to restore service.

Greg Otto, CyberScoop. December 22, 2026.

Security software company Ivanti suspended all of its IT Service Management (ITSM) cloud environments after an automated attack powered by ARTEX was used to abuse the platform’s legitimate functions.

The company took the systems offline to contain the incident and has set no date for restoring service.

[In an alert](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US), the company says the first suspicious activity appeared Dec. 17 inside its Washington (WAZ) data center region. By Dec. 20, suspicious logins had surfaced in additional environments, with initial traffic traced to Hong Kong, China and Singapore.

“We are working to restore functionality as quickly as possible. We do not yet have an estimated time for restoration, and we do not want to give you a date we cannot stand behind,” the company wrote in the alert. “The teams are and have been working continuously to resolve the security incident, and we will continue to share information as it is available.”
In a Tuesday update, Ivanti said all commercial ITSM customers should consider the credentials they shared with the company compromised. The company also said hundreds of customers have reported attempted exploitation. It has not said how many of those attempts succeeded.

[Microsoft says](https://x.com/MsftSecIntel/status/2135135786915807389) it has tracked the campaign since Dec. 19 and assigned it the designation Storm-3429. The company’s threat intelligence unit says the intruders targeted application integrations that Ivanti creates in customer’s Microsoft Entra ID tenants. With credentials taken from those integrations, the actor used Microsoft Graph for reconnaissance, mailbox searches and persistent access.

[According to Nomios](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/), a UK-based security firm tracking the case, attacks signed in to customers’ Microsoft Entra apps using client secrets — long strings that function as application passwords — shared with Ivanti ITSM. Sign-ins of that kind use app-only tokens and skip both the interactive login screen and multifactor authentication. Once inside, the intruders issued Graph requests that touched organization details, user lists, directory roles, messages and mail folders.

Ivanti traced the exposure to a database holding credentials shared with the ITSM platform. It’s observed harvested credentials being used in a limited number of customer environments, and that a small group may have had data affected.

Expel, a company that monitors customer networks for intrusions, [published observations](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/) from its own customer base on Tuesday. The firm reported seeing 11 of the 24 internet addresses Ivanti published inside customer environments. In one investigation, an attacker ran 11 mailbox searches and 53 message reads, opening up to six messages per mailbox in under two seconds, while 25 other requests were refused.
The searches targeted the words “password,” “secret,” “vpn,” “sql,” “connection string,” “api key,” and “passwd,” which suggests attackers were hunting credentials. Mailboxes carried names like service desk and certificates, in production, staging and test variants, according to Expel.
Ivanti products are a [frequent target for attackers](https://cyberscoop.com/ivanti-exploited-vulnerabilities-network-edge-devices-kev-list/) of various motivations in the network edge space. CISA has flagged 36 Ivanti defects on its [known exploited vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?f%5B0%5D=vendor_project%3A817&page=0) since late 2021. At least 6 defects across Ivanti products have been exploited since late January.
Attacks driven by agentic offensive frameworks like ARTEX are leaving defenders overwhelmed, and incident response firms are turning some customers away. [The frameworks have allowed bad actors](https://cyberscoop.com/ai-powered-cyberattacks-artex-cyberstrike-ai-xalgorix-security-hygiene/) to exploit years of old, outdated or insecure IT built up by organizations in the public and private sector.

**UPDATE: Dec. 23, 2026, 10:30 a.m.:** *This story has been updated with information from Nomios and Expel.*
