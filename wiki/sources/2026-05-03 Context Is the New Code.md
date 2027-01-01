---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-01-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-03-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-04-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-04-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-05-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-06-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-08-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-10-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-11-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-12-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-14-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-15-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-15-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-16-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-17-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-19-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-19-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-20-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-22-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-46.jpg]]"]
related: ["[[Patrick Debois]]", "[[Tessl]]", "[[Context Development Lifecycle]]", "[[Context Engineering]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Automatic Prompt Optimization]]", "[[Agent Instruction Files]]", "[[Model Context Protocol]]", "[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Prompt Injection]]", "[[Agent Sandboxing]]", "[[Context Graphs]]", "[[Self-Improvement Loop]]", "[[Feedback Loops]]", "[[Data Flywheel]]", "[[OpenClaw]]", "[[Agentic Control Loops]]", "[[Kyle Mistele]]", "[[Simon Willison]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Eval Datasets]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[Amp]]", "[[Agent Supply Chain]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, agent-skills, evaluation-engineering, devops]
aliases: [Context Is the New Code, Context Development Lifecycle Talk, Patrick Debois CDLC Talk]
---

A 27-minute talk by [[Patrick Debois]] ([[Tessl]]) opening the architect track at AI Engineer Europe in London (slide: "AI Engineer London 2026"; posted 3 May 2026). His claim: context (prompts, rules, skills, docs, memory) is becoming the code, so it needs the lifecycle code already has. He maps DevOps onto it as the **[[Context Development Lifecycle]]**: Generate, Evaluate, Distribute, Observe, with tools for each step and a "context flywheel" that spreads fixes from one developer to the whole organization ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). Video: https://www.youtube.com/watch?v=bSG9wUYaHWU

## Key Points

### Why context is the new code

- He rarely touches code any more; he tells the AI what to change, so the prompt generates the code. Code is also turning back into context: Tessl's onboarding for AI agents had to handle Python, Node.js and their different package tools, which would take "a lot of coding", so it became a skill: first find the package manager, then the ecosystem, then do the steps with the user. "It solved a lot more problems than we could ever code" (01:14–02:20) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- The slide shows both directions: Prompt → Code (a prompt "generates" a `fetch_user` function with retries and a timeout) and Code → Skill (the same code "packaged as" a skill, "API Fetch Best Practices", with an Evals section: "timeout param is set", "retries ≥ 3") (01:14, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- The parallel is DevOps: in 2009 he asked "what if ops looked more like dev?"; last year he asked what a context development lifecycle would look like if the software development lifecycle shifts to context (02:37–03:04) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-01-14.jpg]]

### The lifecycle

- An infinity loop with four steps (slide): **Generate** ("Making implicit knowledge explicit"), **Evaluate** ("TDD for context"), **Distribute** ("Context as a package"), **Observe** ("Learn from use in the wild"). Generate context, test it, distribute it to colleagues and other parts of the organization, observe whether it works, then adapt and regenerate (03:18). The slide links a Tessl post, tessl.io/blog/context-development-lifecycle-better-context-for-ai-coding-agents ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Context Development Lifecycle]].

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-03-18.jpg]]

### 1. Generate

- The simplest context is what you type when prompting (03:54). Next come reusable prompts: rules and instructions files, now converging on `AGENTS.md` ("Boo Claude for still calling it [CLAUDE.md]") (04:23) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Agent Instruction Files]].
- Library documentation, because the model may not know the version you use and hallucinates ("Is it version two, version three?"); the slide "Context from code and docs" shows Context7 ("Up-to-date Docs for LLMs and AI code editors"), Ref (ref.tools, "Context for your agent ... searching public and private docs. No context bloat.") and Context Hub (github.com/andrewyng/context-hub: curated, versioned docs so agents stop hallucinating APIs) (04:51, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Connectors pull context from anywhere via [[Model Context Protocol|MCP]]: GitLab, GitHub, Slack; "even a ticket is creating context". Slide "Context Connectors": the GitHub MCP Registry and Unblocked's MCP plugin (05:32, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- The "new kid on the block": writing prompts as a specification ([[Spec-Driven Development]]), which the agent breaks into a plan and step-by-step prompts (05:45) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- The problem: "you change two lines in your CLAUDE.md. Do you know the impact? Is it like YOLO? Looks good to me" (06:10) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-04-50.jpg]]

### 2. Evaluate: test levels for context

He maps code test levels onto context (06:26–13:44) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Skill Evals]], [[Evaluation Engineering]].

