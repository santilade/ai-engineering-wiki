---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]"]
related: ["[[AI Engineering Disciplines]]", "[[Context Engineering]]", "[[Harness Engineering]]", "[[Agent Loop]]", "[[Agent Verification]]", "[[Agent Evaluation]]", "[[Ontology Engineering]]", "[[Agent Orchestration Patterns]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Retrieval-Augmented Generation]]", "[[Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, context-engineering, agent-harness, llm-evaluation]
---
A 16-slide teaching deck that splits the work of building agent workflows around a large language model into eleven "disciplines", from prompt to evaluation, each answering one question about one layer of the system ([[raw/software-factories/AI Engineering Disciplines.pptx]]). It ends with two worked examples from real repositories and a symptom-to-layer diagnostic table ([[raw/software-factories/AI Engineering Disciplines.pptx]]).

## Summary

The deck's thesis: same model, different layer of the system; each prefix ("prompt", "context", "tool" ...) answers a different question, and each layer assumes the layers above it already exist ([[raw/software-factories/AI Engineering Disciplines.pptx]]). Every discipline slide gives a definition, the question it answers, an analogy and a concrete before/after or example ([[raw/software-factories/AI Engineering Disciplines.pptx]]). Two example slides map a contract-management RAG agent and an AI code-review pipeline onto all eleven layers, and the closing slide teaches "diagnose by symptom, then pick the layer" ([[raw/software-factories/AI Engineering Disciplines.pptx]]). See [[AI Engineering Disciplines]].

## Key Points

### The map (slides 1-2)

- Eleven layers, read top to bottom: Prompt (what you say to the model), Context (what the model gets to see), Tools (what the model can call), Memory (what it keeps between conversations), Loop (how many times it tries), Harness (what keeps the loop safe), Validation (how you know one answer worked), Graph (which step comes after which), Orchestration (how many agents, and who leads), Ontology (what the words mean, everywhere), Evaluation (how you know the whole thing works) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Speaker notes, slide 2: "Each layer assumes the ones above it already exist" ([[raw/software-factories/AI Engineering Disciplines.pptx]]).

### The eleven disciplines (slides 3-13)

- Prompt engineering (slide 3): shape one message (role, examples, constraints, tone). Question: "How do I ask?" Example: "Summarize this report" gives four unfocused paragraphs; a CFO-targeted prompt asking for 3 bullets under 20 words, numbers first, one risk, gives usable output from the same model. It is the smallest unit and changes nothing around the message ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- [[Context Engineering]] (slide 4): decide which facts, documents, history and tool results fill the context window and which stay out (retrieval, memory, summarization, ordering). Question: "What does it need to know?" Analogy: pack the right folder for a meeting, not the whole filing cabinet ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- The slide 4 support-bot example loads tone and refund-policy summary, the customer's last 3 orders, today's regional shipping-delay notice and the last 5 chat messages (older ones summarized), and leaves out the 80-page policy PDF and other customers' orders. Notes: when the prompt was fine but information was missing or noisy, "that is a context problem" ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Tool engineering (slide 5): design function names, descriptions, inputs and error messages; each tool description is a small prompt the model reads before it decides to call it. "Skills bundle tools with instructions" ([[Agent Skills]]). Example: `get_data(query)` "Gets data." fails; `get_order_status(order_id)` with a when-to-use description succeeds. Notes: tool engineering is prompt engineering aimed at one decision, call this or not ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Memory engineering (slide 6): context across time: what to write down at session end, where to store it, how to find it, when to forget; usually read back through a tool. Example: an assistant saves "prefers Celsius" and "trip, Lisbon, Oct 14" but not small talk, then answers a weather question with no follow-up questions. Notes: memory decides what is written, context decides what is read back, "two sides of one window" ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Loop engineering (slide 7): the act-observe-adjust cycle: number of turns, definition of done, stop condition, feedback per round. Example "make the tests pass": edit, run tests, read errors, repeat; stop when all green; give up after 5 rounds or the same error twice; each round sees only the failing test output. Notes: bad loops run forever or quit on the first failure; loop engineering is the exit condition plus what each round learns ([[Agent Loop]]) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- [[Harness Engineering]] (slide 8): the software shell around the model: tools, permissions, sandboxing, file access, retries, logging, cost limits. "The model is the pilot; the harness is the plane." Coding-agent example: tools (read, edit, run tests, search), ask before `rm`, `git push` or network, sandbox to one repo folder, token budget, timeouts, full action log. With a weak harness the agent deletes the wrong folder; with a strong one it cannot ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Speaker notes, slide 8: harness is infrastructure, and "most reliability gains in agents come from here, not from the prompt" ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Validation engineering (slide 9): automatic gates on one output: schema checks, unit tests, business rules, a second model as judge, human review; on failure reject, retry or escalate. Analogy: airport security, layered, cheapest check first. Invoice example: the schema passes, but due date "2026-13-40" fails a rule; retry with the error shown, then escalate to a person ([[Agent Verification]]) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Speaker notes, slide 9: validation turns a demo into a product, and it feeds the loop: the failure message is the next round's context ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Graph engineering (slide 10): break a job into nodes (steps, agents, tools) and edges (hand-offs), with branches, parallel paths and human checkpoints. "A loop is one node that points at itself; a graph is the whole map." Example: a support-ticket pipeline (classify, billing/tech/refund, reply) where refunds over a threshold pass a human node first ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Orchestration engineering (slide 11): when a graph node is itself a whole agent: who delegates, who reviews, how results merge, how workers avoid conflicts, what each may see. Market-report example: a planner, three parallel workers (pricing, competitors, regulation) with their own context, and a reviewer that sees only summaries and sends weak sections back ([[Agent Orchestration Patterns|Agent Orchestration]]) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- [[Ontology Engineering]] (slide 12): define entities, properties and relations once for the whole system so tools, prompts, databases and validators share one vocabulary. Without it, CRM "account", billing "client", support "user" and prompt "customer" make the agent join the wrong records; with a Customer/Order/Ticket model the query is unambiguous. Notes: the oldest discipline, borrowed from knowledge graphs and the semantic web, revived by agents ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- [[Agent Evaluation]] (slide 13): validation checks one output live; evaluation replays hundreds of cases offline, scores them and shows whether a change to any layer helped. Example table: 200 real past support tickets, resolved and escalated rates for baseline, rewritten prompt, added order history, 3 retries; the numbers are blank placeholders for the presenter to fill in ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Speaker notes, slide 13: evals sit on top of everything and decide which of the other ten layers to touch next ([[raw/software-factories/AI Engineering Disciplines.pptx]]).

### Example 1: contract management (slide 14)

- A deep-research RAG agent over contracts, mapped to all eleven layers: one prompt file per step (intent detection, planning, reflection, rerank, build response, add citations) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Context: hybrid retrieval of contract chunks from Milvus and policy relations from Neo4j, reranked, plus the last 5 chat messages ([[Retrieval-Augmented Generation]]). Tools: `milvus_query` and `neodb`, bound to a retriever agent that picks the store ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Memory: a checkpointer per deep-research session; the stores persist across runs. Loop: a reflect node judges evidence and retrieves again until it is sufficient, at most 3 rounds ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Harness: store timeouts and auth, correlation ids, OpenTelemetry and MLflow traces, CI lint/test/build/deploy. Validation: structured outputs (reflection result, sub-queries, retrieval assignments) must match their schema ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Graph: initialize, plan, rethink, sub-queries, retrieve, reflect, build response, add citations, with one human interrupt. Orchestration: the deep-research agent delegates to a separate retriever agent; an intent router picks the path per question ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Ontology: one model each for storage and transport agreements, addendum, Group Contracts Policy, CEO instruction, T&Cs. Evaluation: an offline RAGAS set (faithfulness, context precision and recall, factual correctness), with the reranker compared separately ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Speaker notes: each row is a module in the repo (prompts, retrieval, tools, checkpointer, reflect node, tracing, structured outputs, state graph, sub-agent, domain models, evaluation notebooks) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).

