---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Matt Pocock]]", "[[poteto]]", "[[Addy Osmani]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Addy Osmani Agent Skills]]", "[[Cursor]]", "[[Claude Code]]", "[[Agent Skills]]", "[[Spec-Driven Development]]", "[[Anti-Rationalization Tables]]", "[[Doubt-Driven Development]]", "[[Agent Verification]]", "[[Context Engineering]]", "[[Progressive Autonomy]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]", "[[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]]"]
tags: [software-factories, agent-skills, skill-packs, comparison, sdlc]
---
YouTube video by a presenter named Rob that compares three popular agent skill packs: [[Matt Pocock Skills]], [[pstack]] by Lauren Tan ([[poteto]]), and [[Addy Osmani Agent Skills]] ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]). The video says each pack answers a different question (do we agree, can you prove it, did we follow the process) and that ceremony should match the stakes of the task ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

## Summary

The video is the third in a series; earlier episodes covered pstack and Matt Pocock's skills, and this one adds Addy Osmani's pack, "the third of the big three" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]). The presenter mixes all three and warns against installing every skill on every project ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]). Repository links: github.com/mattpocock/skills, github.com/cursor/plugins/tree/main/pstack, github.com/addyosmani/agent-skills ([[raw/software-factories/pocock vs pstack vs osmani/links.txt]]).

## Comparison

All cells come from the video transcript ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

| | [[Matt Pocock Skills]] | [[pstack]] | [[Addy Osmani Agent Skills]] |
|---|---|---|---|
| Author | [[Matt Pocock]] | Lauren Tan ([[poteto]]), "at Cursor" | [[Addy Osmani]], ex-Google, now at Anthropic |
| Core question | "Do we agree on what we're building?" | "Can you prove it works?" | "Did we follow the whole process?" |
| Shape | Small, composable skills you hack yourself; anti-framework | Investigation, verification, multimodal review after the fact | Six-stage SDLC: define, plan, build, verify, review, ship, each with a slash command |
| Vocabulary | Grilling, wayfinder, fog of war | Potato mode, arenas, swarms | None to learn: standard SDLC |
| Planning | Effort up front: grill me, shared-language glossary, ADRs, specs, tickets | Deliberately no planning skills: "the best spec is the code" | `/spec` writes a PRD, `/plan` makes atomic tasks with acceptance criteria |
| Signature skill | `grill me`: the agent interrogates you before writing | Five-axis arena review, swarms and arenas | Anti-rationalization tables, `/build auto`, doubt-driven development |
| Coverage | Front of the SDLC | Debugging, verification, long-running agents | Full lifecycle incl. CI/CD, observability, deprecation, shipping |
| Roots | The Pragmatic Programmer, domain-driven design | Years of React and Meta experience | Google's engineering book |
| Reach for it when | Problem is fuzzy; long-lived codebase where design matters | Gnarly bugs you cannot reproduce, migrations, overnight runs, Cursor with several models | Team shipping to production; enterprise; want quality gates without designing them |
| Portability | Not stated | Works best as a Cursor plugin | Most portable: installs into about 70 agents |

## Key Points

### Addy Osmani's pack (as the video describes it)

- [[Addy Osmani]] is described as one of Google's most respected engineers for over a decade, author of *Learning JavaScript Design Patterns*, lead of Chrome developer experience and web performance work (Lighthouse, Core Web Vitals), who "recently just moved to Anthropic" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- He open-sourced his agent skills; the video cites about 100,000 GitHub stars ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Six stages, each with a slash command: define, plan, build, verify, review, ship. The presenter compares it to spec-driven development with BMAD or Superpowers ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- It is the most traditional of the three, with no metaphor to learn, so it fits existing teams and enterprises ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- `/spec` writes a PRD covering objectives, structure, code style, testing and boundaries; `/plan` makes small atomic tasks with acceptance criteria; `/build` implements one thin vertical slice at a time (implement, test, verify, commit) ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- `/build auto`: approve the plan once, then all tasks run autonomously; each task is still test-driven, committed on its own, and stops on failure. The presenter calls it "the right way to do autonomy" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- `/constraints` interviews you about your quality bar and writes a constraints.md; `/webperf` runs a performance audit; `/code-simplify` simplifies working code nobody wants to touch ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]].
- The video counts 25 skills and four reviewer personas: staff engineer, test engineer, security auditor, web performance auditor ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Current count: the repo snapshot at commit e997ac5 (2026-11-23) has 26 `SKILL.md` files and 5 personas (test-engineer, code-reviewer, security-auditor, accessibility-auditor, web-performance-auditor); the video's count is older ([[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]]).
- "The slash commands aren't the interesting part. The skill files are." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Every skill has an [[Anti-Rationalization Tables|anti-rationalization]] table: excuses an agent makes to skip a step ("this is too simple to test", "I tested it manually") next to the rebuttal ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- [[Doubt-Driven Development|Doubt-driven development]]: for non-trivial decisions a fresh-context reviewer's only job is to doubt the claim (claim, extract, doubt, reconcile, stop): adversarial review during the build, not only at the end ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Named laws appear in skills: Hyrum's Law (API design), the Beyonce Rule (testing), Chesterton's Fence (code simplification), plus trunk-based development, small atomic commits and code as a liability ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- "Just reading through the skills is a better software engineering course than most." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Osmani's own adoption guide recommends a gradual, verification-first rollout on an existing codebase, not all 25 skills at once ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

