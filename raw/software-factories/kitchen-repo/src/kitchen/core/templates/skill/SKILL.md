---
name: $name
description: $description
metadata:
  kitchen:
    trigger: $trigger            # what starts it: a person, a schedule, an event
    runtime: $runtime            # script | typed-agent | headless-worker | persistent-session
    writes: $writes              # none | buffer | proposal | mr
    buffer: $buffer              # where findings go when writes is buffer; "-" otherwise
    budget: {turns: $turns, minutes: $minutes}
    exit: $exit                  # the predicate that ends a run; a duration is not one
    evidence: $evidence          # what a run leaves behind for a person to check
    env: [$env]                  # environment variables its commands need; leave out when none
---

# $title

## When to use

$when

## Procedure

1. $step1
2. $step2
3. $step3

## Pitfalls

- $pitfall

## Verification

$verification
