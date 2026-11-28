---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.15.46.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.17.09.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/Software Factory.pptx]]"]
related: ["[[Zach Lloyd]]", "[[Warp Factories]]", "[[Claude Code]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Factory Project]]", "[[Retrospective Loop]]", "[[Factory Benchmarks]]", "[[Agent Evaluation]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-25 Software Factory Deck]]", "[[TypeSafe AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, company, developer-tools]
aliases: [Warp.dev, warpdotdev, Warp Factories talk]
---
Agentic development company behind Warp Terminal and the [[Warp Factories]] cloud software factory platform ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]). Its Factories talk gives the seven-layer stack and the improvement recipe that the vault owner's [[Factory Project]] POC follows (as of 2026-11-22) ([[2026-11-14 Stage 3 Factory Design#Goal and stages]], [[2026-11-22 Factory Project Docs Snapshot#Architecture]]).

## Details

### Company

- Founder and CEO is [[Zach Lloyd]] ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]).
- Stated mission: help developers ship better software more quickly. Current focus: helping companies build their own internal software factories with [[Warp Factories]] ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]).
- Also known for Warp Terminal, an open-source agentic terminal with about 65,000 GitHub stars and almost a million active developers ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]).

### Its own factory

- Runs its own development through an internal factory called "wilson", defined in the repo warpdotdev/factory-dev; the sidebar also shows a "Marketing Factory" ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]]).
- Work enters through Slack, Linear and GitHub PR comments ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).

### Influence on the vault owner's design

The talk is the most-cited outside model in the vault owner's factory POC documents, and they agree on what they take from it:

- Improvement recipe: log everything, score runs, find pain points, propose a fix as an MR, prove it with a benchmark of real past work ([[2026-11-14 Stage 3 Factory Design#Goal and stages]], [[2026-11-22 Factory Project Docs Snapshot#Goal and stages]]). See [[Retrospective Loop]] and [[Factory Benchmarks]].
- Seven-layer stack, 00 Factories as code to 06 Access ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]], [[2026-11-22 Factory Project Docs Snapshot#Architecture]]). The talk's slide lists the same seven layers ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]); the vault owner's Stage 3 POC design (2026-11-14) adds Policy and Verification layers ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).
- The CTO deck lists Warp (with Zach Lloyd) among its factory references ([[2026-11-25 Software Factory Deck#Background (slide 2)]]).

## Relationships

- Makes [[Warp Factories]]; supports [[Claude Code]] and Codex as harnesses in its orchestration layer ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- Model for the [[Factory Project]] POC ([[2026-11-22 Factory Project Docs Snapshot#Architecture]]).

## Open Questions

- The demo numbers come from Warp's own staging environment and are not independently verified ([[2026-11-28 Warp Cloud Software Factories Talk#Open Questions]]).
