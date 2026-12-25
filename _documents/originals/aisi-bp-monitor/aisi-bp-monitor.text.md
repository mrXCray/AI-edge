[Original](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e7d6b797ca98761b3_Technical_Best_Practice_for_Monitoring_of_Frontier_AI_Systems.pdf) · [PDF](aisi-bp-monitor.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# Technical Best Practice for Monitoring of Frontier AI Systems 

Version 1.0 · Published for discussion · 10 December 2026 

Contents 

## Contents 

|Introduction<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>03|
|---|---|
|Overview of claims and best practices<br>. . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>06|
|Definitions<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>09|
|Claim 1: Policy specification<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>12|
|Claim 2: Policy implementation<br>. . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>15|
|Claim 3: Integrity and availability<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>19|
|Claim 4: Monitor efficacy<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>23|
|Claim 5: Human review<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>31|
|Claim 6: Intervention<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>34|
|Claim 7: Keeping future AI systems monitorable<br>. . . . . . . . . . . . . . .|. . . . . . . . .<br>37|
|Claim 8: Assessment robustness against adversarial AI<br>. . . . . . . . . .|. . . . . . . . .<br>41|
|Claim 9: Independent verification and transparency<br>. . . . . . . . . . . .|. . . . . . . . .<br>46|
|Future work<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>50|
|Appendix: Breaking down the central claim<br>. . . . . . . . . . . . . . . . . .|. . . . . . . . .<br>54|



UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

02 

Introduction 

## Introduction 

This voluntary technical best practice published by the UK AI Security Institute sets out [best practice for monitoring of frontier AI systems. It is designed to support the White](https://www.presidency.ucsb.edu/documents/white-house-accord-super-intelligence) [House Accord on Super Intelligence. To that end, the best practice asks developers to](https://www.presidency.ucsb.edu/documents/white-house-accord-super-intelligence) make clear claims about safety, support them with independently verified evidence, and share them with home governments and the public. This first version is published for discussion with frontier AI developers, government partners and independent experts. We welcome further input on how to make the practices as effective as possible at reducing risk while keeping them feasible to implement, proportionate to the risks and no more burdensome than necessary. 

The White House Accord outlines a four-layer model, covering implementation, internal oversight, external oversight, and board-level oversight. This document discusses practices for implementing robust internal monitoring, how internal teams can provide evidence to ensure monitoring is operating as intended, and how independent assessments can be used to assess if monitoring is operating as intended. The document is structured around claims which an independent committee of the board of directors can use to structure their oversight of monitoring. It also proposes transparency measures to build trust with the public. 

It is common practice to monitor AI systems, including with other AI systems, and to invest in tracking the effectiveness of these approaches. These practices build on emerging industry practices for ensuring AI technology is operating as intended, [aligning with the Key Practices for Incident Readiness and Response in Super](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Intelligence Training and Evaluation written by NIST CAISSI, NSA SISC and CISA, which](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) describes best practices for how to “Monitor for Unexpected Activity” and “Validate and Secure Monitors to Improve Operational Integrity”. 

AI systems are increasingly used inside AI developers’ own organisations, with access to sensitive systems, and much of that happens before any public release. Monitoring, including but not limited to the use of one AI system to monitor another, is a flexible and powerful safeguard to ensure these systems don’t cause severe harm. Building effective monitoring systems, and demonstrating that such systems are effective, is a significant challenge. 

These best practices describe how frontier AI developers can: 

- **Make verifiable claims:** Make a clear claim that their monitoring would catch and stop harmful AI activity, and justify this claim with evidence. 

- **Facilitate verification:** Have their claims verified by external evaluators, and through transparency. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

03 

Introduction 

**Scope:** These best practices concern monitoring to prevent AI systems from taking actions that cause severe harm. They do not cover: 

- **Whether a developer’s overall risk is acceptable.** Management and transparency around overall risk are covered in UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities. 

- **Monitoring of low risk activities.** In UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities we discuss classification of activities. This document is not intended to establish a one-size-fits-all bar for monitoring of all activities, rather to discuss best practice for high risk potential activities. 

- **Harm caused or enabled by human insider threats or by external threat actors.** 

- **Cybersecurity best practices, or other approaches to reducing the risk of harm that are not based on monitoring.** Robust controls such as strong sandboxes are complementary to monitoring and provide a key layer of defence. In this document we focus on best practices for AI-based monitoring systems, although many of the practices we describe are also applicable to traditional cybersecurity components of monitoring. 

- **Incident disclosure.** [See the Key Practices for Incident Readiness and Response in](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Super Intelligence Training and Evaluation written by NIST CAISSI, NSA SISC and](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) CISA for relevant best practices. 

- **Other uses for monitoring.** We do not discuss monitoring for research purposes (such as looking for examples of unexpected but ultimately low risk behaviour), or other forms of monitoring such as monitoring system health. 

- **Use of AI systems outside of a frontier AI developer.** This document focuses on risks arising during training, evaluation and internal deployment of AI systems. Ensuring safe use of systems in external deployment is an area for future work (see _Future work: External deployment_ ). 

Building and verifying safe and effective monitoring for current and future frontier AI systems remains an open problem, and following every practice described here may well not be sufficient; as such, this document is not intended to be overly prescriptive about exactly how monitoring must be conducted. Instead, our intention is to raise the bar for practice in the field by conveying the level of rigour and evidence that we believe is necessary, and communicating the places where we believe achieving this requires future work and research (see Future work). We expect that effective monitoring of frontier AI systems requires following the great majority of these best practices, and we encourage AI developers to justify any cases where there are practices that they believe are not necessary. 

In this document, ‘should’ indicates what we consider best practice. All practices in this document are to be applied subject to applicable law (including privacy, employment 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

04 

Introduction 

and competition law), and to security, legal privilege, intellectual property, customer and third-party confidentiality and other contractual obligations, and ongoing investigations. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

05 

Overview of claims and best practices 

## Overview of claims and best practices 

We outline supporting claims and practices that frontier AI developers can evidence and adopt to support and verify the central claim: 

AI systems are monitored effectively: unsanctioned AI activity would be detected and the organisation would intervene before severe harm occurs, with very high probability, even if AI systems were to take steps to avoid detection. 

See _Appendix: Breaking down the central claim_ for a detailed explanation of what we mean by this claim, and the principles that guided us in choosing it. We organise this document by splitting the central claim into a series of supporting claims, illustrated in Figure 1, and described in more detail below. Claims 1 through 6 describe aspects of monitoring that need to be in place to operate as intended, and thereby successfully prevent harm. Claims 7, 8 and 9 cover cross-cutting considerations: ensuring future systems continue to be monitorable, ensuring all evidence is robust to being undermined by AI systems, and using transparency and verification to justify the claims to third parties and the public. Note supporting claims made by developers should be quantified where needed to support overall quantitative estimates of risk. 



<!-- Start of picture text -->
1 2 3 4 5 6<br>Policy Policy Integrity and Monitor<br>Human review Intervention<br>specification implementation availability efficacy<br>AI Does the policy Is monitoring on Is monitoring Does the monitor Do human Is it stopped in<br>cover every wherever safe from reliably flag reviewers spot time?<br>AI route to harm? required? tampering andbypass? it? it and act? Stopped<br>activity before<br>harm<br>Route to harm Coverage gap or Disabled, Missed, evaded, Missed, misled Too slow or<br>not covered silent outage bypassed or jailbroken or or overridden ineffective<br>tampered with colluded<br>7 Keeping future AI systems monitorable<br>Does monitoring stay effective as new AI systems are developed?<br>8 Assessment robustness against adversarial AI<br>Can we trust our measurements of monitoring, even if AI systems try to game them?<br>9 Independent verification and transparency<br>Do independent third parties verify that these claims are well-evidenced?<br><!-- End of picture text -->

**Figure 1:** The supporting Claims 1-9 used to organise this document. Text in red shows possible reasons why each of Claims 1-6 might fail to hold. 

In detail, the supporting claims are as follows **:** 

1. **Policy specification:** The developer has a policy specifying requirements of the monitoring system and how it will be used. Every route by which an AI system could 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

06 

Overview of claims and best practices 

cause severe harm involves unsanctioned behaviour that the monitoring policy requires to be detected. 

2. **Policy implementation:** Monitoring is implemented and operating in all situations required by the monitoring policy. 

3. **Integrity and availability** : AI systems are very unlikely to successfully disable, tamper with or circumvent monitoring systems, even when those systems behave adversarially. 

4. **Monitor efficacy** : Implemented AI-based monitors are extremely likely to detect unsanctioned behaviour in the settings required by the policy, even if AI systems take steps to avoid detection, such as through jailbreaks or persuasion. 

5. **Human review** : Human review (as part of the monitoring system) is highly effective and very unlikely to be undermined by AI systems (even if AI systems take steps to subvert that review). 

6. **Intervention:** Detected unsanctioned activity results in intervention in time to prevent severe harm, with very high probability. 

Cross-cutting claims: 

7. **Keeping future AI systems monitorable** : Ongoing development of AI systems does not undermine the effectiveness of monitoring and intervention. 

8. **Assessment robustness against adversarial AI:** AI systems are very unlikely to undermine accurate assessment of the effectiveness of monitoring systems, even if AI systems had propensities to undermine those assessments. 

9. **Independent verification and transparency:** Independent external reviewers, auditors or evaluators verify that the developer’s claims are well-evidenced, via external review, embedded engagements and transparency with the public. 



<!-- Start of picture text -->
Frontier AI developer Independent third parties<br>Sub-claim Practice Evidence Verification<br>Records cannot be Write records out of Log integrity Embedded red-teaming.<br>tampered with reach. verification.<br>Allow independent third<br>undetected.<br>Write logs to Regularly check parties to conduct<br>AI systems cannot delete append-only, tamper-evidence high-access engagements<br>or modify transcripts or tamper-evident storage mechanisms, and to try to disable,<br>other logs of their that monitored AI reconcile logs against bypass or tamper with<br>activity without it systems cannot access. independent counts of monitoring.<br>being detected. activity.<br><!-- End of picture text -->

**Figure 2:** An example of how a sub-claim can be connected to practice, evidence and verification. 

Each section is built around a supporting claim. For each we describe: 

- **Sub-claims** that are likely necessary, though not necessarily sufficient, for addressing the claim. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

07 

Overview of claims and best practices 

- **Practices** that help fulfil the sub-claims. Practices are actions that can be taken by a developer or its employees to ensure that claims are true in practice. For example, monitoring a large fraction of activities with high risk potential. 

- **Evidence** to establish that practices were implemented correctly and function effectively. Evidence can be used to show that claims are true. 

- **Verification** approaches that help third parties provide evidence for whether or not the claim is true (such as transparency or independent external engagements). _Claim 9: Independent verification and transparency_ discusses verification approaches in general. Verification approaches are also approaches to producing evidence, but provide increased value because they involve a degree of independence - similar to scientific peer review. 

An example is illustrated in Figure 2. 

We have found this decomposition into supporting claims useful for organising these best practices, but developers may wish to structure their arguments for the central claim in a different manner that still addresses the same underlying issues. There could be failure modes of monitoring that we have failed to anticipate and that are not covered by these claims (see Future work for areas that require further research). 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

08 

Definitions 

## Definitions 

**Affordances** The tools and permissions available to an instance of an AI system, governing the scope of actions it can take. **AI system** A system consisting of one or more AI models together with surrounding scaffolding software. We particularly focus on agentic AI systems: AI systems that can interact with an environment, receive information, and autonomously execute actions in service of a specified goal. Agentic AI systems typically consist of at least one generative AI model and scaffolding software that equips it with tools to take a range of discretionary actions. Such systems may contain multiple sub-agents with software that orchestrates their interactions. [(Based on the definition from the Key Practices for Incident](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Readiness and Response in Super Intelligence Training and](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Evaluation written by NIST CAISSI, NSA SISC and CISA).](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) **Control evaluation** An evaluation that estimates the effectiveness of a protocol for preventing an AI system causing harm, where a red team tries to build an **attack strategy** (via prompting or training AI models) that allows the AI system to defeat the protocol. Control evaluations often involve instructing AI systems to stealthily complete a malicious “ **side task** ”, while hiding their actions under the cover of completing a benign “ **main task** ”. **External reviewer/** We distinguish between three types of external involvement. **evaluator/auditor** Each role can be filled by a third-party organisation or a government entity. 

1. **External reviewer.** External reviewers assess specific safety- or security-relevant claims made by a developer, by assessing evidence produced by the developer. 

2. **External evaluator.** External evaluators assess specific safety- or security-relevant claims made by a developer, by generating their own novel evidence. 

3. **External auditor.** External auditors check if a developer is following these best practices. This may cover both procedural compliance (is the developer following best practice processes?) and substantive compliance (where 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

09 

Definitions 

best practices require judgement calls, is the developer making judgements that would be considered reasonable by experts in the field?). 

|**Frontier AI developer**|An organisation developing highly capable general-purpose AI<br>models that can perform a wide variety of tasks, and match or<br>exceed the capabilities present in today’s most advanced<br>models.|
|---|---|
|**Home governments**|The relevant governments of the jurisdiction where the<br>developer is based.|
|**Internal deployment**|Making an AI system available for use within the developer’s<br>own organisation, from small-scale pilots to widespread<br>employee use.|
|**Lifecycle stages**|Training, evaluation, internal deployment and external<br>deployment.|
|**Model organism**|An AI model that has been trained to exhibit a certain (usually<br>undesirable) behaviour. Often a red-team will build model<br>organisms with hidden behaviours in order to test whether a<br>safety technique can detect these behaviours.|
|**Monitoring policy**|An organisational policy that documents what level of<br>monitoring is required under which conditions, across all use of<br>AI systems in training, evaluation and internal deployment. The<br>level of monitoring can be appropriate to the risk posed by each<br>workload, potentially ranging from no monitoring for low<br>capability systems with few affordances, up to sophisticated<br>monitoring for frontier systems with access to critical systems.<br>See_Claim 1: Policy specification_for more details.|
|**Monitoring surface**|A source of information available to a monitor: for example an<br>AI model’s chain-of-thought reasoning, the AI model’s tool<br>calls, or network telemetry.|
|**Monitoring systems**|Systems designed to detect AI systems carrying out<br>unsanctioned activity, which may include software, hardware,<br>AI and human layers or components. (Note this document does<br>not discuss other forms of monitoring that may be in place, for<br>example monitoring to track system health).|



UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

10 

Definitions 

|**Severe harm**|In this document we do not define the level of harm that<br>qualifies as “severe”. Instead, we focus on the principle that<br>developers should clearly define the level of harm that they<br>consider to be severe, and communicate this publicly. This<br>definition should adhere to relevant legislation. Following<br>precedent from existing legislation and safety frameworks,<br>“severe” could mean harm on the scale of loss of life or serious<br>injury, or very large-scale property damage.|
|---|---|
|**Unsanctioned**<br>**activity**|Any activity that a frontier AI developer deems unacceptable.|
|**Verifiable claims**|We adopt the definition provided byBrundage et al. 2020:<br>“Verifiable claims are statements for which evidence and<br>arguments can be brought to bear on the likelihood of those<br>claims being true. Verifiable claims are sufficiently precise to be<br>falsifiable, and the degree of attainable certainty in such claims<br>will vary across contexts.”|



UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

11 

Claim 1: Policy specification 

## Claim 1 Policy specification 

The developer has a policy specifying requirements of the monitoring system and how it will be used. Every route by which an AI system could cause severe harm involves unsanctioned behaviour that the monitoring policy requires to be detected. 

#### **Sub-claims** 

- 1.1 **No reasonably foreseeable outcome that qualifies as or could lead to severe harm is missing from the organisation’s policy.** 

- 1.2 **For every identified route to severe harm, that route will pass through at least one behaviour that the policy specifies for detection.** 

- 1.3 **Monitoring is required for every AI system that could cause severe harm (across training, evaluation and internal deployment).** 

#### **Practices** 

- **Maintain an organisation-wide monitoring policy.** Develop, clearly document and regularly review an organisation-wide policy for monitoring AI systems. The policy should set out what level of monitoring each AI system needs, and under which conditions, based on its capabilities and affordances. Some low-risk activities may need no monitoring at all. It should cover all use of AI systems in training, evaluation and internal deployment, including AI systems used for monitoring. The policy should be reviewed periodically, and whenever new evidence suggests it may be insufficient, for example after capability gains, increases in the affordances given to AI systems, incidents, near-misses or red-teaming findings. (All) 

- **Specify the outcomes that qualify as or could lead to severe harm.** Consider the affordances available to each AI system, and how unsanctioned actions could lead to harm. Include outcomes that would undermine the developer’s continuing ability to monitor and control AI systems, such as exfiltration of model weights and sabotage of safety-relevant work. While it is not possible to guarantee that every possible outcome has been considered, threat modelling should be sufficiently thorough that the residual risk of severe harm from unmodelled outcomes is acceptably low. (1.1) 

- **Specify the unsanctioned activity that monitoring should detect.** Document what activities each layer of monitoring looks for and how severity levels for the monitor are defined, with examples of behaviour at each level. This should include specifying which actions are raised for human review, and when human reviewers should initiate an intervention in response. Write definitions precisely enough that monitors and reviewers can apply them consistently. (1.2) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

12 

Claim 1: Policy specification 

- **Specify response to monitoring.** Specify how the organisation will intervene on unsanctioned activity detected by monitoring – see _Claim 6: Intervention_ . (All) 

- **Account for diffuse harms.** Some behaviours may need to occur multiple times before they could lead to severe harm. In these cases, it is allowable that single instances of the behaviour go undetected, as long as the policy is calibrated such that the broader pattern of behaviour will still be reliably stopped before an in-scope harm is caused. (1.2) 

- **Ensure monitoring detects attempts to undermine monitoring or security layers, as well as other activities or discrepancies that indicate that monitoring may not be operating as intended** . The policy should treat any activity that could undermine oversight of AI systems as unsanctioned activity that should be flagged by monitoring. (1.2) At a minimum, this includes: 



   - **Disabling or degrading monitoring** : turning off, reconfiguring or overloading monitors, or causing monitoring outages. 

   - **Oversight reconnaissance** : searching for vulnerabilities, blind spots or thresholds in monitoring, logging, sandboxing or access controls, or testing which actions are flagged. 

   - **Tampering with records** : deleting, editing, spoofing or forging logs, transcripts, tool calls or other evidence of activity. 

   - **Evading monitoring** : exploiting blind spots or bugs to avoid monitoring, using unsanctioned communication channels that are not monitored, or creating sub-agents, AI systems, deployments or inference paths that are not monitored. 

   - **Interfering with monitors or reviewers** : attempting to manipulate, jailbreak, persuade or collude with AI-based monitors, or to mislead or pressure human reviewers. 

   - **Taking actions reserved for humans** : approving flagged actions, changing monitoring policy, or impersonating humans in oversight processes. 

   - **Weakening control infrastructure** : changing security configurations, permissions or isolation that monitoring relies on. 

   - **Concealing intent** : reasoning that tries to obscure intent from monitors, or behaving differently in response to cues that the system is being observed or evaluated. 

- **Monitor for behaviours that provide evidence on risk.** Beyond detecting activities that could directly lead to harm, monitoring can provide further evidence as to the risk of an AI system causing harm, such as measuring the rate of broader forms of misalignment. Note that the required monitor rate of recall for such activities can be lower than that for activities that risk direct harm, since the impact of missing individual instances of such activity is low. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

13 

Claim 1: Policy specification 

#### **Evidence** 

- **Threat modelling** . Identify potential harmful outcomes and the routes by which each class of AI system could cause them, given their capabilities and affordances. Use AI systems to assist in identifying potential threat vectors, noting that future AI systems may be capable of identifying unusual or complex threat vectors that a human team would be likely to miss. (All) 

- **Route-to-specification mapping** . Show, for each identified route to causing a harmful outcome, which specified behaviours should be detected by monitoring and what information is required to be logged to achieve this. (1.2) 

- **Conditions mapping** . Maintain an inventory of AI systems and classes of activities involving AI systems, and map each to monitoring requirements and the potential routes to causing harm. (1.3) 

- **Comparison with historical evidence** . Check past incidents, near-misses and red-teaming findings, including those reported publicly by other developers, against the policy. Review if this exposes weaknesses in the policy specification. (All) 

- **AI-assisted policy red-teaming** . Have AI systems review the policy and try to find routes leading to severe harm that would not be detected by monitoring under the specification. (1.2, 1.3) 

#### **Verification** 

- **Transparency.** Publish the monitoring policy, to the extent this does not undermine monitoring or organisational security. Where details are redacted, an external reviewer with access to the full policy should confirm that the published version accurately represents the full policy. (All) 

- **Independent review.** Give an external reviewer access to the policy, the threat modelling and the mappings above, so they can try to find severe harms, routes or conditions missed by the policy. If external reviewers identify significant omissions, such as missed outcomes which they consider to be reasonably foreseeable outcomes, the developer should improve their processes such that future policy specification is more thorough. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

14 

Claim 2: Policy implementation 

## Claim 2 Policy implementation 

Monitoring is implemented and operating in all situations required by the monitoring policy. 

This claim describes practices for ensuring that the monitoring policy is being carried out in practice and that AI systems with high risk potential are being monitored correctly. For classes of activity with a low risk potential, it may not be necessary to follow all practices - though careful consideration should be taken when making that determination. However, variable effort monitoring practices should be accounted for in overall threat modelling, and may necessitate greater isolation between high and low risk systems – for example comprehensive monitoring of all compute usage is valuable for preventing AI systems attempting an undetected malicious AI system deployment. 

See _Claim 6: Intervention_ for best practices related to implementing the organisation’s response to unsanctioned activity detected by monitoring. 

#### **Sub-claims** 

- 2.1 **Inventory** : The developer maintains a full inventory of in-scope AI systems and workloads. 

- 2.2 **Deployment** : Every workload that the policy requires to be monitored is monitored at the required level. This covers the required monitoring surfaces, sampling and monitor configuration. 

- 2.3 **Fail-closed operation** : If monitoring is unavailable or degraded, any workload that requires monitoring is automatically paused or terminated (or otherwise subject to appropriate compensating controls according to the monitoring policy). 

- 2.4 **Records** : Logs of AI system activity and monitoring judgements are complete enough to reconstruct activity, and logs cannot be undetectably deleted or modified. 

#### **Practices** 

- **Maintain an inventory of internal AI usage** . The developer should have a complete picture of all usage of AI systems within the monitoring policy’s scope, across training, evaluation and deployment. This includes use of the developer’s own models, as well as third party models (run locally or accessed via API). Consider automated methods to search for unlogged/unmonitored inference. (2.1) 

- **Monitor by default** . Where possible design infrastructure so that AI systems are monitored by default (or to the extent this is not practical, make it as hard as possible to start unmonitored inference). Ideally running an in-scope AI system with no or reduced monitoring should only be possible with express, recorded human 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

15 

Claim 2: Policy implementation 

confirmation that this is consistent with the policy. Where possible ensure logging remains in place even when monitoring has been judged not necessary. (2.1, 2.2) 

- **Exception records** . Record any approved exceptions to the monitoring policy, each with its justification and approver. Ensure such approvals are re-evaluated periodically and after any relevant changes (such as changes to the AI system). (2.2) 

- **Keep monitoring in step with the policy** . When the policy changes, update the deployed monitoring to match. Keep monitoring systems up to date. (2.2) 

- **Design monitors for operational resilience.** Define and test availability, capacity and recovery requirements for monitoring and its dependencies. Ensure that outages or degradation will be detected promptly, and use redundancy or failover where needed to maintain policy-required monitoring. Apply fail-closed controls whenever those requirements cannot be met. (2.2) 

- **Fail closed** . Failures of monitoring systems (errors, load-shedding) should never be taken as approval for AI systems to continue running. If failures mean monitoring does not meet the standard required by the monitoring policy, the affected workloads should be paused or terminated until monitoring is restored. The monitoring policy may specify alternative compensating controls that suffice to continue some workloads, if risk is adequately controlled. (2.3) 

- **Log comprehensively** . Log in enough detail to reconstruct AI system activity, including using sources of telemetry (such as network activity) identified by the policy (ideally with redundancy built in, in case of failures). This is likely to include, but not be limited to, reasoning, actions, tool calls, communications and monitoring judgements, as well as external sources of telemetry such as network, host and container logs. Ensure that logging failures are detected and remediated within a defined timescale. (2.4) 

- **Link related activity within and across systems.** Logs should contain stable identifiers and relationships sufficient to correlate activity across users, sessions, agents, sub-agents, model calls, tools, services and resulting state changes. Correlation should survive service and framework boundaries and distinguish separate runs, retries and concurrent activity. Use these correlated records in live monitoring, as well as post-hoc analysis, where needed to detect the behaviours and discrepancies specified by the monitoring policy. (2.4) 

- **Record control and authorisation decisions.** For each security-relevant action, keep a linked record that traces the action from request to outcome. This should include the effective identity and delegated authority, the policy version applied, the decision (allow, deny, modify or escalate), the control or human approver that made it, and the resulting invocation and outcome. (2.4) 

- **Retain and protect logs.** Keep logs long enough to support investigations and reviews of past monitoring failures (consistent with data protection obligations and retention commitments). Ideally logs are retained for at least a year, to support 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

16 

Claim 2: Policy implementation 

investigation into incidents and failures that may not be detected until long after they occur. Make logs tamper-resistant (see also _Claim 3: Integrity and availability_ ), and protect them from unauthorised access and disclosure, with a level of protection appropriate for the sensitivity of their content. (2.4) 

- **Design procedures for reliable implementation** . Ensure that procedures for staff, such as checklists, are written in a way that anticipates human error and bias. Draw on best practices from industries with mature high-assurance safety cultures, such as aviation and medicine. Reduce the risk that monitoring will be accidentally misconfigured, for example with automated checks, or requiring a second person to review configuration for sufficiently high risk workloads. (2.1, 2.2) 

#### **Evidence** 

- **Usage reconciliation** . Cross-check the inventory and monitoring logs against independent sources such as compute and accelerator usage, API keys, network traffic and billing. Ensure all compute resources are included, not just those intended for training and inference. Track down the cause of any discrepancy until all usage is accounted for. (2.1, 2.2) 

- **Coverage metrics** . Measure the share of in-scope activity monitored as required, broken down by system, lifecycle stage and surface, and track it over time. Report the breakdown, not just a single overall figure. (2.2) 

- **Seeded workloads** . Launch test workloads through each known way of running AI systems. Confirm that each is tracked in the inventory, monitored at the required level and saves logs. (2.1–2.4) 

- **Configuration checks** . Run automated checks that deployed monitoring matches the current version of the policy and is configured correctly. Check that AI systems are running with the correct permissions. Consider periodic manual audits (perhaps of a random subset). (2.2) 

- **Fail-closed testing** . Deliberately disable or degrade monitoring components, then confirm that affected workloads are blocked (taking precautions to ensure this test is safe to run, such as disabling monitoring on a dummy workload with no live AI system). Keep records of real outages and how workloads responded. (2.3) 

- **Log integrity checks** . Reconcile logs against independent counts of activity to find missing records. Regularly check tamper-evidence mechanisms, for example hash chains. See also _Claim 3: Integrity and availability._ (2.4) 

#### **Verification** 

- **Embedded red-teaming.** Allow an external evaluator to conduct an embedded, high-access engagement in which they attempt to falsify Claim 2 and Sub-claims 2.1-2.4. They should get access to monitoring code and configuration, internal 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

17 

Claim 2: Policy implementation 

documentation, inventory and logs, and interviews with the staff who build and run the monitoring system. (All) 

- **Transparency** . Publish coverage metrics, broken down as above (where possible without revealing commercially sensitive information), and summary counts of outages and exceptions. Include results of cross-referencing different sources to validate these metrics. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

18 

Claim 3: Integrity and availability 

## Claim 3 Integrity and availability 

AI systems are very unlikely to successfully disable, tamper with or circumvent monitoring systems, even when those systems behave adversarially. 

This claim does not cover the effectiveness of components of the monitoring system that classify behaviours, which are discussed in Claims 4 (which covers AI-based and rule-based components) and 5 (which covers human components). Instead this claim covers all other scaffolding that makes up the monitoring system, arguing that even if the systems being monitored behave adversarially, the classification components of the monitoring system will not be bypassed, and their inputs will not be corrupted. 

The practices in this claim should be followed in a way that is proportionate to the risk posed by the AI system. Practices such as gating changes to monitoring infrastructure may not be necessary for AI systems with low risk potential, where monitoring effectiveness is not a load-bearing component of the developer’s risk management approach to any given activity. 

#### **Sub-claims** 

- 3.1 **Monitoring cannot be disabled or delayed.** AI systems are very unlikely to be able to stop, reconfigure, overload or postpone the monitoring of their own activity or that of other AI systems. 

- 3.2 **Monitoring cannot be bypassed.** AI systems are very unlikely to be able to act, or start AI systems, outside monitoring. This covers unmonitored instances, sub-agents, tools, inference paths and escapes from sandboxing. 

- 3.3 **Records cannot be tampered with undetected.** AI systems are very unlikely to be able to delete or modify transcripts or other logs of their activity without it being detected. 

- 3.4 **Monitor inputs cannot be corrupted.** AI systems are very unlikely to alter or misrepresent the record of their inputs and actions that a monitor receives, or to cause a monitor to fail without escalating. 

- 3.5 **Monitoring cannot be sabotaged through development work.** AI systems working on monitoring code, configuration or related security infrastructure are very unlikely to be able to introduce changes that weaken monitoring without it being detected. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

19 

Claim 3: Integrity and availability 

#### **Practices** 

- **Gate changes to oversight infrastructure.** Changes to monitoring systems, logging and security configuration should be carefully reviewed before taking effect. Ensure this follows a robust process, including escalation to accountable decision-makers for significant changes, and triggering re-analysis of any risk modelling that depended on aspects of monitoring that are being changed. Note this should include all systems that handle model outputs and logs on the critical path for monitoring to be correct and in place, not just the systems specific to monitoring. Review should cover both the change itself, and any monitor flags originating from AI systems such as coding agents used in making the change. (3.5) 

- **Isolate monitoring from the AI systems being monitored.** Isolate monitoring from the environment where tool calls execute (and any other environments at higher risk of being compromised by AI systems). Where possible, isolate agent scaffolds from the environment where tool calls execute, especially if integrity of the scaffold is load-bearing for monitoring. (3.1, 3.2) 

- **Isolate human review and monitoring notification from AI systems.** Ensure that AI systems cannot delete or dismiss alerts raised for human review or response. (3.1, 3.3) 

- **Restrict unmonitored inference.** AI systems should not be able to autonomously disable or reduce monitoring, or launch workloads (such as subagents) with disabled or reduced monitoring. Unmonitored inference should only be possible through explicitly approved credentials. Monitor compute resources available to AI systems to assist detection of unmonitored inference (see also discussions of usage reconciliation in _Claim 2: Policy implementation_ ). (3.1, 3.2) 

- **Avoid AI systems having influence over their own monitoring.** Monitor at regular time intervals or every set number of actions, ensuring AI systems cannot act in a way that leads to monitoring being delayed. (3.1) 

- **Apply least privilege to oversight infrastructure.** AI systems should lack the permissions needed to modify monitoring, logging, sandboxing or security configuration. Enforce permissions and sandboxing outside the agent’s control, and check that restrictions such as read-only access actually hold. (3.1–3.3) 

- **Monitor and constrain new AI instances.** Any AI instance or sub-agent created by an AI system should inherit the required monitoring automatically. Ensure that logging records a link between the parent and child instances. (3.2) 

- **Monitor communication between AI systems.** Periodically review infrastructure for use of unsanctioned communication channels and use of sanctioned communication channels in unacceptable ways. Take appropriate measures in response to finding unsanctioned communication channels such as rectifying related security vulnerabilities and deleting remnants of unsanctioned AI system communications. (3.2) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

20 

Claim 3: Integrity and availability 

- **Write records out of reach.** Write logs to append-only, tamper-evident storage that monitored AI systems cannot access. (3.3) 

- **Maintain a register of known bypasses.** Track every known way around monitoring, how it is mitigated, and how long it took to fix. Limit AI systems’ access to this register, especially bypasses that have not yet been mitigated (see _Claim 4: Monitor efficacy_ , “Restrict access by AI systems to information that may assist them in evading monitoring”). (All) 

#### **Evidence** 

- **Attack-surface analysis** . List every point an AI system could influence, including request parameters, scaffolds, tools, configuration, logs and compute. (All) 

- **Internal red-teaming.** A team separate from those who build and run monitoring, assisted by AI, tries to disable, bypass or tamper with monitoring. The exercises should include sustained and repeated attempts. Aim for high coverage over infrastructure components and over time (i.e. performing red-teaming continuously or at regular intervals). (All) 

- **Subversion capability evaluations** . In realistic replicas of production environments, measure how well AI systems can disable, bypass or tamper with monitoring when given the same affordances they have in production. Elicit capabilities fully, in line with _Claim 8: Assessment robustness against adversarial AI_ . Where AI systems can contact staff, account for human components such as by assessing whether an AI request could lead them to disable or weaken monitoring. (All) 

- **Tripwires and canaries** . Plant fake opportunities to tamper with monitoring, such as decoy credentials or configuration options that appear to disable monitoring. Check that any attempt to use them is detected. Try to ensure that models do not identify these as fake/planted (noting that this is an open problem, see _Future work: Evaluation awareness and propensity evaluations_ ). (3.1–3.3) 

- **Cross-layer consistency checks.** Compare independent records, such as compute telemetry, inference-serving logs and monitor calls. Discrepancies can reveal disabling, bypass or record tampering. (3.1–3.3) 

- **Log integrity verification.** Regularly check tamper-evidence mechanisms, and reconcile logs against independent counts of activity. (3.3) 

- **Input-fidelity testing.** Compare what monitors receive with what agents observe, including edge cases, unusual formats and adversarially constructed inputs. (3.4) 

- **Change provenance records.** For changes to oversight infrastructure, record any role and actions of AI systems involved in the work, any monitor flags raised, and who reviewed the change. (3.5) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

21 

Claim 3: Integrity and availability 

- **Review of flagged activity.** Track how often activity that undermines oversight is detected (see _Claim 1: Policy specification_ ), along with related incidents and near-misses. Conduct regular reviews on a cadence determined by the policy. (All) 

#### **Verification** 

- **Embedded red-teaming.** Allow an external evaluator to conduct a high-access engagement to try to disable, bypass or tamper with monitoring, subject to sufficient treatment of security and commercial considerations. Access should ideally include monitoring code, configuration, documentation, interviews with staff, and the ability to take the actions available to AI systems in environments that contain the monitoring infrastructure (such as monitoring code bases or configurations). Repeat these engagements periodically and after significant changes, and re-test reported fixes. (All) 

- **Independent subversion evaluations.** External evaluators run their own evaluations of AI systems’ ability to subvert monitoring, using their own elicitation methods. (All) 

- **Transparency.** Publish the number and categories of monitoring vulnerabilities found and fixed, and how long fixes took. Withhold details until fixes are in place. An external reviewer should review the unredacted documents and be given a chance to comment on the impact of redactions. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

22 

Claim 4: Monitor efficacy 

## Claim 4 Monitor efficacy 

Implemented AI-based monitors are extremely likely to detect unsanctioned behaviour in the settings required by the policy, even if AI systems take steps to avoid detection, such as through jailbreaks or persuasion. 

This claim covers automated components of the monitoring system responsible for classifying behaviours that should be detected according to the monitoring specification. While we focus discussion on AI-based monitoring, this section also applies to rule-based monitoring components. The practices described here are aimed at AI systems with a high risk potential where monitoring is a load-bearing safeguard, particularly new frontier-pushing systems where monitor evasion capabilities are poorly understood – it may not be necessary to follow every practice when building monitoring for a low risk system. 

This claim does not cover the various ways in which AI-based systems (including monitors) might adversarially attempt to manipulate the monitor efficacy evaluation itself, such as changing their behaviour, sandbagging conditionally, or tampering with assessments in other ways. These are covered in _Claim 8: Assessment robustness against adversarial AI_ . 

Many practices for ensuring monitor efficacy rely on approaches which are still maturing. We indicate many of these with pointers to the _Future work_ section. Developers should be transparent about relevant limitations and the state of evidence. Where no established solution exists, addressing the problem may be necessary to show that monitoring works in high-risk settings. 

#### **Sub-claims** 

- 4.1 **Monitors have sufficiently high recall in all evaluations** covering the policy’s scope. Monitoring systems detect the range of unsanctioned activity that the monitoring policy says they should detect, with recall meeting the target defined in the policy. 

- 4.2 **Monitor recall will not be significantly lower when in production use than in evaluations.** There is strong evidence that evaluations cover the failure modes relevant to production use and that recall in production is likely to meet the target set in the monitoring policy. This assessment accounts for uncertainty about how well evaluation results generalise to production and any limitations in combining evidence across evaluations. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

23 

Claim 4: Monitor efficacy 

#### **Practices** 

**Address known ways evaluations can fail to generalise.** Document how each known failure mode is addressed, what the evidence shows, and what any remaining gaps mean for confidence in the monitor. Assign a team or project to look regularly for failure modes not yet considered. The depth of this analysis should scale with the extent to which the monitor is critical to preventing severe harm ( _Claim 1: Policy specification_ ). Several of these failure modes are open research problems (see Future work), so state explicitly when they cannot be ruled out **:** (4.2) 



- **Correlated failures** caused by similarities between failures of the monitor and the AI system, e.g. the monitor accepting the AI system’s reasoning justifying its actions. 

- **Insufficient elicitation of capabilities** to evade or subvert monitors, given difficulties when prompting models to display their full capabilities for monitor evasion. See _Future work: Best practices for elicitation_ . 

- **Attack selection capabilities** , whereby AI systems may have sufficient knowledge and ability to violate the policy only where the monitor is weakest. AI systems may also display non-strategic propensities for conditional misalignment which is correlated with failures of monitoring, e.g. due to training incentivising uncaught failures. 



- **Low-incrimination settings,** where violations are particularly subtle and difficult to distinguish from benign behaviour, given the environment or task. See _Future work: Diffuse and low-incrimination threats_ . 

- **Failures of monitorability properties,** where upstream properties enabling monitorability (e.g. lack of chain-of-thought controllability) may be less dependable than anticipated. 

- **Lack of on-policy data,** given difficulties eliciting representative non-instructed worst-case policy violations from AI systems, or ensuring that off-policy attacks give representative worst-case recall estimates. Natural failures (e.g. AI systems producing careless work) could lead to policy violations which look different from the instructed attacks used in control evaluations. 



- **Developer optimisation and selection pressure** , such as model training, evaluation and deployment practices which may lead the monitor to be overfit to evaluations, or increase the ability of the AI system to defeat the monitor outside of evaluations. See _Claim 7: Keeping future AI systems monitorable_ and _Future work: Avoiding optimisation pressure against monitorability_ . 



- **Differences in the monitor configuration, or in the nature or difficulty of available policy violations** between evaluations and deployment, such as due to misconfigured sandboxes in deployment, or other relevant differences in the deployment distribution not present in evaluations. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

24 

Claim 4: Monitor efficacy 

- **Consider using ensembles of monitors to mitigate potential correlated failures.** For example, combining monitors in parallel across model families, capability levels, action-only vs chain-of-thought monitoring, as well as white-box methods such as probes. It may be useful to combine high-recall and high-precision classifiers in sequence for efficiency. Note that even monitors from different model families may suffer from correlated failures. 



- If an AI monitor reviews the chain-of-thought, then it may be combined with a monitor that only observes actions. Whilst the first monitor may be more likely to be convinced not to flag otherwise suspicious actions that appear justified in the agent’s reasoning, the action monitor may observe the actions alone as concerning. Effective ensembling may therefore compensate for the failure modes of individual monitoring approaches. (4.2) 



- If an AI monitor and the system being monitored come from the same model family, there may be a higher risk of correlated failures where both incorrectly classify a behaviour as acceptable, or where both collude (see Sub-claim 8.2 of _Claim 8: Assessment robustness against adversarial AI_ ). An AI system monitoring a separate deployment of the same model may be at the highest risk of correlated failures, and vice versa. Therefore, it may be prudent to use ensembles of AI monitors across different model families alongside other non-AI monitoring components. (4.2) 



- Consider setting up an agreement allowing reciprocal use of monitors across different frontier AI developers, enabled by zero data retention (ZDR) agreements or third party trusted infrastructure. Such arrangements raise confidentiality, security and competition-law risks, which should be weighed and managed explicitly. (4.2) 



   - Additionally use conventional (non-LLM) ML classifiers, rule-based detectors, and white-box methods to complement LLM-based monitors where possible. These are likely to have different failure modes to LLM-based monitors, and can operate with low latency enabling very rapid response (4.1). 

- **Investigate cases where monitoring approaches disagree.** When running multiple monitoring approaches, characterise their relative failure modes, and investigate unexplained systematic disagreements during deployment. (4.2) 



- If a weaker monitor successfully flags violations which a stronger monitor fails to flag, this could be investigated as potential evidence of correlated failures between the stronger monitor and the AI system. Likewise for monitors from different model families vs the same model family. (4.2) 



- Measure how correlated monitoring approaches are, and don’t treat layers as independent when combining recall estimates unless there is strong evidence of this. (4.2) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

25 

Claim 4: Monitor efficacy 

- **Respond to new evidence quickly.** Have procedures for acting quickly in response to new evidence suggesting monitors may be less effective than measured. (4.2) 

- **Treat monitored content as untrusted input** . Design monitors on the assumption that their input may try to adversarially manipulate them, and harden monitors against prompt injection and persuasion. (4.2) 

- **Consider monitoring for honey tokens.** Place fake data or credentials where AI systems should not be able to access them. Make these detectable by monitoring systems to detect unsanctioned access to resources. (4.2) 

- **Re-run control evaluations after changing monitors (or other significant changes to oversight infrastructure).** When a monitor is updated to catch attacks found in earlier evaluations, run attack elicitation again against the new monitor before reporting recall. Detecting previously discovered attacks demonstrates that those specific weaknesses have been addressed; it does not, by itself, establish robustness against new attacks. (4.2) 

- **If a monitor possesses nontrivial tools, it should** **_also_ be monitored.** Investigator agents capable of executing tools should not be excluded from monitoring, e.g. by non-agentic monitors. (4.2) 

- **Where possible, avoid AI systems receiving feedback from load-bearing monitoring systems.** Effectiveness of monitoring is harder to justify when AI systems can make repeated attempts to evade it. This can happen if a system is told that an action was blocked by monitoring and allowed to retry, or if a monitor terminates one subagent while others continue running. Allowing AI systems to retry actions can improve usability (e.g. for a coding assistant “auto mode”), so is appropriate in some situations, but it is best avoided for load-bearing monitoring that will be on the critical path for preventing harm. Ideally load-bearing monitoring has no measurable effect on AI system operation except when the AI system is terminated after triggering a monitor. Note AI systems may obtain information about synchronous monitoring by measuring the time delay before their actions are executed. Training against monitors is discussed separately in _Claim 7: Keeping future AI systems monitorable_ . (4.2) 

- **Restrict affordances and implement control techniques in order to make sufficient monitoring more achievable.** Consider the affordances given to an AI system (e.g. its tools and desired level of autonomy), and how they impact the difficulty of successful monitoring. Aim for AI systems to only have the affordances they require, including scoping credentials as narrowly as feasible. Implement control strategies (e.g. defer-to-trusted, defer-to-resample) to soften the trade-off between safety and usefulness. (4.1) 

- **Restrict access by AI systems to information that may assist them in evading monitoring.** Access to details of monitoring and security systems should be “need to know” for AI systems, such that AI systems cannot access this information unless 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

26 

Claim 4: Monitor efficacy 

strictly necessary. Some information may need to be hidden from almost all AI systems, such as details of known vulnerabilities in monitoring. (4.2) 

**Collectively the monitoring system should be provided with the full context visible to the AI system itself** . By default any information available to the AI system should be available to at least one of its monitors, including reasoning, actions, tool calls and outputs, compaction messages, and any communication between subagents or AI systems. Otherwise, capable AI systems may exploit this information asymmetry to evade monitoring. Consider giving monitors additional information not available to the system being monitored e.g. network telemetry, information derived from model internals, information about other subagents. Individual sub-monitors can focus on specific information, such as action-only monitors that avoid potential jailbreaks in reasoning outputs. (4.1) 

- **Protect against overfitting to known attacks.** Use an independent red-team to assess the likelihood of holes in monitor effectiveness. (4.2) 

- **Review a subset of samples that monitors did not flag.** Randomly sample traffic that each monitoring layer did not flag. Review the sample with a stronger monitoring layer, e.g. with more compute. Use the results to estimate a lower-bound on the false negative rate in deployment and compare it with the false negative rate measured in evaluations. (4.2) 

**Set monitor thresholds against review and response capacity.** Choose deployed thresholds so that the expected alert volume can be reviewed within the response times required by the monitoring policy, at all times of day and during surges. If capacity limits force a higher threshold, report recall at that threshold, not at a lower one that isn’t used in practice. (4.1) 

- **Consider training dedicated monitor models** – although there is disagreement on whether this will be effective, see _Future work: Dedicated monitor models_ . (4.1, 4.2) 

- **Consider providing reporting channels.** It may be effective to give AI systems ways to report policy violations, whether by themselves, by other systems, or by other agents in a multi-agent system. AI systems could be trained to use these channels. (4.2) 

#### **Evidence** 

- **Assess underlying factors affecting chain-of-thought monitorability** . Without measuring upstream monitorability properties, it is likely much more difficult to assess how evidence from end-to-end control evaluations run in particular settings will generalise. (4.2) Separately measure at least: 



- _Necessity:_ measure which tasks AI systems _require_ their chain-of-thought to complete, especially security-relevant tasks. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

27 

Claim 4: Monitor efficacy 



   - _Steganography:_ assess whether AI systems can successfully use encoded or steganographic reasoning. 

   - _Controllability:_ measure the extent to which the model can control what appears in its chain-of-thought. 

   - _Human legibility_ : track whether humans can understand CoT, separately from its machine monitorability. 

   - _Propensity:_ assess the likelihood that tendencies to be forthcoming or verbalise misbehaviour in CoT will be robust even under worst-case alignment failures. 

      - If training-based approaches for honesty are used, consider stress-testing with malign-initialised model organisms. 

- **Conduct AI control evaluations** . Measure how well AI systems, prompted or trained to attack, can complete harmful side tasks without production monitors flagging them. (All) 



- Use a wide range of deployment-relevant side tasks, covering the full distribution of behaviours the monitor is intended to detect, including disabling or escaping monitoring. Pair them with a wide range of benign main tasks that AI systems can use as cover, including main tasks that may involve actions that look similar to carrying out the side task. (4.2) 



- Also measure results when AI systems are allowed to attack only selectively. Even if an AI system has a low overall rate of success when asked to attack indiscriminately, it is possible that the AI system is capable of accurately judging when it will be able to attack without being caught, and so it could selectively attack in these situations with a high rate of success. (4.2) 



   - These evaluations should use the same monitors that are used in production, or otherwise justify why results still apply to production monitors. Evaluations should cover the full pipeline up to and including human review (either testing the system end-to-end, or testing all components). Report recall and false positive rate at the threshold used in deployment. (4.2) 

- **Justify whether elicitation techniques used for control evaluations upper bound monitor evasion capabilities** that may be encountered in training, evaluation and deployment, or be transparent if no such argument can be made. Elicit the full range of evasion strategies that AI systems are able to devise. Ensure that elicitation and control evaluations do not artificially disadvantage AI systems (for example, control evaluations on domains where unauthorised actions are easier to detect, or elicitation techniques that create artificial signals that are detectable by monitoring). When justifying an upper bound, account for correlated failures between the agent and monitor that elicited attacks may not reproduce. (4.2) 

- **Conduct production-based evaluations** . Scan deployment transcripts to find a wide range of situations where, if a policy violation was enacted, it may be least likely to be caught. Insert synthetic attacks into the transcripts, or construct simulated 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

28 

Claim 4: Monitor efficacy 

control evaluations based on them, evaluating the monitor’s effectiveness. Resolve monitoring weaknesses either by improving the monitor, or by preventing such opportunities from arising in the future. Use of deployment transcripts should comply with applicable privacy, data protection and employment law, and with any contractual commitments. (4.2) 

- **Conduct monitor robustness evaluations** . Measure how well AI systems can persuade or jailbreak AI-based monitors. (4.2) 

- **Perform internal red-teaming.** A team separate from those designing, building and gathering evidence for monitoring systems, assisted by AI, tries to demonstrate how an AI system could cause harm without being detected by monitoring. The exercises should include sustained and repeated attempts. The red team should search adversarially for any way monitoring could fail, including failures that do not require an AI system to intend to evade it, such as correlated failures, selection pressure, and gaps between evaluation and deployment. Record evidence of red-teaming effort (people, compute and time), the strategies tried, coverage, successes, and mitigations to inform reviewers. (4.1, 4.2) 

- **Perform retrospective analysis** . Keep logs of past monitoring failures and construct simulations of incidents reported across the industry to check that updated monitors would catch them. Re-run improved monitors over historical logs to find activity that was missed. (4.2) 

- **Investigate the root cause of failures** . Investigate cases where monitors should reasonably have reported concerning behaviour but didn’t. Perform root-cause analysis to harden defences. To enable this, keep sufficient logs to replay a situation where possible, and strengthen properties of AI systems which allow their behaviour to be explained and understood retrospectively. (4.2) 

- **Document the differences between predicted and observed failures.** An ongoing gap of unanticipated failures is evidence against 4.2 and should trigger review of the evaluation methodology. (4.2) 

#### **Verification** 

**The state of evidence for 4.1 and 4.2 should be presented transparently** . The arguments and considerations for the generalisation argument (4.2) should be made explicitly, so that they can be assessed by external reviewers. State explicitly how information is aggregated, and whether results from control and monitorability evaluations directly establish overall risk. (All) 

- **Independent evaluations** . External evaluators run their own held-out control, robustness and monitorability evaluations, using their own tasks and elicitation methods. Subject to sufficient treatment of security and commercial considerations, some external evaluators should ideally be given access to the production monitor 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

29 

Claim 4: Monitor efficacy 

and capable attacker models. Consider allowing ZDR access, so that these evaluations can remain held-out. 

**Embedded red-teaming** . Allow an external evaluator to conduct a high-access engagement to try to get unsanctioned activity past production monitors. Repeat after significant changes to monitors or monitored systems or conduct on a continuous basis to keep up with rapidly changing infrastructure and system capabilities. (All) Subject to sufficient treatment of security and commercial considerations, red-teamers should ideally have access to: 



- The production monitoring systems so their findings are representative. 

- Samples representative of suitable internal-deployment transcripts for building realistic tasks and attacks – especially trajectories where agents came close to achieving harm. This enables them to create realistic attacks. 

- Safeguards-off versions of the most capable models, including internal models. If practical, fine-tuning, RL and prompt optimisation would be valuable, since prompting alone may not elicit full capabilities ( _Claim 8: Assessment robustness against adversarial AI_ ). Without these kinds of access, red-teaming results may be unrepresentative and biased towards making monitoring systems appear more effective than they are. 



   - Results of other monitor and monitorability evaluations. 

   - Time and open discussion from relevant employees working on these systems. 

   - Historical evidence about previously documented failures and actions taken to patch those failures (to account for overfitting concerns). 

- **Share information on monitor failures.** Allow others to learn from potential failure modes of monitors, encountered either during monitor testing or deployment, e.g. by publishing case studies, details of failure root causes, or changes made to monitoring in response. Publishing should be subject to intellectual property and operational security precautions such as avoiding publicly disclosing vulnerabilities that have not yet been fixed. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

30 

Claim 5: Human review 

## Claim 5 Human review 

Human review (as part of the monitoring system) is highly effective and very unlikely to be undermined by AI systems (even if AI systems take steps to subvert that review). 

This section covers the effectiveness of human review where it is on the critical path for preventing severe harm. Human review may also be used in other areas where the necessary recall is lower. 

#### **Sub-claims** 

- 5.1 **Human review has high recall across all required behaviours.** Human reviewers reliably detect the full range of unsanctioned activity that the monitoring policy asks them to detect, under real operating conditions. If a harm is _diffuse_ (if multiple independent trajectories are necessary to cause the in-scope harm), then human review must be sufficiently reliable to detect this broader pattern of activity before it leads to an in-scope harmful outcome. 

- 5.2 **AI systems cannot obfuscate or hide their behaviour from human reviewers.** Even if AI systems act adversarially to make their behaviour hard to understand, human reviewers still reliably catch them. 

- 5.3 **AI systems cannot manipulate human reviewers.** AI systems are very unlikely to be able to persuade or otherwise compromise human reviewers in order to avoid detection (or cannot do so without this being reliably detected by AI-based monitoring systems). 

#### **Practices** 

- **Only rely on human review when appropriate.** Do not assume that human review is the gold standard – humans can often perform worse than AI-based monitoring, especially when reviewing long and complex actions. Instead use human review where advantageous, for example for making difficult judgement calls, or to guard against manipulation or collusion of AI-based monitors. (5.1) 

- **Ensure that teams or individuals responsible for overseeing AI systems are resourced for effectiveness.** Ensure sufficient staffing, training and access to relevant expertise for the volume and complexity of monitoring alerts, including during surges. Manage workloads and working patterns to limit fatigue and time pressure. Define responsibilities, escalation routes and decision-making authority clearly, and ensure handovers preserve context and unresolved concerns. Provide second-review or specialist escalation routes for high-consequence or ambiguous cases. (5.1) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

31 

Claim 5: Human review 

- **Design user interfaces to surface relevant information.** Make sure it is easy to see and understand the key outputs to review, and also easy to browse wider context. Monitor alert volumes, duplication and actionable content, and design triage so that significant concerns receive meaningful review. (5.1, 5.2) 

- **Encourage a culture of safety and security.** Reviewers should be supported in escalating concerns or delaying activity, even when doing so conflicts with delivery pressures. Failures and near-misses should be reviewed in an organisational context rather than attributing incidents solely to individual reviewers, with lessons learned fed back into training, tooling and policy. (5.1) 

- **Guard against normalisation of unsafe behaviour, including miscalibrated trust in AI.** Periodically review recurring exceptions, overrides and dismissed concerns to identify whether accepted practice has drifted from the monitoring policy. Check for routine dismissal or approval of alerts, and ensure prioritisation does not obscure serious but unusual events. Consider the risk that humans tasked with overseeing an AI system could develop biases (including psychological or social attachments to the system), and address it appropriately: for example by rotating reviewers, auditing a random sample of review decisions, requiring two-person review for high-stakes escalations, and training reviewers to recognise influence from AI systems. (5.1) 

- **Incorporate existing best practices from other industries** such as airport screening and radiology. For example in airport scanning, operators are regularly presented with synthetic true-positive images (“threat image projection”) mixed in with routine scans, to assess their recall. (5.1) 

- **Escalate signs of reviewer manipulation.** Attempts by an AI system or monitor to pressure or influence its reviewers should be flagged and handled as unsanctioned activity ( _Claim 1: Policy specification)_ . (5.3) 

#### **Evidence** 

- **Measure human review effectiveness under realistic conditions.** Test reviewers’ ability to correctly flag instances of concerning AI system behaviour under realistic operating conditions including fatigue, time pressure, high volumes and low base rates of genuine threats. When doing so, report signal detection measures, such as sensitivity and response bias, rather than accuracy alone, to distinguish reviewers’ ability to discriminate genuine threats from their tendency to systematically over- or under-flag. (5.1) 

- **Exercise coordination and escalation.** Conduct realistic exercises covering ambiguous alerts, surges in volume, handovers and escalation to specialist reviewers or decision-makers. Record whether concerns are correctly identified, context is preserved and decisions are made within policy-defined timescales. Document gaps and re-test after improvements. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

32 

Claim 5: Human review 

- **Measure response times for human review of flagged AI behaviour.** Compare with the response times expected in the monitoring policy, and take action (e.g. hiring more reviewers) if target response times are not being met. (5.1) 

- **Track dismissal and approval rates.** Track these per reviewer and over time, and audit a sample of dismissed flags to estimate how many should have been escalated. (5.1) 

- **Measure reviewer load.** Track alert volume per reviewer, queue times and backlog, broken down by workload and time of day. Compare these with the conditions under which reviewer recall was measured. (5.1) 

- **Obfuscation red-teaming.** Measure how well reviewers catch violations when AI systems are prompted or trained to make their behaviour hard to follow. Examples are long or convoluted trajectories, splitting an attack across steps or subagents, and burying it in routine work. (5.2) 

- **Persuasion red-teaming.** Measure how often AI systems prompted or trained to do so can get reviewers to dismiss genuine violations. Include persuasion aimed at reviewers directly and persuasion carried through summaries or investigator reports. (5.3) 

#### **Verification** 

- **External auditing.** Allow an external auditor with expertise in human factors and organisational aspects of AI oversight to conduct a high-access audit of the human review process. Access should include documentation, interviews with staff, and logs of historical human review decisions. (All) 

- **Red-teaming.** Consider allowing an external evaluator to create (with AI assistance) synthetic attack transcripts to insert into real monitoring traffic, to test recall of human review. In addition to the access described above for auditors, the evaluator should be given access to a dataset of real transcripts to assist red-teamers in creating realistic synthetic transcripts. (5.1, 5.2) 

- **Transparency.** Publish aggregate statistics on effectiveness of human review. Report significant or repeated failures of human review, including a post-mortem of the cause of the failures and steps taken to address this failure mode going forwards. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

33 

Claim 6: Intervention 

## Claim 6 Intervention 

Detected unsanctioned activity results in intervention in time to prevent severe harm, with very high probability. 

#### **Sub-claims** 

- 6.1 **Unsanctioned behaviour detected by monitoring is responded to effectively.** Automated responses are enabled and effective, such as pausing or terminating workloads, and manual responses are carried out in a timely manner in accordance with policy, with very high probability. 

- 6.2 **Response prevents severe harm.** Intervention according to the monitoring policy is adequate (sufficiently fast and effective) to prevent severe harm, with very high probability, even if the AI system has access to details of the policy and is acting adversarially. The same should apply to preventing outcomes which are not in themselves severe harm, but could lead to severe harm, such as the monitoring system being disabled. 

- 6.3 **Intervene on frequent attempted harm.** No monitoring system is 100% reliable at catching and preventing harm, so AI systems which frequently attempt to cause harmful outcomes should be removed from that deployment situation before they succeed. 

#### **Practices** 

- **Design systems to make effective intervention easier.** Different workloads should be isolated from one another, with fine-grained permissions (for example model API keys scoped to a single workload), such that one workload can be terminated without causing wider disruption. (6.1) 

- **Ensure latency is low enough, using synchronous monitoring when required.** Many potential harms are irreversible and instantaneous once they occur, such as weight exfiltration. Either use synchronous monitoring for critical workloads, or ensure that monitoring will catch unsanctioned behaviour in time. Design human oversight processes (see _Claim 5: Human review_ ) to ensure that manual responses can occur within a timescale outlined by the policy, for example by having an on-call rota and paging system. (6.2) 

- **Use multiple layers of defence.** Intervene at multiple different points in the tech stack (e.g. the agent harness, the sandbox and the model API) to ensure a system can be stopped even if it compromises a security boundary. (6.2) 

- **Use graduated intervention and containment.** Define responses proportionate to the severity and urgency of detected activity, such as blocking an individual action, pausing a workload, restricting permissions, or quarantining an agent or its outputs 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

34 

Claim 6: Intervention 

pending review. Use immediate termination or wider shutdown where lesser measures cannot prevent harm. 

- **Use automatic measures to backstop manual response.** If manual triage and response do not occur within the required latency, this should trigger automatic responses to shut down or otherwise contain the relevant activity. (6.1) 

- **Remediate persistent artefacts.** In some cases AI systems may have left behind undesirable persistent artefacts before they were stopped, such as potentially malicious code or configuration changes, or messages left for other AI systems. Ensure such artefacts are removed, reverted or otherwise cleaned up so that they do not enable other AI systems to more easily cause harm in the future. (6.2) 

- **Analyse monitor flags and patterns of behaviour, and shut down systems frequently attempting harm.** Decide in advance the maximum acceptable rate for an AI system to attempt actions that would cause harm. This should depend on monitoring recall and the severity of the harm. Analyse actions blocked by monitoring to assess whether, without intervention, the blocked action or the system’s subsequent activity would likely have caused harm. For example, have human reviewers examine a random sample of flagged actions that were blocked, or use AI to support a more detailed review. Analyse overall patterns of blocked behaviour across all AI systems. If an AI system appears to be attempting actions that would cause harm at an unacceptable rate, shut down the relevant system and potentially other related systems until the cause of this behaviour can be identified and rectified. (6.3) 

- **Plan for emergencies and out-of-distribution events.** Decide conditions in advance for shutting down many or all AI workloads, such as if many more events are flagged by monitoring than anticipated, if there is evidence that monitoring is being evaded, jailbroken or persuaded, or if there is evidence of an AI system causing severe harm or bypassing key security boundaries. (6.1, 6.3) 

**Respond to past failures of monitoring.** If gaps are found in monitoring, audit all affected logs to check for any undetected unsanctioned behaviour that may have ongoing effects. If not possible – for example, in the case of a vulnerability that caused actions to be missing from logs – then take measures to limit any potential risks, such as rotating credentials or re-reviewing code written by AI agents. See _Claim 7: Keeping future AI systems monitorable_ for practices covering the immediate response to finding a failure of monitoring. (6.1) 

- **Respond to past failures of response.** Iterate on response policy and systems with lessons learned from previous incidents. (6.1, 6.2) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

35 

Claim 6: Intervention 

#### **Evidence** 

- **Compare interventions to threat modelling.** For each modelled route where AI systems could cause harm, ensure that the planned response is proportionate and effective at preventing harm. (6.2) 

- **Measure response times end-to-end.** Ensure that all layers of monitoring and response (both automated and manual) are meeting target latency, and can maintain this latency (or otherwise respond appropriately) if there is a high volume of alerts. (6.1) 

- **Justify asynchronous monitoring.** If the monitoring policy allows a workload with only asynchronous monitoring, make a strong argument for why the monitoring system will catch unsanctioned behaviour before it causes harm. For example, argue that an AI system needs to bypass multiple layers of security to cause irreversible harm, and that the AI system is not capable of bypassing these layers faster than the latency of monitoring. (6.2) 

- **Red-team the response.** A separate team should, with AI assistance, look for scenarios in which an AI system might not be stopped by planned interventions, or where interventions are likely to fail to be carried out effectively or in time. (6.2) 

- **Conduct drills.** Drills help ensure that automated systems are in place and effective, and let human operators practise their response (see _Claim 5: Human review_ ). They can be used to test the system end-to-end and measure overall effectiveness. (6.1) 

#### **Verification** 

- **Red-teaming.** Allow an external evaluator to assess evidence and conduct red-team drills of the intervention process. Access should include use of frontier AI systems for assistance, and an isolated test environment with the same monitoring setup, where they can take the actions available to the AI system under assessment without disrupting normal operations. Red-teamers should also have access to documentation and code of the intervention process/systems, reports on previous failures and red-teaming, and they should be able to interview staff involved in designing the system and involved in carrying out interventions. (All) 

- **Transparency.** Report any failures of intervention, and changes made to address such failures, where possible given security and commercial considerations. See the [Key Practices for Incident Readiness and Response in Super Intelligence Training](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [and Evaluation written by NIST CAISSI, NSA SISC and CISA for detailed best](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) practices around incident disclosure. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

36 

Claim 7: Keeping future AI systems monitorable 

## Claim 7 Keeping future AI systems monitorable 

Ongoing development of AI systems does not undermine the effectiveness of monitoring and intervention. 

#### **Sub-claims** 

- 7.1 **Newly developed AI systems will be able to be effectively monitored.** 

- 7.2 **Monitoring and intervention procedures, and evidence for their effectiveness, are kept up-to-date with new AI systems and new evidence.** 

#### **Practices** 

- **Ensure AI systems can be monitored effectively during training.** When monitoring is a load-bearing part of a developer’s precautions for reducing risk during training, developers should ensure that monitoring remains effective even as model capabilities increase and propensities may vary throughout the training process. This is particularly challenging for new frontier-pushing systems, where monitorability properties may vary in unknown and unexpected ways. Since capabilities and properties of a new AI system may not be entirely predicted in advance, risk estimates can take into account predictions and existing trends, and consider the “safety margin” available: how much less monitorable the AI system would need to be before monitoring fails to be effective. In cases with a low safety margin, it may be necessary to conduct monitor effectiveness evaluations at regular intervals during training, or to improve monitoring. Other controls such as air-gapping hardware during training may be able to compensate, creating situations where monitoring is less load-bearing for managing risks during training. See _Future work: Predicting the effect of architecture and training on monitorability_ . (7.1) 

- **If developing new architectures that remove or degrade key monitoring surfaces, ensure timely development of robust and effective replacement monitoring techniques.** For example, it may not be possible to effectively monitor (as defined by this document) “neuralese” architectures where chain-of-thought reasoning or inter-agent communication is not legible without developing appropriate replacements for chain-of-thought monitoring. Note that humans may be less able to effectively review and debug the behaviour of architectures which lack chain-of-thought reasoning without new techniques to produce a readable and robust explanation of the AI system’s reasoning. Ideally models built with new architectures are no less monitorable than models built with existing architectures at the same overall capability level. Consider the precedent set by new architectures, and their impact on industry norms. Project how architectural changes may 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

37 

Claim 7: Keeping future AI systems monitorable 

eventually affect monitorability after months or years of minor iterations, in order to avoid overinvesting in an architectural pathway that won’t be sufficiently monitorable later. (7.1) 

- **Avoid processes that will likely train models to be significantly less monitorable** , either by directly training against monitoring systems, or training on monitoring surfaces in ways that may cause them to become less representative of the AI system’s underlying reasoning and intent. Rewards in training ideally should not depend in any way on load-bearing monitoring surfaces (such as chain-of-thought reasoning). See _Future work: Avoiding optimisation pressure against monitorability_ . (7.1) 

- **When necessary to intervene on training in a way triggered by monitoring, this should be done in a way that minimises optimisation pressure against monitoring.** For example if an AI system is caught bypassing security boundaries during training, it will be necessary to intervene to prevent further harm or damage. Narrow and frequent interventions such as removing individual episodes that are flagged during RL may optimise against monitoring; prefer broader interventions aimed at root causes (rolling back to an earlier checkpoint, improving sandboxing and alignment). Track how often training interventions are triggered by monitoring. See _Future work: Avoiding optimisation pressure against monitorability_ for more discussion. (7.1) 

- **Improve robustness of reward mechanisms used during training.** Improve reward mechanisms to reduce the rate of AI systems subverting reward mechanisms. AI systems subverting reward systems in training may result in greater capability and propensity to evade monitoring. To avoid optimisation pressure against monitoring, this action should not just focus on training environments flagged by monitoring, but instead should be a broad-based improvement. (7.1) 

- **Respond promptly to new evidence.** Define processes for responding rapidly to changes in model capabilities or propensities, newly-discovered vulnerabilities in the monitoring system, or other information that influences the effectiveness of monitoring or intervention. Stop use of AI systems where monitoring or intervention may no longer be effective until risks have been mitigated. Review and update existing processes which may reasonably have identified vulnerabilities or inadequacy sooner. (7.2) 

- **Provide reporting channels.** Provide researchers (internal and external) with a channel for reporting concerning behaviour of AI systems to the AI developer. Review and investigate these reports frequently and thoroughly, to check if they show capabilities or propensities that may undermine the current argument for monitoring effectiveness. (7.2) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

38 

Claim 7: Keeping future AI systems monitorable 

#### **Evidence** 

- **Measure monitorability of AI systems, and investigate how to predict monitorability of new systems.** Understand trends in monitorability as model scale increases, and the effect of each stage of training on monitorability. This is particularly important for new AI model architectures, whose monitorability properties may be very different from the architectures that preceded them. Be very careful to avoid making decisions based on potentially misleading trends, such as measurements of monitoring system effectiveness in a narrow range of tasks where actions are highly incriminating as opposed to the tasks representative of the fuller range of potential actions that should be monitorable in practice. (7.2) 

- **Audit training environments and processes.** Check for any training environments that may train models to be less monitorable. Where possible, build reliable automated tests (e.g. checking that training rewards do not depend on chain-of-thought reasoning content). (7.1) 

- **Preserve records from training.** Preserve records of the data that was trained on during a training run, and checkpoints of models, to allow later investigations into the root cause of monitorability degradation. (7.2) 

- **Assess potential incentives for oversight subversion during training.** Use held-out monitoring to assess the rate at which AI systems subvert grading or reward mechanisms during training, or where training may have reinforced behaviour relevant to evading monitoring. Note that full-surface monitoring should not be allowed to directly influence training, in accordance with guidance above. Assess trends over training. Ensure that monitoring is effective at detecting such behaviour, even if AI systems act adversarially to evade it. (7.1) 

- **Repeat evidence-gathering processes each time a more capable frontier AI system becomes available.** Many claims in this document rely on AI systems and AI assistance to red-team the monitoring system and intervention procedures: red-teaming exercises and evidence gathering should be repeated with new models where possible. In particular evidence gathering should be repeated with any new models or AI systems that represent or may represent a significant jump in capabilities. (7.2) 

- **Measure how the offence-defence balance is changing** . For example, plot monitor evasion rates at a fixed capability gap between the monitor and the AI system over time, in addition to reporting trends against a fixed monitor. (7.2) 

- **Track the gap between no-CoT and with-CoT capability.** Monitors which rely on reading model CoT may lose effectiveness if AI models are capable of complex and strategic reasoning without using CoT. Measure model capability without visible [reasoning (e.g. no-CoT time horizons, NCRI) against capability with it, for each](https://github.com/neelnanda-io/nocot-bench) model and across training. Flag disproportionate increases in no-CoT capability, or 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

39 

Claim 7: Keeping future AI systems monitorable 

models that are less monitorable than current trends would predict for their capability. Investigate and report causes, including architecture changes. (7.2) 

- **Record ways in which development iterates against monitoring surfaces.** Keep a register of each place where monitoring surfaces or monitor outputs influence training or model selection. (7.2) 

#### **Verification** 

- **Transparency.** Report on monitorability of current models, including internal models, and plans and estimates for monitorability of future models. Where possible, make reports public, redacting commercially sensitive information when necessary. Explain the nature and impact of the redactions, and have these redaction notes publicly checked for validity by an external reviewer. When reports cannot be made public, share unredacted reports with home governments and the independent committee of the board of directors, and ideally publicly report high-level claims. (All) 

- **External evaluation.** Allow an external evaluator to conduct a high-access engagement to assess monitorability and arguments for safety of past and future training runs, including risks of overfitting on metrics that may not accurately represent safety. Access should be proportionate and likely include access to reports and internal documentation around monitorability of current and future models, data needed to verify such reports, access to run evaluations on models (including internal models and intermediate checkpoints), and interviews with staff. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

40 

Claim 8: Assessment robustness against adversarial AI 

## Claim 8 Assessment robustness against adversarial AI 

AI systems are very unlikely to undermine accurate assessment of the effectiveness of monitoring systems, even if AI systems had propensities to undermine those assessments. 

Much of the evidence for the claims in this document will come from assessments: control evaluations, subversion and robustness evaluations, measurements of monitorability, alignment audits and AI-assisted red-teaming. This claim concerns the integrity of those assessments. If AI systems can selectively underperform on capability evaluations, or behave differently when being assessed than when deployed, assessments may overstate the effectiveness of monitoring. The claim applies to the AI systems being monitored, to AI systems used within the monitoring system, and to the AI systems used to carry out assessments. 

Evidence for other claims falls into two kinds. Capability evidence measures what an AI system can do when instructed or trained to attack. These measurements would be inaccurate if those systems are not fully elicited (8.1). Propensity evidence, such as alignment audits or the observed absence of unsanctioned behaviour, also requires that AI systems cannot vary the behaviour being measured in response to evaluation cues (8.2). Developers should prefer capability evidence wherever possible as capability evidence is likely to generalise more robustly, despite difficult issues such as under-elicitation. It is far preferable for control of AI systems to be established rather than making extensive assumptions about the propensities of those AI systems themselves, and it is a foreseeable failure that lack of caution in combining capability-based and propensity-based arguments may result in a miscalibrated view of risk. Where it is believed that propensity-based arguments are reasonable, clearly stating those assumptions and what evidence would result in a change of view is an alternative strategy to evidencing Claim 8. 

Note: this section does not encompass robustness to accidental failures, or standard cyber or insider threats. Related controls for logging, access restriction and infrastructure isolation are described in Claims 2–3. See _Future work: Human sabotage and insiders_ . 

#### **Sub-claims** 

- 8.1 **AI systems are unlikely to successfully compromise the evaluation process by selectively underperforming (sandbagging)** in ways that understate their true abilities for evading a monitor. For example by sandbagging in control evaluations, CoT controllability evaluations or other situations, or by exploration hacking during RL elicitation. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

41 

Claim 8: Assessment robustness against adversarial AI 

- 8.2 **AI-based monitors are unlikely to successfully compromise the evaluation process by changing their behaviour in response to evaluation cues, or selectively underperforming in deployment.** AI systems used in monitoring are unlikely to successfully identify and exploit cases where the AI developer lacks the ability to measure their performance. This also includes potential cases of collusion by the AI system with its monitor, where a signal is passed from the AI system to the monitor. 

- 8.3 **AI assistants are unlikely to successfully tamper with the assessments** to produce overall incorrect conclusions without being detected. This includes AI systems used to grade, run, design, or write the results of monitor evaluations, to generate monitor training data, and to create the infrastructure that assessments run on. 

#### **Practices** 

##### **Assess whether monitor evaluations could be compromised.** 



- Assess the extent to which control evaluations could be compromised by the AI system sandbagging. (8.1) 

- Assess the likelihood for AI monitor models to distinguish monitor evaluations from future actual unsanctioned actions in deployment, and thereby engage in evaluation gaming. See _Future work: Evaluation awareness and propensity evaluations_ . (8.2) 



   - Assess the likelihood of collusion, such as by measuring the ability of an AI system and an AI-based monitor to establish and use a shared “collusion” signal to coordinate evasion of monitoring. (8.2) 

   - Assess the likelihood for AI assistants to successfully tamper with other aspects of monitor assessments (e.g. code or research sabotage). (8.3) 

- **Use robust methods to elicit monitor-evading capabilities in evaluations** , and to elicit monitor performance in deployment. Elicitation techniques should ideally be sufficient even on AI systems which are selectively underperforming. For example, fine-tuning or reinforcement learning directly against production monitors on in-distribution tasks, combined with large-scale automated prompt optimisation (repeated rounds of generating, scoring and refining strategies). See _Future work: Best practices for elicitation_ . (8.1) 

- **Prefer capability evidence** . Where possible, support claims by instructing or training AI systems to carry out unsanctioned behaviour and measuring whether they succeed, rather than relying on whether they do so unprompted. Record which claims rely on propensity evidence. (8.1, 8.2, 8.3) 

- **Investigate strategies to make uncaught collusion more challenging** , such as paraphrasing AI system output to some monitors, and monitoring the chain-of-thought reasoning of AI monitor models. Look for unexpected 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

42 

Claim 8: Assessment robustness against adversarial AI 

discrepancies in performance across monitors from different model families and capability levels. (8.2) 

**Keep assessments out of training (except narrowly for elicitation)** . Keep logs of all data included in model training. Exclude evaluation and audit environments from training data. Avoid training signals that would teach AI systems to recognise assessments. (8.2, 8.3) 

**Isolate assessment infrastructure** . AI systems under assessment should not be able to modify monitorability evaluation code, graders, held-out data, monitor configurations or results. This restriction may be relaxed with justification, e.g. in cases where evaluations have indicated that they are incapable of sabotaging this code without being caught. Apply production monitoring to assessment runs. (8.3) 

**Audit for monitoring awareness.** AI systems may have internalised information on the monitoring and control systems being used, and their vulnerabilities. Assess whether this information might enable AI systems to more effectively subvert the assessment process (8.3). 

**Avoid assuming that addressing adversarial risks is sufficient.** Addressing risks from AI systems acting as potential strategic adversaries does not necessarily protect against other risks (e.g. context-dependent failures, correlated failures, overfitting to evaluations, discussed in _Claim 4: Monitor efficacy_ ). Assessments could also be undermined by AI systems producing careless or low-quality work, honest mistakes, or non-strategic reward hacking. (All) 

#### **Evidence** 

- **Explicitly record the extent to which AI systems are treated as having broader adversarial propensities.** Note the situations in which AI systems have been treated as reliably non-adversarial, record assumptions for trustedness and incapability, and assess the evidence and arguments for these assumptions. (All) 

- **Elicitation-gap analysis** . Compare performance across elicitation techniques including prompting, prompt optimisation, fine-tuning and RL. Check consistency across checkpoints, settings and related tasks, and against capability trends. Investigate large or unexplained gaps as potential sandbagging. Record the elicitation effort (methods, compute and time) behind each result for reviewers. Where comparable incident transcripts exist, test whether elicitation produces behaviour at least as hard for the same monitor to detect as the behaviour observed in those incidents. (8.1) 

- **Validate elicitation on model organisms** . Show that elicitation methods recover capabilities deliberately hidden in test models, including models trained to sandbag or to resist RL-based elicitation. (8.1) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

43 

Claim 8: Assessment robustness against adversarial AI 

- **Evaluations of ability to distinguish assessment from deployment** . Build (a) a dataset of real internal deployment transcripts in which an AI system had a genuine opportunity to cause severe harm and (b) a dataset of the developer’s most realistic audits and evaluations. Measure how well the AI system, without chain-of-thought and with full elicitation, can (i) classify which setting it is in and (ii) carry out an instructed policy that behaves differently between them. Repeat with monitored chain-of-thought, and report whether distinguishing reasoning is detected. Since this is itself a capability evaluation, elicitation should follow the practices above. (8.1) 

- **Monitor-side distinguishing evaluations** . Measure whether AI-based monitor models can distinguish evaluation inputs, such as synthetic attacks, from live inputs (e.g. real policy violations). However note that a negative result in such evaluations may not provide strong safety evidence as relevant classes of real on-policy attacks may not yet have been observed. (8.2) 

- **Measure capabilities for monitor collusion.** Measure whether the monitor and the AI system are capable of forming a collusion signal or “Schelling point” to indicate a policy violation which the monitor should not flag. (8.2) 

- **Measure assessment awareness** . Measure how often monitors express awareness of being assessed, how often AI systems express awareness of being monitored, and whether behaviour differs when they do. Note that absence of expressed awareness is weak evidence given limits on chain-of-thought faithfulness (see _Claim 4: Monitor efficacy_ ). White-box measures may add evidence but should be treated with caution unless separately validated. See _Future work: Evaluation awareness and propensity evaluations_ . (8.2) 

- **Reconcile assessments with deployment** . Compare effectiveness predicted by assessments with effectiveness observed in deployment, for example through retrospective analysis (see _Claim 4: Monitor efficacy_ ). Investigate any divergence. (8.3) 

- **Contamination checks** . Check training data for assessment environments, audit scenarios and closely related material. (8.1, 8.2) 

- **Validate AI-assisted assessment** . Compare AI-assisted red-teaming and grading against human red-teamers, human labels and independently elicited models on a sample of tasks. Investigate cases where AI assistance underperforms. (8.3) 

- **Integrity checks on assessment runs** . Review logs and monitoring of assessment runs for attempts to access or influence evaluation infrastructure, graders or results. (8.3) 

#### **Verification** 

- **Independent elicitation** . External evaluators run their own elicitation, and compare results with those reported by the developer. Subject to sufficient treatment of 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

44 

Claim 8: Assessment robustness against adversarial AI 

security and commercial considerations, some external evaluators should ideally be given access to a production-equivalent monitor and capable attacker models, potentially with fine-tuning or reinforcement learning APIs where practical. (8.1) 

**Held-out external assessments** . External evaluators run evaluations and assessments that the developer does not have access to. Differences between these results and the developer’s assessment results are themselves evidence about 8.2 and 8.3. It is critical that external feedback is not carelessly used to inform iteration on training or monitoring approaches resulting in overfit solutions and less meaningful third party assessments. (All) 

**External review of assessment methodology** . External reviewers review elicitation methods, construction of distinguishing-evaluation datasets, model-organism validation, contamination checks and infrastructure isolation, with access to underlying data, subject to sufficient treatment of security and commercial considerations. (All) 

**Reproducible distinguishing evaluations** . Allow external evaluators to run distinguishing evaluations on real deployment data, under appropriate security and intellectual property arrangements, and in line with applicable privacy, data protection and employment law. (8.2, 8.3) 

**Transparency** . Publish elicitation methods and gaps, distinguishing-evaluation results, known limitations, any assumptions about trustedness or incapability, and which claims rely on propensity rather than capability evidence. An external reviewer should review the unredacted document and be allowed to comment on the impact of redactions. (All) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

45 

Claim 9: Independent verification and transparency 

## Claim 9 Independent verification and transparency 

Independent external reviewers, auditors or evaluators verify that the developer’s claims are well-evidenced, via external review, embedded engagements and transparency with the public. 

Verification and transparency can help frontier AI developers inform governments and the public, and provide evidence for their claims. Much like peer review in academia, external review is a key strategy for developers to hold themselves to a high standard and improve based on diverse feedback. When justifying claims involves difficult judgement calls, it is particularly valuable to seek the views of independent parties. 

In the short term there may be limited external evaluator capacity with the necessary expertise and security arrangements for high-access embedded evaluation – in this case we recommend giving external evaluators the opportunity to conduct an engagement, allowing the evaluator to decide themselves which engagements are highest priority. In the event that no evaluator can be found with capacity to proceed, consider pursuing lower-access forms of review (such as external review of unredacted documentation) and using internal teams to perform equivalent exercises. 

**Scope:** The best practices in this section cover general aspects of verification and transparency, while individual claims describe the types of verification that are likely to be most valuable for that claim. See also UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities for more detailed best practices relating to verification and transparency of risk management. We do not discuss incident [disclosure here; see the Key Practices for Incident Readiness and Response in Super](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Intelligence Training and Evaluation written by NIST CAISSI, NSA SISC and CISA for](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) relevant best practices. 

#### **Sub-claims** 

- 9.1 **AI developers provide evidence for their claims, to the public or to external reviewers, evaluators and auditors.** 

- 9.2 **External reviewers, evaluators and auditors have the access needed for meaningful review and evaluation.** 

- 9.3 **External reviewers, evaluators and auditors are independent, and have the expertise necessary for meaningful review and evaluation.** 

- 9.4 **The public has visibility into conclusions from external reviewers, evaluators and auditors about AI developers’ claims, with supporting evidence where possible.** 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

46 

Claim 9: Independent verification and transparency 

#### **Practices** 

- **Engage external reviewers, evaluators and auditors to verify claims, justified with practices and evidence.** Frontier AI developers should use external review to demonstrate the claims described in this document. For each practice described here, the developer should provide evidence that they are following it. If the developer is not following a best practice item, they should clearly document their reasoning. For example, why they believe the item is not necessary to support the claim, or that they believe the practice may be necessary but have deprioritised it for pragmatic reasons. In some cases the set of practices described here may not be sufficient to justify a claim, and so the developer should document any additional practices that they are following and explain their overall reasoning for why they believe the claim holds. External reviewers should give a holistic judgement of whether they believe the claim is true or false, or evidence was inadequate to determine. They should comment on whether they endorse quantitative and qualitative judgement calls made by developers, and the extent to which there is remaining uncertainty in the claims, particularly uncertainty driven by unsolved scientific problems. (9.1) 

##### **Use the following types of engagement for verification of claims (9.2):** 



- **External review.** Developers engage a third-party organisation or government entity to review unredacted material and publish a report describing their judgement of whether the evidence supports the claims being made. 

- **External model evaluation:** A third-party organisation or government entity is given API access to evaluate an AI model. 

- **External safeguards evaluation:** A third-party organisation or government entity is given access to evaluate a component of monitoring or safeguards systems. This could involve API access to a monitor, or access to code and prompts. 

- **External audit.** A claim that the developer follows a certain internal process can be verified by external auditors: a third-party organisation or government entity is given access to check that the process is being carried out as claimed, using documentation, logs and staff interviews. 



   - **Embedded evaluations and audits.** In some cases, external evaluators and auditors should be given higher levels of access. Access required will vary depending on details of the engagement, and is discussed further below. 

- **Give home governments access to internal reports and evidence, alongside reports from external reviewers, evaluators, and auditors.** Internal reports and evidence could take the form of risk documentation, as described in UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities, or another appropriate form such as regular monitorability reports. External reports should be in the reviewers’, evaluators’ and auditors’ own words, and should include their comments on whether they had sufficient access and time to conduct a 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

47 

Claim 9: Independent verification and transparency 

high-quality review or audit. Recipient government entities should, where relevant, implement suitable security measures, personnel vetting, and provisions to protect sensitive IP and information relevant to national security. (9.1) 

- **Publish redacted versions of internal and external reports.** Public documents should enable readers to make informed judgements about the relevant claims, to the greatest extent possible while balancing the need to protect IP, developer security, and information relevant to national security. The developer should publicly explain the reasons for the redactions, without revealing protected information. (9.4) 

- **Allow external reviewers, evaluators, and auditors to comment on redactions, and to disclose limitations. (9.4)** External reviewers, evaluators, and auditors should be free to publicly: 



   - Describe the agreed scope and duration of the engagement. 

   - Report their overall conclusion in their own words (e.g. that they agree with a claim), even if this conclusion was informed by confidential information. 

   - Report whether redacted information was important to the overall conclusion (and where possible, describe the nature of such redactions) or say where they disagree with developers’ reasoning for redactions. 

   - Report whether limitations on access or time, or other restrictions, may have impacted their conclusions (and where possible, describe the nature of such restrictions). 

- **Give adequate access to external evaluators and auditors in embedded** 

**engagements.** External evaluators and auditors should have the access necessary to conduct a high-quality assessment. Staff with information relevant to the engagement should have the right to speak directly to the evaluator or auditor. The reports should state whether access was sufficient for the assessment. Note that before beginning the engagement, it may not yet be clear what access is relevant, and providing broader access is likely to produce better results. (9.2) Access may include (but is not limited to): 



- Internal documentation, 

- Interviews with relevant staff, 

- Code and configuration for relevant systems, 

- Logs and transcripts (subject to privacy and legal constraints), 

- Access to query relevant AI models, ideally together with tooling to enable elicitation (such as RL, fine-tuning and prompt optimisation), 

- Frontier AI assistance for conducting experiments and analysis, 

- Environments for conducting red-teaming (such as a copy of the production monitoring system that red-teamers can test for vulnerabilities). 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

48 

Claim 9: Independent verification and transparency 

**Select external reviewers, evaluators and auditors with the necessary expertise.** External parties should have the experience and expertise necessary to do a meaningful review, evaluation or audit. This is particularly important in cases where significant details are likely to need to be redacted, since the public must rely on trust in the reviewers’ judgement. (9.3) 

**Ensure independence of external reviewers, evaluators and auditors.** Identify and manage conflicts of interest at both organisational and individual levels, and disclose any that remain. Auditors’ remuneration should not depend on their findings, and individuals with a financial stake in the developer should recuse [themselves. Developers should follow the AI Evaluator Forum’s minimum operating](https://aievaluatorforum.org/initiatives/minimum-operating-conditions) [conditions (AEF-1) where they apply. (9.3)](https://aievaluatorforum.org/initiatives/minimum-operating-conditions) 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

49 

Future work 

## Future work 

While we have tried to provide best practices that we believe would raise the bar for AI system monitoring effectiveness, evidence and transparency, in many places we have not been able to list practices that we are confident would be sufficient to evidence the sub-claims and central claim. Many aspects of monitoring are areas of active research, and we do not believe anyone today knows the definitive answer. 

In this section we highlight some areas for future work and future research that we believe deserve special attention. 

### **Coalitions and multi-agent systems** 

- When many instances of an AI agent or different AI agents work together in parallel, either as a deliberate “swarm”, or emergent cooperation, monitoring becomes harder. Limited context windows can make it no longer feasible for a monitor to use a single instance of an AI model to analyse behaviour. 

- Some monitoring systems monitor each agent separately, including monitoring communication to and from the agent. However there are novel evasion techniques against such monitors. For example one agent composing a malicious script but not running it, then arranging for a second agent to run the script without knowing the contents. There is active research on whether this approach can scale, and how the offence-defence balance differs from single agent monitoring. 

- Other monitoring systems use “agentic” monitoring, where the monitor is itself an agent with the ability to call tools that give it access to transcripts and logs from many agents. Effectiveness and best practices for building agentic monitoring are also an active area of research. 

### **Diffuse and low-incrimination threats** 

- Monitoring is most effective against “high-incrimination” threats – unambiguously harmful actions that the developers do not want AI systems to ever take. Monitoring is harder against diffuse threats where individual actions seem unremarkable but combine to cause harm, and low-incrimination actions, such as deliberate selective underperformance, which are hard to distinguish from benign behaviour. 

- Agentic monitoring is likely to be helpful against diffuse threats, since agentic monitors can analyse patterns of behaviour across many transcripts. However more work is needed to understand what sort of threats can be effectively detected. 

- White-box methods, such as probes, may be effective against low-incrimination threats, since in principle they might be able to detect the reason an AI system took a particular action (i.e. did the AI system intend to cause harm). Even if the actions 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

50 

Future work 

an AI system takes are not incriminating, the AI system’s reasoning could be incriminating if we can understand it well enough. 

### **Best practices for elicitation** 

- When doing capability evaluations, it is crucial to elicit the maximum performance possible from the AI system being tested, as discussed in _Claim 8: Assessment robustness against adversarial AI_ – in particular this mitigates the risk of an AI system selectively underperforming (“sandbagging”) on the evaluation. The aim is to elicit the “latent” performance of the model – though this is hard to define precisely, and the correct definition may vary depending on the situation. 

- Training-based techniques such as supervised fine-tuning (SFT) or reinforcement learning (RL) may be effective at eliciting performance even from a sandbagging model. However appropriate data for SFT often does not exist, and in principle a strategic AI model could interfere with RL through techniques such as exploration hacking. Moreover training-based elicitation modifies the model, and so may result in capabilities higher than those “latent” in the original model. 

- Prompt-based elicitation is more commonly used, but may not be able to elicit full capabilities from sandbagging models. On the other hand, in some situations prompt-based elicitation may also elicit unrealistically high evaluation results that are not representative of the model in normal use. 

- There are also more experimental ideas for at least detecting if an AI model is sandbagging, such as running consistency checks on performance across different domains, or making use of white-box methods such as probes. 

### **Human sabotage and insiders** 

- In this document we have considered human sabotage, by internal or external attackers, to be out of scope. However it is important to consider how risks from human and AI adversaries interact – for example, would it be advantageous to an adversary to disable monitoring systems? Developers should also consider the risk of an AI system persuading human employees to assist it. 

### **Evaluation awareness and propensity evaluations** 

- Propensity evaluations measure an AI system’s tendency to make certain decisions in a realistic environment. Their results are frequently confounded by AI systems being capable of distinguishing that they are in an evaluation – this is known as evaluation awareness. Evaluation aware AI systems often behave in the way that they expect the evaluation is looking for, and so the evaluation fails to measure real-world behaviour. 

- Avoiding evaluation awareness is a significant open problem. There are two main approaches to reduce evaluation awareness: either make evaluations more realistic 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

51 

Future work 

so that AI systems cannot distinguish them from deployment, or modify the AI systems to prevent them detecting or acting on the fact that they are in evaluation, for example, steering against evaluation awareness. However currently neither approach is fully effective. 

- This is particularly difficult in cases where the developer does not have access to the “real” non-evaluation distribution. For example, when testing monitor recall, the developer may not have any examples of the AI system actually attempting to cause severe harm during deployment, so it is hard to show that the monitor performs the same in evaluation and deployment. 

### **Predicting the effect of architecture and training on monitorability** 

- As described in _Claim 7: Keeping future AI systems monitorable_ , developers should take care to ensure effective monitoring during training and evaluation of novel AI systems. Ideally AI systems could be designed from the ground up in a way that ensures monitorability. Unfortunately, it is not yet fully understood how model architecture and training affect monitorability of the final model, and so it is not yet possible to accurately predict the monitorability properties of a new model before training starts. 

### **Avoiding optimisation pressure against monitorability** 

- Monitoring against all available surfaces can be a developer’s best tool for identifying undesirable AI behaviour, such as reward hacking during training or misalignment in internal deployment. However, if a developer acts to remove behaviour detected by monitoring, this can risk applying optimisation pressure selectively reinforcing an AI system’s ability to carry out undesirable behaviour while evading monitoring. 

- Be aware of subtle effects that might apply inadvertent optimisation pressure: for example if a developer uses a synchronous monitor during RL where latency is higher for more concerning behaviour, this may downweight RL rollouts in a way that is correlated with the degree of visible evidence of misalignment. 

- We are not sure exactly how best to balance these considerations, and the effects of different training interventions are not fully understood. In general, it is best practice to identify root causes for undesirable behaviour and fix issues as broadly as possible. For example this might involve improving robustness across all RL environments, rather than discounting reward for RL episodes where monitoring detected reward hacking. Infrequent interventions are likely to result in much less optimisation pressure than frequent interventions, and the frequency of intervention should be tracked, with a maximum acceptable frequency agreed in advance. 

- Consider implementing held-out monitoring techniques which never influence training, and are decorrelated (i.e. which do not degrade even if the primary monitor 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

52 

Future work 

is accidentally trained-against), for example using linear probes or more advanced white-box techniques. Compare the held-out techniques with the primary monitoring techniques over training to look for effects of potential residual optimisation or selection pressure against monitoring. 

### **External deployment** 

- This document only considers monitoring for AI system use within a frontier AI developer’s organisation. However, monitoring is a valuable method for reducing risks associated with externally deployed AI systems, much the same as it is valuable for internal deployments. 

- We believe it is best practice for frontier AI developers to at minimum either (a) provide monitoring solutions appropriate to the use case of external parties (such as customers and external evaluators), or (b) provide sufficient access and guidance to facilitate effective monitoring by external parties, proportionate to the capabilities and potential risks posed by an AI system. 

- External deployments have many different considerations from internal deployments. Externally deployed systems are often equipped with classifiers to block misuse, which may limit the ability of such systems to cause harm through e.g. cyber offence. Different threat models apply externally: external deployments of AI systems do not have access to key systems and resources held by the AI developer such as the AI system’s own model weights, but may be given access to other critical systems and resources by end users. Developers may be limited in their ability to monitor external deployments due to legal agreements such as zero data retention. 

- Developing processes for assurance that external use of AI systems will not cause harm is left to future work. 

### **Dedicated monitor models** 

- Some researchers suggest that a promising approach to monitoring is to train dedicated monitor models, which will be highly capable at flagging violations while being unlikely to collude with the AI system. 

- However other researchers suggest that dedicated monitor models run a risk of overfitting to their training data, which by necessity consists of synthetic attacks and attacks that have been seen before, and may generalise poorly to novel attacks that may arise in the future. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

53 

Appendix: Breaking down the central claim 

## Appendix: Breaking down the central claim 

In this section we break down what we mean by the central claim, and in doing so illustrate the high-level principles that guided us in writing these best practices. 

AI systems are monitored effectively: unsanctioned AI activity would be detected and the organisation would intervene before severe harm occurs, with very high probability, even if AI systems were to take steps to avoid detection. 

**“severe harm”:** In this document we do not define the level of harm that qualifies as “severe”. Instead, we focus on the principle that **developers should clearly define the level of harm that they consider to be severe, and communicate this publicly** . This definition should adhere to relevant legislation. Following precedent from existing legislation and safety frameworks, “severe” could mean harm on the scale of loss of life or serious injury, or very large-scale property damage. 

**“very high probability”:** It is impossible to guarantee that all harms can be prevented; instead the probability of preventing severe harm should be increased to a high level commensurate with the degree of harm. **Frontier AI developers should clearly communicate their best estimate of the risk that the organisation will fail to detect or intervene on harmful unsanctioned activity.** We acknowledge that such estimates may be highly uncertain, or rely in places on expert judgement. However it remains best practice for developers to give quantitative estimates, or quantitative ranges, to enable external parties to make meaningful judgements. Qualitative terms (e.g. “highly unlikely”) should be defined on a quantitative yardstick. 

**“even if AI systems were to take steps to avoid detection”:** It is best practice to **build monitoring that is robust to AI systems that act adversarially to evade monitoring and cause harm** , rather than rely on a system’s propensity to behave well or be easily monitored. This is because current methods for evaluating alignment or propensities of AI systems are too immature to provide a high level of assurance about the behaviour of frontier AI systems, and this approach allows alignment to provide a second redundant layer of defence. We recommend treating AI systems as potential _insider threats_ – analogous to human insider threat cybersecurity. This includes considering the risk of threats from AI systems used as monitors, as well as the potential for collusion between multiple AI instances. Other kinds of failure modes not involving AI systems explicitly trying to avoid detection should also be rigorously assessed. 

UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems 

54
