---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]"]
related: ["[[Enterprise AI Adoption]]", "[[Model Gateway]]", "[[Agent Permissions]]", "[[Agent Identity]]", "[[AI Product Engineering]]", "[[Agent Security]]", "[[AI Sovereignty]]", "[[2026-11-25 How 21 People Built a 100M Agent Company]]"]
supersedes: []
superseded_by: []
tags: [enterprise, governance, security, product, leadership]
aliases: [Which AI Startups Actually Win Enterprise Contracts, Enterprise Buyer Requirements, AI Is a Flashlight Not a Bandaid]
---

A 19-minute AI Engineer World's Fair talk (2 July 2026, AI-Native Enterprises leadership track, posted 29 August) by Brian Lewis, AI product lead at the hedge fund Millennium Management (about 8,000 people), speaking as an individual. From evaluating 100+ AI startups over two years he gives the buyer's funnel (about 5% of demo calls end in a contract), the requirements and failures in efficacy, security, reliability and legal, and his thesis that about 60% of becoming AI-native is not AI at all: legacy architecture, entitlements, integration, knowledge and change management ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).

Video: https://www.youtube.com/watch?v=7A65O-0lvKE

His funnel and failure shares are his own estimates ("unscientific numbers", in his words for the 40/60 split); the 95% and 5% industry figures are relayed from MIT NANDA (2025) on the slides.

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-00-54.jpg]]

## Key Points

### Value left on the table, and the funnel

- Hypothesis: "at current model intelligence, most of the value available is already being left on the table"; slide: "95% of enterprise GenAI pilots show no measurable P&L impact" (MIT NANDA, "The GenAI Divide: State of AI in Business 2025"). Getting to AI-native has two sides: models and products (sellers) and systems (buyers) (02:02–02:44) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Per pain point (slide "The funnel"; about 50 vendors screened a year): 10–15 startups identified, 2–3 demo calls, 0–1 pilots, about 0.25 contracts, so "~5% of demo calls end in a signed contract", which he says matches MIT's industry-wide rate (02:52–03:42) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Where failed evaluations die (slide headers): about 40% on efficacy, about 30% on security, about 20% on reliability, the rest on legal (03:43–04:12) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-02-02.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-03-42.jpg]]

### Efficacy

- Requirements: the product solves the problem effectively; pricing reflects real value; integrations demonstrated on day one, not hypothetically; the buyer defines success criteria, not the vendor (04:16–04:42) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Failures: vaporware ("our platform team rebuilt it in six weeks"; sometimes buying is still better); upside-down pricing (a wrapper vendor asked Millennium to report its own LLM-gateway telemetry so it could charge margin on traffic that never touched the vendor's infrastructure); promises in demo calls with no ETAs after two months; re-pitching declined features (04:42–05:38) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- The pilot window is collapsing: six months when he joined about two years ago, then 90 days, now two to four weeks (05:38–06:10) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-06-10.jpg]]

### Security

- Requirements (slide): ZDR, or CMEK "that doesn't break the product!"; bring your own gateway and infrastructure (route traffic through the buyer's [[Model Gateway]], host in the buyer's cloud); SCIM-tied RBAC configurable via API, so Active Directory or entitlement groups decide who gets which feature, never everything on for everyone; at least one real security hire at small vendors. He notes ZDR is contested around Fable and mandatory retention rules (06:10–08:19) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Failures: sending data to the vendor's cloud servers against instructions (pilots use non-production data); "Read.Write.All" default scopes as the only way an integration works; all new or beta features on by default with each release; "we'll get you the security architecture diagram next week"; and, to the CISO's "what will you do in a breach?", "well, we haven't had a breach yet [but definitely not sure what we would do if we did]" (08:19–09:42) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]). See [[Agent Permissions]] and [[Agent Identity]].

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-09-24.jpg]]

### Reliability

- Requirements: a control plane that works, every admin setting via API, audit logs on config changes, controlled rollout, real SLAs and a reachable support engineer (09:24–09:56) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Failures: a "relaunch to update" button pushing new versions to 3,000 seats several times a day, so a broken SSL certificate cannot be traced across mixed versions; no documentation versioning (support pages add terms or risks absent from the contract, marked only "updated yesterday"); a core API down for hours on a busy trading day; no SLA roadmap or status page (09:56–11:04) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-10-44.jpg]]

### Legal

