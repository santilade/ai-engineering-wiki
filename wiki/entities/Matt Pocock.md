---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]"]
related: ["[[Matt Pocock Skills]]", "[[poteto]]", "[[Addy Osmani]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Deep Modules]]", "[[Wayfinding]]", "[[Michelin Kitchen]]", "[[Software Factory]]", "[[Ralph Loop]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[Spec-Driven Development]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Superpowers]]", "[[pstack]]", "[[Spec Kit]]", "[[Andrej Karpathy]]", "[[Agent Instruction Files]]", "[[Domain-Driven Design]]", "[[Agent Skills]]", "[[One-Way and Two-Way Doors]]", "[[Dark Factory]]", "[[Progressive Disclosure]]", "[[LLM Wiki]]", "[[Progressive Autonomy]]", "[[Context Engineering]]", "[[Spec Frameworks Compared]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[Tracer Bullets]]", "[[Test-Driven Development]]", "[[Feedback Loops]]", "[[Phase Boundaries]]", "[[Human-in-the-Loop]]", "[[Code Review Agents]]", "[[Claude Code]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Multimodal Code Review]]", "[[AI Slop]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[Theory of Constraints]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[Leading Words]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Philipp Schmid]]", "[[Skill Evals]]", "[[Taste]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[2026-09-10 Design at the Speed of Adjectives]]", "[[Paul Bakaus]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-10-18 Stop Telling Agents How]]", "[[2026-09-11 Building Ambitious Software]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Steve Yegge]]", "[[Context Compaction]]", "[[Context Rot]]", "[[Prototyping]]", "[[2026-08-20 The Era of Compound Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, person]
aliases: [mattpocock, Matt]
---

TypeScript educator (Total TypeScript, AI Hero) and author of the [[Matt Pocock Skills]] repository ("Skills For Real Engineers"), a set of small composable agent skills grounded in classic software-engineering books ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Michelin Kitchen Not Software Factory]]). Openly against frameworks that own the process ([[2026-11-27 Matt Pocock Skills Repository]]).

## Details

### Background

- Has a drama degree, teaches TypeScript (Total TypeScript), maintains a popular skills library, is filming a software-factory course, and earlier hosted Uncle Bob ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Runs the AI Hero site and newsletter (aihero.dev); the README claims about 60,000 newsletter subscribers ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- The README credits *The Pragmatic Programmer* (Thomas and Hunt), *Domain-Driven Design* (Eric Evans), *A Philosophy of Software Design* (John Ousterhout) and *Extreme Programming Explained* (Kent Beck) ([[2026-11-27 Matt Pocock Skills Repository]]); the talk also names The Pragmatic Programmer and DDD as the lineage ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Also authors [[Sandcastle]], a deterministic loop for AFK agent work, which the implement-spec docs recommend over agent orchestration for truly AFK work ([[2026-11-27 Matt Pocock Skills Repository]]). He built it in about a week before April 2026 ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

### Positions

- Rejects process-owning frameworks: "Approaches like GSD, BMAD, and Spec-Kit try to help by owning the process. But while doing so, they take away your control and make bugs in the process hard to resolve." ([[2026-11-27 Matt Pocock Skills Repository]]). The talk calls Pocock openly "anti-framework" and adds [[Superpowers]] to the list ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Personal rule for the repo: a behaviour that composes from existing skills does not get a new skill; the repo takes no new-skill contributions ([[2026-11-27 Matt Pocock Skills Repository]]).
- Uses GitHub, which is why GitHub is the first-class issue tracker in the skills ([[2026-11-27 Matt Pocock Skills Repository]]).
- Names four failure modes and routes each to a skill: misalignment to [[Grilling]], verbosity to a glossary ([[Ubiquitous Language]]), broken code to types, tests and `/diagnosing-bugs`, ball of mud to `/improve-codebase-architecture` ([[2026-10-13 Modern AI Engineering Workbook]]).
- AI Engineer talk (reported 26 Sep 2026): a factory is a system where agents and deterministic code start the work; it needs three brakes (cheap automated checks, an AI reviewer that commits fixes, human review for high-stakes changes); "stop the slop" first; PRs faster than humans can review make a "slop cannon" ([[2026-10-13 Modern AI Engineering Workbook]]). The primary recording is now ingested; see the section below ([[2026-09-26 Fixing the PR Bottleneck]]).
- Ran the cohort "Software Factories for Real Engineers" (9 to 20 Nov 2026), with an Environment plus Process layer and a Strategic layer ([[2026-10-13 Modern AI Engineering Workbook]]).
- Ralph tips: iteration caps of 5 to 10 for small tasks and 30 to 50 for larger ones; a Docker sandbox ([[2026-10-13 Modern AI Engineering Workbook]]); see [[Ralph Loop]].
- Cautions against auto-updating memory loops, and says thousand-ticket claims come from AI labs or companies with unlimited tokens ([[2026-10-13 Modern AI Engineering Workbook]]).

