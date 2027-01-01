---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]"]
related: ["[[Enterprise AI Adoption]]", "[[Harness Engineering]]", "[[Progressive Disclosure]]", "[[Agent Skills]]", "[[Gardening Loops]]", "[[Agent Instruction Files]]", "[[Code Review Agents]]", "[[AI Slop]]", "[[Token Efficiency]]", "[[Prompt Injection]]", "[[2026-08-28 How to Get Your Org to Adopt Coding Agents]]", "[[2026-10-22 Better AI Models Won't Fix Your Engineering Team]]"]
supersedes: []
superseded_by: []
tags: [enterprise, org-design, leadership, software-factories, harness-engineering]
aliases: [Agents Codebases and Teams, Ship-It Skill, Fear and Confidence Axes]
---

A 17-minute AI Engineer World's Fair talk (30 June 2026, posted 11 August) by Aditya Khandelwal of Amazon AGI Lab, from leading a team of about ten engineers: advice on setting up a codebase for agents works for one person and breaks on a team, so agent adoption is "a job for leadership", not each IC's. His playbook: progressive disclosure across the codebase, one shared setup copied from the best engineers, one high-value "ship-it" skill, closed loops (issues and boards in the repo, agentic review, a nightly code gardener), and winning over skeptics, with the problems it caused ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

Video: https://www.youtube.com/watch?v=aeTb5BdmTTc

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-00-24.jpg]]

## Key Points

### The enterprise journey and the two axes

- The recap (slide, seven steps): coding agents take off; a few ICs get massive leverage; companies mandate AI and token-max; AI slop ships; Sev2s; model prices climb ("someone pays for the tokens"); budgets get bolted on (01:00–02:10) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).
- Two axes per person: fear (from "coming for my job" to "a handy tool") and confidence, measured as utilization and parallelization. Stage 1: high fear, low utilization ("neat, but it's not touching my codebase"); stage 2: a few ICs get outsized leverage (2 to 3x), medium on both; stage 3: mandates and token-maxxing, still high fear and high utilization ("dashboards reward tokens burned, not judgment applied"); then slop makes people less afraid but not more skilled. The goal is low fear and high utilization (slides) (02:10–04:02) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-02-02.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-03-34.jpg]]

### Symptoms that a CLAUDE.md and some skills are not enough

- Slide "Why doesn't this work?": (1) babysitting your agent; (2) "<insert model> being extra dumb today": the model did not change, the harness did, and sensitivity to small harness changes means the codebase is set up badly; (3) silently burning context and money, e.g. 500k or 750k tokens and auto-compaction on a simple task; (4) long sessions needing constant intervention; (5) a constant slop factory; (6) "how are others shipping so fast?", e.g. labs releasing models every six to eight weeks (04:02–05:42) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-05-34.jpg]]

### Whose job it is

- "Making engineers work well with their agents is the company's job — not each IC fending for themselves" (slide). Under "figure it out yourself", the engineers shipping 10 PRs a day look like gods next to those shipping one or two, who are left with the review burden, see bad code, "curse the agents" and never catch up (05:42–06:38) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).
- The most impactful codebase changes need team buy-in; an IC cannot reorganize a codebase alone (06:38–07:05) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-06-38.jpg]]

### Harness engineering, per codebase

- Slide "This needs harness engineering. Per codebase.": smart prompt injection ("design the system so the model gets the right context at the right moment"), e.g. documentation in code comments so an agent that lands in a file finds its runbook; close the loop ("design for a self-healing system; constant de-slopification"), because slop is inevitable; continuous iteration ("no one setup is perfect; even your own setup last month isn't good enough for today") (07:05–08:32) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]). Here "prompt injection" means deliberate context delivery, not the attack (see [[Prompt Injection]]).
- "Treat it like a human problem": fear and emotions are real, "you can't mandate your way through this" (08:32–08:50) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-08-24.jpg]]

### What they did

- Slide "What we did": (1) do the basics right: set up the codebase for progressive disclosure, copy best practices, then watch how the top engineers actually work and share the best of their setups (hard, because it means accepting "my setup is imperfect"); (2) build one high-value skill, theirs "ship-it", which takes a change from code done to PR ready: opens the PR, runs an opinionated review, writes the description, handles AI-review comments and CI failures, often running over an hour, which scared people until they saw the value ("make it easy, then earn adoption"); (3) close the loop: issues and boards wired into the repo, CI/CD plus agentic reviews, and a code gardener that runs nightly to check the code's organization; (4) win over the skeptics: "contribution = investment", you know it works when they edit the shared setup; (5) iterate constantly, accepting that some share of IC time goes into the setup rather than PRs (09:08–11:42) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-11-16.jpg]]

