---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-04-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-07-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-09-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-16-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-16-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-18-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-22-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-23-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-30-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-39-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-45-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-48-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-50-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-50-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-50-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-53-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-58-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/01-00-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/01-01-14.jpg]]"]
related: ["[[Kent C. Dodds]]", "[[Software Factory]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Architecture Decision Records]]", "[[Agent Instruction Files]]", "[[Progressive Disclosure]]", "[[Feature Map]]", "[[One-Way and Two-Way Doors]]", "[[Agent Skills]]", "[[Deterministic Agent Guardrails]]", "[[Retrospective Loop]]", "[[Gardening Loops]]", "[[Test-Driven Development]]", "[[AI Slop]]", "[[Agent Verification]]", "[[Factory Metrics]]", "[[Grok Bot]]", "[[Fable]]", "[[Thariq Shihipar]]", "[[Issue Triage]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]", "[[2026-12-04 Should This Merge]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-autonomy, pull-requests, workflow]
---

An hour-long workshop-style talk by [[Kent C. Dodds]] at the AI Engineer Code Summit 2026 (Workshop Room 4, 10 November 2026; posted 2 December 2026). Dodds runs Kody, a solo product of about 1.5 million lines started in March 2026, with agents that open and merge most PRs without him reading them: 1,306 merged PRs in 30 days, 91% from cloud agents, 40 minutes median from open to merge (self-reported). His loop has three pillars for earning the trust to let agents ship (good PRs, review and verification, limited blast radius) and runs signal → build → verify → deploy. The tools: a primitives map, ADRs, a 21-line AGENTS.md, a PR template, a deterministic `ship-pr` script run "one tick at a time", risk-based merging, friction logs, feature flags and tested backups ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). Video: https://www.youtube.com/watch?v=Zo4hSRXD1Ww

## Key Points

### The factory and the job change

- Slide "The software factory at speed" (04:34): last 30 days, 1,306 merged PRs, 91% from cloud agents, 40 min median open → merge, solo open-source project `kody-hq/kody`; "Three pillars make this safe, not just fast." He has shipped about 3 million lines and removed about as many; tokens worth an estimated $20–25,000, donated by Cursor, Devin and GitHub in exchange for feedback (04:34–12:40) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- "The numbers themselves don't actually matter anything at all. What actually matters is that what you're building is fit for purpose" (05:30) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Factory Metrics]].
- Name: he dislikes "software factory" and polls the room ([[Michelin Kitchen]] is offered) but keeps it because people understand it. His definition: a system that lets you build software with "your uniquely human abilities" as the input; agents have no ownership or long-term product vision, while implementation "is such a commodity now" (05:56, 25:14) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Software Factory]].
- His day: a voice conversation with [[Grok Bot]] on a walk about priorities and decisions; org support was decided over a weekend, then "I said go and it built it and it nailed it" (06:35–07:38) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-04-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-07-08.jpg]]

### Earn the trust to let agents ship

- Have agents do what you do now with safeguards; when you find yourself always saying yes, "let's go to the next level of abstraction". Three pillars (slide, 09:14): (1) good PRs, "make every change checkable"; (2) review and verification; (3) limit the blast radius. "Then the job changes: product + outcomes." These are the same questions a team lead always had (08:03–10:19) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Progressive Autonomy]].
- Audit tool: `npx kcd-skills@latest autopilot`, given to an agent, rates a codebase on an "autopilot ladder" (agent map and verification, decision directories, primitive catalog, self-verification, PR template) (14:15) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-09-14.jpg]]

### Pillar 1: good PRs

