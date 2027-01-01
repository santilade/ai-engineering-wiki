---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]"]
related: ["[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Retrieval Engineering]]", "[[Human Evaluation]]", "[[Agent Benchmarks]]", "[[Text-to-Query]]", "[[Hybrid Search]]", "[[User Simulation]]"]
supersedes: []
superseded_by: []
tags: [evals, synthetic-data, test-generation, retrieval]
aliases: [How to Test AI Agents When No Benchmark Exists, Write the Answer First]
---

A 20-minute breakout at AI Engineer New York (13 October 2026; posted 22 October 2026) by Nathanael Weill, who leads a team building AI agents at Air Canada. With no public benchmark and little expert time, he writes the answer first: start from a known answer, generate the input from it, and check in code whether the agent finds its way back. It took a 2024 telecom RAG project from one expert-graded trial a week to dozens of automated tests a day, and gave a supplier-contract review agent five ways to build a test set. He avoids LLM judges wherever code can check. Slides say "Inspired by a true project. Names and details changed. Numbers are real." Video: https://www.youtube.com/watch?v=c_SPW__jF9w

## Key Points

### No benchmark, no experts

- Agents built for one airline task have no public benchmark, and the builders are data scientists and AI engineers, not domain experts; the experts sit in busy business units with limited time (00:47–01:41) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

### The 2024 lesson: a telecom RAG assistant

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-01-52.jpg]]

- A Q&A assistant for telecom engineers over about 10,000 standards and vendor documents; "a good result" was the right answer from the right page. Four teams had the same documents and task; only his worked, and "I still don't know why the other teams didn't succeed. I only know what we did" (01:52–03:28) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-04-38.jpg]]

- Finding the right page gave the right answer about 90% of the time, so retrieval was the problem. Each week they added a part from the papers (better parsing, re-ranker, query rewriter, chunker, HyDE, reasoning steps) and quality stayed flat; each fix broke something else (03:28–04:43) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).
- Grading was a weekly meeting: five chatbots on a giant screen, the same question to each, experts picking a favourite, often disagreeing and sometimes looking answers up. Budget: one trial a week (04:47–05:52) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). See [[Human Evaluation]].

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-05-52.jpg]]

- Flip it (a well-known RAG technique, "I didn't invent it"): pick a page, have an LLM write a question about it, have the agent search, and check in code whether it found that page. "No longer opinions" (05:52–06:33) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). See [[Retrieval Engineering]].

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-06-46.jpg]]

- From 1 try per week to dozens per day: every change got a score, kept if it went up, dropped if it went down. Removing complexity helped; what mattered was the embedding model, the chunking and the BM25 alpha, and expert-graded accuracy rose week by week (06:46–07:30) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). See [[Hybrid Search]].

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-07-30.jpg]]

- His axiom: "If you can't tell whether a change helped, you can't make the agent better." His team had a test set; he is fairly sure the others had none (07:14–07:46) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

### Supplier-contract review at Air Canada (2026)

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-07-46.jpg]]

- Experts check every supplier contract clause by clause against Air Canada's rules and return flags (not compliant, needs rewriting). Slow reviews delay supply; a missed clause can backfire. What is new compared with 2024: the agent spots problems rather than answers questions, each flag needs the rule that proves it, and it writes a fix or leaves the clause alone (07:46–09:03) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-10-58.jpg]]

- Four steps, each needing its own test: Spot (is there a problem in this clause? classify each section by domain), Find (which rule or past contract proves it; the RAG search test covers this one), Write (draft the amendment), Decide (flag it or leave it alone) (10:08–10:59) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

### Five ways to build a test set, no expert needed

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-11-58.jpg]]

- (1) Past decisions as answers: diff the original contract against the signed one; the agent should raise the same flags. It failed in practice because the teams keep only the last version, not the originals or the negotiation history (11:58–12:31) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-12-46.jpg]]

