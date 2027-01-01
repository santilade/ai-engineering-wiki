---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-04.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]", "[[raw/software-factories/ai-engineer/2026-11-09-i-let-agents-refactor-my-codebase-for-3-weeks-then-i-read-th]]", "[[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]", "[[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]", "[[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]", "[[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]"]
related: ["[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Harness Engineering]]", "[[Bash Is All You Need]]", "[[Code Mode]]", "[[Bitter Lesson]]", "[[Codex]]", "[[Claude Code]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[Nick Nisi]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Philipp Schmid]]", "[[Gemini]]", "[[Token Efficiency]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-10-18 Stop Telling Agents How]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]", "[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]", "[[2026-04-18 The Friction Is Your Judgment]]", "[[2026-06-26 Turn 10994 Notes Into Memory]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-05-07 Everything You Need to Know About Agent Observability]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness, self-hosting]
aliases: [Pi, Pi coding agent, Pi harness]
---

Pi is a coding agent (harness) built by Earendil, whose CTO is [[Armin Ronacher]]. It started from the position that "bash is everything that you have to run", and its core tools have not changed in a year ([[2026-11-22 Build the Workshop Before the Software Factory]]).

## Details

- Core harness unchanged from December 2025 to November 2026: "It still has the same tools today as it did in December last year." The tools named on Ronacher's chart are a read tool, an edit tool, a write tool and bash, with Codemode added during the Opus 5.5 period ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Ronacher's sessions show the same harness used very differently by model: GPT models lean on the read and edit tools, Opus 5.5 mostly on bash (`sed`, `cat`, `grep`, `rg`) ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]

- Plugins extend it; a Pi autoresearch plugin that drove an agent toward a goal such as performance became unnecessary with frontier models ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Code mode (tool calls routed through JavaScript next to bash) is available in Pi ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Code Mode]].
- Pi was one of three harnesses (with Codex and Claude Code) in the UC Berkeley study shown by [[Jediah Katz]], where harness choice barely moved SWE-Bench-Lite scores ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Orca]] lists Pi among its preconfigured CLI agents ([[2026-11-30 Orca Repo]]).
- [[Nick Nisi]] built [[Case Harness|Case]] on Pi, with a TypeScript state machine driving five agents, so step order is controlled outside "the Pi or Claude deciding" ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- Named with Claude Code and Codex as a local harness whose conversation files [[Warp Skill Doctor]] can grade ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- [[Philipp Schmid]] (Google DeepMind, November 2026) demos with "the Pi harness, which makes it super simple to basically define what tools you want to use": one rename prompt in four lanes (`pi --model google/gemini-4-carbon --thinking medium --tools bash ...`). Gemini 3.5 Flash took 22 model calls with Pi's default tools or bash only; Gemini 4 Carbon took 10 calls and 65.3k tokens with default tools, 7 calls and 28.9k tokens with bash only ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- At [[Tejas Kumar]]'s Code Summit workshop (November 2026) an audience member names Pi as an "open source harness" next to Codex and Claude Code; Kumar asks whether his hand-built harness would be good enough "instead of Pi", and notes "you can actually go make your own Pi now" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- [[Daksh Gupta]] ([[Greptile]], October 2026) recommends OpenCode or Pi as the harness for a home-built review agent, because both are open source and model independent, which model inversion needs ([[2026-10-26 How to Build an AI Code Review Agent]]).
- [[OpenProse]] (October 2026) says plain Pi had no sub-agents when they last checked, so it needs them added for complex multi-agent contracts ([[2026-10-18 Stop Telling Agents How]]). Inference: this fits [[Nick Nisi]]'s Case, which drives its agents from a TypeScript state machine outside Pi.

- NVIDIA tunes Nemotron to work well "in Pi compared to Hermes" and other harnesses (Chris Alexiuk, July 2026) ([[2026-08-07 Local Models Trust Control Optimization]]).

- Inference: the "PI" harness in [[Stephanie Jarmak]]'s chart (October 2026, third-party data). On 63 no-GPU coding tasks it gave GPT-6 Astra 60.3% and Claude Opus 5 30.2%, reversing the order seen in [[OpenHands]]. The talk does not expand the name ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).
- In Keiji Kanazawa's four-runtime bake-off (July 2026), Pi built the nicest experience fastest but asked engineer-level questions (SQLite schema, TypeScript API shape), "a love language for Mario Zechner"; he chose the Claude Agent SDK as a product manager ([[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]).
- Jonas Templestein (Iterate, April 2026) holds Pi up as proof of how valuable an agent extensible by humans and by itself is, but notes everything still runs "in a single thread in one process" on one computer; his event-sourced design lets a Pi processor's reducer be imported and built on ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).
- Earendil's review extension for Pi (April 2026) runs a review session (ended with `/end-review`) that separates agent-fixable findings from "Human Reviewer Callouts (Non-Blocking)" such as new dependencies and lockfile changes ([[2026-04-18 The Friction Is Your Judgment]]).

- In imec's harness comparison (October 2026), Pi reached 44% (Qwen3.8-27B) and 50% (GLM-5.3-Flash) of 64 SWE-Bench Pro tasks, close to Codex and Claude Code, with token use like Claude Code's ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]).

- Escape from harness lock-in (Eugene Cheah, Featherless AI, October 2026): teams locked into [[Claude Code]] often switch to Pi, which people report gets lower cost with the same model because it is simple, and which teams adapt by prompting the agent to change it; a first step keeps Claude Code as planner and has it run Pi with a fast open model for implementation through a bash command rather than MCP ([[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]).

## Relationships

- Built by Earendil; [[Armin Ronacher]] is CTO ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Compared with [[Codex]] and [[Claude Code]] in the Berkeley harness study ([[2026-10-19 Is the Agent Harness Dead]]).
- Named by [[Zach Lloyd]] ([[Warp]]) among the harnesses a factory should let you swap: Claude Code, Codex, Pi and Warp ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
