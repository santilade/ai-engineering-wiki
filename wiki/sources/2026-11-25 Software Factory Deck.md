---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/Software Factory.pptx]]"]
related: ["[[Software Factory]]", "[[Factory Project]]", "[[poteto]]", "[[Addy Osmani]]", "[[Matt Pocock]]", "[[Warp]]", "[[pstack]]", "[[Open WebUI]]", "[[Agent Loop]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Retrospective Loop]]", "[[Run Record]]", "[[Factory Benchmarks]]", "[[Agent Evaluation]]", "[[Progressive Autonomy]]", "[[Spec-Driven Development]]", "[[Cursor]]", "[[Factory Engineering]]", "[[Harness Engineering]]", "[[Inner Loop and Outer Loop]]", "[[OpenCode]]", "[[Project Readiness]]", "[[Zach Lloyd]]", "[[LiteLLM]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Factory Dashboard Design]]", "[[One-Way and Two-Way Doors]]", "[[Context Engineering]]", "[[Assistance vs Automation]]", "[[Matt Pocock Skills]]", "[[TypeSafe AI]]", "[[Addy Osmani Agent Skills]]", "[[Kitchen Project]]"]
supersedes: []
superseded_by: []
tags: [software-factories, poc, factory-architecture, agent-loops, agent-evaluation, build-vs-buy]
---
A 6-slide internal deck, written for the CTO of Loomis, that proposes a [[Software Factory]] proof of concept (POC): a set of agent loops that run in Kubernetes, with a full record of every run, connected to Jira, GitLab, [[Open WebUI]] and the monitoring ([[raw/software-factories/Software Factory.pptx]]). It gives the background, a three-phase plan, a three-layer loop model, the logging/scoring/benchmarking side effect, and a build-vs-buy comparison with the vendor Insight ([[raw/software-factories/Software Factory.pptx]]).

## Summary

The deck is written in the first person plural by the team that builds the factory and matches the [[Factory Project]] design, so it is very likely the vault owner's own work ([[raw/software-factories/Software Factory.pptx]]). The slides carry a "Loomis Confidential - Authorized Recipients Only" footer ([[raw/software-factories/Software Factory.pptx]]). Most detail is in the speaker notes, which cite [[poteto]], [[Addy Osmani]], [[Matt Pocock]], [[pstack]], OpenAI, Microsoft, METR and Stripe ([[raw/software-factories/Software Factory.pptx]]).

## Key Points

What the deck says about the vault owner's own factory is a POC plan as of 2026-11-25, not a final design. Claims about third parties keep their own framing.

### Purpose and scope (slide 1)

- Notes: the first slides give the main points, the later slides the details. The factory is a set of agent loops in Kubernetes; each run has a full record; it connects to Jira, GitLab, Open WebUI and the monitoring already in use ([[raw/software-factories/Software Factory.pptx]]).

### Background (slide 2)

- Timeline: nine months ago there was no standard, teams used flexible TUIs like OpenCode and ran "coding with AI" sessions; six months ago came the first signs that companies built software factories; three months ago a visit by the Insight team showed that companies use factories in real work today; the last three months were an investigation of what other companies do ([[raw/software-factories/Software Factory.pptx]]).
- Why a factory: "the first solid framework that we found for AI-assisted coding", whose parts can adapt to a fast-changing field. Notes: because tools changed each month, the team did not fix one method and gave teams generic OpenCode instead ([[raw/software-factories/Software Factory.pptx]]).
- References in the field: [[Addy Osmani]] (Director at Google, now at Anthropic), Zach Lloyd (founder and CEO of [[Warp]], ex Principal Engineer at Google), Lauren Tan ([[poteto]]; Staff Engineer at Meta and Cursor, Principal Engineer at SpaceX), [[Matt Pocock]] (founder of Total TypeScript and AI Hero) ([[raw/software-factories/Software Factory.pptx]]).
- Notes: the investigation produced the three phases and the design of Phase 3 ([[raw/software-factories/Software Factory.pptx]]).

### Three phases (slide 3)

