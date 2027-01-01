---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]", "[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]", "[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]", "[[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]"]
related: ["[[Validation Engineering]]", "[[Tool Engineering]]", "[[Agent Verification]]", "[[Anthropic]]", "[[OpenAI]]", "[[LangGraph]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[Smart Software]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[Gemma]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Google AI Edge Gallery]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[Document Parsing]]", "[[LlamaIndex]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Reducto]]", "[[2026-10-11 Parsing the Epstein Files for JMail]]", "[[2026-12-03 From Filesystems to Databases]]", "[[2026-08-22 Agent Frameworks Considered Harmful]]", "[[2026-10-14 Your Fridge Is a Valid Payment Device]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]", "[[2026-06-28 Structuring the Unstructured]]", "[[2026-04-19 The Future of MCP]]", "[[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]", "[[2026-08-28 Productionizing LLM Gateways]]", "[[Docling]]"]
supersedes: []
superseded_by: []
tags: [software-factories, validation, tools, self-hosting, evals, retrieval, product]
aliases: [Constrained Decoding, JSON Mode, Strict Tool Use, Strict Mode]
---

Structured outputs are provider-side constrained decoding that makes a model's response or tool call match a JSON schema ([[2026-11-30 Validation Engineering Research]]). They guarantee structure and types, not correct values, so business rules still have to check the content ([[2026-11-30 Validation Engineering Research]]).

## Explanation

- Anthropic launched structured outputs in public beta on 2025-11-14 (Claude Sonnet 4.5, Opus 4.1); the docs claim constrained decoding guarantees schema-compliant responses, with "No retries needed for schema violations" ([[2026-11-30 Validation Engineering Research]]).
- Claude's JSON outputs (`output_config.format`) and strict tool use (`strict: true`) share one grammar pipeline: one controls what Claude says, the other how it calls functions; the feature is also on Amazon Bedrock and Google Vertex AI ([[2026-11-30 Validation Engineering Research]]).
- OpenAI "recommend[s] always enabling strict mode"; it needs `additionalProperties: false` and every field in `required`, with optional fields as nullable ([[2026-11-30 Tool Engineering Research]]).
- OpenAI custom tools accept free text constrained by a Lark or regex grammar; grammars should stay small ([[2026-11-30 Tool Engineering Research]]).
- Limits (Claude): numeric and string constraints (`minimum`, `maxLength`) and recursive schemas are not supported; unsupported features return a 400 error; SDK helpers may move them into descriptions and check them locally ([[2026-11-30 Validation Engineering Research]]).
- Anthropic's tool guide also says to enforce tool inputs and outputs with strict data models ([[2025-09-11 Writing Effective Tools for Agents]]).
- LangGraph's workflow patterns build on LLMs plus tool calling, structured outputs and short-term memory ([[2026-11-30 LangGraph Workflows and Agents]]).

## Examples

- The deck's invoice `{ "vendor": "Acme", "total": 1250, "due": "2026-13-40" }` passes the schema check; a rule check must catch the invalid date ([[2026-11-03 AI Engineering Disciplines Deck]]). Under constrained decoding the same value still passes, because date validity is not a schema constraint ([[2026-11-30 Validation Engineering Research]]).
- Open models: [[Gemma]] 4 31B ships with native thinking mode, function calling and structured JSON output for agentic workflows, testable in AI Studio (vendor) ([[2026-04-27 Gemma 4 Deep Dive]]).
- The [[Claude Agent SDK]] added structured outputs (late 2025) for workflow-style agents, such as a triage bot whose free-flowing middle steps end in structured output ([[2026-01-05 Claude Agent SDK Workshop]]).

- On device ([[Google AI Edge Gallery]] on [[LiteRT-LM]], May 2026): constrained decoding is applied only while the model emits a tool call, and constrained to the finite set of declared tools rather than generic JSON ("strict constraint decoding"); it "helps a lot" for a 2B model, and the margin shrinks for models of 10B and up ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

- Multimodal to structured ([[Uber]], July 2026): an LLM describes a food photo, the description becomes structured output (dish description, enhancement directives), and the router grades it against pass/fail rubric criteria; the same fields feed the per-image edit prompt ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).

