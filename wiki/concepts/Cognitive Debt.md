---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]"]
related: ["[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Geoffrey Litt]]", "[[Code Explainers]]", "[[Microworlds]]", "[[Human-in-the-Loop]]", "[[Simon Willison]]", "[[Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[AI Slop]]", "[[2026-07-06 Field Guide to Fable]]", "[[Finding Your Unknowns]]"]
supersedes: []
superseded_by: []
tags: [software-factories, human-oversight, cognitive-debt]
aliases: [Codebase Cognitive Debt, Understanding Debt]
---

Cognitive debt is the gap that builds up when code changes faster than the people responsible for it understand it. By analogy to technical debt, you can get away with it for a while and then get burned: you can no longer steer or contribute ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Explanation

- [[Geoffrey Litt]] credits the term to the scholar Margaret-Anne Storey and notes that [[Simon Willison]] also blogged about it. "Similarly to tech debt, you might get away with it for a little bit, but at some point you get burned if your understanding degrades" (05:23) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- The symptom in vibe coding: things go well until "you realize, wait, I've no idea what's going on. I basically can't participate anymore" (05:49) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Why it matters even when agents verify correctness: understanding is what lets a person have the next idea; each loop you review leaves you "changed" and feeds the next loop. Correctness checks can move to agents; participation cannot ([[2026-07-10 Understanding Is the New Bottleneck]]). See [[Human-in-the-Loop]].
- Thoughtworks Technology Radar Vol. 34 puts "codebase cognitive debt" in Caution, next to coding agent swarms ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

Ways to pay it down or avoid it:

- [[Code Explainers]]: an agent writes a background-first explainer of each change, ending in a quiz; Litt will not request team review until he passes it, "a speed regulator" so work moves "not just ... at the speed of correctness, but also of understanding" ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Microworlds]]: agent-built ephemeral tools (a timeline debugger, a step-through migration console) that give "a feel for the machine" ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Shared spaces where a team reads and discusses agent output together ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Armin Ronacher]] moderates his speed "to still work within [his] understanding" and has agents write a summary and an HTML page of what they did ([[2026-11-22 Build the Workshop Before the Software Factory]]).

## Related Ideas

- [[AI Slop]]: Inference: slop is low-quality output that piles up in the code; cognitive debt is the matching gap in the humans' heads. The sources do not draw this link.
- [[Software Factory]]: factories raise output per person, which is the condition under which this debt grows ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Finding Your Unknowns]]: [[Thariq Shihipar]] ends each change with an HTML report and a quiz he must pass, a practice like Litt's gate ([[2026-07-06 Field Guide to Fable]]).

## Open Questions

- Litt says humans must keep understanding how the code works ([[2026-07-10 Understanding Is the New Bottleneck]]). [[Simon Willison]], by May 2026, treats agent code like another team's internal service and inspects it only when problems appear ([[2026-10-13 Modern AI Engineering Workbook]]). Willison's view is relayed second-hand; whether he sees cognitive debt as a cost of that stance is not in the wiki.
- Margaret-Anne Storey's original text is not in raw/; her name is inferred from a misheard caption ("Margaret Stories").
