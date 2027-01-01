---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-52-26.jpg]]", "[[raw/software-factories/repos/stablyai-orca/docs/site/content/docs/cli/computer-use.mdx]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]"]
related: ["[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[Codex]]", "[[Agent Verification]]", "[[Agent Permissions]]", "[[Code Mode]]", "[[One-Way and Two-Way Doors]]", "[[Orca]]", "[[Factory Missions]]", "[[Tool Engineering]]", "[[Agent Sandboxing]]", "[[Thariq Shihipar]]", "[[Warp]]", "[[2026-11-30 Orca Repo]]", "[[2026-08-10 How Codex Works]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-10-06 Cooking with Codex]]", "[[Charlie Guo]]", "[[Gabriel Chua]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[Universal Verifier]]", "[[OpenAI]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[2026-04-19 The Future of MCP]]", "[[Agent Tool Protocols]]", "[[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-tools, personal-agents, tools]
aliases: [Computer-Use Agent, Desktop Control, GUI Agent, Appshots, Appshot]
---

Computer use is an agent operating a graphical computer (seeing the screen, moving the cursor, clicking and typing) to reach apps that have no API, plugin or CLI. Sources in this wiki use it for two jobs: verifying software from the user's side, and doing knowledge work in signed-in desktop apps. All of them treat it as the surface of last resort, after structured tools ([[2026-07-24 Setting Yourself Up for Success]], [[2026-11-30 Orca Repo]]).

## Explanation

### When to use it

- Prefer a programmatic path: [[Orca]]'s docs tell agents to use shell, git, HTTP or CLIs whenever one exists, and run computer use as "snapshot, act, snapshot" over accessibility trees ([[2026-11-30 Orca Repo]]).
- [[Jason Liu]]'s slide "Taking Actions: choose the surface" ([[OpenAI]], July 2026) ranks three surfaces in [[Codex]]: a structured plugin when a connected app exposes the data as fields or actions; the in-app browser, owned by the thread, for public pages, local previews and routes that need no sign-in; and computer use on "your existing computer" for signed-in browser state or desktop GUI work "when structured tools cannot do it". Codex also has a Chrome extension that controls only Chrome; computer use controls any app, in the background, without taking over the screen ([[2026-07-24 Setting Yourself Up for Success]]).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-52-26.jpg]]

- The day before Liu's workshop, [[Charlie Guo]] and [[Gabriel Chua]] gave a three-row recap slide: a native app or a workflow that crosses apps → computer use (`@Computer` or `@AppName`); "your signed-in browser state, cookies, profile, or tabs" → the Chrome extension (`@Chrome`); a local web app, public page or isolated web session → the in-app browser (`@Browser`). Guo says the in-app browser has "really deep hooks into that browser engine, deeper than it has at the Chrome extension", so it suits testing local apps' layout and interaction design; computer use "really shines" on desktop and legacy software with no programmatic interface; the Chrome extension lets Codex "borrow your credentials", avoiding logins and the CAPTCHA loops headless Chromium meets ([[2026-10-06 Cooking with Codex]]).

![[raw/assets/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai/00-26-16.jpg]]
- One layer of the connectivity stack, not a universal answer: "if someone tells you there's one solution to all your connectivity problem, be it computer use, be it CLIs, be it MCP, they are probably pretty wrong" (David Soria Parra, April 2026) ([[2026-04-19 The Future of MCP]]).

### How it is implemented

- The original Responses API `computer` tool issued one fixed command at a time against a computer the developer implemented; recent models do it through code execution, and Codex's browser use writes Playwright code in a persistent Node REPL ([[2026-08-10 How Codex Works]]). See [[Code Mode]].
- Appshots (Codex): a capture of an app that carries the screenshot plus the app's whole accessibility tree, so the model gets IDs (a Slack channel ID, each member's user ID) instead of pixels to OCR, and a follow-up action takes one call rather than several lookups ([[2026-07-24 Setting Yourself Up for Success]]). Inference: this is the same accessibility-tree idea as Orca's snapshots, used for input rather than for the act loop.
- In [[Codex]], browser use and computer use "were built as plugins using the exact same extension points" available to third parties ([[Romain Huet]], July 2026) ([[2026-07-09 The Golden Age of AI Engineering]]).

### Risks

- Irreversibility: [[Thariq Shihipar]] ([[Anthropic]]) says code is reversible through git, but computer use is not (order the wrong drink and you must edit the cart), so mistakes compound ([[2026-01-05 Claude Agent SDK Workshop]]). See [[One-Way and Two-Way Doors]].
- Routing around blocked tools: Liu warns that a "really determined" model whose connector cannot do something (the Slack connector cannot upload files; the Gmail connector cannot send) may open the app by computer use and press the button itself; "these are like real security issues". His mitigations are `AGENTS.md` rules, auto-review and org admin settings (at OpenAI an MCP server cannot email people outside the company) ([[2026-07-24 Setting Yourself Up for Success]]). See [[Agent Permissions]].
- Inference: because computer use acts with the user's own sessions and credentials, which Liu calls "uniquely powerful", it removes the boundary a scoped connector would give; the permission layer, not the tool, has to carry that limit.

## Examples

