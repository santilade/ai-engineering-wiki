---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]"]
related: ["[[Michelin Kitchen]]", "[[poteto]]", "[[Matt Pocock]]", "[[pstack]]", "[[Cursor]]", "[[Grok Bot]]", "[[Dune Framework]]", "[[Andrej Karpathy]]", "[[Matt Pocock Skills]]", "[[Software Factory]]", "[[Progressive Autonomy]]", "[[Agent Verification]]", "[[Loop Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Inner Loop and Outer Loop]]", "[[Orchestration Engineering]]", "[[Gardening Loops]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Dark Factory]]", "[[Agent Skills]]", "[[Grilling]]", "[[Test-Driven Development]]", "[[Context Engineering]]", "[[Benny]]", "[[TLA+]]", "[[Trust Ladder]]", "[[Context Compaction]]", "[[Issue Triage]]", "[[Formal Verification]]", "[[Harness Engineering]]", "[[Retrospective Loop]]", "[[Feature Map]]", "[[Prompt Engineering]]", "[[Factory Metrics]]", "[[Context Graphs]]", "[[Wayfinding]]", "[[Memory Engineering]]", "[[Tool Engineering]]", "[[Build the Lever]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[Leading Words]]", "[[Answerability]]", "[[Taste]]", "[[SpaceX AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-verification, coding-agents, agent-skills]
aliases: [Michelin Kitchen Report]
---

The vault owner's visual report (dated 2026-10-13) on a podcast conversation between host [[Matt Pocock]] and guest [[poteto]] (Lauren Tan) about how poteto ships about 2,500 production PRs a month with agents. The thesis: the bottleneck is no longer the model but intent transfer, the agent's ability to verify its own work, and how much human judgement has moved into the environment. poteto prefers the image of a [[Michelin Kitchen]] to a [[Software Factory]] ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

## Summary

- The report is built from an auto-captioned transcript; names were checked against the [[pstack]] repository where possible. Several embedded diagrams appear only as placeholders in the raw file ("how the pieces fit, 4 layers", "the trust ladder, 6 rungs", "the verification loop", "the determinism gradient, 7 kinds of work", "the environment feedback loop", "outer and inner loops", "full autopilot", "reversibility against verifiability", "the transcript-mining wheel") ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- People: Matt Pocock is the host (drama degree, TypeScript educator at Total TypeScript, maintainer of a popular skills library, filming a software-factory course). poteto is the guest (Lauren Tan, @poteto, ex-Meta React team and ex-Netflix, joined [[Cursor]] in March 2026, works on the agents window and [[Grok Bot|Grokbot]], author of [[pstack]]) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- poteto gave a talk on shipping 2,500 PRs in a month in early October 2026; it reached about 3M views on X ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

## Key Points

### The 2,500-PR claim, unpacked

- 2,500 PRs are not 2,500 features. Most is gardening: bug fixes, performance work, removing banned patterns, migrations, and a toy rewrite in another language ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Nobody opens 2,500 chats. More than 10 coordinator agents ("chiefs of staff") run at once, each owning an area and spawning sub-agents. External triggers supply the work ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Agents merge their own PRs after an intense verification loop. Review happens after landing, by reading the commit history each morning ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- It took months of environment work. poteto's caveat: this is hard, and no skill library makes it easy on its own ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Thesis: "the bottleneck is no longer the model; it is how well you transfer intent, how much the agent can verify for itself, and how much of your judgment you have moved into the environment" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### The trust ladder (timeline, 2026)

The [[Progressive Autonomy|trust ladder]] is the progression from micromanaging one agent to agents merging their own code. Each rung was earned by removing the human as the proxy between agent and reality ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

| When | What happened | Lesson |
| --- | --- | --- |
| Jan to Feb | Burnt out at Meta, took a month off, started an AI-coding side project; nerd-sniped by custom orchestrators and terminal agents | Hours spent micromanaging one agent, writing skills that could not be measured: "flying blind" |
| Feb to Mar | Side project grew a skills folder and a "brain directory"; later the basis of pstack | The goal was to extract one's own ability and hand it to the agent |
| March | Joined Cursor; abandoned personal skills | Wrong: rigor and verification lessons were the most transferable part |
| Early April | Fixed the laggy agents window by hand with flame graphs and heap snapshots | poteto was the "meat proxy" between agent and Chrome DevTools |
| April on | Built the verification skill (first skill at Cursor); started hill-climbing performance in a loop | Verification, not the how/why skills, first allowed climbing, because the agent could see its own result |
| Spring to summer | Split Grokbot's eight 10,000-line god files into feature directories; built the internal Dune framework and strict lint; every app got an auto-maintained verification skill | Every repeated agent mistake became a lint rule or convention |
| Summer | Connected the outer loop (Grokbot routines on Slack, X, email, Linear) to the inner loop (Cursor Projects coordinators) | Agents fetch their own context |
| Recent | Full autopilot: verifier agents fuzz each PR; agents merge overnight | Review moved after the merge, to morning sampling |
| Early October | The 2,500-PR talk | The prerequisite is the environment, not the number of agents |

([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]])

