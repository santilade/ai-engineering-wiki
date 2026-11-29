# architecture.json

One file per system under `.kitchen/architecture/<slug>/`. `architecture
validate` checks it against the repository and the project's map;
`architecture render` plays its flows on the project's maps and writes the
page (see Sources and output). The shipped example is
`loops/architecture/templates/example.architecture.json` in the kitchen package.

## Top level

| Key | What it holds |
| --- | --- |
| `version` | `1` |
| `title` | The system's name; the page title and the heading |
| `map_file` | The draw.io map of this system, relative to the repository root, when the project map that `architecture_map` names does not show it. Empty: the project map |
| `tagline` | Three to six words after the name, in the accent color |
| `project` | The repository and the state shown: `webhooks · as built on develop` |
| `subtitle` | One to three sentences under the heading. Inline tags allowed |
| `lang` | The page language, `en` by default |
| `map_page` | The page of the draw.io map the Diagram view draws: its name, or its number from 1. Empty: the first page |
| `modes` | Zero, two or three variants of the system: `{id, label, hint}` |
| `modes_label` | The name of the choice (`Deployment`, `Entry point`) |
| `legend` | `{role, label}` per role, for a drafted `architecture.md`. Empty: one entry per role the nodes use, with the default labels |
| `nodes` | The components (below) |
| `groups` | Tier boxes of a drafted map: group id to `{label, role}`. The page takes its boxes from the project's map |
| `flows` | The scenarios (below) |
| `files` | The file tree: `root`, `context`, `planned`, `roles` |
| `speech` | Word to spoken text for read aloud. The page has a default list (JSON, API, URL, `id`, status codes); `speech` adds to it and wins over it. Keys match whole words and are case-sensitive: `pbf` and `PBF` are two keys. Spell letters as capitals with spaces (`"RSA": "R S A"`), as the default list does; write other words as plain syllables (`"cuOpt": "coo opt"`), with no hyphens or stress marks |
| `start` | The mode and the flow the page opens on: `{mode, flow}` |
| `companion_notes` | Markdown a drafted `architecture.md` gets after the flows: what the page does not show, such as a storage summary or assumptions |

## Roles

Every node, legend entry, group and file prefix has one role; the role is
the color.

| Role | Default label | Use for |
| --- | --- | --- |
| `user` | User | The caller: a person, a browser, a client system |
| `orch` | Service | The API, the orchestrator, the pipeline, the hub |
| `compute` | Compute | A solver, a model, a heavy backend |
| `embed` | Processing | A transformer, a validator, a rules module |
| `vector` | Datastore | A database, a cache, a file store, a config store |
| `seed` | Job | A worker, a cron job, a one-shot script |
| `ext` | External | A third-party system |

## A node

```json
{ "id": "api", "role": "orch", "map": "web.api",
  "label": "API", "tech": "FastAPI", "port": ":8080",
  "x": 26, "y": 38, "group": "service",
  "modes": ["prod"],
  "by_mode": { "dev": { "label": "CLI", "tech": "click", "port": "local process" } } }
```

- `id`: snake_case, unique; steps name it in `from` and `to`. Not a word
  that Mermaid reads as syntax, such as `end`, `class`, `note`, `loop`,
  `box`, `actor` or `title`; `architecture validate` names it.
- `map`: the node's component on the project's maps. On the draw.io file:
  a cell id, else the cell's label or the first line of its label. On the
  Mermaid file: a node id, else its label. One string serves both files;
  `{ "drawio": "web.api", "mermaid": "api" }` names one each. Absent: the
  node's `id`, which must then be an id on the map; labels are not tried. Two nodes cannot name one component, and a box of the map
  is not a component.
- `label`, `tech`, `port`: one line each, about 20 characters. `tech` can
  take two lines. The right pane and the offline drawing show them; on the
  map, the component keeps the text the project gave it.
- `modes`: the modes the node is visible in. Absent: every mode.
- `by_mode`: per mode, another `label`, `tech` or `port`.
- `x`, `y`, `group`: for `architecture draft` only, which writes a first
  map. `x` and `y` are the tile's top left corner in percent of the
  canvas (columns 2, 26, 52, 78; rows 8, 38, 70); without them the node
  takes the next free place. `group` is the tier box; a path such as
  `backend/data` nests a box in a box.

## A flow

```json
{ "id": "deliver", "name": "Deliver an event", "note": "One line under the flow name.",
  "only_mode": "dev", "mode_note": "Shown in the other modes: why the flow is absent there.",
  "steps": [ ... ] }
```

## A step

