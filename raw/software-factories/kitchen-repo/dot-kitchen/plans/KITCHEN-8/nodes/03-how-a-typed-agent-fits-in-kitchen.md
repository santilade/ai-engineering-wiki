---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "acr: pydantic-ai on LiteLLM, typed output with 2 retries, UsageLimits plus its own\
  \ Budget; kitchen is PyYAML-only, so options are a pydantic-ai extra, acr as a subprocess,\
  \ urllib to LiteLLM, or a headless harness call"
---
# How a typed agent fits in kitchen

## Question

How does ai-code-review build its typed agents (pydantic-ai, LiteLLM, budgets, output schemas), and how can kitchen run a Coordinator that way given its standard-library-plus-PyYAML rule?

## Answer

ai-code-review builds each typed agent as a pydantic-ai `Agent` on an `OpenAIChatModel` that points at LiteLLM (URL and key come from env vars). Its output is a pydantic model, and an output validator sends a bad report back with `ModelRetry`, up to 2 times. Limits come from `UsageLimits`, acr's own tool `Budget`, an `asyncio` timeout, and a finishing step with no tools.

kitchen depends only on PyYAML, has no optional extras, and requires a reason in the MR for any new dependency. Yet the operating model puts the typed agents in the kitchen package.

How each option compares:
- **(a) pydantic-ai-slim as an extra:** the only way to reproduce the acr pattern as written inside kitchen.
- **(b) acr or a separate package called as a subprocess:** needs a new JSON-in/out command, because acr has none.
- **(c) urllib to LiteLLM:** rebuilds the tool loop, retries and limits by hand.
- **(d) `hermes -z` / `opencode run`:** makes the Coordinator a headless worker rather than a typed agent.

Findings: [research/03-how-a-typed-agent-fits-in-kitchen.md](../research/03-how-a-typed-agent-fits-in-kitchen.md)
