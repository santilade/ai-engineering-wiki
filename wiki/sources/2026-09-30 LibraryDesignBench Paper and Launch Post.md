---
type: source
created: 2026-12-06
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]", "[[raw/software-factories/web/orlanski-library-design-bench-launch]]", "[[raw/software-factories/web/librarydesignbench-site]]"]
related: ["[[SlopCodeBench]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Harbor]]"]
supersedes: []
superseded_by: []
tags: [software-factories, paper, benchmarks, library-design, code-quality, ai-slop]
aliases: [Can Agents Design Libraries for Agents, LibraryDesignBench Paper, LDB Paper]
---

Paper "Can Agents Design Libraries for Agents?" (arXiv 2609.36730, v1 dated 29 Sep 2026) by Gabriel Orlanski and six co-authors, with its launch blog post (2026-09-30) and the benchmark site ldbench.com. LibraryDesignBench (LDB) scores a library that an agent wrote only by how correct and how simple the programs are that other agents write with it. LibraryUseBench (LUB) uses the same problems with the human-written library fixed ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]; [[raw/software-factories/web/orlanski-library-design-bench-launch]]; [[raw/software-factories/web/librarydesignbench-site]]).

## Summary

- Sources: the alphaXiv markdown export of the paper (rough layout; figures appear only as labels), the launch post (interactive charts not captured), and the text of the landing page ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]; [[raw/software-factories/web/orlanski-library-design-bench-launch]]; [[raw/software-factories/web/librarydesignbench-site]]).
- Authors: Gabriel Orlanski, Avi Trost, Frederic Sala and Aws Albarghouthi (University of Wisconsin–Madison), Alex L. Zhang (Massachusetts Institute of Technology), Vincent Sunn Chen and Frederic Sala (Snorkel AI), Ludwig Schmidt (Stanford University) ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Premise: agents will soon be the main users of libraries, so a library should be judged by how little code agents need to write correct programs with it, not by how it reads to a person ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- Main results: the best designer (Opus 5.5) scores 48.9, 2.3 points above the human-written production library (46.6); designers copy the design of the production library on 11 of 15 tasks; extra code comes mostly from rigid or verbose interfaces, not from missing features ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The same group makes [[SlopCodeBench]]. The later post [[2026-11-12 Slop Is Moving Up the Stack]] uses LDB and LUB for its claim that slop has moved to design and reuse.

## Key Points

### Why a new benchmark

- Tests check only that a library is correct, not that it helps the agents that use it. Grading an interface against a spec needs signatures, and signatures prescribe the design that the benchmark wants to measure. Human review measures what humans prefer. "The only faithful way to evaluate a library written for agents is to observe agents use it" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

### Design of LibraryDesignBench

- Two phases ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]):
  - Design Phase: the agent under test writes a full library from an instruction that lists the required functions and gives two or three example uses. It gets no interfaces, no signatures and no tests. The instruction says that the main users will be coding agents and that senior engineers will review the work. The library must be packaged so that it installs.
  - Evaluation Phase: fixed implementer agents solve the task's problems with the library. Every problem must be solvable with or without a library.
- The example uses in the instruction come from the task's own evaluation problems, and these "visible" problems stay in the scored set ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The library itself is never scored: not its code, its size or its own tests. It only has to build ([[raw/software-factories/web/librarydesignbench-site]]).
- Size: 15 library-design tasks and 242 downstream problems in four languages ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]):

| Library name | Language | Production library | Domain | Problems |
| --- | --- | --- | --- | --- |
| canon | Python | pydantic | Schema validation | 14 |
| pyda | Python | pandas | Dataframes | 21 |
| roadkill | Python | uxsim | Traffic simulation | 16 |
| sapi | Python | fastapi | HTTP API framework | 11 |
| simu | Python | simpy | Discrete-event simulation | 13 |
| uglypie | Python | beautifulsoup4 | HTML parsing | 11 |
| heretical | TypeScript | dompurify | HTML sanitization | 22 |
| arazu | Rust | rapier | Rigid-body physics | 22 |
| clirs | Rust | clap | CLI construction | 13 |
| npr | Rust | ndarray | N-dimensional arrays | 20 |
| rubberband | Rust | tantivy | Full-text search | 20 |
| weft | Rust | chumsky | Parser combinators | 14 |
| plaid | Haskell | megaparsec | Parser combinators | 15 |
| umami | Haskell | unagi-chan | Concurrent channels | 20 |
| wapi | Haskell | servant | Typed web APIs | 10 |

