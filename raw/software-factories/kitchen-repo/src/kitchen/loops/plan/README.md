# Plan the work

Planning happens on a `plan/<slug>` branch, which `plan init` creates. There
the guard lets agents write only `.kitchen/`, the ontology and `docs/adr/`:
plan, don't build. Three ways in, one `plan.json` out:

- fits one session: ask the agent to grill you (`grill-with-docs`), then to
  write the plan (`to-spec`);
- too big for one session: `pathfinder` charts a map of path nodes
  (grilling, research, prototype, task) and resolves one per session; when
  the map is clear, `to-spec` writes the plan next to it;
- already decided: `to-spec` alone.

```bash
plan init DEMO-7 --title "Retry failed webhook deliveries"   # or --map for pathfinder
plan validate            # criteria tied to test seams, risk scored, map names, ontology words, map clear
plan render --open       # .kitchen/plans/DEMO-7/plan.html
plan approve             # your decision: records the hash of what you read; asks you when an agent runs it
plan status              # approved, stale (edited since) or unapproved
plan publish             # merges the approved plan/DEMO-7 into develop and pushes it; asks you first

plan map [--json]        # the pathfinder map: decisions so far, open, claimed, blocked, not yet specified
plan nodes [--all]       # open nodes you can take now; --all with every state
plan node new|claim|close|out-of-scope
```

`kitchen setup` also installs a map view in each TUI. In Hermes the graph sits
in the right pane, which opens by itself when a map in the session's checkout
changes (or with `/map-pane`); with one worktree per session, only the session
running pathfinder sees it. In OpenCode it sits in the session sidebar
once the session has run pathfinder (the skill, or a `plan map`, `plan nodes`
or `plan node` command), listed in the `tui.json` of kitchen's OpenCode config. In both, clicking a node opens its
card, and `/map` opens the same view as an overlay driven by the keyboard
(arrows move, enter reads, tab switches to a list). Under the map's name the
header shows the plan's status: `plan: unapproved`, `plan: stale — changed
after approval`, or `plan: approved`, with `Jira tickets` once `jira.json`
names issues and `published` once develop (or `origin/develop`) holds the
same approval. The view follows the map
file as nodes change; OpenCode needs a restart only when the plugin itself
is updated.

`plan validate` also warns, never fails, on the plan's writing: a title
over 8 words or not started with a verb, a sentence over 25 words, and
likely passive voice. The `jira create` dry run shows the same warnings
under the issue tree. The `writing` skill holds the full rules, after
ASD-STE100 Simplified Technical English, for every text kitchen keeps (Jira,
plans, maps, ADRs, commits, MRs, reports, explanations), and the
basics for chat with the person.

The guard asks you when an agent runs `plan approve`, and blocks agents
in a guarded role and writes to `approval.json`, so approval is
always a person's. The skills are adapted
from Matt Pocock's `grilling`, `domain-modeling`, `grill-with-docs`,
`to-spec`, `pathfinder`, `research` and `prototype` (MIT, notice in
`src/kitchen/shared_skills/LICENSE-mattpocock-skills`).