- **Primitives** (slide, 16:02): "what exists, where it lives": `primitives.yaml`, grouped into entry points (app UI, desktop app, MCP server, status page, workers), identity and auth, assistant, runtime and storage, each entry linking its code, docs and ADRs. YAML rather than markdown so deterministic checks can run on it ("building blocks, not features. Kept short"). "Of anything else that I show you, this primitives document is probably the most critical" (16:02–21:48) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Feature Map]].
- On "the codebase is the documentation" (attributed to Theo): agreed in general, but at 1.5 million lines finding things costs time and tokens; staleness is handled by the friction log (19:08–20:35) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- **ADRs** (21:55): context, decision, consequences, status (accepted or superseded), date; about 100 so far. He no longer writes or reads them: they come out of his conversation with the agent. Superseded ADRs distract, so he plans a gardening job to summarize them (22:56–30:00) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Architecture Decision Records]].
- **AGENTS.md**: a static test fails the build if it exceeds 21 lines; it holds what the project is, how to verify locally (`npm run validate`) and a docs map. Implementer agents are usually spawned by the agent he planned with, which passes them the relevant primitives (30:09–31:17) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Agent Instruction Files]].
- **PR template** as rubric (38:21–49:32): intent; door (two-way "cheap to reverse - ship and change if wrong" vs one-way "expensive to undo (stored shapes, public contracts, deleted user data) - spend the review here"); cleanup (none, needed, done; "needed" opens a GitHub issue stating when the code can go, and a weekly agent checks production data and deletes it); why, summary, may-break-packages, screenshots, referenced issues, testing and manual verification; system changes with primitives touched and a diagram from a visual-recap skill, which makes agents notice "they are being graded on how well they're using the existing primitives" and simplify before opening the PR ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[One-Way and Two-Way Doors]] and [[Progressive Disclosure]].
- Agents "hate deleting code"; the template's cleanup field is a progressively disclosed instruction they meet when they need it: "you want them to discover the thing that they need when they need it" (42:27–43:52) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- Test cleanup: agents write assertions like "the footer does not contain 'your home'", which verify the change but live forever ("it also doesn't have a pink elephant"). He doesn't forbid it, because it is verification and he avoids negative instructions; a nightly agent removes such tests (45:18–47:05) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Test-Driven Development]].

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-16-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-30-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-39-14.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-48-06.jpg]]

### Pillar 2: a deterministic ship-pr loop

- "Agents need a way to see the app": one CLI to run and check locally, one skill that teaches it, no throwaway scripts (slide, 50:08) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- `ship-pr` "one tick at a time" (50:30): ready → CI → AI review → merge or park → deploy and health → friction. The agent runs one command per tick and gets back the next step for the PR's current state, rather than following a long skill: "skills are interesting, but they are wasteful … as much as possible … get it into a script somewhere, so that it is reliable". A small classifier model inside decides whether a comment is a review or a thank-you (50:20–53:06) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Agent Skills]] and [[Deterministic Agent Guardrails]].
- Risk-based merge (53:06): the agent picks low, medium or high risk; low and medium merge once CI is green; high (auth, secrets, billing, data migrations, destructive changes, and he adds one-way doors) waits for him, though he usually says merge. After merge the agent follows the deploy and checks the `/health` endpoint ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-50-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-53-06.jpg]]

### Friction logs

- "Make your agents complain": after shipping, the agent reports what made the work hard (flaky tests unrelated to the change, slow tests, data seeding, too much context loaded) as friction issues. Overnight an agent groups them and dispatches fixes, so "this is where most of my PRs come from" (54:29–57:30) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Retrospective Loop]].
- Example (01:00:18): an agent working elsewhere noticed "Expires [object Object]" in an invite table and filed a friction issue with what happened, what it wanted, how to reproduce, the cost, and a preliminary investigation, without fixing it; another agent fixed it ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- The report step posts a summary to his Discord, which is how he reads most PRs (39:44, 57:30) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/01-00-50.jpg]]

### Pillar 3: make mistakes cheap

- Slide (58:14): every flag gets an owner, a metric and a removal condition; backups get restore-tested in isolation; "PocketOS: an agent deleted production in 9 seconds"; "If you haven't actually tested it then it's just theater." Feature flags turn one-way doors into two-way doors (57:50) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- PocketOS (as told): in April an agent in Cursor with Opus 4.8, told to do something in staging, hit a failing token, found another token in a file, and dropped the production volume, which also held the backups; the backup restore had never been tested and would not have worked. "It's not a prompt injection thing … the agent was just trying to be helpful" (58:14–59:39) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-58-14.jpg]]

### The signal loop

- Errors (Sentry), user feedback and package errors pass a gate (signature, rate check), then an agent triages: a bug becomes a PR; a product call becomes "options for me" in the morning (slide, 01:01:14) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[Issue Triage]].

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/01-01-14.jpg]]

### Q&A: slop, review and the future