- (2) Choose the answer, then write the contract: take a rule (for example a liability cap of at least $1M), write a clause that breaks it (cap = $500K), have an LLM generate the contract around it, and check the agent flags that clause (exact match). Rules came from experts, documentation and the team's own: 43 rules gave 275 tests with answers known before any ran. Coverage depends on knowing the rules (12:46–13:39) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).
- (3) Take a good contract and break it: remove a clause from a signed contract and expect a "something is missing" flag, mixed with untouched contracts that should raise no flag. Hard, because suppliers use different templates; it showed the agent missed most removed clauses, "a very very strong benchmark" (13:39–14:42) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-14-46.jpg]]

- (4) Check how the answer moves when there is no right answer: rename a party, reorder the clauses, run it again; code checks the flags stay the same. Finding: same contract, 5 runs, 1 in 3 judgments changed (14:46–15:38) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). Inference: these are metamorphic or invariance tests.

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-15-38.jpg]]

- (5) Turn one example into many: the experts' own templates have blanks ("Notice: [N]; Pay: [terms]"); fill them with arrays of values, some tuples breaking rules and some not, so code knows which should be flagged. The most powerful and hardest; it produced more varied contracts, checked the way reviewers work (15:38–16:29) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

### Avoid LLM judges when code can check

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-16-28.jpg]]

- From four weeks (beta feedback after the code had moved on) to five minutes (a scripted run where code matches each finding to a planted problem). Cheapest check first: exact match, code, AI judge, human. Because the answer was written first, none of the five steps needed an AI judge (16:29–16:41) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). See [[LLM-as-Judge]].
- LLM judges added "so much noise" compared with the agent itself that fixing the judge was "almost as hard as solving the right problem"; prompt and harness tuning and fact checking took too much work and they found no judge that worked for this project (16:41–17:28) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).

![[raw/assets/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei/00-18-26.jpg]]

- The same trick beyond contracts: trajectory (write the expected ordered tool calls, such as get_weather → book_court → send_invite, generate a scenario that needs them, let an LLM play the user, check the order in code), text-to-SQL (pull a slice of data with a query you wrote, generate the question in plain text, compare rows) (17:29–18:07) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). See [[Text-to-Query]], [[User Simulation]].
- Sometimes they re-engineered the agent to fit this paradigm, moving away from the original design because it could not be evaluated (18:07–18:26) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]).
- Expert feedback goes into better tests (better prompts, better ways to remove clauses), not straight into fixing the agent. Generated tests "are a starting point, not a ship decision": a person still checks every change (18:27–19:23) ([[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]). See [[Eval Datasets]].

## Entities

- Air Canada (speaker's employer) and Arize (event sponsor) are plain mentions; Nathanael Weill has no page.

## Concepts

- [[Eval Datasets]], [[Evaluation Engineering]], [[LLM-as-Judge]], [[Human Evaluation]], [[Retrieval Engineering]], [[Hybrid Search]], [[Text-to-Query]], [[User Simulation]], [[Agent Benchmarks]].

## Notable Quotes

- "If you can't tell whether a change helped, you can't make the agent better." (slide 07:30)
- "Generated tests are a starting point, not a ship decision." (slide 19:00)

## Transcript Corrections

- 00:12 "Nathaniel" → Nathanael (title, slide)
- 00:12 "this station" → "this session" (context)
- 05:52 "This abiding that is well known" → this technique, well known (context; unclear wording paraphrased)
- 12:46 "Arcada" → Air Canada (context)
- 13:39 "the rug" → the RAG (context)
- 17:29 "eat some hand points" → hit some endpoints (context, slide "Tool calls, in order")
- 17:55 "Test to SQL" → text-to-SQL (slide)
- 18:53 "a rise" → Arize (slide sponsor logo)

## Open Questions

- The numbers (43 rules, 275 tests, 1 in 3 judgments changing, four weeks to five minutes) are from a project whose names and details were changed; accuracy figures for the contract agent are not given.
- Against the wiki's synthetic-data caution ([[Lyft]]: "Don't simply prompt LLM to generate 50 test queries", seed from real logs; Sean Cai: realism must come from real work) (see [[Eval Datasets#Where cases come from]]): Weill's planted cases start from generated contracts and known rules, not production traffic; he keeps experts for the final check but does not measure how representative the generated contracts are.
- Against judge-first practice: he found no usable LLM judge for the contract agent, while Arize, Braintrust and others build on calibrated judges (see [[LLM-as-Judge]]).