- **Linting.** Validate context against its format's spec. Slide "Skill review ~ Linting": Tessl's validation of a `terraform-style-guide` skill passes 11 of 11 checks, among them `skill_md_line_count` (354 lines, ≤ 500), `frontmatter_valid`, `name_field`, `description_field` (165 chars), and optional `compatibility`, `allowed-tools` and `metadata` fields; docs.tessl.io/evaluate/evaluating-skills (06:59–07:22, slide).
- **A "Grammarly" for context.** Ask the model whether it understands what you wrote: two words are not verbose enough, and the feedback says what is not explicit or complete. He voice-codes because he is "way more elaborate" speaking than typing (07:38–08:36).
- **LLM-as-judge evals, like unit tests.** Put a convention in the instructions file ("All API routes must use the /awesome prefix"), prompt "add me a new endpoint to save a user", and ask a judge whether the generated route starts with `/awesome`. A regex would do here, but the point is judging against your own criteria: without the context "no LLM is ever going to prefix your URL with awesome", so the test shows what your team-specific context adds, and whether it still holds when you switch agents (Gemini vs Copilot). Suites of these can check code, infrastructure as code or config files (08:44–10:16, slides). See [[LLM-as-Judge]].
- **Judges with tools, like end-to-end tests.** Give the judge tools in a sandbox so it can run the code: the slide's judge prompt has a static check (URL contains `/awesome`) and a live one (execute `curl -X POST /awesome/user` and verify HTTP 200 with valid JSON), then gives a PASS/FAIL verdict. Run a scenario at a given commit with and without a piece of context: "did it make a difference? Yes or no?" (10:44–11:26, slide).
- **Optimize.** Since the tests say what is missing, a Code Action can "fix this context, improve this context". Slide "Skill optimize ~ Code Actions": `tessl skill review --optimize ./arduinoskill` takes an Arduino skill from a 33% to a 96% "skill quality score" in 3 automated iterations (before: vague best practices, no examples, missing evals; after: concrete best practices, examples with code, evals included); the slide labels the gain "+63%" (it is 63 points) (11:55, slide). See [[Automatic Prompt Optimization]].
- **CI/CD.** Evals are non-deterministic, so one pass or fail means nothing ("you're going to be in for a treat"): run five times and count successes. He gives sets of tests an error budget: the ones he cares about may fail only minimally, others more (12:28–13:44). The slide "CI/CD and Evals" (partly cut off on camera): "Non-deterministic ≠ untestable — think error budgets"; "Run 5+ trials; force binary decisions, not fuzzy scores"; "Fast subset locally → full suite on CI → scheduled [...]"; "Mine production failures — they're your best eval data"; "Every context change reruns the suite — no exception[s]"; "Vendor metrics lie — define your own"; link tessl.io/blog/cicd-for-context-in-agentic-c[...] (12:28, slide).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-10-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-11-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-12-28.jpg]]

### 3. Distribute: context as a package

- Checking context into the repo is zero-friction sharing; reuse across projects and teams needs what code has: libraries (packages you install), then registries to discover them (14:02–14:52) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Slide "Skills: the distribution journey" (file in repo → versioned package → published to registry): (1) a committed `SKILL.md`: zero friction, any agent can reference it by URL, works with any tool, but no versioning or pinning and invisible beyond your team; (2) a context package: semantic versioning, dependency declarations, evals bundled with the skill, one install command (`tessl install acme/skill@1.2.0`), pinnable and reproducible; (3) a registry and marketplace (tessl.io/registry, skills.sh): searchable, ratings and reviews, trusted publisher verification, security and provenance data, cross-tool compatibility tags (14:02, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- On public registries (slide: skills.sh, the Tessl Registry as "The package manager for agent skills and context", Claude Code marketplaces): "the reality is 99.9 [percent], and I mean that in a very sincere way, of the skills is crap"; hardly any meet a quality standard when you run evals on them, though that will likely improve. Companies increasingly want their own private registry (14:52–15:40, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Skills (and plugins, which can also contain MCP) look like the package format: a skill holds context, scripts and documents, and all coding agents adopted the format (slide quotes agentskills.io: a folder with `SKILL.md` plus optional `scripts/`, `references/`, `assets/`, loaded by progressive disclosure) (15:48, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Agent Skills]].
- With packages come dependencies, "and I'm sorry, but also with context we're going to have dependency hell": a frontend context package may conflict with the React one, so packages start to mirror library versions (16:21) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Security: "[OpenClaw]. Thank you for that": everybody learned that running skills from strangers on a laptop needs checks (16:48). Slide "Context security scan": Snyk Skill Scan (labs.snyk.io/experiments/skill-scan) on a `clawdtm-skills` skill finds 2 issues in 9 checks ("Improper Credential Handling", "Third-Party Content Exposure"); the passed checks include prompt injection, malicious code, suspicious downloads, secret detection, unverifiable dependencies, direct money access and modifying system services ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[OpenClaw]].
- Provenance: who built the skill, how, with which model; an "AI SBOM" for context, like the SBOM for packages. Slide "Context provenance": an AI-SBOM JSON spec on GitHub (`AISBOM_spec.json`, "Generative_AI_Details") and AI Blame (`git-ai blame src/auth.ts`, linking lines of AI code to the model and prompt that produced them; the slide text is blurred) (17:22, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-14-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-16-48.jpg]]

