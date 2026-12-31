---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-02-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-04-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-04-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-05-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-07-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-09-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-09-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-10-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-11-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-13-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-14-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-15-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-17-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-20-18.jpg]]"]
related: ["[[Philipp Schmid]]", "[[Skill Evals]]", "[[Agent Skills]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Progressive Disclosure]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Gemini]]", "[[2026-09-14 Agents Without Code]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[Antigravity]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, skill-evals, evaluation-engineering]
aliases: [Don't Ship Skills Without Evals, Dont Ship Skills Without Evals, Building Reliable Agent Capabilities]
---

A 21-minute talk by [[Philipp Schmid]] (Staff Engineer, Google DeepMind, working on the Gemini API and agents) at the AI Engineer World's Fair, Evals track (slide: Track 5, July 1, 2026), posted 14 Jul 2026. Slide subtitle "Building Reliable Agent Capabilities". His claim: almost no published [[Agent Skills|skills]] are tested, and a skill should be treated like code, with a small eval suite, ablation runs with and without the skill, and regression gates on every change. He gives ten tips, a case study (a skill for the Gemini Interactions API, 117 test cases) and Google DeepMind's internal eval format ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]). Video: https://www.youtube.com/watch?v=0vphxNt4wyk

## Key Points

### Why skills need evals

- A show of hands: everyone uses coding agents with skills, almost no one has evals for them; vibe checks fail in production (00:38–00:48) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- SkillsBench indexed over 50,000 skills (Inference: "from GitHub") and almost none had evals; most were AI-written and untested. Because agents are non-deterministic, "you might not know if your task fails because your skill is bad or if your task fails because it's way too challenging for the model" ([01:14](https://www.youtube.com/watch?v=0vphxNt4wyk&t=74s)) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

### Agents we use vs. agents we build

- Slide "The hidden reliability gap" (02:26). **Agents we use** (Antigravity, Cursor, Claude Code, Codex): you are an engineer who can recover from errors; if the skill does not fire you say "No, use /commit-skill" and it recovers; skills can be model-invoked or user-invoked; the human in the loop compensates for errors ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- **Agents we build** (a customer support bot, an internal workflow agent): end users leave on the first failure and will not debug your agent; nobody starts a prompt with "use refund skill"; skills are model-invoked only, with no human fallback (01:54) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- Slide: "The further the user is from the skill system, the higher the reliability bar. Automated evals become essential." ([[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-02-26.jpg]])

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-02-26.jpg]]

### What a skill is; capability vs. preference skills

- A skill is a folder with a `SKILL.md` and supporting assets, loaded by [[Progressive Disclosure]]: the name and description sit in the model's context so it knows when to use the skill; the body adds instructions and points to reference files, where the model goes deep (02:28–03:08) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- Two kinds (slide "Knowing when skills expire", 04:14) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]):
  - **Capability skills** teach models what they can't do consistently yet (PDF parsing, custom internal APIs, database schemas, framework migration rules). They are temporary: retire them as models improve; "Evals tell you when to retire a capability skill!"
  - **Preference skills** encode team workflows and conventions (code review checklists, PR formatting rules, git workflow patterns, deployment procedures). They are durable, must match the team process, and evals protect them against workflow regressions when agents are updated, since foundation models will not learn your company's specifics.

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-04-14.jpg]]

### Do skills work? SkillsBench 1.1