### In the AI Engineer Europe talk (April 2026)

"It Ain't Broke: Why Software Fundamentals Matter More Than Ever", posted 23 Apr 2026, an 18-minute talk the day before the workshop below. It overlaps the workshop (specs to code, design concept, gray boxes); what it adds ([[2026-04-23 Software Fundamentals Matter More Than Ever]]):

- Thesis: "code is not cheap. In fact, bad code is the most expensive it's ever been", because AI does well only in a codebase that is easy to change; so "software fundamentals matter more than ever" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Spec-Driven Development]] and [[AI Slop]].
- Built as failure modes, each fixed by a book and a skill: the AI didn't do what I wanted ([[Grilling|grill-me]], Brooks's design concept); too verbose ([[Ubiquitous Language]], from DDD); it doesn't work and does too much at once ([[Feedback Loops]], "outrunning your headlights", [[Test-Driven Development|TDD]]); a shallow codebase the AI cannot explore ([[Deep Modules]], `improve-codebase-architecture`); your brain can't keep up (design the interface, delegate the implementation) ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). The later README keeps four of these failure modes ([[2026-11-27 Matt Pocock Skills Repository]]).
- AI is "a kind of tactical programmer"; the human must think "on the strategic level" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Human-in-the-Loop]].
- Was then teaching a course he calls "[Claude] Code for Real Engineers" (Inference: title misheard in the captions), and was new to DDD ("still kind of on the edge of exploring") ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

### In the AI Engineer Europe workshop (April 2026)

With the talk above, the earliest Pocock source in the wiki; skill names and some numbers differ from the later repository ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

- Thesis: "software engineering fundamentals, the stuff that's really crucial to working with humans, also works super well with AI"; the two constraints to design around are the smart and dumb zone (credited to [[Dex Horthy]]) and the agent's Memento-like forgetting ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Phase Boundaries]].
- Workflow: idea, optional research and prototype, PRD as "destination document", a Kanban board of [[Tracer Bullets|tracer-bullet]] issues with blocking relationships, AFK implementation in a loop, then human QA and code review; "the day shift for the human", "the night shift" for the AI ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Human-in-the-Loop]].
- Against "specs to code": "I tried this. I really tried it. And it sucks", because "the code is your battleground"; he keeps a module map in mind through planning and implementation ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Spec-Driven Development]] and [[Deep Modules]].
- Does not read his PRDs (they only test the model's summarizing), deletes them after implementation to avoid "doc rot", and rarely uses CLAUDE.md ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Own your planning stack: with no clear winner among Spec Kit, OpenSpec or Taskmaster, "you need to own as much of your planning stack as you possibly can" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- TDD is "absolutely essential"; feedback-loop quality "is the ceiling" on agent output ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Test-Driven Development]] and [[Feedback Loops]].
- Manual QA is where he imposes taste; without a human touch "you just end up with slop" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Uses Sonnet to implement and Opus to review; pushes coding standards to the reviewer and lets the implementer pull them ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Code Review Agents]].
- On [[Claude Code]]: "democracy is the worst way to run a country apart from all the other ways ... That's how I feel about Claude Code" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Main advice: read the old books (*The Pragmatic Programmer*, Brooks's *The Design of Design*, Ousterhout, Fowler), "an absolute gold mine if you want to throw that into prompts" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

### In the AI Engineer World's Fair talk (June 2026)

"The Missing Manual: How To Write Great Skills", recorded for the San Francisco World's Fair he could not attend, posted 29 Jun 2026 ([[2026-06-29 Building Great Agent Skills The Missing Manual]]):

- Names "skill hell": many free skills, no shared rubric to tell good from bad, for individuals and organizations alike ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Four-part checklist: trigger, structure, steering, pruning, encoded in a `writing-great-skills` skill (later `writing-for-agents`) ([[2026-06-29 Building Great Agent Skills The Missing Manual]], [[2026-11-27 Matt Pocock Skills Repository]]). See [[Agent Skills]].
- Prefers user-invoked skills to keep "full control" and avoid the unpredictability and trigger evals of model-invoked ones, unlike [[Superpowers]] ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). See [[Skill Evals]].
- Calls [[Leading Words]] "the kind of main thing I want you to get from this talk" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Replaced plan mode with `grill-with-docs` followed by `to-prd` as separate skills, so the questioning phase gets more legwork ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). See [[Grilling]].

