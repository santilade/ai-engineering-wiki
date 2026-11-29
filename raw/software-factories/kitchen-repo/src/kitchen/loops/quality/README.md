# Quality loop

`quality` keeps the mechanical steps of the quality loop; three skills do
the judgement, each only when you ask for it:

- `retro`: names lessons in the quality signals (`quality signals`,
  `quality lesson`) and in what Honcho concluded about you as Hermes
  worked (`quality inbox`, each lead confirmed in its session first),
  writes the proposals file (`quality retro`) with the highest guardrail
  level that works per lesson seen twice; you mark each accept, later or
  reject, `quality retro apply` opens the tech-debt issues and `quality
  inbox --drop` clears the leads you acted on from Honcho.
- `architecture-survey`: `quality survey` measures, the agent adds judged
  architecture findings, `quality survey render` draws the ranked page, and
  you run the copied `quality survey approve`. Render shows the findings
  that are new and those that went away since the survey before it. On a
  project without a
  patterns record it drafts `.kitchen/patterns.md` for your review in an MR.
  The survey leaves out fixture folders (`tests/fixtures/**`,
  `**/fixtures/**`), eval cases' repositories (`eval/cases/**/repo/**`)
  and the globs in KITCHEN.md `survey_exclude`.
- `tech-debt-intake`: `quality intake` groups the open tech-debt issues
  and re-checks each one's evidence (here, moved or gone in the code); a
  group you pick becomes a plan whose slices close them, including a
  pattern switch (an ADR, one migration plan, a last slice that adds the
  guardrail and removes the old entry). Debt is fixed only in those slices.
  `quality issues` lists the tech-debt issues with number, state, key and
  URL, read-only.

`to-spec` checks a plan's design against the patterns record (`quality
patterns --list`) before writing its decisions. Signals are captured
quietly by `mr push` and the guard's grants in the signal journal. After a
kitchen upgrade, `kitchen doctor` names new breaks and `quality
grandfathered write` records them as grandfathered breaks.
