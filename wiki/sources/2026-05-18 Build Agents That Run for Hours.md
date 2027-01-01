---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-00-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-07-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-10-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-15-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-16-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-19-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-21-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-23-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-25-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-28-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-29-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-30-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-31-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-34-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]"]
related: ["[[Ash Prabaker]]", "[[Anthropic]]", "[[Claude Code]]", "[[Claude Agent SDK]]", "[[Generator-Evaluator Loop]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Context Compaction]]", "[[Context Failure Modes]]", "[[Context Rot]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[Multi-Agent Systems]]", "[[LLM-as-Judge]]", "[[Agent Verification]]", "[[Taste]]", "[[AI Slop]]", "[[METR Time Horizon]]", "[[Agent Skills]]", "[[Memory Engineering]]", "[[Human-in-the-Loop]]", "[[Error Analysis]]", "[[Definition of Done]]", "[[Phase Boundaries]]", "[[Model Routing]]", "[[Progressive Disclosure]]", "[[Code Mode]]", "[[Tool Search]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-09-10 Design at the Speed of Adjectives]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Long Context]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[Computer Use]]"]
supersedes: []
superseded_by: []
tags: [software-factories, long-running-agents, harness-engineering, multi-agent, evaluation]
aliases: [Build Agents That Run for Hours, How to Build Agents That Run for Hours, Anthropic Long-Running Agents Workshop]
---

A 75-minute session (about 40 minutes of talk, then Q&A) by Ash Prabaker ([[Ash Prabaker]]) and Andrew Wilson, both on [[Anthropic]]'s Applied AI team, at AI Engineer Europe 2026 (posted 18 May 2026), slide title "How to Build Agents That Run for Hours (Without Losing the Plot)". Wilson walks through a year of Claude model and harness releases, which he says co-evolved; Prabaker presents Anthropic's planner, generator and evaluator harness (see [[Generator-Evaluator Loop]]) and how they deleted half of it when Opus 4.6 shipped ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). Video: https://www.youtube.com/watch?v=mR-WAvEPRwE

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-00-46.jpg]]

## Key Points

### Why long runs fail

- The session follows an Anthropic blog post published "just a couple weeks ago" on agents that run for "5, 6 hour plus" stretches; companies demo one-shotted browsers without sharing what goes into the harness (00:18) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Boris Cherny's one-year-anniversary tweet: a year earlier Claude struggled with bash commands and escaping strings and ran for maybe 20 minutes; now almost all of [[Claude Code]] is written by Claude Code, and it can run for days (01:52) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Three buckets of difficulty (02:34) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]):
  - **Context**: a new session starts with amnesia, so the agent needs memory; [[Context Rot]] lowers coherence deeper into a window; and "context anxiety": the model gets nervous near the end of its window and hurries to finish. See [[Context Failure Modes]].
  - **Planning**: out of the box, models try to one-shot everything, build half a feature and stop, or run out of context and leave a half-finished app.
  - **Judgment**: "models are really bad at judging their own output". Sycophancy applies to code too: a half-built feature "looks done", or a button exists with no back end behind it (03:34).
- Two ways to fix them: the model (baking it into the weights) or the harness around it (04:14) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

### A year of models and harness, co-evolving (Wilson)

- The [[Claude Agent SDK]] ships the primitives Anthropic has built: the core agent loop where Claude picks tools (some from MCP servers), sub-agents, context from CLAUDE.md, skills and slash commands, and a permission system; "this will change over time as well as the models get better". Every model release came with harness changes: "these things are like co-evolving together" (04:43–05:43) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Harness Engineering]].
- Prehistory: Sonnet 3.5 in claude.ai artifacts was the first model that could look at what it built and iterate; computer use let it click around and test its own code; the MCP spec gave it tools (06:02) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Feb 2025, Sonnet 3.7 and Claude Code (research preview). The announcement said the goal of Claude Code was "to better understand how developers use Claude for coding to inform future model improvements": it started as an experiment to improve the base model (06:34). Slide: SWE-bench Verified 62.3% / 70.3% (high compute) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- May 2025, Opus 4 and Sonnet 4: better at managing context and finishing tasks without reward hacking (slide: "65% less likely than 3.7 to take shortcuts or exploit loopholes"); Claude Code GA and the Claude Code SDK; slide also lists the code execution tool, MCP connector, Files API, extended prompt caching, GitHub Actions and IDE integrations, SWE-bench 72.5%, and Rakuten's 7-hour autonomous refactor (07:34) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-07-34.jpg]]

