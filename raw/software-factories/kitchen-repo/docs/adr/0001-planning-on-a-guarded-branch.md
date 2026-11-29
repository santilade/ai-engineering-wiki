# Planning happens on a guarded branch

All planning (grill-with-docs, pathfinder, to-spec) runs on a `plan/<slug>` branch, where the guard blocks writes outside `.kitchen/`, `docs/ontology.md` and `docs/adr/`. An agent may merge the branch into develop only when `plan status` reports the plan approved. The rule depends on the branch name and the path alone, so an agent cannot grant itself an exception by editing a note it owns.

## Considered options

- A written rule in the skill or the map's notes: agents are reported to override it by writing their own exemption into those notes.
- Reading claimed path nodes in the guard: ties the guard to map state instead of to the session's branch.