- Verification: [[Factory Missions]]' user-testing validator "never reads the source" and drives the running app with computer use to check behaviour against the validation contract; most of a mission's wall-clock time is spent waiting on that real-world execution ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]], [[2026-09-27 What It Actually Takes to Build a Software Factory]]). [[Warp]]'s answer to the PR pile-up includes computer-use verification, with agents producing evidence from the user's point of view ([[2026-11-30 Warp Factories Talk]]). See [[Agent Verification]].
- Liu tests native apps with computer use and websites with the in-app browser ([[2026-07-24 Setting Yourself Up for Success]]).
- Knowledge work (Liu, all anecdotal): editing a short film in iMovie (exporting, placing sound effects), filling forms from an Appshot, signing with DocuSign and faxing records, flight check-in on a small fast model (GPT-5.3-Codex-Spark), finding coupons at checkout, uploading a file to Slack when the connector could not. A setting lets computer-use commands run from the phone while the laptop is closed but plugged in, and it can drive an iPhone through screen mirroring ([[2026-07-24 Setting Yourself Up for Success]]).
- Liu's slide exercises are read-only: open the source app "and compare one visible fact. Do not edit, save, or send" ([[2026-07-24 Setting Yourself Up for Success]]).
- Enterprise data without an API: Chua had computer use export a dashboard's commit counts (CSV, last seven days) and pull-request data (JSON, month to date) through its date-range picker, while he kept using the machine; on macOS it does not take the cursor. Through the Chrome extension Codex built a Google Form from questions in a Google Doc, marking each question mandatory ([[2026-10-06 Cooking with Codex]]).
- Same harness, browser tools ([[Tejas Kumar]], November 2026): replacing a coding harness's tool registry with `workspace`, `navigate`, `read_text`, `extract` and `act` against a cloud browser that holds his logins made it a browser agent; context management, caching and gates stayed. Domain problems remain: links on pages like Amazon carry "millions of tracking tokens" in query params, so budgets and checkpoints are computer-use specific ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Verification in code review ([[Greptile]], October 2026): for each PR a dependency-rich sandbox runs the branch on a dev server and a browser agent clicks through mapped flows on a mobile viewport, catching UI bugs (a button hidden on an iPhone) that reading the React diff misses. [[Daksh Gupta]]: vision is far better in the new GPT and Opus models, "For the first time, I think end to end QA is nearly solved"; the hard parts are a simple build script and documented flows ([[2026-10-26 How to Build an AI Code Review Agent]]).

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-14-52.jpg]]

- Grading computer-use agents (Browserbase and Microsoft Research, July 2026): the [[Universal Verifier]] grades a trajectory's screenshots against a rubric generated from the task, separating failures the agent controls from blockers it does not (CAPTCHAs, login walls, out-of-stock items); a desktop version that also reads terminal output, telemetry and logs is in progress ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- [[Cursor]] cloud agents (April 2026) use computer use in their VM to test their own changes and send back an edited recording; slow and token-hungry, about $1 for one demo turn by Zakariasson's guess, "very much an AGI moment for me" ([[2026-04-28 Building Your Own Software Factory Cursor]]).
- Browser debugging through Chrome DevTools MCP (2026): the agent records a performance trace, reads a semantic summary instead of the raw trace, fixes the page and validates it; slim mode reduces it to select page, navigate page and evaluate script ([[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]).

## Related Ideas

- [[Agent Verification]]: computer use is the "hands and eyes" route to runtime evidence ([[2026-11-30 Warp Factories Talk]]).
- [[Tool Engineering]]: a structured tool or plugin, where one exists, beats a GUI path ([[2026-11-30 Orca Repo]], [[2026-07-24 Setting Yourself Up for Success]]).
- [[Agent Permissions]] and [[Agent Sandboxing]]: computer use on your own machine runs outside any sandbox narrower than the computer; Liu's colleague describes sandboxes growing "to the entire computer" ([[2026-07-24 Setting Yourself Up for Success]]).

## Open Questions

- No source gives success or error rates for computer use; Liu's account is one heavy user's anecdotes, and the verification sources do not measure it separately ([[2026-07-24 Setting Yourself Up for Success]], [[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Reversibility: Shihipar treats computer use as a domain where mistakes compound ([[2026-01-05 Claude Agent SDK Workshop]]); Liu runs it with full permissions in the background and finds GPT-5.5 cautious about destructive actions ([[2026-07-24 Setting Yourself Up for Success]]). Neither tests the other's view.
- Which surface for signed-in browser state? Guo and Chua's slide (29 June 2026) sends it to the Chrome extension and keeps computer use for native apps and cross-app work ([[2026-10-06 Cooking with Codex]]); Liu's slide the next day gives "signed-in browser state or desktop GUI work" to computer use ([[2026-07-24 Setting Yourself Up for Success]]). Inference: both say the Chrome extension controls only Chrome, so the difference may be which one to reach for first, not capability.
- Gupta's "end to end QA is nearly solved" (October 2026) is a vendor claim with no numbers ([[2026-10-26 How to Build an AI Code Review Agent]]); it does not answer the missing-error-rates question above.
- A first error-rate figure: Microsoft's Fara-7B web agent succeeds on 37.9% of WebVoyager tasks by humans plus the Universal Verifier, against 74.6% by the benchmark's own GPT-4o judge ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). It is one model on one benchmark, but it shows that reported computer-use success rates depend heavily on the grader.
