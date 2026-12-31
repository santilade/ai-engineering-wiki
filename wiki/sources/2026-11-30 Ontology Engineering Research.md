---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]"]
related: ["[[Ontology Engineering]]", "[[AI Engineering Disciplines]]", "[[Domain-Driven Design]]", "[[Ubiquitous Language]]", "[[Semantic Layer]]", "[[Context Graphs]]", "[[Retrieval-Augmented Generation]]", "[[Matt Pocock Skills]]", "[[A2A Protocol]]", "[[Model Context Protocol]]", "[[Context Engineering]]", "[[Agent Verification]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[Agent Instruction Files]]", "[[Decision Log]]", "[[Architecture Decision Records]]", "[[Orchestration Engineering]]", "[[Validation Engineering]]", "[[Human-in-the-Loop]]", "[[Graph RAG]]", "[[Text-to-Query]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, ontology, semantic-layer, domain-driven-design, research-notes]
aliases: []
---

Research notes compiled by Claude from web sources on 2026-11-30 for discipline 10 (ontology) of the [[AI Engineering Disciplines]] deck. They show four artifacts that carry an ontology for agents (enterprise ontologies, semantic layers, knowledge graphs, code-level glossaries), benchmark evidence that a semantic layer still beats raw text-to-SQL in 2026, and a debate between one global ontology and one language per bounded context. Secondary source: each claim depends on the linked original page ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

## Summary

- [[Ontology Engineering]] gives each business term one meaning across the system: entity types, properties, relations, and the rules and actions on them. Microsoft on the effect for agents: "Instead of looking at raw tables and columns, agents see business entities, the relationships between them, and the rules and constraints that apply" (Fabric IQ announcement, via search) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Four overlapping artifacts carry the ontology in 2025-2026 practice ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]):
  - Enterprise ontologies with objects, links and actions (Palantir Ontology, Microsoft Fabric IQ).
  - [[Semantic Layer|Semantic layers]] with datasets, keys, relationships, fields and metrics (dbt MetricFlow, Open Semantic Interchange / Apache Ossie).
  - Knowledge graphs and GraphRAG for retrieval.
  - Code-level glossaries: [[Domain-Driven Design]]'s [[Ubiquitous Language]] written into CLAUDE.md, AGENTS.md or a CONTEXT.md file.
