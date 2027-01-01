---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-00-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-01-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-02-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-03-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-03-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-05-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-07-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-08-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-09-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-10-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-11-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-13-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-14-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-15-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-16-50.jpg]]"]
related: ["[[Addy Osmani]]", "[[Anthropic]]", "[[Answerability]]", "[[Taste]]", "[[Cognitive Debt]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Product Engineer]]", "[[Theory of Constraints]]", "[[Long-Running Agents]]", "[[Agent Readiness]]", "[[Mitchell Hashimoto]]", "[[Dex Horthy]]", "[[Claude Code]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Sonar]]", "[[2026-09-10 Design at the Speed of Adjectives]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, careers, human-oversight, accountability]
aliases: [The Engineer of the Future, Own the Verdict, Addy Osmani Closing Keynote]
---

[[Addy Osmani]]'s closing keynote at AI Engineer World's Fair (posted 14 Jul 2026; video title credits him to [[Anthropic]], the stream's lower third reads "Former Director of Google Cloud AI/Gemini"). His thesis: as agents automate more of the work, the engineer's value moves from producing code to answerability, which means choosing what is worth doing, owning the evidence and the understanding, and owning the verdict on what ships ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). Video: https://www.youtube.com/watch?v=n97BCfyFIvw

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-00-34.jpg]]

## Key Points

### The verdict

- Slide (00:34): "The engineer of the future will choose what is worth doing, then own the evidence, understanding and verdict for work increasingly automated by agents" ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- A verdict means being accountable for production decisions: ship, block, redirect, or accept the risk. "Quality produces evidence. A verdict assigns responsibility. And answerability is really what lets us stand behind a verdict" (01:14) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Answerability]].

### Roles rebundle around ownership

- He cites Boris Cherny's five archetypes he sees on the [[Claude Code]] team (slide, a tweet): Prototyper (churns out many ideas, most never ship), Builder (turns a prototype into production-grade product or infra), Sweeper (cleans up the UI, simplifies code, unships, optimizes), Grower (iterates on a built product to improve product-market fit), Maintainer (keeps a mature system secure, reliable, fast and efficient as it scales). The tweet adds that many people span two or three roles and that roles are not tied to job function (01:50) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- Slide: "Roles are unbundling from craft and rebundling around ownership ... The title matters less than the part of the system you can own." Agents help with all five modes; the scarce thing is knowing which mode the product needs, which quality bar applies, and who owns the result (02:08) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Product Engineer]].

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-01-50.jpg]]

### Harness, loop, factory

- With [[Harness Engineering]], "the coding agent is the model plus the harness around it": context, tools, file system, git. "The harness is what turns intelligence into something that you can delegate to" (02:34) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- [[Loop Engineering]] came next: systems that keep prompting, checking, remembering and deciding what happens next, "when agents started to feel like infrastructure" (02:56). The slide (source: addyosmani.com/blog/loop-engineering) says "Design the loop, not the prompt" and defines `loop = goal + cadence + isolated work + verification + state`, drawn as a cycle around a "recursive goal: iterate until done": Automate (cadence finds work), Act (agents in worktrees), Learning (tomorrow reads today), Verify (maker != checker), Isolation (parallel, no chaos), Decide (ship, block, queue), Verdict (owns outer loop), with State (memory lives outside) to the side. "Loops change the work. They do not delete the engineer." ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- Put together, they make the [[Software Factory]]. Slide "Agentic software factory: the software factory, with the lights on": product intent, incidents and user feedback ("stuff worth doing") feed an agent inner loop (guide/context, generate, verify/solve over sandbox, traces, tests), which emits evidence (tests, diff summary, risk notes) to a "human verdict" (ship / block / redirect) before prod, monitor and users feed back; a red box reads "lights off fails here". "The win is not removing people from the loop. The win is moving human judgment to the highest leverage checkpoint" (03:10, slide) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). He credits "Dex", in his talk the same days, with covering the factory well. Inference: [[Dex Horthy]], whose World's Fair 2026 keynote became "Why Software Factories Fail" ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-02-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-03-10.jpg]]

### Why now: the numbers

