---
type: concept
created: 2026-11-30
updated: 2026-12-29
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]"]
related: ["[[Graph Engineering]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Orchestration Engineering]]", "[[Ontology Engineering]]", "[[OpenAI Agents SDK]]", "[[LangGraph]]", "[[OpenAI]]", "[[Matt Pocock Skills]]", "[[Progressive Autonomy]]", "[[Trust Ladder]]", "[[Wayfinding]]", "[[Issue Triage]]", "[[Phase Boundaries]]", "[[Software Factory]]", "[[Assistance vs Automation]]", "[[Agent Permissions]]", "[[Orca]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[Diego Almeida]]", "[[Insight Helios]]", "[[Microsoft Agent Framework]]", "[[Durable Execution]]", "[[One-Way and Two-Way Doors]]", "[[Agents Rule of Two]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Anti-Slop Manifesto]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Concurrent Delivery]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-agents, human-oversight, agent-safety]
aliases: [HITL, HITL and AFK, AFK, Away From Keyboard, Human Approval, Approval Gates, Human in the Loop]
---

Human-in-the-loop (HITL) means an agent run pauses for a person to approve, reject or supply something before it goes on. Frameworks implement it as an approval interrupt or a graph gate ([[2026-11-30 Validation Engineering Research]]; [[2026-11-30 Graph Engineering Research]]). Matt Pocock pairs it with AFK ("away from keyboard"): work an agent can do unattended ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

### Approval as a run-time gate

- In the [[OpenAI Agents SDK]], a tool with `needsApproval: true` does not run; the run returns `interruptions` and a resumable `state`, and the app approves or rejects and resumes the same run, even much later ([[2026-11-30 Validation Engineering Research]]).
- For high-risk workflows [[OpenAI]] recommends a separate reviewer, approval pauses, and to "fail closed when review is unavailable". The research notes place human approval as the last layer of validation ([[2026-11-30 Validation Engineering Research]]).
- Graph frameworks pause for approval: [[LangGraph]] 1.0 has a human-in-the-loop pause, and OpenAI Agent Builder had a "Human approval" node. One example invoice agent sends amounts above 10,000 to a human ([[2026-11-30 Graph Engineering Research]]).
- The deck's graph example has a "Human OK" checkpoint: a refund above a limit needs approval before the reply is sent ([[2026-11-03 AI Engineering Disciplines Deck]]). Its validation example sends an output to a person after a failed retry ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Palantir stages agent-proposed actions as scenarios for human approval, under the same permissions as humans ([[2026-11-30 Ontology Engineering Research]]).
- Agents cannot stand in for the human: Claude Code agent teammates "can't approve a permission prompt or supply consent on your behalf" ([[2026-11-30 Orchestration Engineering Research]]). [[Orca]] escalates worker permission prompts to a person unless the user lets coordinators approve them ([[2026-11-30 Orca Repo]]).

### HITL and AFK as a work split

- [[Matt Pocock Skills]] label issues ready-for-agent ("fully specified, ready for an AFK agent") or ready-for-human (needs judgement, external access, design decisions or manual testing) ([[2026-11-27 Matt Pocock Skills Repository]]). See [[Issue Triage]].
- Wayfinder ticket types: research is AFK; prototype and grilling are HITL, and the agent never answers for the human; a task can be either ([[2026-11-27 Matt Pocock Skills Repository]]). See [[Wayfinding]].
- [[Phase Boundaries]]: send a task to a subagent when it can run AFK, for example automated review ([[2026-11-27 Matt Pocock Skills Repository]]).
- For steps only a human can do, the `wizard` skill has the agent write an interactive bash script that opens URLs, captures values into `.env` and GitHub secrets, and confirms before irreversible steps; the human runs it ([[2026-11-27 Matt Pocock Skills Repository]]).
- `diagnosing-bugs` uses a HITL bash script only as the last resort for a feedback loop ([[2026-11-27 Matt Pocock Skills Repository]]).
- Software-factory runs never wait for a human; a human re-enters through a later tracker or git change ([[2026-11-27 Matt Pocock Skills Repository]]). See [[Software Factory]].
- `loop-me`'s "push right": defer the human checkpoint as far as possible and present a brief, not a draft ([[2026-11-27 Matt Pocock Skills Repository]]).

### Options, not questions

- [[Patrick Debois]]: "Only real decisions reach a person, as options to pick from." Most asks never reach you: already decided → look it up (the team's ledger, see [[Decision Log]]); cheap to be wrong → just go; routine → daily batch. A real decision goes to its owner as options with a recommendation and an "Other: refine it yourself" choice; "We don't actually want questions. We want options." ([[2026-12-14 Multiplayer Software Factories]]).
- "When an agent is unsure, a person joins its running task": the agent pauses and flags its ticket, and a person steps into its pre-configured desktop or IDE, "like pair programming", then returns to normal mode; the other running agents need nothing ([[2026-12-14 Multiplayer Software Factories]]).
- Attention is the limit: Debois's slide cites "waiting on a person: ~80% of interactive session time (Anthropic)" and "They work in parallel, but my attention doesn't." ([[2026-12-14 Multiplayer Software Factories]]).

## Examples

- Invoice agent: amounts above 10,000 go to a human ([[2026-11-30 Graph Engineering Research]]).
- Microsoft Fabric IQ "operational agents" act "under human supervision", for example rerouting trucks when data shows congestion ([[2026-11-30 Ontology Engineering Research]]).
- [[Anti-Slop Manifesto]]: "AI cannot replace human judgment. It can only amplify our judgment or maybe perhaps our lack of judgment"; people own the intent, taste and consequences of what ships ([[2026-12-06 12-Factor Factories and the War on Slop]]).

## Related Ideas

- [[Assistance vs Automation]]: Diego Almeida argues today's LLMs are optimized for HITL assistance through RLHF ("that is what the HF is in RLHF") and so fail at machine-only automation ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- [[Progressive Autonomy]] and [[Trust Ladder]]: Inference: these pages describe how the set of steps that need a human shrinks over time.
- [[Graph Engineering]]: human gates sit on conditional edges ([[2026-11-30 Graph Engineering Research]]).
- [[Validation Engineering]]: human review is the last check on one output ([[2026-11-30 Validation Engineering Research]]).
- [[Agent Permissions]]: permission prompts are the harness form of an approval gate ([[2026-11-30 Orchestration Engineering Research]]).

## Open Questions

- Inference: Pocock's factory runs "never wait for a human", while OpenAI and the graph frameworks pause runs for approval. The two may fit together (pause inside one run vs re-enter between runs), but no source compares them. Debois's example is a third shape: one agent pauses inside its run and a person joins it, while the other agents keep running ([[2026-12-14 Multiplayer Software Factories]]).
