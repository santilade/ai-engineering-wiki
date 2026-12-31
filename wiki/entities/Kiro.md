---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]"]
related: ["[[OpenSpec]]", "[[Spec-Driven Development]]", "[[Spec Kit]]", "[[Addy Osmani Agent Skills]]", "[[Insight Helios]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-23 Insight Helios Demo]]", "[[Spec Frameworks Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Frontier Development]]", "[[Clare Liguori]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Property-Based Testing]]", "[[Formal Verification]]", "[[Delta Specs]]", "[[Agent Instruction Files]]", "[[Tessl]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Mike Chambers]]", "[[Amazon Bedrock AgentCore]]", "[[Architecture Decision Records]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, coding-agents]
aliases: [AWS Kiro, "Kiro CLI", "Kiro IDE", "Kiro specs"]
---

AWS agentic IDE and coding assistant with spec features ([[2026-11-29 OpenSpec Repo]]). Two AWS sources describe it first-hand: Al Harris's November 2025 workshop on how Kiro's specs work ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) and [[Clare Liguori]]'s June 2026 talk with Amazon's internal results ([[2026-08-28 From AI-Assisted to AI-Native]]). The other sources name it from outside.

## Details

- [[OpenSpec]]: "Powerful but you're locked into their IDE and limited to Claude models" ([[2026-11-29 OpenSpec Repo]]).
- OpenSpec 2.0 retired Amazon Q Developer support (it cannot load skills) and tells those users to use Kiro ([[2026-11-29 OpenSpec Repo]]).
- [[Addy Osmani Agent Skills]] lists a native Kiro integration among its install targets ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "Steering Documents" is also Kiro's name for project-level context files; the [[Insight Helios]] demo page notes the same term, as general knowledge rather than a claim from the demo ([[2026-11-23 Insight Helios Demo]]).
- First-hand AWS source ([[Clare Liguori]], senior principal engineer working on Kiro, June 2026): Kiro is AWS's agentic coding assistant. It can generate the feature specification for the engineer, so iterating on intent happens in a document rather than in code ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Amazon's internal results with Kiro: the Bedrock Mantle team built a new inference data plane "entirely with Kiro" with six people in 76 days (estimate: 30 people, 18 months); a Prime Video Financial Systems sprint cut a delivery estimate from 90 to 24 weeks; in the Amazon Stores pilot 90% of 50 teams used Kiro, and gains depended on whether they changed how they worked (4.5x median) or "sprinkled" Kiro on their old way (under 3x) ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Frontier Development]].
- Liguori speaks of "skills files" and "steering files" as the files teams update after each agent mistake, matching the steering term above ([[2026-08-28 From AI-Assisted to AI-Native]]).
- [[Mike Chambers]] (AWS developer advocate, July 2026) calls Kiro "my IDE of choice"; it wrote one of his demo agents (a Strands agent with a session manager and a `remember` tool), with a longer system prompt than he asked for "because [Kiro] couldn't help itself" ([[2026-09-14 Building the Production Cage for Domain Agents]]).

### How Kiro specs work (Al Harris, November 2025)

- History: public preview 14 July 2025, general availability 17 Nov 2025; started with three or four people, funded from the Amazon Q Developer org but built as a separate product. Harris is a principal engineer at Amazon on the team ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- A spec is three things: artifacts that represent the system at a point in time, a structured workflow (requirements, design, tasks), and tools on top for reproducible results ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Spec-Driven Development]].
- Requirements are user stories with acceptance criteria in EARS notation ("WHEN ... THE ... SHALL ..."), checked for ambiguity and conflicting constraints with "classic automated reasoning techniques"; the structure lets Kiro parse them with non-LLM tools, and the team's goal is to use the LLM "less and less over time" ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Formal Verification]].
- From GA, Kiro turns the requirements and design into correctness properties and implements each as a property-based test (fast-check, at least 100 iterations) ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Property-Based Testing]].
- Templates for requirements, design and tasks live in Kiro's system prompts; the order is fixed (requirements → design → tasks) but users can change the artifacts' content (wireframes, explicit test cases per task) and ask for research or alternatives at any phase ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Specs are meant to be living: a later change amends the existing spec, so it shows as a diff of requirements; the Kiro team replaced design docs with spec reviews ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Delta Specs]].
- Steering files hold memory and rules; Harris has the agent write what it learned (for example deployment flags) into a steering doc ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Agent Instruction Files]].
- Each task runs in a fresh session seeded with the spec, unless you ask it to run all tasks in one session; no subagents in the desktop product yet, custom agents in the Kiro CLI ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Context: no incremental summarization, to protect a 90-95% prompt-cache hit rate; the codebase index serves mainly the UI, because the agent does better with less context and tools to find more ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Prompt Caching]], [[Progressive Disclosure]].
- Kiro is a Code - OSS fork and is not tied to AWS; the Kiro CLI (rebranded in November 2025) has a `use_aws` tool ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- The preview build's model picker listed Auto, Claude Sonnet 4.5, Claude Sonnet 4, Claude Haiku 4.5 and "AGI Nova Beta 1M" ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

![[raw/assets/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu/00-05-44.jpg]]
- Named by Varun Pant (AWS, July 2026) as the example of spec-driven development whose specs can be formalized and proved in Lean ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).

## Relationships

- One of the two alternatives OpenSpec compares itself with, next to [[Spec Kit]] ([[2026-11-29 OpenSpec Repo]]).
- [[Stanislav Zmiev]]'s graph starts spec-driven development at Kiro's launch and ends it at GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- See also: [[Architecture Decision Records]], [[Context Compaction]].

## Open Questions

- No Kiro documentation is in the wiki; the "limited to Claude models" claim comes from a competitor ([[2026-11-29 OpenSpec Repo]]).
- Liguori's talk is a vendor source (AWS, about its own tool) with internal, self-reported numbers; it does not address OpenSpec's claim that Kiro is limited to Claude models ([[2026-08-28 From AI-Assisted to AI-Native]]).
- "Limited to Claude models" ([[2026-11-29 OpenSpec Repo]]): the November 2025 preview build also offered "AGI Nova Beta 1M", inferred to be an Amazon Nova model; whether non-Claude models shipped is not shown ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Harris's workshop is a vendor source too; the claimed lift from property-based testing points to Kiro's blog, with no numbers in the talk ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