- Document extraction ([[LlamaIndex]], 2026, vendor description): schema-based structured extraction from invoices, claims, receipts and contracts, with citations back to the source cell or word for every extracted value and calibrated confidence scores, so a pipeline can flag uncertain values before writing them to a downstream system ([[2026-09-23 Building the Document Context Layer for AI Agents]]). See [[Document Parsing]].
- Long-document extraction (Adit Abraham, [[Reducto]], World's Fair 2026): on forms with tens of thousands of fields, extraction fails silently by dropping rows. His reading of micro1's LongExtractionBench: frontier models at max reasoning are precise but miss content (low recall), dedicated document services trade precision for recall, and Reducto's Deep Extract harness (sub-agents extract, verify against checkable values such as subtotals, and correct) reached both (no numbers shown) ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Extraction schemas as the main lever (Reducto, 2026): "your extract schema is sort of like the paintbrush"; generate a quick schema with one LLM call, or parse documents first and let the generator tailor field descriptions to their content; nested objects and arrays to about four or five levels ([[2026-10-11 Parsing the Epstein Files for JMail]]).
- Extraction as a cascade (Soal Labs, 2026): only fields that spaCy and GLiNER leave empty reach Claude, as a Pydantic schema passed as a forced tool (`tool_choice` on the tool), so the answer comes back as JSON that fits; the schema mirrors database tables rather than knowledge-graph triples, and each field records source page, confidence and run ([[2026-12-03 From Filesystems to Databases]]).
- Typed boundaries for background agents (Rémi Louf, .txt, July 2026): "a kernel's job is to make bad actions impossible, not unlikely"; typed tool calls guard the external world and typed events guard other agents, and "structured outputs are non-negotiable". About 20% of his events came back malformed from Anthropic models and were rejected, which is why he built it; .txt sells structured-output tooling, so this is partly dogfooding ([[2026-08-22 Agent Frameworks Considered Harmful]]).
- Structured output blocks streaming (In The Pocket, 2026): UI components described as Pydantic models meant 38 seconds of blank screen, because partial JSON is not valid until the last token; they switched to streaming markdown and attaching the source card as a separate component once retrieval finished ([[2026-10-14 Your Fridge Is a Valid Payment Device]]).
- MCP structured output declares a tool's return type, which lets model-written code compose tool results (Soria Parra, April 2026) ([[2026-04-19 The Future of MCP]]).
- MCP Apps return `structuredContent` so the model sees the same data the widget renders (Indeed, 2026) ([[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]).
- Streaming and guardrails (Kanish Manuja, Twilio, June 2026): guardrails run in parallel with the model do not combine well with streaming, so he advises not streaming structured output and running its guardrails concurrently instead ([[2026-08-28 Productionizing LLM Gateways]]).

## Related Ideas

- [[Validation Engineering]]: structured outputs replace much of the first layer, the schema check. Inference (research notes): retry loops for malformed JSON matter less than in 2024 ([[2026-11-30 Validation Engineering Research]]).
- [[Tool Engineering]]: strict tool use validates tool arguments ([[2026-11-30 Validation Engineering Research]]).
- See also: [[Docling]].

## Open Questions

- Guarantee or likelihood? Anthropic's docs claim a guarantee ([[2026-11-30 Validation Engineering Research]]); a forum report on OpenAI strict mode says it only "reduces the likelihood" of invalid output ([[2026-11-30 Tool Engineering Research]]).
- Does strict format hurt reasoning? "Let Me Speak Freely?" (2024) found JSON mode reduced reasoning accuracy most among format methods; a 2026 "format tax" preprint finds that free reasoning first recovers most of the loss, near zero on recent closed models ([[2026-11-30 Validation Engineering Research]]).
- The deck treats the schema check as a layer the team builds ([[2026-11-03 AI Engineering Disciplines Deck]]); provider decoding now does most of it ([[2026-11-30 Validation Engineering Research]]).
- Louf (early 2026) says Anthropic "was terrible at structured outputs", with about 20% of events malformed; Anthropic's docs claim a guarantee. He does not say whether strict tool use was on, and he is a structured-outputs vendor ([[2026-08-22 Agent Frameworks Considered Harmful]]).
