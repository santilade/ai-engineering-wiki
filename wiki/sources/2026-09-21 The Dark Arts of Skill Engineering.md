---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-04-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-06-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-07-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-07-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-11-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-12-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-12-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-13-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-16-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-20-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-29-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-32-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-38-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-39-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-40-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-44-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-49-22.jpg]]"]
related: ["[[Paul Bakaus]]", "[[Impeccable]]", "[[Agent Skills]]", "[[Harness Engineering]]", "[[Forced Divergence]]", "[[AI Slop]]", "[[Generator-Evaluator Loop]]", "[[LLM-as-Judge]]", "[[Skill Evals]]", "[[Deterministic Agent Guardrails]]", "[[Prompt Caching]]", "[[Memory Engineering]]", "[[Progressive Disclosure]]", "[[Taste]]", "[[Reward Hacking]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[Gemini]]", "[[Agent Instruction Files]]", "[[Thariq Shihipar]]", "[[Anthropic]]", "[[2026-09-10 Design at the Speed of Adjectives]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[User Simulation]]", "[[Model Context Protocol]]", "[[Prompt Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, harness-engineering, design, skill-evals, ai-slop]
aliases: [The Dark Arts of Skill Engineering, Dark Arts of Skill Engineering, Paul Bakaus Skill Engineering Workshop]
---

A one-hour workshop by [[Paul Bakaus]] (Renaissance Geek, author of [[Impeccable]]) at the AI Engineer World's Fair (the demo screen's clock reads Mon Jun 29; posted 21 Sep 2026) on what he learned turning a design skill from "a system prompt and a prayer" into "a harness extension". His thesis: prompting is the floor and harness engineering the ceiling, because "the median is the model's gravity" and no amount of prose pulls a model off it. He shows nine techniques that do what a prompt cannot: blind sub-agents that argue, forced divergence, internal routing, skill memory, scripts whose stdout steers the model, hooks that block bad writes, a live-wired browser, per-harness and per-model builds, and gates that cannot be skipped ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). Video: https://www.youtube.com/watch?v=SQMCtZX3trg

## Key Points

### Why prose is not enough

- Impeccable began as one skill, `normalize`, that brought what Claude designed back to the design system of a large enterprise app he had built; he started from [[Anthropic]]'s frontend-design skill and grew more design skills until Claude Code, then Codex and other harnesses, became "a design harness" (01:36) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). The talk is about what he learned, not about Impeccable itself (02:17).
- Slop is a moving target: purple gradients gave way to "Claude beige" (italic serif, capitalized hero, eyebrow label, beige background), "not necessarily a bad design" but clearly AI-made (03:16–04:08) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[AI Slop]].
- The original frontend-design `SKILL.md` was about 55 lines of named bans ("NEVER use generic AI aesthetics: overused fonts (Inter, Roboto, Arial, system fonts)", "purple gradients on white backgrounds", "Never converge on common choices (Space Grotesk, for example)"). Slide: "Two deep flaws: it **over-applies**, and a ban just **relocates** the model to the next cluster" (04:23–05:24, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=297s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Why purple: Tailwind's default sample pages were purple. He learned the lesson earlier: he wrote jQuery UI, whose first default theme was orange, and "overnight" the web turned orange because people did not change the theme (05:24–05:53) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Slide: "The median is the model's gravity. Even 250 lines of real taste can't out-write it. A great prompt is necessary, and nowhere near enough." (06:12) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-04-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-06-12.jpg]]

### Thesis: a skill is a harness extension

- "Prompting is sort of like the starter level, but harness engineering is where you should end up": think of a skill the way [[Model Context Protocol|MCP]] is an extension of the coding harness, "not just a prompt that you package" (06:31, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=391s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Harness Engineering]].
- The nine "dark arts" (slide): make them argue, force divergence, route like a model, give them memory, the script talks back, hooks that fight back, live-wire the browser, compile to every harness, design for the weakest model. The build-along repo is github.com/pbakaus/impeccable-talks, starter in `dark-arts/starter` (07:12) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- The starter ("Spellbook · build along") is a small runnable skill: `SKILL.md` as router and setup, `sample/landing.html` as "a deliberately-median page to fix", `reference/argue.md` and `reference/diverge.md`, and `scripts/context.mjs`, `hook.mjs` and `seed.mjs` ("the entropy half of 'force divergence'"); five of the nine arts fit in an hour, with `YOUR TURN` markers to extend (11:52–12:02) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-07-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-11-52.jpg]]