- Implementers: GPT-5.6 Luna on Codex, DeepSeek V4.1 Flash on mini-SWE-agent and GLM 5.3 Flash on mini-SWE-agent, at high reasoning, one attempt per problem, same prompt ([[raw/software-factories/web/orlanski-library-design-bench-launch]]; [[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]). The paper calls them "less capable user agents" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The implementer prompt is prescriptive on purpose: the solution must be a "thin adapter" around the library; the agent must read the README, docs and examples, map each requirement to a library entry point, and audit each hand-written function, loop and branch. The aim is to measure how far the library can be exploited, not whether the implementer sees that a library helps ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Limits: no internet (only model-provider APIs); 4 hours to design a library; 1 hour and $2.50 per problem. Unfinished solutions are scored as they are, which affects 1.7% of trials ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Each designer makes 3 libraries per task (45 libraries). 242 problems × 3 libraries × 3 implementers = 2,178 trials per designer setup ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- Two baselines use the same implementers: no library (with a separate prompt), and the human-written production library. Each problem and implementer pair runs three times ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- Problem construction: seeded by real uses of the library in permissively licensed repositories; an extraction agent reduces the seed to a minimal program; a rewriting agent writes a library-free equivalent and a test suite on which both must agree; library experts review each problem, rewrite its instructions and strengthen its tests; a second expert audits each review ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

### Scoring

- Score of one solution = (fraction of tests passed)² × simplicity. Scores are reported multiplied by 100 ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The pass fraction is squared to weight correctness more: 80% of tests at the reference size scores 0.64, below 100% of tests at 1.5 times the reference size (0.67) ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Simplicity is the mean of four ratios, reference value divided by solution value, each capped at 1: source lines of code, cyclomatic complexity, cognitive complexity and Halstead volume. A solution twice the size of the reference on every metric scores 0.5. A solution that beats the reference gets no extra credit ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The reference solution is a fixed program per problem, written with the production library by library experts with agent help, for idiomatic use, not code golf ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- A library that cannot be installed scores 0 on all its problems. A solution with syntax errors, or no solution, has simplicity 0 ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The library score is the mean over problems and implementers; the benchmark score is the mean over 3 libraries per task, with tasks weighted equally. The 95% confidence intervals describe reruns of this fixed task set; with three libraries per task, "nominal coverage is not guaranteed" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

### Results: designers

- Table 1 of the paper (designers run in mini-SWE-agent unless a harness is named; "% Pass" is the mean share of tests passed) ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]):

| Designer (harness) | Score [95% CI] | % Pass | Simplicity | Cost per library | Implementer cost per problem |
| --- | --- | --- | --- | --- | --- |
| Opus 5.5 | 48.9 [48.0, 49.9] | 86.6 | 64.5 | $9.62 | $0.174 |
| Fable 5.1 | 47.5 [46.4, 48.5] | 86.1 | 62.7 | $14.81 | $0.198 |
| Production library (baseline) | 46.6 [46.1, 47.2] | 85.4 | 61.5 | none | $0.240 |
| GPT-6 Astra | 45.1 [44.3, 45.8] | 85.7 | 58.7 | $3.63 | $0.155 |
| GPT-6 Astra (Codex) | 44.1 [43.4, 44.9] | 85.4 | 58.5 | $4.51 | $0.194 |
| Kimi K3 | 44.0 [43.0, 45.0] | 86.0 | 58.6 | $8.70 | $0.176 |
| GLM 5.3 | 41.8 [40.8, 42.9] | 84.1 | 57.1 | $21.06 | $0.234 |
| Fable 5.1 (Claude Code) | 39.9 [37.4, 42.4] | 84.9 | 58.3 | $14.39 | $0.211 |
| Grok 4.6 | 39.7 [38.6, 40.7] | 84.6 | 54.1 | $2.63 | $0.225 |
| GPT-5.6 Sol (Codex) | 39.5 [38.4, 40.5] | 84.1 | 52.9 | $2.14 | $0.199 |
| GPT-6 Sol | 38.5 [37.8, 39.2] | 85.2 | 51.6 | $0.30 | $0.150 |
| No library (baseline) | 34.4 [33.9, 34.9] | 86.4 | 46.3 | none | $0.098 |
| DeepSeek V4 Pro | 31.2 [30.4, 32.1] | 84.9 | 42.0 | $0.31 | $0.175 |

