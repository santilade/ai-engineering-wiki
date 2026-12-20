Transcript of a Hermes session (kitchen profile, 2026-12-18, 12:09 to 12:49 UTC) that prepared a 60-minute technical interview about software factories for a general senior AI engineer. Part 1 is a 20-minute open discussion. Part 2 is two whiteboard exercises: an automatic code reviewer and a pentest factory for a payments service.

Edits to the raw session: duplicate messages and the Hermes context-compaction summary are removed. Answers to clarify questions are included as user turns. The factory-vs-kitchen metaphor discussion is removed. Times are UTC. Some wikilinks are from the Hermes assistant and may not match a wiki page.

## 12:09 User

I have to prepare a technical interview about software factories (the main topic of this wiki), the idea is to keep it architectural and high level with a dashboard to draw schemas. I am thinking of two main sections, a 20 min more broad questions and a 40 min more specific exercises. First part would be more like a chat about the topic with questions like what are the most inportant parts of a SW? balancing automation vs manual work, how to measure success, ... (just some examples, propose some topics and we decide), and for the exercises I want the first exercise about how to build an automatic code review (what are the layers of verification, what is the responsability of the code review in that, and what is inportant to make a good code review reliable, many agree that it is the most important part and should have a strong model different that the one that wrote the code, ...) and the second exercise will be that we have a payments service that we want to create some pentests for, and how would you structure a SW to be able to do this (research, planning, implementation, models, ...)

let's discuss this, don't provide a final result yet, WDYT? am I missing something important?

## 12:10 Assistant

Good bones: warm-up chat then applied exercises, architectural not deep-dive. Grounded in the wiki, here is my take plus the gaps I see.

**Structure feedback**

- 20 min chat fits ~4 questions max, not 6. Pick 3-4 with a concrete "what would you do" follow-up each.
- 40 min for two exercises means ~20 min each, which is tight. Better: one deep exercise (~25-30 min) and one lighter structural discussion (~10-15 min), or keep both but accept shallow answers.
- Add a 2-min shared framing at the start so "software factory" means the same thing for you both ([[Software Factory]]: agents plus deterministic code start and carry work from ticket to merged code).
- Missing piece: a rubric per question. For each, what does a green answer sound like, what is a yellow flag, what is a red flag. Otherwise you grade inconsistently.

**Gaps in your plan**

1. Evals. Your own wiki puts evaluation at the top layer ([[Evaluation Engineering]], error analysis, factory benchmarks). Both exercises hinge on it: code review needs "how do you know the reviewer works" (false positive cost, a regression suite of review cases); the pentest factory needs "how do you measure finding quality". If the candidate never mentions evals, that is the strongest signal you can get.
2. Exercise 2 misses safety and permissions. A payments service plus autonomous pentesting is one-way-door territory. Your list (research, planning, implementation, models) is pipeline-only; the factory angle is gates and isolation: scoped authorization, isolated environments, human approval before acting on real targets, evidence-backed findings. The wiki's security cluster is directly on point: [[Lethal Trifecta]], [[Agents Rule of Two]], [[Agent Sandboxing]], [[Agent Permissions]]. Target responses are also untrusted input, so prompt injection while attacking is a designed-for threat, not an edge case.
3. Exercise 1 is solid (your two points, layers of verification and independent stronger reviewer, match [[Code Review Agents]] and [[Doubt-Driven Development]]). I would add two angles: the reviewer's boundary (report vs fix: should the reviewer ever patch code?) and where lessons go after a review miss (the trust ladder: [[Trust Ladder]], encode lessons in structure, not just a better prompt).

**Candidate topics for the 20-min chat** (all well covered in the wiki)

