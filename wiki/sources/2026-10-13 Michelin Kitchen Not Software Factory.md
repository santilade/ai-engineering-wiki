---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]"]
related: ["[[Matt Pocock]]", "[[poteto]]", "[[Cursor]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Andrej Karpathy]]", "[[Dune Framework]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Inner Loop and Outer Loop]]", "[[Agent Orchestration Patterns]]", "[[Gardening Loops]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Retrospective Loop]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Agent Skills]]", "[[Agent Loop]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Benny]]", "[[Skill Evals]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, michelin-kitchen, verification, agent-skills, podcast]
---
The vault owner's visual report (13 Oct 2026) on a conversation between [[Matt Pocock]] (host) and [[poteto]] (Lauren Tan, guest) about the [[Progressive Autonomy|Trust Ladder]], verification, environment design and shipping 2,500 PRs a month with agents. It is the source of the [[Michelin Kitchen]] metaphor that the vault owner's later operating model (the plan of the [[Kitchen Project]] proof of concept) is named after ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

## Summary

- Author: the vault owner (byline on the report). The report is built from an auto-captioned transcript of the conversation, with names checked against the pstack repository; the original diagrams appear in the raw file only as "embedded content" placeholders ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Tools, projects, people and references]]).
- How it relates to the other two sources: it is the first of the three. [[2026-10-13 Modern AI Engineering Workbook]] (same day) draws on it as "the podcast report", and [[2026-10-16 AI Kitchen Operating Model]] lists it as the reference for the kitchen analogy and quotes its "Skills philosophy" section ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]; [[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#References]]).
- Pronouns: the report's "he" for poteto is an error; the vault owner confirmed she/her (2026-11-28). The report rests on an auto-captioned transcript ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Thesis: the bottleneck is no longer the model. It is how well you transfer intent, how much the agent can verify for itself, and how much of your judgement you have moved into the environment ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]]).

## Key Points

### The claim behind 2,500 PRs

- 2,500 PRs are not 2,500 features. Most volume is gardening: bug fixes, performance work, removing banned patterns, migrations, and a toy rewrite in another language ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]]).
- More than 10 coordinator agents ("chiefs of staff") run at once, each owning an area and spawning sub-agents. External triggers supply the orders ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]]).
- Agents merge their own PRs after an intense verification loop. Review happens after landing, by reading the commit history each morning ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]]).
- poteto's own caveat: it took months of environment work, and no skill library makes it easy on its own ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]]).
- The 2,500 is one point on a growing count, not a rival figure. The talk posted 21 Sep 2026 says about 2,000 PRs a month in its audio (the post title says 2,500); this report (13 Oct 2026) rounds that claim to 2,500; poteto's later "Slop Into Gold" talk says about 3,000 in one month ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.6 The published numbers]], [[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]], [[2026-11-28 Poteto Slop Into Gold Talk#Summary]]). The vault owner confirmed this reading (2026-11-28).
- The report shows four layers, each built on the one below, with the environment first; the human's job shifts from checking everything to sampling as trust rises ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]]).

### The trust ladder (poteto's 2026 timeline)

- Jan-Feb: burnt out at Meta (React team), took a month off, started an AI-coding side project; spent hours micromanaging one agent and writing skills that could not be measured ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]).
- Feb-Mar: the side project grew a skills folder and a "brain directory"; it became the basis of [[pstack]]. March: joined [[Cursor]] and dropped the personal skills, wrongly assuming they would not transfer ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]).
- Early April: fixing the laggy Cursor agents window by hand with flame graphs and heap snapshots made poteto the "meat proxy" between agent and Chrome DevTools. From April: built the verification skill, the first at Cursor, and started hill-climbing performance in a loop ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]).
- Spring-summer: split Grokbot's eight 10,000-line god files into feature directories, built the internal [[Dune Framework|Dune]] framework and strict lint rules; every app got an auto-maintained verification skill ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]).
- Summer: connected the outer loop (Grokbot routines watching Slack, X, email, Linear) to the inner loop (Cursor Projects coordinators). Recent: full autopilot, verifier agents fuzz each PR and agents merge overnight ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]).
- The ladder has six rungs. Rungs 1-2 still routed every result through the human; rung 3, verification, is where the agent could first see its own work, and everything above compounds on it ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]).

### Intent and language