- "AI code share is no longer marginal" (slide, source: [[Sonar]] State of Code Developer Survey report 2026): 42% of committed code "is already AI-generated or significantly assisted", up from 6% (2023) and 19% (2024), with estimates of 55% (2026) and 65% (2027). "The factory is no longer experimental. It is entering the commit history." Once AI code is normal code, answerability "becomes an engineering requirement" (03:34) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- "Clean code is cheaper for agents to read" (slide): in another Sonar study, clean and messy repos had about the same pass rates, but clean code used 7–8% fewer tokens and caused 34% fewer file revisits; maintainability "can fuel efficiency for your factories" (03:58) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Agent Readiness]].
- Cheaper generation does not make review cheaper. Per Sonar, 96% of people don't fully trust AI code but only about half always verify before committing: "distrust without bandwidth". Safety comes from making verification "cheaper, clearer, and harder for people to skip" (04:26) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- "Generation moved faster than control" (slide, source: GitLab AI accountability research, June 2026): review/validation is now the bottleneck 85%; governance after creation is the challenge 84%; AI code risks new technical debt 82%; adopted AI faster than policy 80%; cannot reliably distinguish AI vs human code 43%; 92% report some governance challenge with AI-generated code. The slide calls this "the argument for the HumanVerdict: provenance, intent, and ownership need a first-class interface." The hard questions: did a model touch this file, what constraints guided the work, what evidence was produced, what risk was accepted, who owned the result (05:06) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Theory of Constraints]].
- "The agent can ship more than you can review. So what are you still for?" If generation scales faster than comprehension, "the scarce resource becomes judgment that's backed by evidence" (05:33–05:55) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-03-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-05-06.jpg]]

### Alpha, decay and taste

- **Alpha** is the gap between what you can do and what current models can do; **decay** is the clock on that gap. "If the thing that makes you special is a capability, the frontier is eventually going to come for it" (06:15) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- Paul Graham (tweet, 14 Feb 2026): in the AI age taste becomes more important; "when anyone can make anything, the big differentiator is what you choose to make". Osmani agrees but warns that taste "can become a magic word for whatever part of the work we don't want to explain just yet" (06:44) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Taste]].
- [[Mitchell Hashimoto]]'s more useful definition (tweet, 26 Jun, slide "Defining Taste"): taste "is the ability to consistently make high-quality qualitative judgments where no objective metric exists"; it is "hard to create, but its result is very easy to copy" (07:06) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- Slide: "Taste is the judgment before the metric exists. Hard to create. Easy to copy. Valuable because it decides what everyone copies next." If anyone can generate ten options, the scarce skill is knowing which deserves to exist; but taste "is not some eternal moat. It's alpha as well", and its best form is better calls plus examples the team and the system can learn from (07:34–07:48) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- The decay test (slide "Is it a capability? Then it decays"): speed "gone. 600 lines while you find coffee"; recall "gone. it's a context window now"; verification "automating. and we were the weak link" (moving into harnesses, evals, static checks and model critique); taste "alpha. resets every release. Will take longer to decay"; judgment "a slope rather than a wall". The strategy is to "keep moving our edges up a level" (08:18) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-07-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-08-18.jpg]]

### What an engineer is

- Slide: "Stop asking what AI can't do. Ask what only a human can be answerable for." Some decisions require ownership: context, risk acceptance and responsibility after the work ships (08:49) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- "Everyone is a developer now. That doesn't make them an engineer." An engineer reasons about systems, thinks about constraints, defends trade-offs, manages risk, and is the person reached when things break (09:20) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

### Three things to avoid

- **Cognitive debt** (slide): "The erosion of your understanding and memory around how to solve problems"; for code, the gap between how much code exists in the repo and how much any human on the team understands. Slide figure: "17% lower comprehension when you learn through AI-generated code, 50% vs 67%. Anthropic, 52 engineers." A build can pass and a PR can merge while the team loses the ability to explain what it ships (09:59–10:26) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Cognitive Debt]].
- "Delegation depth is now real" (slide, source: OpenAI Economic Research, 25 Jun 2026): bars for ">30 min human-equivalent task" 80.6%, ">1 hour" 70.2%, ">8 hours" 25.6%; ">60h agent turns per day for p99 internal daily active users by June 2026". "When tasks become hours long and parallel, the scarce resource is no longer generation. It is answerable delegation." A 30-second run feels like an interaction; an hour or day-scale task is a work stream, so review "has to become a whole control system" (10:42) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Long-Running Agents]].
- **Cognitive surrender** (slide): "When you blindly accept what AI gives you and stop critical thinking." Delegation says "do the work, then show me enough evidence that I can judge it"; surrender says "your answer is now my answer" before forming your own view. Slide: "73% accepted the wrong answer when the AI was wrong, and felt more sure. Wharton, 1,372 people." "The failure mode is not using AI", it is "borrowed confidence" (11:08–11:48) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- **Orchestration tax**: "More AI agents running does not mean that there is more of you available. Your cognitive bandwidth does not parallelize." Every loop adds decisions to route, merge, verify and integrate; the fix is not necessarily fewer agents but "designing your attention like a system": where you enter, what you require, what you reuse (11:51–12:18) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-09-58.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-10-42.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-11-08.jpg]]

