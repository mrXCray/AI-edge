[Original](https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz)

# Credential-stealing VBS malware references DEUTZ

December 4, 2026 · Security intelligence · By [Field Effect Security Intelligence Team](https://fieldeffect.com/blog/author/field-effect-security-intelligence-team)

#### At a glance:

- Field Effect has observed Visual Basic Script (VBS) malware on Windows endpoints across multiple client environments, written to the **C:\ProgramData\zz9911probe\** directory.
- The malware collects browser, Windows, cloud, developer and Wi-Fi credentials and uploads them to deutz-diagnose[.]de.
- Organizations are advised to hunt for the indicators below, block the upload destination, and rotate credentials stored on any endpoint where the malware is found.

## Background

On December 3, 2026, Field Effect detected VBS malware on Windows endpoints across multiple client environments. Multiple versions of the malware have been observed, all written to the C:\ProgramData\zz9911probe\ directory.

We are investigating how the malware is delivered to endpoints and how it is executed.

The scripts contain multiple references to "DEUTZ" and "Sontheim" (These references may be related to DEUTZ AG's diagnostic software, which uses components that public software records list as developed by Sontheim Industrie Elektronik GmbH.)

We have not determined whether software from either company is involved in delivering the malware, but are investigating the potential for a compromised software update channel.

* Field Effect MDR clients that could be affected by this threat or associated activity in their environment have received an ARO with interim mitigation guidance.

## What we are observing

Across multiple client environments, Field Effect has observed:

- Multiple versions of VBS files, always written to C:\ProgramData\zz9911probe\
- Multiple references to DEUTZ and Sontheim within the scripts
- Collection of saved browser credentials, Windows Data Protection Application Programming Interface (DPAPI) keys, Windows Credential Manager entries, Secure Shell (SSH) keys, Amazon Web Services (AWS) credentials, git credentials and stored Wi-Fi keys
- Upload of the collected data to hxxps[://]deutz-diagnose[.]de/zz9911b/c[.]php, a URL embedded in a malicious script recovered from an affected endpoint
- On affected endpoints, DeutzUpdateTool.exe, the update tool for DEUTZ SerDia diagnostic software, uploading more data than it downloads. It is unknown if this is an expected behavior for this software

deutz-diagnose[.]de is the malware's upload destination, and Field Effect has not determined who operates it. Public records show the domain appears to be using the DNS infrastructure separate from DEUTZ and Sontheim domains, and its first TLS certificate was issued on October 29, 2026.

Field Effect has not determined what data DeutzUpdateTool.exe is uploading, where it is sent, or whether the uploads are related to the malware. We assess that an update tool sending more data than it receives is unusual and is investigating the activity.

## Anatomy of the activity

The activity we've observed follows three stages:

#### 1. Staging

VBS files are written to C:\ProgramData\zz9911probe\. File names vary between endpoints, and multiple versions have been observed. The delivery and execution mechanisms are under investigation.

Multiple script versions have been observed, and the updater re-delivers the files after antivirus quarantine (MITRE ATT&CK T1195.002 - Compromise Software Supply Chain).

#### 2. Credential access

The malware collects saved browser credentials (MITRE ATT&CK T1555.003), Windows Credential Manager entries (T1555.004), DPAPI keys, SSH private keys (T1552.004), AWS credential files, git credentials and stored Wi-Fi keys.

#### 3. Exfiltration

The malware uploads the collected data to hxxps[://]deutz-diagnose[.]de/zz9911b/c[.]php (T1041). The URL is embedded in the script code.

## Why this matters

The malware targets credentials that extend well beyond the endpoint:

- Saved browser and Credential Manager passwords commonly include email, virtual private network (VPN) and business application accounts
- AWS keys give direct access to cloud resources
- SSH keys open servers that trust them
- git credentials expose source code
- Wi-Fi keys allow anyone within radio range of a site to join that network

The extent of impact depends on which credentials were stored on the endpoint, multi-factor authentication (MFA) coverage, assigned privileges and network configuration. Removing the malware leaves any credentials already uploaded valid, so credential rotation is the step that removes access.

## Mitigation

The absence of an antivirus detection does not confirm that an endpoint is unaffected. Defender may be running in passive mode alongside another antivirus product, or the malware may have run before detection signatures were available.

We recommend the following:

- Search endpoints for the C:\ProgramData\zz9911probe\ directory, and DNS and proxy logs for deutz-diagnose[.]de and requests to /zz9911b/c.php, to identify affected systems regardless of antivirus detection status
- Block deutz-diagnose[.]de at the DNS, web filtering, and firewall layers to stop further uploads
- Reimage affected endpoints and rotate all credentials stored on them, including browser-saved passwords, Credential Manager entries, session tokens, AWS keys, SSH keys, git credentials and Wi-Fi pre-shared keys, to remove access gained through the uploaded data
- Enforce MFA on accounts used from affected endpoints and review their sign-in activity to detect unauthorized use

## What's next

Field Effect MDR clients that could be affected by this threat or associated activity in their environment have received an ARO with interim mitigation guidance.

We are continuing to investigate how the malware is delivered and executed. We will update this post as more information becomes available.

If you would like assistance assessing your environment, contact our team.

## Indicators of compromise

#### File system

- C:\ProgramData\zz9911probe\
- C:\ProgramData\zz9911probe\zz9911v9.vbs
- C:\ProgramData\zz9911probe\zz9911v10.vbs
- C:\ProgramData\zz9911probe\zz9911v11.vbs
- C:\ProgramData\zz9911probe\zz9911v13.vbs
- C:\ProgramData\zz9911probe\zz9911_beacon.vbs

#### Network

- hxxps[://]deutz-diagnose[.]de/zz9911b/c[.]php
- deutz-diagnose[.]de

##### * File names vary between systems. Hunting on the C:\ProgramData\zz9911probe\ directory may identify additional variants not listed above.
