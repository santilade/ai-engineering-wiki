---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]", "[[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-02-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-06-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-17-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-19-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-38-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-44-10.jpg]]"]
related: ["[[Harbor]]", "[[Arize Phoenix]]", "[[Arize AI]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Agent Sandboxing]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Reward Hacking]]", "[[Skill Evals]]", "[[Tool Engineering]]", "[[LLM-as-Judge]]", "[[Claude Code]]", "[[Codex]]", "[[verifiers]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Modal]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, benchmarks, sandboxes, observability, workshop]
aliases: [How to Test Your Agents on Real Tasks With Harbor, Xander Song Harbor Talk, Harbor with Phoenix]
---

A 56-minute discussion-style workshop by Xander Song, an engineer at [[Arize AI]] who maintains [[Arize Phoenix]] and OpenInference, at AI Engineer New York (12 October 2026, Turing Room; posted 26 October 2026). He explains [[Harbor]], an open-source framework for evaluating agents on realistic tasks with real data in isolated sandboxes (tasks, Docker environments, verifiers and rewards, trials and jobs, oracles, ATIF trajectories), then shows how the Phoenix team runs it on Daytona and with Phoenix to test a prompt change that steered agents toward a new SQL tool ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). Video: https://www.youtube.com/watch?v=kRJjSOYqW0I

Song says he is "not a maintainer of Harbor", only "an avid power user" (01:16). Harbor's design is described from that user's view; the Phoenix half of the talk is a vendor demo of his own product, and its numbers are vendor-reported.

## Key Points

### Harbor in one picture

- Theme: "shipping based on evidence rather than vibes" (00:38). Harbor feeds natural-language task instructions to an agent "running in a fresh sandboxed environment with real data", then task-specific verifiers check that the agent "produced the intended side effects inside of the environment" and emit a reward, typically binary (01:28–02:08) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Why it works: if task, data and verifier are realistic and correct, you hold them constant and change only the agent, so one run says whether a change was an improvement or a regression; many tasks covering the agent's capabilities "close the loop" ([02:08](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=128s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

![[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-02-08.jpg]]

### Architecture: task, trial, verifier, reward

- Slide "Harbor architecture" (06:08): a **dataset** holds **tasks**; each task is a directory with `task.toml`, `instruction.md`, `environment/`, `solution/` and `tests/`. A **trial** builds the environment (Docker) with an **agent or oracle** and the **data**; at end state a **verifier** (`tests/test.sh`) runs and writes a **reward** (`reward.txt`) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- The environment is "typically" a Dockerfile seeded with task data; Harbor is agnostic to the data (a SQLite file, or for coding agents a git repository at a commit) (04:03) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Trials are independent executions of a task, a configurable number per task, "to account for the fact that LLMs are stochastic"; each builds a brand-new container (05:02) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- A **job** is the whole pipeline: every task in a dataset, N trials each, verifiers, rewards and collected trajectories (06:38) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- **ATIF** (Agent Trajectory Interchange Format) is Harbor's optional JSON tracing spec for the agent's internal steps, "for debugging purposes and for logs" (06:08) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

![[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-06-08.jpg]]

### Oracles: validate the pipeline before paying for tokens

