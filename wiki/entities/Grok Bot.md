---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-13-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-15-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-16-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]"]
related: ["[[poteto]]", "[[Cursor]]", "[[Dune Framework]]", "[[pstack]]", "[[Inner Loop and Outer Loop]]", "[[Dark Factory]]", "[[Deterministic Agent Guardrails]]", "[[Factory Metrics]]", "[[Gardening Loops]]", "[[2026-11-14 All Code Is Slop Except Mine]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[TLA+]]", "[[Organic Architecture]]", "[[Formal Verification]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Progressive Autonomy]]", "[[Software Factory]]", "[[Encode Lessons in Structure]]", "[[Helios vs Warp Factories]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Matt Palmer]]", "[[Bombadil]]", "[[Don't Automate a Bad Loop]]", "[[Feedback Loops]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[SpaceX AI]]", "[[Orchestration Engineering]]", "[[Data Flywheel]]", "[[Prompt Caching]]", "[[Tool Engineering]]", "[[Harness Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Token Efficiency]]", "[[2026-09-11 Building Ambitious Software]]", "[[Property-Based Testing]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[Kent C. Dodds]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, outer-loop]
aliases: [Grokbot]
---

Grok Bot is a desktop agent product (an Electron client built on the [[Dune Framework]]) that [[poteto]] works on. It is a personal agent with connectors and routines that can start [[Cursor]] cloud agents and Projects, and poteto presents it as a way to build the outer loop. Its team claims 11,000 PRs in a month at about a 0.5% revert rate ([[2026-11-14 All Code Is Slop Except Mine]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Details

### Product

- poteto works on Grok Bot; the title slide reads "Grok Bot @ SpaceXSI" (00:24) ([[2026-11-14 All Code Is Slop Except Mine]]). Grok Bot launched on 11 Aug 2026 (slide 14:10) ([[2026-11-14 All Code Is Slop Except Mine]]). The Michelin report says poteto works on the agents window and Grokbot at Cursor ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- A personal agent with connectors to email, calendar, Slack, Linear, X and Plaid; routines subscribe to channels and send findings to a Cursor Project, for example "watch for bug reports about the [Grok Bot] desktop app and send them to my Cursor project" ([[2026-10-13 Michelin Kitchen Not Software Factory]]). The workbook lists connectors to Slack, Sentry, Datadog and PlanetScale that trigger routines which launch cloud agents ([[2026-10-13 Modern AI Engineering Workbook]]).
- It offers connectors, routines that start Cursor cloud agents, and projects that orchestrate hundreds or thousands of agents ([[2026-11-14 All Code Is Slop Except Mine]]). See [[Inner Loop and Outer Loop]].
- pstack's `/make-bot-ui` builds a local web page whose buttons wake a Grok Bot through a webhook routine (created with `update_state`, URL form `https://api2.cursor.sh/automations/webhook/<id>`). The sender key stays on a local server and never reaches the browser or chat; the page can be exposed on Tailscale ([[2026-11-26 pstack Repository Snapshot]]).
- Routines and triggers: run on every email, every Slack post, or on a cron schedule, and spawn cloud agents; Grok Bot can also monitor a metric and start agents when an alert fires ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Runs in the cloud with its own computer and browser, so it is always online and reachable from a phone, and keeps working overnight ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- The video description links Grok Bot at x.ai/bot ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- poteto's post "Automate Anything with Grok Bot" covers observability and triggers ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- [[Kent C. Dodds]] (Nov 2026) plans his product by voice with Grok Bot on walks ("what's the next highest priority thing?"); it knows his process, such as wanting an ADR for a decision ([[2026-12-02 Closing the Agentic Loop]]).

### Harness (Jediah Katz, October 2026)

- "Our autonomous colleague who gets work done for you", for all kinds of knowledge work, not just coding. The harness runs long-lived coordinator bots that orchestrate a fleet of worker agents, like a lawyer who owns strategy and farms tasks out to paralegals ([[2026-10-19 Is the Agent Harness Dead]]). See [[Orchestration Engineering]].
- Unlike Cursor, which removed prompting and guardrails as models improved, the Grok Bot team is "putting back a lot of these things" for tasks models "have not nailed yet": website flows (slide decks, booking travel), communication, acting versus asking (for example emailing colleagues), and memories ([[2026-10-19 Is the Agent Harness Dead]]). See [[Data Flywheel]].
- Efficiency work (September 2026): routing, caching, dynamic context and token efficiency gave on average 10% (up to 35%) more effective usage; Grok Bot became "3x faster", with time to reply down 65% at P50 and 72% at P90 ([[2026-10-19 Is the Agent Harness Dead]]). See [[Prompt Caching]].
- Subscriptions primitive: one framework and one tool (`subscribe(trigger)`, `wake(event)`) for waking on email, Slack mentions, PR reviews, PagerDuty alerts or a schedule, handling permissions, routing, dedupe and noise filtering ([[2026-10-19 Is the Agent Harness Dead]]). See [[Tool Engineering]].
- Shims: deterministic patches (for example a nudge, "Hey, user's waiting on you", when it is slow to reply) are tracked centrally and logged on every firing; a bot opens a PR to remove a shim once it stops firing ([[2026-10-19 Is the Agent Harness Dead]]). See [[Deterministic Agent Guardrails]].
- Exposes less and less of its inner workings to users, because of Hyrum's law ([[2026-10-19 Is the Agent Harness Dead]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-15-48.jpg]]

### Codebase rules

- Built on Dune and still an Electron app ([[2026-11-14 All Code Is Slop Except Mine]]).
- React `useEffect` is banned in product code; Electron renderer and main live in separate top-level directories with cross-imports banned by a dependency-graph analyzer and lint rules; "99% of comments" are banned because they go stale, humans do not read them, they give agents an escape hatch, and they cannot be enforced; lint errors tell the agent to fix the root cause ([[2026-11-14 All Code Is Slop Except Mine]]). See [[Deterministic Agent Guardrails]].
- Its first versions were about eight god files of 10,000+ lines each, which poteto split into feature directories ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Before a client release, the team's bot spawns a project (an orchestrator of agents) that boots the production build on its own virtual machine and fuzzes it; the build rolls out only after it passes. The team also uses [[Bombadil]] for UI property-based tests ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

### Results claimed for the team

- Slides (October 2026): the team merged 10,926 PRs in October (Jun 809, Jul 1,784, Aug 4,203, Sep 5,648); 15 desktop releases in October (median 28 hours between releases; 19 in September); 227 people with at least one PR in October (1 with 1,000+, 22 with 100 to 999, 77 with 10 to 99, 78 with 2 to 9, 49 with one); revert rate 0.98% of commits in June, 0.47% in October. Startup, typing and chat switching are faster than in May, but idle memory (+12%), idle CPU (+100%), window resize (+130%) and JS+CSS at startup (+285%) grew (13:32–14:36) ([[2026-11-14 All Code Is Slop Except Mine]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-10.jpg]]
 See [[Factory Metrics]].
- On each release, Grok Bot starts a Cursor project that fuzzes the whole build by using the app like a real user, opens a fix PR per bug and auto-merges it, because "most product code that we land no longer really requires deep human review" ([[2026-11-14 All Code Is Slop Except Mine]]). Inference: this is close to the [[Dark Factory]] idea.

## Relationships

- Product of [[poteto]]'s team; built on [[Dune Framework]]; drives [[Cursor]] cloud agents and Projects; woken by [[pstack]]'s `/make-bot-ui`.
- Built at [[SpaceX AI]], which acquired [[Cursor]]; [[Jediah Katz]] works on its harness ([[2026-10-19 Is the Agent Harness Dead]]).

## Open Questions

- Name: the auto-transcripts spell it many ways ("Grokbot", "Graph Bot", "Growth Bot", "Gulp bot", "Grabot"; the Michelin captions also "Grockbot", "Grabbot", "Grogbot", "graphbot"); the slide and pstack say "Grok Bot" ([[2026-11-14 All Code Is Slop Except Mine]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Relation to Cursor and employer: the talk's slide says "SpaceXSI" (see [[SpaceX AI]]); the Michelin report calls Cursor's parent "SpaceX AI"; the pstack README says "at Cursor"; webhooks go to `api2.cursor.sh` ([[2026-11-14 All Code Is Slop Except Mine]], [[2026-10-13 Michelin Kitchen Not Software Factory]], [[2026-11-26 pstack Repository Snapshot]]). No source states the relation directly.
- The two connector lists differ (email, calendar, Slack, Linear, X, Plaid against Slack, Sentry, Datadog, PlanetScale); Inference: they may describe different setups or times ([[2026-10-13 Michelin Kitchen Not Software Factory]], [[2026-10-13 Modern AI Engineering Workbook]]).
- The PR and revert numbers are self-reported; the slide defines the revert rate as "% of commits reverted" but "relative basis" is not explained ([[2026-11-14 All Code Is Slop Except Mine]]).
- Employer, answered in part (2026-12-30): [[Jediah Katz]] calls Grok Bot "our" product at SpaceX, which acquired Cursor, and his slide reads "SpaceX Super Intelligence" ([[2026-10-19 Is the Agent Harness Dead]]). Inference: poteto's "SpaceX SI" was likely correct, short for Super Intelligence.
