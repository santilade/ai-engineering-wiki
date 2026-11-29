---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "CI code or test failures are read from the trace and fixed through the gate (one\
  \ CI-fix round); infra and the review job get one retry; infra failing twice, CI\
  \ config, release and deploy jobs, and any fix that changes the approved plan go\
  \ to the person"
---
# Which failed jobs the agent fixes

## Question

The push gate already runs the local checks, so which failed CI jobs (what only CI catches: other platforms, integration, build, the review job itself) does the agent fix, which does it retry, and which does it hand to the person (runners, deploys, infra)?

## Answer

Decided with the person, 2026-10-25.

- A quality or test job that fails in CI after a green gate: the agent
  reads the job trace. A code or test failure (assertion, import, type, a
  lint the local run missed, an integration test) is fixed, run through the
  push gate and pushed; it counts as a CI-fix round. An infra failure
  (runner, network, cache, unreachable service, timeout) is retried once.
- The review job failing or skipped: gate-skipped, the agent re-requests
  the bot and retries the job; crashed or timed out, it retries once. Still
  failing, it hands over with the trace. These do not count as CI-fix
  rounds.
- Handed to the person, never touched:
  - infra failures that a retry did not clear;
  - fixes that need CI config (`.gitlab-ci.yml`, the review component pin,
    runner settings): the agent proposes the change in its report;
  - release and deploy jobs, which are outside the MR loop;
  - any fix that changes the approved plan (its scope, decisions or
    acceptance criteria): that needs the person's approval of the plan.
- A test that passes on retry is not handed over; the agent names it in
  its report as flaky.
