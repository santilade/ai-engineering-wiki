# Architecture explain

`architecture` renders one page per system from `.kitchen/architecture/<slug>/architecture.json`
and the project's own architecture files. Those live in the project's docs
and belong to the project: the draw.io map that `architecture_map` in
`.kitchen/KITCHEN.md` names (`docs/architecture.drawio` by default), and
the Mermaid map (`.mmd`) and the text (`.md`) next to it. The loop reads
the maps and never writes them on a render.

The page shows one flow at a time on three full-screen views the reader
drags and zooms. The Diagram view is one page of the project's `.drawio`
file with its own labels and layout, drawn by draw.io's viewer online and
by the page itself offline: each step lights its connector and its two
components, a mode hides the components that are not in it, and what the
explanation does not name stays on the map, faded. The Mermaid view shows
the current flow as a sequence diagram, drawn from the steps in
`architecture.json`: a lifeline per component, a numbered arrow per step, a
dashed arrow for an answer. The page lights the arrow of the current step.
A Files view shows the step on the file tree. The
left pane lists the flows and their steps, the right pane shows the step's
title, route, description, payload and files, and the dock switches views
and plays.

- `architecture init <slug> --title "<system>"` writes the skeleton.
- The agent checks that the project's map is current. When it is not, the
  agent tells the person what differs and changes the map only after their
  yes.
- The agent fills the nodes, the flows and the files from the code and the
  plan (the `architecture-explain` skill). Each node names its component on
  the map in `map`. Steps a plan promises carry a **Planned** mark; files a
  plan will add go under `files.planned`.
- `architecture validate` fails on an unknown node or mode, a path that is
  not in the repository, a planned path that exists, a secret, a
  placeholder, a tag the page strips or a node whose component is not on
  the map. It warns on a step with no connector on the map, and prints the
  `writing` warnings.
- `architecture render` writes one file,
  `.kitchen/architecture/<slug>/out/architecture.html`, which git ignores.
  The Mermaid pictures need `mmdc`; without it the page shows their source.
  `architecture status` says whether each page is fresh: a page is stale
  when `architecture.json` or the draw.io map changed after it was written.
- `architecture draft` writes the architecture files a project does not
  have yet (`.drawio`, `.mmd`, `.md`) from `architecture.json`, and keeps
  the ones that exist. The guard asks the person first.