- An oracle is "just a solution to your task", a script dropped into the environment instead of the agent. It lets you check that the data is good, the environment is configured and the verifiers work "before you spend any money on tokens for an agent" ([07:10](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=430s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Song says oracles let you "vibe a little harder": you gain confidence in verifiers "without necessarily reviewing them line by line" (09:18) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

### Worked example: fix a failing migration

- Instruction: a user message ("this migration is failing, could you fix it?"); environment: a database file, DDL and source code with an up migration seeded to fail; tests: run the up migration, expect exit code 0, check the expected columns and indexes; solution: the literal fix script (07:58–09:18) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Anti-cheating: in local Docker, the verifiers are mounted into the container only after the agent finishes, so the agent has no access to verifiers or solutions during the run ([10:28](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=628s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). See [[Reward Hacking]].

### Verifiers as black-box integration tests

- Canonical verifiers "don't know anything about the agent at all. All they care about is what the agent leaves behind"; verifiers that peek into the ATIF trajectory are possible but not canonical (10:48) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- The parallel is integration tests that are agnostic of the implementation behind an API: they let you "refactor under green", holding tasks constant while you change the agent completely ([11:53](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=713s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- The team came to this "through the pain" of tests coupled to implementation: changing a tool broke tests even though the agent's real function still worked. They are now consolidating skills across three agent surfaces (MCP, CLI, a server-side agent) and need tests that hold across all of them (12:57–14:11) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

### Scale: one container per trial

- Every task-trial runs in its own container, so the pipeline is "completely horizontally scalable" and fits sandbox providers such as Daytona, Modal or E2B. The team uses Daytona and says it "runs quite fast with like 200 concurrent workers" (14:21–15:39) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Slide "Scale horizontally" (illustrative grid, not a real run): four tasks (`fix-migration`, `tune-query`, `add-endpoint`, `patch-cve`) × two agents (`claude-code · opus-5`, `codex · gpt-5`) × three trials, cells 1, 0 FAILED or ! TIMEOUT; per-task pass@3 shown as 5/6, 3/6, 6/6, 2/6; per-agent pass@3 4/4 and 3/4 tasks ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- pass@k here means "did I pass after three attempts" (15:39) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

![[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-17-04.jpg]]

### How Harbor runs (Q&A)

- Harbor is a CLI that runs on a host (a laptop, or a GitHub Actions runner in CI), not inside the environment; it orchestrates containers locally in Docker by default or on a sandbox provider at scale ([25:39](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=1539s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- "It's all driven by scripts": a script to start the task, one for the verifiers, one for the oracle. The contract with Harbor is "did I put my scripts in the right place?" (26:38–27:36) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Anything that fits in a Docker image can run; Harbor can also run multiple Docker images (31:19) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Weak spot: there are no linters a coding agent can rely on to check the directory contract; "the best that you can do is you can download Harbor's skills" to set a project up (54:51) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Harbor has its own open-source UI that runs locally and a hosted web service, so Phoenix is optional (20:10) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

### Distributed systems and data size (Q&A)

- For a system that is not a single node (S3 and other services), Song has no tested answer: "that's probably harder". His idea is to carve the agent out behind a stable interface; mocking S3 calls puts you back "in the world of mocking stuff", which Harbor was meant to escape (29:24–31:19) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Data size: the team does not evaluate on a full database; Claude trims a shared SQLite file to what a task needs and pushes it to cloud storage. Use a full database only when performance on a full system is what you test (31:49–32:19, 55:18) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- "The data is the hard part ... the more realistic your data, the better" it uncovers realistic issues ([55:18](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=3318s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

### Harbor with Phoenix (vendor description)

- Phoenix maps Harbor primitives to its own: datasets to datasets, jobs to experiments, trials recorded, rewards to evaluations, and ATIF trajectories converted to OpenInference traces (17:04–18:02) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Slide "ATIF → OpenTelemetry" (19:20): a Harbor trial result (`task: fix-migration · reward: 1`) and its ATIF (`agent` name `claude-code`, model `claude-opus-5`; a step with `prompt_tokens: 17,933 · cost_usd: 0.02`; a tool call `bash "make test"` → "3 passed in 1.42s") become an OpenInference span tree: `harbor.trial` (CHAIN) → `claude-code` (AGENT) → `iteration 2` (CHAIN) → `claude-opus-5` (LLM) and `bash` (TOOL) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- OpenInference is a set of semantic conventions on top of OpenTelemetry; Song says Arize recently donated the spec to the Cloud Native Computing Foundation and the OTel working group (18:44) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). Inference: "cloud native" means CNCF; the wiki has no other source for the donation.
- Claimed Phoenix value over Harbor alone: versioned task datasets, experiment tracking with metric charts, task-level job comparison, trace drill-down, and skills, CLIs and an MCP server for Claude, Codex and Cursor (19:40–20:10, 32:49) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-19-20.jpg]]

### How the Phoenix team uses Harbor

- Three agent surfaces to test: a coding agent with the Phoenix CLI, a coding agent with the Phoenix MCP server (both reach REST or GraphQL), and PXI ("Pixie"), Phoenix's server-side agent with MCP access and a bash emulator (22:06–23:03) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Phoenix runs on a single node ("a Grafana-like architecture"), so the team puts the whole server in Docker with a SQLite file of realistic data, a test client instead of the browser, the CLI and skills on the file system. In Harbor runs the user's instrumented app and OTLP ingest disappear: the database is seeded as if the app had already sent traces (23:31, 51:51) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Example task: "find some hallucinated LLM calls from the last week of my traces and add them to a data set". Verifiers hit a REST endpoint or query the SQLite file to check the expected row was written (24:01–24:58) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- The unit under test is not the coding agent, which they do not change, but the hybrid of Claude Code plus their MCP server, skills, CLI and APIs; that is why it all goes into one environment and is evaluated together (52:18–53:21) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

### Case study: steering agents to a SQL tool

- Problem (33:21, slide "Costly aggregates"): questions such as "busiest day" or "cost per model" have no aggregate REST route or GraphQL resolver, so agents paginated through the APIs and aggregated themselves, costing many tool calls. The team added a read-only SQL tool to the MCP server, but agents then did not know which of REST, GraphQL and SQL to use ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Fix: a prompt edit in `BASE_INSTRUCTIONS.xml`, replacing "Inspect live data — load the relevant skill, load its reference, then query (e.g. phoenix-gql) before summarizing" with "Counts, rates, groupings, and other aggregates are one analytics SQL statement (executeSql); reach for GraphQL only for what SQL cannot express" ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). See [[Tool Engineering]].
- Dataset: Claude looked at the application's domains (traces, spans, datasets, experiments), brainstormed aggregate and non-aggregate user queries and wrote oracle solutions (a REST call or database query); Song spot-checked the questions and trusts the verifiers because they pass against the oracles. Some verifiers were LLM-as-a-judge, some SQL queries or REST calls ([36:37](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=2197s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). See [[Eval Datasets]].
- Result (slide, vendor-reported): 124 synthetic questions (52 aggregate, 72 non-aggregate); for the PXI agent, SQL recall and mean tool calls before → after: Opus 5 .75 → .98 and 5.8 → 4.3; Fable 5.1 .77 → .98 and 3.9 → 3.5; GPT-5.6 .94 → .98 and 6.2 → 4.7 ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Song wanted SQL overused rather than underused, and thinks the "modest drops" understate the gain because the test data was small, so little pagination was needed (37:38–38:16) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Reward stayed high throughout: the system already got right answers; this was "more of an optimization rather than a correctness fix" (40:10) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

![[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-38-34.jpg]]

### Comparing jobs task by task (demo)

- Phoenix's compare view (44:10) puts two jobs side by side (Opus 5 before and after the prompt change): aggregate charts for `graphql_call_count`, `reward`, `sql_call_count`, `tool_count` and `turn_count`, then per task the expected answer, each job's answer and metric deltas. After the change GraphQL calls fell, SQL calls rose, tool and turn counts fell and reward held ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Per-task rows can surprise: on one task SQL calls fell too (45:44). A natural-language filter, translated to the query DSL by a local in-browser model, failed in the demo; he typed the expression by hand (46:25) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Drilling into traces confirmed the mechanism: before, the agent called bash, whose emulator called GraphQL; after, it sent one SQL query. He also asks the agent itself to explain an experiment's results, "using the agent to like iterate on itself" (47:26–48:18) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

![[raw/assets/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son/00-44-10.jpg]]

### When verifiers may peek

- Asked whether checking SQL use is cheating against the black-box ideal: "the answer is yes". Pure outcome-only verifiers suit correctness and regression tests ("does it get to the right answer in the end?"); for optimizing a metric such as tool calls, peeking into the trajectory is worth it "even though it makes the test less robust to change" ([41:32](https://www.youtube.com/watch?v=kRJjSOYqW0I&t=2492s)) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Uses he lists: integration tests, end-to-end tests for correctness, CI runs, and quick-and-dirty checks of one targeted fix (42:41) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).

### Regression tests and skills

- Regression work is "really early days": happy paths on the most important skills, across the models and providers they support. He compares these tests to Playwright, end-to-end with an LLM in the loop; skills suit them because skills describe workflows (48:31–49:28) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]).
- Skill triggering (another skill's front matter can stop yours firing): either don't care which skill fired as long as the outcome test passes, or check in the trajectory whether the skill fired. The team has skill-firing tests; they are easy (one turn, little data needed) but flake when a skill is renamed, more coupled to the implementation yet "still useful" (49:28–51:25) ([[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]). See [[Skill Evals]].

## Entities

- [[Harbor]]: the framework the talk explains.
- [[Arize Phoenix]]: Song's product; Harbor integration, compare view.
- [[Arize AI]]: Song's employer; PXI, OpenInference.
- [[Claude Code]] and [[Codex]]: agents under test in the illustrative grid and the Phoenix setup.
- Xander Song (engineer, Arize AI; Phoenix and OpenInference maintainer): plain text, one talk in the wiki.
- Daytona, Modal, E2B (sandbox providers), GitHub Actions, OpenTelemetry, CNCF, Grafana, Cursor, Playwright: plain mentions.

## Concepts

- [[Evaluation Engineering]]: outcome-based agent evals with oracles, trials and pass@k.
- [[Agent Benchmarks]]: Harbor as the task format behind containerized agent evals.
- [[Agent Sandboxing]]: one fresh container per trial; Daytona at 200 concurrent workers.
- [[Reward Hacking]]: verifiers and solutions mounted only after the agent finishes.
- [[Eval Datasets]]: synthetic queries with oracle solutions; realistic data as the hard part.
- [[Agent Observability]]: ATIF trajectories converted to OpenInference traces.
- [[Skill Evals]]: skill-firing tests vs outcome tests.
- [[Tool Engineering]]: steering tool choice with one prompt line, verified by a job comparison.
- [[LLM-as-Judge]]: some of the SQL-tool verifiers were judges.

## Notable Quotes

- "Shipping based on evidence rather than vibes." (00:38)
- "All they care about is what the agent leaves behind." (10:48, on verifiers)
- Oracles let you check everything "before you spend any money on tokens for an agent." (07:36)
- "If there was a contract that you had to honor with Harbor ... it would be like: did I put my scripts in the right place?" (27:36)
- "The data is the hard part ... the more realistic your data, the better." (55:18)

## Transcript Corrections

- 00:12, 17:04 "AriseAI", "ARIS's" → "Arize AI", "Arize's" (description; VOCABULARY.md)
- 04:03, 24:32, 28:09, 31:19 "SQL light", "SQL life" → "SQLite" (VOCABULARY.md; context: Phoenix's SQLite backend, 21:38)
- 05:02, 08:25 "seated" → "seeded" (context)
- 05:55 "reward.ext" → "reward.txt" (slide)
- 06:38, 39:44 "Harper", "Harvard" → "Harbor" (title, context)
- 14:46 "codeex with gbt5" → "Codex with GPT-5" (slide `codex · gpt-5`; VOCABULARY.md)
- 15:39 "pass at Kmetric" → "pass@k metric" (slide `PASS@3`; VOCABULARY.md)
- 18:44 "a maintainer of both imprints" → "a maintainer of both [OpenInference and Phoenix]" (Inference: context; "imprints" left unquoted)
- 18:44 "the hotel working group" → "the OTel working group" (VOCABULARY.md OpenTelemetry row)
- 18:44 "donated ... to cloud native" → CNCF (Inference: context)
- 20:10, 52:47 "codecs", "cloud code" → "Codex", "Claude Code" (VOCABULARY.md)
- 22:35, 25:07 "Pixie" → "PXI" (frames: "Ask PXI" button, slide column "PXI MODEL"; spoken name kept as pronunciation)
- 23:31 "graphana-like" → "Grafana-like" (context)
- 24:58 "tupil" → "tuple" (context)
- 34:18 "pageionate" → "paginate" (context)
- 43:07 "peing" → "peeking" (context)
- 48:31 "playright" → "Playwright" (VOCABULARY.md)
- 50:22 "skillfiring" → "skill firing" (context)
- 51:51 "OTOP ingest" → "OTLP ingest" (context: OTLP named at 21:08)

## Open Questions

- Who maintains Harbor? Song is not a maintainer and does not name the team; [[Agent Benchmarks]] says Terminal-Bench 2.0 shipped with Harbor ([[2026-11-30 Evaluation Engineering Research]]). The talk never mentions Terminal-Bench.
- Black-box verifiers vs trajectory checks: Song presents outcome-only verifiers as canonical, then uses trajectory-peeking metrics (SQL use, tool calls) in his own case study and calls it "cheating", justified for optimization. Where the line sits for CI regression suites is left open. See [[Evaluation Engineering#Open Questions]].
- Distributed systems: no tested way to put a multi-service system (S3 and others) into Harbor without mocks; multi-image environments are mentioned, not shown.
- The SQL-recall metric on the slide is not defined (share of aggregate questions answered with SQL is the likely reading; Inference).
- Model names on the slide (Opus 5, Fable 5.1, GPT-5.6) are as shown; the wiki has no release dates for Opus 5 or Fable 5.1.
