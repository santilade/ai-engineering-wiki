---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-02-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-05-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-08-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-19-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-27-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-30-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-34-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-37-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-50-32.jpg]]"]
related: ["[[Kiro]]", "[[Spec-Driven Development]]", "[[Property-Based Testing]]", "[[Formal Verification]]", "[[Delta Specs]]", "[[Architecture Decision Records]]", "[[Model Context Protocol]]", "[[Agent Instruction Files]]", "[[Test-Driven Development]]", "[[Definition of Done]]", "[[Prompt Caching]]", "[[Context Compaction]]", "[[Progressive Disclosure]]", "[[Agentic Search]]", "[[Agent Readiness]]", "[[Prompt Engineering]]", "[[Multi-Agent Systems]]", "[[LangGraph]]", "[[Tessl]]", "[[Clare Liguori]]", "[[Spec Frameworks Compared]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Matt Pocock]]", "[[Stanislav Zmiev]]", "[[OpenSpec]]", "[[Amazon Bedrock AgentCore]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, coding-agents, workshop]
aliases: [Spec-Driven Development Agentic Coding at FAANG Scale and Quality, Al Harris Kiro Talk, Sharpening Your AI Toolbox for Spec-Driven Dev]
---

A one-hour workshop by Al Harris, principal engineer at Amazon on [[Kiro]], at the AI Engineer Code Summit (given 22 Nov 2025, per the screen clock and the deck title "AI Engineer Code Summit - alharris Q42025"; posted 9 Jan 2026). Slide title: "Sharpening your AI toolbox for Spec-Driven Dev". He defines a Kiro spec as a set of artifacts, a structured workflow (requirements in EARS notation, design, tasks) and tooling on top (new at GA: [[Property-Based Testing|property-based tests]] derived from the requirements), then shows three levels of "sharpening" the process: use MCP servers in every phase, customize the artifacts, and challenge the process itself; a live demo and Q&A cover living specs, large codebases, caching and context ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). Video: https://www.youtube.com/watch?v=HY_JyxAZsiE

## Key Points

### Kiro and the goal of spec-driven development

- Kiro is "an agentic [IDE]"; public preview on 14 July 2025, generally available "this most recent Monday", 17 Nov 2025 (00:13). It started with three or four people "sitting in a closet", funded from the org behind Amazon Q Developer but deliberately a different product (00:42–01:09) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Goals: scale AI development to more complex problems, give more control over agents, and improve code quality and reliability of what comes "out the other end of the pipe" (01:09) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Why specs: vibe coding relies on the operator to supply guardrails and push the agent through a strict workflow. Spec-driven development should represent the whole SDLC and "respect what came before" (waterfall, XP) (01:32) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- "Half of software development is discovery [of] requirements", and the fastest discovery is to synthesize output and feed it back: the design shows a side effect, which goes back into the requirements. Slide "Let's Focus: Design via Exploration": Idea → Expand → Design → Impl, with loops back through Side Effects and Revise (02:14) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-02-14.jpg]]

### What a spec is

- The flow: prompt → requirements with acceptance criteria → design → correctness properties → task list, which you then run (05:31) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Slide "What is a Spec?": "Natural language representation of your system"; "Set of artifacts which allows reproducible delivery of sound and correct software"; "Compression of the SDLC, which always starts with planning, and sometimes planning + prototyping"; "Control Surface for mutating your software" (05:44, slide). In speech he gives three parts: (1) artifacts that represent the system's state at a point in time, (2) a structured workflow (requirements, design, execution), (3) tools on top for reproducible results (05:44–06:15) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Acceptance criteria use **EARS** ("Easy Approach to Requirements Syntax"), "a structured natural language representation" (03:14). In the demo the criteria read "WHEN implementing the Checkpointer, THE Checkpointer SHALL implement the put method to store checkpoints to S3" under a user story "As a developer, I want to ... so that ..."; Kiro's summary says it wrote "9 requirements using EARS patterns and INCOSE quality rules" (27:08, frames) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Why the structure: EARS lets Kiro "pass this through non [LLM] based models and give you more deterministic results"; "our goal is to actually use the [LLM] ... less and less over time" and use "classic automated reasoning techniques" (27:08–27:38). The agent "is not just an LLM with a workflow on top of it"; the back end may be neurosymbolic reasoning tools, though chat is "just an LLM" (33:32) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Requirements verification: Kiro scans requirements for ambiguity and for invalid or conflicting constraints, and helps resolve them "using sort of classic automated reasoning techniques" (06:15) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Formal Verification]].
- Other Kiro features named in passing: steering ("sort of memory and sort of cursor rules"), MCP integration, images, agent hooks (06:54). Slide "Advanced context management": connect docs, databases and APIs through native MCP; configure agents per project via steering files; drop in an image of a UI design or a whiteboard photo to guide implementation (06:54, slide) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-05-44.jpg]]

