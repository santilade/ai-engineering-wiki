---
name: pathfinder
description: Plan an effort too big for one session as a map of path nodes, and resolve them one per session until the way to the destination is clear. Use when the person asks for pathfinder, or agrees when grill-with-docs suggests it for a big effort (several unknowns, research needed); planning requests start in grill-with-docs.
metadata:
  kitchen:
    trigger: an idea whose deciding will not fit one session, with the way unclear
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/plans/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: one node resolved this session, or the map charted; when the map is clear, hand off to to-spec
    status: plan map
    evidence: plan map output; the nodes closed this session
---

# Pathfinder

Adapted from Matt Pocock's `wayfinder` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

An idea has arrived that is too big for one session, and the way from here
to the **destination** is not visible yet. Pathfinder charts that way as a
**map** of **path nodes** in the plan's folder, then resolves them one
per session until nothing is left to decide.

If the deciding fits one conversation, this is the wrong skill: use
`grill-with-docs`. The test is session count, not project size.

Write map and node text (names, gists, answers) by the `writing` skill. In
chat with the person: short sentences, active voice, no filler, one idea per
sentence.

## Plan, don't do

Every node is a question whose answer is a decision. The map is done when
nothing is left to decide before someone builds the thing, and it never
builds. Planning runs on the `plan/<slug>` branch, where the guard allows
writes only to `.kitchen/`, the ontology and `docs/adr/`. If you feel the
pull to write product code, you have reached the edge of the map: stop and
say so. No note on the map can lift this.

## The map

`plan init <SLUG> --map` creates the `plan/<SLUG>` branch and
`.kitchen/plans/<SLUG>/map.md`. Use `--destination adr --adr docs/adr/NNNN-name.md`
when the effort ends in a locked decision instead of a plan.

The map is an **index, not a store**. A decision lives in exactly one place,
its node; the map only gives a one-line gist and a link. Its sections:

- **Destination:** what reaching the end looks like, in one or two lines.
  Every session reads it before choosing a node.
- **Notes:** the domain, skills every session consults, standing preferences.
- **Decisions so far:** written by `plan node close`, never by hand.
- **Not yet specified:** the fog: questions you can see coming but cannot
  phrase sharply yet. Make it a node when the question is sharp, even if it is
  blocked; leave it in the fog when you cannot yet phrase it.
- **Out of scope:** written by `plan node out-of-scope`. Work past the
  destination; it never comes back to this map.

The scripts keep the books: `plan map` (`--json` for other views),
`plan nodes`, `plan node new|claim|close|out-of-scope`. Never work out
by hand which nodes are open; ask `plan nodes`.

## Node types

Every node is worked **with the person** or **by the agent alone**. A
node worked with the person resolves only through the live exchange: never
answer your own questions.

| Type | Who | Resolve it with |
| --- | --- | --- |
| grilling | With the person | `grilling` and `domain-modeling`: choices only the person can make, such as rules, priorities and trade-offs |
| research | Agent alone | `research` in a subagent: reading docs, code and prior art; findings in the plan folder |
| prototype | Either | `prototype` on its own branch, never merged: a try-out that shows how something behaves (agent alone), or variants of a look or format the person picks (with the person) |
| task | Either | Work the agent cannot or must not do alone: the person's access, a write outside the repository, a look at real data. Never product code |

Pick the type by how the question is settled:

- reading settles it: **research**;
- running something settles it: **prototype**, a try-out when the answer
  is how it behaves, variants when the person judges it by seeing it (a
  screen, a report, a message, a CLI's output);
- it needs the person's access or a write outside the repository: **task**;
- only the person's choice settles it: **grilling**.

A try-out stays local or read-only. Once it needs the person's credentials
beyond what the guard allows, or writes outside the repository, it is a task.
The person's approval of a live probe covers the credential they approved;
when it is missing, the probe stops and the person hears which variable
(`gitflow`, Environment). Using another credential, even read-only, needs
asking first.

Refer to nodes by name, with the number inside: "Which queue (01)", never
a bare "01".

## Chart the map

The person brings a loose idea.

1. **Name the destination.** Use `grilling` and `domain-modeling` until the
   destination and its kind (plan or decision record) are settled. Ask each
   round through the harness's question tool, as `grilling` says. Write the
   destination into the map.
2. **Find the open decisions.** Grill again, breadth first: across the whole space,
   not deep on one thread. If this finds nothing unclear and the whole
   journey fits one session, say so and offer `grill-with-docs` instead.
3. **Create the nodes you can phrase now** with `plan node new "<name>"
   --type <type> --question "<question>" --blocked-by <numbers>`. Create the
   ones without blockers first so the numbers exist. Everything you cannot
   phrase yet goes under Not yet specified. Before typing a node grilling,
   ask whether reading, trying or checking would settle it without the
   person; if so, it is research, prototype or task. A question with a
   factual part and a choice is two nodes, the choice blocked by the fact.
4. **Start the research and the try-outs.** For each research node, start a
   subagent with the `research` skill; for each prototype node that is a
   try-out, one with the `prototype` skill. If the harness has no subagents,
   run them one after another in this session. They are the only nodes
   resolved in the charting session. Give each subagent a budget in its
   brief: the skill's `budget` minutes, at most 100 tool calls, and an end
   to a search that returns empty twice.
5. Commit the map on the planning branch and stop. Charting resolves nothing
   else. First run the project's pre-commit on the plan folder's files
   (`pre-commit run --files`), so the hooks' rewrites go into the commit.
   Then stage only the plan folder (`git add .kitchen/plans/<slug>`), as
   `gitflow` says. The commit subject carries the ticket's key only when
   the plan has a ticket (`plan/<KEY>`); a map with no ticket gets a plain
   subject, never an invented key (`gitflow`).

## Work through the map

The person brings the map, with or without a node.

1. `plan map`: the low-resolution view. Open individual nodes only when
   you need them.
2. Take the node the person named, otherwise the first one `plan nodes`
   lists. `plan node claim <n>` before any work.
3. Resolve it as its type says. Read the closed nodes it depends on.
4. Write the answer under `## Answer` in the node, then
   `plan node close <n> --gist "<the answer in one line>"`.
5. Add the nodes the answer made specifiable and remove them from Not yet
   specified. Rule out with `plan node out-of-scope <n> --why "..."` any
   node the answer put past the destination. If the answer invalidates
   another open node, rewrite or rule it out.
6. Commit and stop, the same way as in charting step 5. One node per
   session, research and try-outs excepted.

## When the map is clear

`plan validate` fails while a node is open or anything is not yet
specified. Once it passes:

- destination plan: hand off to `to-spec`, which reads the decisions and
  writes `plan.json` next to the map. Run it in this session, right away,
  unless the person asks for a new session. Never offer a session you
  cannot open;
- destination decision record: the record is written; tell the person it is
  ready for `plan approve`.

After the person approves, `plan publish` merges the planning branch into
develop and pushes it. That push reaches the shared develop: ask the person
first and wait for their yes, every time you publish.

## Pitfalls

- Charting far ahead. Keep the destination bounded; a map planned twenty
  nodes deep goes stale. Prototype early instead.
- A task node that reads "build the X". It is mis-typed or belongs after
  the map.
- Choosing a prototype variant for the person.
- Asking the person how an API, tool or library behaves. Try it out.
- Grilling as the type for every node. Most maps have facts to read or try
  before the choices that rest on them.
- Two grilling nodes in parallel sessions: the sessions share nothing and
  ask the same question twice.
- A decision already closed turns out wrong: say so plainly, then update the
  map and the affected nodes. Do not design around it. Run
  `plan node reopen <n>`, correct its `## Answer`, then close it again.