- As frontier models improve (poteto singles out Opus 5.5), the limit is how clearly a human can express intent. Domain expertise is worth more, not less: a tech-curious doctor or lawyer with a clear vision can now build products ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Domain expertise, intent and language]]).
- Words are compressed intent. Words that change agent behaviour: TDD (tests first), tautological (stops tests that restate the implementation; Pocock's tip, copied into pstack), grill (interrogate the user before building), verification, gardening ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Domain expertise, intent and language]]).

### The Michelin Kitchen metaphor

- poteto prefers "Michelin kitchen" to "software factory": factory suggests volume without craft; a kitchen keeps quality, taste and the chef's name on the plate in a system that still scales ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The Michelin Kitchen metaphor]]).
- The chef is the tech lead: not cooking every dish, but deciding ordering, storage, prep and how the room runs. Skills, environment and codebase are the new ingredients ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The Michelin Kitchen metaphor]]).
- Mapping: home cook = micromanaging one agent; family crowding in = agents with no structure; sous chefs = sub-agents; executive chef = coordinator agent (Cursor Projects); a chef's own knives = your own skills; garlic press = CLIs, scripts, codemods; where things live = conventions, framework, lint rules; orders at the pass = triggers from Slack, X, email, Linear; tasting = PR review (sampling at scale); second and third restaurant = many projects at once; chef's name on the menu = your reputation ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The Michelin Kitchen metaphor]]).
- Chain of restaurants: once one kitchen runs without poteto, the second and third open; each project or big chat is a restaurant. Pocock adds that manually opening chats is carrying orders to the chefs yourself ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The Michelin Kitchen metaphor]]).
- Dark factory or dimmer switch: poteto's setup is partly dark (agents merge overnight), but unlike Karpathy's vibe coding the code and environment are everything. poteto and Pocock settle on a dimmer switch, and on the kitchen because a restaurateur still drops by to taste ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The Michelin Kitchen metaphor]]).

### Verification first

- Verification is the one skill poteto says belongs in every toolkit: give the agent hands and eyes to run the code, use the app like a user, and take traces and snapshots. Without it the human stays the proxy ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Verification is what makes a loop a loop. Hill climbing is the same loop driven by a score or rubric instead of yes/no; Karpathy's auto-research uses the same idea ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- The skill wraps a custom CLI, "just glue" around Playwright and the Chrome DevTools Protocol, for three reasons: save context, make the mechanical part deterministic, and give every agent the same consistent tool instead of each rebuilding it ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- At Cursor every app has its own automatically maintained verification skill. In full autopilot, per-PR verifier agents fuzz the app, fix regressions and repeat until the PR can land; it is token-intensive and tunable from ten verifiers to one ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Determinism vs judgement

- All agent work sits on a gradient from mechanical to judgement. Extract the mechanical part into scripts and CLIs; leave the model only the judgement ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Determinism vs judgement]]).
- Examples: the verification CLI, migrations as AST codemods, lint rules and type constraints. Pocock's extension: anything the agent reliably gets wrong should be made impossible in the environment, not corrected in a prompt ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Determinism vs judgement]]).

### The environment is the new job

- The engineer now builds the environment: one way to do things, every repeated mistake turned into a constraint, the easy path the right path ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The environment is the new job]]).
- TypeScript type narrowing is the model: constraints reduce the space of possible code until one shape remains ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The environment is the new job]]).
- [[Dune Framework|Dune]]: Cursor's closed-source "internal Next.js" for Electron apps; very restrictive lint, one feature per directory, a registry that discovers features by crawling the codebase. It came from Grokbot's god files ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The environment is the new job]]).
- Observe, then constrain: when a mistake repeats across agents, turn it into a lint rule, type or convention. The same environment makes a new human hire productive on day one ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The environment is the new job]]).

### Inner loop, outer loop, chief of staff

- Inner loop: agent engineers building toward a snapshot of intent that goes stale when new information arrives. Outer loop: personal agents (Grokbot) with connectors and routines that watch Slack, X, email, Linear and send work to a Cursor project ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Joined loops let agents fetch their own context: triage, reproduce with the verification skill, confirm the bug is on main. Guiding question: where am I the bottleneck? poteto finds "company brain" and "context graph" needlessly abstract ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- A Cursor Project is a cloud coordinator agent with its own computer that never implements; it delegates, supervises and picks a topology for a batch. Batching related issues under one coordinator reveals the higher-level problem that one agent per bug hides ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- "Context, not control", a Netflix management principle, carries over to agents. The unlock question was: how do I get my agent to merge its own code? ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Gardening and buffers

- Gardening is continuous agent upkeep: foot-guns, performance regressions, pattern migrations ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Gardening, buffers and the chief of staff]]).
- The ban-pattern routine scans for banned React patterns but fixes nothing; it appends findings to a document read every couple of days, so the fix goes to the root cause (often a lint rule). A buffer beats instant execution because pure execution misses the big picture ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Gardening, buffers and the chief of staff]]).
- Pocock said the chief-of-staff idea might change the software-factory course he was filming the next week ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Gardening, buffers and the chief of staff]]).

