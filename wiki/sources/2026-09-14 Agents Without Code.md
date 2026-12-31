---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-01-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-04-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-06-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-07-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-07-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-10-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-12-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-13-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-14-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-15-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-15-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-17-04.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]"]
related: ["[[Philipp Schmid]]", "[[Gemini]]", "[[Antigravity]]", "[[Google ADK]]", "[[Simon Willison]]", "[[Cursor]]", "[[Manus]]", "[[LangChain]]", "[[Harness Engineering]]", "[[Bash Is All You Need]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Bitter Lesson]]", "[[Factory as Code]]", "[[Memory Engineering]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Context Compaction]]", "[[Tool Engineering]]", "[[Evaluation Engineering]]", "[[Responses API]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Mike Chambers]]", "[[Amazon Bedrock AgentCore]]", "[[LlamaIndex]]", "[[Worktree Isolation]]", "[[2026-04-30 Replacing 12K LoC With a 200 LoC Skill]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, agent-skills, agent-sandboxing, bitter-lesson, google-deepmind]
aliases: [Agents Without Code Skills YAML and Filesystems Replaced Python, Agents Are Just Files]
---

An 18-minute talk by [[Philipp Schmid]] (Google DeepMind) at AI Engineer World's Fair (given in early July 2026, the demo searches the weather "on 2nd of July"; posted 14 September 2026). He builds the same GitHub pull-request review agent three times, each with less code: a hand-written Python loop on the Gemini Interactions API, a [[Google ADK]] agent, and a remote [[Antigravity]] agent that runs in a hosted sandbox and is defined only by an `AGENTS.md`, a bash script and an environment config. His claim: loops, tool routing, session state, compaction and sandboxes move to the server, and what stays yours is instructions, skills and evals; "if your harness is getting more complex as models improve, you're over-engineering" ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). Video: https://www.youtube.com/watch?v=fjF8EKnxKCU

It is a vendor talk that ends with a call to try the product in AI Studio; the three demos show one throwaway question (the weather), not a measured comparison.

## Key Points

### Interactions API: steps instead of turns

- He starts from [[Simon Willison]]'s definition on a slide: "An LLM agent runs tools in a loop to achieve a goal" (00:28) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).
- The Interactions API is "our new Gemini API": one interface for calling Gemini models and Google's agents (which come with a sandbox), with server-side state and background execution for long-running workflows (00:52, slide) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Gemini]].
- "The Steps Data Model: Turns vs. Steps" (01:34, slide): the turn-based format has "no native reasoning space" and forces tool results into the `user` role; the flat steps timeline records `user_input`, `thought` (with a signature and summary), `function_call` and `function_result` as typed steps, so "you no longer need to abuse the user role for passing back data from an environment" ([01:34](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=94s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-01-34.jpg]]

### Version one: the hand-written loop

- About a year and a half earlier, writing an agent "mostly meant writing a loop in Python": JSON schemas, Python functions, parsing the output to tell a function call from text, calling the tool, handling errors (02:28) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).
- The demo (`01_python`, which he let Gemini write): an agent class with a `run` loop on the Interactions API, a separate system-instruction file, hand-written JSON tool schemas, and a GitHub client that calls the REST API (03:02–03:48). It reviews a PR on the Gemini skills repository, but asked for the weather in San Francisco it answers that it has no weather access and is "specifically set up to help you review GitHub pull requests" (04:30, terminal) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).
- "What We Must Build (Raw SDK)" (04:58, slide): the API gives token generation and native function calling; you build execution loops, tool routing and retries, a JSON schema for every tool, resolving function calls to Python executions, and the message list and session state ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-04-58.jpg]]

### Version two: a framework

- "The Rise of Agent Frameworks: orchestrating the loop automatically" (05:10, slide; tags LangChain, LangGraph, CrewAI, AutoGen, LlamaIndex): the framework maps model outputs to Python functions, generates JSON tool schemas from docstrings, and handles execution loops, retries and backoff; the example is a [[Google ADK]] `Agent(model="gemini-3.5-flash", name="pr_reviewer", ..., tools=[read_pr_diff, post_comment])` (05:10–05:58) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).
- In `02_framework` the agent file and the JSON schemas are gone; the prompt and the Python tools stay. It reviews the PR the same way and refuses the weather question again, "because we did not define any tool" (06:48) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).
- "What We Still Have to Own" (07:14, slide): the framework solves the turn-taking loop and routing, execution mapping and JSON schemas; you still own "custom Python plumbing code for every tool", code updates for every new rule or feature, and hosting the runtime and sandboxes ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-07-14.jpg]]

