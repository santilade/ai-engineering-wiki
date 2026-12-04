---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]"]
related: ["[[AI Engineering Disciplines]]", "[[Prompt Engineering]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Validation Engineering]]", "[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Ontology Engineering]]", "[[Evaluation Engineering]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Domain-Driven Design]]", "[[Agent Skills]]", "[[Doom Loop]]", "[[Agent Sandboxing]]", "[[Structured Outputs]]", "[[Deterministic Agent Guardrails]]", "[[Retrieval-Augmented Generation]]", "[[Human-in-the-Loop]]", "[[LLM-as-Judge]]", "[[Agent Permissions]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, teaching]
---

The vault owner's 13-slide teaching deck "The many disciplines of AI engineering: How to make LLM agents reliable, layer by layer" (file dated 2026-11-03). It maps eleven [[AI Engineering Disciplines]], from prompt to evaluation, each as a different layer of the system around the same model, with one question, one analogy and one worked example per discipline ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

## Summary

- Structure: slide 1 is the title, slide 2 is "The map" (all eleven disciplines in a numbered list), slides 3 to 13 give one discipline each. Every slide has speaker notes ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Core idea (title notes): "Each prefix answers a different question. The model is the same. Each discipline changes a different layer of the system" ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Reading order (map notes): read the list from top to bottom; each layer needs the layers above it ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Each discipline slide has the same template: a one-line definition, a description, "Question it answers", "Analogy", and an example (often a before/after pair) ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- The deck uses simplified technical English. The slide images are backgrounds and small icons; they carry no extra content ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

## Key Points

### The map (slide 2)

| # | Discipline | One-line definition |
| --- | --- | --- |
| 01 | Prompt | The instructions that you send to the model |
| 02 | Context | The data that the model can see |
| 03 | Tools | The functions that the model can use |
| 04 | Memory | The data that the model keeps between sessions |
| 05 | Loop | The cycle that repeats, and the condition that stops it |
| 06 | Harness | The limits and permissions that keep the agent safe |
| 07 | Validation | The checks that make sure that one output is correct |
| 08 | Graph | The order of the steps and the paths between them |
| 09 | Orchestration | The number of agents, and the agent that controls them |
| 10 | Ontology | One meaning for each term in all parts of the system |
| 11 | Evaluation | The tests that make sure that the full system is correct |

([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]])

### 01 Prompt engineering (slide 3)

- Definition: the words that you send to the model. One message tells the model the task, the output format and the audience; it can include a role, examples, limits and a tone ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "How do I ask the model?" Analogy: a clear work order for a contractor that you cannot speak to ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Before: "Write a summary of this report." gives 4 paragraphs, wrong focus, too long for Slack. After: "Write a summary of this report for a CFO. Use 3 bullets. Each bullet has a maximum of 20 words. Put the numbers first. Add one risk at the end." Same model and report; usable output ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: [[Prompt Engineering]] is the smallest unit. It changes only one message, not the system around it ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 02 Context engineering (slide 4)

- Definition: you select the facts, documents, history and tool results that go into the context window, and the data that stays out. Methods: retrieval, memory, summaries and order ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "What data does the model need?" Analogy: bring one correct folder to a meeting, not all the files in the office ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, a support bot asked "Where is my order?": include the system prompt (tone, refund-policy summary), this customer's last 3 orders from the database, today's shipping-delay notice for the region, the last 5 messages plus a summary of older ones. Leave out the 80-page policy PDF and other customers' orders ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: when the prompt is correct but data is missing or unrelated, that is a [[Context Engineering|context]] problem ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 03 Tool engineering (slide 5)

- Definition: you design the functions the model can use: names, descriptions, inputs and error messages. Each tool description is a small prompt the model reads before it uses the tool. "A skill is a set of tools with instructions" ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "Which tools can the model use?" Analogy: labels on the drawers of a workshop, so a new apprentice finds the correct tool at the first attempt ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Before: `get_data(query: string)` described as "Gets data."; the model does not know the query format, gets no data and stops. After: `get_order_status(order_id: "ORD-1234")` described as "Gives the status, ETA and carrier of one order. Use this tool when the customer asks about the location of an order."; the model selects and uses it correctly ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: the tool description is in the context window. [[Tool Engineering]] is prompt engineering for one decision: use this tool or not ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 04 Memory engineering (slide 6)

- Definition: memory is context over time. You select what to keep at the end of a session, where to keep it, how to find it again and when to delete it. Usually a tool reads it back into the context ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "What must the model know in the next session?" Analogy: a good waiter's notebook holds your usual order, not every word you said ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, a personal assistant over three sessions: Monday "Always give me temperatures in Celsius" saves "prefers Celsius"; Wednesday "My flight to Lisbon is on the 14th" saves "trip, Lisbon, Oct 14" and nothing else; Friday "What is the weather for my trip?" is answered from the two notes, in °C, without questions ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: [[Memory Engineering|memory]] controls what the system writes; context controls what it reads back. "They are two sides of one window" ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 05 Loop engineering (slide 7)