- Interlude on the [[Ralph Loop]]: [[Geoffrey Huntley]] published it in July 2025, but it took off around December 2025. It is more than a loop: a planning phase breaks the prompt into features, then each iteration picks one task and starts a fresh window. Its appeal is being "deterministically bad in an undeterministic world": "better to fail predictably than it is to succeed unpredictably" (07:55–08:52) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Anthropic's own Ralph plugin for Claude Code runs inside one session and relies on compaction rather than fresh windows, so "some people say ... that's not a real Ralph Loop": you set max iterations and a safe word, and a stop hook intercepts Claude's stop and continues until an exit criterion is hit (09:20) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Sep 2025, Sonnet 4.5: context aware (tracks tokens consumed and manages its own context near the end of the window); Claude Code 2.0 added checkpoints (rewind code and session); the Claude Code SDK was renamed the Agent SDK because "it's much more general purpose than actually just for coding"; runs of about 30 hours (09:49–10:42) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Oct–Nov 2025, Haiku 4.5 and Opus 4.5: many sub-agents became economical (slide: Haiku 4.5 matches Sonnet 4 "at ~1/3 cost. Subagent swarms become economical"); Opus 4.5 was strong at planning, so Opus plans and Sonnet 4.5 executes. Slide on Opus 4.5: effort parameter, "~50-75% fewer tokens for the same result", trained to "know the right details to remember", "Context anxiety largely gone". Harness: [[Agent Skills]] and plugins with [[Progressive Disclosure]] (only frontmatter loaded until the skill is used), programmatic tool calling (write code that runs a series of tools and returns only the result), tool search, structured outputs, client-side compaction in the SDK; SWE-bench 80.9% (10:50–11:59) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Code Mode]] and [[Tool Search]].

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-10-50.jpg]]

- November 2025, the first long-running harness (Anthropic's first blog post, see [[2025-11-26 Effective Harnesses for Long-Running Agents]]): a vague prompt ("write me a browser", a Slack or Salesforce clone) goes to an initializer agent that writes persistent artifacts (`featurelist.json`, a progress file, a git repo, an init script, a pass flag per feature; JSON because models overwrite markdown more readily); then a loop in fresh windows gets its bearings, runs the init script as a smoke test, implements one failing feature, tests it with Puppeteer "much like a human would", commits and flips the flag (12:08–13:57) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Long-Running Agents]].
- Feb 2026, Opus 4.6 and Sonnet 4.6: Sonnet 4.6 gives Opus-level intelligence at Sonnet price and became a workhorse; Opus 4.6 is "very much an agentic model", strong at planning and tool choice. Agent teams let sub-agents talk to each other and report to the main agent only when needed; server-side compaction lets models "run indefinitely"; 1M context went GA, so "maybe you can just run a lot ... within a single context window" (14:24–15:30) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-15-30.jpg]]