### 4. Observe: learn from use

- To maintain context others use, like a library, you need feedback. Agent logs are a good source: one developer who hits a gap can fix their own context ("almost like TDD"), but at team or organization scale you can scan logs for every time an agent said it was missing something, create that context once and distribute it, so "the impact of improvement is for everybody" (17:54–18:38) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Standards for logs are appearing, "like the [AGENTS.md]" for instructions (Inference: "agent and D" heard; the slide shows the Agent Trace Spec) (19:07). Slide "Learn from Agent logs": Agent Trace Spec v0.1.0, RFC, January 2026, CC BY 4.0, "8 companies aligned on a common agent trace standard" (Cursor, Cognition, Cloudflare, Vercel, git-ai, opencode, Jules, Amp), quoting Foundation Capital's context-graphs line "a living record of decision traces stitched across entities and time — so precedent becomes searchable: not just what happened, but why"; cognition.ai/blog/agent-trace. The next slide shows Entire ("Every commit tells a story. Now you can read it."): a CLI that hooks into git to capture agent sessions on every push and index them alongside commits; open source, MIT, announced with a $60m seed round (19:22–19:44, slides) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Context Graphs]].
- PR feedback is context feedback: a PR was made with certain context, so instead of "arguing on the PR", improve the context so the next iteration does not hit the same problem (19:24) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Self-Improvement Loop]].
- Production is feedback too. Slide "Context from production code": Hud (hud.io) gathers errors and performance data per service and function at runtime and shows it in the IDE (call graph, requests per day, latency, error rate); when code fails it says which changed code failed with what input and output, and offers to create a test case "so the next time we don't hit this again in production" (19:44–20:12, slide) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Feedback Loops]].
- Agents also need watching for "strange things" in production. Testing sandboxed agents, he told one to find anything useful to break out: it used his environment variables; once he removed the secret, it went for his memory files. So trace whatever the agent does (20:31–21:03) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Agent Sandboxing]].
- **Context filter.** A sandbox cannot filter context: a coding agent loads `AGENTS.md` and `SKILL.md` without restriction, so a downloaded file is loaded at once. He proposes a context filter, "think of this as a web application firewall", that strips patterns and prompt injections from incoming context (21:36–22:13; the slide, with a GitHub link, is unreadable on camera) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Prompt Injection]].
- Harness engineering also needs full observability (logs, traces, feedback), useful for training and "as much useful for running your own pieces well" (22:13) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-19-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-20-30.jpg]]

### Two loops and the context flywheel

- Slide "Skills Development lifecycle": Create (context) → Test (evals) → Distribute (share and deliver) → Observe (measure and learn). Create and test form the **author loop**, "your library authoring tool loop"; the full cycle is the **organization loop**: someone else uses my library, and I watch whether it still works for them (22:36–22:47) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Slide "Context Flywheel": context spirals out from Individual (personal knowledge) to Team (shared understanding) to Set of Teams (cross-functional knowledge) to Organization (institutional wisdom), labelled "Amplification". Most people work solo, "honing, crafting your own kind of markdown"; make adding missing context a team reflex, then share across teams so a fix in one team is reused by another (23:08–23:34) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]). See [[Data Flywheel]] for a different flywheel.
- Closing slide: "Context is the fuel. Coding agents are the engine." Users cannot change the LLM, "but I can optimize my context", in "a more engineered way than just copy and pasting things and hoping for the best" (23:46) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-22-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-08.jpg]]

### Q&A

- An audience member tests a definition by consistency: have several agents in parallel turn a loose problem definition into a crisp one; if the results are all over the place, the definition was poor and goes back to an architect; if they agree, carry on downstream (25:00–25:40) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).
- Debois's answer: people underestimate that writing context instead of code does not save the time they hoped, because done rigorously "you're going to spend time on writing the right evals"; instead of one prompt you now get all the eval prompts right, and advanced teams build their own process for evals on their business case (25:52–26:38) ([[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]).

## Entities

