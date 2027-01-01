---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-42.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]", "[[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]", "[[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]", "[[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]", "[[raw/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison]]", "[[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]", "[[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]", "[[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]"]
related: ["[[Philipp Schmid]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-12-12 How to Review AI-Generated Code]]", "[[Token Efficiency]]", "[[Bash Is All You Need]]", "[[Harness Engineering]]", "[[2026-09-14 Agents Without Code]]", "[[Antigravity]]", "[[Responses API]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[Local Inference]]", "[[Cormac Brick]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Google AI Edge Gallery]]", "[[Pi Coding Agent]]", "[[Fine-Tuning]]", "[[2026-11-07 Frontier Coding Results at 70 Percent Lower Cost]]", "[[2026-08-12 Lessons from Studying Every Memory System]]", "[[2026-09-03 Tethered Our Agents Are Us]]", "[[2026-11-17 2026 in LLMs]]", "[[Simon Willison]]", "[[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]", "[[2026-09-27 Get Out of the Model's Way]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, google-deepmind, llm-models, self-hosting, retrieval, evals, security, tools, product]
aliases: [Google Gemini, Gemini API, Gemini 4 Carbon, Gemini 4 Argon, Gemini 4 Hydrogen, Gemini 3.5 Flash, Gemini 3.8 Flash, Interactions API, Gemini Interactions API, Gemini Agents API]
---

Google DeepMind's model family and API. In this wiki it appears mostly through [[Philipp Schmid]]'s talks, where Gemini models are the subjects of his skill and harness experiments, and through vendor figures in Google talks ([[2026-12-07 I Deleted 90 Percent of My Harness]]; [[2026-07-14 Don't Ship Skills Without Evals]]).

## Details

- Release pace, May to November 2026 (Schmid's slide "Six months of shipping"): Gemini 3.5 Flash (May), 3.6 Flash (July), 3.7 Flash (August), 3.8 Flash and 3.8 Flash Cyber (September), Gemini 4 Argon (October) and Gemini 4 Carbon (10 November), with API and product launches such as Managed Agents, Antigravity Agent, Computer Use (preview in June, GA in October), Gemini API CLI (beta) and a Decisions API; "we basically ship now models every few weeks" ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-20.jpg]]

- Gemini 4 Carbon (slide): "Our strongest model for long-horizon agentic work"; #1 on CursorBench 4.0, Perplexity WANDR and Zapier AutomationBench at over 2x lower cost per task, #2 on Multimodal Knowledge Agents at over 6x lower cost per task; launched in the Gemini API, AI Studio, Antigravity and the Gemini app at $2 / $10 per 1M tokens until 30 November, then $4 / $20. Internal uses on the slide: 25% more vulnerabilities found (Project Fortify, compared to Gemini 4 Argon), Signal's protocol code proven in weeks (AlphaProof Code, in Lean), 40x more protein homologs found. All vendor figures ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- Harness behaviour measured by Schmid: on the same bash-only harness, Gemini 4 Carbon used 34% fewer tokens per task than Gemini 4 Argon, and chained 2.2–3.7 commands per bash call against 1.3–1.8 for Gemini 3.5 Flash; bash only saved Carbon 1.4–3.0x tokens over default tools but saved 3.5 Flash about nothing on code edits ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Token Efficiency]], [[Bash Is All You Need]].
- Training cutoff gap: the Interactions API shipped after Gemini 3, 3.1 and 3.5 were trained, so they fall back to old models and SDKs; a skill lifted them from 6.8–28.2% to 89.7–96.6% valid code on 117 cases ([[2026-07-14 Don't Ship Skills Without Evals]]).
- In a Google Cloud review demo (published 12 Dec 2026), six Gemini 4 Hydrogen critics review recordings and Gemini 4 Carbon merges their reports; vendor figure: Hydrogen caught 26 of 33 UI bugs against 23 for Gemini 3.8 Flash ([[2026-12-12 How to Review AI-Generated Code]]).

- Interactions API ("our new Gemini API", July 2026): one interface for Gemini models and Google's agents, with server-side state and background execution; it replaces turn-based history with a flat timeline of typed steps (`user_input`, `thought` with a signature and summary, `function_call`, `function_result`), so tool results no longer ride in the `user` role. An agents API saves an agent (base agent, system instruction, environment) under an ID callable like a model ([[2026-09-14 Agents Without Code]]). See [[Antigravity]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-01-34.jpg]]

- Design tells ([[Paul Bakaus]], June 2026): Gemini "loves" to animate images with a hover zoom, so [[Impeccable]] adds a Gemini-specific rule and its hooks flag the pattern; as a judge, Gemini rates a first viewport higher the more is crammed into it ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- At [[Revolut]], a Gemini web chatbot (January 2025) was the first AI with access to private data (about 10% better lead time, 20% better coding time, self-reported); later a Gemini Flash model (heard as "Gemini 5G Flash" [?]) handles vision work routed away from text-only GLM ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

- Gemini Nano via AICore (May 2026): Android's preinstalled "system GenAI" model (example: the summarization API), built on [[Gemma]] 4 E2B and E4B; app developers use it first when it covers the task, since the app does not grow ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Local Inference]].
- Open-weight sibling: Google DeepMind's [[Gemma]] 4 (E2B, E4B, 26B A4B MoE, 31B dense) ships under Apache 2.0, with the 31B and 26B also hosted in AI Studio and Vertex AI ([[2026-04-27 Gemma 4 Deep Dive]]).
- Gemini Flash generates synthetic training data for Google's tiny models, for example the [[FunctionGemma]] app-intents fine-tune (46% to over 90%), and Gemini CLI writes and tests on-device skills over ADB ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

- On the MadQA PDF benchmark leaderboard as shown by [[Mixedbread]] (June 2026): Gemini 3 Pro with BM25 scores 82.2, the same as a human with BM25; Gemini 3.5 Flash reaches 88.9 with Mixedbread's multimodal search tool and 93.4 with its searcher agent ([[2026-09-16 Design Agents as Knowledge Agents]]).

- Gemini CLI (May 2026): Google's AI Edge team used it, with an Android ADB skill, to write and test about 80 on-device skills for Gallery, "maybe more than half" vibe-coded at first ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- As agent-team leads (Cohere study, Nov 2026): Gemini 3.7 and 3.8 Flash delegate about as often as GPT-5.6 but gain nothing over solo ([[2026-11-07 Frontier Coding Results at 70 Percent Lower Cost]]).
- Gemini app memory (Shlok Khemani's reading, 2026): a running profile in which every item carries creation and last-update timestamps ([[2026-08-12 Lessons from Studying Every Memory System]]).
- Web Grounding for Enterprise (Gemini Enterprise, Google): search and fetch over a cached Google index inside a customer's VPC Service Controls perimeter, used by Two Sigma for agent web access; freshness about 24 hours, about 6 for frequently updated sites (Shu Fang, June 2026) ([[2026-09-03 Tethered Our Agents Are Us]]).
- Pelican benchmark ([[Simon Willison]], November 2026): Gemini 3.1 Pro (19 February 2026) drew "by far the best pelican I'd ever seen", but Jeff Dean's launch-day post of many animal-and-vehicle SVGs showed Google had trained around his flamingo-on-a-unicycle check; Sundar Pichai's Gemini 4 Carbon 3D pelican game followed in November. Willison says Gemini 4 Carbon "smells like a Fable class model" ([[2026-11-17 2026 in LLMs]]). See [[Agent Benchmarks]].
- Gemini CLI is the demo harness for Chrome DevTools MCP (2026), and the DevTools team's internal benchmark runs `gemini_cli` with `gemini-pro-latest` ([[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]).
- Gemini 3.5 Flash (April 2026) as team lead: Antigravity's parallel-agent product taught Gemini to orchestrate, and Flash is "really good at leading teams", faster and cheaper on the Pareto curve; it can pick a different model per subagent (Kevin Hou) ([[2026-09-27 Get Out of the Model's Way]]).

## Relationships

- [[Philipp Schmid]] works on Gemini and the Gemini API at Google DeepMind ([[2026-07-14 Don't Ship Skills Without Evals]]; [[2026-12-07 I Deleted 90 Percent of My Harness]]).
- Gemini CLI and Antigravity are Google's coding agents; Schmid runs his skill-eval harness on Gemini CLI and tests skills across Antigravity, Claude Code, Cursor and Codex ([[2026-07-14 Don't Ship Skills Without Evals]]).

- [[Antigravity]] is Google's agent harness, served on the Gemini API as a remote agent with a sandbox ([[2026-09-14 Agents Without Code]]).
- Inference: the Interactions API plays the role for Gemini that the [[Responses API]] plays for OpenAI (server-side state, built-in agent tools); no source compares them.
- See also: [[Google AI Edge Gallery]], [[Pi Coding Agent]], [[Fine-Tuning]].

## Open Questions

- Benchmarks and cost claims on the launch slide are the vendor's own; none is independently checked in this wiki.