### Version three: a remote agent in a sandbox

- "Antigravity as a Remote Agent" (07:42, slide), launched on the Gemini API at Google I/O: "Same harness that powers the Antigravity IDE", a "rich toolset for code execution, filesystem, and web search", a "managed Linux sandbox that is secure and isolated", and "one API call with no orchestration or plumbing to build" (`client.interactions.create(agent="antigravity-preview-05-2026", input=..., environment="remote")`). Same harness "does not mean the same agent": the IDE agent is a coding agent, the API agent is general-purpose, with a different system instruction and tools such as Google Search ([07:42](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=462s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Antigravity]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-07-42.jpg]]

- "Sandbox Environments & Customization" (08:26, slide): environments take sources (a GitHub repository, a GCS bucket, inline files) and a network `allowlist`; either inline per call, or saved once with `client.agents.create(id="custom-pr-reviewer", base_agent=..., system_instruction=..., base_environment=...)` and reused by ID like a model name (08:26–09:44) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-08-26.jpg]]

- Credentials the agent never sees: a network proxy around the sandbox injects the credential when a request leaves the sandbox, so the agent "just knows hey I can call the GitHub API". You can limit the domains the agent reaches; left blank, no network. "By default the agent can access all because I mean it's a hassle if you first need to define where to go" ([08:42](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=522s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Agent Sandboxing]], [[Agent Permissions]].
- In `03_managed-agents` there is no `src` directory. `.agents/AGENTS.md` holds the system instruction ("You are an automated senior GitHub PR reviewer ... You operate in a Unix environment and have access to the GitHub CLI wrapper script at `/workspace/bin/gh` ... You can run shell commands, write scripts, or inspect the filesystem to find context"), and `.agents/bin/gh` is a bash script that installs the GitHub CLI on the first turn if missing (10:14–10:52, frames) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Agent Instruction Files]], [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-10-42.jpg]]

- `main.py` passes `AGENTS.md` and the script as inline sources and an `env_config` of type `remote` with an allowlist: `api.github.com` with a `Bearer` token transform, `github.com` with a `Basic` git-auth transform (one for HTTP calls, one for git), and `"domain": "*"` without credentials for the rest of the web (12:44, frame) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-12-44.jpg]]

- The run: the agent explores the sandbox, finds no GitHub CLI, installs it, and reviews the PR with the CLI and "its already existing knowledge about how it works" instead of predefined function calls. Asked the weather, it uses Google Search and answers about 20 °C: "the agent became more of a general purpose agent ... we basically trust the model on understanding hey I have a specific set of very atomic general purpose tools" (11:18–12:09) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).
- Each call passes the input, the environment and the previous interaction ID for multi-turn; on the back end the service starts the sandbox, loads `AGENTS.md` and the skills from the environment, and loops between the model and the sandbox (13:10) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

### What moves server side, what stays yours

- "What We Still Have to Own" (13:56, slide): the harness solves execution loops, tool routing and dispatching, server-side conversation and session state, context window management and compaction, and isolated remote Linux sandboxes; you own "instructions, rules, and behaviors in AGENTS.md", "capabilities and context in SKILL.md" and evals ([13:39](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=819s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Context Compaction]], [[Evaluation Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-13-56.jpg]]

- "Extending the Agent: replacing Python plumbing with declarative directives" (14:36, slide): adding a security scan to the old agents means a Python function (temp dir, `git clone`, `semgrep --json`, filtering findings to the diff), a schema, registration in the tool map and retry wrapping; on the file-based agent it is one `.agents/skills/security_scan/SKILL.md` (name, description "Run securecoder scanner checks on modified files", four numbered execution steps, best practices), optionally with the CLI tool in the environment. "We don't need to change our code. We just provide more files to the agent and the agent decides" (14:36–15:28) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Agent Skills]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-14-36.jpg]]

### The bitter lesson of agent engineering

