---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/dashboard-and-chat]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/Software Factory.pptx]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Factory Project]]", "[[Honcho]]", "[[Pathfinder]]", "[[Software Factory]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-25 Software Factory Deck]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]", "[[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]"]
tags: [software-factories, tool, chat-client]
aliases: []
---
Chat client that the Stage 3 design (2026-11-14) proposed as an entry point of the vault owner's [[Factory Project]] POC, where people plan, ask the factory and start loops; in that design it holds no factory state and is extended by functions only ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).

## Details

- The CTO deck lists it among the systems the factory connects to, with Jira, GitLab and monitoring ([[2026-11-25 Software Factory Deck#Purpose and scope (slide 1)]]).
- One of the platform's clients, with the local harness, Jira, GitLab and the dashboard ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).
> [!warning] Superseded (2026-11-17): see [[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]. The factory POC chat is its own React chat in the dashboard, not embedded Open WebUI. The proposal below is kept as history. Planning also moved: as of 2026-11-22 the dashboard chat plans with the grill, pathfinder, write-prd, write-tech-spec and create-tickets skills; see [[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]].
- Proposed entry point for talk (Stage 3 design, 2026-11-14): plan, ask the factory, start a loop, quick actions. In that design, Open WebUI and the local harness are where plans are made ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- Holds no factory state; the platform, not the client, checks permissions; extended with functions only, without changing the fork's source ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- Model choice: in free chat the person picks the model; in a loop the loop config picks it ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- In the Stage 3 design (2026-11-14), the factory repo's `chat/` folder holds its functions: pipe, actions, tools ([[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]]).
- Shares [[Honcho]] personal memory with the local harness through the same user identity ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).
- Not in the first build (as of 2026-11-22): Open WebUI functions are out of scope for the first version of the factory POC ([[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).

- Factory POC choice (as of 2026-11-17 and 2026-11-19): the factory has its own chat inside the React dashboard (page context, one login, factory tools) instead of embedded Open WebUI, because the good chat libraries are React-only and the value is in the factory parts. The POC copies ideas from Open WebUI a few times a year ([[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]).
- Factory POC choice (as of 2026-11-22): the dashboard chat does planning. Its skills grill, pathfinder, write-prd, write-tech-spec and create-tickets plan with the person and save PRDs and tech specs as documents; a PRD has a "Create tech spec" button, and a tech spec or spec has "Create tickets" ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]).

## Relationships

- Proposed client of the [[Factory Project]] POC; place where [[Pathfinder]] grilling happens in a live session (Inference from [[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], which says grilling nodes are answered by the person in a live session).

## Open Questions

- License: above 50 users the branding must stay, or an enterprise license is needed; marked "to check" ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]).
