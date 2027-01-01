# Ivanti ITSM cloud incident: Entra app access via shared secrets

Christine Billie, Colin Ziegler, Expel. December 22, 2026.

**The Ivanti ITSM cloud incident is unauthorized access to Microsoft Entra apps tied to Ivanti IT Service Management (ITSM) integrations. Attackers used existing application credentials shared with Ivanti ITSM, such as client secrets, to sign in without an MFA challenge. They then queried Microsoft Graph for directory and mailbox data.**

| Key fact | Details |
| --- | --- |
| Product affected | Ivanti ITSM cloud environments and the Microsoft Entra apps tied to Ivanti integrations. |
| How attackers got in | Attackers signed in to customers’ Microsoft Entra apps using client secrets shared with Ivanti ITSM. App sign-ins like these skip interactive login and MFA. |
| First activity | December 17, 2026, in one environment and December 20, 2026, in others, according to Ivanti. |
| What Ivanti has done | Confirmed that a database of credentials customers shared with Ivanti ITSM was accessed, and suspended access to all cloud ITSM environments. |
| What Expel has seen | As of December 22, 2026, we’ve seen 11 of the 24 IP addresses Ivanti published in our customers’ environments. A sweep of customers with Microsoft Defender XDR found follow-on Graph activity in five organizations we already had incidents for. |
| Status | Ivanti and Nomios are still investigating the full extent. |

## How does the Ivanti ITSM cloud incident work?

Credentials shared with Ivanti ITSM cloud environments were reportedly used to sign in to Microsoft Entra apps tied to Ivanti integrations, according to [Nomios](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/). The successful sign-ins used existing application credentials like client secrets, with no interactive sign-in or MFA challenge.

Microsoft Graph requests for directory and mailbox information followed, including /organization, /users, /directoryRoles, /messages, and /mailFolders.

Valid application credentials can allow sign-in without an interactive login or MFA challenge. Service desk and IT support mailboxes may hold sensitive information, so Nomios advises reviewing Graph activity involving them.

## What has Ivanti confirmed?

[Ivanti](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US) confirmed that a database containing credentials shared with Ivanti ITSM was accessed. Ivanti saw activity from December 17, 2026, in one environment and from December 20, 2026, in others, and suspended access to all cloud ITSM environments.

Ivanti attributes the activity to automated [AI-driven tooling](https://expel.com/blog/agentic-offensive-frameworks-coverage-update/), including [ARTEX](https://expel.com/blog/how-expel-is-protecting-you-from-artex-and-ai-driven-attack-frameworks/). [Microsoft Threat Intelligence](https://x.com/MsftSecIntel/status/2135135786915807389) attributes the activity to Storm-3429.

## What has Expel seen?

As of December 22, 2026, we’ve seen 11 of the 24 IP addresses Ivanti published in our customers’ environments. The timing below for sign-ins and recon held across tenants, and a sweep of customers with Microsoft Defender XDR found follow-on Graph activity in five organizations we already had incidents for. All times are UTC on December 20, 2026.

| Time (UTC) | Activity | What we saw |
| --- | --- | --- |
| 01:36 to 01:41 | Service principal sign-ins | Attackers signed in as customers’ Ivanti apps in Entra using client secrets and app-only tokens, from Tencent Cloud addresses. In one investigation, other attacker addresses tried invalid secrets in the same second. |
| 01:53 to 01:55 | Tenant recon | The same two Graph requests appear in three investigations, about 17 minutes after sign-in: the organization’s details, and a user count. In one, the evidence came from the customer’s own analysis. Where response codes were logged, the requests succeeded. |
| 18:21 to 18:27 | Mailbox search and reads | In one investigation, the attacker ran 11 searches and 53 message reads, all returning HTTP 200, and another 25 requests were refused with HTTP 403. For each mailbox it searched, the attacker read up to six messages in under two seconds. |

*Archive note: the page quotes the exact requests of the attacker here. They are left out of this copy.*

Mailboxes included names like service desk and certificates, with production, staging, and test (UAT) variants, among others. The access we saw was read-only: no sending, deleting, or mailbox rules in the investigations where we had mailbox visibility. The search terms suggest the attacker was looking for credentials and secrets.

### User agent

The user agent python-requests/2.31.0 appeared in three investigations. Ivanti says it’s common and not an indicator on its own.

## What don’t we know?

Ivanti and Nomios are still investigating, so this picture may change. As of December 22, 2026, we don’t yet know:

- **How far the stolen credentials have been used:** In its December 22 update, Ivanti said all commercial ITSM customers should consider the credentials they shared with Ivanti compromised. It also said hundreds of customers have reported attempted exploitation. Attempted isn’t the same as successful, and Ivanti hasn’t said how many attempts worked.
- **What was taken:** We saw message bodies read in some tenants. It’s unknown what was taken across Ivanti’s wider customer base, or how it might be used. Ivanti says it hasn’t seen ticket data inside ITSM compromised for any customer but one.
- **What happened after sign-in in some tenants:** Where Microsoft Graph activity logs weren’t turned on, the post-sign-in activity couldn’t be seen. Exchange audit records show Microsoft front-end IPs, not the attacker’s.
- **How the attacker got to Ivanti’s credential database:** Ivanti says it doesn’t believe a zero-day was used and attributes the attack to automated AI tooling. It hasn’t said how the database was accessed.

## Are there any indicators of compromise (IoCs)?

An IP match alone doesn’t confirm compromise, according to [Nomios](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/). Ivanti also says the attacker may switch to IP addresses in other regions, so no match doesn’t mean you’re in the clear. We recommend reviewing matches alongside service principal sign-in and Microsoft Graph activity.

*Archive note: the page continues with three lists of IP addresses. They are left out of this copy, the current list is on the publisher page.*

## What should you do?

1. Rotate secrets, API keys, and service account credentials shared with Ivanti, prioritizing email and identity integrations.
2. Limit application permissions to what each integration needs. Nomios flags Mail.ReadWrite, Mail.Send, User.Read.All, and Directory.Read.All.
3. In AADServicePrincipalSignInLogs, review activity from at least December 17, 2026, for successful sign-ins from new IPs or shortly after failures, against 30+ days of history. Correlate with MicrosoftGraphActivityLogs requests.
4. Review Graph activity involving service desk and IT support mailboxes.
5. Turn on service principal sign-in logs and Microsoft Graph activity logs if they’re not already on. Without them, it’s hard to fully scope this activity, and Exchange audit logs may show Microsoft front-end IPs.