- Summary table "Every release, agents run longer unattended" (16:02, slide): METR p50 horizon (METR-Horizon-v1.1, minimal scaffold, 50% success, "corrected Mar 3 '26") of about 1h for Sonnet 3.7, 1h 40m for Opus 4/Sonnet 4, 1h 53m for Sonnet 4.5, 4h 53m (293 min) for Opus 4.5/Haiku 4.5 and 12h (719 min) for Opus 4.6/Sonnet 4.6; "with harness" (anecdotal, from Anthropic announcements and blogs): 45+ minute tasks in a single pass, a 7-hour Rakuten refactor, 30+ hours of focus, a multi-day claude.ai clone from a 200-feature spec, and a 6-hour retro game maker and 4-hour DAW end to end. Today's fully featured apps typically run 3 to 5 hours ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[METR Time Horizon]].

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-16-02.jpg]]

- "The harness doesn't just disappear as the models get better": you find a gap in the model, fill it with the harness, train the model on that part of the harness, and maybe remove it later; the loop repeats with each co-release (16:28–16:58) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

### The generator-evaluator harness (Prabaker)

- Anthropic uses these harness patterns to build its one-shot demo apps, and also experiments with them in post-training (RL) to make models better at autonomous work (17:53) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- The idea is "shamelessly stolen" from GANs: a generator builds, an evaluator grades, with adversarial pressure between them. They get separate context windows, system prompts and jobs; the evaluator does not read diffs but uses Playwright to open live pages and click around, then hands its critique back. Most people instead tell one Claude Code session to check its own work (18:27–19:31) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Generator-Evaluator Loop]].
- Why the evaluator does not rubber-stamp too: it is still an LLM biased toward LLM-style output, but "tuning a standalone evaluator to be skeptical is tractable. Making a generator self-critical is not" (slide). As with people, critiquing a painting or a meal is easier than making one (19:55) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[LLM-as-Judge]].

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-19-54.jpg]]

- Grading taste: "most people say you can't grade taste, but ... we think you can if you have a strong enough opinion on it and you just kind of write it down". The rubric has four criteria (slide): design quality ("Does it feel like a coherent whole?"), originality ("Custom decisions, or library defaults?"), craft (typography, spacing, contrast) and functionality ("Can a user complete tasks without guessing?"), weighted toward design and originality because "Claude already nails Craft and Functionality by default". The weights shift by model; the target is purple gradients and other [[AI Slop]] aesthetics; few-shot examples of reference sites calibrate the evaluator "so the evaluator's taste converges on our own". The same work feeds post-training for design taste and Anthropic's front-end design skills (21:12–21:52) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Taste]].

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-21-52.jpg]]

- Front-end loop (slide "The frontend loop in action", prompt "Create a website for a Dutch art museum"): HTML and CSS only, 5 to 15 iterations per run, up to about 4 hours. The evaluator launches Playwright, screenshots, scores the four criteria and writes a critique; the generator decides to refine or pivot. If the generator keeps scoring low on one criterion, the harness "will just throw the whole thing out and try again from scratch", where a single pass or a Ralph loop keeps patching the same thing (22:23–23:16) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-23-44.jpg]]

- For full apps they added a **planner**: it turns a one-line prompt into a deliberately high-level spec split into sprints, and does not plan granular technical details, because an early error there "is going to cascade through every single one of these sprints" over hours. Squint and it is "a very simple PM, IC and QA org structure ... we just gave each role its own context window" (23:45–24:46) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- **Sprint contracts** (slide): before any code, generator and evaluator negotiate what "done" means for the chunk. The generator proposes "build X, verify by testing Y"; the evaluator may say the scope is too big, the tests too weak, or an edge case missed. They iterate through files on disk (one writes markdown, the other reads and responds) until both agree; the evaluator then grades against the contract, not the planner's spec. The contract bridges user stories to testable behaviours without the planner over-specifying up front. "This is kind of the key innovation that the Ralph loop never really had": a fixed `plan.md`, but "nobody on the other side is necessarily arguing" with the main loop (25:04–26:46) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Definition of Done]].

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-25-16.jpg]]

### Retro game maker: solo agent vs harness

