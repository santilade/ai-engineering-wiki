---
type: concept
created: 2026-12-29
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-02-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-04-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-24-18.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]", "[[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]", "[[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]"]
related: ["[[Patrick Debois]]", "[[Tessl]]", "[[Software Factory]]", "[[Merge Queue]]", "[[Agent Conflict Resolution]]", "[[Decision Log]]", "[[Worktree Isolation]]", "[[Agent Sandboxing]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Human-in-the-Loop]]", "[[One-Way and Two-Way Doors]]", "[[Code Review Agents]]", "[[Agent Skills]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Theory of Constraints]]", "[[2026-04-26 Collaborative AI Engineering]]", "[[GitHub Ace]]", "[[Maggie Appleton]]", "[[Issue Triage]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, git, coding-agents]
aliases: [Multiplayer Software Factory, Multiplayer Software Factories, Multiplayer Factory, One Main One Board, concurrent.cd]
---

[[Patrick Debois]]'s name for software delivery with "many writers, people and agents, sharing one main and one board". In pipeline delivery conflict is the exception; in concurrent delivery "conflict becomes routine. So design for it." ([[2026-12-14 Multiplayer Software Factories]]).

## Explanation

### Why it is new

- Continuous delivery runs builds and tests in parallel, but merge to main is still "the serial point", one change at a time ([[2026-12-14 Multiplayer Software Factories]]).
- In the solo factory one developer is "the lock, the merge queue and the memory" and knows every agent's intent, so conflicts are rare and fixed by hand. The multiplayer factory removes that person: several people, each with agents, steer the same main and board, and agents cannot see each other's intent ([[2026-12-14 Multiplayer Software Factories]]).
- The three levels (after John Cutler): single-player (you and your agents), shared (skills, rules and playbooks pass between people, but each works alone), multiplayer (work actively together on one running task, across team boundaries) ([[2026-12-14 Multiplayer Software Factories]]).
- The symptoms when the factory turns on: more PRs than one person can review, same-line merge conflicts and "turf wars" between agents with opposing goals, rebases that restart CI for every PR, rising CI cost, "agent incidents" as a new ticket type, and tickets about the factory itself ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-04-54.jpg]]

### Act 1: concurrency on the code ("one main")

Seven steps, each with a default ([[2026-12-14 Multiplayer Software Factories]]):

1. **Split**: a planner agent cuts work by paths and modules and a person approves the cut; function-level cuts only for hot files.
2. **Claim**: an agent claims a task and declares the files it will touch, on the ticket.
3. **Isolate**: fork the machine, branch the data, twin the APIs, keep context private (see [[Agent Sandboxing]], [[Worktree Isolation]]).
4. **Adapt**: when agents collide during a run, repair the plan or split the scope rather than wait or throw work away.
5. **Rerun**: on a git conflict, A lands first and B reruns on the new main; "Rerun, don't resolve."
6. **Check reads**: record what each agent read and compare it with what landed, to catch merges that are clean but break intent.
7. **Verify**: merge trains test combinations in parallel and a deploy gate protects prod (see [[Merge Queue]]).

Steps 4 to 6 are on [[Agent Conflict Resolution]].

### Act 2: concurrency on the decisions ("one board")

"Most work runs solo, on the team's skills. Follow the work that can't: who starts it, who joins, who decides, who reviews, who's told." ([[2026-12-14 Multiplayer Software Factories]]):

1. **Start**: the agent joins the chat where people state constraints and scope; the state lands on the ticket; the agent asks a few questions so the ticket carries checks, and "agents build to a check, not a guess".
2. **Join**: when an agent is unsure, it pauses and a person steps into its running task (its desktop), like pair programming (see [[Human-in-the-Loop]]).
3. **Decide**: only real decisions reach a person, as options with a recommendation; already-decided, cheap-to-be-wrong and routine asks never do. Every decision is appended to the team's ledger (see [[Decision Log]]).
4. **Review**: small PRs with proof fit to the change, and review spent where the risk is (see [[Code Review Agents]], [[One-Way and Two-Way Doors]]).
5. **Tell**: the factory writes summaries for each audience, because otherwise everyone feels out of the loop.

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-24-18.jpg]]

### Putting it together

- "Skills for the routine. People for the exceptions.": most work runs on owned, versioned skills; people join when no skill covers it, when it moves another team's promise, or when it is critical ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Skills]].
- Part of the team builds the factory, not the product (skills, review policy, evals, shared workflows), as a platform team with a budget ([[2026-12-14 Multiplayer Software Factories]]).
- The human's remaining role: "You were the lock, the merge queue and the memory. Now the factory is. You're the judgment." ([[2026-12-14 Multiplayer Software Factories]]).

## Examples

- The talk's running example: ticket BIL-142 "CSV billing export", started in a `#billing` chat by Ana (finance) and Raj, paused on an unclear VAT rule, decided by Ana from three options, recorded in the ledger, and reviewed by Mei as five small PRs ([[2026-12-14 Multiplayer Software Factories]]).
- [[Tessl]]'s internal factory, which moved work to Slack with agents in the room and added per-audience summaries ([[2026-12-14 Multiplayer Software Factories]]).

- [[GitHub Ace]] ([[Maggie Appleton]], GitHub Next, April 2026), a product prototype of the multiplayer level: sessions are shared chats with teammates and the agent, one cloud microVM per session that everyone uses, plans the team edits together before "@ace, do this", PRs that link back to the session, and a "Team pulse" of agent-written summaries, close to Debois's "Tell" step ([[2026-04-26 Collaborative AI Engineering]]).
- [[Harvey]]'s Spectre (Nov 2026) caps concurrency per person with a fair launch queue (40 slots for people at a keyboard; 25 tasks at once per person, borrowing up to 50), after one engineer's 950 CLI tasks filled the cluster; merging, not authoring, became the next bottleneck ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- The multiverse (Hugo Santos, Namespace, May 2026): when the tip of main moves too fast, agents may start the same plan from several candidate commits and a pre-merge queue reconciles them; compute use "will blow up", so incremental, stateful work matters ([[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]).

## Related Ideas

- [[Software Factory]]: most definitions in this wiki describe one team's or one person's factory; concurrent delivery is about many people and agents sharing one.
- [[Multi-Agent Systems]] and [[Orchestration Engineering]]: those pages cover agents one orchestrator controls; here agents belong to different people and are "not running, you know, by design together" ([[2026-12-14 Multiplayer Software Factories]]).
- Debois: none of this is "new new"; concurrent programming, Kubernetes and process work already hold the lessons ([[2026-12-14 Multiplayer Software Factories]]).
- See also: [[Issue Triage]].

## Open Questions

- Only one source so far; the tools named for each step are listed, not evaluated. concurrent.cd is said to collect the evidence ([[2026-12-14 Multiplayer Software Factories]]).
- A second source now: [[Maggie Appleton]]'s argument for collaborative AI engineering, eight months before Debois, frames the same move from single-player tools to multiplayer ones ([[2026-04-26 Collaborative AI Engineering]]). Neither gives measurements.
- Where should the shared room live? [[Tessl]] moved its work to Slack with agents in the room ([[2026-12-14 Multiplayer Software Factories]]), and [[Geoffrey Litt]]'s team at [[Notion]] builds code in Notion's shared space ([[2026-07-10 Understanding Is the New Bottleneck]]); Appleton argues "Slack is never going to become a fully featured software development tool" because diffs and terminals are "not Slack's business", so GitHub Next built its own environment ([[2026-04-26 Collaborative AI Engineering]]).