- Slide (04:48): "Curated skills jump resolution rate from 33.9% → 50.5% (+16.6 pts)" across open and closed models in several harnesses; the chart shows No Skills vs Skill Lift per model and harness (Gemini, GPT, Claude, Grok, DeepSeek, MiniMax, Kimi, GLM; harnesses such as OH, Codex, CC, GCLI). He says "roughly 15%" ([04:17](https://www.youtube.com/watch?v=0vphxNt4wyk&t=257s)). SkillsBench covers about 100 tasks in coding and productivity across languages, is open, and has a leaderboard ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- A second SkillsBench analysis of self-generated skills: human-written skills are best; AI-generated skills can hurt performance; `SKILL.md` files should stay under 500 lines (04:48–05:15) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-04-48.jpg]]

### Model-invoked vs. user-invoked

- Slide "Triggering Skills: Model vs. User" (05:36). Model-invoked (example `commit-formatter`, "Format git commit messages using team rules"): fires autonomously from the frontmatter description, which sits in the context window on every turn; "Model-invocation is the only option available for production agents." User-invoked (example `cleanup-worktree` with `disable-model-invocation: true`): fires only when called by name (`/commit`), zero ambient context cost until invoked, for workflows you run intentionally ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- "People underestimate how powerful user-invoked skills are": he uses them for workflow tasks such as creating a PR or staging documentation, "all of the very normal dev work which could be run in a script". Agents built for customers have no user-invoked skills, so his eval section focuses on model-invoked ones ([06:06](https://www.youtube.com/watch?v=0vphxNt4wyk&t=366s)) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-05-36.jpg]]

### Writing tips 1–8

1. **Nail the description (the trigger)**. Slide: "The trigger mechanism causes 50%+ of all skill failures"; vague descriptions miss triggers or hijack unrelated prompts; include the "what" (capability) and the "when" (trigger context). Too vague: "Helps with documents", "API helper"; specific: "Create, edit, and analyze .docx files. Use for tracked changes, comments, formatting, or text extraction." "Real Result: Rewriting the description alone fixed 5 of 7 failures in our evaluation suite." (06:39–07:22) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]])
2. **Write directives instead of essays**. Slide (partly legible in a transition): "Models follow clear directives better than inferring passive trivia"; a five-line code snippet beats a five-paragraph explanation; explain the reasoning behind rules so the model generalizes. Passive: "The Interactions API is recommended for multi-turn chat because it handles [session state]"; active: use the Interactions API for chat applications (07:23–07:50) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
3. **Keep it lean (layer information)**. The description is "the cost you always pay on every model invocation" (100–200 tokens); a long `SKILL.md` is read whole whenever the skill loads. Slide: three layers, frontmatter always loaded, body loaded on trigger (under 500 lines "to preserve reasoning token headroom"), references and scripts loaded on demand at zero context cost until read. Example: a multi-cloud deploy skill keeps AWS, Google Cloud and Azure instructions in separate references (07:50–09:02) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
4. **Set the right level of freedom**. "If the process or the workflow is always the same, you should not use skills. Maybe you should write a script" ([09:15](https://www.youtube.com/watch?v=0vphxNt4wyk&t=555s)). Slide: dictating every step strips the agent's ability to adapt, recover or find better approaches; give constraints, not procedures. Rigid: "Step 1: Read config.json, Step 2: Extract port, Step 3: Edit line 4, Step 4: Save file"; goal and constraints: "Update database port in config.json to 5432. Ensure file parses correctly. Always run tests before opening PR." ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]])
5. **Don't skip negative cases**. Slide "Prevent trigger hijacking by defining when skills must NOT fire": "Use for any coding task" hijacks every request; "Use for React components. Do NOT trigger for plain HTML/CSS or backend Python code." fires precisely. Test positive and negative trigger cases to avoid one-sided over-optimization, and track false-positive trigger rates (09:56–10:34) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
6. **Test early with 10–20 real prompts**: 5 golden happy-path cases, 5 negative and near-miss cases (related topics where the skill must stay inactive), 5 production traces ("nothing is better than real-world data"). Slide: expand the suite whenever new edge cases fail in production, and turn every user-reported issue into a permanent regression eval (10:36–11:02) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
7. **Remove no-ops**, credited to [[Matt Pocock]]'s post and skill: AI-generated skills include many instructions that do not change behaviour, such as "write clear high-quality code" (11:05–11:36) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
8. **Know when to retire a skill**: "Skills are not there to live forever. Models get better, behaviors change, expectations change, the environment changes." Run evals with and without the skill; if the model reaches the same performance without it, retire it to save tokens and maintenance ([11:53](https://www.youtube.com/watch?v=0vphxNt4wyk&t=713s)) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-07-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-09-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-10-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-11-02.jpg]]

### Case study: the Gemini Interactions API skill

- The Interactions API, Google's new interface for Gemini models and agents, shipped after Gemini's training cutoff, so Gemini 3, 3.1 and 3.5 know nothing about it and fall back to old models (users report "the model is using Gemini 2.0 even if we are already on 3.0") (12:22–12:53) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- Slide (13:36): target "Enforce correct SDK imports, reject deprecated models, use Interactions API"; 117 test cases across chatbots, streaming, document processing and SDK features in Python and TypeScript, drawn from real user data, synthetic cases and user feedback. Results with the skill: Gemini 3.1 Pro 28.2% → 96.6% (+68.4), Gemini 3.0 Pro 6.8% → 93.2% (+86.4), Gemini 3.0 Flash 6.8% → 89.7% (+82.9). He sums it up as "almost 90%" valid Interactions API code. Write-up: developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/ ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-13-36.jpg]]

### A lightweight eval harness

- Two assets (13:36–14:32). A `test_cases.json` with `id`, `prompt`, `language`, `should_trigger` (whether the agent should read the skill) and `expected_checks` (for example `correct_sdk`, `no_old_sdk`, `current_model`, `interactions_api`, `deprecated_model_rejected`); a negative case asks for a CSV-to-matplotlib script with `should_trigger: false`. A small Python runner calls the Gemini CLI headless (`gemini -m gemini-3-flash-preview --output-format json --yolo -p <prompt>`) and parses the JSON output ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- Most checks can be regex: correct SDK, correct model, correct methods, no old patterns. They are cheap, so the suite can run many times, and when a new model ships only the model IDs in the asserts change; no [[LLM-as-Judge]] is needed. Slide (transition, partly legible): about 90% of checks can be regex against extracted code (14:35–15:16) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- [[LLM-as-Judge]] for more complex skills that need the whole trace: a rubric, pass or fail, then read the failures and improve the skill. Slide: use judges for what regex cannot capture (code style, design quality, tone); enforce Pydantic structured output for boolean pass/fail and numeric grades; pass the prompt and the artifact with explicit rubrics; use judges selectively to control API cost. The example judge grades a landing page on typography, colour cohesion, layout and "generic AI avoidance" with `gemini-3.5-flash` through the Interactions API (15:16–15:42) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-14-32.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-15-16.jpg]]

### How Google DeepMind evals skills

- Every internal skill at Google DeepMind has evals alongside it (the slide uses YAML as an illustration; "we don't use YAML"). Each test has several cases with a prompt, run in clean workspaces whose files you define, startup commands that install libraries, script validators (regex over traces: was the skill triggered, was a command or CLI run) and LLM-judge expectations (15:42–16:40) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- Slide example `deploy_eval.yaml`: case `deploy_flask_app`, prompt "Deploy my Flask app to Cloud Run with env vars from .env", `should_trigger: true`, setup files and `pip install flask`, script validator `grep 'gcloud run deploy'`, judge expectations "Deployment command includes --set-env-vars" and "Agent did NOT expose secrets in plain text CLI args", a cleanup command; run with `eval_runner run evals/deploy_eval.yaml --with-vs-without-skills --runs=3` ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).
- Evals run on every change to the skill, and "the change will not be merged if it is not improving the test cases": you can only change a skill if it improves the eval or adds new evals. Slide: "Requires proof of positive Skill Lift before any skill PR gets merged" ([16:40](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1000s)) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-17-10.jpg]]