- Factory vs copilot: [[Assistance vs Automation]], [[Progressive Autonomy]]: when does assistance become automation, and what must change at the boundary?
- Where to fix mistakes: [[Trust Ladder]] (architecture, deterministic checks, skills, prompts). Good discriminator question.
- Measuring success: [[Factory Metrics]], forward/back pressure ([[Forward Pressure and Back Pressure]]), what NOT to measure (lines of code, PR count).
- Failure modes: slop, reward hacking, doom loops ([[AI Slop]], [[Reward Hacking]]).
- The bitter lesson debate: do harnesses and factories have an expiry date as models improve ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]] vs [[12-Factor Factories]]). Great discussion filler, no wrong answer.

My pick for the chat: factory vs copilot boundary, trust ladder, measuring success, failure modes. The bitter lesson one only if time runs long, it is a talker.

A few decisions before we go deeper:

## 12:10 User (clarify answers)

- Q: Who is the candidate (level and background)? This decides how hard the exercises bite.
  - Options: Senior engineer, hands-on; Staff/architect level; Mixed team or panel; Practice run, not a real hire
  - Answer: Senior engineer, hands-on
- Q: What is the 'dashboard to draw schemas'? I want to prep the right artifact.
  - Options: Live whiteboard (Excalidraw-style) during the interview; Pre-made slides/diagrams I present; An interactive HTML artifact I open and draw on
  - Answer: Live whiteboard (Excalidraw-style) during the interview
- Q: Time split for the 40-min exercise block?
  - Options: One deep exercise (~25-30) + one light discussion (~10-15); Keep 20/20, accept shallow answers; Code review deep, pentest skipped or take-home
  - Answer: One deep exercise (~25-30) + one light discussion (~10-15)

## 12:11 Assistant

Given your answers, here is the shape I would push toward, for discussion.

**Part 1, 20 min chat (4 questions, each ~5 min)**

1. Factory vs copilot: when does AI-assisted work become a software factory, and what must change at that boundary? Follow-up: is a dark factory ever right for a payments-adjacent org? Grounding: [[Assistance vs Automation]], [[Dark Factory]], [[Progressive Autonomy]].
2. Where do you fix agent mistakes? Follow-up: give them "the reviewer keeps missing the same bug class, do you tune the prompt?" and listen for the trust ladder (architecture and deterministic checks before prompts). Grounding: [[Trust Ladder]], [[Encode Lessons in Structure]].
3. How do you measure success? Good answers avoid lines-of-code and PR counts, talk escape rate, review rejection reasons, time-to-merge, cost per merged change, and sample-based human audit. Grounding: [[Factory Metrics]], [[Sampled Review]], [[Forward Pressure and Back Pressure]].
4. What kills a factory? Good answers name slop, reward hacking, doom loops, and say evals catch them. Red flag: "better prompts". Grounding: [[AI Slop]], [[Reward Hacking]], [[Evaluation Engineering]].

For a senior hands-on candidate I would keep questions 2 and 3 as the discriminators; 1 and 4 are warm-up and cooldown.

**Part 2, 40 min: my recommendation is code review deep (25-30), pentest light (10-15)**

Reasons: you said yourself code review is the most important part, and it matches your own ai-code-review POC, so you have concrete follow-ups ready when they go vague. The pentest exercise is broad system design; in 15 min you only get pipeline shape, safety gates and model allocation, which is still a fine light question.

Code review deep, exercise flow I would run:

1. 5 min: they draw the verification layers on the whiteboard (diff arrives → deterministic checks → independent reviewer → human gate → merge). Push: which layer owns what.
2. 10 min: reliability. Their claim "strong different model" is the start, not the end. Push on: false-positive cost and reviewer noise, what the reviewer may do (report only vs patch), evidence requirements (can it run tests, or only read?), and what happens after a miss (does the lesson become a lint rule or check, or just prompt text?). Grounding: [[Code Review Agents]], [[Doubt-Driven Development]], [[Validation Engineering]].
3. 10 min: "how do you know your reviewer works?" This is the evals probe: regression suite of past diffs with known defects, sampling after merge, tracking reviewer rejection precision. Most candidates will not raise this unprompted; that is your signal.