### Property-based tests from requirements

- New at GA: EARS requirements "can be translated directly into properties of the system which are effectively invariants that you want to deliver" (03:54). Property-based testing (Hypothesis in Python, fast-check in Node, Clojure's spec library) tries to produce a single case that falsifies the invariant; if none is found you have "some high degree of confidence", where "high" is "doing a little bit of heavy lifting because it depends on how well you write your tests" (04:30) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Property-Based Testing]].
- The aim is a "through-line all the way to the finished code": if the code's properties meet the initial requirements, you have reliably shipped what you expected (05:01) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- In the demo, after the design Kiro "formaliz[es] requirements for correctness properties": it extracts properties from the agreed requirements and design, then runs "property reflection to eliminate redundancy" (for example "Properties 1.2 and 1.3 can be combined into a single round-trip property for checkpoints"). This "may or may not matter for you in the prototyping phase but should matter for you significantly when you're going to production" (27:42–28:42, frames) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- The generated design's testing strategy (frame): fast-check, "a minimum of 100 iterations" per property test, custom generators for domain types, each test tagged with the correctness property it implements, "Each correctness property will be implemented by a single property-based test"; the finished spec had 11 correctness properties and a plan of 8 tasks and 34 sub-tasks (34:16, frame) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-30-26.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-34-16.jpg]]

### Sharpening level 1 ("200 grit"): MCP in every phase

- Slide: "Kiro can use your MCP servers in any phase of spec-driven dev": in requirements "to inform ACs from product", in design "to understand security best-practices", in execution "to add capabilities" (08:12, slide). People use MCP too little when building specs (08:12) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Model Context Protocol]].
- Examples: "start executing task <Asana URL>" pulls the task through the Asana MCP; "create a spec for my open Asana tasks" generates requirements for each of six assigned tasks (10:20–10:43). A steering file (`asana.md`) records how to query Asana effectively (08:12, slide) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Setup tip on the slide: reference an MCP in steering docs or when generating a spec; "If Kiro isn't doing things the way you want, ask it to fix it!"; his favourite way to add a server is to ask Kiro to add it (08:40–10:00) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- "Changing MCP and changing tools in general is a [cache-busting] operation", so do not tweak the MCP config deep in a long session (09:09) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Prompt Caching]].
- For the AgentCore demo he added the AWS documentation MCP ("vended by AWS. So I have some confidence that it might be correct") and fetch (22:58). Still, "any tool uses MCP servers. I actually don't think that's particularly interesting" (14:50) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-08-12.jpg]]

### Level 2 ("400 grit"): customize the artifacts

- The artifacts are natural language, so "you can add whatever you want to any of these artifacts"; they are structured for reproducibility, but "ultimately what they look like doesn't matter because we've got ... the agent sitting there that can help translate it" (16:30) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Add UI mocks to the design: he asks for wireframes, Kiro adds ASCII wireframes, and the layout is agreed in chat "up front instead of later during implementation time", "left shift[ing]" concerns (16:02–17:30) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Add explicit test cases to each task, because "the [LLMs] are very good at saying I'm done ... The tests don't pass but they're annoying. I tried three times ... I'm just going to move on." Each task lists the tests that must pass before it is complete, and agent hooks can enforce them (17:58–18:36) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Definition of Done]], [[Test-Driven Development]].

### Level 3 ("800 grit"): customize the process

- Slide "800 Grit: Customize your process": "Want more up-front research, ask for it!"; "Fight observation bias up-front where possible, but attack it post-hoc by asking the agent to consider alternatives." Problem: his prompt said to store the conversation in an S3 file, which biased the whole spec; fix: "Is this the idiomatic way to achieve session persistence in agentcore? ... if there's a better way, let me know (research with your MCP tools)" (19:09–20:22, slide) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Prompt Engineering]].
- "Anything you put in the prompt is effectively [grounding] the agent, for better or for worse"; "all of these agents are going to be very easy to please" (25:36–26:34). In the live run the revised requirements still stayed "crisply bound to this S3 decision that I made implicitly in the ask", and the agent did not find AgentCore Memory through the docs MCP (25:57) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- "You should not lock yourself into the rigid flow that is sort of the starting point here" (20:50) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-19-20.jpg]]