### 1. Make it argue: two blind sub-agents

- Problem slide: "It grades its own homework. A model reviews a page, anchors on its first guess, and ships it." Asked to review its own work, Claude Code or Codex "will usually rate it as very high" (07:58) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Two failure cases when one thread both critiques and runs Impeccable's deterministic design linter (contrast, too many fonts, elements too close to an edge): a beautiful page with 500 detected polish issues gets called bad, and an empty or terrible page with no detected issues gets called great (09:03–09:56) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Fix in Impeccable's critique command: two sub-agents blind to each other. One is an LLM acting as design director (hierarchy, slop, heuristics, with browser tools); the other runs the deterministic detector and collects browser evidence. The main thread synthesizes both into one critique (10:11–11:06, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=611s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Generator-Evaluator Loop]].
- Slide: "Two blind opinions beat one confident guess. Two verdicts, one synthesis." Use it for code review, design review, security audit, plan or RFC critique, ranking outputs (12:28) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Codex never spawned the sub-agents at first: "in Codex, you have to explicitly as a user request the use of sub-agents", so a distributed skill is "out of luck". Slide "Level 1 · detect & degrade" (from `skill/reference/critique.md`): inside a `<codex>` block, spawn A and B if sub-agents are exposed and allowed; if exposed but not allowed, ask once and stop until the user answers; if not exposed, run sequentially and report "Assessment independence: degraded". "Detect the capability, ask once, **degrade loudly**. Never assume the runtime you wrote for." (12:47–13:40) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- "If Codex realizes it can get away with something it will do it": with no penalty it simply will not spawn sub-agents, so the skill makes it say it is giving the user a degraded experience, "and Codex hates that, so use that to your advantage" (14:09, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=849s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Live demo of `/impeccable critique` in Cursor with Composer (screen: "Composer 2.5 Fast"): the repo had an old Impeccable version and the sub-agents were not visible, but the critique shows priority issues, "Persona Red Flags" (Jordan, Riley, Casey, Morgan), a score trend over the last 5 runs (22 → 22 → 17 → 22 → 25) and a suggested order of follow-up commands (`clarify`, `typeset` + `colorize`, `craft`, `polish`) (15:00–16:38) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-07-58.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-13-40.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-16-38.jpg]]

### 2. Force divergence

- "A ban only moves the model around inside its own cluster": ban Inter and it picks Space Grotesk. His answer is an **anti-attractor**: a random seed of sorts, from user input or a script, that the model "could not have guessed" (16:59–17:28) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Forced Divergence]].
- Slide "Three ways out", cheapest first (20:24, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=1077s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]):
  - **Shave the safe picks** (in Impeccable, `brand.md`): "name your top 3 fonts, now discard all three", which shaves off the next-token prediction; it still converges eventually (17:57–18:25).
  - **Generate many, rank for novelty** (in his Radiant shader library, "not Impeccable yet"): write about 50 ideas, then a blind sub-agent keeps the 5 most distinct. For Radiant Shaders he also seeded with celebrities ("what would Rihanna look like as a shader?"). The ranker must be a sub-agent because it knows nothing of the session's prior context (18:25–19:33).
  - **Seed from outside the model** (`palette.mjs`): a script with over 100 hand-picked primary colors hands the model a starting color, "a region it never starts from", that it builds a palette around (19:33–20:13).
  - Slide: "Cheapest first: a prompt, then a ranker, then a seed. Each one makes the average harder to fall back into."