### Ten best practices (recap)

Published in his blog post (philschmid.de/testing-skills) (17:14–20:18) ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]):

- The description matters most: "we have seen 50% of the failures" come from the skill not triggering, because the user's prompt was not detailed enough for the model to see the skill applied; users of agents you build do not know your skill descriptions.
- Directives over passive information; include negative tests; start small ("even like 10 to 20 skill eval samples are better than nothing").
- Grade outcomes, not paths: "we don't want to test if the model loads the skill on like the first turn. We really want to test if it can achieve the task ... If it loads the skill after five turns, that's also okay" ([18:15](https://www.youtube.com/watch?v=0vphxNt4wyk&t=1095s)).
- Isolate runs, "because coding agents are very good at finding or cheating": in an existing environment the agent may read previous chats or executions and get the skill's content without using the skill. Slide: "Context bleeding between runs masks real failures." See [[Reward Hacking]].
- Run several trials per case to measure reliability (slide: 3–5 trials, look at pass^k rather than pass@k, "consistency" rather than "peak luck").
- Test across harnesses (Claude Code, Antigravity, Cursor, Codex): "maybe your skill is very good with a Gemini but very bad with Codex".
- Graduate your evals: when the model no longer needs the skill, keep the eval as a regression check; if performance degrades, reintroduce the skill. Slide: once pass rates hit about 100%, "graduate them into regression evals that protect against backsliding".
- Detect skill retirement: you will be surprised "how fast you can retire [a] skill" you needed six months ago.

### Homework

- Slide "3 Things to Do on Monday" (20:18): (1) pick your most-used skill and write 5 test prompts, using your coding agent to look through your traces for positive and negative examples; (2) remove no-ops with "Matt Pocock's writing-great-skills meta-skill" to strip no-ops, passive advice and filler; (3) run an ablation test without the skill: "If they still pass, the model already knows what the skill teaches." Closing line: "don't ship skills without evals" ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]).

![[raw/assets/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin/00-20-18.jpg]]

## Entities

- [[Philipp Schmid]]: speaker, Staff Engineer at Google DeepMind (Gemini, Gemma); blog philschmid.de.
- [[Matt Pocock]] and [[Matt Pocock Skills]]: credited for the no-ops tip and the `writing-great-skills` skill.
- Claude Code, Cursor, Codex and Antigravity: named as "agents we use" and as harnesses to test skills across; the Gemini CLI runs his eval harness; SkillsBench is compiled into [[Agent Benchmarks]].

## Concepts

