[Original](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e77a06ee974ed4f01_Technical_Best_Practice_for_Transparency_into_AI_RD_Automation.pdf) · [PDF](aisi-bp-rd.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# Technical Best Practice for Transparency into AI R&D Automation 

Version 1.0 · Published for discussion · 10 December 2026 

Contents 

## Contents 

|Introduction<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|.<br>03|
|---|---|
|Overview of principles and best practices<br>. . . . . . . . . . . . . . . . . . . . . . . . . . .|.<br>05|
|Definitions<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|.<br>07|
|Principle 1: Transparency into AI R&D automation<br>. . . . . . . . . . . . . . . . . . . . . .|.<br>09|
|Principle 2: Transparency into how a developer manages the risks from AI R&D<br>automation<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|.<br>13|
|Principle 3: External auditing<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|.<br>15|



UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

02 

Introduction 

## Introduction 

This voluntary technical best practice published by the UK AI Security Institute sets out best practice for transparency into AI research and development (AI R&D) automation. It [is designed to support the White House Accord on Super Intelligence. To that end, the](https://www.presidency.ucsb.edu/documents/white-house-accord-super-intelligence) best practice asks developers to make clear claims about safety, support them with independently verified evidence, and share them with home governments and the public. This first version is published for discussion with frontier AI developers, government partners and independent experts. We welcome further input on how to make the practices as effective as possible at reducing risk while keeping them feasible to implement, proportionate to the risks and no more burdensome than necessary. 

This technical best practice specifically supports the White House Accord’s commitment, in which frontier AI developers agreed to develop their technology “safely and in a way that builds trust with customers and the public”. As AI takes on more of the work of developing future systems, much of the evidence about how quickly capabilities are advancing and whether safeguards are keeping pace remains inside frontier AI developers. This best practice sets out how developers can share that evidence, have it independently checked and explain how they are responding. Timely reporting gives governments and the public more time to prepare for faster progress and greater confidence that developers’ assessments reflect the available evidence. 

The best practice covers measurement and reporting ( _Principle 1: Transparency into AI R&D automation_ ), transparency about AI R&D automation risk management ( _Principle 2: Transparency into how a developer manages the risks from AI R&D automation_ ), and external auditing ( _Principle 3: External auditing_ ). We designed it to work alongside existing frameworks, and following it can help developers meet related requirements elsewhere. For example, reporting under Principle 1 can inform the risk assessments [carried out under the EU General-Purpose AI Code of Practice. Similarly, Principle 2](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai) outlines how a developer can provide visibility into their assessment and management of the risks from AI R&D automation. This can form part of the frontier AI framework [required under California’s SB-53.](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB53) 

Automating AI R&D can increase risk in two ways: 

1. By increasing the speed of AI progress, causing rapid societal change and potentially outstripping the ability of developers and society to assess and manage risks from advanced AI. 

2. By reducing human oversight of the AI R&D process. As more work is automated, researchers may find it harder to understand and independently check the findings that inform consequential decisions. UK AISI’s Technical Best Practice for Monitoring of Frontier AI Systems provides further detail on monitoring AI behaviour. 

Assessing these risks requires evidence about what developers’ most capable internal systems can do and how those systems are used in research. This document sets out 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

03 

Introduction 

how developers can share that evidence with home governments and the public, so both can see how developers assess and manage the risks from AI R&D automation. 

**Scope:** These best practices concern a developer’s reporting of their assessment and management of the risks from AI R&D automation. They do not cover: 

- **What degree of AI R&D automation or speed of AI progress is acceptable.** This best practice describes principles and practices to increase transparency, but does not set acceptable thresholds or risk implications of AI R&D automation. 

- **How to assess and manage risks from rapid AI progress resulting from AI R&D automation.** Developers may consult UK AISI’s Technical Best Practice for Risk Documentation of High-Stakes Frontier AI Activities for guidance. 

In this best practice, ‘should’ indicates what we consider best practice. All practices in this document are to be applied subject to applicable law (including privacy, employment and competition law), and to security, legal privilege, intellectual property, customer and third-party confidentiality and other contractual obligations, and ongoing investigations. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

04 

Overview of principles and best practices 

## Overview of principles and best practices 

We outline three principles and practices that frontier AI developers can adopt to support and verify the central claim: 

Home governments and the public have appropriate visibility into how a frontier AI developer is assessing and managing the risks from AI R&D automation. 



**Figure 1:** The developer reports on the speed of AI progress and degree of AI R&D automation under Principle 1. This evidence informs the developer’s assessment and management of the risk from AI R&D automation reported under Principle 2. External auditors provide independent scrutiny of this reporting under Principle 3. 

#### **Principles:** 

1. **Transparency into AI R&D automation:** Report metrics on the speed of AI progress, how much AI R&D automation contributes to it and the extent of human involvement in AI R&D. 

2. **Transparency into how a developer manages the risks from AI R&D automation:** Explain what risks the developer has identified, the approach to managing them and what would prompt further action. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

05 

Overview of principles and best practices 

3. **External auditing:** Enable external auditors to check reporting against internal evidence and continuously assess the developer’s compliance with these best practices. 

These principles distinguish between detailed confidential reporting to the developer’s home governments and public updates. This allows governments to have high visibility into AI R&D automation whilst supporting the development of measurement science and allowing for independent scrutiny. This reflects the risk that disclosure of sensitive information may have national security implications or otherwise increase risk by incentivising race dynamics. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

06 

Definitions 

## Definitions 

|**AI research and**<br>**development (AI**<br>**R&D)**|The research and development process that aims to improve<br>the capabilities of AI systems.|
|---|---|
|**AI R&D automation**|The use of AI systems to perform, or assist with, AI R&D.|
|**AI system**|A system consisting of one or more AI models together with<br>surrounding scaffolding software. We particularly focus on<br>agentic AI systems: AI systems that can interact with an<br>environment, receive information, and autonomously execute<br>actions in service of a specified goal. Agentic AI systems<br>typically consist of at least one generative AI model and<br>scaffolding software that equips it with tools to take a range of<br>discretionary actions. Such systems may contain multiple<br>sub-agents with software that orchestrates their interactions.<br>(Based on the definition from theKey Practices for Incident<br>Readiness and Response in Super Intelligence Training and<br>Evaluationwritten by NIST CAISSI, NSA SISC and CISA.)|
|**External auditor**|External auditors check if a developer is following these best<br>practices. This may cover both procedural compliance (is the<br>developer following best practice processes?) and substantive<br>compliance (where best practices require judgement calls, is<br>the developer making judgements that would be considered<br>reasonable by experts in the field?).|
|**Frontier AI developer**|An organisation developing highly capable general-purpose AI<br>models that can perform a wide variety of tasks, and match or<br>exceed the capabilities present in today’s most advanced<br>models.|
|**Home governments**|The relevant governments of the jurisdiction where the<br>developer is based.|
|**Internal deployment**|Making an AI system available for use within the developer’s<br>own organisation, from small-scale pilots to widespread<br>employee use.|



UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

07 

Definitions 

**Software-based** The gain in model capabilities resulting from improvements to **progress** training methods and better data rather than increased training compute. **Speed of AI progress** The rate at which AI capabilities improve. There is no single agreed measure of this rate and estimates depend on what is measured and how. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

08 

Principle 1: Transparency into AI R&D automation 

## Principle 1 Transparency into AI R&D automation 

Report metrics on the speed of AI progress, how much AI R&D automation contributes to it and the extent of human involvement in AI R&D. 

To facilitate transparency, frontier AI developers should provide home governments with continuous and timely reporting on AI R&D automation, including their assessments and the evidence behind them, and publish regular public summaries (Practices 1 to 4). For some aspects of AI R&D automation, which metrics are most informative remains an open research question. Practices 5 to 7 set out the measures developers should report by default, while allowing alternatives where developers can explain why the suggested measure is unsuitable and show that the alternative provides sufficient evidence for the same judgement (Practice 2). 

### **It is best practice to:** 

1. **Draw from a range of evidence sources to holistically assess:** 

   - a. the speed of AI progress 

   - b. how much AI R&D automation is increasing the speed of AI progress 

   - c. the extent to which human researchers remain involved in AI R&D 

2. **Report to home governments.** Provide timely reporting on the judgements in Practice 1(a) to (c) and the evidence supporting them, as set out in Practices 5 to 7 below. 

   - a. Share the information that the developer’s board and senior management rely on to track risks from rapid AI progress and AI R&D automation. 

   - b. Report the measures in Practices 5 to 7. Where measurement is challenging, provide the best available estimate. For all reported measurements, developers should state their methodology, uncertainty and assumptions. 

   - c. Justify each omission or substitution and how it affects the assessment. If using an alternative, explain why it is more informative than the suggested measure and why it provides sufficient evidence for the same judgement. 

   - d. Review and update the information provided at least fortnightly. Update it sooner if progress accelerates or new evidence materially changes a reported judgement. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

09 

Principle 1: Transparency into AI R&D automation 

3. **Report publicly.** Regularly publish the overall judgements under Practice 1(a) to (c) and evidence from Practices 5 to 7 where it can be safely shared. 

   - a. Public reporting should include the headline capability assessment for the models covered by Practice 5(a) and final pre-training cross-entropy loss for the models covered by Practice 5(b). 

   - b. Public updates should be reported at a frequency commensurate with the pace of progress, and at least monthly. 

   - c. Balance the safety and security risks of disclosure against the benefits of increased transparency. Discuss any redactions due to safety or security concerns with home governments. The developer should publicly explain the reasons for the redactions, without revealing protected information. 

4. **Maintain information security.** All actors that come into contact with sensitive information should implement suitable security measures, personnel vetting, and other provisions to protect sensitive IP and information relevant to national security. Such provisions could include suitable NDAs, exemptions from public transparency legislation, and sharing with a small group on a need-to-know basis. 

### **Evidence to report** 

Use the measures below to support the three judgements in Practice 1. Explain any omissions or substitutions as set out in Practice 2. 

5. **Gather evidence to assess the observed and expected speed of AI progress (Practice 1(a)).** Report the following measures in a way that allows meaningful comparisons over time: 

   - a. **Overall model capability after training** for each current and historical model that was at or near the capability frontier when its training completed, whether deployed internally or externally. Label each model with its training completion date. One option is to use an aggregate capability score based on benchmarks that still distinguish between frontier models, such as Epoch AI’s ECI. For each benchmark used, describe what it measures and how it is scored, and consider including example questions. Report the model’s overall score and its score on each benchmark. Report the run configuration including total inference budget available per task. Where possible results should take the form of an inference-scaling curve. Include available evidence on AI R&D capabilities that are hard to benchmark where it exists. Developers should note any reasons why this metric may be unrepresentative of model capability. 

   - b. **Final pre-training perplexity/cross-entropy loss** for all models covered by Practice 5(a), as well as any other internally or externally deployed model that was at or near the pre-training loss frontier when pre-training ended. Label each model with its pre-training completion date. Where possible this should be reported in a way that helps facilitate cross-developer comparisons. Developers 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

10 

Principle 1: Transparency into AI R&D automation 

should note any reasons why this loss may be unrepresentative of model capability, such as changes to training stages that result in perplexity being less representative of model abilities. Perplexity is useful to report as it is an indicator of general model capability that may remain meaningful as capability benchmarks are saturated, and may also warn of capabilities that benchmarks do not currently test for. 

   - c. **Software-based progress** as quantified by compute efficiency estimates. This helps better understand how further automation may affect the speed of AI progress by enabling faster software progress. Pre-training and post-training should be reported separately because they carry different risks. Report evidence on: 

      - i. Pre-training compute efficiency over time, for example scaling curves for current and historical models showing cross-entropy loss against pre-training compute. 

      - ii. Post-training compute efficiency over time, for example scaling curves showing capability scores against post-training compute. 

      - iii. End-to-end compute efficiency over time, for example curves showing overall model capability against total training compute for successive training recipes. Developers may also report total training expenditure at constant compute prices. 

   - d. **Capability forecasts** for future AI systems, including uncertainty ranges. Describe the forecasting model, its assumptions about how available compute, non-synthetic data and human research labour will change, and any remaining bottlenecks to progress. Show how the interventions described in _Principle 2: Transparency into how a developer manages the risks from AI R&D automation_ change these estimates. These forecasts help assess when AI capability milestones relevant to national security may arrive. 

6. **Gather evidence to assess how much AI R&D automation is increasing the speed of AI progress (Practice 1(b)).** Explain whether the evidence indicates that automation is speeding up capabilities research and safety research at different rates. Report evidence on: 

   - a. **Effect of AI R&D automation on research progress.** Use surveys and interviews to assess how AI affects the speed of research. For example, compare the time taken to develop similar benchmarks with and without AI assistance, or estimate the time or compute saved when AI-informed decisions changed which experiments went ahead. Explain how the comparison was made and what it can and cannot show. Catalogue cases where AI originated or helped develop discoveries that accelerated research progress, along with estimates of their significance. 

   - b. **Changes in inputs to AI R&D over time.** Tracking changes in compute, data and human research effort helps distinguish the contribution of automation from 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

11 

Principle 1: Transparency into AI R&D automation 

changes in other inputs. Compute allocation also helps assess how much the developer could redirect to internal AI R&D inference if AI R&D automation enables faster software progress. Report: 

      - i. Compute capacity and allocation to pre-training, post-training, internal AI R&D inference, AI R&D experiments, serving customers, other known workloads, unused capacity and unattributed capacity in GPU hours by hardware type. Across these workloads, also report the shares of total compute capacity used for capabilities research and safety research, showing mixed-purpose work separately where feasible. 

      - ii. Spending on training data and an estimate of the share of data generated by AI systems, split by pre-training and post-training. 

      - iii. Human research labour, including headcount and the estimated share of researchers’ time spent on each area of AI R&D. 

   - c. **Use of AI systems in the research process.** Report: 

      - i. For each frontier model, report the date of first internal use for AI R&D and how long after training ended it occurred. If the first use to improve a successor model’s capabilities occurred on a different date, report that date as well, and the time since training ended. 

      - ii. The degree of automation in each area of AI R&D, including the share of all tasks with any AI involvement, the share led by AI under human supervision, and the share of all tasks successfully completed by AI without human intervention after initial delegation. Explain how tasks were counted and classified. 

7. **Gather evidence to assess the extent of human researchers’ involvement in AI R&D (Practice 1(c)).** Report: 

   - a. **Human understanding and independent verification.** For the research findings that informed a training run, estimate the percentage that human researchers understand, the percentage they have independently verified, and the percentage that meet both conditions. Explain how each percentage was estimated. 

   - b. **Human decision-making authority.** 

      - i. Estimate how much experimental compute internally deployed AI systems can allocate without case-by-case human approval. 

      - ii. List the consequential research decisions reserved for human judgement (e.g. setting research priorities, approving large training runs). 

      - iii. Report the results of any testing of the quality of human oversight of AI R&D, such as whether researchers can reject a deliberately flawed recommendation before approving a consequential decision. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

12 

Principle 2: Transparency into how a developer manages the risks from AI R&D automation 

## Principle 2 Transparency into how a developer manages the risks from AI R&D automation 

Explain what risks the developer has identified, the approach to managing them and what would prompt further action. 

Frontier AI developers should provide home governments with continuous visibility into their assessment of the risks from AI R&D automation and how they manage these risks. They should publicly release a regularly updated summary. 

### **It is best practice to:** 

1. **Provide home governments and an independent committee of the board with continuous visibility** into the developer’s assessment of the risks from AI R&D automation and how it manages these risks. This should be subject to the information security measures set out in _Principle 1: Transparency into AI R&D automation_ (Practice 4). Reaffirm or update the reporting at least fortnightly, and sooner if new evidence or a change in mitigations materially affects it. It should set out: 

   - a. The risks of AI R&D automation the developer has identified. 

   - b. The current assessment of the level of risk from AI R&D automation. It should explain how the information reported under _Principle 1: Transparency into AI R&D automation_ informs this assessment. 

   - c. The measures the developer is taking to manage those risks, including safety, security and governance measures and any interventions to control the speed of AI progress. Explain the evidence and reasoning behind those choices. 

   - d. Any conditions that would trigger further action. Example conditions could be reaching a capability milestone, a change to the speed of AI progress or new evidence that current safety mitigations are ineffective. Explain how the developer determines whether the condition has been met, who makes that judgement when the evidence is uncertain, and who would be notified and how promptly. For each condition, explain what action the developer plans to take if it is met or, if no response has been set in advance, how the developer would decide what to do. Where no conditions for further action have been decided, explain how decisions to take further action will be made. 

   - e. Who is responsible for assessing risks, deciding on mitigations and ensuring that these are implemented. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

13 

Principle 2: Transparency into how a developer manages the risks from AI R&D automation 

2. **Publish and maintain a public summary** of the developer’s current assessment of the risks from AI R&D automation and its approach to managing these risks. Public reporting should balance the safety and security risks of disclosure against the benefits of increased transparency. The summary should be updated regularly so that it remains current. See _Principle 1: Transparency into AI R&D automation_ (Practice 3). 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

14 

Principle 3: External auditing 

## Principle 3 External auditing 

Enable external auditors to check reporting against internal evidence and continuously assess the developer’s compliance with these best practices. 

### **It is best practice to:** 

1. **Verify the reporting and actions taken.** Commission external auditors to assess whether the developer consistently follows the best practices set out in Principles 1 and 2. In particular, auditors should verify that: 

   - a. All reporting provided to home governments under _Principle 1: Transparency into AI R&D automation_ is consistent with the internal evidence available and methodology reported by the developer. The developer’s choice of measurement or methodology is not misleading. 

   - b. The developer is taking the actions it reports under _Principle 2: Transparency into how a developer manages the risks from AI R&D automation_ . 

   - c. Public reporting under Principles 1 and 2 is not misleading. 

2. **Engage auditors on a continuous basis.** Ongoing engagement helps auditors keep up with rapid or unexpected changes in AI progress and AI R&D automation and the subsequent large volume of information to be audited. This follows precedent from other industries, for example resident inspectors in the nuclear industry or bank supervisors in the financial industry. 

3. **Give auditors sufficient access to make a high-quality assessment.** This includes access to the evidence a frontier developer used to produce their reporting on the speed of AI progress and degree of AI R&D automation and the ability to interview relevant staff. Any staff that have information pertinent to the assessment should have the right to speak to the auditor. The auditor’s reports should comment on whether access was sufficient to check compliance with these best practices. 

4. **Ensure independence of auditors.** Identify and manage conflicts of interest at both organisational and individual levels, and disclose any that remain. Auditors’ payment should not depend on their findings, and individuals with a financial stake in the developer should recuse themselves. Developers should follow the AI Evaluator [Forum’s minimum operating conditions (AEF-1) where they apply.](https://aievaluatorforum.org/initiatives/minimum-operating-conditions) 

5. **Select auditors with the necessary technical expertise.** Select auditors with the experience and expertise needed to assess the developer’s reporting and its underlying evidence. The independent board committee or equivalent governance body should oversee selection, even if it delegates the appointment. 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

15 

Principle 3: External auditing 

6. **Ensure appropriate security.** Auditors should follow the information security measures set out in _Principle 1: Transparency into AI R&D automation_ (Practice 4). 

7. **Have auditors report at board level.** Auditors should report directly to an independent committee of the board of directors, or another equivalent independent governance body. This body should receive auditor reports directly. This body should also appoint the auditor, or delegate the decision to a relevant body. 

8. **Share unredacted auditor reports promptly and directly with home governments** including the body or bodies receiving reports under Principles 1 and 2. Protect sensitive information in line with _Principle 1: Transparency into AI R&D automation_ (Practice 4). 

9. **Have the auditor publish a redacted version of their report.** Apply the approach to redactions in _Principle 1: Transparency into AI R&D automation_ (Practice 3), including discussing significant safety or security concerns about proposed redactions with home governments through secure channels. The reports should be in the reviewers’ or auditors’ own words, and should include their comments on whether they had sufficient access and time to conduct a high-quality review or audit. External reviewers, evaluators, and auditors should be free to publicly: 

   - a. Describe the agreed scope and duration of the engagement. 

   - b. Report their overall conclusion in their own words (e.g. that they agree with a claim), even if this conclusion was informed by confidential information. 

   - c. Report whether redacted information was important to the overall conclusion (and where possible, describe the nature of such redactions) or say where they disagree with developers’ reasoning for redactions. 

   - d. Report whether limitations on access or time, or other restrictions, may have impacted their conclusions (and where possible, describe the nature of such restrictions). 

UK AISI’s Technical Best Practice for Transparency into AI R&D Automation 

16