### Problems they hit

- Slide "Problems we hit (it wasn't clean)": (1) too many issues, "so many that auto-triage + PR-gen bots stopped being optional": agents filing issues without proper wiring took the repo to about 4,500 open issues within a couple of weeks (description; the speech says "4 or 500"); (2) lack of agreement: fear sends people back to babysitting, so feed their objections into the skill; (3) "agents take too long": set expectations, long runs are good and "the longer the agent thought, the better its output"; (4) merge hell: "ten parallel agents means ten parallel diffs. Plan for it"; (5) slop during experiments: let "experimental" code opt out of strict gates, "enforced by CI, not vibes"; (6) people vary from "taking my job" to "I'm an L9": pick a superpower-dev owner and win the most skeptical person first (11:42–13:34) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).
- Instead of "the model is so dumb", ask "how can I make it smarter? How can I edit [my] our setup" (slide; "my" crossed out); like skiing, commit to the turn: "if you're pizza braking, you're going to crash" (13:34–14:40) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-13-32.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab/00-13-54.jpg]]

### Q&A: progressive disclosure in practice

- A hard limit of about 100 lines per SKILL.md, because a skill is a folder; runbooks referenced from code comments so an agent that greps its way into a file finds them; CLAUDE.md or AGENTS.md as a thin index pointing to the right files, since that is what loads with the first prompt (14:47–15:56) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).
- The test: watch the first prompt. About 20 to 25k tokens are taken anyway; if the agent reaches 40 to 50k immediately, "that's not really progressive disclosure" (15:56–16:31) ([[raw/enterprise/ai-engineer/2026-08-11-agents-codebases-and-teams-aditya-khandelwal-amazon-agi-lab]]).

## Entities

- Amazon AGI Lab (speaker's team; no page, first source from it). Aditya Khandelwal (no page, first source featuring him). [[Agent Instruction Files]] (CLAUDE.md, AGENTS.md).

## Concepts

- [[Enterprise AI Adoption]] (hub: adoption as leadership's job), [[Harness Engineering]] (per codebase), [[Progressive Disclosure]] (100-line skills, first-prompt burn), [[Agent Skills]] (ship-it), [[Gardening Loops]] (nightly code gardener), [[Code Review Agents]] (agentic review in the loop), [[AI Slop]] (slop as inevitable, de-slopify relentlessly), [[Token Efficiency]] (silent context burn).

## Notable Quotes

- "It isn't really an IC's job. It's a job for leadership." (05:42)
- "The one to two PR people are actually going to get left with the review burden." (06:20)
- "Instead of saying like the model is so dumb, … ask how can I make it smarter." (13:34)

## Transcript Corrections

- 01:30, 03:14 "sev twos", "self-tours" → "Sev2s" (slide)
- 03:34, 15:27 "Cloud MD", "cloud MD" → "CLAUDE.md" (VOCABULARY.md)
- 04:41, 13:27 "hardness" → "harness" (VOCABULARY.md)
- 05:08 "slot factory" → "slop factory" (slide "Constant slop factory")
- 10:36 "gigantic reviews" → "agentic reviews" (slide "CI/CD + agentic reviews")
- 14:47 "grapping" → "grepping" (VOCABULARY.md)
- 09:47 "ship it" → "ship-it" (slide)
- 01:14 "token max" → "token-maxxing" (slide "Mandates + token-maxxing"; VOCABULARY.md tokenmaxxing)
- 11:42 "4 or 500 issues" → about 4,500 (description "roughly 4,500 open issues")
- 08:50 "gyan" kept: Hindi for wisdom, used for sermonizing (speaker's gloss)

## Open Questions

- No throughput, incident or cost numbers are given for the ten-person team, so the playbook's effect is unmeasured in the talk.
- The 4,500-issue figure comes from the description; the speech's "4 or 500" could mean 450. The slide gives no number.
- Leadership-owned shared setup versus personal setups: this agrees with Ramp's single shared agent and Basis's top-down opinions, and sits against mandates (see [[Enterprise AI Adoption#Open Questions]]).
