---
name: architecture-explain
description: Explain how a system works, or will work after a plan, as one interactive page that plays three to six flows of steps on the project's own architecture map - the draw.io file in its docs - and as one sequence diagram per flow, with the files the data passes through in each step, two or three modes of the same system, and read aloud. You check that the project's map is current and ask the person before you change it, write architecture.json from the code and the plan, and architecture validate and architecture render check it and write the page under .kitchen/. Use when the person asks to explain the architecture, for an architecture diagram or the target architecture, or to bring a reviewer up to speed on a system.
metadata:
  kitchen:
    trigger: the person asks for the architecture explained, a diagram of it, or the target architecture after a plan
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/architecture/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: architecture validate passes and the page is rendered in .kitchen/architecture/<slug>/out/
    status: architecture status
    evidence: .kitchen/architecture/<slug>/architecture.json and the rendered page in its out/ folder
---

# Explain the architecture

Adapted from Konrad Dzbik's `architecture-diagram-skill` (MIT, see
`LICENSE-architecture-diagram-skill`).

The reader is a reviewer, a new team member or the person who approved the
plan. They want to see the system move: which component talks to which, in
what order, with what data, and in which files. You produce that as data in
`architecture.json`; `architecture render` cuts the page from the template.
You never write the page by hand.

## What belongs to whom

The project keeps its architecture as three files in its docs. They belong
to the project and its people:

| File | What it is |
|---|---|
| `docs/architecture.drawio` | The map: the components, their boxes and their connectors. `architecture_map` in `.kitchen/KITCHEN.md` names it when it has another name or place |
| `docs/architecture.mmd` | The same map as a Mermaid flowchart, next to the draw.io file |
| `docs/architecture.md` | The architecture as text, next to them |

The loop reads these files and plays the flows on the draw.io map. It
writes two things only, both in `.kitchen/architecture/<slug>/`:
`architecture.json` and the page, `out/architecture.html`. `architecture
render` never writes the docs. The page changes the map on the screen only:
it lights the step's components and connector on the draw.io map and fades
the rest. The Mermaid map feeds no view; `architecture validate` compares
it with the nodes, so the two maps stay in step.

**You change a file in the docs only after the person says yes.** Say what
is wrong or missing, name the file, and wait for the answer. This holds
for a new file too.

## The page

The page shows one flow at a time. Three views fill the screen; the reader
drags, scrolls and zooms them. The Diagram view is one page of the
project's `.drawio` file, with its own labels, colors and layout:
draw.io's viewer script draws it when the page is online; offline, the page
draws the mapped components itself. Each step lights its connector and its
two components; a mode hides the components that are not in it; what the
explanation does not name stays on the map, faded. The Mermaid view shows
the current flow as a sequence diagram: a lifeline per component, a
numbered arrow per step with the step's title, a dashed arrow for an
answer. `architecture render` draws it from the steps in
`architecture.json`, and the page lights the arrow of the current step and
its two components. The Files view shows the step on the file tree. The
left pane lists the flows and their steps; the right pane shows the step's
title, route, description, payload and files; the dock at the bottom holds
the view switch, playback, zoom, fullscreen and the shortcuts. Playback
runs from the first flow to the last. Read aloud speaks the title and the
description.

Write the explanation by the `writing` skill. `architecture validate`
prints `warn` lines on its prose. In chat with the person: short sentences,
active voice, no filler, one idea per sentence.

## When to use

Only when the person asks. Typical moments: after the person approves a plan, to
show the target state with the planned slices marked; before a reviewer
joins; when a system changed shape over several slices and no page shows
the whole. One explanation per system. A plan that changes the system
updates the existing file; it does not start a second one.

## Procedure

1. `architecture init <slug> --title "<the system's name>"`. The slug is
   the system or the plan it comes from (`apification`, `webhooks`).
2. **Find the map.** Read `architecture_map` in `.kitchen/KITCHEN.md`;
   without it, look for `docs/architecture.drawio`. Read the `.mmd` and the
   `.md` next to it.
   - The project has no map: tell the person, and ask if you can write a
     first one. After their yes, do steps 4 to 6, then `architecture draft`.
     It writes the files that do not exist yet from `architecture.json` and
     keeps the ones that exist. The guard asks the person again.
   - A draw.io file has more than one page: pick the page that shows the
     whole system and put its name in `map_page`.
   - The project map does not show the system you explain (a tool under
     `tools/`, a second service): look in the docs for a draw.io map of
     that system and put its path in `map_file`. `architecture validate`,
     `render` and `draft` then use that map and the `.mmd` and `.md` next
     to it. Only when no such map exists, ask the person whether to add a
     page for the system to the project map. Explaining the system in chat
     only is not one of the choices: the person asked for this loop.
   - The draw.io map exists and its `.mmd` does not: after the person's
     yes, `architecture draft` writes the `.mmd` from the map's page.
3. **Check that the map is current.** Read the plan the work comes from,
   then the code. Use GitNexus (`query`, `context`, `trace`) to follow each
   request from its entry point to its last write. Compare with the map:
   - a component the flows pass through that the map does not show;
   - a component of the map that the code does not have any more;
   - a label that names an old route, module or path;
   - a connector that is missing between two components that exchange data;
   - the `.mmd` or the `.md` and the `.drawio` do not agree.

   When the session has no GitNexus tools, or the repository has no
   GitNexus index, read each route handler and follow its calls with a text
   search, from the entry point to the last write. Tell the person that the
   trace did not use GitNexus.

   Give the person the list of differences, one line each, and ask if you
   can update the files. After their yes, change the draw.io file with the
   `drawio` skill when the session has one, else edit its XML: add or change
   cells, keep the layout and the styles the person chose. Change the
   `.mmd` and the `.md` to agree. After a no, explain what the map shows
   and tell the person which steps you left out.
   What a plan promises and the code does not have yet goes on the map only
   when the person wants the target state on it; those steps carry a
   **Planned** mark.