- Definition: the model does an action, monitors the result, adjusts and repeats. You set the number of cycles, the definition of "done", the stop condition and the feedback per cycle ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "When does the loop stop?" Analogy: a thermostat measures, compares to the target and adjusts; a safety cutoff stops it ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, "Make the tests pass": 1 edit code, 2 run tests, 3 read errors, back to 1 with the errors. Design decisions: stop when all tests pass; stop after 5 cycles or the same error two times in sequence; each cycle gets only the failed-test output, not the full log ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: a bad loop does not stop, or stops at the first failure. Loop engineering sets the stop condition and the data each cycle gets ([[Loop Engineering|Agent Loop]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 06 Harness engineering (slide 8)

- Definition: the harness is the software the model operates in. It controls tools, permissions, the sandbox, file access, retries, logs and cost limits. "The model is the pilot. The harness is the aircraft" ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "What can the model do safely?" Analogy: the laptop, badge and access rights you prepare before a new employee starts ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, a coding agent's harness: tools (read, edit, run tests, search); permissions (ask before `rm`, `git push` and network access); sandbox (one repo folder, not the full disk); guardrails (token budget, timeouts, full action log). With a weak harness the model can delete the wrong folder; with a strong one it cannot ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: the harness is infrastructure. "Most reliability improvements in agents come from the harness, not from the prompt" ([[Harness Engineering]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 07 Validation engineering (slide 9)

- Definition: automatic checks on each output before use: schema checks, unit tests, business rules, a second model as judge, and human review. On failure the system rejects, retries or sends to a person ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "Is this output correct?" Analogy: airport security, many layers, cheapest check first, no passenger boards unchecked ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, invoice extraction `{ "vendor": "Acme", "total": 1250, "due": "2026-13-40" }`: schema check (3 fields present, total is a number) passes; rule check (due date not valid) fails; cross-check (total equals sum of line items); judge model ("Is this a real invoice?"). On failure, retry with the error in the prompt, then send to a person ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: validation changes a demo into a product. It also feeds the loop: the failure message is the context for the next cycle ([[Validation Engineering]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 08 Graph engineering (slide 10)

- Definition: divide a task into nodes (steps, agents, tools) and edges (connections). A graph can have branches, parallel paths and human checkpoints. "A loop is one node that points to itself. A graph is the full map" ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "Which step comes next?" Analogy: an organization chart and a flowchart together ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, support-ticket pipeline: Classify, then Billing / Tech / Refund branches, then Reply, with a "Human OK" checkpoint: a refund above a limit needs human approval before the reply is sent ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: [[Graph Engineering]] sets the structure; each node can have its own prompt, context and loop ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 09 Orchestration engineering (slide 11)

- Definition: use orchestration when one graph node is a full agent. You set which agent gives tasks, which reviews, how results merge and what each agent can see. Agents must not interfere with each other ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "Which agent does each part?" Analogy: a film crew, with a director, specialists for sound and light, and one editor who joins the parts ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, "Write a market report": a Planner, three parallel workers (Pricing, Competitors, Regulation) each with its own context, and a Reviewer that sees only their summaries, not the research, and sends weak sections back ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: each box has its own prompt, context, tools, loop and harness; orchestration controls how the boxes communicate ([[Orchestration Engineering|Agent Orchestration Patterns]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 10 Ontology engineering (slide 12)

- Definition: define the entities, their properties and their relations once for the full system. Tools, prompts, databases and validators all use the same terms ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "What is the exact meaning of this term?" Analogy: one glossary and one family tree for the business, where "Customer" has only one meaning ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example: without an ontology, CRM says "account", billing "client", support "user", the prompt "customer", and the agent joins the wrong records. With one (Customer has many Order and many Ticket; Ticket is about one Order, used by all tools and prompts), "Find the open tickets of this customer about late orders" is one clear query ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: ontology is the oldest discipline in the list. It comes from knowledge graphs and the semantic web; agents made it important again ([[Ontology Engineering]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### 11 Evaluation engineering (slide 13)

- Definition: validation checks one output during operation; evaluation runs hundreds of saved cases offline and scores each, showing whether a change to a layer made the system better or worse ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Question: "Did the change make the system better?" Analogy: a test suite for the full product, run before each release, where each test gives a score, not only pass or fail ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Example, a support agent scored on 200 real past tickets, with "Resolved" and "Escalated" rates for Baseline, New prompt, Order history added to context, and Loop with 3 retries instead of 1. The percentages are blank placeholders (`[__%]`) for the presenter's own data. Each run uses the same 200 tickets, so the scores show which layer was the real bottleneck ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Notes: evaluation is the top layer; it shows which of the other ten layers to change next ([[Evaluation Engineering|Agent Evaluation]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

### Relations between layers stated in the deck

- Tool descriptions are prompts that live in the context window ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Memory and context are two sides of one window (write versus read back) ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Validation failure messages are the context for the next loop cycle ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- A loop is a graph node that points to itself; each graph node can have its own prompt, context and loop ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Orchestration applies when a graph node is a full agent; each agent box has its own prompt, context, tools, loop and harness ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- Validation is per output during operation; evaluation is offline over the full system ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

## Concepts

- [[AI Engineering Disciplines]], [[Prompt Engineering]], [[Context Engineering]], [[Tool Engineering]], [[Memory Engineering]], [[Loop Engineering|Agent Loop]], [[Harness Engineering]], [[Validation Engineering]], [[Graph Engineering]], [[Orchestration Engineering|Agent Orchestration Patterns]], [[Ontology Engineering]], [[Evaluation Engineering|Agent Evaluation]] ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).

## Notable Quotes

- "The model is the pilot. The harness is the aircraft." ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]])
- "Most reliability improvements in agents come from the harness, not from the prompt." ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]])
- "Validation changes a demo into a product." ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]])
- "A loop is one node that points to itself. A graph is the full map." ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]])

## Open Questions

- The deck states that the order is a dependency stack ("each layer needs the layers above it"), but its own notes put evaluation at the top and prompt as "the smallest unit". Inference: "above" in the map notes means earlier in the numbered list ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
- The deck gives no sources for its definitions. The claim that most reliability gains come from the harness is stated without evidence ([[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]).