- Correctness does not separate designers: every setup passes 84.1% to 86.6% of tests, and no library reaches 86.4%. Score differences come mainly from how simple the downstream solutions are ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The production library adds 12.3 ± 0.4 points over no library, at $0.14 ± $0.02 more per problem ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Opus 5.5 exceeds the production library by 2.3 points (4.9% relative). Fable 5.1 roughly matches production ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]; [[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- A library can make things worse: the libraries of DeepSeek V4 Pro score 9.2% below no library. Harm is most common in Haskell, where agent-written libraries score below no library in about 70% of the 33 (designer, Haskell task) pairs ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- On the 3 tasks where no library beats the production library, the libraries of Opus 5.5 trail no library by 3.2 points ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The harness changes the score: Fable 5.1 scores 47.5 in mini-SWE-agent and 39.9 in Claude Code; GPT-6 Astra scores 45.1 in mini-SWE-agent and 44.1 in Codex ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- All three implementers agree on the top three designers (Opus 5.5, Fable 5.1, GPT-6 Astra) and the last (DeepSeek V4 Pro); none favours its own model family ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

### Results: agents copy human designs

- On 11 of 15 tasks, designers reproduce the abstractions of the production library. The authors assessed this by inspecting the libraries, with agent verification ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Example: in `clirs`, GPT-6 Astra and Fable 5.1 copy the builder style of clap, not its shorter derive macro. The reference solutions use the derive pattern ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The copied patterns are the same ones that implementers used when they had the production library ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).

### Results: why implementers write extra code

- Audit: 810 partially passing solutions that are longer than their reference, 135 per designer from six mini-SWE-agent designers. One GPT-5.6 Luna agent classifies each failure by the smallest library change that would prevent it ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Categories ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]):
  - Coverage: nothing close to the needed capability exists.
  - Correctness: the capability exists but has a bug.
  - Rigidity: it nearly fits but cannot be adapted (fixed policy, closed data model, monolithic operation, excluded scope).
  - Verbosity: it fits but needs excess code (verbose interface, unpackaged composition, shape mismatch, repeated declaration).
  - Deliverability ("underused library" in the post): a simpler path exists, but the implementer did not find it, did not recognize it, or missed a fact needed to use it.
