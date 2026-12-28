# au-courant

**English** · [Français](README.fr.md)

**Alice decides. Bob's agent knows. Nobody had to tell it.**

Your AI agents each work in their own bubble. What one session decides, the others find out at the PR, once the work is done. `au-courant` carries decisions from one session to the others while they can still use them, for code or any other working conversation.

## The problem: staying in sync without stopping

With agents, one person can go from the idea to the release. Work moves faster than the moments set aside to align it: between two dailies, an agent has time to build a whole feature on a decision that no longer holds. And telling people is not enough, if each of them must then repeat it to their agents.

**In agile, the team stops to synchronise. Here, it synchronises while working.**

| | Agile team | Product builders with `au-courant` |
|---|---|---|
| **Who does what** | Roles that hand over to each other | Everyone goes from the idea to the release with their agents |
| **When a decision travels** | At the next ritual, or in a channel | At the next action of the sessions concerned |
| **Who receives it** | People, who must carry it over into their work | Agents, where the work is done |
| **Who is disturbed** | Everyone, at a set time | Those whose work no longer holds; the others are informed |
| **Where the memory is** | Tickets, minutes, people's heads | The decisions in force, with their author and date |
| **When a gap is noticed** | At the review, in acceptance testing or at the customer's | During production |
| **The cost of coordination** | Meeting time, which grows with the team | Mostly noise, if the sorting is poor |

> **This table describes the target.** Today, an unread decision holds back once every session that follows the subject, without telling apart those whose work it really contradicts. And the effect on a real team remains to be tested.

