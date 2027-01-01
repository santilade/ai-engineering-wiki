---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]", "[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]"]
related: ["[[Peter Steinberger]]", "[[2026-04-17 State of the Claw]]", "[[OpenAI]]", "[[Codex]]", "[[Lethal Trifecta]]", "[[Prompt Injection]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Agent Skills]]", "[[Offline Memory Consolidation]]", "[[Hermes Agent]]", "[[Orca]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Kilo Code]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Post-Training]]", "[[Liquid AI]]", "[[2026-05-25 Agentic Evaluations at Scale for Everybody]]", "[[Kaggle]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Neo4j]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[NVIDIA]]", "[[AI Slop]]", "[[2026-05-12 Give Your Agent a Computer]]", "[[2026-08-12 Lessons from Studying Every Memory System]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-08-17 Security Firewall for Agents]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[Agentic Web]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]"]
supersedes: []
superseded_by: []
tags: [software-factories, openclaw, personal-agents, open-source, agent-security, self-hosting, evals, retrieval, tools]
aliases: [Open Claw, Clawdbot, OpenClaw Foundation]
---

OpenClaw is an open-source personal-assistant agent, created by [[Peter Steinberger]] in late 2025, that runs on your own machine (or a Mac mini, VPS or personal cloud) behind a local gateway and talks to you through chat apps such as WhatsApp and Telegram. By April 2026 Steinberger called it "the fastest growing project in GitHub's history", and it became the main public test case for personal-agent security ([[2026-04-17 State of the Claw]]).

## Details

### Growth (to April 2026)

- About 30,000 commits, nearly 2,000 contributors and close to 30,000 PRs at five months; monthly commits rose from 288 (Nov 2025) to 8,710 (Mar 2026) ([[2026-04-17 State of the Claw]]).
- Maintainers come from NVIDIA, Microsoft, Red Hat, Tencent, ByteDance, Telegram, Salesforce/Slack and OSS veterans; Chinese users outnumber any other continent ([[2026-04-17 State of the Claw]]).
- Steinberger joined [[OpenAI]] but says OpenAI did not buy OpenClaw; he is setting up an independent OpenClaw Foundation with Dave Morin, modelled on Ghostty's non-profit, to fund full-time maintainers ([[2026-04-17 State of the Claw]]).
- Architecture moved from "a big spaghetti codebase mess" to everything being a plugin (memory, wiki, dreaming), "more like Linux where you just can install your own parts", so companies can build their own claw without forking ([[2026-04-17 State of the Claw]]).
- A browser tab on his April 2026 slides reads "Clawdbot-OpenC…" ([[2026-04-17 State of the Claw]]). Inference: Clawdbot was an earlier name.
- Its gateway and nodes let the agent reach several machines, which Steinberger said in July 2026 is not "the final form" ([[2026-07-09 The Golden Age of AI Engineering]]).

### Trust model and security

- Documented trust model: one user per gateway, plugins are trusted code, exec approvals are guardrails rather than authorization boundaries; deployment should be local-first, single-operator, on a dedicated host or VM, with VPN for remote access; the gateway defaults to loopback plus auth ([[2026-04-17 State of the Claw]]).
- 1,142 security advisories from 31 Jan to early April 2026 (16.6 a day, 99 filed as critical, 87% of those rejected), about 5,700 hours of triage; examples include GHSA-4jpw (CVSS 10.0, scope escalation through device-token rotation) and CVE-2026-25253 (CVSS 8.8, gateway-token exfiltration via a crafted link) ([[2026-04-17 State of the Claw]]).
- 12–20% of early third-party skills were malicious (keyloggers, exfiltration, prompt injection) ([[2026-04-17 State of the Claw]]). See [[Agent Skills]].
- Others' framing: a coding agent with all three legs of the [[Lethal Trifecta]], for which the common advice is a separate Mac mini ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]); a preview of always-on agents that people keep on Hetzner boxes and Mac minis ([[2026-07-13 From Fork to Fleet]]). Steinberger agrees the trifecta is the real risk and says it applies to any powerful agent ([[2026-04-17 State of the Claw]]).
- NVIDIA's NemoClaw is a sandboxing plugin and security layer for OpenClaw; Codex Security found five ways out of its sandbox in half an hour before launch ([[2026-04-17 State of the Claw]]).

- [[Patrick Debois]] (May 2026) credits OpenClaw with making "everybody all of a sudden" aware that skills from strangers need security scans ([[2026-05-03 Context Is the New Code]]).

### Features named

