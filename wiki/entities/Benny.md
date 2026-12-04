---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[pstack]]", "[[poteto]]", "[[Cursor]]", "[[Feature Map]]", "[[Agent Verification]]", "[[Inner Loop and Outer Loop]]", "[[Issue Triage]]", "[[Software Factory]]", "[[Test-Driven Development]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Dark Factory]]", "[[Helios vs Warp Factories]]"]
supersedes: []
superseded_by: []
tags: [software-factories, automation, issue-triage, verification]
aliases: [benny, benny automation pack]
---

Benny is a dormant automation pack inside [[pstack]]: two [[Cursor]] automations that triage Slack issue reports and then reproduce, and optionally draft-fix, confirmed bugs with real UI evidence ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Details

### Setup

- Set up by pointing Cursor at `automations/benny/FOR_AGENTS.md` and naming a target repository. Setup copies the pack to `.cursor/automations/benny/`, turns on pstack in the repo's `.cursor/settings.json`, and keeps user config outside the pack (for example `.cursor/benny/`) ([[2026-11-26 pstack Repository Snapshot]]).
- Three internal skills: `setup-benny`, `triage-issue-reports` and `reproduce-and-fix-issues`. They are not registered as slash skills, and the pack is Cursor-only ([[2026-11-26 pstack Repository Snapshot]]).

### Automation 1: triage

- On each new top-level Slack report, benny-triage reads the thread and attachments, classifies it as bug, performance, feature request, question or feedback, or reroutes it; traces the likely owning layer; dedupes against the tracker; creates a ticket only for a clear net-new bug; and posts exactly one thread reply marked `[benny:bug]`, `[benny:performance]` or `[benny:other]` ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Modern AI Engineering Workbook]]). See [[Issue Triage]].

### Automation 2: reproduce

- benny-reproduce waits for the trusted triage marker, stops if someone already owns the fix, and verifies an existing PR instead of competing with it ([[2026-11-26 pstack Repository Snapshot]]).
- It reproduces the exact symptom twice through the real UI, with screenshots, video and a read-only state cross-check. It may then make one bounded root-cause fix (TDD when cheap) and open a draft PR only when before-and-after proof passes ([[2026-11-26 pstack Repository Snapshot]]). It relies on a control adapter and a [[Feature Map]] ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Agent Verification]].

### Safety rules

- Never post a root message in the source channel; source channel and thread coordinates are immutable; subagents get no Slack write access; fail closed when the channel, tracker, control adapter or feature map is missing; draft PRs only, never merge or deploy; seven thread-safety checks must pass before normal traffic ([[2026-11-26 pstack Repository Snapshot]]).

### Role in pstack's guide

- The pstack guide uses Benny as its example of loops that start themselves: maintenance split into triage, reproduce, fix and verify, where every stage can stop the line and hands over evidence ([[2026-11-26 pstack Repository Snapshot]]). See [[Inner Loop and Outer Loop]].
- The Michelin report describes the same flow in poteto's setup: a bug report arrives, an agent triages it, reproduces it with the verification skill, and confirms it exists on main ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Relationships

- Part of [[pstack]], by [[poteto]]; runs only on [[Cursor]] Automations.
- Inference: Benny is a small, evidence-gated example of the outer loop of a [[Software Factory]], stopping at a draft PR rather than merging.

## Open Questions

- The pack is "dormant": the sources do not say whether it runs anywhere today or what its results are ([[2026-11-26 pstack Repository Snapshot]]).