- Prompt "build a retro game maker", same model both times. Not cost-effective: it takes a very long time and is expensive (26:46–27:19) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Solo agent (slide: "~20 MIN"): a decent opening screen and sprite editor ("If this was the whole app, you'd ship it, but it's kind of the bait"), but in play mode "Press an arrow key: nothing moves". The agent did not know how to test itself or what playing a game meant (27:44–28:36) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-28-36.jpg]]

- Harness (about $200, 6 hours): the app named itself Retro Forge and added a new-project dialog, a full palette from project config and an in-app AI level assistant ("create a castle with sprites guarding it"), none of it in the prompt: the planner turned "a very vague line in the spec" about AI features into a work item. Play mode has a live debug HUD, "clearly ... to make life easier for the evaluator"; the physics loop runs, arrow keys work, the player collides with walls, because the evaluator played the game. "The difference ... is entirely just scaffolding" (29:02–31:08) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-29-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-30-36.jpg]]

- What the evaluator caught (slide "What the evaluator actually caught"): rectangle fill only placed tiles at drag start and end (`fillRectangle` existed but was not triggered on mouseUp); the delete key handler required both a selection AND `selectedEntityId` ("Condition should be OR"); `PUT /frames/reorder` was defined after `/{frame_id}`, so FastAPI matched "reorder" as a frame id and returned 422. Such bugs pass unit tests and could get through CI in a Ralph loop; only an evaluator using the app catches them (31:26–31:28) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-31-26.jpg]]

- This app had 27 contract criteria: "If you have vague criteria, you have vague critiques, the generator just kind of shrugs", while granular criteria tell it which line to fix (32:01) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

### Reading traces

- "Out of the box, Claude is a really, really bad general QA agent": the sycophancy and generosity bias of LLM-as-judge systems applies, and early QA agents would find a bug and decide "fix it later, might take 2 weeks". They spent "an exorbitant amount of time" tuning small layout bugs and edge cases into the prompts (32:40–33:10) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- "The primary debugging loop was this, and not necessarily running more experiments": read what the agent did, find where its judgment diverged from yours, tune the prompt; "the same kind of muscle as reading a stack trace". Tooling tip: pipe agent transcripts to files, grep them with another agent or have another agent play through them, and let it update the prompts (33:28–33:54) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Error Analysis]].
- In Q&A: Anthropic mostly reads traces by hand, with hacked-together Claude passes over many traces as a first pass; "by far and away the best approach ... is just reading the traces by hand", and "you got to read the whole thing", not a filtered log. For the Claude for Chrome harness the team navigated web pages with eyes closed, opening them every 10 seconds on a static page, to empathize with the model (01:01:49–01:14:33) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

### Deleting half the harness for Opus 4.6

- Harness design is not "dead": get a feel for each model's "spiky behaviors" and adapt the harness to fill the gaps; true for Opus 4.6 and "even like Mythos level models" (34:16) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-34-16.jpg]]

- What they dropped (34:50–35:47) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]):
  - Context resets between sessions, dropped entirely: Opus 4.5 "exhibited really bad context anxiety", Opus 4.6 does not (post-training), so "one continuous session and compaction was more than enough". See [[Context Compaction]].
  - Sprint decomposition: "really critical to getting Opus 4.5 to work", but Opus 4.6 held "a 2-hour continuous build coherently" without being fed one feature at a time.
  - Evaluator cadence: from every sprint to once at the end of a one-shot generation.
  - "The lesson isn't necessarily our harness was wrong, but rather it was right for 4.5, the frontier moved."
- The simplified harness (slide, 36:12): Human → Planner (prompt to product spec, runs once, about 5 min) → `spec.md` → Generator (one continuous build, no resets, 2+ hours) ⇄ Evaluator (Playwright plus rubric, at the end, 2 to 3 passes) via the live app and `findings.md`; the filesystem (`spec.md`, `app/` plus git, `findings.md`) is "shared state, not context". "Removed on Opus 4.6": context resets, sprint decomposition, per-sprint eval loop, sprint contracts. "Three agents, zero shared context. All coordination goes through files on disk." Runs cost roughly half of the earlier ones ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]