- Phase 1, AI-assisted development (done): a person works with an agent, uses skills and integrations, and manages the agent's context ([[raw/software-factories/Software Factory.pptx]]).
- Phase 2, first automations (WIP): create the first automations and build trust in them; notes call this "the state today, as an experiment" ([[raw/software-factories/Software Factory.pptx]]).
- Phase 3, software factory (experimental POC): a framework, with the automations running in the cloud ([[raw/software-factories/Software Factory.pptx]]).
- The rule: a phase starts only when the phase before it works. "More agents without a system make more MRs to review, not more value"; notes call many parallel agents without a system "a trap" that gives more stress, not more output ([[raw/software-factories/Software Factory.pptx]]).

### Three layers: build from the inside out (slide 4)

- Model: three concentric layers. Codebase (architecture, lint rules, types, tests, import boundaries, verification CLI, feature map, AGENTS.md); inner loop (plan, implement, verify, create MR, review, merge, deploy); outer loop (intake of feature, bug, alert, incident and tech debt; automation tests; retrospective) ([[Agent Loop]]) ([[raw/software-factories/Software Factory.pptx]]).
- Notes: the model comes from [[poteto]] (Lauren Tan), "who ships thousands of pull requests a month with agents"; the circles touch at the bottom because each layer stands on the one inside it ([[raw/software-factories/Software Factory.pptx]]).
- Codebase layer: the largest input of the agents, and agents copy what they find, good or bad. Poteto turns each correction into a deterministic check (lint rule, type, test, better API), bans what needs nuance (such as `useEffect` and most comments), forbids imports between directories that must stay apart, and writes prose like AGENTS.md last ([[Deterministic Agent Guardrails]]) ([[raw/software-factories/Software Factory.pptx]]).
- Poteto's verification skill gives agents a CLI to run the app and a feature map of what the app does ([[raw/software-factories/Software Factory.pptx]]).
- [[Addy Osmani]] adds the ratchet: no new hits of a banned pattern, and the count of old hits only goes down. OpenAI writes linters whose error text names the fix. Microsoft saw agent success go from 38% to 69% after it improved the environment ([[raw/software-factories/Software Factory.pptx]]).
- Inner loop: agents build toward "a snapshot of our intent". Poteto calls verification the most important skill, since without it there is no loop to improve ([[Agent Verification]]) ([[raw/software-factories/Software Factory.pptx]]).
- Tests alone are not enough: METR found that about half of PRs that pass the tests would not be merged ([[raw/software-factories/Software Factory.pptx]]).
- [[pstack]]: no agent merges on its own verdict; a fresh verifier decides ([[raw/software-factories/Software Factory.pptx]]).
- [[Matt Pocock]] puts the door type and the blast radius in each PR, so a cheap-to-revert change gets less review ([[raw/software-factories/Software Factory.pptx]]).
- Outer loop: the intent snapshot goes stale when a new bug, alert or request arrives; intake loops watch Jira, GitLab, chat and monitoring and send new context to the inner loop ([[raw/software-factories/Software Factory.pptx]]).
- The [[Retrospective Loop]] reads past runs, finds where a person had to correct an agent, and moves each lesson to the codebase; Pocock's retro sends mechanical lessons to a lint rule, pre-commit hook or CI ([[raw/software-factories/Software Factory.pptx]]).
- Other outer loops: a review-quality loop that measures the reviewer, and post-merge sampling that checks a sample of merged work ([[raw/software-factories/Software Factory.pptx]]).
- Poteto's warning: if the inner loop produces slop, an outer loop only produces more slop; hence "build from the inside out" ([[raw/software-factories/Software Factory.pptx]]).
- Note 1, build trust before automating everything (POC plan): a loop first runs with a person who checks each result; when results stay good for a period, it gets more autonomy, one risk tier at a time ([[Progressive Autonomy]]) ([[raw/software-factories/Software Factory.pptx]]).
- Note 2, one owner per loop (POC plan): the factory engineer owns the loops (workflow, prompts, limits, gates, metrics); the product engineer owns the product (intent, plans, codebase with its lint rules and tests, final merge decision). A failing loop is fixed by the factory engineer; a codebase that lets an agent make a mistake gets a new check from the product engineer ([[raw/software-factories/Software Factory.pptx]]).