### Steering as captured lessons

- Steering docs explain how to do the job: how he likes commits, how to deploy, how to deal with AgentCore and the CDK flags. "Once I go through that pain of learning I just say [Kiro] write what you learned into a steering doc and it will usually do a very good job of summarizing"; it produced `agentcore-langgraph-workflow.md` (36:38–37:10, frame) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Agent Instruction Files]].
- His commit steering makes every Kiro commit carry a co-author line, so he can tell his commits from the agent's; steering can also hold code style or coverage minimums ("annotate it with coverage minimums that are 90%") (01:01:56–01:02:54). An audience member (Kiro team) adds that steering is where to state trade-offs such as latency and cost, because the default agent "is so polite because it's trying to be everything to everyone" (01:01:28) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-37-10.jpg]]

### Plan mode versus specs

- Asked how specs differ from planning mode: Kiro's spec-driven development "is not just LLM driven but it is actually driven by like a structured system", and a plan is "ephemeral" while he wants "the documentation and specification about what the system does" (29:12–30:09) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- The templates for requirements, design and tasks live implicitly in Kiro's system prompts; the task list is structured because UI is built on it (task management, optional tasks, a task-list LSP). Today the requirements → design → tasks order is rigid, but internal Amazonians ask to start from a technical note, especially for refactoring (for example removing a mutex or semaphore), and extract requirements afterwards; the team is making it more flexible (32:18–34:16) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Reason for specs is accuracy and reproducibility, not speed: a 10-second prompt that goes wrong costs little, but "if I spend an hour generating a design doc reviewing it with my team and then synthesizing from that I [want] to get it right" (45:10–45:48) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

### Living specs

- Long-term goal: "a [bidirectional] sync": as you keep working, Kiro does not accrete task lists but mutates the previous spec, so a later change shows as a diff of requirements ("you've relaxed this previous requirement ... added a requirement that actually has this implication on the design doc") (30:09–30:26) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Delta Specs]].
- Inside the Kiro team "design docs have in general been replaced by spec reviews": a spec is pushed to the internal wiki through an MCP tool and reviewed in a design session. "It's actually not like an ADR because it's not point in time. It is like this living documentation about the system" (30:26–31:08) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Architecture Decision Records]].
- A spec represents "a feature or a problem area in the project". The Kiro extension's `.kiro/specs/` folder shows examples (agents-md-support, chat-ui-telemetry, message-history-sanitizer, prompt-registry, subagent-invocation-tool and more); some are experiments, some are deleted when unlikely to be revisited (48:49–49:43, frame) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- The message-history sanitizer spec grew acceptance criteria over time as new validation rules were found (for example "WHEN a conversation is validated THEN the system SHALL verify that each userInputMessage has either non-empty content or toolResponses"), after early bugs where invalid message sequences reached the Anthropic API (49:43–50:32, frame) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Live: asked to add UI telemetry, the agent "may or may not discover the existing spec" ("it's an LLM"); this time it found the chat-ui-telemetry spec and amended it with new requirements, "mutating the system as opposed to just adding this sort of never-ending [spiel] of specs" (51:38–53:52) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Cross-cutting changes (for example PII redaction touching security, API and logging specs): either pick one spec or create a cross-functional spec, an operator decision like deciding module seams (53:52–55:33) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-50-32.jpg]]

### Running tasks

- Clicking start on each task opens a new session with no shared context, seeded only with the spec and "do this task ... don't do any other tasks". Harris prefers "do all the tasks" in one session when the context allows, "because I find that more understandable and I think I actually get better performance" (46:30–47:01) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Kiro desktop had no subagents yet ("something we're working on"); the Kiro CLI has custom agents that can be run as a task (47:20–47:47) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Multi-Agent Systems]].
- The demo ran all tasks in order and produced the S3 bucket in the CDK stack, an S3 checkpoint saver wired into the [[LangGraph]] graph, and tests that passed (56:18–57:08, 01:02:54) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

### Large codebases, context and caching

