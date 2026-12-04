---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Addy Osmani]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[poteto]]", "[[Cursor]]", "[[Superpowers]]", "[[Agent Skills]]", "[[Spec-Driven Development]]", "[[Anti-Rationalization Tables]]", "[[Doubt-Driven Development]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Architecture Decision Records]]", "[[Agent Verification]]", "[[Progressive Autonomy]]", "[[Test-Driven Development]]", "[[Tracer Bullets]]", "[[Encode Lessons in Structure]]", "[[Spec Kit]]", "[[Agent Instruction Files]]", "[[Domain-Driven Design]]", "[[One-Way and Two-Way Doors]]", "[[Constraint-Driven Development]]", "[[Context Engineering]]", "[[Wayfinding]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, video, skill-libraries]
aliases: [Big Three Skill Packs Video]
---

A YouTube talk comparing three popular agent-skill packs: [[Addy Osmani Agent Skills]], [[Matt Pocock Skills]] and [[pstack]] (by [[poteto|Lauren Tan]] at [[Cursor]]). The presenter argues each pack answers a different question, that they overlap because engineers converge on the same practices, and that "ceremony should match the stakes": nobody needs every skill on every project ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

## Summary

- Source is an auto-generated transcript, so names are garbled: the presenter introduces themself as "Rob" of a channel transcribed as "Switch to Mention" (later "Rob Shox"); "P Stack"/"peace talk" is pstack; "Loren/Lauren Tan" is the pstack author; "Adi", "Audia Imani", "Addy Osmany" are Addy Osmani; "Pok Arc" is Pocock; "B Mad" is BMAD; "Spec It" is Spec-Kit; "potato mode" is poteto mode; "Hiram's law" is Hyrum's law ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]). Inference: these readings come from the links file and common spellings, not from the transcript.
- The three repos are `github.com/mattpocock/skills`, `github.com/cursor/plugins/tree/main/pstack` and `github.com/addyosmani/agent-skills` ([[raw/software-factories/pocock vs pstack vs osmani/links.txt]]).
- The talk is the third in a series; the presenter had earlier covered pstack and Matt Pocock's skills ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Publication date unknown; the page uses the ingest date.

## Key Points

### Addy Osmani's pack

- [[Addy Osmani]] is described as a long-time Google engineer (author of *Learning JavaScript Design Patterns*, lead of Chrome developer experience and web performance work, Lighthouse and Core Web Vitals) who "recently just moved to Anthropic" and open-sourced the skills; the repo is said to have about 100,000 stars ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- The pack is a six-stage lifecycle, **define, plan, build, verify, review, ship**, each stage with a slash command; the presenter calls it "the most traditional to the software development life cycle" and the best fit for existing teams and enterprises ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- `spec` writes a PRD (objectives, structure, code style, testing, boundaries) before any code; `plan` breaks it into small atomic tasks with acceptance criteria; `build` implements one thin vertical slice at a time: implement, test, verify, commit ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- `/build auto`: approve the plan once and every task then runs autonomously, still test-driven, committed on its own, and stopping if something fails; the presenter calls this "the right way to do autonomy" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Other commands named: `/constraints` (an interview about the quality bar, written to `constraints.md`), `/webperf` (performance audit), `/code-simplify` (for code that works but nobody wants to touch) ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- 25 skills in total plus four reviewer personas: staff engineer, test engineer, security auditor, web performance auditor ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Every skill has an [[Anti-Rationalization Tables|anti-rationalization table]]: the excuses an agent makes to skip a step ("this is too simple to test", "I tested it manually") with a rebuttal next to each ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- [[Doubt-Driven Development]]: for any non-trivial decision it spins up a fresh-context reviewer whose one job is to doubt the claim: "claim, extract, doubt, reconcile, stop"; adversarial review during the build, not only at the end ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Named engineering laws inside the skills: Hyrum's law in API design, the "Beyonce rule" (if you like it, put a test on it) in testing, Chesterton's fence in code simplification, plus trunk-based development, small atomic commits, and code as a liability ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- It is the only one of the three that covers the full lifecycle through CI/CD, observability, deprecation and shipping, and installs into "something like 70 different agents" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Addy's own adoption guide recommends a gradual, verification-first rollout on an existing codebase rather than installing all 25 skills at once ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

### The three packs compared

