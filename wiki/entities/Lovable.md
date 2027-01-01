---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]"]
related: ["[[2026-06-02 How Lovable Self-Improves Every Hour]]", "[[Self-Improvement Loop]]", "[[Agent Observability]]", "[[Continual Learning]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-19 What It Takes to Set Intelligence Free]]"]
supersedes: []
superseded_by: []
tags: [software-factories, vibe-coding, lovable, product]
aliases: [Lovable Stack Overflow, LSO, Lovable vent tool, GPT Engineer, OJ, Lovable Drafts]
---

Lovable is a chat-plus-live-preview app builder aimed at people who cannot code; by mid-2026 it reported over 200,000 projects created per day ([[2026-06-02 How Lovable Self-Improves Every Hour]]).

## Details

- Built "for the 99% who can't code"; users stay on one project for a long time, which gives Lovable a lot of signal per user (Benjamin Verbeek) ([[2026-06-02 How Lovable Self-Improves Every Hour]]).
- Two improvement loops: the "Lovable Stack Overflow" (knowledge entries mined from sessions where a user got stuck and then unstuck, injected at run time and validated with a blank-injection holdout) and the vent tool (`vent--send_feedback`), through which the agent reports platform problems to Slack; vent spikes track incidents, and an agent now turns vents into PRs ([[2026-06-02 How Lovable Self-Improves Every Hour]]).
- The vent tool was relayed at a [[Cursor]] workshop as an idea "a friend at Lovable" set up as a joke that proved valuable ([[2026-04-28 Building Your Own Software Factory Cursor]]).
- Named as a site builder that runs a dev server per sandbox while the agent edits code ([[2026-01-05 Claude Agent SDK Workshop]]).
- Fabian Hedin (co-founder and CTO, Code Summit, November 2026): Lovable began as GPT Engineer (2023, one LLM call per message), "almost failed" on a January 2024 multi-agent framework that "just made the product worse", went back to one main LLM in late 2024, and now runs long agents again at "over a billion tokens per minute" (self-reported) ([[2026-11-19 What It Takes to Set Intelligence Free]]).
- Platform as three layers the agent can inspect: Agent (apps, browser verification, GitHub), Cloud (database, auth, storage, hosting, security scanners, backups, logs) and Business (payments, email, SEO, Google and Meta ads, analytics); the output is "a product or or a business", not code ([[2026-11-19 What It Takes to Set Intelligence Free]]).
- Architecture for 10+ hour runs (the earlier cap was 30 minutes): per-agent inboxes, a Git-like append-only task history that forks, prompts rendered per model from the history, stateless workers that survive about 700 deploys a day; VM checkpoints with memory and processes (golden checkpoint copied in about 230 ms, around 1M sandboxes a day), copy-on-write forks behind the Drafts feature, and OJ, an open-source Rust rewrite of Vite (14 s to 3 s to a ready preview, 6.5x less memory); all self-reported ([[2026-11-19 What It Takes to Set Intelligence Free]]).
- Verification in two loops: inner (build, lint, runtime errors, headless browser, judges) during the turn; outer (visitor behaviour, automatic A/B tests, payments and conversions) between turns, "never as a training signal" ([[2026-11-19 What It Takes to Set Intelligence Free]]).


## Relationships

- Example for [[Self-Improvement Loop]], [[Continual Learning]] and [[Agent Observability]].
