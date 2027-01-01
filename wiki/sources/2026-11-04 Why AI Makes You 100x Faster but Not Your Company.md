---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]"]
related: ["[[Enterprise AI Adoption]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Context Engineering]]", "[[Harness Engineering]]", "[[Progressive Autonomy]]", "[[Post-Training]]", "[[User Simulation]]", "[[Self-Improvement Loop]]"]
supersedes: []
superseded_by: []
tags: [enterprise, evals, process-supervision, accounting]
aliases: [Process Supervision for Agents That Do Long-Horizon Work, Mitchell Troyanovsky Talk, Basis Behavior Specs]
---

An 18-minute AI Engineer New York talk (posted 4 November 2026; slides titled "Process Supervision for Agents That Do Long-Horizon Work") by Mitchell Troyanovsky, co-founder of Basis, a New York company building agents that accounting firms use end to end. His answer to why individual engineers got much faster while companies did not: organizations scale through process, and coding-style agents break it twice, by pushing complexity onto the user (a competency gap) and by letting every user decide how the work is done (a process gap). Agents spread when they are simple and reliable, and the way there is to make them opinionated, then supervise the opinions with behavior specs, forking and sub-agent simulations rather than outcome evals alone ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).

Video: https://www.youtube.com/watch?v=JGtkTjn4120

The talk reports no measured results; "my productivity has gone up maybe 100x" is his own estimate, and the accounting amounts on the slides are worked examples.

## Key Points

### Why company productivity has not jumped

- Conference attendees have raised their own productivity a lot with Cowork, Codex or Claude Code, yet the average enterprise has not gone up 10x or 100x; his own "maybe 100x" would be nowhere near that inside a company (00:43–01:41) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- Humans already work with non-deterministic systems, their co-workers, so look at how companies organize intelligent systems: the head of an accounting firm does not know the day-to-day of preparers, yet trusts the work because processes are in place that leaders believe generalize to good outcomes. That holds down to the smallest step: even getting the bank data for a cash reconciliation means "use the approved software", not whatever extractor an employee finds (01:10–03:29) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-02-20.jpg]]

### Two gaps in coding-style agent products

- Competency gap: agents as built today "outsource the complexity to the user", who has to manage skills and memories, know when to use the agent and hold "theory of mind" over it; most knowledge workers cannot. Slide: "Coding-agent-style products outsource complexity to the user" (03:46–04:32) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- Process gap: "here's your agent, do what you want" makes the way work is done depend on each user's customization, which "goes entirely against the way that organizations scale"; process should come from senior leadership down (04:32–05:10) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- The fix for each: make it simple (working with it should feel like working with a co-worker; the user need not feel it is an agent) and make it reliable. "It's not about being perfect. Humans are not perfect"; the goal is reliability, consistency and trustworthiness (05:10–05:57) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-05-10.jpg]]
![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-06-04.jpg]]

### Agents need to be opinionated

- "Getting it right isn't the task"; "getting it right reliably, at scale, is" (slide). It is fine to be consistently unable to do something; being an expert one day and missing something basic the next makes an agent unreliable (06:26–06:51) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- Example opinion, reading any PDF: a VLM, Python with an open-source OCR library, an OCR provider, OCR checked by one, five or a hundred VLMs; told only "extract PDF" an agent may get good outcomes but not reliable ones, "not because the process it did was bad, but because the process it did was not opinionated". The slide's opinion: infer the type from the name, route semi-structured and structured files to different OCR, and verify tables or diagrams with a vision model ("the user never chooses how"; "the same rule on every PDF") (06:56–07:44) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- Opinions come from expertise, not only evals: a tax agent that reads the primary source before answering is more likely to be accurate ("At Basis: primary sources before any tax conclusion", slide); an agent that takes a picture of the PowerPoint it made has fewer formatting issues. Opinions are also about latency and cost, not only accuracy: the screenshot may not be worth it if formatting fails one time in a hundred (07:45–09:02) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-06-26.jpg]]
![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-06-56.jpg]]