- Example: a DAW (music app, about 4 hours): the agent sets tempo and key, lays down a melody, builds drum tracks, adjusts mixer levels and adds reverb from natural-language prompts, while the evaluator tests the app. "Claude can't hear at the moment, and so the music was pretty trash, but the app was really good", something that "a model ago ... would never have worked" (37:04–37:27) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

### Build your own, and the five takeaways

- Claude Code primitives for a do-it-yourself version (37:56–38:52): auto mode instead of `--dangerously-skip-permissions`; custom sub-agents for the evaluator, with "a harsh system prompt and a very detailed rubric"; Playwright MCP or Claude for Chrome MCP for web apps, computer use for native apps; skills to package grading rubrics ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- The takeaway slide (39:01) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]):
  1. Self-evaluation is a trap; use an adversarial evaluator.
  2. Compaction does not equal coherence: "lossy summaries really drift"; structured handoffs and clean contexts work.
  3. Subjective quality is gradable: if you have a strong view, write it down.
  4. Read the traces.
  5. Only then do you know which bits of the scaffold to delete and which to keep as the frontier moves.

### From the Q&A

- Rubrics are written to be reusable across projects by targeting common model weak points (what good design and AI slop look like), not one app (40:22) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- On the "smart zone" and Ralph-style fresh windows: with 1M context GA and Opus 4.6, they moved from new windows to one continuous session with compaction for this pattern; fresh sessions versus one session is "still up to your use case and your evals". Prabaker: context rot is "a failing of today's models", much less than one generation ago; he would look to strip that harness piece out at the next model release (42:27–43:30) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Phase Boundaries]].
- Watching the browser is "a trust gap": the goal is to set work off and trust the agent to test it; with Opus 4.x, Prabaker trusts it to read network and console errors, navigate and zoom, and vision is now good enough to see overlapping text, which was not true until the last generation (44:33–45:08) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- The 4.6 models were "extremely willing to throw away everything", even after 10 passes, when they could not hill-climb the evaluator's rubric; they expected but did not see an evaluator that gives up. A generator judging itself never restarted, "being proud of its own work" (46:55–47:50) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- The planner's spec is re-inserted into sessions as a reference point, but the planner stays out of the loop: it sets "the hard outer lines" of the product, and builder and evaluator work out features, tests and contracts. The pattern extends to multi-step workflows where each builder has its own QA agent (synthetic data generator, then an integrator, each with a critic) (49:56–51:45) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Model choice shapes the harness: the November 2025 harness forced a 200-feature spec that "may lead to say incorrect design decisions"; Opus 4.6 takes a more generic creative direction. For cost, a common split is Opus 4.6 planning and Sonnet 4.6 executing, with evals per sub-agent (52:32–53:52) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Model Routing]].
- For later work on the same product: prompt the harness to leave "breadcrumbs" in JSON (the model overwrites it less), a timestamped log of tried, evaluated, bug found, fix implemented, worked; plus live high-level docs of the file structure. "Those two files ... are more than enough for Claude Code and a human to come in and start iterating" (54:53–55:56) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Memory Engineering]].
- Agent teams vs this harness: Claude Code uses the same harness as the Agent SDK, so the pattern can be built with agent teams (evaluator as a team member); the SDK runs in a cloud sandbox for long periods, where Claude Code "would just have to run on your machine" (with `caffeinate`). Prabaker sees generator-evaluator as "a subset of that teams approach"; front end, back end and integrator sub-agents could each have a critic. Anthropic ships what people love internally and "regularly unships things as well" (57:14–59:32) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Do not give the critic the generator's traces: they tried it, and it muddies "thoughts between the two model streams"; it is "very easy for the model to kid itself that something is working", and that leaks into the evaluator. Judge the output and let the generator reflect on its own work (01:00:16–01:00:53) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Measuring a harness: detailed rubrics per area (design, API design, code quality) give a start and end score per run; useful within a product or run, not comparable across them. For brownfield work, point the evaluator at the codebase and the spec. The pattern is opinionated (their stack is React, Postgres, Node) and suits greenfield; in brownfield, Wilson sees the whole SDLC automated instead (monitoring raises issues, an agent opens the PR, review runs, a human merges) (01:03:19–01:11:48) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Team ownership: ideas are adopted bottom-up; the originator ("Prithvi in this case") maintains it and makes it composable for other teams. Observability for "ultra-long-running" agents "is not fully solved yet" (01:06:01–01:06:41) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).
- Human in the loop: the aim is harnesses that do not need one. Hooks are the primitive for a stop condition that hands back to a human. When 3 of 10 runs succeed and 7 fail, they read the 7, adjust the harness prompts and retry, rather than "insert a human here to cover for any kind of stability issues" (01:08:36–01:10:46) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]). See [[Human-in-the-Loop]].
- Claude Code now has auto memory, "constantly memorizing little things as it goes"; turn trace lessons into prompt templates, CLAUDE.md or a skill (01:14:33–01:15:00) ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