- Slop is "when the outcome is not what was originally desired", usually from poorly communicated intent and no way for the agent to verify; "just because the agent touched it doesn't make it slop. Just because I didn't look at it doesn't make it slop" (26:45–27:41) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]). See [[AI Slop]].
- He cites [[Thariq Shihipar]] saying on X that eventually "we won't even need AI review of implementations because it will always get it right the first time", and agrees; what remains is communicating intent (31:49–32:16) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- On what stays human: models are trained on how we use them ("They're eating us"); his advice is to understand a domain's problems deeply so you are "right next to the door" when a new capability opens it (32:54–37:16) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).
- He does not use local inference: tokens were donated, and a $100,000 rig buys many Claude subscriptions (13:04) ([[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]).

## Entities

- [[Kent C. Dodds]]: speaker; Kody is his product (kody.codes).
- [[Grok Bot]]: the agent he talks to for planning.
- [[Fable]]: "We got Fable 5.2 yesterday" (27:14).
- [[Thariq Shihipar]]: quoted on review becoming unnecessary.
- Plain mentions: Cursor, Devin, GitHub, Sentry, Cloudflare Workers, Discord, OpenClaw, Muse, Dots, Theo, PocketOS, Epic Stack, Chopin [?] (a Microsoft product formalizing decisions), Stuart Kauffman.

## Concepts

- [[Progressive Autonomy]] (earned trust), [[Feature Map]] (primitives map), [[Architecture Decision Records]], [[Agent Instruction Files]] (21-line AGENTS.md), [[Progressive Disclosure]] (PR template), [[One-Way and Two-Way Doors]] (merge policy), [[Agent Skills]] and [[Deterministic Agent Guardrails]] (ship-pr script), [[Retrospective Loop]] (friction logs), [[Gardening Loops]] (cleanup agents), [[Test-Driven Development]], [[AI Slop]], [[Agent Verification]], [[Issue Triage]], [[Factory Metrics]], [[Software Factory]], [[Michelin Kitchen]].

## Notable Quotes

- "The numbers themselves don't actually matter anything at all. What actually matters is that what you're building is fit for purpose" (05:30).
- "Just because the agent touched it doesn't make it slop. Just because I didn't look at it doesn't make it slop" (27:14).
- "Skills are interesting, but they are wasteful" (50:46).
- "Make your agents complain" (57:20).
- "If you haven't actually tested it then it's just theater" (slide, 58:14).

## Transcript Corrections

- 01:25 "gentic loop" → "agentic loop" (title)
- 07:08 and throughout "Grokbot", "Grok bot", "Mike Grockbot" → "Grok Bot" (wiki page; "my Grok Bot")
- 38:21 and throughout "Cody", "Codi" → "Kody" (slide, kody.codes)
- 13:04 "agentic SCLC" → "agentic SDLC" (slide question "agentic SDLC")
- 15:10 "npx kcd-skills at latest autopilot" → "`npx kcd-skills@latest autopilot`" (slide)
- 30:30 "agents MD" → "AGENTS.md" (slide)
- 31:49 "Tariq … formerly Cloud Code" → "Thariq … Claude Code" (wiki page, VOCABULARY.md)
- 36:24 "Steven Kaufman" → "Stuart Kauffman" (Inference: the "adjacent possible" is Stuart Kauffman's idea)
- 39:14 "Claude Duet" [?]: unclear product name, left as heard
- 36:24, 52:48 "type one model(s)" [?]: a cheap, fast "decision model"; unclear name
- 31:49 "Chopin" [?]: unclear Microsoft or GitHub product that formalizes decisions
- 59:55 "F Log … Frog" [?]: the open-source project he credits for friction logs is unclear

## Open Questions

- All numbers are self-reported for one solo product; 91% of PRs from cloud agents and 40 min to merge say nothing of defect rates, which he does not report.
- ADRs without a reader: Dodds no longer writes or reads his ADRs; the wiki's sources treat ADRs as records of decisions humans made so later agents do not reopen them ([[Architecture Decision Records]]). Whether agent-generated, unread ADRs keep that function is untested.
- Review going away: Dodds agrees with Thariq Shihipar that review may become unnecessary; others in the wiki keep humans on protected calls ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]) or on every PR ([[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]).
- Unclear names: "type one" models, "Chopin", "Claude Duet", and the friction-log project ("F Log" or "Frog").