- Palantir goes past vocabulary: "The Ontology represents the decisions in an enterprise, not simply the data." Objects are nouns, actions are verbs ([Why create an Ontology?](https://www.palantir.com/docs/foundry/ontology/why-ontology)) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

## Key Points

### What changed in 2025-2026

- **Ontologies became an agent product category.** Microsoft launched Fabric IQ at Ignite (18 November 2025). It upgrades Power BI semantic models into ontologies and adds "operational agents" that watch data and act "under human supervision", for example rerouting trucks when data shows congestion ([VentureBeat](https://venturebeat.com/data/microsofts-fabric-iq-teaches-ai-agents-to-understand-business-operations-not)). Microsoft says the ontology will be exposed to other agents through public MCP endpoints ("coming soon" at the time) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Semantic-layer standard (OSI → Apache Ossie).** Snowflake, Salesforce, dbt Labs, RelationalAI and others announced the Open Semantic Interchange on 23 September 2025. dbt Labs open-sourced MetricFlow under Apache 2.0 as a reference implementation (28 October 2025). The v0.1 spec went live under Apache 2.0 (27 January 2026). The project entered the Apache Incubator as "Apache Ossie" (10 July 2026); participants include JPMC, Collibra, Starburst, Qlik, Denodo and JetBrains ([Apache Ossie updates](https://ossie.apache.org/updates/)). Tableau says the spec lets engineers "embed synonyms and instructions directly into the code" for AI ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **"Context graphs" (December 2025).** Foundation Capital (Jaya Gupta, Ashu Garg) argued the next big platforms will be "systems of record for decisions": agents in the workflow record decision traces "at decision time, as a first-class record". Forrester (Charles Betz, April 2026) answered that context graphs are "a convergence, not an invention" ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]). See [[Context Graphs]].
- **Ubiquitous language for coding agents.** Practitioners write DDD glossaries into agent context files, because agents "start each session with no memory of past clarifications" (Dennis Traub, AWS, [DEV Community](https://dev.to/aws/your-agent-keeps-using-that-word--4g36), 2026-05-21). Matt Pocock's domain-modeling skill writes a CONTEXT.md glossary plus decision records, and other skills in the set read it ([AI Hero](https://www.aihero.dev/skills-domain-modeling)) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]). See [[Matt Pocock Skills]].
- **Agent-to-agent meaning negotiation.** A July 2026 IETF Internet-Draft (Janz et al.; Telefónica, Huawei and others) proposes that two LLM agents "lift" their implicit ontologies, reconcile them in conversation, then generate a deterministic translator and test it by round-trip conversion. It is an individual draft with no IETF standing ([draft-janz-nmrg-ontology-reconciliation](https://datatracker.ietf.org/doc/draft-janz-nmrg-ontology-reconciliation/)) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **LLMs help build ontologies.** NeOn-GPT (accepted March 2026) uses multi-step prompting, then automatic verification and repair; naive prompting gives incomplete or inconsistent models. Other 2026 work compiles ontologies into tool interfaces that agents must call (arXiv 2602.03439) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

### Core techniques and patterns

- **Model nouns and verbs together.** Objects, properties and links describe the domain; actions describe allowed changes; functions hold logic. Ontology elements are exposed to agents "as AI-ready tools", not only as retrieval (Palantir) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Same permissions for agents and humans.** "The Ontology provides the guardrails needed for AI to safely take action within permitted boundaries." Agent-proposed actions can be staged as scenarios for human approval (Palantir) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Query through the semantic layer, not raw SQL.** The LLM picks metrics and dimensions; the semantic engine writes the query. "With text-to-SQL, failure looks like a plausible but incorrect answer. With the Semantic Layer, failure looks like an error message." ([dbt Labs](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026), 2026-04-07) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **A small hand-written semantic document.** A 4 KB semantic-layer document added to the prompt raised accuracy by 17-23 points on three frontier models (Rumiantsau and Fokeev, [arXiv 2604.25149](https://arxiv.org/abs/2604.25149)) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Ontology-constrained output.** Validate agent outputs against the ontology, not only inputs; a three-layer design (Role, Domain, Interaction ontologies) is one example (Luong Tuan and Sanyal, [arXiv 2604.00555](https://arxiv.org/abs/2604.00555)) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Ontology compiled to tools.** Generate tool interfaces from the ontology so agents can only create or change knowledge-graph instances in valid ways ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Context-scoped tool names.** Names like `refunds.create_partial` vs `accounting.reverse_transaction` encode the bounded context; an anti-corruption layer at the tool boundary turns LLM strings into domain objects (Traub) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Incremental glossary.** Add one line to the glossary each time the agent misreads a term; keep "avoid" lists of banned synonyms (Traub) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **One language per bounded context.** "Customer" can mean lead, prospect, consignee, debtor or claimant in different subdomains (Traub). Inference (notes): this softens the deck's "one meaning per term across the system": DDD practice is one meaning per term per bounded context, with explicit translation between contexts ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Entity grounding plus decision traces.** Forrester splits a context graph into what exists and who owns it (entity grounding) and why choices were made (decision traces): "Each layer is weak without the other" ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Route by question type.** Vector RAG for single-hop detail questions, GraphRAG for multi-hop reasoning; hybrid routing gave consistent gains (Han et al., [arXiv 2502.11371](https://arxiv.org/abs/2502.11371)) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]). See [[Retrieval-Augmented Generation]].

### Tools, frameworks and standards

- Palantir Foundry/AIP Ontology: objects, links, actions, functions, security, decision lineage ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Microsoft Fabric IQ (ontology item in public preview at Ignite 2025) and Foundry IQ (agentic retrieval on Azure AI Search) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Apache Ossie (OSI): vendor-neutral YAML spec for semantic models, v0.1 ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- dbt Semantic Layer / MetricFlow (open source); benchmark code at `dbt-labs/dbt-llm-sl-bench` ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Knowledge-graph standards (RDF, OWL, SPARQL) remain the base; 2026 papers use SPARQL competency questions to test LLM-built ontologies ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Agent-context files: CLAUDE.md, AGENTS.md, CONTEXT.md glossaries ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- No agent-protocol standard carries shared meaning. Inference (notes): MCP and A2A define how agents call tools and each other, not what terms mean; the IETF draft exists because that gap is open ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

### Numbers and evidence

- data.world benchmark (Sequeda et al., November 2023, older classic, vendor-run): GPT-4 zero-shot over an insurance SQL schema answered 16.7% of 43 questions correctly; with a knowledge-graph representation, 54.2% ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- dbt Labs rerun (April 2026), same dataset, 11 questions × 20 runs: on the modeled project, text-to-SQL 90.0% (Claude Sonnet 4.6) and 84.1% (GPT-5.3 Codex); semantic layer 98.2% and 100.0%. On the original schema, text-to-SQL rose from 32.7% (2023, GPT-4) to 64.5% (2026); semantic layer from 60.5% to 72.7%. Questions with too many entity hops still scored 0% on the semantic layer until three LLM-generated models were added. Vendor-run, small sample, text-to-SQL got the full schema ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Independent paired benchmark (April 2026): 100 questions on Contoso Retail in ClickHouse; Claude Opus 4.7, Claude Sonnet 4.6, GPT-5.4. Schema only 45.5-50.5%; schema plus 4 KB semantic document 67.7-68.7%; gain 17-23 points, p < 0.01 ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Ontology-grounded enterprise agents (2026): 1,800 trials, five industries, three LLMs; grounded agents beat ungrounded on metric accuracy and role consistency (p < .001); the gain in Vietnam-localized domains was twice that in English domains; authors report a production system with 650+ agents in 22 verticals ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- GraphRAG is not a free win: vanilla RAG beats GraphRAG on single-hop detail questions, GraphRAG wins on multi-hop (Han et al., KDD '26); GraphRAG-Bench (ICLR 2026) notes GraphRAG "frequently underperforms vanilla RAG on many real-world tasks" ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- LLM-assisted ontology checks: automated competency-question checks performed at about the average user's level; in a study with 19 engineers, human accuracy dropped when the LLM gave wrong guidance ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Inference (notes): model progress shrinks but does not remove the gap; raw text-to-SQL roughly doubled 2023-2026 but the semantic layer still led ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

### Failure modes and anti-patterns

- **Silent term drift.** Agents pick one meaning for a term and write plausible code that compiles and passes tests; the error shows up in production. Examples: "booking" (revenue recognition) vs "reservation" (risk allocation); partial refunds vs full accounting reversals (Traub) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Flat text from many databases.** A Palantir argument (quoted secondhand): without an ontology the LLM sees flat text "with no context about how the data connects, who owns it, what's current, or what's classified" ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Stale graphs.** "Persistence is never the hard part; fidelity is." Without curation the graph becomes a log "where everything is stored and nothing is maintained", and agents learn from outdated precedents (Forrester) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Coverage gaps.** A semantic layer answers only what has been modeled; out-of-scope questions return errors ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Rules vs model conflicts.** Gartner warns governance is needed to find and fix contradictions between business rules and the ontology's formal model in Fabric IQ ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Forcing one rigid shared model.** The IETF draft: prior agreement is often unavailable, the right level of detail depends on purpose, some concepts cannot be bridged; the workflow must report gaps "rather than fabricate correspondences" ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Naive LLM ontology generation** gives incomplete or inconsistent models ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

### Open debates

- **One global ontology vs local languages plus translation.** Enterprise vendors (Palantir, Microsoft) sell one shared ontology; DDD practice uses one language per bounded context; the IETF draft suggests a thin shared reference lexicon may be more practical than a full shared model ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Are context graphs new?** Foundation Capital calls them a trillion-dollar opportunity; Forrester says enterprise architecture, CMDBs and process mining built the parts for decades, and the thesis is weak where decisions happen in meetings and calls ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Will better models make the semantic layer unnecessary?** Raw text-to-SQL improved sharply 2023-2026, but the semantic layer still leads on accuracy-critical questions; evidence is mostly vendor-run; the one independent study supports the gain ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Knowledge graph vs vector retrieval:** no consistent winner; it depends on question type ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- **Who builds the ontology?** Human experts, LLM drafts with automatic repair, or agents negotiating at run time ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

### Relation to the other disciplines

- [[Context Engineering|Context]] (02): the ontology is high-value context (4 KB document, +17-23 points) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Tools (03): tool names and schemas carry the ontology; ontologies can compile into tools ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Memory (04): decision traces in context graphs are long-term organizational memory ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Harness (06): ontology actions share human permissions and staged approval ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- [[Agent Verification|Validation]] (07): outputs are checked against the ontology; semantic layers fail with an error instead of a wrong answer ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- [[Orchestration Engineering|Orchestration]] (09): agents from different teams or vendors need shared or translated meaning; protocols connect them but do not align terms ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Evaluation (11): competency questions (often SPARQL) test whether an ontology answers what it must ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

## Entities

- Palantir Ontology, Microsoft Fabric IQ, Apache Ossie, [[Matt Pocock Skills]], [[A2A Protocol]], [[Model Context Protocol]] ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Mentioned in passing: dbt Labs / MetricFlow, Foundation Capital, Forrester, Gartner, Tableau, NeOn-GPT, Dennis Traub, data.world ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

## Concepts

- [[Ontology Engineering]], [[Domain-Driven Design]], [[Ubiquitous Language]], [[Semantic Layer]], [[Context Graphs]], [[Retrieval-Augmented Generation]] ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

## Notable Quotes

- "The Ontology represents the decisions in an enterprise, not simply the data." (Palantir) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- "With text-to-SQL, failure looks like a plausible but incorrect answer. With the Semantic Layer, failure looks like an error message." (dbt Labs) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- "Persistence is never the hard part; fidelity is." (Forrester) ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).

## Open Questions

- The deck ([[2026-11-03 AI Engineering Disciplines Deck]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]], slide 12) says "Customer" has only one meaning and entities are defined "one time, for the full system". These notes report that DDD practice uses one meaning per bounded context with translation, and the IETF draft warns against forcing one rigid shared model. Enterprise vendors support the deck's single-ontology view ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- The deck defines ontology as entities, properties and relations; Palantir adds actions (verbs) and permissions, so the ontology also governs what agents may do ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- The deck's note calls ontology the oldest discipline, from knowledge graphs and the semantic web; these notes add DDD glossaries and semantic layers as current carriers, and Forrester calls context graphs a convergence of older practices ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
- Most semantic-layer evidence is vendor-run; only one independent study (17-23 points) confirms the gain ([[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]).
