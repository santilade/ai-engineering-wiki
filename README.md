# AI Engineering Wiki

A personal knowledge base on AI engineering, built with Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern.

I collect sources (blog posts, talks, docs, repositories, my own notes). An LLM agent (Claude Code) reads them and compiles them into a linked markdown wiki that I browse in [Obsidian](https://obsidian.md). The knowledge is compiled once and kept current. It is not re-derived from raw chunks for each question, as RAG does.

> Obsidian is the IDE, the LLM is the programmer, the wiki is the codebase.

## What is in it

The wiki follows several lines of investigation. Each has a folder in `raw/<line>/`, a tag of the same name on every page that belongs to it, and one or two hub pages to start from. Many pages belong to more than one line.

| Line | Question | Start at |
| --- | --- | --- |
| `software-factories` | How to make LLM coding agents reliable and scale them from one assistant to a factory of agents. | Software Factory, Harness Engineering |
| `self-hosting` | When and how to run models on your own or dedicated GPUs: hardware, serving, latency and throughput, small and open-weight models, fine-tuning. | Self-Hosted Inference |
| `evals` | How to measure whether an LLM system or agent got better: eval datasets, LLM judges, error analysis, benchmarks, online evals. | Evaluation Engineering |
| `retrieval` | How agents and LLM apps find the right content: parsing, chunking, indexing, hybrid and agentic search, graph RAG, memory. | Retrieval Engineering |
| `security` | How to let agents act on real systems safely: prompt injection, identity, permissions and budgets, sandboxing, egress control, supply-chain and incident lessons. | Agent Security |
| `tools` | How agents connect to tools, data, other agents and users: MCP and its extensions (apps, tasks, skills over MCP), gateways, tool design and context cost, agent client protocols, generative UI. | Agent Tool Protocols, Model Context Protocol |
| `product` | How to build AI products and companies: how much freedom to give the model, what users actually adopt, team and org design for fast bets, vertical AI and domain expertise, startups versus the labs. | AI Product Engineering |
| `enterprise` | How organizations take up agents: why existing companies struggle to change, org design and roles around agents (small teams, no PMs, no review gates), what leaders measure, and the governance large buyers need (gateways, identity, sovereignty). | Enterprise AI Adoption |

Topics across the lines:

- **AI engineering disciplines**: prompt, context, tools, memory, loop, harness, validation, graph, orchestration, ontology and evaluation engineering.
- **Agent harnesses and loops**: Claude Code, Codex, Cursor, Ralph loops, long-running agents, compaction, sandboxing, permissions.
- **Skills and specs**: agent skill packs (Matt Pocock Skills, pstack, Addy Osmani Agent Skills, Superpowers) and spec-driven development (OpenSpec, Spec Kit, Kiro).
- **Software factories**: Warp Factories, Insight Helios, StrongDM, Stripe Minions, and the counter-argument that the bitter lesson makes them obsolete.
- **Self-hosting**: self-hosted and local inference, open-weight and small language models, quantization, speculative decoding, GPU kernels, post-training and fine-tuning.
- **Evals**: LLM-as-judge and judge calibration, eval datasets, error analysis, agent benchmarks, agent observability, skill evals, code review agents.
- **Retrieval**: RAG, agentic search, hybrid search and BM25, chunking, document parsing, metadata filtering, text-to-query, graph RAG, memory engineering.
- **Security**: agent security, prompt injection and the lethal trifecta, agent identity, permissions and budgets, sandboxing, deterministic guardrails.
- **Tools**: Model Context Protocol, MCP Apps, tool search and code mode, MCP gateways, agent skills, agent client protocols.
- **Product**: AI product engineering, unconstrained products and unshipping, persevere-or-pivot bets, vertical AI and domain expertise, feature adoption.
- **Enterprise**: enterprise AI adoption, AI-native org design, frontier development, enterprise-ready versus frontier products, platform governance and sovereignty.

Most sources are AI Engineer conference talks, captured as transcripts with key frames. Size at the time of writing: 329 source pages, 238 entity pages, 186 concept pages and 3 synthesis pages (756 in all).

## Layout

```
raw/                 Source material. Immutable. The agent reads it, never edits it.
raw/<line>/          One folder per line of investigation (for example raw/software-factories/).
raw/assets/          Images and attachments.
wiki/sources/        One page per ingested source.
wiki/entities/       People, companies, products, tools.
wiki/concepts/       Ideas, methods, topics.
wiki/syntheses/      Analyses that combine several sources.
wiki/index.md        Catalog of every page, with a one-line summary each.
wiki/log.md          Append-only history of every ingest, query and lint.
outputs/             Reports and answers that are not wiki pages.
CLAUDE.md            The schema: page format, linking rules, workflows.
marks/               Highlights from the video watch UI (one JSON file per video).
VOCABULARY.md        Terms speech-to-text gets wrong; grows with every transcript ingest.
tools/               Helper tools for adding sources (tools/video2raw: video -> transcript + key frames).
.claude/commands/    Slash commands: /ingest, /query, /lint.
.claude/skills/      Skills: video (/video, or paste a video link).
```

## How it works

Three layers:

1. **Raw sources** in `raw/`. I add them; nobody edits them after that.
2. **The wiki** in `wiki/`. The agent writes and maintains every page.
3. **The schema** in `CLAUDE.md`. It tells the agent how to structure pages, cite sources, link pages and handle outdated or conflicting claims. The agent and I change it as the wiki grows.

Three operations, run as Claude Code slash commands:

- `/ingest`: read a new source, write its source page, create or update every entity and concept page it touches, update the index and the log. One source often touches 10 or more pages.
- `/query`: answer a question from the wiki with wikilink citations. Answers worth keeping become synthesis pages, so exploration compounds.
- `/video <url>`: capture a video (YouTube or any site yt-dlp supports) as a raw source, with a timestamped transcript and key frames, then ingest it. To mark things while you watch, ask Claude to open the watch UI first (`video2raw watch <url>`): `H` highlights transcript text, `S` picks an exact frame, `N` adds a note. Highlights can also be typed: `/video <url> slide at 12:34, quote at 20:10`. See `tools/video2raw/README.md`.
- `/lint`: health check for broken links, orphan pages, missing index entries, unsourced claims, stale claims and contradictions.

## Conventions

- Every page has YAML frontmatter: `type`, `created`, `updated`, `confidence`, `status`, `sources`, `related`, `supersedes`, `superseded_by`, `tags`.
- Every factual claim cites its source with a `[[wikilink]]`. Inferences that no source states are marked "Inference:".
- Old claims are never deleted. When a newer source contradicts a claim, the old claim gets a "Superseded" callout and a link to the new one.
- My own projects (Kitchen Project, Factory Project, ai-code-review) are proofs of concept. The wiki records their decisions as dated POC choices, not as recommendations.

## Use it

1. Clone the repository and open the folder as a vault in Obsidian.
2. Start at `wiki/index.md`, or open the graph view to see the hubs.
3. To extend it, add a source to `raw/<line>/`, open Claude Code in the folder and run `/ingest`.
