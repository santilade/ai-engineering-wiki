---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-14-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-13-16.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]"]
related: ["[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Taste]]", "[[Cognitive Debt]]", "[[Product Engineer]]", "[[Agent Verification]]", "[[Software Factory]]", "[[Theory of Constraints]]", "[[2026-09-30 The Death of the Code Review]]", "[[Laurie Voss]]", "[[Michelin Kitchen]]", "[[poteto]]", "[[Dark Factory]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Loop Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, careers, human-oversight, accountability]
aliases: [Accountability, Own the Verdict, Human Verdict, HumanVerdict, Explain It or Don't Ship It, Agency Ladder, High Agency, Signature]
---

Answerability, in [[Addy Osmani]]'s framing, is being able to stand behind a production decision: someone understood the work, inspected the evidence, accepted the risk and carries the consequences. He argues it is what stays human as agents take over execution, and what lets an agent-driven system scale ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).

## Explanation

### Verdict, evidence, responsibility

- The engineer of the future "will choose what is worth doing, then own the evidence, understanding and verdict" for work agents increasingly do. A verdict is a production decision: ship, block, redirect, or accept the risk. "Quality produces evidence. A verdict assigns responsibility", and answerability is what lets you stand behind the verdict ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- With AI-assisted code now normal (42% of committed code per a Sonar survey cited on a slide), answerability "stops being this philosophical [word]. It becomes an engineering requirement" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- The questions an organization must answer for a change: did a model touch this file, what constraints guided it, what evidence was produced, what risk was accepted, who owned the result. A slide (GitLab research, June 2026) concludes that "provenance, intent, and ownership need a first-class interface" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).

### Execution is not responsibility

- "The agent can choose. Only people inherit consequences." Agents can choose, route, merge, escalate and act inside policy, and often should; but "the agent can follow your runbook, but it can't inherit the consequences". After a failure the questions are who understood the policy, who accepted the risk, who owns the blast radius ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- The better strategic question is not "what can the agent do" but "what can only a human be answerable for": decisions that need context, risk acceptance and responsibility after shipping ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- "Accountability is not what remains after agents get good. It's what lets the rest of the whole system scale" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).

### The signature outlasts the edge

- "The half life of an edge is a release. The half life of a signature is a career." Capabilities (speed, recall, verification, even taste) decay as models improve; a signature, the name of the person, team or institution behind the work, does not. "Skills can earn leverage, accountability can turn leverage into trust" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Taste]].

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-13-16.jpg]]

### The boundary is evidence

- Agents run the inner loop (investigate, implement, test, report) and return evidence: diffs, tests, logs, rationale, traces, screenshots. Engineers own the outer loop: decide whether it was worth doing, verify the evidence is enough, approve or redirect, own the consequence. "The inner loop is capability. The outer loop is accountability." ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Inner Loop and Outer Loop]].
- "The boundary is not human looks at AI output. The boundary is evidence and responsibility" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).

### Explain it or don't ship it

- The operating rule: "Explain it or don't ship it. You cannot answer for what you cannot understand." Not every line must be read, but someone must understand the work well enough to defend it, like the named owners in an OWNERS file for a subdirectory ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Cognitive Debt]].

### High agency and the agency ladder

- High agency is "actively taking ownership of your outcomes": knowing when to delegate, inspect, stop and put your name on the result; "ownership with judgment attached", not doing everything yourself ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- The agency ladder ("how much of the problem do you own?"), least to most: Flag, Execute, Diagnose, Propose, Recommend ("live here from day one"), Resolve ("earn your way up to here"), Discern ("Found it, not worth fixing. Moving on": "knowing what NOT to do"). When agents make more paths possible, agency means choosing which deserve your ownership and attention ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-14-38.jpg]]

## Examples

- [[Laurie Voss]] (World's Fair 2026): the human checkpoint survives "wherever someone has to put their name on the result", next to cases where correctness is not cheaply checkable or the blast radius is large ([[2026-09-30 The Death of the Code Review]]). Inference: the same idea as Osmani's signature.
- [[Michelin Kitchen]]: [[poteto]]'s metaphor keeps "the chef's name on the plate" ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: a signature in Osmani's sense.
- Osmani (October 2026) on labeling agent-written PRs: at Anthropic "we don't really mind so much if Claude is ... labeled" as the author, because the focus is outcomes, but the owner of the change is still labeled: "I might have kicked off a [Claude] run to complete a piece of work, but I'm still on the hook. If something goes wrong, I have to go and fix it." Manish Kapur ([[Sonar]]) adds auditability for financial customers: "we are at the end of the day still accountable" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).

## Related Ideas

- [[Human-in-the-Loop]]: answerability is the reason given for where the human checkpoint sits, not an approval step per tool call.
- [[Agent Verification]]: the evidence an agent returns is what the verdict is made on.
- [[Product Engineer]]: Osmani's stricter "engineer" (reasons about systems, defends trade-offs, manages risk, is reached when things break) sits next to Voss's product engineer who defines "good" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]; [[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- [[Theory of Constraints]]: Osmani expects the bottleneck to move to "should this exist and can we answer for it" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- See also: [[Loop Engineering]].

## Open Questions

- Osmani requires a human verdict before production ("lights off fails here") ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]); [[Dark Factory]] practitioners let agents merge their own PRs in parts of the system ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: they may meet if a person answers for the merge policy rather than each merge, which Osmani allows when he says agents "can merge ... operate inside policy".
- Only one source so far defines the term; whether "HumanVerdict" names a product or spec is unknown ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