- Requirements: no training on the buyer's data, transparent sub-processors ("any fourth-party risk becomes our risk"), IP indemnification with reasonable liability caps, since the buyer does not control the models (11:04–11:31) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Failures: a vendor with contractual ZDR revealed it had retained data by mentioning something it noticed ("if you say ZDR, do ZDR"); features kept permanently in beta because beta terms permit data retention; fourth-party risk tucked into a web page outside the contract (11:31–12:23) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- Recap slide: the best startups have a security architecture that works, support engineers who respond, an admin API from the start, a 90-day plan that deploys into the buyer's infrastructure and cloud, and success criteria the buyer wrote; the worst have no diagrams, no support path, no deployment control or audit logs, no ETAs, and "salesmanship over solid product building" (12:23–13:04) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-13-04.jpg]]

### The boring 60%

- "A new frontier model comes out every 11 days, but your architecture may be a decade (or more) old" (slide): between models and P&L sit legacy architecture, security and privacy, and change management; ChatGPT is 43 months old while some ERP migrations started 60 months ago (13:15–13:48) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- "AI is a flashlight, not a bandaid. Start with the boring 60%": by his unscientific estimate 40% of getting to AI-native is models and products and 60% is data hygiene, clean architecture, integration, enablement and change management; AI accelerates what works and breaks fast where things do not (13:49–15:07) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- "What the flashlight found" (four lessons from 100+ evaluations): (1) entitlements need a new paradigm, since human-era access models, with people over- and under-entitled, "didn't survive contact with AI tools"; (2) cross-platform integration moved up the stack ("AI is only as good as what it reaches"); (3) centralized knowledge, documentation produced and consumed as AI-friendly code, quoting Emil Eifrem's keynote "we need thinner agents with a smarter substrate"; (4) a separate ecosystem for experimentation, none of it touching production trading systems (15:07–16:42) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).
- "Agents inherit your foundations. Invest in fixing entitlements now": "if entitlements leak with humans in the loop, imagine thousands of agents at machine speed"; slide "100x the identity & entitlement problem, once agents can act across your estate" (16:42–17:08) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]). See [[Agent Permissions]].
- The buyer's recipe (slide "The other recipe — for you"): auth, entitlements, data governance, audit logging, PII handling, cost controls, observability, gateway and fallback systems. For sellers: architect for a buyer like Millennium and "you're probably going to be able to satisfy basically everybody else" (17:08–18:12) ([[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]).

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-13-48.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-14-28.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-16-24.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-16-42.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l/00-17-54.jpg]]

## Entities

- Millennium Management (speaker's employer; no page). Brian Lewis (no page, first source featuring him). MIT NANDA (cited report), Emil Eifrem (Neo4j; quoted), Fable (ZDR context). No vendors are named.

## Concepts

- [[Enterprise AI Adoption]] (hub: what buyers require, the boring 60%), [[Model Gateway]] (bring your own gateway), [[Agent Permissions]] and [[Agent Identity]] (entitlements, SCIM-tied RBAC, Read.Write.All scopes), [[Agent Security]] (ZDR, CMEK), [[AI Sovereignty]] (BYO infrastructure), [[AI Product Engineering]] (vaporware rebuilt in six weeks).

## Notable Quotes

- "If you say ZDR, do ZDR." (11:58)
- "AI [is] a flashlight, not a band-aid." (14:28)
- "Agents are going to like 100X that problem." (16:42)

## Transcript Corrections

- 06:42 "ZDR" kept: zero data retention (slide)
- 06:42 "customer-managed encryption keys" = CMEK (slide; VOCABULARY.md)
- 07:29 "SCIM-tied RBAC" (slide; VOCABULARY.md)
- 08:19 "read write all" → "Read.Write.All" (slide)
- 15:48 "Emil" → Emil Eifrem (slide "Emil Eifrem, Neo4j"; VOCABULARY.md)
- 00:54 "Millennium" → Millennium Management (slide)

## Open Questions

- Buyer against frontier: Lewis's requirements (BYO gateway and infrastructure, SCIM-tied RBAC, nothing on by default, audit logs on config, controlled rollout) are close to the "median enterprise buyer" list that Amp's Quinn Slack says makes a product obsolete within months ([[2026-11-25 How 21 People Built a 100M Agent Company]]). Here the buyer says vendors that skip them do not get signed. See [[Enterprise AI Adoption#Open Questions]].
- The 40/30/20 failure shares and the 40/60 split are one buyer's estimates, not measurements.
