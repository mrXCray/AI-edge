[Original](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e162c7ab68174a9b1_Technical_Best_Practice_for_Risk_Documentation_of_High_Stakes_Frontier_AI_Activities.pdf) · [PDF](aisi-bp-risk.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

Version 1.0 · Published for discussion · 10 December 2026 

Contents 

# Contents 

|Introduction<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>03|
|---|---|
|Overview of principles and best practices<br>. . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>05|
|Definitions<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>07|
|Principle 1: Gating policy<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>09|
|Principle 2: Accurate assessment<br>. . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>12|
|Principle 3: Review<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>15|
|Principle 4: Accountable acceptance<br>. . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>17|
|Principle 5: Pause conditions<br>. . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>18|
|Principle 6: External auditing<br>. . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>20|
|Principle 7: Transparency<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>22|



UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

02 

Introduction 

# Introduction 

This voluntary technical best practice published by the UK AI Security Institute sets out best practice for risk documentation of high-stakes frontier AI activities. It is designed to [support the White House Accord on Super Intelligence. To that end, the best practice](https://www.presidency.ucsb.edu/documents/white-house-accord-super-intelligence) asks developers to make clear claims about safety, support them with independently verified evidence, and share them with home governments and the public. This first version is published for discussion with frontier AI developers, government partners and independent experts. We welcome further input on how to make the practices as effective as possible at reducing risk while keeping them feasible to implement, proportionate to the risks and no more burdensome than necessary. 

This technical best practice supports several key components of the White House Accord on Super Intelligence. The Accord states that companies should have “robust internal processes and controls to ensure that their technology behaves as intended”. It outlines a four-layer model, covering implementation, internal oversight, external oversight, and board-level oversight. This best practice provides a framework for implementing this four-layer model by producing structured risk documentation with internal, external, and board oversight. It also proposes transparency measures to build trust with the public. 

It is already common industry practice to produce and publish risk documentation alongside external deployment. However, frontier AI developers increasingly carry out internal activities that could pose severe risks, such as training and evaluating AI systems highly capable in domains like offensive cybersecurity. Therefore, this best practice seeks to expand this practice to internal high-stakes activities. This aligns with [existing guidance and regulation, such as the Key Practices for Incident Readiness and](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Response in Super Intelligence Training and Evaluation written by NIST CAISSI, NSA](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) SISC and CISA, which propose that developers “Draft structured risk assessments [before starting training runs, evaluations, or deployments”, and California’s SB-53,](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB53) which requires developers to publish periodic summaries of risk assessment from internal use. This is also intended to contribute to wider ongoing best practice [development, such as INCITS’ upcoming standards on frontier AI risk management.](https://www.ansi.org/standards-news/all-news/6-16-26-help-shape-standards-for-frontier-ai-risk-management) 

While conducting risk assessments for individual activities is one important component of risk management, it is not necessarily a complete solution. Risk assessments are fallible – time constraints, methodological uncertainty, and organisational constraints mean that they cannot guarantee that risk stays within the developer’s stated risk tolerance. For this reason, we intend this standard to be complementary with other approaches to managing frontier AI risk, such as measures to track and manage the pace of progress (see UK AISI’s Technical Best Practice for Transparency into AI R&D Automation). 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

03 

Introduction 

**Scope.** These best practices concern a developer’s own risk management around the decision to start or resume a high-stakes internal activity. They do not cover: 

- **How to assess risk.** This best practice does not prescribe methods for threat modelling, evaluating and quantifying risk. 

- **What level of risk is acceptable.** This best practice does not set a threshold of risk or a standard of evidence. Instead, the developer is asked to set, follow, and disclose the level of risk it accepts, and to judge whether its evidence is sufficient. 

- **Which safety and security measures to use.** This best practice does not specify which measures should be used to ensure safety and security. Instead, risk documentation should assess whether the measures in place are adequate. UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems provides further detail on one specific safety measure, as do other best practice documents such as [the Key Practices for Incident Readiness and Response in Super Intelligence](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Training and Evaluation written by NIST CAISSI, NSA SISC and CISA.](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) 

- **Other risk-relevant documentation,** including reporting on frontier AI capabilities or control incidents. UK AISI’s Technical Best Practice for Transparency into AI R&D Automation covers documentation of AI R&D automation. 

- **The involvement of other parties with relevant authority.** These practices do not address whether or how such parties should be involved in a developer’s decisions, beyond discussion of Transparency in Principle 7: Transparency. 

- **External deployments.** Additional consideration may be needed as to how to handle external deployments whilst respecting obligations to protect privacy and other considerations. 

This best practice covers only the following subset of risks from high-stakes internal activities: 

1. Risks from **unintended behaviour of AI systems** as opposed to human misuse. 

2. Risks of **severe harm** , or risks of **materially undermining the ability of the developer or others to detect and prevent severe harm.** 

In this document, ‘should’ indicates what we consider best practice. All practices in this document are to be applied subject to applicable law (including privacy, employment and competition law), and to security, legal privilege, intellectual property, customer and third-party confidentiality and other contractual obligations, and ongoing investigations. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

04 

Overview of principles and best practices 

# Overview of principles and best practices 

We outline principles and practices that frontier AI developers can adopt to support and verify the central claim: 

High-stakes activities proceed only when their residual risk has been accurately assessed, independently reviewed, and accepted by an accountable person, and are paused and reassessed when the basis for that acceptance no longer holds. 

We organise this document by outlining a set of principles by which the developer can support the central claim, illustrated in Figure 1. Principles 1 through 5 cover the key stages of the risk documentation lifecycle. Principles 6 and 7 cover principles that should apply throughout the lifecycle. 



<!-- Start of picture text -->
Before the activity starts While it runs<br>1 2 3 4 5<br>Accurate Accountable<br>Gating policy assessment Review acceptance Pause conditions<br>Define the activities Produce risk Commission internal Obtain sign-off from Pause activities if<br>AI that require risk documentation that and external reviewers an empowered, named, the risk assessment is<br>documentation and accurately assesses to assess the risk accountable person materially undermined<br>Proposed classify individual residual risk documentation High-stakes<br>activity activities accordingly activities<br>proceed only<br>with approved<br>risk<br>documentation<br>If the risk assessment is materially undermined: Pause and reassess risk<br>6 External auditing<br>Commission external auditors to continually check that these practices are followed<br>7 Transparency<br>Give home governments and the public visibility into risk management practices and key individual decisions<br><!-- End of picture text -->

**Figure 1:** The supporting Principles 1–7 used to organise this document. 

Risk documentation lifecycle principles: 

1. **Principle 1: Gating policy:** No high-stakes activity proceeds without current risk documentation and approval. 

2. **Principle 2: Accurate assessment:** Risk documentation is clear, comprehensive, accurate, auditable and clearly states an assessment of residual risk. 

3. **Principle 3: Review:** Independent reviewers assess the accuracy of the risk assessment before a high-stakes activity proceeds. 

4. **Principle 4: Accountable acceptance:** Named, empowered risk owners approve high-stakes activities, with board-level oversight. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

05 

Overview of principles and best practices 

5. **Principle 5: Pause conditions:** High-stakes activities are paused and reassessed if the risk assessment is materially undermined. 

Verification and transparency principles: 

6. **Principle 6: External auditing:** Independent auditors continuously assess the developer’s risk management practices. 

7. **Principle 7: Transparency:** Home governments and the public have visibility into key decisions and risk management practices. 

These principles have several motivating ideas. First, risk documentation should be produced frequently and tied to critical decisions, to capture a fast-moving risk landscape. Second, claims about risk should be evidence-backed and convincing to people who did not produce them, as is standard in safety-critical industries and in scientific review. Finally, independent review and transparency measures can lend credence to the weight of evidence, quality of risk documentation and adherence to best practice process. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

06 

Definitions 

# Definitions 

|**Affordances**|The tools and permissions available to an instance of an AI<br>system, governing the scope of actions it can take.|
|---|---|
|**AI system**|A system consisting of one or more AI models together with<br>surrounding scaffolding software. We particularly focus on<br>agentic AI systems: AI systems that can interact with an<br>environment, receive information, and autonomously execute<br>actions in service of a specified goal. Agentic AI systems<br>typically consist of at least one generative AI model and<br>scaffolding software that equips it with tools to take a range of<br>discretionary actions. Such systems may contain multiple<br>sub-agents with software that orchestrates their interactions.<br>(Based on the definition from theKey Practices for Incident<br>Readiness and Response in Super Intelligence Training and<br>Evaluationwritten by NIST CAISSI, NSA SISC and CISA.)|
|**External reviewer/**<br>**evaluator/auditor**|We distinguish between three types of external involvement.<br>Each role can be filled by a third-party organisation or a<br>government entity.<br>**External reviewer.**External reviewers assess specific<br>safety- or security-relevant claims made by a developer, by<br>assessing evidence produced by the developer.<br>**External evaluator.**External evaluators assess specific<br>safety- or security-relevant claims made by a developer, by<br>generating their own novel evidence.<br>**External auditor.**External auditors check if a developer is<br>following these best practices. This may cover both<br>procedural compliance (is the developer following best<br>practice processes?) and substantive compliance (where<br>best practices require judgement calls, is the developer<br>making judgements that would be considered reasonable<br>by experts in the field?).|



**Frontier AI developer** An organisation developing highly capable general-purpose AI models that can perform a wide variety of tasks, and match or exceed the capabilities present in today’s most advanced models. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

07 

Definitions 

|**High-stakes activity**|The development, storage, or internal use of an AI system<br>where that activity could materially contribute to severe harm,<br>or could materially undermine the ability of the developer or<br>others to prevent or respond to severe harm, due to unintended<br>behaviour by the AI system.|
|---|---|
|**Home governments**|The relevant governments of the jurisdiction where the<br>developer is based.|
|**Internal deployment**|Making an AI system available for use within the developer’s<br>own organisation, from small-scale pilots to widespread<br>employee use.|
|**Model organism**|An AI model that has been trained to exhibit a certain (usually<br>undesirable) behaviour. Often a red team will build model<br>organisms with hidden behaviours in order to test whether a<br>safety technique can detect these behaviours.|
|**Reassessment**<br>**conditions**|Conditions or observations that could materially undermine the<br>risk documentation, triggering reassessment.|
|**Risk documentation**|A written record of a structured risk assessment for an activity<br>or class of activities, which makes claims and provides<br>supporting evidence as set out in_Principle 2: Accurate_<br>_assessment_.|
|**Risk owner**|The named senior employee accountable for accepting the risk<br>of a high-stakes activity (_Principle 4: Accountable acceptance_).|
|**Severe harm**|In this document we do not define the level of harm that<br>qualifies as “severe”. Instead, we focus on the principle that<br>developers should clearly define the level of harm that they<br>consider to be severe, and communicate this publicly. This<br>definition should adhere to relevant legislation. Following<br>precedent from existing legislation and safety frameworks,<br>“severe” could mean harm on the scale of loss of life or serious<br>injury, or very large-scale property damage.|



UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

08 

Principle 1: Gating policy 

# Principle 1 Gating policy 

No high-stakes activity proceeds without current risk documentation and approval. 

High-stakes activities should be gated on producing and approving risk documentation. To operationalise this high-level principle, developers need a policy defining which activities they consider high-stakes and processes for classifying individual activities. 

## **It is best practice to:** 

1. **Maintain an organisation-wide risk documentation policy.** This policy should specify the activities the developer considers high-stakes, and which therefore require risk documentation and approval. Developers should consider including at least the following activities: 

   - a. **Training runs** that are expected to advance the frontier of AI capabilities, or that train AI models at the current frontier of capabilities with significantly reduced safety properties (e.g. architectures which allow models to do more reasoning without outputting tokens). Risks could come from both the training run itself, and from trained models getting leaked, stolen or compromised. 

   - b. **Internal deployment** of frontier AI systems, particularly systems that can execute real tool calls. This covers widespread internal deployment for day-to-day employee use, internal evaluations and small-scale pilot deployments ahead of it. 

   - c. **High-stakes research** , including substantial automated AI R&D projects, evaluations or red-teaming with frontier models (e.g. prompting frontier models to escape sandboxes), and development of large-scale model organisms. 

   - d. **Any other activity** that would be reasonably expected to materially contribute to severe harm, or could materially undermine the ability of the developer or others to prevent or respond to severe harm, due to unintended behaviour by the AI system. 

2. **Group classes of activities for shared risk documentation where similar arguments or evidence apply.** Developers can use the following methods to reduce the documentation burden: 

   - a. **Risk documentation can cover a class of activities rather than a single individual activity.** A class of activities sharing risk documentation should be homogeneous with respect to the key risk-relevant properties (such as model capabilities or monitorability) and mitigation requirements. 

   - b. **Risk documentation can cover future activities, conditional on obtaining certain evidence.** For example, risk documentation can scope in future models 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

09 

Principle 1: Gating policy 

conditional on obtaining certain evidence about their capabilities or safeguard effectiveness, as assessed by the risk owner specified in _Principle 4: Accountable acceptance._ The standard of evidence may need to be higher for future models than current models; for example, if a future model is more capable, more adversarial evaluations may be necessary. 

   - c. **Risk documentation can reuse arguments and evidence from previous documentation where they remain applicable.** The risk documentation should clearly and precisely reference the relevant arguments and evidence, and state any limitations on how well they apply to the new class of activities. 

3. **Tier classes of activities by reasonable judgement of prior risk, and scale effort proportionally.** While all high-stakes activities have the potential to contribute to severe risk, warranting further risk assessment, some high-stakes activities have higher risk potential than others, i.e. they are predictably more likely to contribute to severe risk. Such activities may warrant more rigorous risk documentation and thorough scrutiny. High-stakes activities can therefore be sorted into ‘risk potential’ tiers. These tiers should be based on properties that set a strong prior likelihood on the potential for risk, such as model capabilities or access to tools. Developers should clearly state the requirements for each tier in terms of depth of risk documentation and external review. Below is an illustrative set of tiers, though developers should specify their own tiers and requirements per tier: 

   - a. **Tier 0: Low risk potential.** A lower level of risk documentation and evidence may be appropriate for some classes of activities. Examples may include internal deployment of a model with capabilities significantly below the frontier, or models without access to tools. 

   - b. **Tier 1: Medium risk potential.** An intermediate level of risk documentation and evidence may be appropriate for some classes of activities. Examples may include pilot deployment of minimally tested frontier models in high-security environments, or internal deployment of well-tested frontier models with only somewhat greater capabilities than existing models deployed in similar circumstances. 

   - c. **Tier 2: High risk potential.** The highest level of risk documentation and evidence may be appropriate for some classes of activities. Examples may include training runs that are expected to advance the frontier of AI capabilities, or internal deployment of frontier AI systems that significantly contribute to AI R&D activity (see UK AISI’s Technical Best Practice for Transparency into AI R&D Automation). 

4. **Continuously review and update the risk documentation policy on high-stakes activities.** The policy should be approved by an independent committee of the board of directors, or an equivalent independent governance body. The developer should review it at a regular cadence, update it when new kinds of activity or new evidence about risk emerge, and record each change and the reason for it. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

10 

Principle 1: Gating policy 

5. **Keep a register of individual high-stakes activities.** The activity register should record each in-scope activity, the assigned class and the tier of that class, along with the relevant approved risk documentation. 

6. **Enforce approval through technical controls.** Where possible, infrastructure should prevent an in-scope activity from starting until its approval is recorded and automated checks confirm that the required mitigations are in place. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

11 

Principle 2: Accurate assessment 

# Principle 2 Accurate assessment 

Risk documentation is clear, comprehensive, accurate, auditable and clearly states an assessment of residual risk. 

Risk documentation should provide a written record of the risk assessment. It should contain a clear statement of risk to facilitate an informed decision, and cover all supporting arguments and evidence clearly and accurately. It should provide enough detail for the risk owner ( _Principle 4: Accountable acceptance)_ and reviewers ( _Principle 3: Review)_ to understand and assess the arguments and evidence. 

## **It is best practice to:** 

1. **Clearly state the scope of activities covered by the risk assessment.** This includes the type of tasks, user base, class of models, model affordances, the harnesses or deployment configurations involved (including multi-agent set-ups), required safeguards or mitigations, and the scale of the activity, including the compute used. 

2. **Specify the outcomes that qualify as or could lead to severe harm.** Consider the affordances available to each AI system during the activity, and how unintended behaviour could lead to harm. Include outcomes that would undermine the developer’s continuing ability to detect, prevent, or respond to such harm. Include the risk of theft, leak, or compromise of frontier AI models. Consider risks resulting from novel or exploratory activities. For example, multi-agent training may increase the risk of multi-agent failures not previously observed with single-agent training. While it is not possible to guarantee that every possible outcome has been considered, threat modelling should be sufficiently thorough that the residual risk of severe harm from unmodelled outcomes is acceptably low. 

3. **Clearly state how mitigations reduce the level of residual risk.** State which mitigations should be present and effective for the activity to proceed and describe or cite relevant evidence of their effectiveness. The developer should also note planned remedial actions if mitigations fail (such as shutting down or quarantining models) and cite evidence of their efficacy. 

4. **Clearly state the risk of coverage gaps, misconfiguration, and non-adherence.** Consider the risk that the AI system is used without the intended safeguards or with additional affordances. Describe relevant organisational procedures and supporting evidence that reduce such risks. 

5. **Structure the documentation around claims that the developer wishes to support, starting with a top-level claim about the level of residual risk.** The top-level claim should state the level of risk that remains once mitigations are in place. The top-level claim may be supported by supporting verifiable claims. Claims should be 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

12 

Principle 2: Accurate assessment 

as falsifiable, precise and concrete as possible. For example, see the claims in UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems. 

6. **Clearly outline the evidence for each claim.** Provide enough detail that the relevant audience can understand and assess the strength of the evidence, and make cited evidence easy to locate. Explain how the evidence supports the claim, including what results would have failed to support it. Report results that cut against the claim as well as those that support it. Where possible, rest claims on substantial failed attempts to falsify them. 

7. **Include evidence from external evaluators.** As discussed in UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems, many risk-relevant claims are well supported via engagement with external reviewers, evaluators or auditors. Some kinds of claims are best supported by evidence from particular kinds of external engagements: 

   - a. **Claims about the sufficiency of risk modelling** may be supported by external review of risk modelling. Embedded external evaluators conducting red-teaming may be able to identify missed routes to harm. 

   - b. **Claims about which internal infrastructure is in place** (e.g. whether required safeguards are in place for all in-scope activities) may be evidenced via use of external auditors who are embedded or otherwise have the ability to inspect relevant infrastructure. 

   - c. **Claims about properties of specific models or safeguards** may be evidenced via external evaluations conducted with access to those models or safeguards via a secure API. External evaluators may need deeper access where the relevant models, safeguards or information cannot be practically or securely accessed externally. 

8. **Clearly state the limitations of the evidence for each claim.** State reasons the evidence could be incomplete, inaccurate or fail to generalise to the activity in question, for example if evidence was gathered in a different setting to the activity or on a model that could tell it was being tested. Consider limitations of the overall evidence gathering process, for example time pressure or methods with little track record. State where AI systems were used to produce or analyse the evidence, or to write the risk documentation. 

9. **Consider the full spectrum of in-scope activities.** Where risk documentation covers a class of activities (rather than an individual activity), consider if the evidence applies to all relevant combinations and edge cases. For example, if a risk assessment covers a range of models, consider if the safeguards are equally effective across the various levels of capability, controllability, and alignment. 

10. **Include reassessment conditions.** The risk documentation should state conditions or observations that could materially undermine the risk documentation, and what the developer will do if they are met (see _Principle 5: Pause conditions_ for practices 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

13 

Principle 2: Accurate assessment 

around observing reassessment conditions). This should include incidents involving the AI system; evidence against key assumptions; novel evidence regarding safeguard effectiveness or model capabilities, controllability, and alignment; or evidence that the risk assessment process itself was flawed (e.g. serious misalignment in an AI model used to run or analyse experiments). 

11. **Ensure clear ownership of accuracy.** A named senior employee should attest to the comprehensiveness and accuracy of the risk documentation and communicate any qualifications. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

14 

Principle 3: Review 

# Principle 3 Review 

Independent reviewers assess the accuracy of the risk assessment before a high-stakes activity proceeds. 

Risk documentation should be reviewed before the decision to proceed. Review examines if the claims in the risk documentation are supported by the arguments and evidence, providing independent scrutiny which should inform the decisions of risk owners. 

## **It is best practice to:** 

1. **Commission internal review of new or materially changed risk documentation.** Risk documentation should be reviewed and challenged by a different employee or group than the main employee or group who produced the risk documentation. The internal reviewers should have the skills, knowledge, and access necessary to produce a high-quality review. They should not report to the team proposing the activity under consideration and should share their review directly with the risk owner. The review(s) should be provided in writing, before the decision to proceed with an activity. 

2. **Commission external review of new or materially changed risk documentation for higher tiers of risk.** For higher tiers of risk, as specified by the developer, risk documentation should be reviewed and challenged by external reviewers. They should assess if the developer’s overall conclusion is supported by the evidence, and if the strength of evidence for each claim is accurately assessed. They should also assess whether the documentation leaves any significant source of risk unaddressed, whether its assumptions and reassessment conditions are reasonable, and whether it follows _Principle 2: Accurate assessment_ . They may use information outside the risk documentation to inform their review. The review(s) should be provided in writing, before the decision to proceed with an activity. This review is advisory; the reviewer does not have veto rights over approvals, and the review does not constitute regulatory approval. 

3. **Give internal and external reviewers sufficient time and access to conduct a high-quality review.** Reviewers should be given enough time to conduct a thorough analysis of the risk documentation, as proportional to the risk tier. Giving reviewers early access to draft risk documentation can be useful. Reviewers should be able to interview relevant employees to better understand evidence, argument and practice relevant to the risk assessment. 

4. **Ensure independence of external reviewers.** Identify and manage conflicts of interest at both organisational and individual levels, and disclose any that remain. Reviewers’ remuneration should not depend on their findings, and individuals with a 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

15 

Principle 3: Review 

financial stake in the developer should recuse themselves. Developers should follow [the AI Evaluator Forum’s minimum operating conditions (AEF-1) where they apply.](https://aievaluatorforum.org/initiatives/minimum-operating-conditions) 

5. **Select external reviewers with the necessary expertise.** External reviewers should have the experience and expertise necessary to do a meaningful review. Developers should seek review from home government bodies when the risk is large enough to bear on national security or public safety, or when assessing the risk requires expertise or information held only by the government. Different reviewers could be used to review different components of the documentation, such as if it touches upon multiple domain areas (e.g. cybersecurity vs. misalignment), though at least one reviewer should assess the top-level claim. 

6. **Ensure appropriate security.** External reviewers should, where appropriate, implement suitable security measures, personnel vetting, and provisions such as NDAs to protect sensitive IP and information relevant to national security. These [conditions follow the AI Evaluator Forum’s minimum operating conditions (AEF-1),](https://aievaluatorforum.org/initiatives/minimum-operating-conditions) which developers should meet where they apply. 

7. **Document and address concerns raised via review.** If reviewers raise substantial concerns, the concerns should either be addressed, or the risk owner should receive an explanation for why said concern was not addressed. This should happen before the decision. Where concerns are addressed, the reviewer should be consulted on the sufficiency of those actions, and their views should be shared with the risk owner. Where concerns are not addressed, this should be clearly flagged to the risk owner. The reviewer should be permitted to raise unresolved concerns to the risk owner and/or board directly. 

8. **Share risk documentation with internal employees.** To secure wider technical input and increase transparency, risk documentation should be shared with a broad set of employees. This documentation should be redacted minimally as needed to protect IP, privileged material, internal security, and information relevant to national security. This need not happen before the decision to proceed. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

16 

Principle 4: Accountable acceptance 

Principle 4 Accountable acceptance Named, empowered risk owners approve high-stakes activities, with board-level oversight. 

Risk owners should be named, so that decisions are not made ad hoc; and empowered to refuse or attach conditions, so that approval is not a formality. Board-level oversight sets the developer’s risk tolerance and provides a check on the risk management process. 

## **It is best practice to:** 

1. **Ensure clear ownership of risk acceptance.** A named senior employee should sign off on the decision to proceed with the high-stakes activity, regardless of risk tier. They should have the authority to refuse, to attach conditions, or to require changes to the activity or further evidence before deciding. The activity should not start until those changes have been made and that evidence has been collected and reviewed under _Principle 3: Review_ . Developers may name different risk owners for different classes of activity. 

2. **Give the risk owner what they need to make a decision.** They should be provided with the comprehensive risk documentation, comments from internal reviewers and any external reviewers, and a concise summary of any key disagreements. They should be given reasonable time to review them before making a decision. 

3. **Ensure individual activities are classified correctly.** Where risk documentation covers a class of activities, the risk owner should be accountable for ensuring that: 

   - a. Individual activities are assigned to the appropriate class of activity. 

   - b. Classes of activity are assigned to an appropriate risk tier. 

   - c. A reasonable record is kept of how these decisions were made. 

4. **Provide oversight at board level.** An independent committee of the board of directors, or an equivalent independent governance body, should oversee the procedural and substantive implementation of these best practices, including overseeing risk owner approval decisions. It should set the developer’s risk tolerance (the level of risk the developer is willing to accept). It should also have access to all risk documentation, internal and external reviewers’ comments and decisions. For higher risk tiers, risk documentation should be shared with the board before the activity goes ahead. 

5. **Record the decision.** Record in the activity register the decision, the reasons for it, the level of risk accepted, and any conditions attached. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

17 

Principle 5: Pause conditions 

# Principle 5 Pause conditions 

High-stakes activities are paused and reassessed if the risk assessment is materially undermined. 

Novel information could materially undermine claims made in risk documentation or otherwise significantly change the risk landscape. Therefore it is essential that decisions about risk have conditions under which they must be reassessed. 

## **It is best practice to:** 

1. **Continuously monitor if reassessment conditions are met.** As noted in _Principle 2: Accurate assessment_ , risk documentation should state conditions or observations that could materially undermine the risk assessment. The frontier AI developer should continuously monitor if those conditions are met. For example, a specific team could be assigned responsibility for keeping up with relevant internal and external results that may have bearing on those conditions. 

2. **Assess if the risk assessment has been materially undermined.** If the reassessment conditions are met, or other evidence suggests the risk landscape has significantly changed, the developer should investigate and assess if new evidence materially undermines confidence in the conclusion of the risk assessment. If the developer concludes that the risk assessment has not been materially undermined, this judgement and the reasoning should be recorded and approved by the risk owner. 

3. **Pause all activities within the scope of a risk assessment when the latter is materially undermined.** The activities should be paused until new risk documentation has been produced, following the same best practices in this document. Depending on the severity of the update to the risk landscape, it may be reasonable to implement emergency interim safeguards to prevent disruption, where such disruption could cause immediate risk. In such cases, this judgement and the reasoning should be recorded and approved by the risk owner. 

4. **Pause some or all activities** **_before_ reassessment where proportionate.** Where a [control incident occurs (an “SI control incident” as defined in the Key Practices for](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) [Incident Readiness and Response in Super Intelligence Training and Evaluation](https://www.nist.gov/system/files/documents/2026/10/16/Key_Practices_for_Incident_Readiness_and_Response_in_Super_Intelligence%20_Training_and_Evaluation.pdf) written by NIST CAISSI, NSA SISC and CISA), the developer should stop the affected agents immediately. Depending on the severity or scope of the incident, developers may also need to immediately pause some or all other activities within the scope of the risk assessment, even if the cause of the incident is not yet understood. 

5. **When the risk assessment is materially undermined, update processes.** If a risk assessment is found to have been materially undermined, establish why the process did not catch the problem, check whether other risk documentation shares the 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

18 

Principle 5: Pause conditions 

issue, implement changes to the process to prevent the problem in future, and record what was changed. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

19 

Principle 6: External auditing 

# Principle 6 External auditing 

Independent auditors continuously assess the developer’s risk management practices. 

Frontier AI developers should commission independent audits to provide external confidence that they are operating consistently with these best practices and their own internal policies around producing risk documentation. 

Note: This is a distinct role from the review role under _Principle 3: Review_ : internal and external reviewers inform individual decisions, while auditors check that these practices are being followed. 

## **It is best practice to:** 

1. **Commission external auditors to assess both procedural and substantive compliance.** External auditors should assess if developers are consistently following these best practices, including where they require substantive judgements. This [aligns with common risk management practices such as the Three Lines of Defence](https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf) [Model, in which an independent auditor assesses the adequacy and effectiveness of](https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf) governance and risk management. 

   - a. **Procedural auditing** assesses if the required processes have been followed. Procedural auditing should investigate claims such as: 

      - i. No high-stakes activities proceed without approval; 

      - ii. All required steps for obtaining approval have been followed; 

      - iii. All high-stakes activities are running with the mitigations required; 

      - iv. The developer has shared the required information with the board and external parties in a timely manner. 

   - b. **Substantive auditing** assesses if the developer consistently makes reasonable judgements (by the standards of experts in the field), where such judgements are required by these best practices. This does not necessarily require auditing every individual judgement. Substantive auditing should investigate claims such as: 

      - i. All high-stakes activities are covered by the risk documentation policy and are on the activity register; 

      - ii. Classes of activities covered by the same risk documentation have homogeneous risk-relevant properties and mitigation requirements; 

      - iii. Classes of activities are assigned appropriate risk potential tiers; 

      - iv. Individual activities are correctly classified; 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

20 

Principle 6: External auditing 

   - v. No reassessment conditions have been met without a proportionate reassessment taking place; 

   - vi. Assessments of whether new evidence materially undermines risk documentation are correct; 

   - vii. Proportional precautionary pauses are implemented in response to new evidence; 

   - viii. External reviewers receive sufficient time and access to conduct a high-quality assessment; 

   - ix. Externally shared risk documentation makes balanced redaction decisions. 

2. **Engage auditors on a continuous basis.** Ongoing engagement helps auditors keep up with unexpected changes to the risk landscape, as well as the speed of AI progress and the subsequently large volume of activity to be audited. This follows precedent from other industries, such as resident inspectors in the nuclear industry or bank supervisors in the financial industry. 

3. **Provide auditors with sufficient access to make a high-quality assessment.** Give auditors access to the internal records they need for the audit and allow them to interview relevant staff. Any staff that have information pertinent to the assessment should have the right to speak to the auditor. The auditor’s reports should comment on whether access was sufficient to check compliance with these best practices. 

4. **Ensure auditor independence, expertise, and security.** Auditors should follow the independence measures set out in _Principle 3: Review_ (Practice 4) and the security measures set out in _Principle 3: Review_ (Practice 6). As in _Principle 3: Review_ (Practice 5), auditors should have the necessary expertise, including the technical expertise to conduct substantive auditing as described above. 

5. **Have auditors report at board level.** The external auditor should report directly to the board-level body under _Principle 4: Accountable acceptance_ , and auditor reports should go directly to this body. This body should appoint the external auditor, or delegate the decision to a relevant body. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

21 

Principle 7: Transparency 

# Principle 7 Transparency 

Home governments and the public have visibility into key decisions and risk management practices. 

To facilitate transparency into the risks posed by frontier AI systems, frontier AI developers should give home governments visibility and publish substantial details on risk decisions. 

## **It is best practice to:** 

1. **Give home governments high continuous visibility.** Share key documentation with relevant entities of the developer’s home governments. These entities should implement suitable security measures, personnel vetting, and provisions to protect sensitive IP and information relevant to national security (such as suitable NDAs, exemptions from public transparency legislation, and sharing with a small group on a need-to-know basis). They should receive at least the following in unredacted form: 

   - a. **the risk documentation policy and activity register** under _Principle 1: Gating policy_ , updated at least fortnightly; 

   - b. for higher tiers of risk, **new or materially changed risk documentation and reviewers’ comments** , before the decision where feasible and at most a week after the decision; 

   - c. **auditor reports** under _Principle 6: External auditing_ , within a week of completing each report; 

   - d. notice when risk documentation is found to have been materially undermined and activities are paused as a result, under _Principle 5: Pause conditions_ , within 48 hours. 

2. **Publish key risk documentation.** For higher tiers of risk, as specified by the developer, publish redacted risk documentation and a summary of internal reviewer comments. The redacted risk documentation should still enable readers to make informed judgements about claims in the risk documentation, including the overall level of risk posed by the activity. 

3. **Have the external reviewers and auditors publish a redacted version of their reports.** These should be in the reviewers’ or auditors’ own words, and should include their comments on whether they had sufficient access and time to conduct a high-quality review or audit. External reviewers, evaluators, and auditors should be free to publicly: 

   - a. Describe the agreed scope and duration of the engagement. 

   - b. Report their overall conclusion in their own words (e.g. that they agree with a claim), even if this conclusion was informed by confidential information. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

22 

Principle 7: Transparency 

   - c. Report whether redacted information was important to the overall conclusion (and where possible, describe the nature of such redactions) or say where they disagree with developers’ reasoning for redactions. 

   - d. Report whether limitations on access or time, or other restrictions, may have impacted their conclusions (and where possible, describe the nature of such restrictions). 

4. **Redact proportionally.** The developer should be allowed to redact public documents. Redacted documents should still enable readers to make informed judgements about the relevant risks, to the greatest extent possible while protecting IP, developer security, and information relevant to national security. Redactions should not remove the fact that an activity was approved or paused and the general reason. The developer should publicly explain the reasons for the redactions, without revealing protected information. 

UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities 

23