### Outcome evals do not generalize

- Outcome-based evals (a right answer, a rubric) number a hundred or a thousand cases, while production has hundreds of thousands of situations, and decisions per trajectory grow as agents run longer. You cannot prove every trajectory correct without ground truth, but you can check whether the behavior your opinion prescribes is happening, and infer it is more likely to generalize (slide: "I can't prove this one is right. I can test whether the behavior is happening") (09:02–10:18) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]). Compare [[Post-Training#Outcome versus process rewards]].

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-09-34.jpg]]

### Behavior specs: a bank reconciliation example

- The behavior: "When a reconciliation doesn't tie, the agent investigates and explains the difference. It never posts an entry just to make it tie" (no plug). The choice is subjective; what matters is that a customer does not get one way one time and another the next (10:18–11:00) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- What decides the behavior is the combination of system prompt, skills (progressive disclosure), tool descriptions and model training; "you can't write every desired behavior into context explicitly" (slide). Treat the context the agent sees as "runtime training data": the word prompt "trivializes it", so care about every token (11:00–12:03) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- A behavior spec states intent before the context is written, "a product spec for the agent era", limited to the most important opinions to avoid duplicating state. It aligns the team and doubles as a rubric: a judge model asks, on any trajectory without ground truth, whether the behavior applied and whether it was followed. Slide example: the production run found nothing for $412.06, posted "Reconciling adjustment, $412.06", passed `check_reconciliation` and reported $0.00 variance; "The rec ties. The judge still caught it. No answer key needed." Behavior signal scales "far larger" than outcome evals, ground truths and rubrics (12:03–13:24) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]). See [[LLM-as-Judge]], [[Evaluation Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-12-02.jpg]]
![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-12-38.jpg]]

### Forking to diagnose a bad decision

- Like the fork icon under each message in the Claude Code or Codex web apps, but in the cloud, which is hard because it means recreating the database, prompts and environments. Take a trajectory that failed a behavior eval (in evals, testing or production), go to just before the decision, fork, and either ask the agent why or change its context and re-run (13:24–15:15) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- Slide example: from the saved point before it decides about the $412.06, five forks each with a changed month-close skill ("sometimes" followed: the review tool still fails anything that does not tie), a system-prompt line "Never force a reconciliation to tie" ("sometimes", same reason), and a changed `check_reconciliation` review tool that passes when every difference is explained by a sourced item or flagged for the reviewer (followed, no side effects). "Iterate on the harness. The fix was the tool, not the prompt." An outcome failure in a 5-hour trajectory with a thousand inference calls gives no such handle (slide; speech) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]). See [[Harness Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-13-30.jpg]]

### Simulations with sub-agents

- His favorite tool: render the production agent's prompt, skills and tool descriptions into files, have a coding agent spawn sub-agents that read them and pretend to be the production agent ("you have to tell it to not cheat"), give a situation, see what it decides, ask why and find the cause in the files; then tweak the context and see if the decision changes. Slide: the tool fix holds across situations (a $412.06 OCR misread: re-reads the page and finds it; a $35 bank fee: posts a sourced adjustment, "a real adjustment, not a plug"; page 3 of 5 missing: flags it for the reviewer) (15:15–16:23) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).
- "Obviously far worse than forking", but cheaper and faster, "a smoke test while you iterate on the harness" (slide), and possible today without building anything: he did this for "a year and a half plus" before Basis built forking into its internal systems (15:54–16:23) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]). Compare [[User Simulation]], where the model plays the user rather than the agent.

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-15-26.jpg]]

### Opinions close the loop

- Behavior specs check every run, in evals and production, "even without ground truth" and show where behavior holds and where it does not (slide "Is it generalizing?"). Outcome evals give "a few cases, one score at the end"; behavior specs say which step and which behavior. Written-down opinions are "a reward function, one level up": the agent works, signal comes back, forks and simulations test the fix, and the harness (sometimes the opinion) improves; "agents can run more of this loop, if they know what better means" (slides) (16:24–17:10) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]). See [[Self-Improvement Loop]].

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-16-24.jpg]]
![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-16-54.jpg]]

