---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "tokens are the person's, in the harness environment; kitchen reads env only; setup\
  \ and skills explain; guard blocks revealing values"
---
# Where the tokens live

## Question

Where do the Jira, Confluence and GitLab tokens live, who owns them, and how does kitchen keep agents from revealing them?

## Answer

Decided with the person, 2026-10-25.

- Tokens belong to the person, not to kitchen: they also serve tasks
  outside the kitchen loops. They live where the person's harness keeps
  them (Hermes' `~/.hermes/.env`, OpenCode's environment), in one harness
  or both, as the person chooses.
- Kitchen's CLIs (`jira`, `mr`) read tokens from the process environment
  only. `~/.config/kitchen/.env` no longer holds secrets; the env-file
  fallback is dropped for tokens.
- `kitchen setup` tells the person to keep tokens in their harness's own
  environment (Hermes `.env`, OpenCode environment) when it is not set up
  yet; it never writes them.
- The skills and loops that need a token (`schedule-slices`, `drift-check`,
  push gate, MR loop, and the others that call `jira` or `mr`) state which
  environment variables must be set. `kitchen doctor` reports which token
  variables are set in the current environment, never their values.
- A guard rule blocks agents from revealing token values (`printenv`,
  `env`, `echo $<NAME>_TOKEN`, `cat` or `grep` on a `.env` file) while
  allowing their use inside commands. It ships in KITCHEN-7, since `mr`
  adds the GitLab token. How OpenCode loads its environment is confirmed
  while building.
