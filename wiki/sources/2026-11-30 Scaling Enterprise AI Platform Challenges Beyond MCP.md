---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]"]
related: ["[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Engineering]]", "[[Semantic Layer]]", "[[Agent Permissions]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[Model Routing]]", "[[Human-in-the-Loop]]", "[[Agent Observability]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [tools, evals, mcp, enterprise]
aliases: [Platform Challenges Beyond MCP, Utkarsh Shrivastava Talk, Tools Will Disagree Build the Court]
---

A 27-minute AI Engineer Code Summit talk (10 November 2026, posted 30 November) by Utkarsh Shrivastava of Netflix on rolling out an internal agentic suite to more than 10,000 employees. MCP made it cheap to connect every system, but it "did solve the connection, but did not solve the disagreement": two connectors answered "how many people watched the Rousey vs. Carano fight?" with 12.4M (analytics card average) and nearly 17M (live peak), and the agent silently picked one. His remedy is role-based access as a stopgap, a regression eval suite run in CI on every connector change and every model, and "three judges" (owners, evidence, intuition) that settle collisions, with stakes graded by read, reversible write and irreversible write ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

Video: https://www.youtube.com/watch?v=CPFzXqnxIfk

## Key Points

### The tool matters less than what sits under it

- Choice was messy: frontier labs' enterprise offerings arriving weekly, open-weight models adding enterprise support, and domain teams' own code-review bots and incident agents (00:57–02:05) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Iceberg: the AI tool you adopt is the tip and will have new features before the contract is signed; below the surface are the agent harness (swappable), enterprise skills and MCPs (where to spend time) and human in the loop (02:32–03:27) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Before AI, each domain had database, backend, UI and workflows. Now an MCP sits over each database and one internal agentic suite connects data across teams; the same reach "creates ambiguity. Every tool you add is another way for the agent to choose wrong" (slide, 03:27–05:08) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

![[raw/assets/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh/00-03-02.jpg]]

### When two connectors disagree

- Launched alongside the suite was Netflix's live Rousey vs. Carano fight (19 May 2026). Asked how many watched, the suite answered 12.4M via the analytics connector; weeks later, after a live (transactional) connector was added, it answered nearly 17M. "Both" were right: analytics meant the average across the card, live meant the peak at the fight, a classic OLAP versus OLTP split. "The agent picked one: a silent choice"; routing depended on wording, tool descriptions, context and which tools were in the catalog (05:08–06:58) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]). The slide marks tool answers as illustrative.
- Three tool collisions (slide): same word, different meaning ("watched" = card average or peak, which only the business can define, not the LLM); overlapping scope (two tools both claim the question); nobody owns it (when the answer is wrong nobody fixes it, and trust erodes). Early users got wrong answers and trust eroded fast, learned "via a lot of escalations" (06:58–08:08) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- First boundaries to break: one entity living in several domains, each right; a question about one live record ("status of order 123?") that looks like a report question ("orders last month?"); third-party reporting tools that now ship their own MCPs over the same data. Slide: "when two domains disagree, a time-boxed group with one captain decides" (08:08–09:23) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

![[raw/assets/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh/00-08-08.jpg]]

### RBAC first, as a stopgap

- Do not connect everything to everyone at once: role-based access control keeps some collisions away (marketing sees only marketing data) while still giving the workforce an agentic tool. It does not solve the underlying problem; it is a starting point to relax later (09:23–10:10; Q&A 25:40) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Where to enforce it: at the platform, where the query first enters, so routing and other mechanisms stay intact when the rules are relaxed (Q&A 26:13) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

### Evals and CI

- Without an eval suite, manual testing and dogfooding get surprisingly far; at scale users say the agent feels worse after a change, and debugging becomes reactive: wait for an escalation, reproduce, trace logs for the routing decision. Left three months, the cost of debugging grows "exponentially" (10:14–11:40) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- CI runs the cases on every change (slide): triggers are a new connector, a changed tool description, a prompt change or a model upgrade; run each task several times because agent behavior varies between runs; start with 20 to 50 cases drawn from real failures. Domain teams own running the regression suite before adding a skill, plugin or connector; the suite must cover every model offered, since a test passing on one model may fail on another (11:40–13:01) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

![[raw/assets/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh/00-13-02.jpg]]

### Three judges

- Owners: when an eval check fails, the owning team is notified, and often learns for the first time that another team claims the same data. "All of these problems already existed. They were just never caught" (13:02–13:36) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Evidence decides facts, not recency bias: suites sometimes favor the newest or best-advertised connector, sometimes the tenured one. Good behavior is ask which one, or give both and say so; bad behavior is "one confident answer, with no label". "When context can't decide, say both": card average 12.4M (analytics), peak nearly 17M (live); "a fallback, not a rule" (13:36–14:40) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Intuition: who is asking holds the key (an on-call engineer wants peak traffic; a business planner wants viewers). An interactive agent can ask; a long-running agent should pick one stated assumption and continue (14:40–15:42) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Slide table: evidence runs before ship (results guide live routing; platform owns the harness, domain teams the cases; produces eval cases and a conflict report); owners run before ship when CI flags an overlap (teams that own the data; produce a decision on what the word means); intuition runs live on every question (the agent; ask, assume and say so, or label both). "Evidence and owners keep collisions out of the catalog. Intuition handles the ones that still get through." The platform also owns a thin layer of cross-domain cases no domain would write, such as finance-relevant talent data (15:42–16:40) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

![[raw/assets/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh/00-16-38.jpg]]

### Stakes: read, reversible, irreversible

- A wrong read costs a little trust and can be corrected; a reversible write (updating a dashboard everyone sees) needs state-of-the-art observability to trace and roll back; an irreversible write (an email to the company, numbers in an earnings deck) is the case to avoid. "Merely enabling it via MCPs is not enough" (16:40–17:58) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

### Measuring it and what is still open

- Signals that the judges work (slide): fewer hard conflicts (a new connector should not take questions that belong to an existing one, and evals fail when it does); the right tool more often (routing accuracy on the benchmark, re-run on every change, owned by the platform org); fewer fallbacks and retries; conflicts fixed faster, arriving as tickets with owners rather than Slack escalations (17:58–18:47) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Unsolved: who owns the authoritative entity; what users meant ("only a company has the relevant context"); how to retire a connector (they are good at adding, not at tearing down); when sharing is worth its coordination cost (18:47–20:15) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Next week (slide): write 20 eval cases (real questions, expected tool and owner, mark the ambiguous ones); add an overlap check to CI (every new MCP server runs against the catalog before it ships); decide how the platform handles doubt ("never one silent answer"). Recap: "Tools will disagree. Build the court" (20:15–21:36) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

### Q&A

- Routing order: they first queried analytics and fell back to transactional, then reversed it, because not all information reaches the warehouse while the transactional systems answer more questions; transactional now routes first and hands off to analytics as needed (22:15–24:06) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).
- Reusing APIs: rather than each team building MCP servers, Netflix put one MCP on an existing layer above its APIs, giving a default connector to all of that information; the flip side is that evals are needed immediately (24:10–25:40) ([[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]).

## Entities

- Netflix (speaker's company; no page yet, see Open Questions). Anthropic, OpenAI, Google (frontier-lab offerings, plain mentions).

## Concepts

- [[Model Context Protocol]], [[Agent Tool Protocols]], [[Tool Engineering]] (overlapping tools), [[Semantic Layer]] (same word, different meaning), [[Agent Permissions]] (RBAC; read, reversible, irreversible), [[Eval Datasets]], [[Evaluation Engineering]] (CI regression), [[Model Routing]] (routing across connectors), [[Human-in-the-Loop]] (ask or state an assumption), [[Agent Observability]] (rollback of reversible writes).

## Notable Quotes

- "MCP did solve the connection, but did not solve the disagreement." (08:08)
- "All of these problems already existed. They were just never caught." (13:02)
- "Don't crown a winner, but build the [court]." (21:36)

## Transcript Corrections

- 00:14 "Utkarsh Srivastava" → "Utkarsh Shrivastava" (title, slide)
- 01:02 "The next AI" → "xAI" (inference: the Venn slide shows the xAI logo among frontier labs)
- 05:58 "nearly 12 million" → "nearly 17 million" (slides 05:58 and 06:22)
- 06:58, 16:40 "washed" → "watched" (slide)
- 09:23 "rollback access control", "Rback", 25:40 "air bag" → "role-based access control", "RBAC" (VOCABULARY.md, context)
- 14:30 "peak at the site" → "peak at the fight" (slide)
- 20:58, 21:36 "build the joint code", "build the code" → "build the court" (slide "Tools will disagree. Build the court.")
- 25:10 "agent tech suite" → "agentic suite" (context)
- 10:14 "data profiles" → "data professionals" (inference: context)

## Open Questions

- 09:53 "This is not very warm B as not stop" [?]: the phrase around RBAC being a temporary measure is garbled; the meaning (a stopgap until a better fix) is clear.
- The rollout scale (10,000+ employees) and the routing reversal are Netflix's own account; no metrics for routing accuracy were shown.
- Netflix now appears in several sources (this talk, Cameron Wolfe on evals, Rajat Shah on agent readiness) without an entity page; a lint decision.
- Possible source for the `enterprise` line (platform versus domain ownership, time-boxed decision groups) once that line has a hub.