### Review by sampling, doors, verifiability

- poteto does not review before merge; a morning sample of the commit history is scrutinised. One-off mistakes need nothing; the same shortcut across several agents means "amend the kitchen" (skills, constraints, lint, types) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Full autopilot is a pstack mode; corrections after the fact are reverts, edits and the missing lint rule. The first night was frightening; poteto now says the sleep is better ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Pocock's question on one-way doors (medical, legal, financial): poteto answers that strong verification turns a one-way door into a two-way door in practice; where verification is weak nobody has the answer yet ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#One-way doors and verifiability]]).
- poteto predicts agent-oriented languages; Bend, which marries programming with proofs, is the example, against separate proof languages such as Lean or TLA+ ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#One-way doors and verifiability]]).

### Skills philosophy

- A skill is a process written in markdown. Pocock's and poteto's libraries are complementary (grill-me with docs, wayfinder with pstack execution skills, wayfinder with poteto-mode) ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Bring your own knives: trust is trust in your own sharpened tools, and everyone's set differs ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Mine your transcripts for places you corrected the agent, then propose lint rules or skills. pstack encodes this as `recall`, `correct` and `automate-me` ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Skills are shrinking: implementation detail can be deleted with newer models, leaving a series of steps ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### Action checklist (by rung)

- Rungs 1-2: write down each manual intervention; have an agent mine transcripts; cut detail from skills. Rung 3: build a verification skill and CLI; hill-climb one metric. Rung 4: repeated mistakes become lint, types or conventions; one way to do things; codemods for migrations ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).
- Rung 5: route external reports to a coordinator; batch related issues; buffer gardening findings. Rung 6: autopilot one low-risk area; read commit history each morning; classify each area's PRs as one-way or two-way doors ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]).

### pstack items named

| Skill or pack | Purpose |
| --- | --- |
| poteto-mode | Entry skill: matches a task to a playbook (bug fix, perf, hillclimb, autopilot-full, orchestrate, autonomous run) |
| create-verification-skill / maintain-verification-skill | Generate a project-local verify skill with a feature map; keep it in sync |
| how / why | Walkthrough of a subsystem; why it was built that way (source control, issues, docs, chat) |
| unslop | Removes AI tells from writing |
| recall | Rebuilds recent context on a topic from chat history |
| correct / automate-me | Mine history for repeated mistakes and fix at the highest level; draft your own mode skill |
| benny automation | Dormant pack: triages Slack issue reports, reproduces and fixes confirmed bugs with UI evidence |

([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Tools, projects, people and references]])

## Entities

- [[Matt Pocock]]: host; TypeScript educator (Total TypeScript), drama degree, skills-library author, filming a software-factory course.
- [[poteto]]: guest, Lauren Tan; React team, ex-Meta and Netflix, at Cursor since March 2026; author of pstack.
- [[Cursor]]: poteto's employer; Cursor Projects as coordinators; referred to in passing as part of "SpaceX AI".
- [[pstack]], [[Matt Pocock Skills]]: the two skill libraries discussed.
- [[Dune Framework|Dune]]: Cursor's internal Electron framework.
- [[Andrej Karpathy]]: cited for auto-research and vibe coding.

## Concepts

- [[Michelin Kitchen]], [[Progressive Autonomy|Trust Ladder]], [[Agent Verification|Verification Skill]], [[Deterministic Agent Guardrails|Determinism Gradient]], [[Encode Lessons in Structure]], [[Inner Loop and Outer Loop]], [[Agent Orchestration Patterns|Coordinator Agent]], [[Gardening Loops|Gardening]], [[Sampled Review]], [[One-Way and Two-Way Doors]], [[Retrospective Loop|Transcript Mining]], [[Software Factory]], [[Dark Factory]], [[Agent Skills]], [[Agent Loop]].

## Notable Quotes

- "the bottleneck is no longer the model; it is how well you transfer intent" ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#At a glance]])
- "Every repeated agent mistake became a lint rule or convention until bad code was hard to write." ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]])
- "Fix the kitchen, not the cook." ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]])
- "A skill, after all, is just markdown; any magic in it is the words chosen." ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Domain expertise, intent and language]])

## Open Questions

- Talk date: this report places the 2,500-PR talk in early October 2026; the workbook says it was posted 21 Sep 2026 and covers Aug-Sep ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#The journey up the trust ladder]]; [[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.1 Who said what, and when]]). The sources do not settle which date is right.
- The report names the host only as "Matt"; the operating model identifies him as Matt Pocock ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#References]]).
- The report links pstack to the backnotprop mirror; the canonical plugin is cursor/plugins/pstack ([[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen#Tools, projects, people and references]]).
- No revert or incident rate is given for the 2,500 PRs.