- "Cursor's 12,000-Line Code Erasure" (15:28, slide; the thumbnail is a talk titled "Replacing 12K LoC with a 200 lines Agent Skill" at AI Engineer Europe): 12,000–15,000 lines of TypeScript deleted, replaced with a 200-line markdown skill file; "dynamic, model-driven environment management"; git-versioned prompt instructions. Spoken: a hard-coded orchestration for git worktrees became "just a skill and markdown files" ([15:28](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=928s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Cursor]], [[Worktree Isolation]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-15-28.jpg]]

- "The Bitter Lesson of Agent Engineering: general computation beats hand-coded knowledge" (15:46, slide): [[Manus]] "refactored harness 5x in 6 months. Biggest gains from removing things"; [[LangChain]] "re-architected Open Deep Research 3x in a year"; Vercel "removed 80% of tools. Fewer steps, faster responses" (spoken: and better accuracy). A curve shows orchestration code falling from "thousands" to "zero" as model capabilities rise, and the banner: "If your harness is getting more complex as models improve, you're over-engineering" ([15:46](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=946s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Bitter Lesson]], [[Harness Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-15-46.jpg]]

### Agents are just files

- "Agents Are Just Files: simplifying deployment and lifecycle management using standard filesystems" (16:30–17:04, slide): markdown files extend capabilities; agents learn from execution and write patterns to memory files; long-running tasks save summarized state into files. The example tree: `my-agent/agent.yaml` (environment configs), `AGENTS.md` (persona and rules), `memory/learnings.md` (self-improving patterns, learnt from execution), `skills/pr-review/SKILL.md` and `skills/security-scan/SKILL.md`. Spoken: tell the agent to remember a rule or preference and it writes a file it reuses in a later session; mid-session, write a handoff to a file so the agent can pick up another feature later ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]). See [[Memory Engineering]], [[Factory as Code]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-17-04.jpg]]

### Takeaways