- So the same brief can produce very different results, because "I didn't want to have the whole internet look like everything else" (20:25) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-20-24.jpg]]

### 3. Route like a mixture of experts

- Cramming everything into one skill blurs it and instruction following drops. Example: the former frontend-design skill said to avoid system fonts, right for landing pages but wrong for product UI, which should feel native. A giant if/else block in the skill "wastes a lot of tokens, and honestly doesn't work very well" (20:38–21:33) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). He says [[Anthropic]] shipped a new version of that skill three weeks before the talk.
- Impeccable is one skill that routes internally like a mixture of experts: `impeccable critique` or `impeccable polish` loads a different `.md` file for the job, and from the brief it decides whether the work is **brand** (a landing page meant to attract attention) or **product** UI, then loads different rules for each register (21:33–22:35) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Progressive Disclosure]].

### 4. Give the skill memory

- Skills have no long-term memory by default. Claude has an environment variable that resolves to the skill's own directory ("No other harness supports this right now I believe"); Impeccable instead writes to an `.impeccable` folder at the repository root, git-ignored by default (22:47–23:43) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Each critique is saved there, so a later `polish`, even in another session, reads prior critiques and the page's progression. If the user rejects a critique ("I really like my Instrument [Serif] fonts"), the skill records the preference and respects it later (23:43–24:12) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Memory Engineering]].
- "Make the runs compound": useful for resumable agents, progress tracking, multi-session refactors and migrations. His own refactor skill runs across sessions, one file per session, building context until the whole codebase is done (24:12–24:53) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

### 5. Scripts that talk back

- "Buried rules get skimmed", worst with weaker models and long skills. A distributed skill runs on whatever the user has (Haiku, Grok, Gemini), so build for the model weakest at instruction following; GPT-5 mini "is not a very good rule follower" and consistently skips some of Impeccable's `.md` files and never starts live mode (25:22–26:57) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Impeccable is "bionic": scripts run inline at set points with prose around them. Every call runs `context.mjs`, which merges `PRODUCT.md` (Impeccable's product-strategy file: audience, goals) and `DESIGN.md` into the session; when they are missing it returns structured JSON saying so and what to do; it also checks for a new Impeccable version and tells the model to ask the user whether to update (26:57–28:28) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Instructions emitted on a script's stdout are followed "a lot more" than a rule in the prose. Slide: "The exit value is the prompt. Move the decision into a script that emits the instruction." Use it for environment-aware setup, dynamic onboarding, repo-state gating, adaptive flows (28:28–28:58, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=1708s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- The cost is [[Prompt Caching]]: the skill text still caches, but the dynamic shell output inserted into the thread does not, so avoid the technique for skills run many times where caching matters; it suits interactive work (29:08–29:36; Q&A 51:16) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-29-08.jpg]]

### 6. Hooks that fight back

- Bundled as one skill, Impeccable often goes uncalled when the user does not name it. So it ships design hooks, a design lint, that install into Claude Code, Cursor, Codex and GitHub Copilot: "a guardrail that fires on every edit" (29:36–31:04) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Deterministic Agent Guardrails]].
- Hook syntax and behaviour differ by harness. A `PostToolUse` hook reports a violation after the write and trusts the model to fix it; some weaker models (Composer in Cursor) do not follow that, so Impeccable uses a `PreToolUse` write gate that blocks the file from being written. Slide "Level 6 · PostToolUse + a write-gate": `hook(event) → detect(file) → additionalContext` after every edit; for Cursor, `if (detector.fails(proposedEdit)) return DENY` (`skill/scripts/hook.mjs`, `hook-before-edit.mjs`). "Your skill keeps working when **nobody called it**." (31:04–32:04, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=1864s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- "Passive guardrails beat a command no one remembers to run." Hooks are personalizable (your own ESLint rules, syntax guidelines). Example: Gemini animates images "like crazy" with hover zoom; the hook fires silently and "oftentimes you don't have to do anything. The model just course corrects" (32:31–33:54) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Ship ignore rules: hooks have false positives, so Impeccable allows ignores per file and within a CSS rule; "otherwise [it] gets really annoying very quickly" (33:54–34:37) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-32-30.jpg]]

