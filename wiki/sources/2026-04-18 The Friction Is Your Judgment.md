---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]"]
related: ["[[Armin Ronacher]]", "[[Pi Coding Agent]]", "[[Agent Readiness]]", "[[Deterministic Agent Guardrails]]", "[[Code Review Agents]]", "[[Human-in-the-Loop]]", "[[Cognitive Debt]]", "[[AI Slop]]", "[[Software Atelier]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, agent-readiness, human-judgment, ai-slop]
---

An 18-minute talk by [[Armin Ronacher]] (creator of Flask, founder of Earendil) and Cristina Poncela Cubeiro (software engineer at Earendil, formerly Bending Spoons, a self-described "native AI engineer") at AI Engineer Europe (April 2026; posted 18 April 2026). Against "ship without friction": agents are addictive and amplify output beyond review capacity, and they write code that runs but over-protects locally, so entropy compounds. Their answer is an agent-legible codebase with mechanical enforcement, plus deliberate friction where human judgment is required ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). Video: https://www.youtube.com/watch?v=_Zcw_sVF6hU

## Key Points

### Two problems

- Opening: the social preview of an incident post (a web app host that "accidentally enables CDN" causing data breaches, from a configuration change) carried the company tagline "Ship without friction" (00:15–00:55) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-00-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-01-06.jpg]]

- From 12 months of building with and on agents: moments of huge leverage and moments of real mess, and two recurring problem classes: the psychology problem (how do you work with your own brain so you do not abdicate to the machine?) and the engineering problem (how do you structure a codebase so agents can be productive on it?) (02:18–03:24) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-02-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-03-24.jpg]]

### The psychology problem

- The trap (slide): "Agents produce output fast, and output feels like progress. So you stop questioning, stop designing, stop saying 'wait.'" Your brain rewards velocity; you get speed early and quality drift later; the agent does not know when to stop, and neither do you once in the flow. The early free time turned into a baseline expectation and pressure to ship more (03:35–05:23) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-04-50.jpg]]

- The amplification problem (slide): engineers used to balance creating and reviewing code; now each has an agent amplifying output, but responsibility still rests on the human and has not been amplified. Marketing people and former-engineer CEOs ship code too, so the entities creating code outnumber those that can carry responsibility, and reviews are increasingly skipped or rubber-stamped. Goal: small PRs; a 5,000-line PR is when you should think hardest and when it is most overwhelming (05:30–07:13) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-06-10.jpg]]

### The engineering problem

- "Why agent code drifts" (slide): agents are optimized to produce code that runs (RL rewards "write some code, run the tests, make some progress"); they over-protect locally, catching exceptions broadly and falling back to defaults; that is the opposite of good design, where failures propagate up; "a service silently running with wrong config is worse than a service that refuses to start"; multiplied across a codebase, failure modes become invisible. A human feels bad writing such code, the agent "doesn't feel anything" (07:15–08:40) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-07-40.jpg]]

- "Messier codebase → worse agent recall → more duplication → more mess. Entropy is self-reinforcing": past some size and complexity the agent stops reading all the files it should and recreates code that exists elsewhere (08:40–09:10) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-09-10.jpg]]

- Libraries vs products: agents excel at libraries (a clearly defined problem, a compact API surface, tight constraints, a legible stable core to plug into) and struggle with products (interacting concerns such as feature flags, permissions and billing; no single file owns a feature; the context window cannot hold the full picture), where they are "locally reasonable, globally incoherent" (09:10–10:42) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-09-46.jpg]]

### An agent-legible codebase

- "Your codebase has now become infrastructure": modularize with clear boundaries, and modularize the code flow itself (clear steps such as receive the user message, run the agent loop, handle output; between steps is where agents add the most "fuzz": type conversions, extra state); follow known patterns ("there's no point in fighting the RL"); a simple core with complexity pushed to layers above; no hidden magic, such as React server actions or an ORM instead of raw SQL, because "if the agent can't see it, it can't respect it" (10:42–12:32) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). See [[Agent Readiness]].

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-10-52.jpg]]

- Mechanical enforcement, mostly lint rules (slide): no bare catch-alls (forces the agent to think about error handling); no raw SQL outside the query abstraction; no raw input boxes in the UI (forces the component library); no dynamic imports; unique function names enforced, so a grep returns one hit, for legibility and token efficiency ("nudges toward discovery over duplication"); TypeScript's `erasableSyntaxOnly` mode, so code is JavaScript plus type annotations and the agent need not map transpiled output back to source (12:35–14:26) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). See [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-13-32.jpg]]

