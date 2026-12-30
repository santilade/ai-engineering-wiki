---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-09-48.jpg]]"]
related: ["[[Agent Skills]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Addy Osmani Agent Skills]]", "[[pstack]]", "[[Superpowers]]", "[[Claude Code]]", "[[Anti-Rationalization Tables]]", "[[Retrospective Loop]]", "[[Factory Benchmarks]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Code Review Agents]]", "[[Test-Driven Development]]", "[[Skill Libraries Compared]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Trust Ladder]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[WorkOS]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, evaluation-engineering, skill-evals]
aliases: [Skill Evaluation, Trigger Evals, Plugin Evals, Blinded Evals]
---

Skill evals test whether an [[Agent Skills|agent skill]] triggers on the right prompts, stays out of the way on the wrong ones, and changes the agent's behaviour as promised. Sources treat a skill change as an experiment: compare runs with and without the skill, repeat runs, and grade what the skill adds ([[2026-11-23 Addy Osmani Agent Skills Repo]]) ([[2026-10-13 Modern AI Engineering Workbook]]).

## Explanation

### Three tiers (Addy Osmani's agent-skills)

- Tier 1, structural: frontmatter, names, sections, line budget, links, command parity, versions; runs in CI at no token cost ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Tier 2, trigger and routing: stemmed TF-IDF over descriptions; positive prompts must rank the skill in the top k, negative prompts must not; runs in CI at no token cost. It catches the two common trigger bugs (description missing the user's words; description so broad it outranks the right skill), and a failure usually means "fix the description, not the eval" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Tier 3, behavioural: headless Claude runs graded against `expectations[]`, on demand, in a throwaway git repo with real fixtures; kinds `execution` and `dialogue`; pressure cases test time, sunk-cost and authority pressure ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Minimum per skill: 3 positive triggers, 2 negative (each with an `owner` skill that must outrank), 1 behavioural eval; CI floor of 95% rank-1, "never lower it to make a regression pass"; collision error at 75% or more, warning at 50% ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Write trigger prompts in real users' words; copying the description is "gaming the eval" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Record once, regrade a changed rubric (`--record`/`--regrade`, SHA-256 digest, result labelled historical); rejected changes go to an append-only ledger ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Each skill ships an eval file and CI fails when a description stops routing correctly ([[2026-11-18 Agent Skills Philosophies and Tips]]).

### Blinded evals (pstack)

- [[pstack]]'s Eval playbook is built against the observer effect: candidates never see words like eval, test, judge, rubric, score or benchmark; prompts look like organic user requests; candidates do not know others exist; one judge on another model family sees only sanitized labels ([[2026-11-26 pstack Repository Snapshot]]).
- Chain-following is graded from the files each candidate actually opened in its transcript, not from self-report ([[2026-11-26 pstack Repository Snapshot]]).
- "A fix written from one bad session tends to overfit that session, and over many edits the skill drifts. The eval catches the drift" ([[2026-11-26 pstack Repository Snapshot]]).
- "If you disagree with the judge, suspect the rubric before you suspect your judgment"; check whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters ([[2026-11-26 pstack Repository Snapshot]]).

### Methods compiled in the workbook

- With/without A/B: 2-3 realistic prompts in `evals/evals.json`, clean context, assertions added after the first run; `benchmark.json` with pass rate, time and tokens; a skill passes on a positive difference after removing assertions that pass in both arms ([[2026-10-13 Modern AI Engineering Workbook]]).
- Trigger eval: about 20 labelled queries (8-10 should trigger, 8-10 near misses), 3 runs each, 60/40 train/validation split; detect the `Skill` tool call from `claude -p ... --output-format json`; pass if should-trigger rate is above 0.5 and should-not rate below 0.5 on validation ([[2026-10-13 Modern AI Engineering Workbook]]).
- `claude plugin eval` (Claude Code v2.1.269+): cases with `prompt.md`, graders and `case.yaml`; graders `regex`, `tool_used`, `tool_order`, `file_exists`, `llm`, `baseline`; three runs per arm; `--ablation with-without`; `--max-cost-usd` ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Superpowers]] pressure scenarios for discipline skills: 3+ pressures (time, sunk cost, authority), forced A/B/C choices, 5+ repetitions, a no-guidance control that must show the failure ([[2026-10-13 Modern AI Engineering Workbook]]).
- Usage data: `/skill-doctor`, `claude plugin details`, `/context`, OpenTelemetry `skill_activated`; prune never-invoked skills ([[2026-10-13 Modern AI Engineering Workbook]]).
- The skill-creator `evals.json` and `claude plugin eval` formats are not interchangeable; re-run baselines when models change; calibrate any judge on human labels ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[poteto]]'s cost argument: to know whether a rule, skill or AGENTS.md helps, hurts or does nothing, run evals (for example [[LLM-as-Judge]] scoring transcripts against a rubric) for every model you use, and again when a new model comes out; this is why prose sits near the expensive bottom of the [[Trust Ladder]] ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Examples

- Findings in Addy Osmani's repo: invocation is stochastic; the model skips skills when it thinks it can do the job itself, especially with pasted code; describing what the skill adds did not help, but clauses such as "even when pasted inline" and "may look obvious/quick" did; longer clauses can hurt routing elsewhere; descriptions can shape replies without invocation; the router changes across CLI versions, so pin the model and record the CLI version ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Measured gains (claude-opus-5-5): review 7/27 to 21/27 and 3/12 to 12/12; TDD 6/24 to 19/24, then 1/12 on CLI 2.1.312, then 6/6 with a new clause; simplify 0/9 to 8/9; debugging 0/3 to 9/9; adjacent must-not-fire cases stayed at 0 ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Claude Code plugin evals compare with and without the plugin; each "fires" case has a "stays quiet" partner; a skill-fired grader is excluded from the score ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Nick Nisi]] ([[WorkOS]]): with-and-without runs showed one docs-generated skill dropping a task from 97% to 77% correct; "I only knew about that because I was measuring it." He used a Claude evals skill that runs both arms and renders an HTML side-by-side report (probably skill-creator; not named). His slide rule: "A/B test it. Run with and without. If you can't show a delta, you might be adding noise." ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]])

![[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-09-48.jpg]]

## Related Ideas

- [[Evaluation Engineering]]: skill evals apply its methods (baselines, repeated trials, judge calibration) to one skill change ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[LLM-as-Judge]]: pstack uses a judge from another model family; the workbook says to calibrate judges on human labels ([[2026-11-26 pstack Repository Snapshot]]) ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Retrospective Loop]]: fixes mined from bad sessions can overfit; evals catch drift ([[2026-11-26 pstack Repository Snapshot]]).
- [[Factory Benchmarks]]: Inference: skill evals are the per-skill case of replaying tasks while changing one thing.

## Open Questions

- Different pass bars: Addy's CI floor is 95% rank-1 on a static TF-IDF router ([[2026-11-23 Addy Osmani Agent Skills Repo]]), while the workbook's trigger eval passes at a should-trigger rate above 0.5 on live runs ([[2026-10-13 Modern AI Engineering Workbook]]). They measure different things (a proxy router vs the real model), and no source compares them.
- Evals depend on CLI and model versions: one TDD skill fell from 19/24 to 1/12 after a CLI update ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