[What it changes in a team, and what it does not replace](#what-it-changes-in-a-team).

## Quickstart

You need Go, tmux, and [Claude Code](https://code.claude.com/docs) signed in.

```sh
git clone https://github.com/owulveryck/au-courant && cd au-courant
make demo-team
```

**What you will see**: three real Claude Code agents write code at the same time, each on its own branch.

1. Alice replaces the `Price` field with `PriceCents`, while Bob writes a cart and Carol an export, which both read `Price`.
2. Hooks pass Alice's decision on to Bob and Carol while they work.
3. Alice's branch is merged into theirs, and they adapt their code.
4. The three branches are brought together, and the demo checks that the whole compiles and passes its tests.

At the top, one pane per agent: what it does, and what the hooks tell it. At the bottom, the classifier and the tuple space. It takes about a minute and a wide terminal, and there is nothing to accept.

**The other demos** start the same way. Add `DEMO_LANG=fr` for French:

| Command | What it does | To accept |
|---|---|---|
| `make demo-team` | Alice, Bob and Carol write code at the same time, on three branches | Nothing |
| `make demo` | Alice and Bob take turns, in the real interface of Claude Code: Alice changes how people sign in, and Bob's agent corrects its welcome message | Trusting the folder |
| `make demo-auto` | The same scene without the interface, with every hook shown | Nothing |
| `make demo-mixed` | The same scene, with Bob in [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli) | Trusting the folder, in each agent |
| `make demo-full` | A longer scene, with Copilot, which explains au-courant: a question that publishes nothing, a decision that corrects the other's work, another that replaces it. In bold, what each agent says it owes to the other session: a pointer, not proof | Trusting the folder, in each agent |

- **Nothing is staged**, except what the people say. Agents may therefore react differently from one run to the next.
- **The calls count towards your usage** of Claude Code, and of Copilot for the demos that use it.
- **`Ctrl-q` quits** and erases the temporary folder where everything happens. Your agents keep their usual history of the sessions.

To use it on your own project: [install it](#install).

![Animation. Alice talks about authentication; the classifier picks this subject from a closed list and code records it in the tuple space. Bob talks about the same subject, and Bob's agent writes a welcome message that asks for a password. Alice decides: GitHub account, no password. The classifier answers "impact: yes", Alice's agent fills in a form whose subject comes from the same list, and code publishes the decision. At Bob's next message, a hook passes it to Bob's agent, which corrects the welcome message.](docs/assets/conversation.en.svg)

*A made-up scene: authentication does not exist in au-courant yet. To see real agents pass decisions on, in another scene: [video of Claude Code and GitHub Copilot side by side](docs/assets/demo-claude-copilot.en.webm) (2 min 10, no sound).*

- **Nothing to remember.** Hooks do the listening and the telling, at every message and every action.
- **No noise.** A session only hears about the subjects it is working on.
- **No free-for-all.** The model never writes to the shared space: it picks from a closed list or fills in a form, and code does the rest.

> **Prototype.** The space is a local file, which links the sessions of one machine. As an option, `au-courant share on` [shares it with other machines](docs/en/how-to/install-in-a-repository.md#share-with-other-machines) through the project's GitHub repository. Messages shown to the agent are in French.

## Does it work?

Bob is planning a release for 12 January. In another session, Alice moves it to 16 March. Bob then asks for the details of the last week.

| | Bob's agent plans for |
|---|---|
| Without au-courant (1 run) | 12 January |
| **With au-courant (3 runs out of 3)** | **16 March, explaining why** |

Encouraging, not conclusive: few runs, on a case built for the occasion. [Read the trials](docs/en/explanation/first-trial.md), including what they do not show.

## On video

The scene of `make demo-full`: Alice in Claude Code, Bob in GitHub Copilot CLI.

[![Recording of the demo. On the left, Alice decides in Claude Code that the au-courant demo will be live, in 3 minutes, without slides. On the right, Bob asks GitHub Copilot CLI whether the invitation is still right: the agent corrects it, with what comes from Alice in bold. Alice then changes the length to 5 minutes, and the final invitation follows. Below, the classifier and the tuple space, where the replaced decision is greyed out.](docs/assets/demo-claude-copilot.en.webp)](docs/assets/demo-claude-copilot.en.webm)

*2 min 10, no sound. Click for the full video.*

## What it changes in a team

Agile keeps its principles: small steps, frequent feedback, adaptation. It is its **synchronisation rituals** that become partly unnecessary.

**Day to day:**

- **The daily loses its status update.** It remains useful for blockers and for helping each other.
- **The ticket is no longer the main carrier of information.** The decision is.
- **Changing your mind costs less**, because you correct before everything is built.
- **Deciding becomes a more visible act.** You need to know who can settle what.

**What it does not replace:**

- **Direction**: where you are going, and why.
- **Disagreement**: a decision passed on is not a decision accepted.
- **User feedback**: perfectly in sync, a team can still build the wrong product together.
- **Trust and learning**, which come from talking to each other.

## Install

```sh
go install .
```

- [**Getting started**](docs/en/tutorial/getting-started.md): play both sessions yourself in a terminal, without starting any agent.
- [**Install in a repository**](docs/en/how-to/install-in-a-repository.md): three small files, then talk to Claude Code as usual.

## How it works

Sessions do not message each other. They publish *tuples* in a shared space, and each finds there what concerns it. The idea comes from [Linda](https://blog.owulveryck.info/2017/02/03/linda-31yo-with-5-starving-philosophers....html), a coordination language from the 1980s.

| Step | Who | Deterministic? |
|---|---|---|
| Act at the right moment | A **hook** | Yes |
| Recognise the subject, spot a decision | The **classifier**, from a closed list | Depends on the classifier; always measurable |
| Write the announcement in one sentence | The **agent**, through a form | No |
| Check, sign, date and publish it | The **core** | Yes |
| Find whom to tell: same subject, exactly | The **space** and the core | Yes |
| Draw the consequences | The **agent** on the other side | No |

**The classifier is a role, not a technique.** It can be a small "System 1" model, which reacts without reasoning, or a deterministic computation: keywords, cosine similarity. Claude Haiku is provided; on 56 invented exchanges, it found at least 48 subjects out of 51 and all 25 announcements, with no false alert, in two runs. Any program can replace it: [which one to choose](docs/en/how-to/plug-in-an-adapter.md#which-one-to-choose).

**For code, you can do without it.** A subject may have paths: the file being edited is enough to recognise it, and the first edit is held back until the agent has said what it is going to do.

## Make it yours

![Hexagonal architecture. In the centre, the core holds the rules. On the left, what calls it: Claude Code hooks, MCP form, au-courant command. On the right, four ports and their adapters: the space, the classifier, the subject source and the session memory.](docs/assets/architecture.en.svg)

The core knows nothing of Claude Code, Git or files. Your tickets can provide the subjects, your program can be the classifier, and your backend can link a whole team: [plug in an adapter](docs/en/how-to/plug-in-an-adapter.md).

## How does it compare to AI-DLC?

[Collaborative AI-DLC](https://github.com/aws-samples/sample-collaborative-ai-dlc), an open source sample from AWS, starts from the same observation: what one session decides is lost to the others. The answer is different.

| | Collaborative AI-DLC | au-courant |
|---|---|---|
| What it is | A platform to deploy in your AWS account | A command and hooks |
| Where agents work | In the cloud, started by an orchestrator | In everyone's usual session |
| Method | AI-DLC, from requirements to PR, with human approvals | None imposed |
| What passes from one piece of work to another | Team knowledge, supplied when a stage starts | Decisions, passed on at the next message or action |
| Scope today | A team | One machine; several, as an option, through the Git repository |

**Choose AI-DLC** to have a team and its agents work in a shared framework, with approvals, traceability and cost tracking. **Choose au-courant** to keep independent sessions informed while they work, without changing tools.

*Based on the AI-DLC documentation and code in December 2026, without deploying it.*

## Documentation

- **Learn**: [Getting started](docs/en/tutorial/getting-started.md)
- **Do**: [Install in a repository](docs/en/how-to/install-in-a-repository.md) · [Plug in an adapter](docs/en/how-to/plug-in-an-adapter.md)
- **Look up**: [Tuples, tools, hooks and configuration](docs/en/reference/reference.md)
- **Understand**: [Determinism and semantics](docs/en/explanation/determinism-and-semantics.md) · [The first trials](docs/en/explanation/first-trial.md)

## Licence

[MIT](LICENSE)