### Logging, scoring and benchmarking (slide 5)

- Each [[Run Record]] has four parts: Config (loop, factory version, agents, model and version, harness, skill versions), Input (team, project, repo commit, work item), Trace (each message, tool call, token and second, streamed from the sandbox during the run), Outcome (review comments, requested changes, merged or not, reverted or not, CI result) ([[raw/software-factories/Software Factory.pptx]]).
- Notes: the outcome arrives later and is "the most important part, because it tells us what good was" ([[raw/software-factories/Software Factory.pptx]]).
- Scorers: code (fixed checks, for example the tests of the merged MR), an LLM judge that uses a different model than the author, and a person who grades a sample, which also checks the judge. The same scorer scores real runs and benchmark runs ([[Agent Evaluation]]) ([[raw/software-factories/Software Factory.pptx]]).
- [[Factory Benchmarks]]: a task is a frozen past run (repo before the work, the input, the known result), replayed in a sandbox that cannot push; an experiment changes one thing and compares quality, tokens and time. In the deck's POC plan, the benchmark also decides which model each loop uses ([[raw/software-factories/Software Factory.pptx]]).
- The retrospective loop groups failures by loop and cause, ranks them by wasted time and tokens, proposes a fix as an MR, and prefers a check (lint rule, test) to more prompt text ([[raw/software-factories/Software Factory.pptx]]).
- Key metrics, from run records, Jira and GitLab, shown per team on a dashboard: Cycle time (median start to MR, MR to first human review, review to merge); Automation (share of work items done by an agent vs a person, human interventions per MR); Usage (tokens per MR, model latency, share of tokens for verification, scoring and benchmarks); Quality (share of merged MRs reverted, product not getting slower) ([[raw/software-factories/Software Factory.pptx]]). See [[2026-11-28 Factory Dashboard Design]] for the mockup of that dashboard.

### Build vs buy: Insight vs custom (slide 6)

- Framed as "technical observations", not a sales pitch; both options are experimental ([[raw/software-factories/Software Factory.pptx]]).
- Insight strengths: a working product today, strong business knowledge (for example the anatomy of a good PRD), role-based access ready. Custom costs: must be built first, must study Loomis' current practices and align them with SDD ([[Spec-Driven Development]]), must build role-based access ([[raw/software-factories/Software Factory.pptx]]).
- Insight is made for frontier models (few instructions, big context windows). Custom fits the hosted models: code does the deterministic steps and the LLM only reasons. Notes: poteto, pstack and Stripe agree that a deterministic step costs no tokens and gives the same result each time ([[raw/software-factories/Software Factory.pptx]]).
- Insight cuts token cost but assumes unlimited GPU capacity; custom fits the hardware limits, using queues to control GPU load and latency ([[raw/software-factories/Software Factory.pptx]]).
- Insight's roadmap sets the changes; with custom, the team researches and improves each loop with its own benchmarks ([[raw/software-factories/Software Factory.pptx]]).

## Entities

- Loomis: the organization the deck is for.
- [[Factory Project]]: the custom factory POC the deck proposes.
- Insight: third-party software-factory vendor compared on slide 6.
- [[poteto]] (Lauren Tan), [[Addy Osmani]], [[Matt Pocock]], [[Warp]] (Zach Lloyd), [[pstack]], [[Open WebUI]].

## Concepts

- [[Software Factory]], [[Agent Loop]], [[Deterministic Agent Guardrails]], [[Agent Verification]], [[Retrospective Loop]], [[Run Record]], [[Factory Benchmarks]], [[Agent Evaluation]], [[Progressive Autonomy]], [[Spec-Driven Development]].

## Open Questions

- Slide 2 says "nine months ago ... no standard"; the speaker notes say "six months ago we could not find a standard". The two time markers disagree.
- The date in the page name is the file's creation date from its metadata (2026-11-25); the deck states no date. The footer says "Copyright © Loomis 2025", which may be a template default.
> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- The notes give Lauren Tan's roles as Meta, Cursor and SpaceX; other sources in this line may describe poteto's employer differently.

- The METR, Microsoft and OpenAI figures are cited without links; the deck gives no primary sources for them.