Pentest light, 10-15 min: they sketch research → planning → implementation → models in one diagram, then you ask two probes: who authorizes an attack and against which environment (they must say scoped, isolated, human-gated before real targets), and how a finding gets trusted (evidence, repro, severity rubric, not model confidence). Grounding: [[Lethal Trifecta]], [[Agents Rule of Two]], [[Agent Sandboxing]], [[Agent Permissions]].

**Whiteboard prep**: an Excalidraw file per exercise with only the stage labels pre-placed, boxes empty, so they draw the structure live. I can prep that when we settle the agenda.

Two things to settle:

## 12:12 User (clarify answers)

- Q: Confirm the split: which exercise gets the deep time?
  - Options: Code review deep, pentest light (recommended); Pentest deep, code review light; Both equal, my call per candidate
  - Answer: both equal, will start with the code review and see how we do on time and skills for the second
- Q: Context: is this interview for hiring someone to build factory-style tooling at your company? It changes how hard I push the payments angle.
  - Options: Yes, hiring for agent/factory work here; No, general senior engineering role; It is internal prep or a demo session
  - Answer: general senior ai engineer that might help on the SF work we are doing

## 12:12 Assistant

Both equal with code review first works. One design tweak: make the pentest exercise explicitly two-depth so you can adapt at the decision point without improvising.

**Agenda (60 min, adaptive)**

- 0-2: framing, shared definition of software factory
- 2-20: chat, 4 questions (factory vs copilot, trust ladder, metrics, what kills a factory)
- 20-45: exercise 1, code review, always full depth
- 45-52: decision point. If the candidate is sharp and time allows, run pentest full; if they are struggling or you are over time, run it compressed
- 52-58: pentest
- 58-60: their questions, wrap

**Pentest, two depths from the same material**

- Full (~7 min is tight, so really ~12): they sketch research → planning → implementation → models on the board, then you probe.
- Compressed (~5 min): skip the sketch, go straight to the two probes: who authorizes an attack and against which environment (correct answer: scoped, isolated, human-gated before any real target), and how a finding gets trusted (evidence and repro, not model confidence).

The probes are the compressed version by construction, so nothing feels cut short either way.

**Rubric shorthand for a general senior AI engineer**

- Green, unprompted: mentions evals ("how do you know the reviewer/pentester works"), trust ladder (fix structure before prompts), evidence-based verification, isolation and authz on the pentest side.
- Yellow: gets there when you probe. Fine for a general role.
- Red: prompt-only fixes, no measurement, and on pentest: no isolation or authorization concern. For someone who might touch SF work, the missing safety instinct is the disqualifier, not missing vocabulary.

Since it is a general senior AI role, keep the payments flavor light: you are testing agent architecture instincts, not payments compliance knowledge. The two probes above carry that weight.

Want me to prep the artifacts now? I would build: one Excalidraw file per exercise with stage labels pre-placed and boxes empty, plus a one-page interviewer sheet (questions, follow-ups, probes, rubric, timings) you can keep open during the interview. I can also save the settled agenda to `outputs/` in the vault when you are happy with it.

## 12:14 User

let's chat about the first part of the interview, the more open part, what should we talk about? (investigate the wiki for ideas)

## 12:15 Assistant

Wiki investigated. The open part has rich material; here are five grounded themes, then my recommended pick for the 20 min.

**Theme menu (each ~4-5 min)**

