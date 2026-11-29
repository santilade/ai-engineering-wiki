---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/dashboard-and-chat]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]"]
related: ["[[Software Factory]]", "[[Factory Benchmarks]]", "[[Run Record]]", "[[Agent Loop]]", "[[Harness Engineering]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[LiteLLM]]", "[[Warp Factories]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Hermes]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, security, mcp, infrastructure]
aliases: [MCP Gateway, Connector Gateway, Gateway]
---
In the vault owner's factory POC (Stage 3 design, 2026-11-14; docs snapshot, 2026-11-22), the agent gateway is one MCP server that hosts every connector (Jira, GitLab, Confluence, Grafana) and holds identity, secrets, policy (the guard) and the call log for every agent, local or cloud. With the model proxy, it is one of two choke points that see nearly everything an agent does ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]], [[2026-11-22 Factory Project Docs Snapshot#Architecture]]).

## Explanation

- The model proxy ([[LiteLLM]]) sees every model call and the gateway sees every connector call; together they give policy and most of the trace for any [[Harness Engineering|harness]] ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).
- In the factory POC (as of 2026-11-22), agents never see a connector secret: the gateway attaches it. Secrets are write-only fields in the dashboard, and each change is logged without the value ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- In that POC, agents get read tools only and the workflow does the writes; gateway tools are named `<connector>_<method>` (for example `jira_get_issue`) and `loop.yaml` permits them by name ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).

### The guard

- In the factory POC (as of 2026-11-22), the guard blocks calls outside the run's project, writes to protected branches, writes to any branch other than `factory/<work item>`, comments outside the work item and its children, and destructive tool patterns ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- An `ask` verdict cannot wait inside a tool call, so the gateway refuses it and the loop can ask a person instead ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- The Stage 3 design (2026-11-14) moves the guard into the gateway for local and cloud agents; the laptop runs no loops and no guard ([[2026-11-14 Stage 3 Factory Design#Policy]], [[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).

### Modes

- The factory POC (as of 2026-11-22) has two modes. `normal` records each request and answer; `replay`, for benchmarks, returns the recorded answer and writes nothing. Benchmark runs get no push credential ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]). See [[Factory Benchmarks]].

## Examples

- In the Stage 3 design (2026-11-14), `kitchen login` connects a local agent to the gateway with the same connectors as cloud agents; people call the gateway as themselves, cloud agents as the project bot ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- In the factory POC (as of 2026-11-22), the dashboard chat calls the gateway in-process: reads are allowed, writes need a person's confirmation ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]).
- Stage 2 precursor: in the kitchen POC (operating model, 2026-10-16), guards are pure functions in `kitchen.guards` with verdicts allow, ask or block, served by one `kitchen-guard` executable to every harness on the person's machine ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- Kitchen POC tokens (as of 2026-11-28): personal tokens belong to the person and live in the harness environment. Kitchen CLIs only read them from the process environment, setup never writes them, doctor shows set or missing, and the guard blocks revealing their values ([[2026-11-28 Kitchen Repo Docs Snapshot#Harnesses]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]).
- In the vault owner's POC work (2026-10-24 to 2026-11-27), Claude Code does not call Jira or Confluence itself; it asks [[Hermes]] (kitchen profile, headless one-shot run) to read them and writes only when the vault owner authorizes each write (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code Reads Jira Through Hermes]]).

## Related Ideas

- [[Warp Factories]] has a related access point: a "Factory MCP" that any coding agent can call, listed in its access layer with Slack, Jira and GitHub ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]). Inference: Warp's Factory MCP is the factory's front door for clients, while the vault owner's POC gateway is the agents' door to outside systems.
- [[Run Record]]: the gateway's call log is part of each run's trace.
