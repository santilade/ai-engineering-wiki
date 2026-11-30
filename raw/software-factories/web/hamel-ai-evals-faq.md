# AI Evals: Everything You Need to Know

- URL: https://hamel.dev/blog/posts/evals-faq/
- Author / org: Hamel Husain and Shreya Shankar (Hamel's Blog)
- Published: 2026-09-18 (page states "Modified September 21, 2026")
- Fetched: 2026-11-29

Note: this is a long FAQ. The clipping covers the sections read: fundamentals, error analysis, evaluation design and methodology (binary evals, LLM judges, judge validation), production and deployment (CI vs. monitoring, guardrails vs. evaluators), and multi-turn, multi-step and agentic evaluation. The authors call the content sharp opinions about what works in most cases, not universal truths.

## Key points
- AI evals are tests that tell you whether an AI system does what you want; each eval checks one behavior and most products need several. "Evals" means either model benchmarks (general models on shared tasks) or product evals (your model, prompts, retrieval, tools and code on your tasks). The FAQ focuses on product evals.
- A trace is the complete record of actions, messages, tool calls and retrievals from the initial user query to the final response, across all agents and tools.
- Minimum viable setup: start with error analysis, not infrastructure. Review 20-50 outputs after significant changes, with one domain expert as the quality decision maker ("benevolent dictator").
- In the authors' projects, 60-80% of development time went to error analysis and evaluation. A 100% pass rate likely means the system is not being challenged.
- Error analysis is the most important activity: build a dataset of traces, open-code (free-form notes, focusing on the first failure in a trace), axial-code into a failure taxonomy and count, then refine iteratively until new reviews stop revealing failure modes.
- Prefer binary pass/fail evals over 1-5 Likert scales: binary forces clearer decisions and more consistent labels; track gradual progress with separate binary sub-checks.
- Combine evals with a "pass all" rate, with drill-down per check, or group checks by theme or severity (for example, release-blocking vs. tolerable). Complex weighted composite scores are discouraged.
- The authors generally advise against eval-driven development, because LLM failure surfaces cannot be anticipated; write evaluators for errors you discover, except for known constraints such as "never mention competitors".
- Build automated evaluators only for failures that persist after fixing prompts. Cost hierarchy: assertions and reference checks are cheap; LLM-as-judge needs 100+ labeled examples and ongoing maintenance. Start with regex, structural validation or execution tests.
- First check whether code assertions can test the condition. When judgment is needed, use an LLM judge as a classifier returning Pass or Fail for one error, and validate it against human labels before trusting it.
- Trusting a judge: split labeled data into training, development and test sets; measure true positive rate (recall of failures) and true negative rate; watch for overfitting to the dev set.
- The most common judge mistake is asking one judge to catch too many error types; build a separate judge per failure type. Give each judge only the trace context it needs, since extra context can make it worse.
- Generic metrics (helpfulness, coherence, BERTScore, ROUGE) are misleading as quality measures, though they can help find traces to inspect. Using the same model for task and judge is usually fine if the judge aligns with human labels.
- CI evals use small, purpose-built datasets and favor deterministic checks; online monitoring samples live traces and often relies on reference-free LLM judges. Failures found in production feed back into the CI dataset.
- Guardrails are inline, fast, deterministic checks in the request path (regex, block-lists, schema or type validators, lightweight classifiers) targeting clear-cut failures such as PII leaks or malformed JSON; they can redact, refuse or regenerate. Evaluators run after the response, often asynchronously, to measure nuanced qualities, and do not block the answer.
- Using an evaluator as a guardrail depends on latency, cost and the false-positive vs. false-negative trade-off; a slow, non-deterministic LLM judge is almost never a synchronous guardrail.
- Multi-turn and multi-agent traces: judge whole-conversation success first, focus on the first upstream failure, log every message with source agent, trace ID and sequence position, and reproduce failures with the simplest test case (N-1 testing or simulated users).
- Multi-step workflows: use outcome metrics and process metrics, segment error analysis by stage, and use transition failure matrices (last successful state vs. first failure) to find hotspots.
- Agentic workflows: evaluate end-to-end task success first (agent as a black box), then step-level diagnostics: tool choice, parameter extraction, error handling, context retention, efficiency and goal checkpoints. Test tool name, arguments, result and resulting state as separate checks, plus authorization and preconditions.

## Quotes
- "Start with error analysis, not infrastructure."
- "Error analysis is the most important activity in evals."
- "Binary evaluations force clearer thinking and more consistent labeling."
- "Write evaluators for errors you discover, not errors you imagine."
- "Whichever model you use, validate it against human labels before trusting its decisions."
- "The most common mistake people make is directing their LLM judge to catch too many different kinds of errors at once."
- "Guardrails are inline safety checks that sit directly in the request/response path."
- "Test the tool name, arguments, result, and resulting state as separate checks."
