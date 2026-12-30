---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]"]
related: ["[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Grilling]]", "[[Spec-Driven Development]]", "[[Human-in-the-Loop]]", "[[Issue Triage]]", "[[Prototyping]]", "[[Tracer Bullets]]", "[[pstack]]", "[[Long-Running Agents]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[Spec Frameworks Compared]]", "[[2026-07-06 Field Guide to Fable]]", "[[Finding Your Unknowns]]"]
supersedes: []
superseded_by: []
tags: [software-factories, planning, coding-agents]
aliases: [wayfinder, decision tickets, fog of war, decision mapping]
---

Planning an effort too big for one session as a shared map of decision tickets on the issue tracker, resolved one per session until the route to the destination is clear ([[2026-11-27 Matt Pocock Skills Repository]]). It produces decisions, not deliverables, and is the `wayfinder` skill in [[Matt Pocock Skills]] ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

- The map is one issue labelled `wayfinder:map` with sections Destination, Notes, Decisions so far (an index of one-line gists linking closed tickets), Not yet specified (the fog), and Out of scope; "The map is an index, not a store" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Tickets are child issues sized to one 100K-token session, of four types: research (AFK, resolved by a research subagent), prototype (human in the loop), grilling (human in the loop, the default), and task (human in the loop or AFK; the one type that does rather than decides) ([[2026-11-27 Matt Pocock Skills Repository]]).
- Fog or ticket? Make a ticket if the question can be stated precisely now, even if it is blocked; otherwise leave it in Not yet specified; do not pre-slice the fog ([[2026-11-27 Matt Pocock Skills Repository]]).
- Never resolve more than one ticket per session (research excepted); claim a ticket by assignment before any work; refer to tickets by name, not bare ids ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- Blocking uses the tracker's native dependency relation so the frontier shows visually ([[2026-11-27 Matt Pocock Skills Repository]]).
- When the map clears, it hands off to `to-spec`, never straight to implement unless the effort was genuinely small; the docs call it "the most cognitively demanding flow" and send one-session ideas to grill-with-docs instead ([[2026-11-27 Matt Pocock Skills Repository]]).

## Examples

- [[Grilling]] runs inside wayfinder for the grilling-type tickets ([[2026-11-27 Matt Pocock Skills Repository]]).
- The talk lists "wayfinder and fog of war" as part of Pocock's own vocabulary ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- poteto and Pocock describe combining wayfinder with [[pstack]] execution skills, or wayfinder with poteto-mode in a custom mode ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Pocock discussed wayfinder and AFK planning in a Latent Space interview (20 Aug 2026) ([[2026-10-13 Modern AI Engineering Workbook]]).

## Related Ideas

- [[Spec-Driven Development]]: wayfinding comes before a spec, for work that is too foggy to specify; its output feeds `to-spec` ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Human-in-the-Loop]]: each ticket type is marked HITL or AFK ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Tracer Bullets]]: both size work to one session and track blockers with a frontier; tracer-bullet tickets build, wayfinder tickets decide ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Issue Triage]]: both live on the issue tracker; triage handles incoming issues, wayfinding handles a self-started large effort ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Long-Running Agents]]: agent-skills' comparison says the in-progress wayfinder moves Pocock's pack toward multi-session orchestration through issue trackers ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Finding Your Unknowns]]: [[Thariq Shihipar]] frames planning as matching "the map and the territory", with unknowns as unspecified decision points found by blind spot passes, prototypes and interviews ([[2026-07-06 Field Guide to Fable]]). Inference: wayfinding is the multi-session, issue-tracker form of the same work.

## Open Questions

- Status of the skill: agent-skills' comparison calls wayfinder "in-progress" ([[2026-11-23 Addy Osmani Agent Skills Repo]]), while the 2026-11-27 Pocock snapshot lists it as a promoted, user-invoked engineering skill ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: the comparison describes an earlier state of the repo.