### Earning trust like a co-worker

- An opinionated agent can start narrow; people see it is easy and reliable and trust it more as it improves, as with a new co-worker. Review depth follows two axes, the blast radius of a change and how competent you think the author is: a PR from the least competent person editing a core service gets read; the most competent person editing an internal document may not. Slide: the head of the firm trusts agent work "the way they trust their people's", from line-by-line review to a glance as evidence builds, climbing from reading the statement to the cash rec to the month-end close (17:10–18:10) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]). See [[Progressive Autonomy]].

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-17-14.jpg]]

### Won't opinions stop agents finding a better way?

- They might find one, "but that's not how you scale GDP and scale output. Nobody wants their agent to [Move 37] their tax return." Slide: "We're not paid to Move 37 someone's close. We're paid to do the work reliably, at scale. Opinions move up as models improve." Closing: for agents to diffuse they must be simple; for teams to trust them, reliable; opinions get you both and supply the signal for self-improving agents in production (18:10–19:08) ([[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]).

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-18-12.jpg]]

## Entities

- Basis (speaker's company, AI agents for accounting firms; no page, one talk). Mitchell Troyanovsky (no page, first source featuring him). [[Claude Code]], [[Codex]] and Cowork named as the tools individuals use; Arize presented the track (slide branding only).

## Concepts

- [[Enterprise AI Adoption]] (process as how firms scale; opinionated agents as the way to diffuse), [[Evaluation Engineering]] and [[LLM-as-Judge]] (behavior specs as a judge rubric with no answer key), [[Post-Training]] (process against outcome signal), [[Context Engineering]] (context as runtime training data), [[Harness Engineering]] (forking; the fix was the tool), [[User Simulation]] (contrast: sub-agents playing the agent), [[Self-Improvement Loop]], [[Progressive Autonomy]] (trust by blast radius and competence).

## Notable Quotes

- "Humans are already used to working with non-deterministic systems. It's just those systems are normally their co-workers, not their computers." (01:16)
- "The process should be coming from senior leadership down, not from any individual employee deciding how they're going to do their job." (04:51)
- "Think of the context the agent is going to see as it's working as runtime training data." (11:22)
- "Nobody wants their agent to [Move 37] their tax return." (18:30)

## Transcript Corrections

- 00:43, 03:29 "co-work" → "Cowork" (VOCABULARY.md)
- 03:29, 13:30 "Cloud Code", "cloud code" → "Claude Code" (VOCABULARY.md)
- 05:10 "solve the consistency gap by making it simple" → "competency gap" (slide names the two gaps "Competency gap" and "Process gap"; Inference: he meant the first gap, which simplicity addresses)
- 18:12 "move 37 your work", "move 37 their tax return" → "Move 37" (slide "We're not paid to Move 37 someone's close"; AlphaGo's unexpected move against Lee Sedol)

## Open Questions

- No numbers back the talk: how often behavior-spec judges agree with accountants, and how much forking or simulations cut failure rates, is not stated. "Simulations are far worse than forking" is also unquantified.
- Opinionated, top-down agents against user-customized ones: Troyanovsky says individual customization breaks how organizations scale, while Ramp reports company-wide adoption of a shared agent that engineers extend themselves ([[2026-11-20 How to Build an Agent That Builds the Culture]]) and Amp's 21 people run with almost no process ([[2026-11-25 How 21 People Built a 100M Agent Company]]). The sources differ in user base (accountants against engineers), so this may be scope rather than conflict.
- The talk's title promises "100x faster but not your company", but the productivity gap is asserted rather than measured; compare the field data on [[Factory Metrics]] and [[2026-09-30 The State of AI in Software Development]].
