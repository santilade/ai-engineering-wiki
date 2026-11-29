# Flow design patterns

How to choose the flows, and how to lay out the nodes of a first map.
Adapted from the architecture-diagram skill's reference.

The layout rules (columns, rows, tiers) apply when the project has no map
and `architecture draft` writes the first one from `x`, `y` and `group`. A
project that has a map keeps its own layout; the page draws that.

## Place nodes by the direction of the data

The reader's eye follows a request from left to right. A wire that runs
right to left is a response. A request that runs right to left means a node
is misplaced.

| Column | `x` | Who sits there |
| --- | --- | --- |
| Entry | 2 | The caller: user, browser, client system, webhook source |
| Edge | 26 | The API, the gateway, the CLI, the adapters |
| Core | 52 | The hub, the stores, the broker |
| Right edge | 78 | The solver, the model, the workers, third-party systems |

| Row | `y` | Who sits there |
| --- | --- | --- |
| Upper | 8 | Rare or one-shot nodes, a second store |
| Mainline | 38 | The happy path |
| Lower | 70 | A terminal store, an external system |

Rules that keep the page readable:

- Four columns by three rows is twelve nodes, the limit. More: split the
  system into two explanations.
- Two nodes that exchange a step sit next to each other: same row, or one
  row apart in one column, or one diagonal step. Two rows apart in one
  column, the wire runs under the tile between them.
- Keep `label`, `tech` and `port` to about 20 characters per line.
- One-shot jobs (seed, migration, cron) go in a corner. When the flow is
  the job itself, the job is the protagonist; place it where that flow
  reads well.
- Two nodes with the same role differ by label and row: the source of
  truth lower, the cache higher.

## Group nodes into tiers

Nodes that form one tier or one subsystem share a `group`; the page draws
one labeled box behind them.

- Group by tier or subsystem, not by team or technology: client, adapters,
  core, storage.
- Members sit next to each other in one column or one row. A node inside
  the box that is not a member makes the box lie; the page's self-check
  reports it.
- Nest with a path: `backend/data` draws a `data` box inside a `backend`
  box. Two levels is the limit.
- The hub goes in the middle column, so wires radiate instead of crossing.
- Externals stay at the edge, outside the tiers, with the `ext` role.
- A box is visual only. Wires connect nodes.
- Without a `role` in `groups`, the box takes the role most members have.
- One node needs no box.

## Choose the flows

A flow is a scenario the reader can name after what the caller wants, with a start and an
end. A sub-step ("Validate the token") is a step. The same shape with
another parameter is the same flow, or a mode.

Most systems have a subset of: the happy path; the fallback or baseline;
the read flows; the write flows; an ingest or refresh; a one-shot
bootstrap; an auth flow; a cancel or an undo. Pick three to six that
together explain how the system works. Eight flows that overlap are too
many.

Name a flow `<Verb noun> (METHOD /route)`: "Submit (POST /v1/optimizations)",
"Refresh a map". A topic ("Delivery") is not a name.

## Design the steps

- A step is a hand-off between two nodes. Internal work with no hand-off
  is a step from a node to itself only when the reader needs it.
- Three to ten steps. Fewer than three is a note; more than ten is two
  flows.
- A round trip is two steps: the request and the answer.
- The `title` names what happens ("A lane claims the next row"). The
  `desc` says what moves and why it matters, in two to four sentences. Say
  what the reader cannot see on the wire: the lock, the retry schedule,
  the limit.
- The `payload` is real: a request, a row, a call, shortened with `…`.
  Never a placeholder.
- Chips hold the numbers: a latency, a limit, a count, a retry schedule.

## Modes

Good mode pairs change the same system's shape: production and
development; API and CLI; cloud and on-premises. A bad mode is a feature
flag, a tenant or a release version. One mode is no choice. A flow that
exists in one mode only sets `only_mode`; its `mode_note` tells the others
what replaces it. A node that exists in one mode only lists it in `modes`.

## Read aloud

The voice gets acronyms, product names and status codes wrong. Listen to one
flow and add each wrong word to `speech`. Identifiers need no entry.

## Audience

For a reviewer: real routes, real rows, the limits in chips. For a person
outside the team: fewer chips, plainer `desc`, the same flows. For a
planning session: the planned steps marked, the current behaviour named in
the `desc` ("today one worker thread").
