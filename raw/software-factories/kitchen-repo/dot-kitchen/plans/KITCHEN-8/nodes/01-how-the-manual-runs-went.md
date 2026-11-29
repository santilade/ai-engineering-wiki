---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Hand-run: 16 hand-written briefs repeating standing rules, waves by blockers, --no-ff\
  \ merges with keep-both conflicts in command registries, stale GitNexus, cwd and\
  \ timeout problems, 4-11 unplanned decisions per slice; script takes the mechanics,\
  \ judgement stays for slicing, slice briefs and triaging doubts"
---
# How the manual runs went

## Question

What did the hand-run coordinator flow for KITCHEN-6 and KITCHEN-7 actually do per slice (briefs, waves, merges, conflicts, failures, follow-ups), and what must a script take over from it?

## Answer

One Claude session did the coordinator's job by hand. It sliced each plan into a table in the coordinator log, since neither `plan.json` held slices. It then wrote a 300 to 1,000 word brief per slice and ran each wave as background worktree subagents. After each wave it merged every branch `--no-ff`, ran the full tests and pre-commit, and resolved conflicts in the shared command registries with ad-hoc Python (KITCHEN-6: 7 slices over 4 waves plus 4 follow-ups; KITCHEN-7: 9 slices over 4 waves).
A script must take over the mechanical parts: ordering slices by their blockers, starting worktrees from a fixed repo path, adding the standing brief rules, merging, union-resolving registry conflicts, background test runs, log updates and GitNexus reindexing. Judgement was needed for the slicing, the slice-specific brief content, and acting on each implementer's "decisions the plan did not make": accept, fix the brief, check live, ask the person, or start a follow-up.
Findings: [research/01-how-the-manual-runs-went.md](../research/01-how-the-manual-runs-went.md)