- Excess code: 82% of primary causes are limits of the library (661 of 810). Rigidity and Verbosity account for 64%; Coverage for 14%. The two largest leaves are "fixed policy" (215) and "unpackaged composition" (162) ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Failed tests: an underused library leads at 43% (347 of 810), and over half of those are an "incomplete contract" (188): the implementer found the capability but not a precondition or default needed to use it ([[raw/software-factories/web/orlanski-library-design-bench-launch]]; [[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Agent-written libraries often implement only the exact functions that the spec names. In `clirs`, 24 of 33 libraries do not easily support long-option prefix inference; on problems that need it, those libraries score 16.7 points lower ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- In a separate author analysis, 41% of 13,562 hand-labelled lines that implementers rebuilt in 180 solutions redo functionality that the library shipped but "hid or broke" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- When the interface is too rigid, agents reimplement functions that the library provides, and add bugs ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).

### LibraryUseBench: how agents use a production library

- LUB fixes the library to the production library and varies the implementer. The prompt is minimal: use the library, write as little code as possible. The problems and the scoring formula are the same as in LDB; all models run in mini-SWE-agent at high effort ([[raw/software-factories/web/orlanski-library-design-bench-launch]]; [[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The paper evaluates 8 models: the three LDB implementers plus Opus 5.5, Opus 5, Sonnet 5, GPT-5.6 Terra and DeepSeek V4 Flash. Opus 5.5 scores best at 66.9. Library use without instruction scales with model capability ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The post adds that Sonnet 5.5 is close behind Opus 5.5 at just over half the cost per problem, and that GPT-6 Luna is the cheapest model but passes only 71% of tests ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- Even with the production library and the prescriptive prompt, the LDB implementers reach a simplicity of only 61.5, so part of the gap to the reference comes from the implementer, not from the design ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Prompt and effort study on GPT-5.6 Luna (Codex) ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]):

| Lever | Setting | Score | % Pass | Simplicity | Cost per problem |
| --- | --- | --- | --- | --- | --- |
| Effort (default prompt) | Low | 27.8 | 51.4 | 83.2 | $0.023 |
| Effort (default prompt) | Medium | 38.9 | 69.6 | 72.5 | $0.055 |
| Prompt (high effort) | Minimal | 37.0 | 85.9 | 48.7 | $0.082 |
| Prompt (high effort) | Low | 36.5 | 87.3 | 46.4 | $0.105 |
| Prompt (high effort) | Medium | 44.3 | 85.7 | 57.3 | $0.111 |
| Default prompt, high effort | | 45.5 | 84.5 | 60.4 | $0.149 |

- More prescriptive prompts raise the score by 23% relative, and higher reasoning effort by 63% relative. "Prescription drives library use while effort drives correctness" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Under the minimal prompt, 24% of Luna trials never open the library and another 24% only list it or print its version. Every skip is on a well-known library (85% of bs4 trials, 76% of pandas trials), and 92% of those solutions still import it from memory ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- 36% of the library symbols that the reference uses are never seen under the minimal prompt, against 5% under the default prompt ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- "Agents verify the API they remember": 64% to 87% of grep patterns are identifier-shaped, and only 16% to 20% share a word with the task. Capabilities that the agent does not recall go unused ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The audit step of the default prompt "is mostly stated rather than performed": after the first clean run, 56% of trials mention an audit in their reasoning, but only 40% read the library again ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Low effort concludes early that the library lacks a capability: 88% to 91% of the first "library lacks X" claims come before the first write, and in a hand-labelled sample of 150 trials only 22% to 38% follow a grep for that capability. Example: a low-effort grep piped through `head -100` cut off the relevant lines; the agent concluded that stemming was not built in and scored 0, while six medium-effort and high-effort attempts scored 79 to 96 ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- High effort reads 14.8 distinct library files per trial; low effort reads 2.0 ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

### Agent-first guidance for designers

- Test: GPT-6 Astra (Codex, high) designs each library with and without a guidance prompt appended to the unchanged spec. The prompt says that only coding agents will use the library and asks the designer to ([[raw/software-factories/web/orlanski-library-design-bench-launch]]):
  - write first the programs that downstream agents would want to write, then design the API to match them;
  - have fresh subagents solve tasks with the library, and fix the library where they write extra code or guess a name wrong;
  - ship those programs as runnable examples.
- The prompt calls this style "neuralese" and states preferences: one verb per intent, defaults that match the common case, edge cases inside the call, dense examples over prose, "big flat surfaces over layers" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Result: the score rises from 44.1 to 46.4, just below the production library (46.6) and Opus 5.5 with the standard prompt (48.9). It improves for all three implementers and three of four languages. Simplicity contributes +2.5 points and correctness −0.9 ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Guided libraries reproduce 13.4% of the exported names of the production library, against 19.4% without guidance. In `clirs`, builder chains become single task-level calls ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Cost: guidance nearly doubles the design cost ($8.24 against $4.51); cost per problem does not change. The test covers the combined intervention, not each part ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The authors' conclusion: designing libraries for agents is not the same as designing them for humans, and "remains an open problem" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

### Limits stated by the authors

- The score does not measure the library's own correctness, security, runtime speed or maintainability. It measures only how correct and simple the programs built on it are, for these tasks, implementers and budgets ([[raw/software-factories/web/librarydesignbench-site]]).
- Reference programs are not uniquely optimal. The benchmark favours workloads with opportunities for reuse ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- The failure audit: each solution was audited once by one model, from the same family as one implementer, without human labels or an agreement check, and without running the proposed path. The shares describe partially passing solutions only ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Of 28,314 Evaluation Phase trials, 1.7% ran out of time or budget and in 0.6% the library failed to install. Dropping these trials raises the mean score by at most 1.2 points per arm and does not change the order of the no-library, agent-written and production arms ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).

## Entities

- [[SlopCodeBench]]: the wiki page that also covers LibraryDesignBench and LibraryUseBench. The paper cites the SlopCodeBench work (Orlanski et al., 2026) as related work on long horizons ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]). See [[2026-03-25 SlopCodeBench Paper]].
- Passing mentions: Gabriel Orlanski, Alex L. Zhang, Avi Trost, Vincent Sunn Chen, Frederic Sala, Aws Albarghouthi, Ludwig Schmidt, University of Wisconsin–Madison, MIT, Stanford University, Snorkel AI (Open Benchmarks Grant), DARPA, NSF, Prime Intellect, the SprocketLab GitHub organization, [[Harbor]] (runs one Docker image per task), mini-SWE-agent, Codex, Claude Code, and the models named in the tables above.