### Accountability and career math

- "Accountability is not what remains after agents get good. It's what lets the rest of the whole system scale": the scarce thing becomes explaining intent, inspecting evidence, accepting risk, and improving the system when a decision was wrong (12:49) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- Slide: "The half life of an edge is a release. The half life of a signature is a career." The chart shows speed, verification and taste falling over model releases while accountability stays flat. A signature is "the name on the work": the person, team or institution standing behind what shipped. "Skills can earn leverage, accountability can turn leverage into trust" (13:16) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- Slide: "The agent can choose. Only people inherit consequences." Agents can choose, route, merge, escalate and operate inside policy, and in many systems they should; "the agent can follow your runbook, but it can't inherit the consequences". When something fails: who understood the policy, who accepted the risk, who owns the blast radius? (13:46) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-13-16.jpg]]

### High agency and the agency ladder

- "High agency is the mindset of actively taking ownership of your outcomes": knowing when to delegate, inspect, stop, and put your name on the result; not "I personally do everything" and not "hustle theater", but "ownership with judgment attached" (14:13) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).
- "The Agency Ladder: how much of the problem do you own?" (slide), from least to most agency: 1 Flag ("There's a problem", then walks away); 2 Execute ("Hand me the fix, I'll ship it"); 3 Diagnose ("Here's the problem, and the cause"); 4 Propose ("...and a few ways to fix it"); 5 Recommend ("...and here's the one I'd pick", "live here from day one"); 6 Resolve ("Found it. Fixed it. Looping you in", "earn your way up to here"); 7 Discern ("Found it, not worth fixing. Moving on", "the rare apex: knowing what NOT to do"). When agents make more paths possible, agency is deciding which paths deserve your ownership and attention (14:38) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Answerability]].

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-14-38.jpg]]

### The loop boundary is evidence

- "Agents run the inner loop. Engineers own the outer loop." (15:12, slide). Slide "The loop boundary is evidence: agents run capability loops, engineers own agency loops": the **agent inner loop** ("capability: do work, return evidence") is Investigate (inspect, search, plan), Implement (change, refactor, generate), Test (run checks, compare results), Report (summarize what changed); the boundary is evidence (diff, tests, logs, why); the **engineer outer loop** ("agency: decide what earns production trust") is Decide (is this worth doing?), Verify (is the evidence enough?), Approve (ship, block, or redirect), Own (carry the consequence); "constraints and learning feed the next run". "The inner loop is capability. The outer loop is accountability." (15:33) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Inner Loop and Outer Loop]].
- Evidence is whatever the work requires: diffs, tests, logs, rationale, traces, trajectories, screenshots. This holds whether you run a few agents or thousands. "The boundary is not human looks at AI output. The boundary is evidence and responsibility" (15:33–16:03) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-15-32.jpg]]

### Explain it or don't ship it

- Operational rule (slide): "Explain it or don't ship it. You cannot answer for what you cannot understand." Not because humans must type or read every line, but because someone must understand the work well enough to defend it. He compares it to OWNERS files in large codebases, where named people are on the hook for a subdirectory (16:13) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]). See [[Answerability]].
- "Automation moves the floor for all of us"; the new work may be loop design, evidence design and brownfield stewardship, and "fewer keystrokes doesn't mean less engineering": more surface area needs taste, verification, ownership and care (16:50) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-16-50.jpg]]

### Latent demand

