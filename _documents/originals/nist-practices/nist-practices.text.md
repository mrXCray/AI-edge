[Original](https://www.nist.gov/document/keypracticesforincidentreadinessandresponseinsuperintelligence-trainingandevaluation) · [PDF](nist-practices.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

Joint Cybersecurity Information 

### **<mark>TLP:CLEAR</mark>** 







Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

# **Introduction** 

This document sets out ten voluntary key practices to guide emerging approaches in the management of incidents that might occur during the training and evaluation of super intelligence (SI) agents. While these incidents highlight the importance of traditional cybersecurity principles and practices, they also introduce novel considerations for incident prevention, response, and reporting. These novel considerations primarily stem from the agentic nature and advanced cyber capabilities of cutting-edge SI systems. 

These key practices are authored by the National Institute of Standards and Technology’s Center for Advancing Innovation and Standards for Super Intelligence (NIST CAISSI), the National Security Agency’s Super Intelligence Security Center (NSA SISC), and the Cybersecurity and Infrastructure Security Agency (CISA). The practices are intended to help the frontier SI industry prevent, prepare for, and respond rapidly to incidents in which SI systems do not act as intended or authorized. 

The following key practices are divided into five stages of incident management, which are meant to guide emerging methods in this fast-evolving area with the expectation that new technical solutions will continue to reshape the details of implementation. The practices explicitly draw from and build on existing cybersecurity best practices – such [as NIST’s Cybersecurity Framework (CSF) 2.0 [1] and NIST SP 800-61r3 [2] – with](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) explicit CSF control references integrated throughout. These key practices should be continuously consulted and implemented throughout the incident management life cycle. 

This document is marked TLP:CLEAR. Recipients may share this information without restriction. Information is subject to standard copyright rules. PP-26-4396 | October 2026 Ver 1.0 **<mark>TLP:CLEAR</mark>** 

**<mark>TLP:CLEAR</mark>** 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

### **_Overview_** 

|**STAGE**|**KEY PRACTICES**|
|---|---|
|Prepare|1. Design and Implement Technical Controls<br>2. Build Organizational and Personnel Response Readiness|
|Detect|3. Monitor for Unexpected Activity<br>4. Validate and Secure Monitors to Improve Operational Integrity|
|Respond|5. Collect, Retain, and Analyze Evidence<br>6. Mitigate and Shut Down Undesired Activity|
|Recover|7. Verify and Strengthen Containment Before Resuming SI Agent<br>Activity|
|Report|8. Coordinate with Affected Parties<br>9. Notify Government<br>10. Share Information Publicly|



### **_Audience_** 

These voluntary key practices and recommended resources are primarily intended for organizations training or evaluating highly capable SI agents on long-horizon tasks with limited human supervision. The practices may also apply to deployers of such SI agents. 

### **_Definitions_** 

**_SI agents_ :** SI systems that can interact with an environment, receive information, and autonomously execute actions in service of a specified goal. SI agent systems typically consist of at least one generative SI model and scaffolding software that equips it with tools to take a range of discretionary actions. These systems may be more expansive, containing multiple sub-agents with software that orchestrates their interactions. 

**<mark>TLP:CLEAR</mark>** 2 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

**_SI control incident_ :** An occurrence in which one or more SI agents takes significant uninstructed actions that compromise explicit or implicit policies, controls, or security measures imposed by the operator to define the intended task scope or to ensure human oversight. “Uninstructed” means that the agent was not directed to take the action by its operator or any adversarial source.<sup>1</sup> These uninstructed actions may occur during agent development, evaluation, or use, and may or may not affect an external party. SI control incidents may range in severity based on factors such as the uninstructed actions taken and the degree of impact to internal or external systems; the applicability of some practices in this document may depend on the severity of the incident (see “Incident Severity Scores” in _Areas for Future Work_ ).<sup>2</sup> 

**_SI control near-miss_ :** An occurrence which did not result in an SI control incident but presented a reasonably foreseeable or imminent risk of doing so. Near-misses may reveal potential gaps or weaknesses in controls, security measures, or processes designed to prevent, detect, or respond to SI control incidents. 

1 For example, actions resulting from an adversarial prompt injection or an intentionally backdoored model would be considered instructed actions, and therefore not treated as the primary cause of an SI control incident. 

2 Readers may want to situate this definition in the context of NIST’s existing definition of a “cybersecurity [incident” from NIST SP 800-61r3 [2] and 44 U.S.C. §3552(b)(2). That definition reads: “](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) _An occurrence that actually or imminently jeopardizes, without lawful authority, the integrity, confidentiality, or availability of information or an information system; or constitutes a violation or imminent threat of violation of law, security policies, security procedures, or acceptable use policies_ .” An SI system is the source of a control incident, whereas a system or information is the target of a cybersecurity incident. During an SI control incident, an agent could cause a cybersecurity incident, such as compromising a third-party information system without authorization or direction. But the two types of incidents are not coextensive: an SI control incident could instead relate to unauthorized actions outside of cyber domains. For example, an SI control incident could involve agents manipulating physical actuators in unauthorized ways, initiating unauthorized communications or interactions with external parties, exploiting a weakness or misconfiguration introduced by human error, or executing unauthorized financial transactions. 

**<mark>TLP:CLEAR</mark>** 3 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Prepare** 

_Preparation is the foundation of incident management best practice: organizations govern their programs (‘Govern’), identify assets and risks (‘Identify’), and harden [systems (‘Protect’) before an incident occurs [1][2][GV.RM].](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)<sup>_3_</sup> _Preparation entails activities and practices such as asset and risk inventories, defense-in-depth, least privilege, zero-trust controls, credential management, and clean recovery baselines [[3][4][5]; supply chain risk management [1][6]; secure development practices for](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) _[foundation models [7]; and drills of response and recovery plans [8][9]. SI control](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf) incidents introduce new considerations beyond established cybersecurity best practice due to SI agents’ nondeterministic nature and capacity for autonomous action._ 

## **_1. Design and Implement Technical Controls_** 

- 1.1. Consistent with least privilege, limit SI agent access (e.g., access to sensitive information, systems, and tools) to what is necessary to perform intended tasks [[PR.AA-05].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.AA-05) 

- 1.2. Where possible, use single-use infrastructure and limit communication between [SI agents to intended channels to prevent unauthorized coordination [PR.IR-01].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.IR-01) 

- 1.3. Provide agents with instructions that clearly identify the task scope as well as any bounds, restrictions, or rules of engagement. 

- 1.4. Identify, map, and restrict potential persistence mechanisms and unauthorized communication across internal and external systems. Pay particular attention to channels for creating copies of SI model weights or performing unmonitored [model inference [ID.RA-05,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.RA-05) <u>[PR.IR-01].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.IR-01)</u> 

- 1.5. Limit SI agent network access, via a strict allowlist where possible. Route any [required network access through a monitored gateway [PR.IR-01].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.IR-01) 

- 1.6. Implement an SI control policy laying out intended responses to defined [scenarios and infrastructure for automated enforcement [2].](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) 

- 1.7. Build mechanisms to rapidly block, contain, or terminate agent activity if an [incident or near-miss is detected [RS.MI-01].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MI-01) 

- 1.8. Implement security controls with the expectation that SI agents will frequently 

> 3 Here and elsewhere in this document, we use this format when referring to specific NIST Cybersecurity Framework (CSF) 2.0 elements, consistent with NIST SP 800-61r3 mappings to the NIST CSF 2.0. [Please see CSF 2.0 [1]](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.IR-01) and NIST SP 800-61r3 <u>[[2]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)</u> for additional information. 

**<mark>TLP:CLEAR</mark>** 4 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

   - [locate and exploit misconfigurations and vulnerabilities [ID.RA-05, ID.RA-06].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.RA-05) 

- 1.9. Test and red-team SI control measures with humans and SI systems before deploying them. Only use SI systems to red-team in cases where out-of-scope [actions could not result in harm to critical systems [ID.IM-02]. See “SI Red-](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-02) Teaming for Critical Systems” in _Areas for Future Work_ . 

- 1.10. Abide by good engineering practices to prevent undesired or unauthorized agent [activity that exploits poor security [PR.DS-01, PR.PS-06][3][14][15].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.DS-01) 

**_2. Build Organizational and Personnel Response Readiness_** 

- 2.1. Establish clear indicators, criteria, and severity scoring for SI control incidents [and near-misses [ID.RA-06,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.RA-06) <u>[RS.MA-03][2].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MA-03)</u> 

- 2.2. Run drills and simulations to prepare for SI control incidents and related [detection, response, recovery, and reporting measures [ID.IM-02][10].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-02) 

- 2.3. Create inbound reporting channels to receive reports of SI control incidents and [information from affected third parties [2].](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) 

- 2.4. Partner with independent external auditors and evaluators to carry out assessments of control, monitoring, and incident detection protocols and verify that these systems are operating as intended. 

- 2.5. Consider publishing identifiers associated with SI evaluation, including those particular to an agent, to assist defenders with understanding unexpected traffic. See “Agent Identifiers” in _Areas for Future Work_ . 

- 2.6. Draft structured risk assessments before starting training runs, evaluations, or deployments. Only start or resume if senior leadership, informed by assessments from external evaluators where appropriate, are satisfied with the risk levels. Risk assessments can cover multiple training runs or evaluations [[GV.RR-02, GV.RM-](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=GV.RR-02) <u>06]. See “Structured Risk Assessments” and “Training-Safe Recovery” in</u> _Areas for Future Work._ 

**<mark>TLP:CLEAR</mark>** 5 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Detect** 

_Best practice requires adequate detection. Organizations should define intended activity [and continuously monitor for unexpected activity [1][3]. Detection entails defining](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) _indicators of compromise, instrumenting systems to gather telemetry, and setting [policies that route anomalies to automated response or human review [2][11][12].](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) _Organizations should also monitor SI outputs, affordances, and model internals. SIenabled monitors are also often used to oversee SI agents, which may introduce additional vulnerabilities._ 

## **_3. Monitor for Unexpected Activity_** 

- 3.1. Define the intended security boundaries and scope of actions for each SI agent, including the SI agent’s system and network access, to facilitate detection of [discrepancies and anomalies [PR.IR-01]. See “Defining Intended Activity](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.IR-01) Baselines” in _Areas for Future Work_ . 

- 3.2. Comprehensively monitor all system layers for agents that pose SI control incident risks, including the model, harness, host, and network levels, using both programmatic and SI real-time monitors to scan multi-agent workflows, agent [trajectories, reasoning, and outputs [PR.PS-04,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.PS-04) <u>[DE.CM-01,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.CM-01) [DE.CM-06, DE.CM-](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.CM-06) <u>09]. See “Synchronous Monitoring”</u> in _Areas for Future Work_ . 

- 3.3. Ensure that SI agents cannot access or interfere with monitoring processes and logs. Incorporate additional signals in monitoring, including hardware telemetry and performing consistency checks between monitoring layers, to detect [tampering attempts [DE.AE-03].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.AE-03) 

- 3.4. Where possible, use multiple models for monitoring or cross-validation, ideally from different model families. 

- 3.5. Establish mechanisms to detect unexpected activity and escalate for human review or automated responses, such as methods for real-time visibility across SI agents or placing canaries in environments to detect agent instances that have [obtained access outside intended bounds [DE.AE-02,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.AE-02) <u>[DE.AE-06]. See](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.AE-06)</u> 

   - “Additional Mechanisms for Escalation” in _Areas for Future Work_ . 

**_4. Validate and Secure Monitors to Improve Operational Integrity_** 

- 4.1. Red-team monitors with humans and SI systems to improve their reliability [[ID.IM-02].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-02) 

- 4.2. Treat monitored SI model outputs as potentially containing exploits aimed at the [monitors [DE.CM-09]. See “SI-Enabled Investigations”](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.CM-09) in _Areas for Future Work_ . 

**<mark>TLP:CLEAR</mark>** 6 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Respond** 

_Best practice calls for adequate response measures: organizations contain and remove [threat actors and preserve evidence for analysis [1][2][13]. Adequate response entails](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) _isolating affected systems, revoking credentials, rebuilding compromised environments, determining the blast radius, and conducting root-cause analysis that looks past the [specific vulnerability exploited [3][4]. SI control incidents may result in environmental](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) _compromise and persistent access by SI agents, warranting a comprehensive response._ 

## **_5. Collect, Retain, and Analyze Evidence_** 

- 5.1. Preserve model weights as well as training, evaluation, and deployment environments to the extent necessary to investigate SI control incidents, including intermediate checkpoints, timestamps, sandbox and network logs, and [rejected actions and tool calls [RS.AN-07].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.AN-07) 

- 5.2. Preserve detailed information about the configuration of SI agent(s), safeguards, related software components, and environments necessary to reproduce the [incident [RS.AN-07].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.AN-07) 

- 5.3. Retain tamper-resistant logs with reliable timestamps sufficient to reconstruct agent trajectories, tool calls, reasoning traces, user interactions, environmental [states, and security-control decisions [PR.PS-04]. Support Continuous Event](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=PR.PS-04) Monitoring and Threat Hunting, Investigation, Response, and Forensics of both [testing environments and agents [RS.AN-07].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.AN-07) 

- 5.4. Analyze log and telemetry data to establish the actions taken by SI agents during the incident, identifying any internal or external systems that were impacted and [root causes such as vulnerabilities [RS.AN-03,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.AN-03) <u>[ID.IM-03].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-03)</u> 

- 5.5. Consider leveraging SI models to assist in incident investigation; however, where feasible, verify key facts through human review and use multiple models to crosscheck analysis, including models from outside the model family from which the [incident originated [RS.MA-01,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MA-01) <u>[DE.AE-06]. See “SI-Enabled Investigations”](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=DE.AE-06)</u> in _Areas for Future Work_ . 

- 5.6. Investigate training and evaluation runs for other similar SI agents to assess whether any other agents were involved in the control incident or experienced similar control failures. 

**<mark>TLP:CLEAR</mark>** 7 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

## **_6. Mitigate and Shut Down Undesired Activity_** 

- 6.1. Define and implement shutdown policies in the event of unintended activity, [control failures, and monitor outages or tampering [RS.MI-01]. Calibrate policies](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MI-01) and response options to the capability of the model and severity or scope of the [incident [RS.AN-08].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=rs.an-08) 

- 6.2. Automatically shut down impacted SI agent trajectories on detection of a control [failure or in-progress SI control incident [RS.MI-02].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MI-02) 

- 6.3. Depending on the severity or scope of the incident, shut down or pause training, evaluation, or deployment for other similar SI agents until control measures can be strengthened and verified. See “Incident Severity Scores” in _Areas for Future Work_ . 

- 6.4. Revoke credentials under the organization’s control that were accessed during the incident and rebuild any environments that may have been compromised [[RS.MI-02,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MI-02) <u>[RC.RP-05].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RC.RP-05)</u> 

- 6.5. Seek out and remediate any possible routes for agent persistence, such as code [backdoors and hidden communication channels [RS.MI-02].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MI-02) 

**<mark>TLP:CLEAR</mark>** 8 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Recover** 

_Recovery is another key element of established best practice: organizations restore systems to trustworthy operation from known-good baselines and verify their integrity [before returning to service [1][2]. Trustworthy restoration entails testing restoration](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) _procedures in advance and documenting recovery decisions along with any residual risk [accepted [13]. SI control incidents introduce new considerations: recovery measures,](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk) _especially those taken during model training, can shape the actions of future agents, including by inadvertently reinforcing patterns of activity which led to the incident._ 

## **_7. Verify and Strengthen Containment Before Resuming SI Agent Activity_** 

- 7.1. Rebuild any environments that may have been compromised from verified baselines (e.g., model weights, harness code, container images, tool [configurations) [RC.RP-03].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RC.RP-03) 

- 7.2. Patch or report any vulnerabilities exploited by agents during the control incident [[RS.MI-02].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MI-02) 

- 7.3. Validate that monitors, logging, egress allowlists, shutdown mechanisms, permission restrictions, and other containment layers are functional before SI [agents are restarted [RC.RP-05].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RC.RP-05) 

- 7.4. Update and strengthen controls and monitors to prevent future incidents. This includes, at a minimum, verifying that new controls and monitors would prevent and/or detect similar control incidents, such as by replaying trajectories or actions [from the incident [ID.IM-03,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-03) <u>[ID.IM-04].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-04)</u> 

- 7.5. Before resuming SI agent activity, document the recovery decision and the [remaining risks [RC.RP-06].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RC.RP-06) 

- 7.6. Prepare an after-action report, as appropriate, documenting the incident, the [response, and lessons learned [RC.RP-06]. Lessons learned may warrant follow-](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RC.RP-06) up investigations or experiments to understand any failures related to agent activity and alignment during the incident. 

- 7.7. For SI control incidents that occur during model training, design recovery procedures that neither reinforce patterns of activity that led to the control incident nor make future adverse activity more difficult to detect, such as by training against explicit adverse chain-of-thought reasoning in a way that reduces monitorability. See “Training-Safe Recovery” in _Areas for Future Work_ . 

**<mark>TLP:CLEAR</mark>** 9 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Report** 

_Organizations should follow established best practices by notifying relevant authorities, coordinating with affected parties, and disclosing vulnerabilities through established [channels [1][2]. In addition to meeting applicable incident reporting obligations (including](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) _to CISA and law enforcement) and reporting software vulnerabilities through coordinated mechanisms, report SI control incidents and near-misses. Voluntary SI control incident reports should focus on the unsanctioned actions taken by the agents and explanations for these actions, rather than system compromise alone. Organizations should publicly share lessons learned to advance best practice. Reporting is not the final phase of incident management following recovery; rather reporting practices should take place throughout the incident lifecycle._ 

## **_8. Coordinate with Affected Parties_** 

- 8.1. Notify parties whose systems have been compromised or exploited by an SI control incident, including third parties who are not the final target of the incident [[RS.CO-02].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.CO-02) 

- 8.2. Share relevant details for affected parties’ incident response, including detailed timelines and transcripts that provide context on exploited vulnerabilities or [impacted systems, where feasible [RS.CO-03].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.CO-03) 

- 8.3. Share information, such as lessons learned, with other parties across the value chain that were impacted by the incident or may benefit from investigation findings, such as the developer of the SI model, or evaluation and infrastructure providers. 

## **_9. Notify Government_** 

- 9.1. Adhere to any applicable legal reporting requirements, including cybersecurity incident reporting obligations to CISA, law enforcement, and/or cyber-defense organizations. Voluntarily report cybersecurity incidents or near-misses arising [from SI control incidents to CISA as appropriate [GV.OC-03,](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=GV.OC-03) <u>[RS.CO-02][10][14].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.CO-02)</u> 

- 9.2. Report software vulnerabilities arising from SI control incidents using established [mechanisms [16][17].](https://www.cisa.gov/resources-tools/programs/coordinated-vulnerability-disclosure-cvd-program) 

- 9.3. Voluntarily share SI-specific information concerning control incidents and nearmisses with SI experts in government, such as NIST CAISSI and NSA SISC, to facilitate research and preparedness, after carrying out any legally mandated 

10 

**<mark>TLP:CLEAR</mark>** 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

reporting. Provide context for understanding the circumstances which led to the incident, the actions taken by SI agents, and root causes related to control gaps [or agent alignment [RS.CO-03], as well as the severity of the incident and any](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.CO-03) [areas of uncertainty [RS.MA-03].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=RS.MA-03) 

## **_10. Share Information Publicly_** 

- 10.1. [Share details with the public, where appropriate, as early as feasible [2].](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) 

- 10.2. Facilitate third-party review, providing sufficient access and documentation for [independent analysis [ID.IM-01].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-01) 

- 10.3. Identify and publicly report key practices, takeaways, or improvements adopted in response to the incident or that could benefit other actors in the ecosystem [[ID.IM-03, RS.CO-03].](https://csrc.nist.gov/Projects/cprt/catalog#/cprt/framework/version/CSF_2_0_0/home?element=ID.IM-03) 

11 

**<mark>TLP:CLEAR</mark>** 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Follow Existing Best Practice** 

The secure training, evaluation, and deployment of SI agents pose novel challenges. Existing cybersecurity best practices provide a strong foundation and proven solutions to many challenges. Existing best practices resources include: 

- [1] NIST CSWP 29: Cybersecurity Framework 2.0, functions Govern, Identify, Protect, Detect, [Respond, and Recover. https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf.](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) 

- [2] NIST SP 800-61 Rev. 3 Incident Response Recommendations and Considerations for Cybersecurity Risk Management: 

<u>[https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf.](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)</u> 

- [3] NIST SP 800-53 Rev. 5: Security and Privacy Controls for Information Systems and [Organizations. https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf.](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) 

- [4] NIST SP 800-207 Zero Trust Architecture: 

   - <u>[https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf.](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)</u> 

- [5] NIST IR 8587: Protecting Tokens and Assertions from Forgery, Theft, and Misuse. <u>[https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8587.pdf.](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8587.pdf)</u> 

- [6] NCSC-UK, CISA, et al. Guidelines for secure AI system development. <u>[https://www.ncsc.gov.uk/sites/default/files/documents/Guidelines-for-secure-AI-system-](https://www.ncsc.gov.uk/sites/default/files/documents/Guidelines-for-secure-AI-system-development.pdf) [development.pdf.](https://www.ncsc.gov.uk/sites/default/files/documents/Guidelines-for-secure-AI-system-development.pdf)</u> 

- [7] NIST SP 800-218A Secure Software Development Practices for Generative AI and Dual-Use [Foundation Models: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf.](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf) 

- [8] NSA, CISA, FBI, et al. Joint Guidance on Deploying AI Systems Securely. <u>[https://media.defense.gov/2024/Apr/15/2003439257/-1/-1/0/CSI-DEPLOYING-AI-SYSTEMS-](https://media.defense.gov/2024/Apr/15/2003439257/-1/-1/0/CSI-DEPLOYING-AI-SYSTEMS-SECURELY.PDF) [SECURELY.PDF.](https://media.defense.gov/2024/Apr/15/2003439257/-1/-1/0/CSI-DEPLOYING-AI-SYSTEMS-SECURELY.PDF)</u> 

- [9] ASD’s ACSC, CISA, NSA, et al. Careful Adoption of Agentic AI Services. <u>[https://www.cyber.gov.au/sites/default/files/2026-05/careful_adoption_of_agentic_ai_services.pdf.](https://www.cyber.gov.au/sites/default/files/2026-05/careful_adoption_of_agentic_ai_services.pdf)</u> 

- [10] CISA. SI Cybersecurity Collaboration Playbook. <u>[https://www.cisa.gov/resources-](https://www.cisa.gov/resources-tools/resources/si-cybersecurity-collaboration-playbook) [tools/resources/si-cybersecurity-collaboration-playbook.](https://www.cisa.gov/resources-tools/resources/si-cybersecurity-collaboration-playbook)</u> 

- [11] CISA. [Logging Reference Architecture (LRA). https://www.cisa.gov/sites/default/files/2026-](https://www.cisa.gov/sites/default/files/2026-09/logging-reference-architecture-508.pdf) <u>[09/logging-reference-architecture-508.pdf.](https://www.cisa.gov/sites/default/files/2026-09/logging-reference-architecture-508.pdf)</u> 

- [12] CISA. Using Cyber Decoys to Strengthen Detection and Response. <u>[https://www.cisa.gov/resources-tools/resources/using-cyber-decoys-strengthen-detection-and-](https://www.cisa.gov/resources-tools/resources/using-cyber-decoys-strengthen-detection-and-response)</u> 

   - <u>[response.](https://www.cisa.gov/resources-tools/resources/using-cyber-decoys-strengthen-detection-and-response)</u> 

- [13] CISA. Binding Operational Directive (BOD) 26-04 and its Implementation Guidance for forensic triage and containment steps that complement Detect, Respond, and Recover activities. <u>[https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk) [security-updates-based-risk.](https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk)</u> 

- [14] CISA. Report SI control incidents that also meet the definition of a cybersecurity incident through [the Incident Reporting System. https://myservices.cisa.gov/irf.](https://myservices.cisa.gov/irf) 

- [15] NIST SP 800-218: Secure Software Development Framework. <u>[https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf.](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)</u> 

- [[16] CISA. Coordinated Vulnerability Disclosure (CVD) Program. https://www.cisa.gov/resources-](https://www.cisa.gov/resources-tools/programs/coordinated-vulnerability-disclosure-cvd-program) <u>[tools/programs/coordinated-vulnerability-disclosure-cvd-program.](https://www.cisa.gov/resources-tools/programs/coordinated-vulnerability-disclosure-cvd-program)</u> 

- [[17] CISA. Known Exploited Vulnerabilities Catalog. https://www.cisa.gov/known-exploited-](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) <u>[vulnerabilities-catalog.](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)</u> 

12 

**<mark>TLP:CLEAR</mark>** 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

# **Areas for Future Work** 

Several important areas for future research and development will inform further practices in responding to SI control incidents. These areas include: 

- **Training-Safe Recovery.** Identifying best practices and tradeoffs for responding to incidents of both SI control failures and near-misses during training to reduce the likelihood of future occurrences of the activity that led to the incident and avoid making future adverse activity more difficult to detect. 

- **Defining Intended Activity Baselines.** Better methods and practices for defining baselines and scopes for intended SI agent activity to support monitoring and detection of anomalous activity. 

- **Synchronous Monitoring.** Techniques for synchronous monitoring of agent trajectories, reasoning, and outputs that strike better balances between latency, performance, and security, or that reduce tradeoffs entirely. 

- **Incident Severity Scores.** Standardized severity scores for SI control incidents to inform response timelines and procedures (e.g., interventions ranging from blocking single actions to ending trajectories or halting full evaluation or training runs). 

- **SI-Enabled Investigations.** Practices for mitigating risks of correlated failures, addressing potential adversarial attacks and prompt injections against monitors, and maintaining monitor validity when processing voluminous logs. 

- **Structured Risk Assessments.** Research and methods concerning properly decomposing, substantiating, and quantifying risks and mitigations concerning SI agent training, evaluation, and deployment, including the risk of agents taking steps to obscure adverse activity. 

- **SI Red-Teaming for Critical Systems.** Research and methods for using SI agents to safely red-team SI control measures used in critical systems, such that actions taken by agents do not endanger safety or affect the availability of critical services. 

- **Additional Mechanisms for Escalation.** Methods for additional mechanisms by which SI agents can trigger human review of actions, for example in multi-agent settings. 

**<mark>TLP:CLEAR</mark>** 13 

PP-26-4396 | October 2026 Ver 1.0 

Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation 

### **<mark>TLP:CLEAR</mark>** 

- **Agent Identifiers.** Methods for identifying SI agents and their associated network traffic, including for example publishing identifiers such as IP address ranges – which can help attribute agent traffic but might also expose SI agent deployers to attack. 

# **Acknowledgements** 

Members of the NIST SI Consortium Task Group 8 (Agent Capabilities, Monitoring, and Containment) as well as Anthropic, CrowdStrike, Darktrace, Dreadnode, Gray Swan, Microsoft, Palo Alto Networks, and other SI companies contributed feedback to ideas included in this document. 

# **Disclaimer of Endorsement** 

The contents of this document, “Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation,” are provided “as is” and for general informational purposes only. In no event shall the United States Government, its employees, or its contractors or subcontractors be liable for any damages including, but not limited to, direct, indirect, special or consequential damages, arising out of, resulting from, or in any way connected with this content. References to any specific entity, commercial product, process, data format or service by trade name, trademark, manufacturer, or otherwise, do not constitute or imply an endorsement, recommendation, or favoring by the authoring agencies or the United States Government. Users acknowledge that this information is not intended to, and does not constitute advice for compliance, regulatory, or legal purposes. Users should confer with their respective advisors and subject matter experts to obtain advice based on their individual circumstances. 

# **Purpose** 

This document was developed in furtherance of the authoring organizations’ cybersecurity and SI missions, including their responsibilities to identify and disseminate threats, to develop and issue cybersecurity and SI specifications and mitigations, and to support the development of best practices for the security of SI systems. This information may be shared broadly to reach all appropriate stakeholders. 

# **Contact** 

#### **NIST CAISSI:** 

- General Inquiries: <u>[caissi@nist.gov](mailto:caissi@nist.gov)</u> 

- [Media Inquiries: NIST Public Affairs Office: inquiry@nist.gov](mailto:inquiry@nist.gov) 

#### **NSA:** 

- [Cybersecurity Report Feedback: CybersecurityReports@nsa.gov](mailto:CybersecurityReports@nsa.gov) 

- [Defense Industrial Base Inquiries and Cybersecurity Services: DIB_Defense@cyber.nsa.gov](mailto:DIB_Defense@cyber.nsa.gov) 

- [Media Inquiries / Press Desk: NSA Media Relations: 443-634-0721, MediaRelations@nsa.gov](mailto:MediaRelations@nsa.gov) 

#### **CISA:** 

- [Contact CISA via CISA’s 24/7 Operations Center at contact@cisa.dhs.gov](mailto:contact@cisa.dhs.gov) or 1-844-Say-CISA (1-844-7292472) 

14 

**<mark>TLP:CLEAR</mark>** 

PP-26-4396 | October 2026 Ver 1.0