## Concepts

- [[Agent Benchmarks]]: a benchmark that scores an artifact only through downstream agent use, with no-library and production-library baselines and rerun confidence intervals.
- [[AI Slop]]: reimplementation instead of reuse grows "the codebases later agents must work in" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]). The later post [[2026-11-12 Slop Is Moving Up the Stack]] calls this the newest form of slop.
- Inference: the prompt study is evidence, on one model (GPT-5.6 Luna), that instructions decide how much of a library an agent uses, and that reasoning effort decides correctness. The [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] talk cites the LDB and LUB numbers from the later post, not from this paper.

## Notable Quotes

- "The only faithful way to evaluate a library written for agents is to observe agents use it." ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]])
- "Agents verify the API they remember." ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]])
- "Prescription drives library use while effort drives correctness." ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]])
- "Moving away from human designs helps, but we still haven't found what the design agents prefer." ([[raw/software-factories/web/orlanski-library-design-bench-launch]])

## Open Questions

- Fable 5.1 in Claude Code: the paper table and the site FAQ give 39.9; the site leaderboard gives 42.6 ± 2.5. GLM 5.3: the paper gives 41.8; the site leaderboard gives 41.9. Inference: the leaderboard may hold newer runs than the paper; the site gives no date ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]; [[raw/software-factories/web/librarydesignbench-site]]).
- The paper's introduction says that guidance raises the score by 2.3 points "mainly from 6.8% higher simplicity"; its appendix and the post give +2.5 points from simplicity and −0.9 from correctness. The two statements use different units, and the paper does not connect them ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]; [[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- The paper evaluates 8 models on LUB; the post also names Sonnet 5.5 and GPT-6 Luna, and the later post [[2026-11-12 Slop Is Moving Up the Stack]] lists 12 models. LUB scores other than 66.9 for Opus 5.5 are in charts that the raw files do not capture ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]; [[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- The post says 9 frontier models in 11 designer setups; the 45 libraries are per setup ([[raw/software-factories/web/orlanski-library-design-bench-launch]]). The 28,314 trials in the paper's appendix equal 13 arms × 2,178 (Inference: 11 designer setups plus the two baselines) ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
- Opus 5.5 beats the production library on average, but designers mostly copy the production design, and the reference solutions are written for the production library. Inference: the benchmark does not yet show what a library designed from first principles for agents looks like; the authors say the same ([[raw/software-factories/web/orlanski-library-design-bench-launch]]).
- Implementers are three smaller models. The paper says scores are not "a consumer-independent library ordering" ([[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]).