- Slide: "Every time we made it easier to write software, we ended up writing exponentially more of it" (higher-level languages, frameworks, cloud, low code). Lower cost unlocks latent demand. Agents will "move the bottleneck from can we build this to should this exist and can we answer for it". Slide footer: "The future belongs to engineers who make agent work legible, verifiable, and worth shipping." Close: "Build the factories, keep the lights on, own the verdict" (17:20–17:48) ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]).

## Entities

- [[Addy Osmani]] (speaker), [[Anthropic]] (employer per the video title), [[Mitchell Hashimoto]] (taste definition), [[Claude Code]] (the team behind Cherny's archetypes), [[Dex Horthy]] (Inference, see above).
- Passing mentions: Boris Cherny (Claude Code; no wiki page), Paul Graham, Sonar, GitLab, Wharton, OpenAI Economic Research, Homer Simpson, Judge Judy.

## Concepts

- [[Answerability]], [[Taste]], [[Cognitive Debt]], [[Human-in-the-Loop]], [[Inner Loop and Outer Loop]], [[Loop Engineering]], [[Harness Engineering]], [[Software Factory]], [[Dark Factory]], [[Product Engineer]], [[Theory of Constraints]], [[Long-Running Agents]], [[Agent Readiness]].

## Notable Quotes

- "Quality produces evidence. A verdict assigns responsibility." (01:14)
- "The win is not removing people from the loop. The win is moving human judgment to the highest leverage checkpoint." (03:10, slide)
- "Taste can become a magic word for whatever part of the work we don't want to explain just yet." (06:44)
- "Your cognitive bandwidth does not parallelize." (12:18)
- "The agent can follow your runbook, but it can't inherit the consequences." (13:46)
- "The boundary is not human looks at AI output. The boundary is evidence and responsibility." (16:03)
- "Explain it or don't ship it. You cannot answer for what you cannot understand." (16:13, slide)
- "Build the factories, keep the lights on, own the verdict." (17:48)

## Transcript Corrections

- 01:46 "Boris Cherney" → "Boris Cherny" (slide: tweet by @bcherny)
- 01:50 "re-bumbling" → "rebundling" (slide: "rebundling around ownership")
- 03:10 "Dex" → [[Dex Horthy]] (Inference: wiki page, his World's Fair 2026 keynote on software factories)
- 03:10 "the wind really isn't moving us from it. The wind is moving human judgments the highest leverage checkpoint" → "the win really isn't removing us from it. The win is moving human judgment to the highest leverage checkpoint" (slide)
- 03:34 "philosophical world" → "philosophical word" (Inference: context)
- 11:35 "73% of people still thought that they ... picked the wrong answer and they felt more sure" → 73% accepted the wrong answer and felt more sure (slide; paraphrased, not quoted)
- 16:13 "owners file" → "OWNERS file" (context: code-ownership files in large codebases)

## Open Questions

- Affiliation: the video title says "Addy Osmani, Anthropic" while the stream's lower third says "Former Director of Google Cloud AI/Gemini". Inference: both fit a recent move from Google to Anthropic, as [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]] says.
- The "Delegation depth" slide does not say what the 80.6%, 70.2% and 25.6% are shares of (tasks, users or turns); the source is OpenAI Economic Research, 25 Jun 2026, not in raw/.
- "HumanVerdict" on the GitLab slide is written as a proper noun ("the argument for the HumanVerdict"); whether it names a product, a spec or only the talk's idea is not said.
- "If change is where humans enter the loop" [?] (05:55): the first word may be misheard ("review"?); left as heard.
- "talking to you about cloud agents" [?] (11:51): cloud agents or Claude agents; both fit.
- Lights on vs lights off: the factory slide says "lights off fails here" and puts a human verdict before every production change ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]), while [[poteto]] runs parts of his setup dark and lets agents merge their own PRs ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Both kept; see [[Dark Factory]].
- Loop engineering as current practice: Osmani presents it as the step after harness engineering ([[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]); [[Stanislav Zmiev]] dates its end to GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). See [[Loop Engineering]].
- Lights on vs dark, three months later: in October 2026 Osmani treats light and dark as a spectrum and expects "light factories with some dark corners" by the end of 2027 ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). Kept with the July slide; see [[Dark Factory#Open Questions]].
- The Sonar, GitLab, Wharton and Anthropic studies are cited from slides only; none is in raw/.
