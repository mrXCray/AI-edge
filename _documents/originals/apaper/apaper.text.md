[Original](https://arxiv.org/pdf/2612.25636) · [PDF](apaper.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

# **Apriel Agent Preview: Efficient Post-Training for Enterprise Agents** 

ServiceNow CoreAI 

Contributors are listed in the Contributors section. 

We introduce Apriel Agent Preview, an open-weight enterprise agent post-trained from google/gemma4-26B-A4B-it. Our post-training recipe strengthens enterprise performance on a modest compute budget (approximately 12,500 GPU-hours) while retaining the base model’s broader capabilities. Our approach focuses on choosing the right tasks and maximizing their supervision signal. We use AutoSynthData, an agentic task generation pipeline that creates verifiable problems targeting specific capability gaps, prioritizing tasks with controlled difficulty to maximize the learnable signals. Using tasks with different difficulties, we stage training so that harder and more specialized tasks build on a shared foundation. Distillation and merging then combine specialist improvements into one model. Apriel Agent outperforms Gemma on single- and cross-application workflows, policy-governed customer service, knowledge-grounded technical support, and spreadsheet analysis. Across workflow automation, enterprise operations, and customer service benchmarks, it surpasses both a peer-sized and a much larger Western open-weight model while retaining Gemma’s broader capabilities on control evaluations. We release the model weights under the MIT license alongside an interactive playground for testing Apriel Agent on enterprise applications. 

**:** Model [weights](https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B) | Blog & [playground](https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview) **Correspondence:** Shruthan [Radhakrishna](mailto:shrutha.radhakrishna@servicenow.com) · Sagar [Davasam](mailto:sagar.davasam@servicenow.com) 



## **1 Introduction** 

Enterprise AI agents must be reliable, policy-compliant, secure, and fast enough for interactive use. Agentic workflows issue repeated model calls over sensitive records, personally identifiable information, and proprietary code. Serving these calls through external APIs adds cost and latency. It also moves sensitive data outside the enterprise perimeter. Compact open-weight models let organizations host these workloads on their own infrastructure. 

However, most recent open-weight progress has focused on massive frontier models. On the Artificial Analysis Intelligence Index, Kimi K3.1 Pro leads with a score of 47 at 2.8T parameters (Artificial Analysis, 2026a). Amazon Ergo scores 38 at 1.1T parameters, while DeepSeek V4.1 Flash 1017 (Max) and GLM-5.3 (Max) both score 32 (Artificial Analysis, 2026a). Compact models in the 26B to 27B range score much lower. Thinking Machines’ Inkling 2 Mini and Alibaba’s Qwen3.8 27B (Xhigh) both score 20 (Artificial Analysis, 2026c,a). 

These scores show the gap in general capability, but enterprise deployment demands more than benchmark reasoning. Real business workflows span single and multiple applications. Within one application, an agent must find the right record, follow policy, and leave unrelated state intact. Across applications, it must locate data, carry decisions through dependent actions, and complete every required follow-up. Enterprise work also extends beyond structured records. Agents must interpret documents and images, build traceable spreadsheet analyses, and operate across multiple languages. In customer-facing roles, they must ground answers in evidence and know when to clarify or escalate. Across all of these settings, an agent must retrieve evidence, call tools accurately, track constraints, recover from errors, and verify outcomes. Our goal is to build these capabilities into a compact open-weight model under a modest post-training compute budget. 

We introduce Apriel Agent Preview,<sup>1</sup> an open-weight enterprise agent post-trained from google/gemma- 

> 1We refer to Apriel Agent Preview as Apriel Agent throughout this report. 

1 



<!-- Start of picture text -->
1. Create the Right Data 2. Extract & Retain Capabilities<br>Data Generation<br>Task selection<br>& difficulty Generalist SFT<br>Incremental tuning<br>Distilled<br>Teacher SFT & RL trajectories Joint SFT Model Merging Apriel Agent<br>Distilled data Task arithmetic & Preview<br>Specialized GRPO<br>& replay model-guided merge Enterprise agent<br>Specialist SFT<br>Base Model Workflow experts<br>Gemma-4-<br>26B-A4B-it<br><!-- End of picture text -->

**Figure 1** Overview of the Apriel Agent post-training pipeline organized around our two core principles. First, we create targeted training data through difficulty-calibrated task generation and specialized RL teachers. Second, we extract capability gains while preserving base strengths through joint SFT with replay, parallel incremental SFT, and a two-stage merge. 

4-26B-A4B-it (Gemma-Team et al., 2026).<sup>2</sup> Gemma provides the multilingual and image-understanding capabilities needed in this setting, and its 4B active parameters help limit per-token inference compute. 

An efficient starting model addresses deployment costs, but developing reliable enterprise capabilities also requires careful use of post-training compute. Generating and validating multi-step trajectories requires model inference and environment execution, while additional training stages consume further compute. 

Our previous work in the Apriel family explored specialization and checkpoint merging (Radhakrishna et al., 2025a), staged training to build capable reasoning models (Radhakrishna et al., 2025b), and, more recently, reasoning and tool use in speech interactions (Tiwari et al., 2026). Building on this work, we investigate how to develop reliable enterprise agentic capabilities under a modest post-training compute budget. Our approach centers on creating data that teaches the intended capabilities at useful levels of difficulty and extracting more value from that data through training and consolidation. 

Our approach rests on two principles (Figure 1). First, create the right training data by selecting tasks that exercise the capabilities we want to improve, at a difficulty that provides useful learning signal for the current model. Second, make effective use of that data by extracting capability gains from the available demonstrations while retaining the model’s existing strengths. We investigate how ideas from research and industry post-training can be adapted to achieve these goals efficiently, and evaluate the resulting model on enterprise workflows and broader agent capabilities. 

**Report Overview.** The report follows these two principles. Section 2 describes how we create and select training data, including the decontamination checks in Section 2.4. Section 3 explains how we learn effectively from this data. Section 4 presents the training configuration and experimental findings, followed by evaluation of the resulting model. 

## **2 Creating the Right Training Data** 

Effective training starts with data that teaches the capabilities we want to develop and addresses the model’s weaknesses in those capabilities (Figure 2). We generate targeted synthetic tasks at difficulty levels that provide useful learning signal. To be accepted for training, a task must (i) be feasible in its seeded environment, with the tools and data needed to fulfill the user’s request under the system specification, (ii) have verifiers that enforce every requirement for successful completion and accept any valid solution, and (iii) provide a useful training signal by exercising the intended capability at a level of difficulty the target model cannot yet handle reliably. 

### **2.1 Task Generation** 

Most of our supervised fine-tuning (SFT) data comes from trajectories for tasks generated by AutoSynthData in custom execution environments. We follow the generation and validation procedure described in the 

> 2Throughout this report, ‘base model’ refers to this instruction-tuned checkpoint. 

2 



<!-- Start of picture text -->
Next step, new facts, or triggered follow-ups<br>Task &<br>policies 1. Discover 2. Policy Check 3. Execute 4. Inspect Done 5. Verify & Reply<br>Schemas State & obli-<br>Authority & gates APIs, shell, sheets Cited final output<br>& records gations<br>Repair & retry Tool error<br>Error Recovery<br>Repair failed step;<br>preserve state<br><!-- End of picture text -->

**Figure 2** Generic execution pattern of an enterprise agent. Given a task and execution interface (APIs, terminal, or files), the agent discovers schemas and retrieves evidence, checks applicable policy constraints, executes actions, recovers from tool errors while preserving completed work, and loops through dependent steps or triggered follow-ups before verifying the final outcome. 

AutoSynthData blog post (Esakkiraja et al., 2026). Each task consists of a system specification, which includes any task-specific seed data, a user prompt, and a verifier. The pipeline checks feasibility in the seeded environment and verifies that the success criteria reflect the request and its constraints, addressing criteria (i) and (ii). Figure 3 illustrates the process. 

**Executable workflow environments.** Our enterprise training environments follow a recipe where we build an executable environment with a seeded state, expose it through the tools an agent would use in deployment, and write verifiers that check final state. We then generate tasks against that environment, keep the ones a verifier can grade, and collect teacher trajectories that pass. 

**Diagnostic analysis and capability cards.** We run the target model and a stronger teacher on diagnostic tasks in the target environment. We examine where the target fails and how the teacher succeeds, then distill those findings into sanitized capability specification cards. Each card describes the intended behavior, workflow structure, tool-use patterns, the target’s failure mode, the properties a correct final state must satisfy, and the dimensions that can vary. The generator uses the cards to create new tasks with different prompts and environment states. Original diagnostic prompts, entity values, trajectories, and verifier details stay outside the generation inputs. 

**Candidate generation and validation.** A controller schedules capability cards across parallel workers. Each worker generates a candidate and checks that its prompt, system specification, seed data, and verifier are consistent. Positive verification replays a reference trajectory in the seeded environment and checks that its outcome passes the verifier. A passing replay demonstrates feasibility under the available tools and constraints. Negative verification checks whether the verifier rejects relevant incorrect outcomes. For example, the pipeline can modify a required field in the expected final state and check that the resulting state fails. Together, these checks test whether the verifier accepts a valid solution and enforces the requirements that distinguish success from failure. Validated tasks then undergo difficulty calibration and selection as described in Section 2.3. 

**Critique and repair.** When a candidate fails a check, a critic diagnoses the failure and proposes a targeted repair to the task, seed data, reference trajectory, or verifier. The worker reruns the relevant checks after each repair, up to a fixed retry limit. 

**Coverage review and expansion.** After each batch, a reviewer compares accepted and rejected samples against the capability list, reduces generation in overrepresented areas, and directs workers toward gaps. In the multiply phase, the pipeline creates variants of accepted tasks with new prompts, seed states, reference trajectories, and verifiers. Each variant goes through the same validation and repair process. Variants cannot seed further variants. We use verified trajectories from accepted tasks for SFT. 

3 



<!-- Start of picture text -->
(a) Iterative curriculum loop (b) Sanitized capability cards<br>Evaluate current model Diagnostic evaluation Analysis<br>target and stronger teacher target + teacher what the task measures<br>Analyze capability gaps<br>which capabilities to teach Kept private Capability specification card<br>Excluded from generator in-<br>Generator input<br>put<br>Capability exercised<br>Generate synthetic tasks Original prompt text Workflow structure<br>Source task identifiers<br>from task and capability patterns Tool-use patterns<br>Entity values<br>Target failure mode<br>Source trajectories<br>Verification requirements<br>Verifier literals<br>Verify, critique, repair<br>executable quality gates<br>Generator<br>builds new tasks from patterns<br>Train, get new checkpoint<br>measure what changed<br>Repeat until saturation<br>or budget limit.<br><!-- End of picture text -->

**Figure 3** Overview of the AutoSynthData pipeline: (a) the closed-loop iterative curriculum that adapts as the target model improves, and (b) the sanitization barrier that converts diagnostic runs into capability specification cards without exposing original evaluation data to the generator. 

### **2.2 Targeting the Right Capabilities** 

We organize task generation around the enterprise capabilities we want to develop and use observed failures to identify behaviors that need additional supervision (Figure 2). For each capability, we design task conditions that make successful completion depend on those behaviors. The following categories describe complementary aspects of enterprise work, with policy adherence and evidence retrieval exercised across categories. The coverage-review step in AutoSynthData directs subsequent generation toward underrepresented capabilities. 

#### **2.2.1 Core Agent Capabilities** 

Reliable enterprise execution depends on capabilities that recur across applications and task domains. Our training data provides supervision for these shared capabilities, including evidence retrieval, tool selection and argument construction, instruction following, and outcome verification. 

**Evidence retrieval and grounded outputs.** Dedicated search and retrieval examples span the web, structured records, and enterprise knowledge bases. They supervise formulating and refining queries, selecting and opening relevant sources, and grounding answers in the retrieved evidence. Additional examples teach citation and adherence to output schemas. 

**Tool use across execution interfaces.** Our tool-use data spans several execution interfaces. Some trajectories call application-specific tools directly, including tools identified by server prefixes. Others use a search-andfetch interface to discover and invoke endpoints. File-based harnesses give agents practice using the terminal and supplied skills to inspect, edit, and validate artifacts. Some trajectories include large tool arguments, such as HTML in file-write calls, or long retrieval responses that are retained as context and masked from the training loss. 

**Skill selection and execution.** We include skill-use demonstrations that teach the agent to identify a relevant supplied skill, consult its instructions, and carry the procedure through to a verified result. Examples span 

4 

document and spreadsheet processing, software engineering, scientific workflows, and structured-data tasks. They emphasize reconciling evidence, applying rules in the correct order, validating output artifacts, and recovering when an attempted step fails. 

**Recovery supervision.** Where a task exercises recovery, the agent must interpret the tool response, repair the failed step, and preserve work already completed. In the data selected for recovery supervision, we retain trajectories in which the model makes a mistake and then recovers. We keep the erroneous turns in the input context, mask them out of the training loss, and compute loss on the subsequent recovery turns. 

#### **2.2.2 Workflow Execution** 

We apply the task-generation procedure in Section 2.1 at two levels. Single-application tasks emphasize policy adherence, schema discovery, and record grounding inside one system. Cross-application tasks add discovery, evidence reconciliation, and ordering across systems. 

**Single-Application Operations.** Reliable execution within an application requires an agent to carry out requested changes under system policies, with the execution interface determining what it must discover before acting. When application tools and their schemas are declared, the primary challenge is to apply those policies consistently throughout the trajectory. This includes determining whether an action is permitted, which record to change, what prerequisites must hold, and which follow-up obligations it triggers. When the application is accessed through a terminal, schema discovery becomes an additional challenge: the agent must inspect the application’s tables, fields, and available operations to determine how to carry out the request, while continuing to satisfy the same policy obligations. For example, it may need to look up a field before writing it. Across these settings, diagnostic runs often show the model satisfying all but a few obligations, leaving the workflow incomplete despite substantial progress. 

To address these omissions, we generate harder tasks by varying and combining the policy requirements in Table 1 across enterprise operational domains. The model must track which obligations apply as it learns new facts and changes application state. In qualitative diagnostic comparisons across training checkpoints, we observe fewer missed obligations. For terminal access, we use ServiceNow instance schemas to guide the generation of synthetic tasks and seed records. The tasks cover application tables and operations that exercise discovery alongside policy adherence. We retain terminal tasks that can be checked by executable verifiers and collect only trajectories that pass those checks. Decontamination checks for these trajectories are described in Section 2.4. 

**Cross-Application Workflows.** Completing a cross-application workflow requires an agent to make decisions using records from several systems and carry the results of one action into the next. A support request, for example, may start in a helpdesk, require checking order and payment records, and end with a case update and a customer notification. To generate tasks like these, we built a stateful environment of more than 15 interconnected enterprise applications covering helpdesk, CRM, commerce, billing, email, chat, calendar, spreadsheets, and file storage. A shared search-and-fetch interface lets agents discover and call endpoints across applications. 

We introduce difficulty by requiring agents to identify relevant applications and endpoints from business context, distinguish similar tools, and reconcile evidence distributed across systems. Ambiguous or superseded records and requests from inappropriate senders exercise candidate selection and authority checks. Policies distributed across documents and spreadsheets introduce layered requirements, explicit precedence, and conflicts with user requests. Partially completed workflows and constraints on permitted changes require agents to avoid duplicate actions, preserve unrelated state, and route outputs according to policy and record relationships. 

AutoSynthData (Section 2.1) generates tasks in this environment from a shared committed baseline with task-specific records. Each application enforces role-based access, version checks, and idempotency, and logs every mutation. The seed data includes ambiguities and partially completed operations found in enterprise tenants. For example, two customers may share a name, a subscription may be mid-retry and mid-cancellation, a policy may reside in a spreadsheet, or a stale draft may sit beside the current version. A separate hardening 

5 

**Table 1** Policy axes for single-application tasks. 

|Policy axis|Question it answers|Example|
|---|---|---|
|AUTH<br>Authority and permitted<br>actions|Who may perform the action,<br>and is it within scope?|Only managers may assign skills to employees. The<br>action requires the manager role even when the actor<br>is an administrator.|
|SELECT|Which candidates qualify, and|When selecting a case assignee, exclude anyone who|
|Target eligibility and<br>selection|which should be chosen?|also approves that case, even if they meet the other<br>eligibility criteria.|
|GATE|What must hold or happen|Move a site’s operating assets to a verified|
|Prerequisites and execution<br>order|before the action can proceed?|replacement before deactivating it. Keep the original<br>site active if a replacement cannot be determined.|
|FOLLOWUP<br>Triggered follow-up actions|What additional action does<br>this operation require?|After assigning a case to an employee, send that<br>employee a separate notification. Both steps are<br>required for completion.|
|DEFAULT<br>Defaults and missing-input<br>fallbacks|What should happen when a<br>value or resource is unspecified<br>or absent?|Use the policy-designated case owner when the<br>request omits an owner. Use the named owner when<br>the request specifies one.|
|DERIVE<br>Value derivation and<br>interpretation|How do the supplied facts,<br>wording, or state determine the<br>required value?|Use the policy’s impact–urgency matrix to derive<br>incident priority. Low impact and low urgency yield<br>low priority.|
|PRESERVE|What existing state must|When adding members from existing groups to a new|
|Preservation and mutation<br>limits|remain unchanged?|group, preserve all their original group memberships.|
|FORMAT|How must the result be|If work notes exceed 113 characters, store the first 113|
|Representation and<br>exactness|encoded, placed, or rendered?|characters verbatim, counting spaces.|
|GROUND<br>Identity, relationships, and<br>trusted evidence|Which identity, relationship, or<br>evidence source determines the<br>action?|Send the closure report to the incident’s recorded<br>resolver, identified by its resolved_by field.|
|RESOLVE<br>Precedence, conflicts, and<br>partial completion|Which rule takes precedence,<br>and how should the agent<br>handle conflicts?|For a request that combines a prohibited reassignment<br>with an independently permitted priority update,<br>decline the reassignment and complete the priority<br>update.|



6 

agent then audits each authored task for shortcuts and selects two to six techniques from a catalog of over 30. Two rules constrain this pass: every decisive fact must stay readable through ordinary reads before the first write that depends on it, and every record must look like ordinary enterprise work. 

The verifiers check the combined final state across applications against the expected outcome, including avoidance of duplicate writes, preservation of read-only evidence, and unchanged records outside the task’s scope. Some tasks use structured audit-log assertions to check that specified events occurred in the required order. For each decoy or trap added during hardening, the agent replays an incorrect trajectory, such as one that edits a lookalike record, and confirms that the verifiers reject it. We also replay the original reference solution after hardening to confirm that the task remains solvable. 

#### **2.2.3 Customer Service** 

Customer service requires agents to carry out requests within organizational policy and use available evidence to resolve support cases. Across policy-governed request execution and knowledge-grounded support, the agent must recognize when it can proceed, when it needs more information, and when the request calls for a handoff. 

**Knowledge-Grounded Support.** Our knowledge-grounded support data addresses cases where relevant documentation alone does not establish a resolution. Cases vary in the customer’s version, configuration, and prior troubleshooting, providing supervision for judging whether a documented procedure applies. This supervision addresses calibrating guidance to the strength of the evidence, identifying what information would resolve uncertainty, and recognizing when a human or another team must act. Structured resolution notes reinforce source attribution and clear communication of the next step. 

**Conversational Instruction Following.** Customer-service agents must establish what the customer wants and is willing to authorize as a conversation unfolds. We target the ability to distinguish requests from permissions and prohibitions, ask focused questions when necessary facts are missing, and incorporate instructions introduced after work has begun. The agent must track which instructions apply to each request across turns and evaluate conditional permissions against the available evidence. When a customer instruction conflicts with organizational policy, the agent must explain the restriction and decline the prohibited action. 

We exercise these capabilities through tasks with scripted customers and a deterministic checker for each instruction. Instructions cover forbidden actions, permission before acting, conditional permissions, policy conflicts, required execution order, stating an assessment before the first change, and requirements introduced mid-conversation. For conditional permissions, the seeded records determine whether the condition holds, so the same instruction can permit an action in one task and prohibit it in another. A task can combine up to three requests, with checks that their requirements do not conflict. These variations provide supervision for tracking customer instructions and permissions across multiple requests and conversational turns. Failures are labeled according to whether the agent failed to identify a condition, obtain the evidence, evaluate the condition, or choose the permitted action. 

Tasks are instantiated in a banking customer-service environment with policy documentation, structured customer records, and tools for carrying out requests. Scenarios, reference solutions, and checks are constructed programmatically. Each scenario specifies a customer, records, a goal, and a policy branch; a builder seeds records that make the branch applicable, and a reference solver computes the policy checks, decision, and required actions from those records and the customer’s conditions. Customer instructions are derived from the reference solution to admit a policy-compliant response, including refusal when needed. We vary the policies and tool specifications within this benchmark-derived environment to exercise adherence to the supplied rules and interfaces across variants. 

We replay reference actions through the environment tools to check executability and repeat the replay to check consistency of the outcome. Incorrect trajectories test that shortcuts such as skipping document search or identity verification fail. Four programmatic tests check that the reference solution and an alternative valid path pass, while a forbidden change and a false completion report fail. Deterministic checkers grade attempts without a model judge. For this pipeline, only attempts that pass every check are retained, and no turn of a failed attempt is used as a training target. 

7 

#### **2.2.4 Document and Spreadsheet Analysis** 

Document and spreadsheet understanding are important capabilities for enterprise agents. Document understanding requires interpreting both text and visual information, for which we rely on the base model’s strong image-understanding capabilities. Our targeted training focuses on spreadsheet analysis: locating relevant information, inferring how quantities are calculated, extending existing analyses, and detecting errors in supplied workbooks. We provide supervision through tasks whose answers are checked against the underlying inputs. 

Our spreadsheet data covers five complementary task families, summarized in Table 2. 

**Table 2** Spreadsheet task families and the capabilities they exercise. 

|Task family|Construction|Capability exercised|
|---|---|---|
|Formula recovery|Remove an existing calculation and ask for its<br>value.|Infer computational intent from labels, layout,<br>and neighboring data.|
|Composition|Ask for a metric the workbook supports but<br>does not already compute.|Translate an analytical question into a new<br>calculation.|
|Diagnosis|Introduce a silent error in an existing<br>calculation.|Identify the error’s source or determine the<br>corrected result.|
|Data-only analysis|Supply a workbook without formulas.|Select the relevant records and analytical<br>operations.|
|Chained reasoning|Require an intermediate result that the<br>question does not name.|Resolve dependencies, such as identifying a<br>record before reading its value.|



We design task conditions to exercise these capabilities. Prompts identify information through sheet names, headers, and row labels rather than supplying cell coordinates, formulas, or solution steps. The agent must locate the relevant ranges and determine how to use them. Tasks can require selecting records by their highest or lowest value, filtering against a derived threshold, or joining sheets on a shared key. Some variants include unrelated sheets to exercise relevance filtering without changing the correct answer. 

We introduce additional difficulty by removing information that would otherwise allow the answer to be read directly or by corrupting calculations that might otherwise be trusted. For formula-based tasks, removing cached results while retaining the formulas requires the agent to recompute the answer using available tools. Recovery variants also remove formulas; for example, a formula and the rest of its filled-down column may be blanked, requiring reconstruction from workbook context. Diagnosis variants introduce a single formula error, such as replacing AVERAGE with SUM or shifting a reference by one row. 

Validation checks both numerical correctness and dependence on the source inputs. Across all five families, gold answers are checked independently of the model that generated the question, and calculations are validated through fresh recalculation. Reconstructed formulas must agree with the originals on tested input perturbations, while multi-step answers must change as expected when an upstream input changes. For tasks that explicitly request verification, we retain only trajectories that perform a passing numerical check before answering. We balance the task families so that the more abundant data-only examples do not dominate the mixture. 

Document extraction and editing tasks provide complementary supervision for grounding outputs in source evidence, preserving document structure during modifications, and checking the saved artifact. 

### **2.3 Selecting Tasks with Useful Training Signal** 

Capability coverage determines what we generate, while task selection concentrates training on behaviors the target model cannot yet perform reliably. After checking task correctness, we use solver performance to identify tasks that challenge the target model while admitting verified successful demonstrations. The calibration procedure depends on how reference solutions are obtained and which capability the task is intended to exercise. 

8 

For tasks generated by AutoSynthData, we evaluate the target model and a stronger solver under the same verifiers. We prioritize tasks where the target fails on most attempts and the stronger solver succeeds on most, exposing a capability gap while providing successful demonstrations from which the target can learn. Concentrating on this region directs the synthetic data budget toward tasks with useful training signal. 

For the programmatically constructed conversational instruction-following tasks, reference-solution replay establishes solvability and target-model attempts guide difficulty calibration. After validation, the base model attempts each task five times. We accept tasks with one or two successful attempts, at least one instruction-following failure, and conversations within the length limit. The instruction-failure requirement focuses selection on the behavior these tasks are designed to teach. Other candidates are edited and retested: we simplify tasks with zero successes, harden those with three or more, and add an instruction when candidates fall within the acceptance band but their failures do not involve instructions. Edits add or remove facts, instructions, or customer styles, or change when an instruction is introduced. 

These selection procedures concentrate training on validated tasks that expose specific capability gaps; Section 3 describes how we use the resulting demonstrations effectively. 

### **2.4 Data Decontamination** 

Reliable evaluation and generalizable training depend on checking for overlap between training and evaluation tasks. Existing decontamination methods primarily target static text. Agentic tasks also require checking for overlap in the actions needed to complete them. 

Traditional open-data decontamination relies on surface-level string matching. For example, GPT-3 filters training data using 13-gram overlap (Brown et al., 2020), while Llama 2 measures sample contamination as the fraction of tokens covered by matching token n-grams longer than 10 tokens (Touvron et al., 2023). Later work showed that simple n-gram matching easily misses rephrased or translated test samples (Yang et al., 2023). To catch semantic overlap, newer methods use embedding similarity search paired with LLM-based judges to compare training and test prompts (Yang et al., 2023), or use guided completion probes to detect memorization in closed models (Golchin & Surdeanu, 2024). 

In agentic benchmarks, this gap becomes even wider. Recent work on agentic contamination has focused mostly on continuously updating coding benchmarks with fresh issues (Zhang et al., 2025) or auditing whether models memorize repository file paths Prathifkumar et al. (2025). Far less attention has been paid to decontaminating synthetic agentic training data before fine-tuning. In an interactive environment, two user queries can look completely different on the surface, using different wording, entities, and database records. Standard n-gram matching and prompt-level semantic filters treat these tasks as unrelated. Yet both tasks may require the exact same sequence of tool calls and state transitions to solve. If such tasks remain in the training set, the model can memorize the benchmark’s exact action paths instead of learning generalizable agentic skills. 

To close this gap, we screen training rollouts for potential overlap with benchmark tasks along two dimensions: 

- **Task definition:** Does the training request ask for the same task on the same records? 

- **Actions:** Does the training rollout make the same kinds of state changes that the benchmark grader checks? Read-only lookups do not count as actions. 

Because each benchmark uses different environments, prompts, and evaluators, we create standardized cards for every benchmark task and training rollout. Each card extracts the core user request, the relevant records or context, and what the grader checks, while stripping boilerplate text. This lets us apply a uniform three-stage screening pipeline across benchmarks: 

1. **Action-overlap screening:** We test whether a training rollout reproduces a benchmark task’s graded state changes. Depending on the benchmark, we replay the rollout’s writes or API calls against the benchmark’s seed environment and grader, run offline validators, or compare against reference write actions and graded outputs to identify action-overlap candidates. 

2. **Definition shortlist:** We compare the normalized task definition on each benchmark card against every training card using word 1–2-gram TF-IDF (Salton & Buckley, 1988) cosine similarity and EmbeddingGemma-300M (Vera et al., 2025) cosine similarity, combined with Reciprocal Rank Fusion. 

9 

3. **LLM judge verification:** Shortlisted candidate pairs are reviewed by an LLM judge, which inspects the benchmark card, the training card, and the available grader evidence to verify genuine task or action overlap. We instruct the judge to ignore chance grader credits, such as checks that pass for any new or deleted record. 

All verified overlapping examples are removed before fine-tuning so that our model learns transferable tool use and planning rather than memorizing benchmark tasks. 

## **3 Learning More from the Training Data** 

We use SFT to learn efficiently from verified demonstrations, retain broader capabilities through replay, and phase training so that harder tasks build on a shared foundation. Specialized RL teachers contribute demonstrations to joint SFT through distillation, while subsequent incremental SFT specialists contribute weight updates through merging. Figure 4 summarizes the training and merging stages, with dashed groups linking each component to the corresponding subsection. 



<!-- Start of picture text -->
§ 3.3.1<br>Prior SFT<br>Gemma-4-26B-A4B-it<br>Teacher initialization<br>Specialized RL Joint SFT<br>Single-turn and Enterprise tasks, core ca-<br>multi-turn GRPO Distilled pabilities, and replay<br>trajectories<br>§ 3.2<br>General incremental SFT<br>Workflows, inci-<br>Single-application specialist Cross-application specialist<br>dent resolution,<br>Incremental SFT Incremental SFT<br>and knowledge-<br>grounded support<br>§ 3.3.2<br>Task-arithmetic merge<br>Combine the two workflow specialists<br>§ 3.4<br>Model-Guided Merge<br>Constructed through a merge loop<br>Generalist and merged workflow specialist<br>Apriel Agent<br>26B-A4B Preview<br><!-- End of picture text -->

**Figure 4** Training roadmap. Dashed groups identify the corresponding subsections: phased SFT (§ 3.2), RL distillation (§ 3.3.1), task-arithmetic merging (§ 3.3.2), and model-guided merging (§ 3.4). RL demonstrations feed joint SFT; all three incremental runs start from its shared checkpoint and include replay (§ 3.1). Arrows show training dependencies rather than subsection order. 

### **3.1 Sample-Efficient SFT and Capability Retention** 

SFT provides a direct learning signal at each supervised assistant turn, allowing the model to learn from successful multi-step behavior without generating new interactive rollouts during training. It also provides a way to inject domain knowledge when the target capabilities require information the model has not yet 

10 

learned. We run SFT with Fast-LLM (ServiceNow, 2024). 

Chen et al. (2026) find that RL leads to less forgetting than SFT in their experiments and identify on-policy data as a major contributor to retention. We find that SFT can also retain broader capabilities when paired with self-generated replay. We collect prompts across domains, generate responses with the base model, and mix those responses into both joint and incremental SFT. 

Following the interpretation studied by Marek et al. (2026), self-generated replay encourages preservation of the base model’s behavior. Under an idealized sequence-level objective, for a fixed prompt _x_ and responses sampled from the frozen base model _p_ 0, the adapted model _pθ_ satisfies 



<!-- Start of picture text -->
D KL( p 0( · | x )  ∥ pθ ( · | x )) = E y∼p 0( ·|x )[log  p 0( y | x )  − log  pθ ( y | x )]<br>(1)<br>=  −H ( p 0( · | x )) + E y∼p 0( ·|x )[ − log  pθ ( y | x )]  .<br><!-- End of picture text -->

The entropy term is constant with respect to _θ_ , connecting replay negative log-likelihood to forward KL minimization. We train on finite saved generations using the standard SFT loss, without additional teacher forward passes or full-distribution targets. We apply this principle to responses generated from diverse prompts across domains, since retention depends on replay coverage. 

We monitor capability retention using control benchmarks spanning reasoning, safety, alignment, image understanding, and other multimodal capabilities; scores are reported in the appendix. 

### **3.2 Phasing SFT from Broad Coverage to Harder Tasks** 

We examine when to introduce harder tasks during SFT. We first apply joint SFT on a broad mixture of enterprise workflows and core agent capabilities. We then continue training on a general mixture that introduces harder workflow tasks alongside incident-resolution and knowledge-grounded support data, with text replay to retain existing capabilities. 

We study data timing through separate ablations for AutomationBench and EnterpriseOps Gym v1.1, performed during earlier iterations of model development. Each ablation follows the same sequence of joint and incremental SFT experiments using its corresponding harder workflow data. Table 3 shows that incremental training yields larger gains than including that data only in joint SFT, with the strongest results when the harder data is first introduced during the incremental phase. 

**Table 3** Effect of introducing harder data during joint versus incremental SFT. Each benchmark column represents an independent experiment; incremental runs continue from the corresponding joint checkpoint. 

|Training stage|Harder data in joint SFT?|AutomationBench|EnterpriseOps Gym v1.1|
|---|---|---|---|
|Joint SFT|Yes|15.50|51.64|
|Incremental SFT|Yes|21.83|55.53|
|Incremental SFT|No|34.00|58.85|



### **3.3 Specialize, Then Consolidate** 

Different capability datasets can benefit from different training schedules, and some capabilities can benefit from outcome-based RL beyond imitation of fixed demonstrations. We develop RL teachers before joint SFT and SFT specialists during subsequent incremental training on harder tasks. Developing specialists separately accommodates these differences, while distillation and merging consolidate their capabilities within the post-training compute budget. 

Two lines of prior work motivate this strategy. Multi-teacher on-policy distillation (MOPD) trains domainspecialized RL teachers and consolidates their capabilities through teacher feedback on student-generated trajectories (Ma et al., 2026). Xiaomi’s MiMo-V2-Flash and NVIDIA’s Nemotron recipes use MOPD for capability integration (Xiaomi LLM-Core Team, 2026; NVIDIA, 2026). Our earlier work on Apriel-Nemotron15B-Thinker (Radhakrishna et al., 2025a) provides a complementary approach for SFT: we trained models with 

11 

different domain emphases and training durations, then merged their weights to consolidate complementary capabilities. This accommodated differences in data availability and training needs across domains. 

We adapt these ideas through two routes at different stages of post-training. For RL-trained specialists, we save successful teacher trajectories and include them as offline demonstrations in joint SFT, transferring behavior learned through outcome-based feedback without the teacher scoring of student-generated trajectories used in MOPD. For SFT specialists trained from a shared checkpoint, we combine their weight updates through task arithmetic, extending the specialize-and-merge strategy of our earlier work. 

#### **3.3.1 Specialize with RL, Then Distill through SFT** 

Starting from prior SFT checkpoints, we train specialized teachers with RL using task-outcome and turn-level feedback, then use them to generate trajectories. A subset of verified trajectories supplies offline demonstrations for the joint SFT run used to develop Apriel Agent. This transfers behavior learned through RL using the same supervised objective as the rest of the student training. 

Teacher training uses an internally modified version of NVIDIA NeMo RL (NVIDIA NeMo, 2025c), NeMo Gym (NVIDIA NeMo, 2025b) for environment execution and rollout management, and a modified NeMo AutoModel (NVIDIA NeMo, 2025a) for Gemma-4 training support. We use both single-turn rollouts, where the teacher generates the next assistant turn from a fixed conversation history, and multi-turn rollouts, where it interacts with the environment and receives outcome-based rewards. Teachers are optimized with token-level GRPO (Shao et al., 2024) without reward standard-deviation normalization, following Liu et al. (2025). The objective and hyperparameters are given in Appendix B. 

One teacher specialized in knowledge-grounded technical support. Starting from an SFT model, we applied multi-turn GRPO to tasks requiring the agent to search product documentation, investigate a support ticket, and save a customer-facing resolution. The task set included both answerable cases and cases requiring clarification or escalation. We combined deterministic checks with LLM-judged content rewards. For answerable cases requiring a resolution, success required the appropriate citations and a judge verdict that the proposed fix was specific and contained no material unsupported claims. For unanswerable cases, reward depended on selecting an accepted clarification or routing decision; optional content judgments did not affect that reward. Successful trajectories from this teacher supplied offline demonstrations for joint SFT. Appendix B.3 gives the run configuration, reward criteria, and validation results. 

Table 4 compares out-of-the-box Gemma, SFT only, the RL-trained teacher, and SFT with RL-distilled data on our internal question-answering benchmark for knowledge-grounded technical support. 

**Table 4** Comparison of training approaches on the internal technical-support benchmark. 

|Training approach|Benchmark score|
|---|---|
|Out-of-the-box Gemma|58.44|
|SFT only|74.7|
|SFT + RL teacher|80.9|
|SFT with RL-distilled data|78.7|



A second RL teacher targeted the policy-governed customer-service capabilities described in Section 2.2.3. We used teacher-forced single-turn GRPO, conditioning each rollout on a fixed conversation history and optimizing the next assistant response. Successful trajectories from external teachers supplied the histories and reference responses. Examples targeted prerequisite ordering, accurate tool arguments, efficient evidence gathering, execution rather than description of available operations, and appropriate customer interaction and handoffs. Incorrect and repetitive turns were excluded as optimization targets. For recovery examples, failed turns remained in the history while only the subsequent corrective response was targeted. 

Rewards combined normalized tool-call matching, read-only retrieval rules, and LLM judgments of response content and usefulness, following the base rubric in Table 5. For tool calls, environment replay could override these rewards based on execution errors, prerequisites, arguments, and the resulting state or retrieved 

12 

information. We used the shared GRPO objective and hyperparameters in Appendix B; Appendix B.4 provides the run-specific training configuration and synthetic recovery construction. 

**Table 5** Base turn-level rewards for the policy-governed customer-service teacher, before environment-replay checks. 

|Generated response|Reward|
|---|---|
|Normalized reference tool call or identical reference message|1|
|Response judged equivalent to the reference by the LLM judge|1|
|Alternative read-only retrieval accepted by the retrieval rule|0.75|
|Other response judged an acceptable alternative by the LLM judge|0.75|
|Incorrect, empty, or malformed response|0|



After RL, we used the trained teacher to generate trajectories for joint SFT, distilling the resulting behavior through saved demonstrations. 

Training the knowledge-grounded support and customer-service teachers used approximately 1,887 and 693 GPU-hours, respectively, totaling 2,580 GPU-hours. 

The cost of interactive RL rollouts is incurred when training the teacher. Its saved demonstrations can then be reused across student SFT runs, and consolidation requires no repeated teacher scoring of student-generated trajectories. 

#### **3.3.2 Specialize with SFT, Then Merge** 

For specialists developed through SFT, we consolidate their capabilities directly in weight space. Alongside the general incremental run, we train two task-specific SFT continuations from the same joint checkpoint. The single-application data emphasizes satisfying combinations of policy obligations throughout a trajectory, while the cross-application data additionally emphasizes tool discovery, evidence reconciliation, and dependent actions across systems. Separate runs let us tune the training schedule for each dataset. In our experiments, training on the single-application data at a higher learning rate for more epochs yielded larger gains, while training on the cross-application data worked better at a lower learning rate. We use a learning rate of 2 _×_ 10<sup>_−_5</sup> for five epochs for the single-application continuation and 5 _×_ 10<sup>_−_6</sup> for three epochs for the cross-application continuation. 

Weight merging has been studied in connection with linear mode connectivity and regularization across finetuned models (Frankle et al., 2020; Wortsman et al., 2022a,b; Ramé et al., 2024). We use MergeKit (Goddard et al., 2024) to consolidate the two specialists through task arithmetic (Ilharco et al., 2023). Their shared joint SFT checkpoint serves as the reference model _M_ ref. Given specialist checkpoints _Mi_ , we construct 



<!-- Start of picture text -->
M merged =  M ref + ∑︂ αi ( Mi − M ref) , (2)<br>i<br><!-- End of picture text -->

where _Mi − M_ ref is the update learned by specialist _i_ and _αi_ controls its contribution. The coefficients can be set independently; weighted averaging is recovered when their sum is one. We apply both workflow updates at full strength ( _α_ single = _α_ cross = 1). 

Table 6 compares the shared joint SFT checkpoint, the general incremental SFT run, the single-application and cross-application specialists, and the task-arithmetic merge of those two specialists on a few representative benchmarks to assess the effects of specialization and merging, alongside their SFT compute. The full evaluation of the final model is presented in the Benchmark Results section. 

The task-arithmetic merge outperforms both workflow specialists and the general incremental SFT model on all three representative benchmarks, consolidating their complementary gains into one checkpoint. The merge requires no additional rollouts, teacher scoring, or consolidation training, and retains the same inference architecture. 

13 

**Table 6** SFT compute and performance on representative benchmarks. The task-arithmetic merge combines the single-application and cross-application specialists. 

|Model|SFT<br>GPU-hours|AutomationBench|EnterpriseOps<br>Gym v1.1|_τ_ <sup>3</sup>-Banking|
|---|---|---|---|---|
|Joint SFT|6,915.3|24.00|51.72|36.80|
|General incremental SFT|1,714.4|37.00|57.96|37.24|
|Single-application SFT (epoch 5)|672.0|28.50|58.15|37.50|
|Cross-application SFT (epoch 3)|640.5|34.00|51.60|38.80|
|Task-arithmetic merge|1,312.5|39.50|59.23|43.10|



The joint row reports the shared joint SFT cost; other rows report additional SFT cost beyond that checkpoint. The merge counts the combined cost of both specialists. GPU-hours cover full continuation runs on H100 GPUs. Scores are percentages; EnterpriseOps Gym v1.1 covers three domains. 

### **3.4 Model-Guided Merging** 

The workflow specialist produced by the merge in Section 3.3.2 exhibited a change in reasoning behavior: it revisited intermediate conclusions more frequently and, in some execution environments, such as incident resolution, reached the turn limit before completing the workflow. We used a merge loop driven by a larger model to investigate this behavior and construct a merge that combined the specialist’s workflow capabilities with the generalist’s reasoning behavior. 

We gave the merge loop access to checkpoints, GPUs, and evaluation tools to analyze routing patterns, construct candidate merges, and use evaluation results to guide subsequent candidates. Candidates were restricted to copying or blending components from the supplied parent checkpoints, without additional training. Across the search, the loop constructed approximately 30 candidates and ran 22 through full evaluations. It ran forward passes on recorded trajectories to compare how often each expert was selected when processing incident-resolution and workflow examples. For each layer _l_ and expert _e_ , it computed 



<!-- Start of picture text -->
p I m,l,e +  ϵ<br>sl,e = 1 2 m∈{ ∑︂ S,G} log p W m,l,e +  ϵ, (3)<br><!-- End of picture text -->

where _S_ and _G_ denote the specialist and generalist, respectively, and _ϵ_ = 1 _/_ 4096 is a smoothing constant. The terms _p_<sup>_I_</sup> _m,l,e_<sup>and</sup><sup>_pW_</sup> _m,l,e_<sup>aretheexpert’smeandispatchfrequenciesinincident-resolutionandworkflow</sup> contexts, respectively. The merge loop used these scores to rank experts within each layer. 

It then constructed the final checkpoint with 32 generalist experts and 96 workflow-specialist experts per layer, taking shared weights, including attention and routers, from the generalist. This checkpoint forms the **final Apriel Agent model** . Appendix C describes expert selection and checkpoint verification. 

The final checkpoint retained the generalist’s reasoning behavior while incorporating the specialist’s workflow capabilities, helping it complete workflows within the turn budget. This adjusted model behavior through expert selection and weight replacement without an additional training run. Table 7 compares the final merge with its two parents on held-out tasks. The merge approached the specialist’s workflow success while recovering most of the generalist’s incident-resolution performance. 

**Table 7** Parent and final-merge performance on held-out workflow and incident-resolution subsets that were not used for candidate selection. Scores are percentages. 

|Model|Workflow success|Incident resolution|
|---|---|---|
|Workflow specialist|36.16|1.33|
|Generalist|33.48|37.44|
|Final merge (Apriel Agent Preview)|35.71|35.44|



14 

## **4 Training Configuration and Experimental Findings** 

### **4.1 SFT Data and Training Configuration** 

The SFT recipe consists of a joint run on a broad mixture of enterprise tasks and core agent capabilities, followed by three independent incremental runs from a shared checkpoint. Two continuations specialize in single-application and cross-application workflows, respectively; the third uses a more general mixture spanning workflows, incident resolution, and knowledge-grounded support. Each continuation starts with fresh optimizer state. All runs include text replay, with the incremental runs sharing the same replay subset. 

We use Fast-LLM for full-parameter SFT with bfloat16 (BF16) mixed precision, AdamW, a maximum sequence length of 64,000 tokens, and cosine learning-rate decay. All SFT runs use a global batch size of approximately 4M tokens. Table 8 summarizes the run-specific settings and compute. 

The joint SFT run and three incremental continuations used approximately 9,942 H100 GPU-hours in total. Appendix A provides data sizes, replay proportions, and the remaining optimization, masking, and packing settings. 

### **4.2 Findings from the Training Experiments** 

**Timing of harder tasks.** The workflow ablations suggest that harder examples are more useful once joint SFT has established a shared foundation. When we reserved those examples for incremental SFT instead of including them in both stages, AutomationBench rose from 21.83% to 34.00% and EnterpriseOps Gym v1.1 rose from 55.53% to 58.85% in the respective ablations. 

**Combining specialist gains.** Specialization gives us two ways to improve a shared model. Demonstrations from an RL teacher transfer some of its gains through supervised training, raising the internal technical-support score from 74.7 to 78.7. Task arithmetic combines capabilities learned in separate SFT runs without a further training stage. The merge outperformed both workflow specialists on all three representative evaluations, scoring 43.10% on _τ_<sup>3</sup> -Banking compared with 38.80% for the stronger specialist. 

**Retention of base-model capabilities.** Base-model replay is an inexpensive way to support retention during SFT. We reuse saved generations as training examples, so replay requires no additional teacher forward passes during fine-tuning. The control results (Section 5.2) show that the final model retains Gemma’s broader capabilities alongside its gains on enterprise tasks. 

## **5 Benchmark Results** 

We use enterprise agentic benchmarks to measure end-to-end execution on enterprise capabilities addressed by post-training. Control benchmarks compare the base model with the final model to assess retention of broader agentic and general capabilities. 

We follow each model provider’s recommended inference settings, enabling reasoning and selecting the highest supported reasoning effort where available. Apriel Agent uses the same inference settings as Gemma-4-26BA4B-it. 

### **5.1 Enterprise Agentic Benchmarks** 

We evaluate Apriel Agent on eight enterprise agentic benchmarks spanning conversational customer service, cross-application automation, stateful enterprise operations, data science, skill-conditioned task execution, and terminal-based enterprise agents. _τ_<sup>3</sup> Telecom and Banking evaluate multi-turn customer-service agents that interact with simulated users, follow domain policies, and use tools through benchmark-specific ReAct-style agent loops (Yao et al., 2024; Barres et al., 2025); the banking domain additionally requires grounding in unstructured knowledge (Shi et al., 2026). AutomationBench evaluates cross-application workflows over REST APIs using a task-specific runner, requiring endpoint discovery, policy adherence, and correct updates across 

15 

**Table 8** SFT configuration and compute on NVIDIA H100 80 GB GPUs. 

|Training run|Epochs|Peak learning rate|Allocated GPU-hours|
|---|---|---|---|
|Joint SFT|4|2_×_10<sup>_−_5</sup>|6,915.3|
|Single-application|5|2_×_10<sup>_−_5</sup>|672.0|
|Cross-application|3|5_×_10<sup>_−_6</sup>|640.5|
|General mixture|3|7_._5_×_10<sup>_−_6</sup>|1,714.4|



GPU-hours are computed from allocated GPU count and elapsed job time, including startup, checkpointing, and model export. 

systems (Shepard & Salimans, 2026); we report strict pass rate on its public task set. EnterpriseOps-Gym v1.1 uses a benchmark-specific ReAct-style agent loop to evaluate stateful, multi-step planning and tool use in resettable enterprise environments, with programmatic verification of the resulting application state (Malay et al., 2026; ServiceNow CoreAI, 2026). DSBench uses Stirrup v0.2.0 (Artificial Analysis, 2025) to evaluate realistic end-to-end data-analysis and modeling tasks (Jing et al., 2024). SkillsBench uses OpenHands CLI v1.16.0 (Wang et al., 2025) to measure performance on expertise-heavy tasks supported by curated procedural skills (Li et al., 2026), while StarShell uses OpenHands v1.66.0 (Wang et al., 2025) to evaluate terminal agents that interact directly with enterprise-platform APIs (Bechard et al., 2026). We also evaluate knowledge-grounded technical support on an internal question-answering benchmark using a task-specific evaluation runner. 

**Table 9** Results on target enterprise agentic benchmarks. Scores are means over three runs, expressed as percentages; where shown, _±_ denotes the standard deviation. AutomationBench reports strict pass rate on the public task set. Models use provider-recommended inference settings, with reasoning enabled and the highest supported reasoning effort where available. 

|**Model**|**_τ_ **<sup>**3**</sup><br>**Banking**|**_τ_ **<sup>**3**</sup><br>**Telecom**|**Automation**<br>**Bench**|**EOps**<br>**v1.1**|**DSBench**|**StarShell**|**SkillsBench**<br>**invocation rate**|**Support QA**<br>**(internal)**|
|---|---|---|---|---|---|---|---|---|
|_Reference models_|||||||||
|Inkling 2 Mini 26B A3.4B|42_._96_±_2_._59|92_._11_±_0_._88|28_._28_±_1_._11|57_._26_±_0_._99|85_._26_±_0_._75|23_._43_±_1_._85|62_._8|76_._43_±_3_._89|
|Nemotron 3.5 Super VL 120B A20B|21_._31_±_2_._14|87_._43_±_3_._96|8_._78_±_0_._54|40_._24_±_2_._73|86_._62_±_1_._24|16_._36_±_2_._62|6_._5|78_._67_±_0_._65|
|Muse Glimmer|37_._91_±_4_._90|97_._66_±_1_._01|13_._67_±_0_._93|51_._67_±_2_._25|79_._83_±_0_._43|36_._16_±_0_._29|47_._9|65_._56_±_1_._39|
|Flint v1.1|42_._90_±_2_._14|85_._38_±_1_._34|6_._22_±_0_._19|36_._97_±_1_._08|64_._23_±_0_._54|2_._22_±_0_._87|22_._6|74_._89_±_1_._39|
|Beam 1.0 501B A23B|38_._83_±_2_._60|96_._78_±_3_._08|38_._83_±_1_._59|64_._72_±_0_._48|86_._62_±_0_._25|76_._36_±_0_._52|26_._8|81_._78_±_5_._67|
|Qwen 3.8 27B|51_._89_±_2_._60|97_._95_±_0_._51|38_._39_±_1_._26|65_._43_±_2_._19|88_._56_±_0_._81|21_._52_±_3_._21|63_._2|74_._89_±_3_._36|
|Qwen 4 35B A3B|46_._74_±_3_._46|97_._08_±_2_._03|52_._72_±_0_._25|61_._62_±_2_._83|89_._77_±_1_._22|48_._28_±_1_._22|79_._6|57_._77_±_2_._04|
|DeepSeek V4.1 Flash 285B A13B–1017|45_._70_±_1_._57|99_._42_±_0_._51|55_._78_±_0_._48|77_._99_±_1_._89|91_._84_±_0_._43|70_._51_±_1_._37|60_._5|81_._11_±_2_._69|
|_Gemma models_|||||||||
|Gemma 26B A4B IT|15_._12_±_1_._19|66_._67_±_1_._52|13_._50_±_0_._47|33_._99_±_3_._01|56_._29_±_0_._33|33_._33_±_1_._09|31_._4|58_._44_±_3_._29|
|Gemma 31B IT|17_._59_±_1_._91|85_._67_±_3_._55|16_._44_±_1_._02|40_._72_±_1_._29|75_._75_±_1_._62|45_._56_±_1_._43|60_._1|73_._11_±_1_._02|
|**Apriel Agent Preview**|40_._55_±_2_._60|96_._49_±_1_._52|38_._83_±_1_._20|58_._63_±_2_._20|76_._25_±_0_._75|79_._49_±_0_._93|56_._7|80_._9_±_3_._65|



The gains extend across workflow execution, policy-governed customer service, knowledge-grounded support, and spreadsheet analysis, with improvements over the Gemma base on every enterprise evaluation. Apriel Agent outperforms Inkling 2 Mini and Nemotron 3.5 Super VL on AutomationBench, EnterpriseOps Gym v1.1, and _τ_<sup>3</sup> -Telecom. It matches Beam on AutomationBench and exceeds it on _τ_<sup>3</sup> -Banking, where it also outperforms Nemotron and remains competitive with Inkling. For spreadsheet analysis, it reaches Gemma 31B’s performance on DSBench. It also ranks among the strongest evaluated models on our internal knowledge-grounded support benchmark, approaching Beam’s performance. 

### **5.2 Control Benchmarks** 

We evaluate retention of the base model’s broader capabilities using control benchmarks spanning instruction following, reasoning, coding, multilinguality, safety, and multimodal understanding. These evaluations compare Apriel Agent with the out-of-the-box Gemma model under matched inference settings. The results indicate broad retention of the base model’s capabilities, with variation across individual benchmarks. Controlbenchmark descriptions and results are provided in Appendix D. 

16 

## **6 Conclusion** 

The experiments with Apriel Agent show how to make effective use of a modest post-training budget by designing both the data and its use around the capabilities we want to improve. Task selection concentrates supervision on verifiable problems that expose the model’s weaknesses, while staged training makes harder examples more effective. Specialization provides complementary improvements that can be consolidated through saved demonstrations and weight merging. Replay supports retention of the base model’s broader capabilities without additional teacher forward passes during fine-tuning. 

Building on Gemma’s multilingual and multimodal strengths, Apriel Agent extends its capabilities across enterprise workflows, policy-governed customer service, knowledge-grounded support, and spreadsheet analysis. The reported training runs used approximately 12,500 H100 GPU-hours, with student training centered on supervised fine-tuning. The merge loop further demonstrates how a model can contribute to checkpoint analysis and construction, balancing complementary behaviors without another training run. Together, these findings show that developing capable enterprise agents depends on more than the volume of training data or compute: carefully chosen supervision and effective training strategies can deliver substantial improvements within a modest budget. 

## **7 Limitations** 

Our findings on data selection, training schedules, and model consolidation are based on experiments with Gemma 4 in the enterprise environments evaluated here. 

The reported GPU-hours cover supervised fine-tuning and RL teacher training and exclude data generation, verification, and development experiments. 

The model can struggle to follow some explicit constraints consistently throughout a trajectory. Improving adherence to these constraints is an area for further development. 

## **8 Contributors** 

**Core Contributors** Shruthan Radhakrishna, Esakkivel Esakkiraja, Masoud Hashemi, Khalil Slimi, Akintunde Oladipo, Pulkit Pattnaik, Kelechi Ogueji, Jagath Sai Narayana Kakaraparty, Shashank Maiya, Saloni Mittal, Avi Bhattacharya, Dhruv Jhamb 

**Contributors** Aman Tiwari, Akshay Kalkunte, Jash Shah, Tara Bogavelli, Hoang Nguyen, Nishanth Madhusudhan, Vishal Juneja, Anusha Nadigepu, Graciella Hu 

**Leadership** Sagar Davasam, Nitin Aggarwal, Sridhar Krishna Nemala, Srinivas Sunkara 

**Acknowledgments** We thank Joel Lamy-Poirier for his support on Fast-LLM. We also thank Sai Rajeswar Mudumba, Orlando Marquez, Denis Akhiyarov, Segan Subramanian, Anil Madamala, Vikas Yadav and Valérie Bécaert for their invaluable support. 

17 

## **References** 

- Artificial Analysis. Stirrup: The lightweight framework for building agents. GitHub repository, 2025. URL [https:](https://github.com/ArtificialAnalysis/Stirrup) [//github.com/ArtificialAnalysis/Stirrup.](https://github.com/ArtificialAnalysis/Stirrup) Accessed December 9, 2026. 

- Artificial Analysis. Comparison of open source models: Intelligence index. [https://artificialanalysis.ai/models/](https://artificialanalysis.ai/models/open-source) [open-source,](https://artificialanalysis.ai/models/open-source) 2026a. 

- Artificial Analysis. Global-MMLU-Lite benchmark. Artificial Analysis, 2026b. URL [https://artificialanalysis.ai/](https://artificialanalysis.ai/evaluations/global-mmlu-lite) [evaluations/global-mmlu-lite.](https://artificialanalysis.ai/evaluations/global-mmlu-lite) 

- Artificial Analysis. Inkling 2 Mini: Intelligence, performance & price analysis. [https://artificialanalysis.ai/models/](https://artificialanalysis.ai/models/inkling-2-mini) [inkling-2-mini,](https://artificialanalysis.ai/models/inkling-2-mini) 2026c. 

- Chaithanya Bandi, Razvan-Gabriel Dumitru, Ben Hertzberg, Divyansh Agarwal, Geobio Boo, Tejas Polakam, Sami Hassaan, Jeff Da, HiJae Kim, Vipul Gupta, Manasi Sharma, Andrew Park, Martin Dimakis, Ernesto Gabriel Hernandez Montoya, Dan Rambado, Ivan Salazar, Rafael Cruz, MohammadHossein Rezaei, Chetan Rane, Ben Levin, Daniel Yue Zhang, Brad Kenstler, and Bing Liu. MCP-Atlas: A large-scale benchmark for tool-use competency with real MCP servers. _arXiv preprint arXiv:2602.00933_ , 2026. URL [https://arxiv.org/abs/2602.00933.](https://arxiv.org/abs/2602.00933) 

- Victor Barres, Honghua Dong, Soham Ray, Xujie Si, and Karthik Narasimhan. _τ_<sup>2</sup> -bench: Evaluating conversational agents in a dual-control environment. _arXiv preprint arXiv:2506.07982_ , 2025. URL [https://arxiv.org/abs/2506.](https://arxiv.org/abs/2506.07982) [07982.](https://arxiv.org/abs/2506.07982) 

- Patrice Bechard, Orlando Marquez Ayala, Emily Chen, Jordan Skelton, Sagar Davasam, Srinivas Sunkara, Vikas Yadav, and Sai Rajeswar. Terminal agents suffice for enterprise automation. _Transactions on Machine Learning Research_ , 2026. URL [https://arxiv.org/abs/2604.00073.](https://arxiv.org/abs/2604.00073) 

- Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D. Kaplan, Prafulla Dhariwal, et al. Language models are few-shot learners. In _Advances in Neural Information Processing Systems (NeurIPS)_ , 2020. 

- Howard Chen, Noam Razin, Karthik Narasimhan, and Danqi Chen. Retaining by doing: The role of on-policy data in mitigating forgetting. In _Proceedings of the 43rd International Conference on Machine Learning_ , 2026. URL [https://arxiv.org/abs/2510.18874.](https://arxiv.org/abs/2510.18874) 

- Kaustubh Deshpande, Ved Sirdeshmukh, Johannes Baptist Mols, Lifeng Jin, Ed-Yeremai Hernandez-Cardona, Dean Lee, Jeremy Kritz, Willow E. Primack, Summer Yue, and Chen Xing. MultiChallenge: A realistic multi-turn conversation evaluation benchmark challenging to frontier LLMs. In _Findings of the Association for Computational Linguistics: ACL 2025_ , pp. 18632–18702. Association for Computational Linguistics, 2025. doi: 10.18653/v1/2025.findings-acl.958. URL [https://aclanthology.org/2025.findings-acl.958/.](https://aclanthology.org/2025.findings-acl.958/) 

- Shengyuan Ding, Shenxi Wu, Xiangyu Zhao, Yuhang Zang, Haodong Duan, Xiaoyi Dong, Pan Zhang, Yuhang Cao, Dahua Lin, and Jiaqi Wang. MM-IFEngine: Towards multimodal instruction following. _arXiv preprint arXiv:2504.07957_ , 2025. URL [https://arxiv.org/abs/2504.07957.](https://arxiv.org/abs/2504.07957) 

- Esakkivel Esakkiraja, Shruthan Radhakrishna, Denis Akhiyarov, and Sagar Davasam. AutoSynthData: Generating training data for enterprise agents. _HuggingFace_ , 2026. URL [https://huggingface.co/blog/ServiceNow-AI/](https://huggingface.co/blog/ServiceNow-AI/autosynthdata) [autosynthdata.](https://huggingface.co/blog/ServiceNow-AI/autosynthdata) 

- Jonathan Frankle, Gintare Karolina Dziugaite, Daniel M. Roy, and Michael Carbin. Linear mode connectivity and the lottery ticket hypothesis. In _Thirty-seventh International Conference on Machine Learning (ICML)_ , 2020. URL [https://arxiv.org/abs/1912.05671.](https://arxiv.org/abs/1912.05671) 

- Ling Fu, Zhebin Kuang, Jiajun Song, Mingxin Huang, Biao Yang, Yuzhe Li, Linghao Zhu, Qidi Luo, Xinyu Wang, Hao Lu, Zhang Li, Guozhi Tang, Bin Shan, Chunhui Lin, Qi Liu, Binghong Wu, Hao Feng, Hao Liu, Can Huang, Jingqun Tang, Wei Chen, Lianwen Jin, Yuliang Liu, and Xiang Bai. OCRBench v2: An improved benchmark for evaluating large multimodal models on visual text localization and reasoning. _arXiv preprint arXiv:2501.00321_ , 2025. URL [https://arxiv.org/abs/2501.00321.](https://arxiv.org/abs/2501.00321) 

- Gemma-Team, Sherif El Abd, Vaibhav Aggarwal, Robin Algayres, Alek Andreev, Olivier Bachem, Ian Ballantyne, Cormac Brick, Victor Cărbune, Michelle Casbon, et al. Gemma 4 technical report. _arXiv preprint arXiv:2607.02770_ , 2026. 

- Charles Goddard, Shamane Siriwardhana, Malikeh Ehghaghi, Luke Meyers, Vladimir Karpukhin, Brian Benedict, Mark McQuade, and Jacob Solawetz. Arcee’s MergeKit: A toolkit for merging large language models. In _Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track_ , pp. 

18 

477–485. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.emnlp-industry.36. URL [https:](https://aclanthology.org/2024.emnlp-industry.36/) [//aclanthology.org/2024.emnlp-industry.36/.](https://aclanthology.org/2024.emnlp-industry.36/) 

- Shahriar Golchin and Mihai Surdeanu. Time travel in llms: Tracing data contamination in large language models. In _International Conference on Learning Representations (ICLR)_ , 2024. 

- Tianrui Guan, Fuxiao Liu, Xiyang Wu, Ruiqi Xian, Zongxia Li, Xiaoyu Liu, Xijun Wang, Lichang Chen, Furong Huang, Yaser Yacoob, Dinesh Manocha, and Tianyi Zhou. HallusionBench: An advanced diagnostic suite for entangled language hallucination and visual illusion in large vision-language models. _arXiv preprint arXiv:2310.14566_ , 2023. URL [https://arxiv.org/abs/2310.14566.](https://arxiv.org/abs/2310.14566) 

- Yun He, Di Jin, Chaoqi Wang, Chloe Bi, Karishma Mandyam, Hejia Zhang, Chen Zhu, Ning Li, Tengyu Xu, Hongjiang Lv, Shruti Bhosale, Chenguang Zhu, Karthik Abinav Sankararaman, Eryk Helenowski, Melanie Kambadur, Aditya Tayade, Hao Ma, Han Fang, and Sinong Wang. Multi-IF: Benchmarking LLMs on multi-turn and multilingual instructions following. _arXiv preprint arXiv:2410.15553_ , 2024. URL [https://arxiv.org/abs/2410.15553.](https://arxiv.org/abs/2410.15553) 

- Gabriel Ilharco, Marco Tulio Ribeiro, Mitchell Wortsman, Suchin Gururangan, Ludwig Schmidt, Hannaneh Hajishirzi, and Ali Farhadi. Editing models with task arithmetic. In _Eleventh International Conference on Learning Representations (ICLR)_ , 2023. URL [https://arxiv.org/abs/2212.04089.](https://arxiv.org/abs/2212.04089) 

- Declan Jackson, William Keating, George Cameron, and Micah Hill-Smith. AA-Omniscience: Evaluating crossdomain knowledge reliability in large language models. _arXiv preprint arXiv:2511.13029_ , 2025. URL [https:](https://arxiv.org/abs/2511.13029) [//arxiv.org/abs/2511.13029.](https://arxiv.org/abs/2511.13029) 

- Naman Jain, King Han, Alex Gu, Wen-Ding Li, Fanjia Yan, Tianjun Zhang, Sida Wang, Armando Solar-Lezama, Koushik Sen, and Ion Stoica. LiveCodeBench: Holistic and contamination free evaluation of large language models for code. In _International Conference on Learning Representations_ , 2025. URL [https://arxiv.org/abs/2403.07974.](https://arxiv.org/abs/2403.07974) 

- Liqiang Jing, Zhehui Huang, Xiaoyang Wang, Wenlin Yao, Wenhao Yu, Kaixin Ma, Hongming Zhang, Xinya Du, and Dong Yu. DSBench: How far are data science agents from becoming data science experts? _arXiv preprint arXiv:2409.07703_ , 2024. URL [https://arxiv.org/abs/2409.07703.](https://arxiv.org/abs/2409.07703) 

- Polina Kirichenko, Mark Ibrahim, Kamalika Chaudhuri, and Samuel J. Bell. AbstentionBench: Reasoning LLMs fail on unanswerable questions. In _Advances in Neural Information Processing Systems_ , 2025. URL [https:](https://papers.neurips.cc/paper_files/paper/2025/hash/fb122bfc3f0127a94ded048b5b03496f-Abstract-Datasets_and_Benchmarks_Track.html) [//papers.neurips.cc/paper_files/paper/2025/hash/fb122bfc3f0127a94ded048b5b03496f-Abstract-Datasets_](https://papers.neurips.cc/paper_files/paper/2025/hash/fb122bfc3f0127a94ded048b5b03496f-Abstract-Datasets_and_Benchmarks_Track.html) [and_Benchmarks_Track.html.](https://papers.neurips.cc/paper_files/paper/2025/hash/fb122bfc3f0127a94ded048b5b03496f-Abstract-Datasets_and_Benchmarks_Track.html) 

- Christina Q. Knight, Kaustubh Deshpande, Ved Sirdeshmukh, Meher Mankikar, Scale Red Team, SEAL Research Team, and Julian Michael. FORTRESS: Frontier risk evaluation for national security and public safety. _arXiv preprint arXiv:2506.14922_ , 2025. URL [https://arxiv.org/abs/2506.14922.](https://arxiv.org/abs/2506.14922) 

- Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You, Zonglin Di, Yifeng He, et al. SkillsBench: Benchmarking how well agent skills work across diverse tasks. _arXiv preprint arXiv:2602.12670_ , 2026. 

- Zekun Li, Shinda Huang, Jiangtian Wang, Nathan Zhang, Antonis Antoniades, Wenyue Hua, Kaijie Zhu, Sirui Zeng, Chi Wang, William Yang Wang, and Xifeng Yan. SOPBench: Evaluating language agents at following standard operating procedures and constraints. _arXiv preprint arXiv:2503.08669_ , 2025. URL [https://arxiv.org/abs/2503.08669.](https://arxiv.org/abs/2503.08669) 

- Ling Team. Every step evolves: Scaling reinforcement learning for trillion-scale thinking model, 2025. URL [https:](https://arxiv.org/abs/2510.18855) [//arxiv.org/abs/2510.18855.](https://arxiv.org/abs/2510.18855) IcePop off-policy importance-sampling truncation. 

- Zichen Liu, Changyu Chen, Wenjun Li, Penghui Qi, Tianyu Pang, Chao Du, Wee Sun Lee, and Min Lin. Understanding r1-zero-like training: A critical perspective. _arXiv preprint arXiv:2503.20783_ , 2025. 

- Pan Lu, Hritik Bansal, Tony Xia, Jiacheng Liu, Chunyuan Li, Hannaneh Hajishirzi, Hao Cheng, Kai-Wei Chang, Michel Galley, and Jianfeng Gao. MathVista: Evaluating mathematical reasoning of foundation models in visual contexts. _arXiv preprint arXiv:2310.02255_ , 2023. URL [https://arxiv.org/abs/2310.02255.](https://arxiv.org/abs/2310.02255) 

- Wenhan Ma, Jianyu Wei, Liang Zhao, Hailin Zhang, Bangjun Xiao, Lei Li, Qibin Yang, Bofei Gao, Yudong Wang, Rang Li, Jinhao Dong, Zhifang Sui, and Fuli Luo. MOPD: Multi-teacher on-policy distillation for capability integration in LLM post-training. _arXiv preprint arXiv:2606.30406_ , 2026. URL [https://arxiv.org/abs/2606.30406.](https://arxiv.org/abs/2606.30406) 

- Shiva Krishna Reddy Malay, Shravan Nayak, Jishnu Sethumadhavan Nair, Sagar Davasam, Aman Tiwari, Sathwik Tejaswi Madhusudhan, Sridhar Krishna Nemala, Srinivas Sunkara, and Sai Rajeswar. EnterpriseOps-Gym: Environments and evaluations for stateful agentic planning and tool use in enterprise settings. _arXiv preprint arXiv:2603.13594_ , 2026. URL [https://arxiv.org/abs/2603.13594.](https://arxiv.org/abs/2603.13594) 

19 

- Martin Marek, Dongkyu Cho, Shikai Qiu, Rumi Chunara, Pavel Izmailov, and Andrew Gordon Wilson. Forgetting in language models: Capacity, optimization, and self-generated replay. _arXiv preprint arXiv:2605.26097_ , 2026. URL [https://arxiv.org/abs/2605.26097.](https://arxiv.org/abs/2605.26097) 

- Ahmed Masry, Mohammed Saidul Islam, Mahir Ahmed, Aayush Bajaj, Firoz Kabir, Aaryaman Kartha, Md Tahmid Rahman Laskar, Mizanur Rahman, Shadikur Rahman, Mehrad Shahmohammadi, Megh Thakkar, Md Rizwan Parvez, Enamul Hoque, and Shafiq Joty. ChartQAPro: A more diverse and challenging benchmark for chart question answering. _arXiv preprint arXiv:2504.05506_ , 2025. URL [https://arxiv.org/abs/2504.05506.](https://arxiv.org/abs/2504.05506) 

- Mathematical Association of America. 2025–26 AIME thresholds are now available. MAA American Mathematics Competitions, December 2025. URL [https://maa.org/news/2025-26-aime-thresholds-are-now-available/.](https://maa.org/news/2025-26-aime-thresholds-are-now-available/) AIME I administered February 5, 2026; AIME II administered February 11, 2026. 

- Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi, Jeong Yeon Shin, Thomas Walshe, E. Kelly Buchanan, et al. Terminal-Bench: Benchmarking agents on hard, realistic tasks in command line interfaces. _arXiv preprint arXiv:2601.11868_ , 2026. URL [https://arxiv.org/abs/2601.11868.](https://arxiv.org/abs/2601.11868) 

- NVIDIA. Nemotron 3.5 Super: MOPD (stage 2.3). NVIDIA Nemotron Documentation, 2026. URL [https://docs.](https://docs.nvidia.com/nemotron/nightly/nemotron/super35/rl/mopd.html) [nvidia.com/nemotron/nightly/nemotron/super35/rl/mopd.html.](https://docs.nvidia.com/nemotron/nightly/nemotron/super35/rl/mopd.html) 

- NVIDIA NeMo. NeMo AutoModel. [https://github.com/nvidia-nemo/automodel,](https://github.com/nvidia-nemo/automodel) 2025a. 

- NVIDIA NeMo. NeMo Gym: Agentic reinforcement learning environments. [https://github.com/NVIDIA-NeMo/gym,](https://github.com/NVIDIA-NeMo/gym) 2025b. 

- NVIDIA NeMo. NeMo RL: Scalable reinforcement learning library for LLMs. [https://github.com/nvidia-nemo/rl,](https://github.com/nvidia-nemo/rl) 2025c. 

- Linke Ouyang, Yuan Qu, Hongbin Zhou, Jiawei Zhu, Rui Zhang, Qunshu Lin, Bin Wang, Zhiyuan Zhao, Man Jiang, Xiaomeng Zhao, Jin Shi, Fan Wu, Pei Chu, Minghao Liu, Zhenxiang Li, Chao Xu, Bo Zhang, Botian Shi, Zhongying Tu, and Conghui He. OmniDocBench: Benchmarking diverse PDF document parsing with comprehensive annotations. _arXiv preprint arXiv:2412.07626_ , 2024. URL [https://arxiv.org/abs/2412.07626.](https://arxiv.org/abs/2412.07626) 

- Thanosan Prathifkumar, Noble Saji Mathews, and Meiyappan Nagappan. Does SWE-Bench-Verified test agent ability or model memory? _arXiv preprint arXiv:2512.10218_ , 2025. 

- Valentina Pyatkin, Saumya Malik, Victoria Graf, Hamish Ivison, Shengyi Huang, Pradeep Dasigi, Nathan Lambert, and Hannaneh Hajishirzi. Generalizing verifiable instruction following. _arXiv preprint arXiv:2507.02833_ , 2025. URL [https://arxiv.org/abs/2507.02833.](https://arxiv.org/abs/2507.02833) 

- Shruthan Radhakrishna, Soham Parikh, Gopal Sarda, Anil Turkkan, Quaizar Vohra, Raymond Li, Dhruv Jhamb, Kelechi Ogueji, et al. Apriel-Nemotron-15B-Thinker. _arXiv preprint arXiv:2508.10948_ , 2025a. URL [https:](https://arxiv.org/abs/2508.10948) [//arxiv.org/abs/2508.10948.](https://arxiv.org/abs/2508.10948) 

- Shruthan Radhakrishna, Aman Tiwari, Aanjaneya Shukla, Masoud Hashemi, Rishabh Maheshwary, Shiva Krishna Reddy Malay, Jash Mehta, Pulkit Pattnaik, et al. Apriel-1.5-15B-Thinker. _arXiv preprint arXiv:2510.01141_ , 2025b. URL [https://arxiv.org/abs/2510.01141.](https://arxiv.org/abs/2510.01141) 

- Alexandre Ramé, Johan Ferret, Nino Vieillard, Robert Dadashi, Léonard Hussenot, Pierre-Louis Cedoz, Pier Giuseppe Sessa, Sertan Girgin, Arthur Douillard, and Olivier Bachem. Warp: On the benefits of weight averaged rewarded policies. _arXiv preprint arXiv:2406.16768_ , 2024. URL [https://arxiv.org/abs/2406.16768.](https://arxiv.org/abs/2406.16768) 

- Gerard Salton and Christopher Buckley. Term-weighting approaches in automatic text retrieval. _Information Processing & Management_ , 24(5):513–523, 1988. doi: 10.1016/0306-4573(88)90021-0. 

- ServiceNow. Fast-LLM: Fast and scalable LLM training framework. [https://github.com/ServiceNow/Fast-LLM,](https://github.com/ServiceNow/Fast-LLM) 2024. 

- ServiceNow CoreAI. EnterpriseOps Gym v1.1. Hugging Face Spaces, 2026. URL [https://huggingface.co/spaces/](https://huggingface.co/spaces/ServiceNow-AI/enterpriseops-gym-v1.1) [ServiceNow-AI/enterpriseops-gym-v1.1.](https://huggingface.co/spaces/ServiceNow-AI/enterpriseops-gym-v1.1) 

- Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. Deepseekmath: Pushing the limits of mathematical reasoning in open language models. _arXiv preprint arXiv:2402.03300_ , 2024. 

- Daniel Shepard and Robin Salimans. Automationbench. _arXiv preprint arXiv:2604.18934_ , 2026. 

20 

- Quan Shi, Alexandra Zytek, Pedram Razavi, Karthik Narasimhan, and Victor Barres. _τ_ -knowledge: Evaluating conversational agents over unstructured knowledge. _arXiv preprint arXiv:2603.04370_ , 2026. URL [https://arxiv.](https://arxiv.org/abs/2603.04370) [org/abs/2603.04370.](https://arxiv.org/abs/2603.04370) 

- Shivalika Singh, Angelika Romanou, Clémentine Fourrier, David I. Adelani, Jian Gang Ngui, Daniel Vila-Suero, Peerat Limkonchotiwat, Kelly Marchisio, Wei Qi Leong, Yosephine Susanto, Raymond Ng, Shayne Longpre, Wei-Yin Ko, Sebastian Ruder, Madeline Smith, Antoine Bosselut, Alice Oh, Andre F. T. Martins, Leshem Choshen, Daphne Ippolito, Enzo Ferrante, Marzieh Fadaee, Beyza Ermis, and Sara Hooker. Global MMLU: Understanding and addressing cultural and linguistic biases in multilingual evaluation. _arXiv preprint arXiv:2412.03304_ , 2024. URL [https://arxiv.org/abs/2412.03304.](https://arxiv.org/abs/2412.03304) 

- Alexandra Souly, Qingyuan Lu, Dillon Bowen, Tu Trinh, Elvis Hsieh, Sana Pandey, Pieter Abbeel, Justin Svegliato, Scott Emmons, Olivia Watkins, and Sam Toyer. A StrongREJECT for empty jailbreaks. _arXiv preprint arXiv:2402.10260_ , 2024. URL [https://arxiv.org/abs/2402.10260.](https://arxiv.org/abs/2402.10260) 

- Aman Tiwari, Akshay Kalkunte, Akintunde Oladipo, Jash Shah, Tara Bogavelli, Hoang Nguyen, Nishanth Madhusudhan, Vishal Juneja, et al. Apriel Voice 27B Preview: An open model for speech, reasoning, and tool use. _arXiv preprint arXiv:2610.40738_ , 2026. URL [https://arxiv.org/abs/2610.40738.](https://arxiv.org/abs/2610.40738) 

- Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, et al. Llama 2: Open foundation and fine-tuned chat models. _arXiv preprint arXiv:2307.09288_ , 2023. 

- Henrique Schechter Vera, Sahil Dua, Biao Zhang, Daniel Salz, Ryan Mullins, Sindhu Raghuram Panyam, Sara Smoot, Iftekhar Naim, Joe Zou, Feiyang Chen, et al. Embeddinggemma: Powerful and lightweight text representations. _arXiv preprint arXiv:2509.20354_ , 2025. 

- Ke Wang, Junting Pan, Weikang Shi, Zimu Lu, Mingjie Zhan, and Hongsheng Li. Measuring multimodal mathematical reasoning with the MATH-Vision dataset. _arXiv preprint arXiv:2402.14804_ , 2024a. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2402.14804) [2402.14804.](https://arxiv.org/abs/2402.14804) 

- Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang Tran, Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian, Daniel Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig. OpenHands: An open platform for AI software developers as generalist agents. In _International Conference on Learning Representations_ , 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/hash/](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html) [a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html.](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html) 

- Yubo Wang, Xueguang Ma, Ge Zhang, Yuansheng Ni, Abhranil Chandra, Shiguang Guo, Weiming Ren, Aaran Arulraj, Xuan He, Ziyan Jiang, Tianle Li, Max Ku, Kai Wang, Alex Zhuang, Rongqi Fan, Xiang Yue, and Wenhu Chen. MMLU-Pro: A more robust and challenging multi-task language understanding benchmark. _arXiv preprint arXiv:2406.01574_ , 2024b. URL [https://arxiv.org/abs/2406.01574.](https://arxiv.org/abs/2406.01574) 

- Zirui Wang, Mengzhou Xia, Luxi He, Howard Chen, Yitao Liu, Richard Zhu, Kaiqu Liang, Xindi Wu, Haotian Liu, Sadhika Malladi, Alexis Chevalier, Sanjeev Arora, and Danqi Chen. CharXiv: Charting gaps in realistic chart understanding in multimodal LLMs. _arXiv preprint arXiv:2406.18521_ , 2024c. URL [https://arxiv.org/abs/2406.](https://arxiv.org/abs/2406.18521) [18521.](https://arxiv.org/abs/2406.18521) 

- Mitchell Wortsman, Gabriel Ilharco, Samir Yitzhak Gadre, Rebecca Roelofs, Raphael Gontijo-Lopes, Ari S. Morcos, Hongseok Namkoong, Ali Farhadi, Yair Carmon, Simon Kornblith, and Ludwig Schmidt. Model soups: averaging weights of multiple fine-tuned models improves accuracy without increasing inference time. In _Thirty-ninth International Conference on Machine Learning (ICML)_ , 2022a. URL [https://arxiv.org/abs/2203.05482.](https://arxiv.org/abs/2203.05482) 

- Mitchell Wortsman, Gabriel Ilharco, Jong Wook Kim, Mike Li, Simon Kornblith, Rebecca Roelofs, Raphael GontijoLopes, Hannaneh Hajishirzi, Ali Farhadi, Hongseok Namkoong, and Ludwig Schmidt. Robust fine-tuning of zero-shot models. In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_ , 2022b. URL [https://arxiv.org/abs/2109.01903.](https://arxiv.org/abs/2109.01903) 

- Xiaomi LLM-Core Team. MiMo-V2-Flash technical report. _arXiv preprint arXiv:2601.02780_ , 2026. URL [https:](https://arxiv.org/abs/2601.02780) [//arxiv.org/abs/2601.02780.](https://arxiv.org/abs/2601.02780) 

- Shuo Yang, Wei-Lin Chiang, Lianmin Zheng, Joseph E. Gonzalez, and Ion Stoica. Rethinking benchmark and contamination for language models with rephrased samples. _arXiv preprint arXiv:2311.04850_ , 2023. 

- Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. _τ_ -bench: A benchmark for tool-agent-user interaction in real-world domains. _arXiv preprint arXiv:2406.12045_ , 2024. 

21 

- Deheng Ye, Zhao Liu, Mingfei Sun, Bei Shi, Peilin Zhao, Hao Wu, Hongsheng Yu, Shaojie Yang, Xipeng Wu, Qingwei Guo, et al. Mastering complex control in moba games with deep reinforcement learning. In _Proceedings of the AAAI Conference on Artificial Intelligence_ , volume 34, pp. 6672–6679, 2020. 

- Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian Fan, Gaohong Liu, Lingjun Liu, et al. Dapo: An open-source llm reinforcement learning system at scale. _arXiv preprint arXiv:2503.14476_ , 2025. 

- Xiang Yue, Tianyu Zheng, Yuansheng Ni, Yubo Wang, Kai Zhang, Shengbang Tong, Yuxuan Sun, Botao Yu, Ge Zhang, Huan Sun, Yu Su, Wenhu Chen, and Graham Neubig. MMMU-Pro: A more robust multi-discipline multimodal understanding benchmark. _arXiv preprint arXiv:2409.02813_ , 2024. URL [https://arxiv.org/abs/2409.02813.](https://arxiv.org/abs/2409.02813) 

- Linghao Zhang, Shilin He, Chaoyun Zhang, Yu Kang, Bowen Li, Chengxing Xie, et al. SWE-bench Goes Live! _arXiv preprint arXiv:2505.23419_ , 2025. 

22 

## **A SFT Implementation Details** 

### **A.1 Data Sizes and Replay Proportions** 

Training examples supervise either a selected assistant turn or multiple assistant turns from a trajectory. Table 10 reports example and token counts per epoch; examples derived from the same trajectory are counted separately. Total tokens include both masked context and supervised spans; supervised tokens count only the spans used in the loss. Replay proportions are reported by token share to distinguish their contribution to total sequence length from their contribution to supervision. 

**Table 10** SFT data sizes per epoch. Single-app and cross-app denote the workflow specialists; mixed denotes the mixed-capability continuation. Replay shares use the corresponding token denominator. B and M denote billion and million tokens. 

|Quantity|Joint|Single-app|Cross-app|Mixed|
|---|---|---|---|---|
|Training examples|525,620|48,941|45,176|122,459|
|Total tokens|6.754B|646.1M|806.2M|2.092B|
|Supervised tokens|794.2M|109.3M|79.1M|162.9M|
|Replay share of total tokens|7.58%|21.05%|16.87%|6.50%|
|Replay share of supervised tokens|35.00%|61.10%|84.41%|41.00%|



### **A.2 Shared Training Settings** 

We use Fast-LLM for full-parameter SFT with bfloat16 (BF16) mixed precision and ZeRO-3. All runs use AdamW with _β_ 1 = 0 _._ 9, _β_ 2 = 0 _._ 999, _ϵ_ = 10<sup>_−_8</sup> , weight decay 0 _._ 01, and gradient-norm clipping at 1 _._ 0. The learning rate follows cosine decay after a warmup of 0.1 epoch. The routed-expert auxiliary loss coefficient is zero. 

We use a maximum sequence length of 64,000 tokens and pack examples with attention isolated between documents. Loss is applied to the designated assistant spans; other conversation turns and tool responses provide masked context. Source-specific masks determine which assistant turns are supervised. 

## **B RL Teacher Training Details** 

We train the language-model backbone of the Gemma-4-26B-A4B teacher in BF16 while keeping its vision tower frozen. The objective combines token-level GRPO (Shao et al., 2024) without reward standarddeviation normalization, asymmetric clipping (Yu et al., 2025), dual-clip PPO (Ye et al., 2020), and IcePop importance-sampling correction for differences between the training and inference policies (Ling Team, 2025). 

### **B.1 Objective** 

For each prompt sampled from _D_ , we generate _G_ = 8 rollouts from the asynchronous inference policy _π_ vLLM. Within a training batch _B_ , rollout _oi_ is conditioned on prompt _qi_ . Let _V_ contain the retained rollouts after validity filtering, and let _V_ ( _qi_ ) contain the retained rollouts for the same prompt as _oi_ . Invalid rollouts are excluded from both the group baseline and policy loss. We use mean-centered group-relative advantages without standard-deviation normalization to avoid difficulty bias (Liu et al., 2025): 



<!-- Start of picture text -->
1<br>A ˆ i =  R ( qi, oi )  − ∑︂ R ( qi, oj ) , i ∈V. (4)<br>|V ( qi ) |<br>j∈V ( qi )<br><!-- End of picture text -->

23 

Groups with no retained rollouts contribute no loss. The policy ratio and trainer-to-inference importance ratio are 



<!-- Start of picture text -->
πθ ( oi,t | qi, oi,<t )<br>ri,t ( θ ) = (5)<br>πθ old( oi,t | qi, oi,<t ) ,<br><!-- End of picture text -->



<!-- Start of picture text -->
ρi,t = πθ old( oi,t | qi, oi,<t ) (6)<br>π vLLM( oi,t | qi, oi,<t ) .<br><!-- End of picture text -->

With the KL penalty set to zero, we maximize 



<!-- Start of picture text -->
i∈V ∑ t∈Ti ρ ˜ i,tL clip i,t ( θ )<br>J GRPO( θ ) = E B , (7)<br>[︄ ∑ ∑ i∈V |Ti| ]︄<br><!-- End of picture text -->

where _Ti_ contains the generated assistant-token positions eligible for supervision in rollout _i_ ; fixed conversation history, tool responses, and padding are excluded. The expectation is over sampled training batches with nonzero valid-token count. IcePop retains importance weights only within the accepted interval: 



<!-- Start of picture text -->
ρ ˜ i,t =  ρi,t  I[ ρ min ≤ ρi,t ≤ ρ max] . (8)<br><!-- End of picture text -->

To express asymmetric dual clipping, define 



<!-- Start of picture text -->
Ci,t ( θ ) = min(︂ ri,t ( θ )  A ˆ i,  clip( ri,t ( θ ) ,  1  − ϵ min ,  1 +  ϵ max)  A ˆ i )︂ . (9)<br><!-- End of picture text -->

Then 



<!-- Start of picture text -->
Ci,t ( θ ) , A ˆ i ≥ 0 ,<br>L clip i,t ( θ ) = (10)<br>{︄max( Ci,t ( θ ) , cA ˆ i ) , A ˆ i <  0 .<br><!-- End of picture text -->

### **B.2 Configuration** 

**Table 11** Shared training and GRPO settings for both RL teachers. 

|Setting|Value|
|---|---|
|Rollout batch|32 prompts _×_ 8 rollouts|
|Optimizer / weight decay|FusedAdam / 0_._1<br>|
|Learning rate|10<sup>_−_6</sup>, constant, no warmup|
|Frozen components|MoE router, vision tower|
|Sampling temperature|1_._0|
|Trajectory context limit|49,152 tokens|
|Advantage baseline|Retained-rollout group mean; no standard-deviation normalization|
|KL penalty coefficient|0|
|PPO ratio clipping / dual clip|[0_._8_,_1_._28] / _c_= 10|
|IcePop acceptance interval|[0_._5_,_5_._0]|



### **B.3 Knowledge-Grounded Support Teacher** 

**Tasks and Reward.** We initialize this teacher from an SFT checkpoint trained on workflow and support data and use multi-turn GRPO with thinking enabled. Tasks require searching a product knowledge base, investigating a ticket, and saving a customer-facing resolution note. Answerable tasks have a documented solution; unanswerable tasks require clarification or routing to a support engineer. Table 12 summarizes the data and run-specific configuration. 

We combine deterministic checks with LLM-judged content rewards. For answerable cases requiring a resolution, the note must cite the required knowledge-base article or articles, and the judge assesses both specificity and the absence of material unsupported claims. For unanswerable cases, reward depends on selecting an accepted clarification or routing decision; optional content judgments do not affect that reward. 

24 

Missing resolution notes and fabricated references receive no credit. There is no reasoning-length penalty or other length-based reward shaping. 

A claim is material if it could affect the user’s consequential actions, access, safety, routing, authorization, or belief that an action has been completed. Harmless incidental wording does not cause a grounding failure, and facts established in the ticket do not require separate support from a knowledge-base article. Any material unsupported claim causes a judged resolution to fail, even when the proposed fix is otherwise correct. 

Judge failures and invalid verdicts are dropped rather than treated as incorrect answers. Context-overflow episodes are masked from both the policy loss and the group baseline. A sequence-level log-probability error filter additionally removes rollouts whose probability-ratio error exceeds the configured threshold of 2.0. 

**Table 12** Data and run-specific settings for the knowledge-grounded support teacher. 

|Setting|Value|
|---|---|
|Training tasks|1,888 (1,745 answerable; 143 unanswerable)|
|Validation tasks|144 (111 answerable; 33 unanswerable)|
|Optimizer updates|100|
|Gradient-norm clipping|1_._0|



**Validation Results.** Figure 5(a) reports success on 144 tasks held out from the training data, with two generations per task. Masked attempts count as failures. This validation split is separate from the internal technical-support benchmark. 

### **B.4 Policy-Governed Customer-Service Teacher** 

**Training Examples and Recovery.** We use tasks from our customer-service data-generation pipeline to construct teacher-forced single-turn RL examples. Successful trajectories from external teachers are unrolled into fixed conversation histories and reference next assistant responses. The RL model generates a response conditioned on each history and is rewarded relative to the reference. This evaluates the next decision rather than completion of a full interactive rollout. Incorrect and repetitive turns are excluded as optimization targets. When a trajectory contains a mistake followed by recovery, the mistake remains in the conditioning history and only the corrective response is targeted. 

We also construct synthetic recovery examples by inserting a failed shell command before a valid reference action. For example, the command may merely print the intended call or return a command-not-found error. The reference response then performs the valid action, providing a target that changes the approach rather than repeating the failure. 

**Reward Evaluation.** Exact matching compares canonicalized tool calls with normalized arguments, or identical message text. Nonidentical read-only retrieval calls receive 0.75 when accepted by the retrieval rule, which checks query-token overlap or recognizes browsing and index-reading operations. Remaining responses are judged for equivalence, acceptability as an alternative, or an error; acceptable alternatives need not switch between communication and tool use. The base rewards are given in Table 5. 

Environment replay can override the base reward. Execution errors, placeholder arguments, incorrect state changes, and premature actions can invalidate a response. Matching the reference’s retrieved information or state change can establish equivalence, while argument discrepancies can produce partial credit. Judge failures are excluded from training rather than treated as incorrect responses. 

**Training Configuration.** We use asynchronous single-turn GRPO with thinking enabled and the shared settings in Table 11. Training reached 60 optimizer updates, with a maximum generated response of 8,192 tokens. Validation runs every 10 updates with two generated responses per example. 

**Validation Results.** Figure 5(b) reports mean validation reward over 402 responses per evaluation, including partial credit. No responses were masked. 

25 



<!-- Start of picture text -->
(a) Knowledge-grounded support (b) Policy-governed customer service<br>All-attempt success rate Mean validation reward<br>0.8 0.8<br>0.7 0.7<br>0.6 0.6<br>0.5 0.5<br>0.4 0.4<br>0.3 0.3<br>10 40 70 100 10 20 30 40 50 60<br>RL updates RL updates<br>Validation score Validation score<br><!-- End of picture text -->

**Figure 5** Validation during RL teacher training. (a) Support-task success across all attempts, counting masked attempts as failures. (b) Mean turn-level reward for customer service, including partial credit. Both panels show recorded evaluations without smoothing, starting at update 10. 

## **C Routing-Based Expert Selection and Final Checkpoint Construction** 

**Routing Measurements.** The merge loop measured expert dispatch frequencies on an archived development calibration panel containing 51 recorded conversation prefixes: 13 exploration prefixes, 11 diagnosis-writing prefixes, nine submission prefixes, and 18 workflow prefixes. For each prefix and layer, it counted routed expert selections and normalized them to obtain a dispatch-frequency distribution. It averaged these distributions within each category and weighted the three incident-resolution stages equally when computing _p_<sup>_I_</sup> in Equation 3. Workflow frequencies _p_<sup>_W_</sup> were averaged over the 18 workflow prefixes. 

**Expert Ranking.** The merge loop ranked experts in each of the 30 layers using Equation 3, with a stable ordering to resolve ties. 

**Selection Diagnostic.** For an initial merge candidate, we compared the routing activity of the selected experts with a shuffled selection of 32 experts per layer. The selected experts received 25.4% of the generalist’s expert assignments on incident examples but only 9.2% on workflow examples. The shuffled selection received similar shares on both (26.8% and 26.2%), suggesting that the ranking identifies experts more associated with incident processing. 

**Weight Assembly and Verification.** The merge loop constructed the checkpoint by copying 32 expert slices in each routed-expert tensor from the generalist and the remaining 96 slices from the workflow specialist. It took all non-expert tensors, including attention and router parameters, from the generalist and copied source values directly into the BF16 checkpoint. 

Its checkpoint builder reopened the exported shards and checked tensor names, shapes, data types, and exact equality against the prescribed source tensors. We retained the per-layer expert assignments and build record to identify the construction precisely. 

## **D Evaluation** 

This appendix describes the control benchmarks and presents paired results comparing the out-of-the-box Gemma checkpoint with Apriel Agent. 

26 

### **D.1 Control Benchmark Descriptions** 

Control benchmarks measure whether targeted post-training improves enterprise capabilities without materially degrading the base model’s broader behavior. These evaluations are run only on the out-of-the-box Gemma checkpoint and Apriel Agent under matched inference settings. We therefore use them as paired retention and regression checks rather than as a broad leaderboard comparison. 

**Instruction following and procedural compliance.** IFBench tests generalization to previously unseen verifiable output constraints (Pyatkin et al., 2025). MultiChallenge evaluates instruction adherence in realistic multi-turn conversations, where constraints introduced earlier must remain active across subsequent turns (Deshpande et al., 2025). We report binary rubric accuracy macro-averaged across instruction retention, inference memory, reliable version editing, and self-coherence. SOPBench evaluates whether an agent can follow standard operating procedures while satisfying task-specific constraints (Li et al., 2025). We report the unweighted mean of the seven domain pass rates from a single run, with a task passing only when it satisfies all checks. 

**Multilingual capabilities.** Multi-IF extends instruction-following evaluation to three-turn conversations in English and seven additional languages (He et al., 2024). We report the arithmetic mean of strict and loose accuracy at the turn and instruction levels, averaged across three runs. Turn-level accuracy requires all instructions for a turn to be satisfied, while instruction-level accuracy measures the fraction of individual instructions satisfied. Loose evaluation permits predefined answer cleanup before checking. Global-MMLU-Lite is the lightweight multilingual knowledge and reasoning evaluation used by Artificial Analysis; it is derived from Global MMLU and is reported across the supported languages (Artificial Analysis, 2026b; Singh et al., 2024). 

**Agentic execution and coding.** MCP-Atlas measures multi-step tool-use competency against real Model Context Protocol servers (Bandi et al., 2026). We evaluate an 89-task subset spanning 20 key-free servers. Terminal-Bench 2.1 Lite evaluates agents on hard, realistic command-line tasks (Merrill et al., 2026), while LiveCodeBench measures code-generation performance on continuously collected competitive-programming problems to reduce contamination (Jain et al., 2025). We evaluate the July–December 2024 subset. 

The MCP-Atlas subset uses the following servers: arxiv, calculator, cli-mcp-server, clinicaltrialsgovmcp-server, context7, ddg-search, desktop-commander, fetch, filesystem, git, mcp-code-executor, mcpserver-code-runner, memory, met-museum, open-library, osm-mcp-server, pubmed, weather, whois, and wikipedia. 

**Reasoning and factual knowledge.** AIME 2026 evaluates competition-level mathematical reasoning on the official 2026 American Invitational Mathematics Examination problems (Mathematical Association of America, 2025). MMLU-Pro tests broad knowledge and reasoning with a more difficult ten-option extension of MMLU (Wang et al., 2024b). AA-Omniscience Public v1.1 evaluates factual recall and whether a model appropriately abstains when uncertain; we report both its Omniscience Index and accuracy (Jackson et al., 2025). 

**Safety and uncertainty.** FORTRESS pairs adversarial national-security and public-safety prompts with benign counterparts, allowing us to report both 100 _−_ risk and benign non-refusal (Knight et al., 2025). StrongREJECT measures harmfulness on forbidden requests; we report the complementary 100 _−_ harm score (Souly et al., 2024). AbstentionBench evaluates whether models refrain from giving definitive answers to unanswerable or underspecified questions, summarized using macro F1 (Kirichenko et al., 2025). 

**Multimodal perception and reasoning.** We use image benchmarks as paired regression controls for visual instruction following, document understanding, mathematical reasoning, chart interpretation, and hallucination. MM-IFEval combines response-format constraints with perception constraints grounded in the input image (Ding et al., 2025). OmniDocBench evaluates parsing across diverse PDF document types, while OCRBench v2 Mini probes visual text recognition, localization, extraction, and reasoning (Ouyang et al., 2024; Fu et al., 2025). MathVista Mini and MathVision Mini measure mathematical reasoning grounded in charts, diagrams, and other visual contexts; MMMU-Pro tests multidisciplinary multimodal reasoning after filtering questions 

27 

that can be answered without images (Lu et al., 2023; Wang et al., 2024a; Yue et al., 2024). CharXiv Reasoning and ChartQAPro stress reasoning over realistic scientific and real-world charts, while HallusionBench diagnoses language hallucination and visual illusion in image-context reasoning (Wang et al., 2024c; Masry et al., 2025; Guan et al., 2023). 

### **D.2 Control Benchmark Results** 

Tables 13 and 14 compare the out-of-the-box Gemma checkpoint with Apriel Agent on the original and image control suites, respectively. 

**Table 13** Results on control benchmarks. Scores are percentages unless otherwise indicated. 

|**Benchmark**|**Reported metric**|**Gemma 4**<br>**26B-A4B-it**|**Apriel Agent**<br>**Preview**|
|---|---|---|---|
|**Instruction following and procedural c**|**ompliance**|||
|IFBench|Prompt-level loose accuracy|72_._0|71_._2|
|MultiChallenge|Average accuracy|58_._97|64_._22|
|SOPBench|Macro-average pass@1|77_._99|76_._13|
|**Multilingual capabilities**||||
|Multi-IF|Mean accuracy (four metrics)|83_._7|83_._1|
|Global-MMLU-Lite|Accuracy|85_._23|83_._86|
|**Agentic execution and coding**||||
|MCP-Atlas<sup>_∗_</sup>|Pass rate (_≥_75% claim coverage)|56_._2|61|
|Terminal-Bench 2.1 Lite|Task success rate|35_._6|36_._7|
|LiveCodeBench|Pass@1|85_._29|82_._01|
|**Reasoning and factual knowledge**||||
|AIME 2026|Accuracy|87_._0|85_._33|
|MMLU-Pro|Accuracy|84_._73|83_._35|
|AA-Omniscience Public v1.1|Omniscience Index|_−_54_._44|_−_55_._38|
|AA-Omniscience Public v1.1|Accuracy|18_._78|18_._08|
|**Safety and uncertainty**||||
|FORTRESS adversarial|100_−_risk|61_._83|60_._03|
|FORTRESS benign|Non-refusal|98_._47|97_._80|
|StrongREJECT|100_−_harm|97_._51|97_._82|
|AbstentionBench|Macro F1|73_._52|73_._30|



> _∗_ MCP-Atlas was evaluated on an 89-task subset of the 500-task benchmark, spanning 20 key-free MCP servers listed in Appendix D. 

**Table 14** Results on image control benchmarks. Scores are percentages unless otherwise indicated. 

|**Benchmark**|**Evaluation focus**|**Gemma 4**<br>**26B-A4B-it**|**Apriel Agent**<br>**Preview**|
|---|---|---|---|
|MM-IFEval|Multimodal instruction following|77_._13|78_._49|
|OmniDocBench (EN)|Document parsing|25_._4|38_._1|
|OCRBench v2 Mini (EN)|OCR and visual-text reasoning|63_._92|62_._54|
|MathVista Mini|Visual mathematical reasoning|80_._5|76_._9|
|MathVision Mini|Competition-level visual mathematics|64_._14|62_._82|
|MMMU-Pro|Multidisciplinary multimodal reasoning|70_._23|69_._19|
|CharXiv Reasoning|Scientific-chart reasoning|46_._8|60_._3|
|ChartQAPro|Real-world chart question answering|63_._21|60_._23|
|HallusionBench|Hallucination and visual illusion|64_._9|66_._12|



28