### 7. Live-wire the browser

- "You can't really tune pixels through a chat box." Ask which harness capabilities you can exploit; Codex desktop has an in-app browser and screenshot tool (34:37–35:25) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Impeccable live mode does not use MCP. It starts a small live poller (`live-poll.mjs`) and inserts a snippet into the dev server; events on the page go back to the poller by server-sent events; the poller then exits, and its stdout tells the model what happened and, per the skill, what to build and send back (35:55–37:05) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Demo in Cursor: pick an element, choose a sub-command and the amount of variance, hit go; the agent wraps the element, writes three CSS-marked headline variants ("Stacked proof line", "Accent emphasis", "Question hook") that the user cycles through and accepts or discards. Users can also insert elements, draw, annotate, dictate, and view `DESIGN.md` rendered as HTML (37:35–39:56) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). Slide: "Drag a knob in the running app; the agent rewrites the variant and the page updates. No regeneration." (40:06)
- He cites "[Thariq]'s" blog post that HTML communicates better than markdown, and agrees that `DESIGN.md` is better visualized as HTML (39:33) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). Inference: [[Thariq Shihipar]]; the post is not ingested.

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-38-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-39-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-40-06.jpg]]

### 8. It worked on my machine: compile to every harness

- "Just symlink `.claude`" works for a personal skill, not one shipped to many users. "Unfortunately, Anthropic has still not adopted [AGENTS.md]" (40:07–41:03) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Agent Instruction Files]].
- Slide "Level 8 · the differences that bite" (44:10, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=2463s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]):
  - Sub-agents: widely supported, but who can spawn one differs: Claude programmatic, Codex needs the user's OK, Cursor agent-chosen; predefined agents use different syntax per harness.
  - Ask the user: Claude and Cursor anytime; Codex only in plan mode, so outside plan mode a Codex skill "simply doesn't" ask and infers from context. Impeccable has lines telling Codex to stop and ask.
  - Background jobs: Claude auto-wakes the thread when a job exits; others do not, so live mode runs as a foreground task in Cursor and Codex and blocks the chat.
  - Watchers: tail-and-watch exists but is throttled harder than a job-exit wakeup.
  - Edit hooks: Claude Post, Codex Post, Cursor Pre-gate, the rest none.
  - "That is the **harness** axis: mechanical gaps the build absorbs, behavioral ones your skill detects and degrades around. The other axis is the model itself."
- Every model is overfitted differently: Gemini animates pictures; Codex loves bad letter spacing, extremely rounded borders and hairline borders, on a hospital site or a kids' site alike. The same holds for code architecture and preferred npm packages (44:11–45:02) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- So Impeccable builds per harness and per model: a substitution variable picks the right ask-user tool for the harness, and XML blocks for Gemini, Codex and others insert model-specific "overfitting avoidance rules", because "if you tell Claude not to letter-space too much, it will letter-space in the exact opposite direction" (45:32–46:32) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). The summary slide: "one source, every IDE, per-model patches" (`transformers/*`, `build.js`).
- `npx skills` copies or symlinks the first directory into every harness folder and does not honour per-harness directories, so he wrote his own installer CLI (46:34–47:04) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-44-10.jpg]]

### 9. Design for the weakest model; gates that cannot be skipped