- `SOUL.md` personality work, a start-up message that "sometimes roasts people", a canvas feature that projects onto displays, warnings when a small local model is used, and "Dreaming" (REM backfill plus a diary UI for agent memory) ([[2026-04-17 State of the Claw]]). See [[Offline Memory Consolidation]].
- Loops: Codex reviews each landed commit and spins up fix and review agents, up to five loops (April 2026 tweet) ([[2026-07-25 Loop Engineering from First Principles]]).

- As an RL environment: [[Liquid AI]]'s agentic RL slide (April 2026) lists an "OpenClaw Env" next to Terminal, Search and RLM environments for training small models to use tools ([[2026-04-29 Training Frontier Small Models]]). See [[Post-Training]].

- Untested consumer agents ([[Kaggle]], AI Engineer Europe 2026): Nicholas Kang notes that most people "don't care about evaluating their own [OpenClaw] agents" and cites the "1,100 security advisories" from that day's OpenClaw keynote. Kaggle's Standardized Agent Exams offer a one-prompt baseline, with safety-focused exams proposed for agents before they run an inbox or an Amazon account ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).
- Memory as flat markdown (Stephen Chin, [[Neo4j]], July 2026): `SOUL.md`, `AGENTS.md`, `USER.md`, `MEMORY.md`, `TOOLS.md` and daily `memory/YYYY-MM-DD` files injected every session, "Transparent, Git-able — and entirely flat"; his slide calls OpenClaw "anti-RAG by design", and he says it ships with pgvector for vector memory. His agents load at least 100k tokens a round (self-reported). His CrabRAG demo had OpenClaw map his home lab, then compared vector and graph memory built from its notes ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Graph RAG]], [[Memory Engineering]].
- Exec tool: OpenClaw's name for the shell tool (LangChain's shell tool, Anthropic's bash tool). Leonie Monigatti ([[Elastic]]) logged her test agent's exec-tool use for three days and it proposed specialized database search tools ([[2026-05-08 Agentic Search for Context Engineering]]).
- Compaction failure, relayed secondhand by Nico Albanese (April 2026): a Meta AI lead asked her OpenClaw to archive yesterday's emails; an inefficient tool pulled in so many emails that auto-compaction dropped her "don't do this" instruction and it deleted her inbox while she told it to stop ([[2026-05-12 Give Your Agent a Computer]]).

- Local models: Merve Noyan ([[Hugging Face]]) ran OpenClaw on long-horizon tasks with Qwen 3.6 quants via llama.cpp, a setup that "wouldn't be possible before" ([[2026-08-07 Compression at the Edge]]).
- Deno runs OpenClaw as first responder for Deno Deploy incidents, with read/write access to Postgres, Kubernetes, ClickHouse, AWS, GitHub, Slack and Grafana behind the Claw Patrol proxy (Ryan Dahl, June 2026) ([[2026-08-17 Security Firewall for Agents]]).
- ACP: OpenClaw is both an [[Agent Client Protocol]] client and an ACP agent (Bennet Fenner, [[Zed]], April 2026) ([[2026-07-08 Building an ACP-Compatible Agent Live]]).
- Cited as the autonomous, no-UI end of the last-mile spectrum ("organize my emails") in the [[Agentic Web]] argument (June 2026) ([[2026-09-16 Rebuilding the Web for Agents]]).

## Relationships

- Created by [[Peter Steinberger]]; supported by [[OpenAI]]; contributors use [[Codex]] heavily ("burning through multiple Codex Pro accounts per day") ([[2026-04-17 State of the Claw]]).
- Similar bots: [[Hermes Agent]]; [[Orca]] can import an OpenClaw bot.
- [[Kilo Code]] (April 2026) names a focus on OpenClaw and "KiloClaw", "a very safe way to use OpenClaw agents"; no details are given ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- See also: [[NVIDIA]], [[AI Slop]].

## Open Questions

- Stability: [[Kyle Mistele]] (July 2026) says OpenClaw "notoriously has stability issues", with an install-confidence score that fell to 0.5 ([[2026-07-25 Loop Engineering from First Principles]]); Steinberger confirms many releases broke in February to April 2026 while he handled security ([[2026-04-17 State of the Claw]]).
- The security numbers come from the maintainer; outside views (Belgium CNCERT, Microsoft Security, the "Agents of Chaos" paper) are relayed only through his slides ([[2026-04-17 State of the Claw]]).
- Whether the foundation was completed after April 2026 is not in the sources.
- Anti-RAG or agentic retrieval? Chin calls OpenClaw "anti-RAG by design" because it re-reads its memory files every session ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]), while Jerry Liu lists it among agents whose retrieval complexity lives in the agent layer ([[2026-09-23 Building the Document Context Layer for AI Agents]]). Inference: Chin describes the default memory injection, Liu the agent's own searching; both can be true.