```json
{ "from": "api", "to": "queue", "color": "vector",
  "title": "Write the outbox row", "route": "INSERT INTO outbox",
  "desc": "One row per event, status <code>pending</code>. <strong>Planned:</strong> several workers.",
  "payload": "INSERT INTO outbox ...",
  "chips": ["~20ms", "idempotent"],
  "files": ["api/events.py", "store/outbox.py"],
  "by_mode": { "dev": { "payload": "...", "chips": ["..."], "files": ["..."] } },
  "say": { "desc": "One row per event, status pending." } }
```

- `color`: a role; the wire takes its color. Absent: the role of the `to`
  node.
- `desc`: inline HTML only: `<em>`, `<strong>`, `<code>`, `<kbd>`, `<br>`,
  `<a>`. Mark what the plan promises with `<strong>Planned:</strong>`.
- `payload`: a string shown as is, or an object shown as JSON.
- `chips`: two to four short facts: a latency, a limit, a count.
- `files`: the files the data passes through in this step, in order, at
  most six, relative to `files.root`. Two or more paths draw a wire in the
  Files view; one path marks the row.
- `say`: plain text that read aloud speaks in place of the `title`, the
  `desc` or both. The screen shows the written text. Use it when `speech`
  cannot fix a word: a path (`state_dir/runs/<id>/`), a unit (`10 s`), a
  route (`/v1`). The `speech` words apply to it too.

## The file tree

```json
"files": { "root": "src/webhooks",
           "context": ["api/settings.py"],
           "planned": ["worker/pool.py"],
           "roles": { "api": "orch", "store": "vector", "worker": "seed" } }
```

Every path a step or `context` names must exist under `root`, except the
`planned` ones, which must not exist yet. `roles` colors a row by its
longest matching prefix.

## Sources and output

The project's architecture files are the sources. They live in its docs
and belong to the project; `architecture_map` in `.kitchen/KITCHEN.md`
names the draw.io file, `docs/architecture.drawio` when the key is absent.
The other two have the same name with another suffix.

| File | What the loop does with it |
|---|---|
| `docs/architecture.drawio` | Reads it. The Diagram view draws one page of it (`map_page`), with the labels, colors and layout it has. Each step lights its two components and the connector between them; a connector the map draws in the other direction stands for the step when there is none in its own. What no node names stays, faded |
| `docs/architecture.mmd` | Reads it to compare it with the nodes. It feeds no view: the same map as a Mermaid flowchart, for a reader without draw.io |
| `docs/architecture.md` | Does not read it. It is the text a reader without the page uses |

The Mermaid view comes from `architecture.json`, not from a file in the
docs. `architecture render` writes every flow into one Mermaid sequence
diagram, cuts it per flow and draws each cut:

- a lifeline per component the flow names, in the order the flow first
  uses them, with the node's `label`;
- an arrow per step, in order, with the step's number and `title`;
- a dashed arrow for a step that answers an earlier one: it goes back
  along a hand-off that has no answer yet;
- a loop on one lifeline for a step with the same `from` and `to`.

The page shows the cut of the current flow and lights the arrow of the
current step and its two components. An arrow that the mode cannot play
fades.

`architecture render` writes one file: `out/architecture.html` in the
explanation folder. `kitchen init` puts `architecture/*/out/` in
`.kitchen/.gitignore`: the page is a rendering, and `architecture.json`
and the maps are what the repository keeps. `--out <path>` writes the page
to another place for one run.

`architecture validate` checks the nodes against the maps:

| Line | Meaning |
|---|---|
| `fail  map: ... does not exist` | The project has no draw.io map. Ask the person, then `architecture draft` |
| `fail  nodes[i].map: ... has no component 'X'` | The node's `map` is wrong, or the map does not show the component. For the second: ask the person before you change the map |
| `warn  flows[i].steps[j]: ... has no connector between a and b` | The step lights its two components only. Is a connector missing on the map? |
| `warn  nodes[i].map: ...mmd has no component 'X'` | The Mermaid map does not show the node's component, or the node's `map` has the wrong name for it. The page is not affected |

`architecture draft` writes the files that do not exist yet, from the
JSON: the draw.io map (a tile per node at `x`, `y`, a box per `group`, a
connector per pair of nodes that exchange a step), the Mermaid map and the
text. It never changes a file that exists, and the guard asks the person
before it runs. After the draft the files are the project's: people edit
them, and the loop only reads them.

The page embeds the sequence diagrams as pictures when `mmdc`
(mermaid-cli) is installed; without it, the Mermaid view shows the Mermaid
source of each flow.