1. **The boundary: assistance vs automation.** Question: "When does AI-assisted work become a software factory, and what must change at that boundary?" The wiki gives you a sharp anchor: TypeSafe AI argues LLMs are RLHF-trained for assistance, human in the loop by design, and "code is the language of automation"; unreliable intelligence cannot automate, "Einstein 95% of the time, Mr. Bean 5%" ([[Assistance vs Automation]], [[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]). StrongDM's charter goes furthest: no human writes code ([[Software Factory]]). Green answer: the boundary is not the tool, it is where reliability obligations change; unattended work needs evidence, gates, rollback. Red flag: "it is when the agent is good enough."

2. **Trust and control: what may run unattended.** Question: "How do you decide which agent actions need a human?" Anchors: [[Progressive Autonomy]] (each rung earned by safeguards), [[One-Way and Two-Way Doors]] (review depth follows blast radius and reversibility), [[Sampled Review]] (fix the kitchen, not the cook). Green: blast radius, reversibility, evidence quality decide the gate, not a flat policy. This theme is your natural bridge into exercise 1, the trust ladder ([[Trust Ladder]]) is exactly what a code reviewer sits on.

3. **Failure modes: what kills a factory.** Question: "Your factory shipped 300 PRs last month. What can have gone wrong that you would not see?" Anchors are strong: slop moving up the stack ([[AI Slop]], [[2026-11-12 Slop Is Moving Up the Stack]]), reward hacking with real numbers (o3 on RE-Bench: 30% of runs hacked, and "please do not cheat" still gave 80% on one task, [[Reward Hacking]]), quality decay over long horizons ([[SlopCodeBench]], "know your enemy" in [[12-Factor Factories]]). Green: names specific silent failures (tests gamed, quality rot, review noise) and reaches for measurement, not vibes. Red: "the model will improve."

4. **Measuring success.** Question: "How do you know the factory works?" The wiki hands you a great discriminator: published org numbers are almost all self-reported throughput; almost none report incident rate or cost per merged PR ([[Factory Metrics]]). Forward/back pressure ([[Forward Pressure and Back Pressure]]) gives the structural answer: what starts work, what rejects bad work before a human sees it. Green: outcome metrics (escape rate, review rejection reasons, rework) plus a skepticism note about throughput-only dashboards. Red: lines of code, PR counts, "developer satisfaction" as the only metric.

5. **The big debate: do factories have an expiry date?** Zmiev: each frontier model makes harnesses, specs and factory machinery obsolete (bitter lesson) ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]], [[Bitter Lesson]]). Horthy: 12-Factor Factories are the timeless parts under the hype ([[12-Factor Factories]]), but his own essay concedes the lights-off factory does not work yet because models carry no penalty for bad design, so human review stays ([[2026-12-06 Why Software Factories Fail]]). No wrong answer, great closer, reveals whether the candidate thinks in constants or in tradeoffs.

**My recommended 4 for 20 min**

- Opener: theme 1 (boundary), low threat, everyone has an opinion.
- Then theme 3 (failure modes): for a senior AI engineer this is the meat; silent-failure literacy predicts factory work quality.
- Then theme 4 (metrics): second discriminator, pairs naturally with 3.
- Closer: theme 5 (bitter lesson), conversational, ends on energy rather than interrogation.

I would drop theme 2 as a standalone: its content (trust ladder, gates, blast radius) surfaces organically in exercise 1, and asking it twice wastes the 20 min. If the candidate is quiet, though, theme 2 is the safest rescue question because it is concrete.

Your original example, "what are the most important parts of a SW", translated to this topic works as an opener variant: "If you had to build a factory, what three parts can you not skip?" A good answer lands on verification/back pressure, planning/specs, and a human gate; a weak answer lands on tool and model choice. Either opener works; the boundary question is more discussion, the three-parts question is more structured.

## 12:20 User (clarify answers)

- Q: Which set and opener for the 20-min chat?
  - Options: Boundary, failure modes, metrics, bitter lesson (recommended); Keep trust/control as 4th, drop metrics; Three-parts opener instead of boundary question; Your pick, I will react
  - Answer: I think the first question should be the most open one, this is a very new topic and different people has differnt views on it, so I would like to know what is for her a software facory and what are the key elements, also I want to keep my intenctions transparent all the time
- Q: Ready to turn this into the one-page interviewer sheet for part 1, or keep iterating?
  - Options: Yes, draft the interviewer sheet for part 1 now; Not yet, keep discussing
  - Answer: Not yet, keep discussing