- [[Patrick Debois]] (speaker), [[Tessl]] (his employer; `tessl skill review`, `tessl install`, the Tessl Registry), [[OpenClaw]].
- Passing mentions: Context7, Ref (ref.tools), Context Hub (Andrew Ng's repo), GitHub MCP Registry, Unblocked, skills.sh, Claude Code marketplaces, Snyk Skill Scan, AI-SBOM, git-ai (AI Blame), Agent Trace Spec (Cognition and others), Foundation Capital, Entire, Hud, Grammarly, Gemini, Copilot, AI DevCon (London, 1–2 June 2026, which he curates).

## Concepts

- [[Context Development Lifecycle]], [[Context Engineering]], [[Agent Instruction Files]], [[Model Context Protocol]], [[Spec-Driven Development]], [[Agent Skills]], [[Skill Evals]], [[Evaluation Engineering]], [[LLM-as-Judge]], [[Test-Driven Development]], [[Automatic Prompt Optimization]], [[Prompt Injection]], [[Agent Sandboxing]], [[Context Graphs]], [[Self-Improvement Loop]], [[Feedback Loops]], [[Data Flywheel]].

## Notable Quotes

- "I would say like context is the new code because it's being generated." (01:14)
- "You change two lines in your [CLAUDE.md]. Do you know the impact? Is it like YOLO? Looks good to me." (06:10)
- "No LLM is ever going to prefix your URL with awesome." (09:26)
- "The reality is 99.9, and I mean that in a very sincere way, of the skills is crap." (15:06)
- "Also with context we're going to have dependency hell." (16:21)
- "If you give the engine the wrong fuel, which is context, they're not going to perform." (23:46)

## Transcript Corrections

- 00:51 "Context is a new code" → "Context is the new code" (title, slide)
- 04:23, 08:44 "agent.md" → `AGENTS.md` (slide "Rules, Instructions - Agent.md" showing AGENTS.md; VOCABULARY.md)
- 04:23, 06:10 "Claude.md" → `CLAUDE.md` (VOCABULARY.md, wiki page [[Agent Instruction Files]])
- 05:30 "MC" → "MCP" (slide "Context Connectors" with GitHub MCP and the Unblocked MCP plugin)
- 08:52 "every API point must use the prefix awesome" → "every API [route]" (slide: "All API routes must use the /awesome prefix")
- 09:51 "your content or your company specific" → "your [context]" (Inference: context)
- 14:52 "the Tesla registry" → "the Tessl registry" (slide "tessl.io/registry")
- 16:48 "Open claw" → "[OpenClaw]" (wiki page, VOCABULARY.md)
- 19:07 "like the agent and D" → "like the [AGENTS.md]" (Inference: sound and context; the slide shows the Agent Trace Spec)
- 24:13, 26:38 "Tessel" → "Tessl" (video title, description)

## Open Questions

- "almost like sonar CICD model for context" [?] (22:47): could be "similar CI/CD model" or Sonar the code-quality company ([[Sonar]]); the transcript alone does not settle it.
- Code into context vs context into code: Debois replaced onboarding code with a skill because the skill "solved a lot more problems than we could ever code" (02:20), while [[Kyle Mistele]] (July 2026) says "I don't think you should ever send an agent to do deterministic code's job" ([[2026-07-25 Loop Engineering from First Principles]]). Inference: Debois's case (unknown package managers and ecosystems, with the user in the loop) is the open-ended work Mistele leaves to agents, so they may not conflict. Kept on [[Context Development Lifecycle]] and [[Agentic Control Loops]].
- Context filter vs filter skepticism: Debois proposes a WAF-like context filter against prompt injection in loaded `AGENTS.md` and skills (21:42), while [[Simon Willison]] calls catching "95% of attacks" "very much a failing grade" and the research notes put the defense in architecture, not filters ([[2026-11-30 Harness Engineering Research]]). The filter's design is not shown (the slide is unreadable). Kept on [[Prompt Injection]].
- Trials per eval: Debois says run 5+ trials and use error budgets (slide, 12:28); other skill-eval sources use 3 runs ([[Skill Evals#Open Questions]]). No source here says how many trials beat run-to-run noise.
- Is evaluating all context worth it? Debois: "Every context change reruns the suite — no exception[s]" (slide), and rigorous context work means spending time on evals (26:10). [[Jason Liu]] does not eval personal skills wired to live connectors ([[2026-07-24 Setting Yourself Up for Success]]). Kept on [[Skill Evals]].
- The 33% → 96% "skill quality score" is Tessl's own metric on one skill, measured by Tessl's tool; what it scores (a judge rubric vs task success) is not stated. The "99.9% of skills are crap" figure is his estimate, not a measurement; it agrees in direction with [[Nick Nisi]]'s 95% deletion ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- The Agent Trace Spec, Entire, Hud, Snyk Skill Scan and AI-SBOM appear only as slides; none is ingested.
- Later talk: in November 2026 Debois covered how a whole team shares a factory ([[2026-12-14 Multiplayer Software Factories]]); this May talk is about context as a team asset, and the factory-maintenance problem there (stale context, drifting skills) is the Observe step here.
