---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "ai-code-review already has design and complexity reviewers; feed them the patterns\
  \ record and plan decisions through a collector or the conventions file, read from\
  \ the target branch; no dedicated design reviewer elsewhere either"
---
# How the review bot could check design

## Question

How does ai-code-review (~/projects/ai-code-review) define its reviewers, what context they get, and what would adding a design reviewer take (checking a change against the project's patterns record: wrong pattern, needless complexity, leaking internals, shallow modules); what do other AI review tools do for design review?

## Answer

ai-code-review already runs seven Markdown-defined reviewers, including `design` (pattern divergence as a suggestion with path:line, boundary leaks, coupling) and `complexity` (pass-through wrappers, one-implementation interfaces, single-user abstractions); each gets the context blocks its front matter declares plus the team conventions file and returns typed findings, and any open concern makes the verdict `request-changes`. Checking against a patterns record needs no new pipeline: feed the record and the plan's decisions to `design` (and `complexity`) through a collector shaped like the unmerged `plan` collector, or without code through the conventions pointer or a consumer overlay; a separate reviewer costs one more model run per review, and overlay reviewers are boxed in by the category checks. Context is read from the target branch, so an MR cannot change its own rules (a `read_file` of the record would read the MR's copy). Kitchen's parser needs no change; design breaches would mostly come out as non-blocking suggestions, since a concern needs a traced failure path. Other tools (CodeRabbit, Bugbot, Copilot, Greptile, Graphite, Qodo) have no dedicated design reviewer; they give repository rule files to a general reviewer. Findings: [research/05-how-the-review-bot-could-check-design.md](../research/05-how-the-review-bot-could-check-design.md)