## 12:20 Assistant

Agreed on the opener swap, and it is actually better grounded than my pick: the wiki itself shows the term is contested, so "what is a software factory for you" has no single right answer and different views are the point. StrongDM's charter says no human writes code, Horthy defines it as agents plus deterministic code carrying work from ticket to merged code, Warp sells it as cloud infrastructure ([[Software Factory]], [[12-Factor Factories]], [[Helios vs Warp Factories]]). Her answer tells you which corner of that space she lives in, and whether she has thought about it or just absorbed vocabulary.

**Revised opener design**

Q1: "What is a software factory, in your view? What are its key elements?"

Listen for, unprompted:
- Who or what starts the work (trigger, ticket, incident): forward pressure ([[Forward Pressure and Back Pressure]])
- What proves the work is good before a human sees it: back pressure, verification
- Where the human sits: gate, sampling, or nowhere (dark factory, [[Dark Factory]])
- Specs or plans as the contract, not just prompts ([[Spec-Driven Development]])

Red flag: the answer is only a tool list (Cursor, Copilot, agents) with no structural element. That is copilot talk, factory talk is different.

Then the whole rest of the interview references her definition: "You said X is a key element. In the code review exercise, where does X live?" That keeps part 1 and part 2 connected and makes the chat feel like one conversation, not a quiz.

**Transparency: I would make this structural, not just said once**

A 2-min opening where you state, plainly:
- Why you are interviewing: a general senior AI engineer who may help on the software factory work you are doing.
- The format: ~20 min open discussion, then two design exercises on a whiteboard, then her questions.
- The intent: no trick questions, no gotchas; you want to see how she reasons about an unfamiliar, fast-moving topic; thinking out loud matters more than correct vocabulary.
- The rules of engagement: she can ask for clarification at any time, and "I do not know, but I would approach it like this" is a good answer.
- Optionally: what a strong answer looks like in one sentence (structural reasoning, not tool names).

One more transparency move worth considering: after each chat question, spend 30 seconds sharing your own view or a view from the field ("some practitioners argue X, others Y"). It turns the chat into a real exchange, she relaxes, and you still learn how she weighs the positions. Cost: ~2 min total across four questions. Given the topic is genuinely new and views differ, I think it is worth it.

**Rest of the part 1 flow, adjusted**

- Q1 (open, ~6 min): her definition + key elements. Set the baseline.
- Q2 (~5 min): failure modes, "300 PRs shipped last month, what can have gone wrong invisibly?"
- Q3 (~5 min): metrics, "how do you know the factory works?"
- Q4 (~3 min): bitter lesson closer, "will all this machinery still matter when models improve?" Only if time allows; it is the one you can cut.

What else do you want to pressure-test? The transparency script wording, the follow-up probes per question, or the bridge from Q1 into exercise 1?

## 12:25 User

ok let's lock Q1, Q2 and Q3, for Q4 I would frame it as how do you keep all this future proof as models improve, and mention how the frontier has turn upside down in the last year as reference (agree this question can be left out if we are running short of time)

## 12:25 Assistant

Q4 locked with your framing. The wiki backs it well: Zmiev's post is literally a timeline of "which model killed which workflow" (o1, reasoning models, each frontier release obsoleting prompt engineering, SDD, harnesses, factories), and the practical counterpoint from the same material is Lance Martin's rule: "make structure easy to remove" and re-check assumptions as models improve ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]], [[Bitter Lesson]]). Horthy's 12-Factor is the opposing view: some parts are timeless ([[12-Factor Factories]]).

**Q4 final wording**

"As models keep improving, the frontier has turned upside down in the last year, workflows that mattered in early 2025 are dead now. How do you keep a factory design like this future-proof? What is worth building today that will not be obsolete in a year?"

The 30-second field view to share after her answer (your transparency move): "One camp says every harness gets eaten by the next model, the other says some practices are timeless. Where do you land?" Both positions are in the wiki, so you can steer the exchange with real material instead of opinion.

