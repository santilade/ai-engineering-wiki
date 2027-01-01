---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]", "[[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]", "[[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]", "[[raw/software-factories/ai-engineer/2026-11-09-i-let-agents-refactor-my-codebase-for-3-weeks-then-i-read-th]]", "[[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]", "[[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]"]
related: ["[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Geoffrey Litt]]", "[[Code Explainers]]", "[[Human-in-the-Loop]]", "[[Simon Willison]]", "[[Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[AI Slop]]", "[[2026-07-06 Field Guide to Fable]]", "[[Finding Your Unknowns]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Answerability]]", "[[Long-Running Agents]]", "[[2026-04-26 Collaborative AI Engineering]]", "[[GitHub Ace]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[2026-05-27 Comprehend First Code Later]]", "[[2026-12-04 Fighting Slop Aviator]]", "[[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]", "[[2026-04-18 The Friction Is Your Judgment]]", "[[2026-08-09 Velocity Sickness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, human-oversight, cognitive-debt, enterprise]
aliases: [Codebase Cognitive Debt, Understanding Debt]
---

Cognitive debt is the gap that builds up when code changes faster than the people responsible for it understand it. By analogy to technical debt, you can get away with it for a while and then get burned: you can no longer steer or contribute ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Explanation

- [[Geoffrey Litt]] credits the term to the scholar Margaret-Anne Storey and notes that [[Simon Willison]] also blogged about it. "Similarly to tech debt, you might get away with it for a little bit, but at some point you get burned if your understanding degrades" (05:23) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- The symptom in vibe coding: things go well until "you realize, wait, I've no idea what's going on. I basically can't participate anymore" (05:49) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Why it matters even when agents verify correctness: understanding is what lets a person have the next idea; each loop you review leaves you "changed" and feeds the next loop. Correctness checks can move to agents; participation cannot ([[2026-07-10 Understanding Is the New Bottleneck]]). See [[Human-in-the-Loop]].
- [[Addy Osmani]] (World's Fair, July 2026) defines it on a slide as "the erosion of your understanding and memory around how to solve problems", felt the more you defer to AI; for code, "the gap between how much code exists in your repo and how much any human on your team genuinely understands". A build can pass and a PR merge while the team loses the ability to explain what it ships. Slide figure: "17% lower comprehension when you learn through AI-generated code, 50% vs 67%. Anthropic, 52 engineers" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- Osmani ties it to delegation depth: a 30-second run is an interaction, an hour or day-long task is a work stream in which "the human [can] lose the thread", so review "has to become a whole control system" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Long-Running Agents]].
- Thoughtworks Technology Radar Vol. 34 puts "codebase cognitive debt" in Caution, next to coding agent swarms ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

Ways to pay it down or avoid it:

- [[Code Explainers]]: an agent writes a background-first explainer of each change, ending in a quiz; Litt will not request team review until he passes it, "a speed regulator" so work moves "not just ... at the speed of correctness, but also of understanding" ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Code Explainers#Microworlds|Microworlds]]: agent-built ephemeral tools (a timeline debugger, a step-through migration console) that give "a feel for the machine" ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Shared spaces where a team reads and discusses agent output together ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Armin Ronacher]] moderates his speed "to still work within [his] understanding" and has agents write a summary and an HTML page of what they did ([[2026-11-22 Build the Workshop Before the Software Factory]]).

- Osmani's rule "Explain it or don't ship it. You cannot answer for what you cannot understand": someone must understand the work well enough to defend it, without typing or reading every line ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Answerability]].
- Keeping up with the team ([[Maggie Appleton]], April 2026): co-workers "are now shipping five features a day instead of half of one", so following their work is "one of the biggest challenges of agentic development". [[GitHub Ace]]'s answer is agent-written summaries: a per-session summary block and a "Team pulse" of each co-worker's recent work ([[2026-04-26 Collaborative AI Engineering]]). Inference: a team-level form of the debt, about colleagues' changes rather than one's own code.
- Comprehension first (Priscila Andre de Oliveira, Sentry, May 2026): of 116 of her own Claude Code sessions, Claude classified 67% as comprehension and 2% as code generation; in a 15-year-old codebase with about 100 merged PRs a day she treats understanding as a daily practice and quotes [[Armin Ronacher]]: "When more and more people tell me they no longer know what code is in their own codebase, I feel like something is very wrong here" ([[2026-05-27 Comprehend First Code Later]]).
- Review as knowledge sharing (Ankit Jain, Aviator, Nov 2026): a 2013 Microsoft study found 44% of developers review to find bugs but only 14% of comments are about bugs; the rest builds mental models. With review moved to decisions and evidence, the team must "maintain your understanding of the system" or build up "context debt" ([[2026-12-04 Fighting Slop Aviator]]).
- The L–Z spectrum (Keiji Kanazawa's slide, July 2026): Ryan Lopopolo's "Code is a liability. Be a token billionaire" vs Mario Zechner's "Slow the *** down. Read every line of critical code". Kanazawa read his agent-refactored code after three weeks and found "skills" with no SKILL.md, an "agent" that was a deterministic workflow, and tests on production inference, a design "that I undoubtedly approved"; he still chose not to read most code and to own goals and rubrics instead ([[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-i-let-agents-refactor-my-codebase-for-3-weeks-then-i-read-th/00-00-34.jpg]]
- Debt in days (Earendil, April 2026): "with agents, you can accumulate in days the debt that used to take months"; once your understanding drops, cleanup gets harder and the real state of the codebase is hard to judge; Poncela Cubeiro found code she had committed with the agent that failed in production ([[2026-04-18 The Friction Is Your Judgment]]).
- "Declaring agent bankruptcy": after a day with a dozen agent terminals, the next morning is "walking into just a room of strangers", so engineers discard the sessions and redo the work; letting agents make critical decisions means ceding ownership of the code. Dailey's fix keeps the state in a doc so "you just read the doc" to rebuild context ([[2026-08-09 Velocity Sickness]]).

## Related Ideas

- Cognitive surrender: Osmani's second risk, "when you blindly accept what AI gives you and stop critical thinking". Delegation asks for evidence you can judge; surrender makes the AI's answer yours before you form an opinion. Slide: "73% accepted the wrong answer when the AI was wrong, and felt more sure. Wharton, 1,372 people"; the failure mode is "borrowed confidence" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- [[AI Slop]]: Inference: slop is low-quality output that piles up in the code; cognitive debt is the matching gap in the humans' heads. The sources do not draw this link.
- [[Software Factory]]: factories raise output per person, which is the condition under which this debt grows ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Finding Your Unknowns]]: [[Thariq Shihipar]] ends each change with an HTML report and a quiz he must pass, a practice like Litt's gate ([[2026-07-06 Field Guide to Fable]]).

## Open Questions

- Litt says humans must keep understanding how the code works ([[2026-07-10 Understanding Is the New Bottleneck]]). [[Simon Willison]], by May 2026, treats agent code like another team's internal service and inspects it only when problems appear ([[2026-10-13 Modern AI Engineering Workbook]]). Willison's view is relayed second-hand; whether he sees cognitive debt as a cost of that stance is not in the wiki.
- Two scopes: Litt's debt is a team's understanding of its code falling behind the code ([[2026-07-10 Understanding Is the New Bottleneck]]); Osmani's slide definition is the individual's eroding skill at solving problems, with the code gap as one form of it ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). Both kept; the 17% Anthropic figure measures the individual (learning) sense.
- Margaret-Anne Storey's original text is not in raw/; her name is inferred from a misheard caption ("Margaret Stories").