- Brownfield: Kiro reads the working tree at the start of a spec. With good separation of concerns and cohesive modules "it's going to have a great job"; with tech debt the agent has a harder time "in the same way that a dev would". "The more reliable things like your test suite are and the more understandable things like module separation ... the better the agent will do" (38:06–39:38) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Agent Readiness]].
- Kiro is a Code - OSS fork "just like Cursor [and] Windsurf"; the team built features in that large codebase via specs although "we're just not VS Code devs", which he credits to how well it is structured (40:36–41:51) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- The codebase index serves mostly the UI (code search, file search), not the agent: "the agent ... does better when given less context but given the tools to understand where to go find things" (anecdotal and "based on our benchmarks"); "we want the agent to self-discover the right context for the task", which he links to the conference's "incremental disclosure" theme (42:36–43:12) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Progressive Disclosure]], [[Agentic Search]].
- No incremental pruning or summary: context accretes to the limit (about 200k tokens on Auto). "Our number one concern actually is [prompt caching] hit rate": he sees "90, 95% [cached] token usage" per turn, against sending "160k tokens to Bedrock cold", which is why the team has not experimented much with incremental summary. The summarization at the cap is a one-off that "can take up to 30 or 45 seconds which is a horrendous experience" (43:28–44:48) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]). See [[Prompt Caching]], [[Context Compaction]].
- The model picker in the preview build (frame) lists Auto ("Models chosen by task for optimal usage and consistent quality", 1x credit), Claude Sonnet 4.5 (1.3x), Claude Sonnet 4 (1.3x), Claude Haiku 4.5 (0.4x) and "AGI Nova Beta 1M" (34:16, frame) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Kiro is not tied to AWS: nothing is preconfigured for AWS, and it should work as well on GCP, Azure or on-premises; the AWS docs MCP is not bundled because "AWS is not the only docs that we might care about". The Kiro CLI, "which we just rebranded this week", has a `use_aws` tool wrapping the AWS SDK, and lets you turn off native tools, which the desktop product does not (52:04–57:55) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Language support: officially JavaScript, TypeScript, Java, Python and Rust, but "there's nothing language specific or framework specific in the system"; he cites [[Tessl]]'s argument (at its conference that week) that with the right grounding docs it should not matter what you build (01:00:30–01:01:28) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).
- Evidence for specs: asked whether the team measured projects with and without specs, he points to benchmarks on the Kiro blog about the lift that property-based testing gives task accuracy, without numbers (58:22) ([[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]).

## Entities

- [[Kiro]] (the product; speaker Al Harris, principal engineer at Amazon, named in plain text since he appears in one source), [[Tessl]], [[LangGraph]], [[Clare Liguori]] (later AWS source on Kiro).
- Passing mentions: Amazon Q Developer, AWS ([[Amazon Bedrock AgentCore|AgentCore]], AgentCore Memory, CDK, S3, DynamoDB, Bedrock, re:Invent, AWS documentation MCP server), Asana, Cursor, Windsurf, Code - OSS, Hypothesis, fast-check, Clojure spec, Context7, Brave Search, Tavily, husky, commitlint, Prettier, ESLint, "Rob" (Kiro team, in the audience).

## Concepts

- [[Spec-Driven Development]], [[Property-Based Testing]], [[Formal Verification]], [[Delta Specs]], [[Architecture Decision Records]], [[Model Context Protocol]], [[Agent Instruction Files]], [[Test-Driven Development]], [[Definition of Done]], [[Prompt Engineering]], [[Prompt Caching]], [[Context Compaction]], [[Progressive Disclosure]], [[Agentic Search]], [[Agent Readiness]], [[Multi-Agent Systems]].

## Notable Quotes

- "Half of software development is discovery [of] requirements." (02:14)
- "Our goal is to actually use the [LLM] ... less and less over time. We want to use classic automated reasoning techniques." (27:38)
- "The [LLMs] are very good at saying I'm done. I'm happy. I'm sure you're happy." (17:58)
- "Anything you put in the prompt is effectively [grounding] the agent, for better or for worse." (26:34)
- "It's actually not like an ADR because it's not point in time. It is like this living documentation about the system." (31:08)
- "The agent ... does better when given less context but given the tools to understand where to go find things." (42:36)
- "Our number one concern actually is [prompt caching] hit rate." (43:54)

## Transcript Corrections

- 00:13 onward "Kira", "Curo", "Kuro", "Kirro", "Kirao", "Hero", "Cur", "Carol", "Caro", "KO", "Cer" → "Kiro" (slide, title, VOCABULARY.md)
- 00:13 "agentic ID" → "agentic IDE" (context)
- 00:42 onward "Spectrum and Dev", "Spectriven development", "specri", "Spectri driven dev", "spectrum development" → "spec-driven development" (title, VOCABULARY.md)
- 01:09 "QDV", "the QE system" → "Q Developer" (Inference: context, Amazon Q Developer is the AWS coding assistant org Kiro came from)
- 03:14 "EARS" kept; 27:08 "the years format" → "the EARS format" (context, frame)
- 03:54 "hypothesis in Python or fast check and node" → "Hypothesis in Python or fast-check in Node" (frame shows fast-check)
- 03:54 "closures spec library" → "Clojure's spec library" (Inference: context)
- 09:09 "a caching operation" → "a cache-busting operation" (Inference: context, he says it "will slow you down dramatically")
- 09:41 onward "a sauna", "asauna", "ASA", "ASAN" → "Asana" (slide shows asana.md and Asana URLs)
- 11:37 "lofty views" → "Lofty Views" (slide); 11:58 "Nobelmcp" → "nobel-mcp" (slide "Nobel Prize MCP Server")
- 13:23 "Tavlet search" → "Tavily search" (Inference: context, web-search MCP servers)
- 19:20 onward "agent core", "Asian core" → "AgentCore" (frame "AgentCore + LangGraph Workflow", slide "agentcore")
- 22:08 "IA" → "IaC" (Inference: context, infrastructure as code with CDK); "commit lint" → "commitlint" (context)
- 22:58 "Tessle level 7" → "Tessl, Context7" (Inference: context, documentation sources; VOCABULARY.md for Tessl)
- 24:21 "MCQ servers" → "MCP servers" (context)
- 25:36 onward "lang graph", "Langraph" → "LangGraph" (frame, wiki page)
- 26:34 "rounding the agent" → "grounding the agent" (Inference: context)
- 30:09 "birectional sync" → "bidirectional sync" (context)
- 34:16 "taskless LSP" → "task-list LSP" (Inference: context)
- 40:36 "code OSS" → "Code - OSS"; "cursor winds surf" → "Cursor, Windsurf" (context)
- 41:21 "reinvent" → "re:Invent" (context)
- 43:54 "cash token usage" → "cached token usage" (context); "bedrock" → "Bedrock" (context)
- 57:28 "use AWS tool" → `use_aws` tool (Inference: tool naming); "FCP server" → "MCP server" (context)
- 58:22 "cure.deblog" → "the Kiro blog" (Inference: context, kiro.dev)
- 01:01:04 "Tessle" → "Tessl" (VOCABULARY.md, wiki page)

## Open Questions

- Kiro and models: [[OpenSpec]] says Kiro is "limited to Claude models" ([[2026-11-29 OpenSpec Repo]]). The model picker in this preview build (Nov 2025) shows Claude models plus "AGI Nova Beta 1M" (an Amazon model, inferred from the name), so at least one non-Claude option existed in preview; whether it shipped is not shown.
- Living specs versus doc rot: Harris mutates existing specs so they stay the system's living documentation and replaced design docs with spec reviews, while [[Matt Pocock]] deletes PRDs after implementation because stale ones mislead the agent ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). Harris concedes the agent "may or may not discover the existing spec". Recorded on [[Spec-Driven Development]].
- Why SDD: Harris's case is reproducibility and accuracy plus non-LLM reasoning on structured requirements; [[Stanislav Zmiev]] (October 2026) dates SDD from Kiro's launch and argues later models made it unnecessary except for requirements gathering ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Harris's property-based testing and requirements verification are not covered by Zmiev's argument.
- One session or one per task: Harris prefers running all tasks in one session for "better performance", against Kiro's default of a fresh session per task and the fresh-context practice on [[Context Compaction]]; no numbers.
- "temple features" [?] (41:21): the features of Kiro that were built via specs in the Code - OSS codebase; possibly "template features".
- The "distinguished engineer for databases" whose blog post on specs an audience member recommends (59:00) is not named in the transcript [?].
- The benchmark claim on property-based testing's lift (58:22) points to the Kiro blog, which is not in the wiki.
- Timing: the talk is from November 2025, before most of the wiki's spec sources; Kiro features (no subagents, no incremental summary, rigid phase order) may have changed since.