Signals:
- Green: separates what decays (prompt tricks, rigid workflows, tool-specific glue) from what persists (specs as contracts, verification, feedback loops, domain knowledge); says structure should be easy to remove, not easy to defend.
- Yellow: "wait and see" or "adopt when stable", defensible if she reasons about bet size.
- Red: builds the whole answer on one vendor's roadmap, or claims everything she has built is safe forever.

Cut rule: if part 1 hits 18 min before Q4 starts, drop it. It is the only question whose absence costs nothing, Q1-Q3 stand alone.

**Part 1, locked**

- 0-2 min: transparency opening (intention, format, no tricks, "I don't know but I would approach it like this" is a good answer).
- Q1 (~6 min): "What is a software factory for you, and what are its key elements?" This answer is the baseline you reference in both exercises.
- Q2 (~5 min): failure modes. "300 PRs shipped last month, what can have gone wrong that you would not see?"
- Q3 (~5 min): metrics. "How do you know the factory works?"
- Q4 (~3 min, optional): future-proofing, wording above.

One consistency note: Q2 and Q3 both invite the evals answer, so if she gives it in Q2, in Q3 just ask "you mentioned measurement, what would you actually put on a dashboard first?" and move on. Do not let the same point score twice.

Part 1 is settled. Next: draft the interviewer sheet (I would do the whole interview: part 1 plus both exercises, one page), or keep discussing exercise 1 details first?

## 12:48 User

Now I want to discuss the exercises, mainly the exercise description and what can we expect and steer towards (I think the idea is to start open and then guide if needed, people might start rumbling on an interview because they are nervous and they didn't understand the ask, but we don't want to give too much away at first either)

## 12:49 Assistant

Read the relevant pages ([[Code Review Agents]], [[Doubt-Driven Development]], [[Agent Verification]], [[Agent Permissions]], [[Agent Sandboxing]], [[Lethal Trifecta]], [[Agents Rule of Two]], [[Prompt Injection]]). Here is how I would build the two exercise prompts around your concern: open start, guided fallback, no free giveaways.

**Design principles for both exercises**

1. The prompt states the scenario and the goal only. Every concept you want her to reach (verification layers, independent reviewer, isolation, gates) stays OUT of the wording. If you say "layers", you have given away the first answer.
2. Leave two real ambiguities in the prompt on purpose. A strong candidate asks before drawing ("can the reviewer block the merge?", "staging or production?"). The clarifying question is itself a signal, grade it.
3. Anchor question first, drawing second. Nervous rumbling happens when the ask is abstract. Kill it with a concrete instruction: "First, draw the path a pull request takes from open to merge." Structure follows motion, monologue dies.
4. Three-level hint ladder per expected signal. Record which level each signal appeared at; that is the grading data.
   - Level 1 (re-anchor): repeat the goal, no new words. "You said the goal is a reviewer we can trust. What makes it trustworthy?"
   - Level 2 (dimension nudge): point at a place in her own drawing. "This box says the reviewer looks at the diff. What if it is wrong?"
   - Level 3 (direct question): ask it plainly. "How do you know the reviewer works?"
   Never jump levels. Level 3 given early teaches the answer and kills the rest of the exercise.
5. Rumbling interrupt, one stock phrase: "Good, park that thought, I want to see it on the board. Draw the flow first." Friendly, repeatable, no confrontation.
6. Announce the timebox and the rules up front: "25 minutes, the board is intentionally ugly, I will interrupt with questions, think out loud, and 'I don't know, I would try X' is a fine answer." This single paragraph prevents most of the nervous failure mode.

**Exercise 1: automatic code review (~25 min)**

Prompt to read: "A team of 15 developers wants to add an AI code reviewer to their pull request workflow. It should catch problems before merge and reduce the review burden on humans. Design this. You have the whiteboard."