4. **Nodes.** One node per component the data passes through, at most 12.
   Each node names its component on the maps in `map`: the cell id or the
   label on the draw.io file and the node id or the label on the Mermaid
   file, or `{ "drawio": ..., "mermaid": ... }` when the two differ. A
   node whose id is the cell id needs no `map`; without `map`, a label
   that reads like the node id is not a match. A node's `label`, `tech`
   and `port` show in the right pane and offline; the map keeps its own
   text. `x`, `y` and `group` place a node in a first map only
   (`architecture draft`); see `references/flow-design-patterns.md`.
5. **Flows.** Three to six, each a scenario the reader can name after what the
   caller wants: the happy path, the write path, a refresh or ingest, a cancel.
   Three to ten steps each. A step is one hand-off from one node to
   another: its `title` names what happens, its `desc` says what moves and
   why it matters, its `payload` is a real request, row or call, shortened
   with `…`. Name the flow `<Verb noun> (METHOD /route)`. An answer is a
   step of its own, from the component that answers back to the one that
   asked; the Mermaid view draws it as a dashed arrow. The step's `title`
   is the text on its arrow: keep it short.
6. **Files.** For each step, the files the data passes through, source
   first, relative to `files.root`, at most six. Every path must exist in
   the repository; a file a plan will add goes under `files.planned`.
   `files.roles` colors the tree by path prefix; `files.context` adds files
   no step names. The file list of a step comes from the trace, never from
   memory.
7. **Modes.** Two or three variants of one system (production and
   development, two deployment targets) are modes. A node, a step's
   payload, chips or files can differ per mode through `by_mode`; a flow
   that exists in one mode only sets `only_mode` and a `mode_note` for the
   others. One mode is no choice: leave `modes` empty.
8. **Speech.** Read aloud speaks a changed copy of the title and the
   description; the screen text stays the same. `speech` changes single
   words (`"cuOpt": "coo opt"`) and adds to the page's default list.
   Identifiers need no entry: `file_name.py` is said "file name dot py".
   `architecture validate` warns on each word that the voice can say
   wrong: a short word in capitals (RSA), a product name (cuOpt), a status
   code. Add an entry for each one. Spell letters as capitals with spaces
   (`"RSA": "R S A"`), as the default list does; check the default list
   before you add a word. When the voice says the word correctly,
   map it to itself (`"RSA": "RSA"`). When single words cannot fix the
   text (a path, a unit, a route), give the step a `say` text. Then listen
   to one flow with read aloud on. When the browser has no voices (a
   headless browser), call the page's `spoken(text)` in the console and
   read the result.
9. `architecture validate`; fix every `fail` line, read every `warn` line.
   It fails on an unknown node or mode, a node id that Mermaid reads as
   a keyword (`note`, `loop`, `box`, `end`), a path that does not exist, a
   planned path that exists, a secret, a placeholder, a tag the page
   strips, and a node whose component is not on the draw.io map. It warns
   on a step with no connector between its two components on the map and
   on a node the Mermaid map does not show. A `fail` or a `warn` about the
   map has two possible causes: the node's `map` is wrong, or the map is
   not current. Fix the first yourself; for the second, go back to step 3
   and ask the person.
10. `architecture render --open`. The page goes to
    `.kitchen/architecture/<slug>/out/architecture.html`.
11. `architecture check`. It opens the page in a headless browser and plays
    every step. It prints a `fail` line for each page self-check warning,
    for each step that lights no connector on the Diagram view, and for
    each step that lights no arrow on the Mermaid view. A step from a node
    to itself has no connector and does not fail. Fix every `fail` line in
    the data. Do not guess the page's state with your own browser script.
12. Play each flow once as the reader: does every step add one thing, does
    the Diagram view light the right components, does the Files view light
    the right rows? Fix the data, not the page.

## Pitfalls

- Changing a file in the docs without the person's yes, or to make
  `architecture validate` pass.
- A map check from memory. The differences come from the code and the plan.
- Steps written from memory. Every path and payload comes from the code or
  the plan.
- A step that describes state ("the row is pending") instead of a hand-off
  ("the API writes the row").
- More than twelve nodes: the page is one story, not the whole map. The
  map can show more components than the explanation names.
- Sub-steps as flows ("Validate the token"), or one flow per parameter
  value; use a mode or a step.
- Flow names that are topics ("Delivery") instead of actions ("Deliver an
  event").
- Editing the rendered page or the template to pass validation.
- Putting the page in the docs. The page is a rendering; it stays under
  `.kitchen/`.
- Rendering a page the person did not ask for, or committing it on the
  person's behalf.

## Verification

`architecture validate` prints `ok`, no `warn` line about the map that
the person did not accept, and no `warn` line about read aloud;
`architecture check` prints `ok`; `architecture status` prints `fresh` (it
prints `stale` when `architecture.json` or the draw.io map changed after
the page was written, or when kitchen's page code changed); the page opens
online and offline. `git status` shows no change in the docs that the
person did not approve.