## Entities

- [[Ash Prabaker]] and Andrew Wilson (Applied AI, [[Anthropic]]; Wilson is a solution architect in London); [[Claude Code]], [[Claude Agent SDK]]; [[Geoffrey Huntley]]; Boris Cherny (Claude Code creator), Prithvi (originator of the harness inside Anthropic) and Rakuten in passing ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

## Concepts

- [[Generator-Evaluator Loop]], [[Long-Running Agents]], [[Harness Engineering]], [[Context Compaction]], [[Context Rot]], [[Context Failure Modes]] (context anxiety), [[Ralph Loop]], [[Multi-Agent Systems]], [[LLM-as-Judge]], [[Agent Verification]], [[Taste]], [[AI Slop]], [[METR Time Horizon]], [[Agent Skills]], [[Progressive Disclosure]], [[Memory Engineering]], [[Human-in-the-Loop]], [[Error Analysis]], [[Definition of Done]], [[Model Routing]], [[Phase Boundaries]] ([[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]).

## Notable Quotes

- "Tuning a standalone evaluator to be skeptical is tractable. Making a generator self-critical is not." (slide, 19:54)
- "Most people say you can't grade taste, but ... we think you can if you have a strong enough opinion on it and you just kind of write it down." (21:31)
- "If you have vague criteria, you have vague critiques, the generator just kind of shrugs." (32:01)
- "The primary debugging loop was this, and not necessarily running more experiments. It was reading what the agent actually did." (33:28)
- "Then Opus 4.6 shipped — and half of what we just showed you became dead weight." (slide, 34:16)
- "It was right for 4.5, the frontier moved." (35:47)
- "Three agents, zero shared context. All coordination goes through files on disk." (slide, 36:12)

## Transcript Corrections

- 00:58, 01:52, 02:14, 19:31, 40:51, 01:06:01 and others: "code code", "Cloud Code", "cool code", "tool code", "gold code" → "Claude Code" (VOCABULARY.md, context)
- 04:18, 14:51, 37:27: "meter chart", "meter curve" → "METR chart" (slide "METR p50 horizon"; VOCABULARY.md)
- 04:18: "from Opus 3.7, it's around 1 hour" → "Sonnet 3.7" (slide table: Sonnet 3.7, ~1h)
- 16:02: "Sonic 3.7" → "Sonnet 3.7" (slide)
- 16:02: "like 20 minutes when it was Opus 3.5" → Sonnet 3.5 (Inference: no Opus 3.5 shipped; the history begins with Sonnet 3.5 at 06:02)
- 06:34: "Swebench" → "SWE-bench" (slide; VOCABULARY.md)
- 07:55: "Jeffrey Huntley" → "Geoffrey Huntley" (wiki page)
- 07:55: "Claude also released our own Ralph Loop" → "Anthropic" (context)
- 03:02: "context sense anxiety" → "context anxiety" (slide 10:50 "Context anxiety")
- 23:16, 31:28: "RALF loop", "rough loop" → "Ralph loop" (wiki page, context)
- 32:40: "six-fency" → "sycophancy"; "general elements of judge systems" → "general LLM-as-judge systems" (context)
- 17:53: "that quote that Andrei talked about" → "Andrew" (Inference: the co-presenter, who made the "frontier moves" point at 16:42)
- 31:28: "fast API route ordering" → "FastAPI" (slide)
- 33:54: "grapping them" → "grepping them" (context)
- 38:24: "a very detailed re-break" → "rubric" (context)
- 38:24, 44:00: "Playwright MTP", "Claude for Chrome MTP", "code for Chrome MCP" → "Playwright MCP", "Claude for Chrome MCP" (context)
- 37:56: "running dangerously escape permissions" → "`--dangerously-skip-permissions`" (context); "safe safe yellow" → "safe YOLO" (Inference)
- 41:28: "dump zone and smart zone" → "dumb zone and smart zone" (wiki page [[Phase Boundaries]])
- 42:27: "Ashish's presentation" → "Ash's" (context)
- 46:55: "Sauna and Opus" → "Sonnet and Opus" (context)
- 01:00:16: "have the value to be like" → "have the evaluator be like" (context)
- 01:14:33: "Claude.ai MD" → "CLAUDE.md" (VOCABULARY.md)
- 01:01:20: "superpowers" → Superpowers (wiki entity page; audience question, not compiled)

## Open Questions

- Which model had context anxiety? The 10:50 slide says context anxiety was "largely gone" with Opus 4.5, while Prabaker at 34:50 says Opus 4.5 "exhibited really bad context anxiety" and Opus 4.6 does not. Inference: one of them may be a slip (Sonnet 4.5 was the context-aware model of September 2025); the video does not settle it.
- Sprint contracts are presented as "the key innovation" (26:17), and the speech says the generator-evaluator loop "is still the core", but the 36:12 slide lists sprint contracts among the parts "Removed on Opus 4.6". The speech does not say what replaced them; Inference: the evaluator grades the final build against the rubric and spec.
- Compaction vs fresh windows, inside one talk: the harness moved to "one continuous session and compaction" on Opus 4.6 (34:50), yet takeaway 2 says "compaction does not equal coherence" and recommends "structured handoffs and clean contexts" (39:01). Elsewhere Anthropic's November 2025 post said "compaction isn't sufficient" ([[2025-11-26 Effective Harnesses for Long-Running Agents]]) and its prompting docs say to consider fresh windows ([[2026-11-30 Claude Prompting Best Practices]]). See [[Context Compaction#Open Questions]].
- METR figure for Opus 4.5: the slide gives 293 minutes ("corrected Mar 3 '26"); the wiki's research notes give 320 minutes for TH1.1 ([[METR Time Horizon]]). Inference: the slide may use a later correction.
- The blog post the session follows ("a couple weeks" before the AI Engineer Europe session) is not in the wiki. Inference: it is Anthropic's post on harness design for long-running application development, and "Prithvi" is probably Prithvi Rajasekaran, a co-author of [[2025-09-29 Effective Context Engineering for AI Agents]]; worth capturing as a source.
- The dollar cost ($200, 6 hours) and "half the cost" of the simplified harness are anecdotes from Anthropic's own demos, with no task-level comparison published in the talk.
- Update (2026-12-31): the Applied AI talk [[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]] has a slide pinning context anxiety on Sonnet 4.5 and saying Opus 4.5 no longer showed it, which supports the 10:50 slide over the 34:50 remark.
