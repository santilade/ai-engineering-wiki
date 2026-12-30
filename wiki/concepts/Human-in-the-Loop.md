---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-16-34.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]"]
related: ["[[Graph Engineering]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Orchestration Engineering]]", "[[Ontology Engineering]]", "[[OpenAI Agents SDK]]", "[[LangGraph]]", "[[OpenAI]]", "[[Matt Pocock Skills]]", "[[Progressive Autonomy]]", "[[Trust Ladder]]", "[[Wayfinding]]", "[[Issue Triage]]", "[[Phase Boundaries]]", "[[Software Factory]]", "[[Assistance vs Automation]]", "[[Agent Permissions]]", "[[Orca]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[Diego Almeida]]", "[[Insight Helios]]", "[[Microsoft Agent Framework]]", "[[Durable Execution]]", "[[One-Way and Two-Way Doors]]", "[[Agents Rule of Two]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Anti-Slop Manifesto]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Concurrent Delivery]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Grilling]]", "[[Ralph Loop]]", "[[Sandcastle]]", "[[AI Slop]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[Lydia Hallie]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Laurie Voss]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-agents, human-oversight, agent-safety]
aliases: [HITL, HITL and AFK, AFK, Away From Keyboard, Human Approval, Approval Gates, Human in the Loop, day shift and night shift, night shift]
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
- In the April 2026 workshop: "two types of tasks in the AI age", human-in-the-loop and AFK. Planning ("this alignment phase") "has to be human in the loop. Has to be"; implementation can be AFK ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Day shift and night shift: idea, grilling, PRD and Kanban board are human-reviewed ("the day shift for the human"), then "we kick it over to the night shift" and the agent works the board AFK; a human returns for QA and code review ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Grilling]], [[Ralph Loop]].
- Manual QA is "how I then impose ... my taste": teams that automate every step "end up with apps that ... lack taste", and QA turns into new issues on the board ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[AI Slop]].
- Tactical and strategic: Pocock's talk the day before the workshop casts AI as "a kind of tactical programmer, a sergeant on the ground making the code changes", with the human above it "thinking on the strategic level"; in practice the human designs module interfaces and delegates their implementation ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Deep Modules]].
- `loop-me`'s "push right": defer the human checkpoint as far as possible and present a brief, not a draft ([[2026-11-27 Matt Pocock Skills Repository]]).

### Options, not questions

- [[Patrick Debois]]: "Only real decisions reach a person, as options to pick from." Most asks never reach you: already decided → look it up (the team's ledger, see [[Decision Log]]); cheap to be wrong → just go; routine → daily batch. A real decision goes to its owner as options with a recommendation and an "Other: refine it yourself" choice; "We don't actually want questions. We want options." ([[2026-12-14 Multiplayer Software Factories]]).
- "When an agent is unsure, a person joins its running task": the agent pauses and flags its ticket, and a person steps into its pre-configured desktop or IDE, "like pair programming", then returns to normal mode; the other running agents need nothing ([[2026-12-14 Multiplayer Software Factories]]).
- Attention is the limit: Debois's slide cites "waiting on a person: ~80% of interactive session time (Anthropic)" and "They work in parallel, but my attention doesn't." ([[2026-12-14 Multiplayer Software Factories]]).

### Stepping out of the loop

- [[Lydia Hallie]] ([[Anthropic]], November 2026) lists the early-2026 [[Claude Code]] best practices as five human jobs: steering it, approving it, saying no, checking it, starting it. "Everywhere that we now step out of that loop, something else has to take over": the model, the harness or the environment ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Her mapping: steering → the model (Opus 5.5); approving every tool call → auto mode; saying no → deny rules and the environment; checking it's done → tests, hooks, CI; starting every session → Claude (an orchestrator session). "We're really just here to start that first one and to just review what comes out" ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Human approval is a weak gate: in Anthropic's August 2026 study about 14% of people caught a swapped-in dangerous command, against 89% for auto mode; for side effects inside an allowed command (a dependency run by `npm test`) a human "would have just clicked allow cuz there's nothing to say no to" ([[2026-11-12 Rethinking Claude Code Best Practices]]). See [[Agent Permissions]].
- At Anthropic, people "have now essentially become managers for dozens of sessions"; her advice is to watch "where you're still in the loop because that's the next thing to hand over" ([[2026-11-12 Rethinking Claude Code Best Practices]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-16-34.jpg]]
- [[Laurie Voss]]: "Taking the human out entirely backfires": [[Dex Horthy]] spent six months telling people not to read the code, then said "I was wrong. Please, please read the code"; Amazon (March 2026) now requires senior sign-off on AI-assisted changes from junior and mid-level engineers after outages; an Anthropic postmortem describes bugs that got past multiple human and automated reviews, tests, verification and dogfooding. His advice is still to prepare for humans barely involved in producing code: write down the high blast radius code and make it the only code humans review ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

## Examples

- Invoice agent: amounts above 10,000 go to a human ([[2026-11-30 Graph Engineering Research]]).
- Microsoft Fabric IQ "operational agents" act "under human supervision", for example rerouting trucks when data shows congestion ([[2026-11-30 Ontology Engineering Research]]).
- [[Anti-Slop Manifesto]]: "AI cannot replace human judgment. It can only amplify our judgment or maybe perhaps our lack of judgment"; people own the intent, taste and consequences of what ships ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Warp's factory loop marks the human steps in blue boxes: review the spec, review the code (with an agent), review the product. Lloyd lists human in the loop as one of four factory components, for "when things get stuck on the factory", and calls humans "guiding at those touch points where you can't automate stuff" essential ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Related Ideas

- [[Assistance vs Automation]]: Diego Almeida argues today's LLMs are optimized for HITL assistance through RLHF ("that is what the HF is in RLHF") and so fail at machine-only automation ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- [[Progressive Autonomy]] and [[Trust Ladder]]: Inference: these pages describe how the set of steps that need a human shrinks over time.
- [[Graph Engineering]]: human gates sit on conditional edges ([[2026-11-30 Graph Engineering Research]]).
- [[Validation Engineering]]: human review is the last check on one output ([[2026-11-30 Validation Engineering Research]]).
- [[Agent Permissions]]: permission prompts are the harness form of an approval gate ([[2026-11-30 Orchestration Engineering Research]]).

## Open Questions

- Inference: Pocock's factory runs "never wait for a human", while OpenAI and the graph frameworks pause runs for approval. The two may fit together (pause inside one run vs re-enter between runs), but no source compares them. Debois's example is a third shape: one agent pauses inside its run and a person joins it, while the other agents keep running ([[2026-12-14 Multiplayer Software Factories]]).