- Rungs one and two still routed every result through the human. Rung three, verification, is where the agent first sees its own work; everything above compounds on it ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The action checklist names six rungs: 1 to 2 sharpen the knives (skills from interventions and transcripts), 3 give the agent hands and eyes (verification), 4 constrain the environment, 5 connect the loops, 6 step away (autopilot) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Domain expertise, intent and language

- With good frontier models (poteto names Opus 5.5), the limit is how clearly a human expresses intent in a form the agent can carry out ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Domain expertise is worth more, not less: a doctor or lawyer who is a little tech-curious and has a clear vision can now build real products ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Words are compressed intent: one word carries a bundle of meaning and changes behaviour more than a paragraph. Examples: "TDD" makes the agent write tests first ([[Test-Driven Development]]); "tautological" (Matt's tip, copied into pstack) stops tests that restate the implementation; "grill" makes the agent interrogate the user before building ([[Grilling]]); "verification" gives hands and eyes; "gardening" reframes maintenance as continuous agent upkeep ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- "A skill, after all, is just markdown; any magic in it is the words chosen" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### The Michelin Kitchen metaphor

- poteto prefers [[Michelin Kitchen]] to "software factory": "factory" suggests volume without craft; a kitchen keeps quality, taste and the chef's name on the plate in a system that still scales ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The chef is the CEO of the kitchen (tech lead): not cooking every dish but deciding ordering, storage, prep and how the room runs. Agents write the code but the engineer's reputation stays attached ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Mapping: home cook doing everything = micromanaging one agent; family crowding in = agents without structure; sous chefs = sub-agents; executive chef = coordinator agent (Cursor Projects); knives carried between jobs = your own skills; dull knives = never learning your tools; garlic press = CLIs, scripts, codemods; where everything lives = conventions, framework, lint rules; orders at the pass = triggers from Slack, X, email, Linear via Grokbot; tasting = reviewing PRs, at scale by sampling; second and third restaurant = running many projects at once; chef's name on the menu = your reputation on the output ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Dark kitchen or dimmer switch: Matt asks whether this is a [[Dark Factory]]. poteto says partly, since agents merge overnight. Matt contrasts it with Karpathy's original vibe coding, where code almost stops existing; here code and environment are everything. They settle on a dimmer switch, and the kitchen image because a restaurateur still drops by to taste ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Verification: the first skill to build

- [[Agent Verification|Verification]] is the one skill poteto says belongs in every toolkit: an agent that cannot see its result cannot iterate, and the human stays the proxy forever ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- It gives the agent "hands and eyes": run the code, use the app like a human user, debug, take traces and snapshots ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Verification is what makes an [[Loop Engineering|agent loop]] a loop. Hill climbing is the same loop driven by a rubric or score instead of yes/no; Karpathy's auto-research is built on the same idea ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The skill ships with a custom CLI, "just glue around Playwright and the Chrome DevTools Protocol", for three reasons: (1) context: spend as little context as possible (compaction used to be poor); (2) determinism: launch, navigate, click and snapshot leave the agent's judgement, and the skill becomes a thin wrapper; (3) speed and consistency: agents stopped rebuilding throwaway scripts each time. Matt reads this as information hiding ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- At Cursor every app has its own automatically maintained verification skill ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Determinism versus judgement

- Every piece of agent work sits on a gradient from mechanical to judgement-based; the mechanical end should be code, not prompts ([[Deterministic Agent Guardrails]]; [[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Rule: extract deterministic parts into scripts and CLIs; leave the agent only what needs judgement. Examples: the verification CLI; migrations via codemods that crawl the AST; lint rules and type constraints ("a mistake the agent keeps making is cheaper to forbid than to explain") ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Matt's extension: anything the agent reliably gets wrong should be made impossible in the environment, not corrected in a prompt ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### The environment is the new job

- The engineer's job is to build the environment: one way to do things, every repeated mistake turned into a constraint, the easy path is the right path. Frontier models still take shortcuts, so most of poteto's skills exist to make the easy thing the right thing ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Matt's definition of a good codebase: easy to change because guard rails keep humans and agents on narrow paths (lint, type checks, and the shape of abstractions) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Type narrowing is the model: constraints reduce the space of possible code the way type guards reduce a broad type to one precise type ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- [[Dune Framework|Dune]]: Cursor's internal, closed-source framework, "an internal Next.js for their Electron apps": very restrictive lint, one way to do something, every feature in its own directory, a registry that discovers features by crawling the codebase. It came from pain: early Grokbot was about eight god files of 10,000+ lines each ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Observe, then constrain: watch how agents fail and turn each repeated mistake into a lint rule, type or convention ([[Encode Lessons in Structure]]). Agents bump into constraints when they matter instead of memorizing rules; new human hires benefit too ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Inner loop and outer loop

- [[Inner Loop and Outer Loop|Inner loop]]: agent engineers building toward a "snapshot of intent", which goes stale when new information arrives ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Outer loop: personal agents such as [[Grok Bot|Grokbot]] with connectors (email, calendar, Slack, Linear, X, Plaid) run routines that subscribe to a channel, for example "watch for bug reports about the [Grok Bot] desktop app and send them to my Cursor project". A simpler version is a Slack MCP or subscription in your own harness ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Connected: a bug report arrives, an agent triages it, reproduces it with the verification skill, and confirms it exists on main. Guiding question: "where am I the bottleneck, and why do my agents need me to answer this?" poteto finds terms like "company brain" or "context graph" overcomplicated ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Cursor Projects: a coordinator agent in the cloud with its own computer. It does no implementation; it holds tasks, delegates, spawns and supervises sub-agents. When 30 issues land at once it picks a topology for the team ([[Orchestration Engineering|Agent Orchestration Patterns]]; [[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Batch related issues under one coordinator: one agent per bug duplicates work and hides the higher-level problem ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- "Context, not control" (from poteto's Netflix days): drive outcomes by giving context, not by micromanaging ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The unlock question: "how do I get to the point where my agent can merge its own code?" Today more than 10 coordinators run at once (desktop performance, user-reported bugs, a toy rewrite) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Gardening and buffers

- [[Gardening Loops|Gardening]]: continuous upkeep (foot-guns, performance regressions, pattern migrations) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Ban-pattern routine: (1) an agent scans for a banned React pattern; (2) it does not fix it but appends the finding to a document; (3) poteto reads the document every couple of days; (4) notices many entries share an underlying cause; (5) fixes the root cause, often as a lint rule or convention ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- A buffer beats instant execution: dispatching sub-agents at every order hides the big picture; a queue lets patterns surface. This is also a reason for a chief-of-staff agent that sees every report. Matt said the idea might change the software-factory course being filmed the next week ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Reviewing 2,500 PRs: sampling, not blocking

- No pre-merge review; poteto [[Sampled Review|samples]] the commit history each morning and scrutinizes a sample of PRs ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Fix the kitchen, not the cook: a one-off mistake often needs nothing; several agents taking the same shortcut means amend the skills, constraints, lint rules and types ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Full autopilot (a pstack mode): spawn verifier agents per PR that fuzz the running app like a real user, fix issues, re-run, land when clean. Token-intensive and tunable (ten verifiers, one, or a plain "verify your own work"). The morning after: revert or modify and add the missing lint rule. The first night was frightening; poteto now sleeps better ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### One-way doors and verifiability

- Matt asks about medical, legal or financial software, where many PRs may be [[One-Way and Two-Way Doors|one-way doors]] (data loss, irreversible) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- poteto: where work is verifiable, a one-way door becomes a two-way door in practice; where verification is weak, reaching autopilot is very hard and nobody has the answer yet ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Prediction: new agent-oriented languages. Example: Bend, which marries programming with proofs (formerly a separate language such as Lean or TLA+). "If the code compiles and the proof shows it is correct", why not merge ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Skills philosophy: your own knives

- A skill is a process written in markdown ([[Agent Skills]]). pstack and [[Matt Pocock Skills|Matt's library]] are complementary: grill-me with docs, wayfinder with pstack's execution skills, wayfinder plus poteto-mode into a custom mode ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Mine your transcripts (Matt's tip, endorsed by poteto): find where you corrected the agent and ask an agent to propose lint rules or skills. pstack encodes this as recall (rebuild context from past chats), correct (mine history for repeated mistake classes, fix each at the highest level: architecture, types, lint, CI, tests, docs) and automate-me (draft your own mode skill) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Skills are shrinking: implementation detail (exact commands, scripts) can be deleted with the latest models, leaving the workflow as steps ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### pstack details named in the report

- [[pstack]] is published in Cursor's plugins repo (`cursor/plugins/pstack`), with a standalone mirror at `github.com/backnotprop/pstack`; it has skills, playbooks and 24 one-line principles ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- poteto-mode: entry skill that matches a task to a playbook (bug fix, perf, hillclimb, autopilot-full, orchestrate, autonomous run). create-verification-skill generates a project-local verify skill with a feature map; maintain-verification-skill keeps it in sync. Also how, why, unslop (removes AI tells from writing), recall, correct, automate-me, and a dormant "benny" automation that triages Slack issue reports, then reproduces and fixes confirmed bugs with UI evidence ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- pstack's default panel pairs Opus 5.5 with Grok ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

## Entities

- [[poteto]], [[Matt Pocock]], [[pstack]], [[Cursor]] (including Cursor Projects and the agents window), [[Grok Bot|Grokbot]], [[Dune Framework]], [[Matt Pocock Skills]], [[Andrej Karpathy]] (auto-research, vibe coding) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Passing mentions: Uncle Bob (earlier guest), Gordon Ramsay (chain-of-restaurants analogy), Bend, Lean, TLA+, Playwright, Chrome DevTools Protocol, Linear, Plaid, Netflix, Meta, TypeScript Conf, "SpaceX AI" (poteto's name for Cursor's current parent) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

## Concepts

- [[Michelin Kitchen]], [[Software Factory]], [[Dark Factory]], [[Progressive Autonomy]], [[Agent Verification]], [[Loop Engineering|Agent Loop]], [[Deterministic Agent Guardrails]], [[Encode Lessons in Structure]], [[Inner Loop and Outer Loop]], [[Orchestration Engineering|Agent Orchestration Patterns]], [[Gardening Loops]], [[Sampled Review]], [[One-Way and Two-Way Doors]], [[Agent Skills]], [[Grilling]], [[Test-Driven Development]], [[Context Engineering]] ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

## Notable Quotes

- "the bottleneck is no longer the model" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]])
- "a mistake the agent keeps making is cheaper to forbid than to explain" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]])
- "where am I the bottleneck, and why do my agents need me to answer this?" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]])
- "Context, not control" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]])

## Open Questions

- How to run autopilot merging in domains with weak verification (medical, legal, financial) is left open by both speakers ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The transcript was auto-captioned; product names (Grokbot, "SpaceX AI", Opus 5.5) come from the report's best reading of garbled captions ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The nine embedded diagrams are missing from the raw file ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