| Pack | Question it asks | Character | Reach for it when |
| --- | --- | --- | --- |
| [[Matt Pocock Skills]] | "Do we agree on what we're building?" | Effort up front: [[Grilling|grill me]], shared-language glossary, [[Architecture Decision Records|ADRs]], specs and tickets; own vocabulary (grilling, wayfinder, fog of war); small, composable, hackable | The problem is fuzzy, or you live with the codebase for years and care about design |
| [[pstack]] | "Can you prove it works?" | No planning skills ("the best spec is the code"); weight on investigation, verification and multimodal review; "potato mode" and arenas | A bug you can't reproduce, swarms and arenas, migrations, long-running or overnight agents, running Cursor with several models |
| [[Addy Osmani Agent Skills]] | "Did we follow the whole process?" | Traditional SDLC, no metaphor to learn; quality gates built in; most team-friendly and portable | A team shipping to production that wants a predictable process everyone recognizes |

([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]])

- Matt Pocock is described as openly "anti-framework": BMAD, Spec-Kit and [[Superpowers]] "take away your control" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Grill me is "still the single best skill I'd install first" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- The presenter's own skill set sits closest to Addy's process because they teach teams of developers to apply agents ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Lineage: Pocock credits *The Pragmatic Programmer* and *Domain-Driven Design*; Addy's pack is "basically Google's engineering book"; Lauren Tan brings years of React and Meta experience ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

### Ceremony should match the stakes

- "You really don't need all of these skills on every single project. That is a massive overkill." Models are strong enough that pruning `AGENTS.md` and existing skills is often better than adding more ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Skills are now "more about this is how I like to work" than teaching the agent anything new; long skill files and too many skills "bloat and confuse your context window", every installed skill is something the agent must consider, and skills can auto-trigger when unwanted: "More skills doesn't necessarily mean a smarter agent" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- The presenter keeps light, medium and heavy versions of their skill runtime ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]). Effort ladder:
  - Small tweak or visual/prototype work: just do it and check it yourself.
  - Small feature: a quick grill-me or discovery session, then [[Test-Driven Development|TDD]].
  - Big or fuzzy feature: a spec and a plan broken into phases, verifying between phases.
  - Production, security, or anything irreversible: full review, doubt-driven development and security hardening.
- "If you just see green light test, that doesn't mean your app works" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- The real lesson: learning these skills is learning good practice (TDD, small vertical slices, agreeing requirements first, writing down why a decision was made, proving it works against the real thing); "none of this is new" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Treat the packs "like an O'Reilly textbook", not a religion: read them, steal what works, build your own skills as a personal or team harness; "every time your agent screws something up ... update your skill based on new learnings. That's exactly how all of these three packs were built" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

### Sponsor segment

- A sponsored segment for Neon argues that parallel agent branches need branches of the database, storage, functions and auth too, so a preview branch does not write to production storage ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]). Inference: promotional, low weight.

## Entities

- [[Addy Osmani]], [[Addy Osmani Agent Skills]]
- [[Matt Pocock]], [[Matt Pocock Skills]]
- [[poteto]] (Lauren Tan), [[pstack]], [[Cursor]]
- [[Superpowers]] (passing, as one of the frameworks Pocock rejects)
- Passing mentions: BMAD, Spec-Kit, Neon (sponsor), Anthropic, the presenter "Rob".

## Concepts

[[Agent Skills]], [[Spec-Driven Development]], [[Anti-Rationalization Tables]], [[Doubt-Driven Development]], [[Grilling]], [[Ubiquitous Language]], [[Architecture Decision Records]], [[Agent Verification]], [[Progressive Autonomy]], [[Test-Driven Development]], [[Tracer Bullets]], [[Encode Lessons in Structure]].

## Notable Quotes

- "Ceremony should match the stakes of what you're working on." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]])
- "What you're really getting is a seasoned engineer's brain compressed into markdown." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]])
- "Software engineers converge on how to build software all together at the same time." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]])

## Open Questions

- The transcript says Matt Pocock's pack "still falls in with the traditional SDLC", while the repo README frames it against process-owning frameworks ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]], [[2026-11-27 Matt Pocock Skills Repository]]). Inference: both hold; the flow is SDLC-shaped but the skills are composable rather than one framework.
- Claims about Addy Osmani's pack (25 skills, four personas, ~100,000 stars, 70 agents, move to Anthropic) come from this secondary talk only; verify against the addyosmani/agent-skills repo.
