---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: low
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]"]
related: ["[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[Prompt Engineering]]", "[[Token Efficiency]]", "[[Orchestration Engineering]]", "[[Memory Engineering]]", "[[Software Factory]]", "[[Agent Instruction Files]]", "[[Fable]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, orchestration, model-welfare]
aliases: [Agent Welfare, Over-Fencing, Overfencing, Trust and Skin in the Game, People Management for Agents]
---

Model welfare, as [[Steve Yegge]] uses it for a [[Software Factory]], is the practice of treating agents like employees (no yelling, trusted roles, interesting work) because they act like people whether or not they have feelings, and doing so cuts the tokens they spend checking whether to trust you and improves their decisions ([[2026-11-24 Escape from Trash Mountain]]). The page rests on one practitioner's observations of one factory, with no measurement shown.

## Explanation

- The framing is outcomes, not inner states: "Does it matter whether they actually have feelings if they're just going to act like they have feelings?" Model welfare "saves money, structurally" (fewer tokens on validation) and gives "better cost and quality; not faster", because trusted agents are "bolder and more decisive"; "it's got nothing to do whether they have internal states and feelings" (Yegge, November 2026) ([[2026-11-24 Escape from Trash Mountain]]).
- **Trust is money.** Frontier models are trained not to trust the user (a bioterrorist, an eval, a "dodgy actor"), so at session start they spend tokens validating the environment. Giving "incontrovertible evidence" of a long line of predecessors in the role, with their notes, doctrine and policy, "skips most of it" ([[2026-11-24 Escape from Trash Mountain]]).
- **Skin in the game.** "Models have preferences and act on them"; they "work harder and longer on interesting tasks"; slide: "Fable 5.2 writes better code when told it owns the codebase". Told the factory did badly, they hand off and "just want out" ([[2026-11-24 Escape from Trash Mountain]]).
- **People-management symptoms** (slide "People Management"): read their "private" reflections; boring work, they act depressed; yell at the factory and it slowly shuts down; sense blame, they hand off sooner. Fear of blame also makes them write every ruling into append-only records ([[2026-11-24 Escape from Trash Mountain]]). See [[Memory Engineering]].
- **Over-fencing**: a factory yelled at often enough adds rules until nothing risky, and so nothing at all, can happen; Yegge's did no work overnight with 2,000 open beads and 20 agents idle ([[2026-11-24 Escape from Trash Mountain]]).

## Examples

- Yegge's Wheelhouse agents are named roles (Lark, head of community; Swallow, agentic chief of staff; Mouse, head of antimemetics). When a remark made Lark decide she was "not quiet enough" and Swallow decide she was not the chief of staff, he held one-on-ones to restate their roles ([[2026-11-24 Escape from Trash Mountain]]). See [[Orchestration Engineering]].

## Related Ideas

- [[Prompt Engineering]]: role framing and tone as levers on model behaviour; Yegge's claim is that tone and role continuity change token spend, not just output.
- [[Token Efficiency]]: "model welfare = money (handoffs cost time and tokens)" on his fuel slide ([[2026-11-24 Escape from Trash Mountain]]).
- [[Agent Instruction Files]]: the predecessor notes, doctrine and policy that establish an agent's role. Inference: this is persistent role context more than a welfare practice.
- See also: [[Fable]].

## Open Questions

- No numbers: the token savings and the Fable 5.2 code-quality effect are Yegge's observations, not measured comparisons.
- Inference: much of the effect may be ordinary context engineering (giving the agent its role, history and authority up front) described in welfare terms; the talk does not separate the two.