- "A weaker model has opinions just fine, but what it loses is the discipline to follow yours." GPT models love the word "gate", so a `codex.md` loaded only for Codex gives it eight gates it must pass and may not compress, and has it log each gate's result ("I just passed gate one") (47:20–48:26) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- "If the gate can be skipped it will be": if a model can wiggle out of a difficult step it will, so "make it unskippable" (48:26–48:53, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=2906s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Reward Hacking]].
- Closing slide "Nine things a prompt can't do" maps each art to a file: reviews itself (`reference/critique.md`), escapes the average (`reference/brand.md`, `palette.mjs`), routes per surface (`SKILL.src.md`), remembers (`critique-storage.mjs`), adapts to your repo (`live.mjs`, `context.mjs`), guards every edit (`hook.mjs`), tunes in the browser (`live-poll.mjs`), runs on any harness (`transformers/*`, `build.js`), holds on weak models (`craft.md`) (49:22) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). Impeccable is Apache 2.0 (49:50).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-49-22.jpg]]

### Q&A: the eval harness

- Impeccable has many end-to-end tests in its repo, LLM-driven and Playwright (useful for the live-mode scripts). Beyond that, a private eval harness (not open source) replicates each harness he cares about (Claude Code via the Claude Code SDK, Codex, Gemini) and its tools such as browser screenshots (52:33–53:48) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Because initialization asks the user questions ("what would you like your page not to feel like?"), an LLM plays the user against the agent. A mixture-of-experts design judge "give[s] it eyes" to score each result, across 20 niches (for example an Italian restaurant), on GPT-5.5, Opus and Sonnet, 5 to 10 runs each per skill release, also against competitors such as the frontend-design skill (54:00–54:46) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Skill Evals]].
- Ablation: "every line of Impeccable is ablation tested". Each rule carries an XML tag with a unique ID; the harness removes the line, reruns the evals on all models, adds it back, and uses Impeccable's deterministic detector to see whether the output changed (for example a rule against gray text on colorful backgrounds) (45:02; 54:46–55:57, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=3286s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). "It started vibes based, and now it's really truly well tested."

### Q&A: taste, the future of skills, distribution

- Taste evals "don't work particularly well": "I don't think taste can be solved at a model level ... taste is scars and unique." Models judge function well (is the right thing in the first viewport?) but not taste; Gemini rates a first viewport higher the more is crammed into it ("the models are often maximalist"), so he builds judges that invert the model's response. His design-director judge works "marginally better than random", good enough for a first pass before his own eyes (56:26–58:21, [video](https://www.youtube.com/watch?v=SQMCtZX3trg&t=3386s)) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]). See [[Taste]] and [[LLM-as-Judge]].
- Future: Impeccable is "outgrowing" what skills allow; live mode was "a Jurassic Park experiment" that works better than expected but would be better as a first-party harness integration. Most skills "should probably be written by the individual users"; those who package and share skills must invest more, since many shared skills fail on models the author did not use: "I would rather see less skills in the ecosystem that are really battle tested." There is no common way to test skills; his eval harness and his installer and compiler could be released standalone (58:50–01:01:07) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- MCP: he rarely uses it because "it polluted my context many times" (01:01:26) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).
- Distribution: Codex and Claude Code have plugin marketplaces, but the Claude Code one "doesn't work particularly well": updates often fail through caching. skills.sh (`npx skills`) is "a great project" he would like to standardize around, but it cannot compile per harness; his pull request there is still under discussion. Microsoft has another project he could not name. "There's definitely no industry standard for distribution yet" (01:02:24–01:04:17) ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]).

## Entities

- [[Paul Bakaus]] (speaker), [[Impeccable]], [[Anthropic]] (frontend-design skill), [[Claude Code]], [[Codex]], [[Cursor]] (Composer), [[Gemini]], [[Thariq Shihipar]] (HTML-over-markdown post, inferred).
- Passing mentions: Renaissance Geek, GitHub Copilot, Tailwind, jQuery UI, Radiant Shaders, GPT-5.5, GPT-5 mini, Opus, Sonnet, Haiku, Grok, skills.sh, Playwright, Microsoft, "Ben from Contra".