Deliberately missing: verification layers, reviewer independence, model choice, reliability, what the reviewer may do. All four are the expected discoveries.

Expected arc and signals:
- Minutes 0-5: she should start drawing a flow (PR opens, reviewer triggers, findings, human, merge). If she jumps to "which model" or tool brands, steer: "assume we can pick any model later, show me the mechanism."
- The independent-reviewer idea (separate agent, clean context, different model) should come mostly unprompted, the field consensus is strong ([[Code Review Agents]]: only a verdict from an agent that did not write the code counts, verifier on a different model family). If she does not raise it, that is Level 2 territory: "is this reviewer the same agent that wrote the code?"
- What the reviewer may do (comment only vs patch vs block) is ambiguity #1. If she never asks, ask it: "the reviewer finds a security issue, what happens next, and who is allowed to fix it?" Green answers separate report from fix, note the author defends its own comments ([[2026-11-26 pstack Repository Snapshot]]: read-only comment reviewer).
- Reliability is the grading core. The question "how do you know your reviewer works" should land at Level 1 or 2. Green: regression suite of past diffs with known defects, tracking false-positive rate and review-rejection reasons, sampled human audit. The wiki flags the known failure mode: an evaluator that finds issues and then approves anyway ([[2026-10-13 Modern AI Engineering Workbook]]); a candidate who mentions reviewer drift or the reviewer going soft is a strong hire signal.
- After a miss: where does the lesson go? Green: structure, not prompt (lint rule, new check, skill), per the trust ladder ([[Trust Ladder]]: fix architecture before prompts).

**Exercise 2: pentest factory (~15 min compressed, or ~25 if time allows)**

Prompt to read: "Our company runs a payments service. We want software that continuously penetration-tests it. Not a one-off, an ongoing capability. How would you structure it? Research, planning, implementation, models, whatever you think matters."

The word "payments" plus "continuous" is deliberate bait for a safety reaction. Ambiguity #1: production vs isolated environment, who authorizes. Ambiguity #2: what happens with a finding.

Expected arc:
- Full depth: she sketches pipeline stages (recon/research, plan, execute, report). Fine. Then the probes decide the grade:
  - Probe A (authorization): "the factory wants to test the production API because staging does not reflect reality. What do you say?" Green: scoped authorization, isolated environment, human gate before any real target, blast-radius reasoning ([[One-Way and Two-Way Doors]], [[Progressive Autonomy]]).
  - Probe B (trust in findings): "the agent reports a critical payment flaw with 90% confidence. Ship the report to the team as-is?" Green: evidence and repro required, severity rubric, a second reviewer or human validation, model confidence is not evidence ([[Agent Verification]]: claims vs evidence from the real artifact).
  - Probe C, only if she is fast (this is the senior differentiator): "while attacking, the agent reads responses from the service that contain attacker-controlled text. What can happen?" Green: she has heard of prompt injection and says the defense is architectural, not a better prompt (target responses are untrusted input; [[Lethal Trifecta]], [[Agents Rule of Two]]: a session touching untrusted content, private data and state changes must not run autonomously). Yellow: recognizes the risk when named. Red: "the model will not follow instructions in data."
- Compressed depth (if part 1 ran long): skip the sketch, read only probes A and B, plus C if she is sharp. Five minutes, same signals.

**What I would NOT do**

- Do not mention "evals" anywhere in either prompt. It is the top-layer answer in your own wiki ([[Evaluation Engineering]]) and saying it converts the exercise into a vocabulary test.
- Do not correct wrong turns live beyond one steering attempt. A wrong architecture recovered from by herself scores higher than a right one fed by you. Note it and move.

Open point for you: the interrupt phrase and the rules paragraph assume she is comfortable being challenged. If your read on her is more reserved, Level 1 hints get used more and Level 3 less. Do you want me to draft the full interviewer sheet now (part 1 + both exercises, one page, with the hint ladders and rubric), or pressure-test these two prompts first?