### In the AI Engineer Paris talk (September 2026)

"Fixing the PR Bottleneck", posted 26 Sep 2026: make human review faster by raising quality before the PR reaches a person ([[2026-09-26 Fixing the PR Bottleneck]]).

- Three brakes in layers: automated checks, automated review, human review; without them, factory triggers make a "slop cannon"; "code is the environment your agent operates in" ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Software Factory]] and [[AI Slop]].
- "Checks can lie": tautological, structure-sensitive and cannot-fail tests ("Opus 5 got addicted to these"), fixed by designing deeper modules ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Test-Driven Development#Checks that lie]] and [[Deep Modules]].
- "Don't put coding standards in your implementer agent": implementation is overloaded, review is underloaded; standards go in `CODING_STANDARDS.md` for the reviewer, not AGENTS.md ([[2026-09-26 Fixing the PR Bottleneck]]). In April he still let the implementer pull standards ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Code Review Agents]].
- "Don't outsource automated review. Build your own", and "the reviewer should commit" fixes rather than comment ([[2026-09-26 Fixing the PR Bottleneck]]).
- Review depth by door type and blast radius; PR summaries in pseudocode, after [[Dex Horthy]]'s `show-me`; "you're reviewing the system that creates" the code, through `retro` ([[2026-09-26 Fixing the PR Bottleneck]]). See [[One-Way and Two-Way Doors]], [[Multimodal Code Review]], [[Retrospective Loop]].
- Refactoring now belongs to the review's context window ("essentially a red-green-refactor approach" across two agents) ([[2026-09-26 Fixing the PR Bottleneck]]).

### In the conversation with poteto

- Known for the skills grill-me, wayfinder and docs, and for the tip on eliminating tautological tests, which [[pstack]] copied ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Interested in language: how an agent hooks onto a word and reuses it in its thinking traces ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Proposed the "dimmer switch" image (some parts of a factory dark, some lit), the extension "make it impossible in the environment" instead of correcting it in a prompt, and the tip to mine past transcripts for corrections ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Said "my kitchen has a capacity of one" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Note: that report calls the host only "Matt"; the identification as Matt Pocock comes from the raw folder name `poteto-x-matt-pocock` and the Total TypeScript detail ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

### Media

- Podcast with the Pragmatic Engineer (17 Sep 2026, "Memento-driven development"); Latent Space interview (20 Aug 2026) on wayfinder and AFK planning; a livestream with Lauren Tan (about 2 Oct 2026) ([[2026-10-13 Modern AI Engineering Workbook]]).

### Referenced by others

- Raymond Weitekamp of [[OpenProse]] (October 2026) built an "auto Pocock" prose program that runs Pocock's workflow (grill me, then TDD and the rest), with each sub-agent loading the next skill in the sequence, to show OpenProse can wire skills in order ([[2026-10-18 Stop Telling Agents How]]).

## Relationships

- Author of [[Matt Pocock Skills]] ([[2026-11-27 Matt Pocock Skills Repository]]) and [[Sandcastle]] ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Credits [[Dex Horthy]] of [[HumanLayer]] with the smart zone and dumb zone ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Conversation partner of [[poteto]] in the source of the [[Michelin Kitchen]] idea ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Philipp Schmid]] (Google DeepMind, July 2026) credits him for the no-ops tip and tells his audience to run Pocock's `writing-great-skills` over their skills; Schmid's view that production agents need trigger evals differs from Pocock's avoidance of them ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Skill Evals#Open Questions]].
- Compared with [[Addy Osmani]] and poteto in a skill-pack talk ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The workbook says Pocock's factory definition is closer to the kitchen than to the dark factory ([[2026-10-13 Modern AI Engineering Workbook]]); see [[Software Factory]].
- [[Kyle Mistele]] (July 2026) puts Pocock's "Bad code is the most expensive it's ever been" on a slide as a reason to keep reading agent code ([[2026-07-25 Loop Engineering from First Principles]]).
- [[Paul Bakaus]] (July 2026) credits Pocock for the Leitwort idea behind [[Impeccable]]'s design adjectives ([[2026-09-10 Design at the Speed of Adjectives]]). See [[Leading Words]].
- See also: [[Steve Yegge]], [[Context Compaction]], [[Context Rot]], [[Prototyping]].
