---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]"]
related: ["[[AI Engineering Disciplines]]", "[[Domain-Driven Design]]", "[[Ubiquitous Language]]", "[[Semantic Layer]]", "[[Context Graphs]]", "[[Retrieval-Augmented Generation]]", "[[Semantic Dependent Typing]]", "[[Matt Pocock Skills]]", "[[Orchestration Engineering]]", "[[Validation Engineering]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Evaluation Engineering]]", "[[Human-in-the-Loop]]", "[[Model Context Protocol]]", "[[A2A Protocol]]", "[[Insight Helios]]", "[[Spec-Driven Development]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-23 Insight Helios Demo]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[Helios vs Warp Factories]]", "[[Retrieval Engineering]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Graph RAG]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[Bridgewater]]", "[[Metadata Filtering]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[Neo4j]]", "[[2026-07-23 Why We Killed Our Multi-Agent Pipeline]]", "[[2026-12-03 From Filesystems to Databases]]", "[[Entity Resolution]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, ontology, knowledge-graphs, retrieval]
aliases: [Ontologies, Ontology, Shared Vocabulary, Ontology Discipline]
---

Ontology engineering gives each business term one meaning across an agent system: entity types, properties, relations, and (in some sources) the rules and actions on them ([[2026-11-03 AI Engineering Disciplines Deck]]; [[2026-11-30 Ontology Engineering Research]]). It is discipline 10 of the [[AI Engineering Disciplines]] map. In 2025-2026 four artifacts carry it for agents: enterprise ontologies, semantic layers, knowledge graphs and code-level glossaries ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

### The deck's definition

- Definition: define the entities, their properties and their relations one time for the full system. Tools, prompts, databases and validators all use the same terms ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question it answers: "What is the exact meaning of this term?" Analogy: one glossary and one family tree for the business, where "Customer" has only one meaning ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Example: without an ontology, the CRM says "account", billing "client", support "user" and the prompt "customer", and the agent joins the wrong records. With one (Customer has many Order and many Ticket; a Ticket is about one Order), "Find the open tickets of this customer about late orders" is one clear query ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Speaker note: ontology is the oldest discipline in the list; it comes from knowledge graphs and the semantic web, and agents made it important again ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Current state (2025-2026)

- Microsoft on the effect for agents: "Instead of looking at raw tables and columns, agents see business entities, the relationships between them, and the rules and constraints that apply" ([[2026-11-30 Ontology Engineering Research]]).
- Four carriers ([[2026-11-30 Ontology Engineering Research]]):
  - Enterprise ontologies with objects, links and actions: Palantir Ontology, Microsoft Fabric IQ (launched 2025-11-18).
  - [[Semantic Layer|Semantic layers]]: dbt MetricFlow and the Open Semantic Interchange, now Apache Ossie.
  - Knowledge graphs and GraphRAG for retrieval.
  - Code-level glossaries: [[Domain-Driven Design]]'s [[Ubiquitous Language]] written into CLAUDE.md, AGENTS.md or CONTEXT.md.
- Palantir goes past vocabulary: "The Ontology represents the decisions in an enterprise, not simply the data." Objects are nouns, actions are verbs, and ontology elements are exposed to agents "as AI-ready tools" ([[2026-11-30 Ontology Engineering Research]]). Agents get the same permissions as humans, and agent-proposed actions can be staged as scenarios for human approval ([[2026-11-30 Ontology Engineering Research]]).
- "Context graphs" (December 2025) propose systems of record for decisions; Forrester answers that they are "a convergence, not an invention" ([[2026-11-30 Ontology Engineering Research]]). See [[Context Graphs]].
- LLMs help build ontologies: NeOn-GPT (accepted March 2026) uses multi-step prompting plus automatic verification and repair; naive prompting gives incomplete or inconsistent models ([[2026-11-30 Ontology Engineering Research]]). LLM-assisted competency-question checks performed at about the average user's level, and in a study of 19 engineers human accuracy dropped when the LLM gave wrong guidance ([[2026-11-30 Ontology Engineering Research]]).
- Agent-to-agent meaning negotiation: a July 2026 IETF individual draft (Janz et al.; Telefónica, Huawei and others) has two agents "lift" their implicit ontologies, reconcile them, generate a deterministic translator and test it by round trip; it reports gaps "rather than fabricate correspondences". The draft has no IETF standing ([[2026-11-30 Ontology Engineering Research]]).
- Knowledge-graph standards (RDF, OWL, SPARQL) remain the base; 2026 papers use SPARQL competency questions to test LLM-built ontologies ([[2026-11-30 Ontology Engineering Research]]).

### Patterns

- **Ontology-constrained output.** Validate agent outputs against the ontology, not only inputs. A three-layer design (Role, Domain, Interaction ontologies; Luong Tuan and Sanyal, arXiv 2604.00555) was tested in 1,800 trials across five industries and three LLMs: grounded agents beat ungrounded ones on metric accuracy and role consistency (p < .001), and the gain in Vietnam-localized domains was twice that in English domains ([[2026-11-30 Ontology Engineering Research]]).
- **Ontology compiled to tools.** Generate tool interfaces from the ontology so agents can only create or change knowledge-graph instances in valid ways (arXiv 2602.03439) ([[2026-11-30 Ontology Engineering Research]]).
- **Context-scoped tool names and incremental glossaries.** See [[Domain-Driven Design]] and [[Ubiquitous Language]] ([[2026-11-30 Ontology Engineering Research]]).
- **Query through a semantic layer, not raw SQL.** See [[Semantic Layer]] ([[2026-11-30 Ontology Engineering Research]]).
- **Route by question type.** Vector RAG for single-hop detail questions, GraphRAG for multi-hop reasoning; GraphRAG "frequently underperforms vanilla RAG on many real-world tasks" (GraphRAG-Bench) ([[2026-11-30 Ontology Engineering Research]]). See [[Retrieval-Augmented Generation]].
- **Graph shapes over a lakehouse** (Blumenfeld, [[Neo4j]], July 2026): an ontology (what exists and how it relates) for interpretation, a semantic layer (agreed terms) for accurate queries, a virtual graph for traversals; for many use cases the agent can infer entities such as parts from documents at query time, but domains with precise ontologies (life sciences: molecules, medications) still need them in the graph ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).