### Reintroducing friction

- A review extension for [[Pi Coding Agent|Pi]] splits findings: immediately actionable, back to the agent (style violations, mechanical bugs, clear engineering rule breaks); call-outs to the human (database migrations added, new dependencies introduced, auth and permission changes, backwards-incompatible API changes, irreversible destructive operations). A database migration should never go in without a human judgment on locks and production data size; permission changes are often under-documented. "If we miss it, we regret it" (14:27–15:46) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-15-06.jpg]]

- Example review output: two findings (P1, P2) the agent would fix on "fix the issues", and "Human Reviewer Callouts (Non-Blocking)" flagging a new dependency and a lockfile change, the prompt for him to ask whether he wants that dependency and trusts its maintainers (15:26–15:46) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-15-46.jpg]]

- Where speed helps (slide): exploring product directions, shipping prototypes and onboarding experiments, debugging concrete failures, fixing CI and regressions, creating reproduction cases (a customer bug reproduced perfectly as a starting point), reducing time to first draft. Lower leverage: reliability, consistency and shared understanding; long-lived systems with many interacting states; code you have not specified clearly yourself; anything where cleanup cost arrives later (16:02–16:22) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-16-22.jpg]]

- "You still have to go slow": refactoring later works only if planned for; once understanding drops, cleanup gets harder; with agents you can accumulate in days the debt that used to take months, which makes the codebase's real state hard to judge. Poncela Cubeiro found code of hers that failed in production, committed with the agent without her really seeing it (16:28–17:24) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]). See [[Cognitive Debt]].

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-16-28.jpg]]

- Why friction matters: SLOs are friction designed to make you ask whether you need this reliability and are staffed for it; "without friction there's no steering". Slide: friction makes you feel the pressure the agent cannot feel for you; some friction should be removed and some increased, around taste and decision-making, so the developer is pulled back into the loop. "The friction isn't the enemy. The friction is your judgment" (17:25–18:12) ([[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]).

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-17-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel/00-18-12.jpg]]

## Entities

- [[Armin Ronacher]], [[Pi Coding Agent]], Mario Zechner (Pi's creator, referred to as an earlier speaker on fast-accumulating debt; no page). Cristina Poncela Cubeiro, Earendil, Bending Spoons, Flask: no pages.

## Concepts

- [[Agent Readiness]], [[Deterministic Agent Guardrails]], [[Code Review Agents]], [[Human-in-the-Loop]], [[Cognitive Debt]], [[AI Slop]], [[Software Atelier]].

## Notable Quotes

- "If the agent can't see it, it can't respect it" (slide, 10:52).
- "Without friction there's no steering" (17:56).
- "Locally reasonable, globally incoherent" (slide, 09:46).

## Transcript Corrections

- 01:06 "Century" → Sentry (slide "10 years at Sentry")
- 01:06 "Cloud Code" → Claude Code (VOCABULARY.md)
- 01:36, 02:06 "Arendelle" → Earendil (slide; VOCABULARY.md)
- 01:36 "Christina" → Cristina (slide)
- 02:18 "great disengagement" → "real mess" (slide "moments of real mess"; context)
- 12:35 "no bare catch rules" → no bare catch-alls (slide)
- 13:32 "erasable syntax-only TypeScript mode" → `erasableSyntaxOnly` TypeScript mode (slide)
- 14:27, 15:07 "PyExtension", "in Py" → Pi extension, in Pi (VOCABULARY.md; terminal title "π")
- 14:27 "clearly violated H 1 D" [?] → probably a rule in their engineering guidelines; unclear
- 16:29 "Mario" → Mario Zechner (VOCABULARY.md; Inference)

## Open Questions

- 14:27 "H 1 D" [?]: the slide says "clear engineering rule breaks"; the exact term is not recoverable.
- Ronacher's own trajectory: here (April 2026) he argues for slowing down and reinserting human judgment at specific changes; by November 2026 he says he no longer reads the code in many cases and asks the agent for summaries before verification ([[2026-11-22 Build the Workshop Before the Software Factory]]). Both fit "put friction where judgment matters", but where he draws that line has moved.
