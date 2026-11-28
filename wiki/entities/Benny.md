---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]"]
related: ["[[pstack]]", "[[Cursor]]", "[[poteto]]", "[[Inner Loop and Outer Loop]]", "[[Agent Verification]]", "[[Kitchen Project]]", "[[Software Factory]]", "[[2026-11-26 pstack Repo]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, automation]
aliases: [benny automation pack, benny]
---
Dormant, Cursor-only automation pack inside [[pstack]]: one automation triages Slack issue reports, a second reproduces confirmed bugs and may open a draft fix PR ([[2026-11-26 pstack Repo#Benny automations]]). Inference: it is a worked example of a staged maintenance line where every stage can stop and must hand over evidence.

## Details

### Setup

- Not registered as slash skills. Setup copies the pack to `.cursor/automations/benny/` in the target repo and enables pstack in `.cursor/settings.json` ([[2026-11-26 pstack Repo#Benny automations]]).
- Cursor-only, because it runs on Cursor Automations ([[2026-11-26 pstack Repo#Benny automations]]).

### Stages

- Triage: classifies each report, dedupes against the tracker, tickets only clear new bugs, and posts one thread reply ending `[benny:bug]`, `[benny:performance]` or `[benny:other]` ([[2026-11-26 pstack Repo#Benny automations]]).
- Repro: waits for the triage marker, reproduces the exact symptom twice through the real UI with screenshots and video, verifies existing PRs instead of competing with them, and opens a draft PR only after before-and-after proof ([[2026-11-26 pstack Repo#Benny automations]]). See [[Agent Verification]].

### Safety

- Frozen channel and thread coordinates; the coordinator is the only Slack poster; subagents get no Slack credentials; fail closed; draft PRs only; no merge or deploy ([[2026-11-26 pstack Repo#Benny automations]]).

### How others read it

- The workbook lists it among outer-loop triggers in the field, triggered by a Slack marker ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]). See [[Inner Loop and Outer Loop]].
- The vault owner's report lists it among the pstack items named in the conversation ([[2026-10-13 Michelin Kitchen Not Software Factory#pstack items named]]).
- The vault owner's kitchen POC plan (2026-10-16) marks it as a clash: benny goes from reproduction to fix on its own, while in the [[Kitchen Project]] POC the Bug reproducer stops before any fix ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]], [[2026-10-16 AI Kitchen Operating Model#Roles]]).

## Relationships

- Part of [[pstack]] by [[poteto]]; runs on [[Cursor]] Automations.
