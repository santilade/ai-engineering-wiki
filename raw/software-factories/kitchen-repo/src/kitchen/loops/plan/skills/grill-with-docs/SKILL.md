---
name: grill-with-docs
description: Plan or design work in a kitchen project by grilling the user about it while building the project's ontology and decision records as you go. Use whenever the user wants to plan or design something in a project with .kitchen/KITCHEN.md ("let's plan", "plan a feature", "plan a loop", "design", "how should we build"), before writing a spec for a ticket, or when they say "grill me" about work in this project. Suggests pathfinder when the effort will not fit one session.
metadata:
  kitchen:
    trigger: a ticket, idea or planning request in a kitchen project, before to-spec
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the person confirms a shared understanding
    evidence: the conversation, plus any ontology rows and ADRs written
---

# Grill with docs

Adapted from Matt Pocock's `grill-with-docs` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

Use the `grilling` and `domain-modeling` skills together: grill the person
in rounds, and while you do, keep the ontology and the decision records
current.

Planning happens on the `plan/<slug>` branch: `plan init <TICKET>` creates
it. There the guard allows writes only to `.kitchen/`, the ontology and
`docs/adr/`.

Before the first round, read what is already decided so you do not ask it
again: the ticket, `.kitchen/KITCHEN.md`, the ontology, `docs/adr/`, the canonical
architecture map (`architecture_map` in `.kitchen/KITCHEN.md`) and the code the idea
touches.

In a kitchen project, every planning or design request starts here, said as
"grill me" or as "let's plan", "plan a feature or loop", "design",
"how should we build": this skill, not a planning skill of the harness's own.

Size the effort before the first round and again as the tree grows. When
it clearly will not fit this session (several unknowns at once, facts that
need research or a try-out before the choices that rest on them, open
decisions that keep growing), suggest `pathfinder` and say why. Switch only
on the person's yes.

When the person confirms a shared understanding, offer to write the plan
with `to-spec`.

Write ontology entries, ADRs, and map and node text by the `writing` skill.
In chat with the person: short sentences, active voice, no filler, one idea
per sentence.