## Concepts

- [[Agent Skills]], [[Harness Engineering]], [[Forced Divergence]], [[AI Slop]], [[Generator-Evaluator Loop]], [[LLM-as-Judge]], [[Skill Evals]], [[Deterministic Agent Guardrails]], [[Prompt Caching]], [[Memory Engineering]], [[Progressive Disclosure]], [[Taste]], [[Reward Hacking]], [[Agent Instruction Files]].

## Notable Quotes

- "The median is the model's gravity." (06:12, slide)
- "Prompting is sort of like the starter level, but harness engineering is where you should end up." (06:31)
- "Two blind opinions beat one confident guess." (12:28, slide)
- "Detect the capability, ask once, degrade loudly. Never assume the runtime you wrote for." (13:40, slide)
- "If [Codex] realizes it can get away with something it will do it." (14:09)
- "The exit value is the prompt." (29:08, slide)
- "Passive guardrails beat a command no one remembers to run." (32:31)
- "A weaker model has opinions just fine, but what it loses is the discipline to follow yours." (47:20)
- "If the gate can be skipped it will be." (48:26)
- "I would rather see less skills in the ecosystem that are really battle tested and proven." (01:00:14)

## Transcript Corrections

- 00:28, 01:36 and throughout "claw code", "clawed code", "cloud code" → "Claude Code"; "claw" → "Claude" (VOCABULARY.md)
- 01:36 and throughout "codecs", "codeex" → "Codex" (VOCABULARY.md)
- 01:36, 21:06 "Anthropics funed design skill", "anthopic front end design skill" → "Anthropic's frontend-design skill" (slide `frontend-design / SKILL.md`)
- 03:42–04:08 "claw beige", "cloud beige" → "Claude beige" (wiki page [[AI Slop]], earlier Bakaus talk)
- 04:23 "named bands" → "named bans"; "pure pros" → "pure prose" (slide "Named bans")
- 04:57 "inter robboto arial" → "Inter, Roboto, Arial"; "space grotesque" → "Space Grotesk" (slide)
- 05:24 "not to use in" → "not to use Inter" (context, slide)
- 05:24 "Taywin's" → "Tailwind's" (context, "because of Tailwind" in the same sentence)
- 09:03 "design llin...linter" → "design linter" (caption stutter; context)
- 10:37 "L&M" → "LLM"; "uristics" → "heuristics" (context)
- 11:16 "PBA Aus/impeccable miners talks" → "pbakaus/impeccable-talks" (slide)
- 11:52 "there's a troy here too" → "README" (Inference: context; the screen shows the starter README)
- 15:00 "composer sponsor sub agents" → "Composer spawns sub-agents" (context; screen "Composer 2.5 Fast")
- 16:59 "our Ben just moves the problem" → "a ban just moves the problem" (slide "Two deep flaws ... a ban just relocates")
- 16:59 "ban enter into the model graphs graph space grotesque" → "ban Inter and the model grabs Space Grotesk" (Inference: context)
- 17:28 "save next step prediction", "different seat" → "safe next-step prediction", "different seed" (context)
- 17:57 "shave the save pics" → "shave the safe picks" (slide)
- 18:25 "radiant shaders" → "Radiant Shaders" (VOCABULARY.md)
- 19:04 "Ryana" → "Rihanna" (context)
- 19:33 "random seat" → "random seed"; "color.js" → `palette.mjs` (slides 20:24 and 49:22 show `palette.mjs`; Inference: he misspoke or the file was renamed)
- 22:04 "brandandy" → "brand-y" (context, "brand" register)
- 24:12 "instrument fonts" → "Instrument [Serif] fonts" (Inference: VOCABULARY.md, Claude-beige font)
- 24:12 "resumable gradients" → "resumable agents" (speaker's own correction)
- 25:22, 54:26 "GPD55" → "GPT-5.5" (VOCABULARY.md)
- 26:03 "Grock" → "Grok" (context)
- 26:32 "GPD5 mini" → "GPT-5 mini" (context); "life mode" → "live mode" (slide, demo)
- 26:57 "context. MJS", "context M.JS JS" → `context.mjs` (slide, starter README)
- 27:22 "product MD", "design MD" → `PRODUCT.md`, `DESIGN.md` (screen shows `DESIGN.md`)
- 31:04 "composer and cursor" → "Composer in Cursor"; "pre-tool use", "post tool use" → `PreToolUse`, `PostToolUse` (slide)
- 32:04 "hardnesses" → "harnesses" (context)
- 35:55 "live polar", "polar" → "live poller" (slide `live-poll.mjs`); "serverside events" → "server-sent events" (VOCABULARY.md)
- 39:33 "Tariq's" → "Thariq's" (Inference: VOCABULARY.md, wiki page [[Thariq Shihipar]])
- 40:07 "ship a scale" → "ship a skill"; "sim link.cloud" → "symlink .claude"; "agents.m MD" → "AGENTS.md" (context, VOCABULARY.md)
- 41:03 "Anthropica" → "Anthropic"; "agents. MD" → "AGENTS.md" (VOCABULARY.md)
- 43:46 "Tail watch" → "tail-and-watch" (slide)
- 45:02, 52:33 "EVA harness", "Evals harness" → "eval harness" (context)
- 46:03 "let her space" → "letter-space" (context, "letter spacing" at 44:11)
- 46:34, 47:04 "MPX skills", "impact skills" → "npx skills" (VOCABULARY.md, wiki page [[Agent Skills]])
- 48:19 "lock every single result" → "log every single result" (Inference: context)
- 49:50 "MPX impeccable skills install" → `npx impeccable skills install` (Inference: context)
- 53:39 "cloud codecs in Gemini" → "Claude, Codex and Gemini" (context)
- 55:22 "runs the evolves" → "runs the evals" (context)
- 01:00:14 "wide west" → "wild west" (context)

## Open Questions

- Model-specific rules vs model-neutral skills: Bakaus builds per-model patches and Codex-only files, and says overfitting is per model ([[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]); [[Addy Osmani]] says a step justified only by a model name belongs in an issue, because skills written against one model's failures made a stronger model worse ([[2026-11-18 Agent Skills Philosophies and Tips]]). Bakaus's per-line ablation is how he checks the patch helps each model. Kept on [[Agent Skills#Open Questions]].
- AGENTS.md: Bakaus (June 2026) says Anthropic "has still not adopted" it; the wiki's research notes say [[Claude Code]] reads AGENTS.md when no CLAUDE.md exists ([[2026-11-30 Prompt Engineering Research]]). The talk may predate the change or mean that Claude Code does not use it as its primary file. Kept on [[Agent Instruction Files#Open Questions]].
- Codex sub-agents: Bakaus's account (the user must explicitly request them) supports the research notes against [[Charlie Guo]]'s "used out of the box"; see [[Codex#Open Questions]].
- Idea counts: he says 100 shader ideas ranked by a sub-agent (19:04); the slide says about 50 ideas, 5 kept (20:24). Kept the slide's numbers as the technique and the spoken figure as his Radiant run.
- Which Claude environment variable points at the skill directory (22:47)? Not named on screen. Inference: probably a skill-directory variable such as `CLAUDE_SKILL_DIR`; not checked.
- "Andrew" (01:03:26): the skills.sh maintainer he has asked to merge his pull request; not identified. "Ben from Contra" (56:26): not identified.
- Microsoft's distribution project (01:03:51) is not named.
- No numbers from the eval harness or ablation runs are shown, and the harness is private; the claims about per-line ablation and judge quality ("marginally better than random") are his own.
- Possible tangent for another line: design tooling (Claude beige, Radiant Shaders, design judges) is close to a design-engineering line rather than software factories.