- Do not fight the model: "stop micromanaging the execution paths", give general tools and "let the model explore, reason and discover the right solution"; own your domain instructions, workflows and above all evals, define clean tools and verify outcomes; "build to delete", because "the better the model get[s], the more code we can remove" ([17:04](https://www.youtube.com/watch?v=fjF8EKnxKCU&t=1024s)) ([[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]).

## Entities

- [[Philipp Schmid]] (speaker), [[Gemini]] (Interactions API, agents API), [[Antigravity]] (remote agent and IDE), [[Google ADK]] (version two), [[Simon Willison]] (agent definition), [[Cursor]], [[Manus]], [[LangChain]] (bitter-lesson examples).
- Passing mentions: Google DeepMind, Google I/O, AI Studio, GitHub CLI, GCS, LangGraph, CrewAI, AutoGen, LlamaIndex, Vercel, semgrep, David Gomes (name on the Cursor talk thumbnail).

## Concepts

- [[Harness Engineering]], [[Bash Is All You Need]], [[Agent Skills]], [[Agent Instruction Files]], [[Bitter Lesson]], [[Factory as Code]], [[Memory Engineering]], [[Agent Sandboxing]], [[Agent Permissions]], [[Context Compaction]], [[Tool Engineering]], [[Evaluation Engineering]], [[Worktree Isolation]].

## Notable Quotes

- "Each new version, less code, more files basically." (00:28)
- "You no longer need to like abuse the user role for passing back data from an environment." (02:01)
- "The agent never really sees your credential." (08:42)
- "We basically trust the model on understanding hey I have a specific set of very atomic general purpose tools to solve my task." (12:09)
- "We don't need to change our code. We just provide more files to the agent and the agent decides." (15:07)
- "If your harness is getting more complex as the model improves, you are most likely overengineering your harness." (16:11)
- "Agents are just files." (16:30)

## Transcript Corrections

- 00:28 "from Simon" → [[Simon Willison]] (slide)
- 03:26 "QR GitHub PR reviewer" → "a GitHub PR reviewer". Inference: context; the version-three `AGENTS.md` reads "automated senior GitHub PR reviewer"
- 05:10 "the ADK framework" → [[Google ADK]] (wiki page)
- 05:40 "the CR2" → the `02_framework` folder (frame shows the folder tree)
- 07:14 "Python plumping" → "Python plumbing" (slide "Custom Python plumbing code")
- 07:14, 07:42 "anti-gravity" → [[Antigravity]] (slide, VOCABULARY.md)
- 09:44 "now 03" → the `03_managed-agents` folder (frame)
- 10:11 "agents M uh folder", "agents MD file" → `.agents` folder, `AGENTS.md` (frame, VOCABULARY.md)
- 12:44 "HTT commands" → "HTTP" (context: `api.github.com` takes the Bearer token, `github.com` the git auth)
- 13:39 "two routing" → "tool routing" (slide)
- 13:56 "agent MD", "skills MD", "the evils" → `AGENTS.md`, `SKILL.md`, "the evals" (slide)
- 15:07 "at a engineer in Europe" → "at AI Engineer Europe" (slide thumbnail)
- 15:46 "bitter lessons of ancient engineering" → "Bitter Lesson of Agent Engineering" (slide)
- 15:46 "manos" → [[Manus]]; "langen" → [[LangChain]]; "worsel" → Vercel (slide)
- 17:38 "EI studio" → "AI Studio" (slide "Go to Google AI Studio (ai.studio)")

## Open Questions

- Default egress: Schmid's sandbox lets the agent reach any domain by default, because restricting it first is "a hassle" (09:13), and his demo adds `"domain": "*"` next to the GitHub entries (12:44). The wiki's sandboxing sources treat egress control as the main cut against the [[Lethal Trifecta]] and list deny-by-default proxies, for example [[Claude Code]]'s sandbox that asks for new domains ([[Agent Sandboxing]]). Credentials stay out of the sandbox in both, but an open network plus a PR's untrusted text is two legs of the trifecta. Both kept; see [[Agent Sandboxing#Open Questions]].
- "If your harness is getting more complex as models improve, you're over-engineering" against [[Anthropic]] Applied AI's "the harness doesn't just disappear as the models get better" (co-evolution: fill a gap, train, maybe remove) ([[2026-05-18 Build Agents That Run for Hours]]) and [[Jediah Katz]]'s view that harnesses open new frontiers and own trust and efficiency ([[2026-10-19 Is the Agent Harness Dead]]). Inference: Schmid's harness did not vanish either, it moved to the vendor's server (loops, state, compaction, sandbox, credential proxy); his claim is about the code the builder owns. See [[Harness Engineering#Open Questions]].
- Skills over code, or code over skills? Cursor's 12,000 lines of TypeScript became a 200-line skill (15:28), while [[Nick Nisi]] moved [[Case Harness|Case]] from a skill to a TypeScript state machine because the skill version skipped steps ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). The Cursor talk itself is not ingested, so how the skill keeps worktree handling reliable is unknown. See [[Bitter Lesson#Open Questions]].
- Memory as files: the slide puts memory in `memory/learnings.md` (17:04); [[Ignacio Martinez]] ([[Oracle]]) argues files lack transactions and want a database for what persists ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Memory Engineering#Open Questions]].
- The security-scan `SKILL.md` on his slide uses four numbered "Execution Steps" (14:36), while in his skill-evals talk at the same conference he advises goals and constraints over numbered steps ([[2026-07-14 Don't Ship Skills Without Evals]]). Inference: the steps are phase-level (filter, intersect with the diff, comment, publish), not micro-steps, which fits the reading on [[Agent Skills#Open Questions]].
- Manus count: this slide repeats "5x in 6 months" (spoken: "last year"); the Manus post says the framework was "rebuilt four times" ([[Manus#Open Questions]]).
- `agent.yaml` appears only on the closing slide as "environment configs"; the demo configures the environment in Python (`main.py`), so the YAML of the title is not shown in use.
- "for SS code" [?] (09:44): unclear phrase introducing the third demo; not used.
- The weather answer cites a YouTube video titled "California Weather Update July 2026" as its source (12:44, frame); the talk does not judge the answer's quality.
- AWS counterpart, posted the same day: [[Mike Chambers]]'s [[Amazon Bedrock AgentCore]] demo also ends with an agent that has no agent code, a `harness.json` (model, tools, skills, managed memory) plus a system prompt, on a hosted multi-tenant runtime ([[2026-09-14 Building the Production Cage for Domain Agents]]). Inference: two vendors converge on a hosted harness configured by files; neither talk measures it.
- The Cursor talk Schmid relays is now ingested: [[2026-04-30 Replacing 12K LoC With a 200 LoC Skill]]. It confirms the deletion (−15,328 lines) but adds that confinement became prompt-based and Cursor 3.0 brings back a native worktree implementation.
