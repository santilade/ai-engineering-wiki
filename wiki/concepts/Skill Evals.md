---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]"]
related: ["[[Agent Skills]]", "[[Agent Evaluation]]", "[[Factory Benchmarks]]", "[[Anti-Rationalization Tables]]", "[[Code Review Agents]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Claude Code]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Hermes]]", "[[Retrospective Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, evaluation, testing]
aliases: [Skill Evaluation, Trigger Evals, Routing Evals]
---
Skill evals test agent skills the way code is tested: that a skill is well-formed, that it fires on the right prompts and not on others, and that it changes the agent's behaviour as promised. [[Addy Osmani Agent Skills]] has the fullest scheme (three tiers, with the cheap ones in CI); [[pstack]] tests skill edits with a blinded eval playbook ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]], [[2026-11-26 pstack Repo#The 22 playbooks]]).

## Explanation

### Osmani's three tiers

| Tier | What it checks | Where it runs |
| --- | --- | --- |
| 1 Structural | Frontmatter, sections, line budget, links, command parity, manifest versions | CI, free |
| 2 Trigger and routing | Stemmed TF-IDF over descriptions: positive prompts rank their skill in the top k, negatives rank their named owner higher, descriptions must not collide (error at 75% similarity); rank-1 floor 95% | CI, free |
| 3 Behavioural | Headless `claude` in a throwaway git repo with fixtures; an LLM grader checks the trace against `expectations[]` | On demand, costs tokens |

([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Measuring skills]])

- Each skill needs at least 3 positive triggers, 2 negative triggers with an owner, and 1 behavioural eval; discipline skills also get pressure cases (time, sunk cost, authority) ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]). See [[Anti-Rationalization Tables]].
- "Never lower [the floor] to make a regression pass" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Measuring skills]]).
- Record once, regrade later: traces are stored with a SHA-256 digest and regraded against a changed rubric, which removes generation variance ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- Grade what the skill adds (a typed commit subject with a why-body, a failing test before the fix), not plain equivalence ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- An append-only ledger records skill changes rejected on eval evidence ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- Prior art: Tier 3 reuses the `evals.json` schema of Anthropic's skill-creator and the headless `claude -p` pattern of [[Superpowers]]; Tier 2 is the pack's own addition ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).

### What the evals found

- The model skips a skill when it thinks "I can just do this myself", most when code is pasted inline. One clause saying the skill applies "even when the diff is pasted inline" moved code-review firing from 7/27 to 21/27 ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Measuring skills]]).
- Firing is stochastic and the router changes between [[Claude Code]] CLI versions, so pin the model and record the CLI version with each number. "Firing is not adherence" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Measuring skills]]).
- `claude plugin eval` scores each case with and without the plugin (a delta) ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).

## Examples

- [[pstack]]: skill edits are tested with a blinded Eval playbook against the observer effect and overfitting to one session; the judge runs on a different model family and sees outputs only by sanitized label ([[2026-11-26 pstack Repo#The 22 playbooks]]).
- pstack: do not edit a skill mid-task; fix it in its own PR and eval the change ([[2026-11-26 pstack Repo#Self-improvement]]).
- [[Matt Pocock Skills]] has no in-repo evals, per Osmani's comparison doc ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- Before evals, poteto spent hours writing skills that could not be measured ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]).
- Factory POC design (2026-11-14): a factory change, including a skill change, needs a benchmark result before the merge, and a benchmark task is one frozen past run ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]). The kitchen POC's retro skill has no replay scoring ([[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]).
- The vault owner's [[Claude Code]] skill that reviews [[Hermes]] kitchen sessions passed 96% of checks against 70% without the skill (3 cases, 1 run each, 2026-11-03) (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code Skill Reviews Hermes Sessions]]).

## Related Ideas

- [[Agent Evaluation]] and [[Factory Benchmarks]]: the same replay-and-grade idea at the level of whole runs and loops.
- [[Agent Skills]]: what is being tested.

## Open Questions

- The TDD skill's firing drop between CLI versions is "6/6 then 1/12" in the philosophies digest and "6/6 to 1/6" in the repo snapshot ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Measuring skills]], [[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- The repo snapshot holds markdown only: the eval case JSON and scripts were not available, so the Tier 2 ranker is unverified. The eval numbers also depend on the model and CLI version ([[2026-11-23 Addy Osmani Agent Skills Repo#Open Questions]]).
