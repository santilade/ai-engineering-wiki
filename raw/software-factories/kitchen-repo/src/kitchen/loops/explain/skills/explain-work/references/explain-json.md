# explain.json, field by field

Paths are relative to the repository root. `explain symbols` and `explain
impact` write `symbols` and `impact`; you fill the rest. A slide whose data
is empty is left out of the deck. The example in the kitchen package,
`loops/explain/templates/example.explain.json`, has every field filled.

| Field | Type | Meaning |
| --- | --- | --- |
| `version` | 3 | Required. |
| `ticket`, `title`, `kind` | string | Ticket key; the change as an order; `feature`, `bugfix`, `refactor` or `chore`. |
| `context.plan_ref` | string | Required. Where the plan lives: a path (relative to the repo root, `#heading` allowed) or a URL. |
| `context.ticket_url`, `context.brief` | string | Link to the ticket; the brief as given. |
| `position.step` | string | Required. Which step of the plan this is ("step 2 of 4"). |
| `position.plan`, `.note`, `.caption` | string | Plan name; one sentence on what this step contains; caption for the Where line. |
| `position.steps`, `.current`, `.strip_caption` | string[], int, string | The plan's steps for the strip, and the index of this one. |
| `claim.what`, `.why`, `.rather_than` | string | Required. One sentence each, from the plan. |
| `checks[]` | `{label, status}` | The correctness strip: `ok`, `warn` or `fail`. |
| `orientation` | `{text, heading, parts: [{name, note}]}` | Only when the reviewer has not worked in this area. One line. |
| `architecture.touched`, `.removed` | string[] | Canonical component labels the change modified or removed. |
| `architecture.added` | `{label, parent}[]` | New components and the area they belong to. |
| `architecture.edges_added` | `{from, to, label}[]` | New interactions. |
| `architecture.steps[]` | `{components, caption}` | Reveal order, at most five components per click. Unlisted changes appear in a last step. |
| `architecture.mermaid` | string | Only without a canonical map: a small flowchart. |
| `architecture.skip`, `.caption` | string | No structural effect, with the reason; default caption. |
| `flow.mermaid` | string | A `sequenceDiagram` of the changed path. Participants are map labels. |
| `flow.steps[]` | `{messages, caption}` | Messages revealed per click, in diagram order; captions say what is new. |
| `flow.heading`, `.caption` | string | Slide heading; default caption. |
| `shapes[]` | `{name, where, caption, fields: [{name, change, note}]}` | Changed data shapes; `change` is `new`, `changed` or `removed`. |
| `tree.groups[]` | `{paths, label, note, caption}` | File groups in reveal order. `paths` are globs or folder prefixes ending in `/`. |
| `tree.notes` | `{path: note}` | Files or folders worth naming. Other files fold into one row. |
| `tree.heading`, `.caption` | string | Slide heading; the caption on the layout as a whole. |
| `symbols[]` | `{file, kind, name, change, line, summary, attention}` | Computed; you add `summary` and `attention`. |
| `mechanical_files` | glob[] | Changed files that need no summary. |
| `stops[]` | `{file, symbol, title, label, lines, steps, caption}` | Code tour, riskiest first. `lines` like `"40-46,52-55"`, at most 16 shown, at least one changed on the branch. |
| `stops[].steps[]` | `{focus, why}` | One to three. `focus` is a subset of `lines`; `why` explains the reason for those lines. |
| `evidence[]` | `{title, text, caption}` | Recorded output, shown as text. |
| `decisions[]` | `{decision, instead, why, caption}` | At most three. |
| `decisions_caption` | string | What was decided but left off the table, if worth saying. |
| `scope.covers`, `.leaves_out` | string[] | Required (`leaves_out` may be empty). |
| `scope.blast_radius`, `.not_verified` | string[] | What else it can affect; what nobody exercised. |
| `scope.door` | string | One-way or two-way, and how to undo. |
| `question.text`, `.today` | string | Required question; how the code answers it now. |
| `impact` | object | Written by `explain impact` from GitNexus. |

The canonical map is the file named by `architecture_map` in `.kitchen/KITCHEN.md`:
a draw.io file (`docs/architecture.drawio`) or a Mermaid flowchart
(`docs/architecture.drawio`). Its labels are the vocabulary for flow
participants and architecture lists. A draw.io map renders as one static
picture; a Mermaid map reveals in steps. If the project has none and the
system is not new, propose one as a separate change; never invent it inside
the explanation.