- [[Skill Evals]]: the main subject: trigger and outcome checks, ablation, isolation, trials, regression gates.
- [[Agent Skills]]: capability vs. preference skills, descriptions, freedom, retirement.
- [[Progressive Disclosure]]: the three-layer skill model.
- [[Evaluation Engineering]]: graduating capability evals into regression evals; pass^k.
- [[LLM-as-Judge]]: regex first, judges selectively, structured output.
- [[Agent Benchmarks]]: SkillsBench 1.1.
- [[Reward Hacking]]: agents reading earlier runs to cheat the eval.

## Notable Quotes

- "Everyone uses skills, no one has evals." (00:38)
- "You might not know if your task fails because your skill is bad or if your task fails because it's way too challenging for the model." (01:14)
- "If the process or the workflow is always the same, you should not use skills. Maybe you should write a script." (09:15)
- "Skills are not there to live forever. Models get better, behaviors change, expectations change, the environment changes." (11:53)
- "The change will not be merged if it is not improving the test cases." (16:40)
- "Coding agents are very good at finding or cheating." (18:45)

## Transcript Corrections

- 00:01 "Philip" → "Philipp" (description, title slide)
- 00:48 "why checks fail in productions" → "vibe checks fail in production" (description: "vibe-checked"; context)
- 00:48, 04:17, 07:50 "Skill Bench", "skills bench" → "SkillsBench" (slide "SkillsBench 1.1")
- 00:48 "from like it up" → "from GitHub" (context; Inference, probable)
- 01:25, 19:25 "anti-gravity" → "Antigravity" (slide)
- 01:25 "cursor, Claude code" → "Cursor, Claude Code" (slide, VOCABULARY.md)
- 02:28 "skills.md", 07:50, 08:30 "skill MD" → `SKILL.md` (slide)
- 03:35 "e-walls" → "evals" (context)
- 03:35 "mostly encode some references" → "mostly encode some preferences" (slide "Encode team workflows and conventions"; Inference, probable)
- 05:15 "below 500 lines of words" → "below 500 lines" (slide)
- 07:23 "multi-chat" → "multi-turn chat" (slide passive-essay example)
- 11:05 "Matt" → "Matt Pocock" (homework slide)
- 14:01 "passes the output" → "parses the output" (context; Inference, probable)
- 16:12 "script evals or data" → "script validators" (slide `script_validators`)
- 17:46 "directors over passive information" → "directives over passive information" (slide tip 2)
- 18:15 "create outcomes, not paths" → "grade outcomes, not paths" (context; Inference, probable)
- 19:42 "create your evals" → "graduate your evals" (slide recap item 9)
- 20:58 "writing great skills uh from Matt" → `writing-great-skills` from Matt Pocock (homework slide)

## Open Questions

- Trials per case: the speech says "always run the to six [?] trials per case" (18:45); the recap slide, partly hidden in a transition, says 3–5 trials, and the DeepMind command uses `--runs=3`.
- SkillsBench lift: he says "roughly 15%"; the slide says +16.6 points (33.9% → 50.5%). The wiki has no SkillsBench source of its own, so "50,000 skills" and "about 100 tasks" are unverified.
- Trigger evals, against [[Matt Pocock]]: Pocock (June 2026) avoids the "really nasty" need to eval whether model-invoked skills fire by making most skills user-invoked ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). Schmid agrees that user-invoked skills are underrated for "agents we use", but says model invocation is "the only option available for production agents", where trigger failures cause "50%+ of all skill failures"; there, trigger and negative cases are required. He also grades outcomes, not whether the skill loaded on the first turn. Inference: the two positions fit together once you split agents we use from agents we build; Pocock's way out exists only when a human picks the skill. See [[Skill Evals#Open Questions]].
- Steps or goals? Schmid says to give goals and constraints and to write a script when the steps never change ([[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]); [[Addy Osmani Agent Skills]] writes skills as processes with steps and exit criteria ([[2026-11-23 Addy Osmani Agent Skills Repo]]) and Pocock treats "steps" as one of a skill's two units ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). See [[Agent Skills#Open Questions]].
- Starting size: 10–20 prompts (here) vs 20–50 tasks ([[2026-01-09 Demystifying Evals for AI Agents]]) vs 3 positive and 2 negative triggers per skill ([[2026-11-23 Addy Osmani Agent Skills Repo]]); none of these is enough for tight error bars (see [[Evaluation Engineering#Open Questions]]).
- The case-study numbers come from Google's own skill on Google's own models; the slide gives no run counts or variance.
- Ablation granularity: Schmid ablates the whole skill (Skill Lift); [[Paul Bakaus]] (June 2026) ablates each line of [[Impeccable]] by a unique XML tag, across models, and simulates the user with an LLM for interactive skills; no results are shown ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Skill Evals]].