### Example 2: AI code review (slide 15)

- Inference: this example matches the vault owner's ai-code-review proof of concept (POC), so the settings below are that POC's state as of 2026-10-08, not final choices.
- An AI merge-request review pipeline ([[Code Review Agents]]): a shared preamble plus one definition file per reviewer (scope, design, tests, security) ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Context: diff, code graph, CI results, team conventions, MR description; untrusted text is wrapped as data. Tools: `read_file`, `search`, `git_blame`, `references`, all read-only ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Memory: the prior review's ledger and thread replies carry into the next run on the same MR. Loop: a report that fails its checks goes back to the model; it is accepted after the last allowed attempt ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Harness: paths jailed to the checkout, 40 tool calls, 30 model requests, per-reviewer timeout, one CI job ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Validation: a quoted line must exist in the file, the category must be in the reviewer's lane, and a second agent tries to refute each concern ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Graph: collect, review, validate, verify, merge, post one comment. Orchestration: seven reviewers run in parallel, each in its own lane; the merge stage de-duplicates ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Ontology: Finding, Evidence and ContextBlock defined once; finding states open, resolved, dismissed, pre-existing, follow-up ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- Evaluation: offline, saved cases replayed for precision and recall per reviewer; online, the bot user pulls every comment it posted and measures resolved vs dismissed per lane, silent-run rate and reply sentiment ([[raw/software-factories/AI Engineering Disciplines.pptx]]).

### Takeaway: diagnose by symptom (slide 16)

- Symptom to layer: right output, wrong format = Prompt; makes up facts it should know = Context; wrong function or misuse = Tools; asks the same questions every session = Memory; runs forever or quits too soon = Loop; did something it should not be able to = Harness; bad answers reach users unnoticed = Validation; one prompt juggles too many jobs = Graph; agents duplicate or undo each other's work = Orchestration; parts disagree on a term = Ontology; cannot tell if the last change helped = Evaluation ([[raw/software-factories/AI Engineering Disciplines.pptx]]).
- If unsure, "start at the top and work down"; notes: name the symptom first, then the layer ([[raw/software-factories/AI Engineering Disciplines.pptx]]).

## Entities

- No people or companies are named. Tools named in the examples (Milvus, Neo4j, OpenTelemetry, MLflow, RAGAS) are passing mentions.

## Concepts

- [[AI Engineering Disciplines]]: the eleven-layer taxonomy itself.
- [[Context Engineering]], [[Harness Engineering]], [[Agent Loop]], [[Agent Verification]], [[Agent Orchestration Patterns|Agent Orchestration]], [[Ontology Engineering]], [[Agent Evaluation]], [[Agent Skills]].
- [[Code Review Agents]] and [[Retrieval-Augmented Generation]] (worked examples).
- [[Software Factory]]: Inference: the deck does not use the term, but its loop, harness, validation and evaluation layers match the factory decks in this line.

## Open Questions

- The deck has no author name. The speaker notes for slides 14 and 15 tell the presenter to "point at the repo", so the two examples are the presenter's own projects; the deck is probably the vault owner's, but the content does not prove it.
- The date in the page name is the file's creation date from its metadata (2026-10-08); the deck states no date.
- The slide 13 evaluation table has blank "[__%]" placeholders, so the deck gives no measured results.
