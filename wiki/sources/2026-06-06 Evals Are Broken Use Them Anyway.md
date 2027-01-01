---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]"]
related: ["[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Harness Engineering]]", "[[Error Analysis]]", "[[Harbor]]", "[[Modal]]", "[[Reward Hacking]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, harness-engineering, coding-agents]
aliases: [Evals Are Broken Use Them Anyway, Ara Khan Cline Talk]
---

A 19-minute talk at AI Engineer Europe (posted 6 June 2026) by Ara Khan of Cline, the open-source coding agent. Benchmark numbers are "not gospel" and vibes are "not a system": read public evals with a few heuristics, then hill-climb your own agent on a benchmark by sorting every failure trace. Cline rose from 43% on Terminal-Bench through container CPU and memory, timeouts, thinking settings and model-family-specific prompting, not a better model ([YouTube](https://www.youtube.com/watch?v=QuuIywMG4s8)) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

## Key Points

### Two camps of wrong

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-01-44.jpg]]

- The "objective metrics" camp reads a leaderboard (Artificial Analysis Intelligence Index) as if close scores meant equal models: "GPT 5.4 is effectively the same as Gemini 3.1 Pro preview. Believe me, they're not the same." He cites François Chollet's tweet on a new Meta model "overoptimized for public benchmark numbers" as benchmark maxing (01:44–02:38) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- The "taste is king" camp runs on vibes and anthropomorphizes models ("I like talking to [Opus]"). The truth is in the middle: evals are neither the end-all nor useless, and there are right and wrong ways to use them (02:38–03:10) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

### Heuristics for reading public evals

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-03-36.jpg]]

- Three stages (slide): leverage evals from outside sources, use evals to improve your own agents, build your own evals for specific use cases; the talk covers the first two (03:12–03:36) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Heuristic 1: do not believe model labs' numbers; they are approximations. Nikunj Kothari's tweet: every researcher and engineer he talked to trusts their taste, evals and how models perform on their specific use case, not lab numbers (03:36–04:19) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Heuristic 2: stay current but not the earliest adopter. On the Epoch Capabilities Index the frontier model changes every couple of months; let a new model settle "for a couple weeks" and switch if it holds up (04:20–05:20) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Heuristic 3: look for very new and precise evals. Standard ones age: OpenAI's post said SWE-bench Verified no longer measures frontier coding capabilities, which Khan finds obvious because its tasks are far from real software engineering (05:20–06:20) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

### Hill-climbing your own agent

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-09-02.jpg]]

- Evals are an engineering problem and a philosophy problem: you cannot enumerate where an agent can fail, so build evals that approximate the real work. Cline first ignored evals (as did the Codex team and others, he says), then built its own from opted-in users' coding sessions, paid for, then cleaned into solvable problems by hand (06:20–09:02) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Single-turn evals are easy because the answer space is small; an agent task ("I have this new MCP server, make it work") involves reading files, searching docs, installing an environment and running tests, and grading must ask whether it worked and whether it broke other things (09:02–10:16) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Terminal-Bench (89 tasks: race conditions, database issues, infra problems; some take 30–40 minutes) runs with any coding-agent CLI. Each task needs an isolated environment (a VM with the repo and setup) where the agent under test is installed (10:16–11:58) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-11-58.jpg]]

- Harbor (Laude Institute) standardizes task configuration (machine, RAM, CPU) and splits the 89 tasks into 89 containers that run in parallel, so the slowest task sets the wall time; Cline runs them on Modal, and Daytona or a big Docker host also work (11:58–12:59) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-13-00.jpg]]

- The process (slide): run the eval, evaluate all failures for common themes (a `read_file` tool blows up on massive files, inference so slow runs time out, the agent goes off the rails), bucket them, make one tiny change, re-run the whole eval, repeat. He has another agent read every failure trace to "portfolio allocate" the failures and find the small levers (13:00–13:51) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-13-52.jpg]]

- You test three things at once (slide): the model (a strong model can overshoot a poor harness), the harness (Anthropic models seem to work better in Claude Code than in Cursor or Droid), and whether the problem is sane (100% on stupid problems means nothing). "All three need to be in alignment. And you need to be honest with yourself" (13:52–14:50) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Cline started at 43% and improved through container CPU and memory, raised timeouts and thinking behavior; asking a model to think more sometimes hurts, when it loops ("I am a model. I am a model.") for 2,000 tokens. Cline keeps an internal benchmark across models, including open-source ones (14:50–15:38) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).
- Three zones of improvement: zone 1, obvious flaws (harness-crashing bugs, rate limits); zone 2, the critical nuance work, such as prompt techniques that help Anthropic model families but not Codex or Gemini families, which explains why a model everyone praises does not work in your harness; zone 3, the danger zone of overfitting, "straight up cheating to get the highest score", which he says not to do (15:38–16:56) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

![[raw/assets/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline/00-16-56.jpg]]

- Final word (slide): find the benchmark, build the evals, hill-climb honestly; "if you don't pass the vibe check, you won't win. Benchmarks alone aren't enough." Cline scored well on Anthropic families but not on Gemini or Kimi, and supporting those opened it to the users who prefer them (16:56–18:02) ([[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]).

## Entities

- Cline (speaker's company; no page yet), [[Harbor]], [[Modal]], Laude Institute, Epoch AI, Artificial Analysis, Daytona (plain mentions).

## Concepts

- [[Agent Benchmarks]] (reading public benchmarks, Terminal-Bench), [[Evaluation Engineering]] (hill-climbing with failure bucketing), [[Harness Engineering]] (model-family-specific harness tuning), [[Error Analysis]] (agent-read failure traces), [[Reward Hacking]] (zone 3 overfitting).

## Notable Quotes

- "Benchmarks alone aren't enough" (slide, 16:56).
- "All three need to be in alignment. And you need to be honest with yourself" (slide, 13:52).

## Transcript Corrections

- 03:02 and throughout "emails" → "evals" (title, context)
- 02:38 "operas" → "Opus" (Inference: context, anthropomorphizing a model)
- 04:28 "Epochs Index" → "Epoch Capabilities Index" (slide)
- 05:32 "as we bench verified", "as of the leave edge" → "SWE-bench Verified" (context, OpenAI post)
- 07:14 "Cointreau", "Client" → "Cline" (title)
- 11:58, 14:50 "Loda Institute", "Luddite Institute" → "Laude Institute" (VOCABULARY.md)
- 12:28 "Model" → "Modal" (slide "Modal's online containers", VOCABULARY.md)
- 13:00 "portfully allocate" → "portfolio allocate" (description)
- 13:52 "cloud code", "droid", "cursor" → "Claude Code", "Droid", "Cursor" (VOCABULARY.md, context)
- 16:03 "entropic" → "Anthropic" (context)
- 17:21 "Kimini model family" → "Kimi model family" (Inference: context)
- 03:54 "Nikunj" → "Nikunj Kothari" (slide)

## Open Questions

- The description says improvements came "not from switching to a better model"; the talk gives no per-change numbers or final score, so the size of each lever is unknown.
- 13:26 "it didn't run past" [?]: a failure reason that the captions garble.