### Failure modes

- Silent term drift ("booking" vs "reservation"); stale graphs where "everything is stored and nothing is maintained"; coverage gaps; conflicts between business rules and the formal model (Gartner on Fabric IQ); forcing one rigid shared model ([[2026-11-30 Ontology Engineering Research]]).

## Examples

- The Modern AI Engineering Workbook routes "two agents return different numbers for the same word" to the ontology discipline; the fix is one schema file for the vocabulary, strict outputs and a glossary ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Insight Helios]] is said to use ontology engineering; how is not known. Its rule is that documents can have no conflicts and no contradictions, and a change cannot merge until they are solved ([[2026-11-23 Insight Helios Demo]]). The note writer guesses that a shared project vocabulary lets the agent find contradictions between documents ([[2026-11-23 Insight Helios Demo]]).
- [[Semantic Dependent Typing]] is a related idea at code level: types that carry meaning (for example NoPII), checked by an AI type checker ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Unstructured data aligned to an investment ontology ([[Bridgewater]], 2026): every Vault document is enriched with the countries, concepts, markets and time period it discusses, aligned to the same internal ontology and world model as the firm's structured data, so searches can filter and agents can ask for a time window (self-reported) ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Metadata Filtering]].
- Expert-built domain graph as a control plane (ZS Associates, July 2026): agents that inferred pharma metric relationships from raw tables invented relationships absent from the data; domain experts mapped geography, payers, brands and KPI drivers into a knowledge graph, and the agent may only test hypotheses along its edges (WHERE before WHY). A partial answer to who builds the ontology: human experts, for a bounded investigative domain ([[2026-07-23 Why We Killed Our Multi-Agent Pipeline]]).
- A private-capital schema (Soal Labs, 2026): five entities (people, accounts, deals, industry, metrics and financials) fit most funds; context in three tiers (raw evidence, system of record, derived judgment, process and preferences), with judgment split into partner thesis, written rules and learnings from past deals ([[2026-12-03 From Filesystems to Databases]]).
- A schema to constrain LLM extraction (Neo4j GraphRAG workshop, 2026): seven node types, six relationship types and allowed (node, relationship, node) patterns passed to the pipeline, so the LLM "won't just make up new node and relationship types"; an LLM can help draft that schema for your own documents first ([[2026-10-11 RAG Needs a Map GraphRAG]]).

## Related Ideas

- [[Domain-Driven Design]] and [[Ubiquitous Language]]: the code-level carrier of meaning. DDD scopes one language to each bounded context, where the deck asks for one meaning for the full system ([[2026-11-30 Ontology Engineering Research]]).
- [[Semantic Layer]]: the data-level carrier; it turns a wrong answer into an error message ([[2026-11-30 Ontology Engineering Research]]).
- [[Context Graphs]]: decision traces as organizational memory ([[2026-11-30 Ontology Engineering Research]]).
- [[Graph RAG]]: knowledge graphs used for retrieval and agent memory; Stephen Chin ([[Neo4j]]) says an agent can build one with Claude writing Cypher and entity extractors "as long as you know the basic kind of model" of the domain ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- [[Context Engineering]]: the ontology is high-value context (a 4 KB document added 17-23 points) ([[2026-11-30 Ontology Engineering Research]]).
- [[Tool Engineering]]: tool names and schemas carry the ontology ([[2026-11-30 Ontology Engineering Research]]).
- [[Validation Engineering]]: outputs are checked against the ontology ([[2026-11-30 Ontology Engineering Research]]).
- [[Orchestration Engineering]]: [[Model Context Protocol]] and [[A2A Protocol]] define how agents call tools and each other, not what terms mean (inference in the research notes) ([[2026-11-30 Ontology Engineering Research]]).
- [[Evaluation Engineering]]: the research notes infer that criteria drift makes written rubric definitions an ontology problem ([[2026-11-30 Evaluation Engineering Research]]).

## Open Questions

- One meaning for the full system or one per context? The deck says "Customer" has only one meaning, defined "one time, for the full system". DDD practice uses one meaning per bounded context with translation, and the IETF draft warns against forcing one rigid shared model; enterprise vendors (Palantir, Microsoft) support the deck's single-ontology view ([[2026-11-03 AI Engineering Disciplines Deck]]; [[2026-11-30 Ontology Engineering Research]]).
- Nouns only or nouns and verbs? The deck defines an ontology as entities, properties and relations; Palantir adds actions and permissions, so the ontology also governs what agents may do ([[2026-11-03 AI Engineering Disciplines Deck]]; [[2026-11-30 Ontology Engineering Research]]).
- Old or new? The deck calls ontology the oldest discipline, from knowledge graphs and the semantic web; the research adds DDD glossaries and semantic layers as current carriers, and Forrester calls context graphs a convergence of older practice ([[2026-11-30 Ontology Engineering Research]]).
- Who builds the ontology: human experts, LLM drafts with repair, or agents negotiating at run time ([[2026-11-30 Ontology Engineering Research]])?
- Most semantic-layer evidence is vendor-run; one independent study confirms the gain ([[2026-11-30 Ontology Engineering Research]]).