### Matt Pocock's skills (as the video describes them)

- Core question: do you and the agent agree on what you are building; the skills set up the domain ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Most popular skill: `grill me`, where the agent interrogates you before it writes anything. The presenter calls it "the single best skill I'd install first" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Other ideas: a shared-language glossary, ADRs (decision records), specs and tickets ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Still fits the traditional SDLC, but most effort goes up front before coding ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Pocock is openly anti-framework: he thinks BDD, Spec Kit ("Spec It" in the transcript) and Superpowers take away your control, so his skills are small, composable and hackable ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- He credits *The Pragmatic Programmer* and domain-driven design ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

### pstack (as the video describes it)

- Author named as "Loren Tan" / "Lauren Tan" at Cursor; the presenter reads her talk as "can you prove it works" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Deliberately no planning skills: "the best spec is the code". The weight is on investigation, verification and multimodal review after the fact ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- The repo adds nuance: pstack has no up-front planning skill and relies on Cursor's plan mode, but `/poteto-mode` writes a plan on request once prototypes settle the design ([[2026-11-26 pstack Repo#Philosophy]]).
- "The build passed doesn't count as evidence." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Vocabulary: potato mode, arenas, swarms; a "five-axis arena review" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Use it for hard cases: bugs you cannot reproduce, swarms and arenas on a problem, migrations, long-running or overnight agents you need to trust in the morning, and Cursor with several models ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

### Convergence and the presenter's advice

- The packs overlap heavily, not from copying but because "software engineers converge on how to build software" ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- None of the ideas is new; the skills put established practice "in a format that an agent can follow". Treat packs "like an O'Reilly textbook", not a religion: read, steal what works, build your own ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- You do not need all skills on every project. Models are strong; prune AGENTS.md and existing skills. Skills are now more "this is how I like to work" than teaching the agent something new ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Long skill files and too many skills bloat and confuse the context window; each installed skill is something the agent must consider and may auto-trigger by accident. "More skills doesn't necessarily mean a smarter agent." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Ceremony should match stakes ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]):
  - Small tweak or visual prototype: just do it and check it yourself.
  - Small feature: a quick grill-me or discovery session, then TDD.
  - Big or fuzzy feature: spec and phased plan, verify each phase.
  - Production, security or anything irreversible: full review, doubt-driven development, security hardening.
- The presenter keeps light, medium and heavy versions of his own skill runtime and leans toward the process style because he teaches teams ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- When the agent makes a mistake, update your skill with the lesson: "That's exactly how all of these three packs were built." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- Green tests do not mean the app works; prove it against the real thing ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- The video carries a sponsor segment for Neon (branching of database, storage, functions and auth so each agent gets its own copy) ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

## Entities

- [[Addy Osmani]], [[Matt Pocock]], [[poteto]]: authors of the three packs.
- [[Addy Osmani Agent Skills]], [[Matt Pocock Skills]], [[pstack]]: the packs compared.
- Anthropic: Osmani's new employer per the video.
- [[Cursor]]: pstack's home and Lauren Tan's employer per the video.
- [[Claude Code]]: named as Anthropic's product.

## Concepts

- [[Agent Skills]]
- [[Spec-Driven Development]]
- [[Anti-Rationalization Tables|Anti-Rationalization]]
- [[Doubt-Driven Development]]
- [[Agent Verification]]
- [[Context Engineering]]

## Notable Quotes

- "A seasoned engineer's brain compressed into markdown." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- "Ceremony should match the stakes of what you're working on." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- "More skills doesn't necessarily mean a smarter agent." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).
- "Don't treat any of these packs as a religion." ([[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]).

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- The video places Lauren Tan at Cursor; [[2026-11-28 Poteto Slop Into Gold Talk]] says Cursor is her previous company and she now works on Grok Bot.

- The star count (~100,000), the move to Anthropic and "installs into about 70 agents" appear only in the video; not verified against the repository.
- The presenter's channel name is transcribed "Switch to Mention" and the sponsor read mentions "Rob Shox"; exact names unverified. No publication date given; page uses the ingest date.
