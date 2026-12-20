# Inside the software factory, from task to review

- URL: https://factory.ai/articles/what-is-a-software-factory
- Author / org: Factory
- Published: 2026-07-18
- Fetched: 2026-12-06

## Full text

[All articles](/articles)

Software Factory

# Inside the software factory, from task to review

July 18, 2026 - 5 minute read

A software factory is a managed model for producing software with repeatable inputs, standardized tooling, measurable output, and enough retained context to reconstruct how a change was made. Factory implements an agent-native version with software development agents called Droids. A useful implementation connects their work to reproducible environments, tests, review, release controls, and production feedback.

In this entry

[Factory Missions](https://docs.factory.com/missions/overview) organizes multi-feature work into a plan, milestones, and validation. Its Mission Control view shows the feature list, worker progress, and validation output together.

 [image: Mission Control showing a running mission with feature list, progress log, and validation output]

## Follow one task through the software factory

Consider an application whose password-reset link sometimes expires before a user opens it. “Fix password reset” leaves the intended behavior unclear. A useful request identifies the failing environment, gives reproduction steps, states the intended expiry rule, and names the checks that must remain green.

Keep credentials and real customer records out of the example.

- Write down the current behavior, intended behavior, compatibility constraints, and test command.
- Give Droid the scoped task and a working environment with only the required access.
- Review the patch and run the relevant tests against that revision, including the original failure.
- Keep the existing approval and release controls in place. Record the corrections needed before approval.
- Turn a recurring mistake into a maintained instruction or enforced test before attempting more work.

For a bounded fix, start a normal Droid session in the repository. Ask Droid to trace token creation, expiry comparison, and link handling before editing. The resulting investigation should identify the owning code and existing tests, rather than infer the cause from a symptom.

If the repair also requires an API change, client updates, and an email-template migration, use Missions to organize that multi-feature work. Start a new Mission with `/missions`. Agree on features, milestones, and acceptance criteria before approving execution. Each milestone needs a check of the integrated result, not just the individual patches.

An acceptance condition could require a newly issued reset link to work throughout its intended lifetime, an expired link to fail, and a used link to fail on reuse. These are example requirements, not claims about an existing Factory application. Add cases for the clock and token boundaries relevant to the actual system.

Preserve the investigation, starting revision, commands, and patch with the review. The [architecture guide](https://factory.com/articles/what-is-a-software-factory-architecture) explains how those records connect intake, execution, validation, and release.

## Validate the behavior, not just the patch

A unit test can confirm an expiry comparison while the browser still opens the wrong route. Test the path the user takes. For password reset, that includes requesting a link, opening it, setting a new password, signing in, and attempting to reuse the old link.

Factory's [Automated QA](https://docs.factory.com/automations/automated-qa) adds application-level checks with visual evidence. Run `/install-qa` to configure the project-specific skill, then `/qa` to exercise the affected flows. The setup needs the actual environment, roles, safe test accounts, and cleanup constraints. A generated test plan cannot supply missing access or a working application.

The official QA overview explains the application-testing workflow.

For the repair, require evidence for both success and failure paths. Record which revision and environment the test exercised. A screenshot of a successful form submission is insufficient if the expired-link or replay case never ran. Keep deterministic tests in CI so the discovered behavior remains covered after the session ends.

The published QA report below shows how findings and evidence can sit beside code review. It is an existing product example, not a test result for the hypothetical password-reset change.

 [image: QA report posted as a PR comment showing test results table with pass/fail status and evidence links]

Factory's Missions documentation states the prerequisite directly.

Your codebase needs an automated, scriptable way to exercise the app the way a user would.

That requirement affects rollout. If workers cannot start the app, seed safe data, or reach a dependency, repair the environment before increasing task volume. Treat an unexercised path as unverified, even when the rest of the checks pass.

## Implementation resources

Use the resource that matches the next decision or setup task. These references complement the worked example rather than repeat it.

- [Planning and validation](https://docs.factory.com/missions/planning) explains how to define features, milestones, and acceptance criteria before execution.
- [Agent Readiness](https://factory.com/articles/measuring-agent-readiness) helps identify repository conditions that block reliable execution.
- [Automated QA walkthrough](https://factory.com/news/automated-qa) explains setup, local sessions, and how the published PR evidence is produced.

## Deployment responsibilities

Execution placement, model inference, session storage, and the control plane are separate decisions. Check each against the data and services the task needs. Keeping a sandbox in a customer network does not establish that every other part of the system runs there.

Factory's [deployment documentation](https://docs.factory.com/enterprise/network-and-deployment) describes the current split. Factory Private puts Droid sandbox execution in the customer's VPC through OpenCompute, while the control plane remains Factory-hosted by default. Inference and session storage depend on the selected routes and settings. A requirement that prohibits a Factory-hosted control plane needs a Custom Deployment discussion.

[Blackstone's case study](https://factory.com/case-studies/blackstone) shows how one firm weighed these decisions. John Stecher, Blackstone's CTO, said it was critical that agents ran inside the firm's data center, under its control and observation, without limiting its choice of models.

[Watch on YouTube](https://www.youtube.com/watch?v=gVhtnd-38-E)

The customer operates OpenCompute upgrades, monitoring, capacity, and cost. Factory Private is currently in Private Preview.

Verify availability and the actual data paths before treating Factory Private as a production dependency.

For the password-reset example, the useful result is a reviewed change with evidence for expiry, successful use, and rejected reuse. If the next change requires the same investigation, improve the retained instructions or tests. Feedback is valuable when it changes how subsequent work is done.

## Evidence and limits

Retain enough information to explain a shipped change. Start with the task, starting revision, environment definition, relevant configuration, commands, test results, patch, and review decision. Preserve the model configuration where it affects investigation or reproduction.

Administrative audit events and session evidence answer different questions. Factory's [audit and monitoring documentation](https://docs.factory.com/enterprise/compliance-audit-and-monitoring) separates audit events, telemetry, and session records. An OpenTelemetry export alone does not establish that a shipped change can be reconstructed. Running the same prompt again also need not produce the same patch.

Choose measures that expose correction work. Compare time spent preparing a patch with time spent repairing it and reviewing it. Track recurring setup failures and regressions against the tasks that produced them. Counting completed sessions without examining their output can hide a validation bottleneck.

Published customer accounts illustrate particular workflows. [Chainguard](https://factory.com/case-studies/chainguard) describes a two-week Droid session spanning six repositories and building 80 packages. Its example makes retained context concrete because earlier package decisions remain relevant to later builds. [Groq](https://factory.com/case-studies/groq) describes using Droid with Kimi K2 on Groq for work on `groq/openbench`, including new-model launches.

These are customer-reported accounts, not a controlled estimate of what another team will achieve. Use them to identify a workflow worth evaluating, then collect evidence in the repository and environment where the tool will run.

## Where software factories came from

The term predates coding agents. Robert Bemer wrote about a software factory at General Electric in the late 1960s, as the [IEEE Computer Society's record](https://history.computer.org/pioneers/bemer.html) documents. Hitachi opened its Software Works in 1969. Michael Cusumano's book [Japan's Software Factories](https://academic.oup.com/book/52424/chapter/421359987) examines how Japanese firms organized software production around reusable methods and tools.

Factory's [software factory announcement](https://factory.com/news/software-factory) extends that delivery model into a continuous feedback loop. Bug reports, conversations, customer feedback, and requirements become planned changes. Those changes are built, tested, reviewed, secured, and shipped. Monitoring supplies the next signals.

The distinction matters when evaluating a tool. Producing a patch covers one part of delivery. The surrounding system must still decide whether the change fixes the reported behavior, remains compatible with callers, and is safe to release.

Factory names model independence, sovereign intelligence, and continual learning as requirements for its implementation. Those terms concern model choice, control over accumulated knowledge, and feedback that improves subsequent work. They do not remove the need to configure access or verify deployment boundaries.

## Frequently asked questions

### What is a software factory?

A software factory is a managed model for producing software with repeatable inputs, standardized tooling, measurable output, and enough retained context to reconstruct how a change was made.

### Where does the term software factory come from?

The idea predates coding agents by decades. Robert Bemer was writing about a software factory at General Electric in the late 1960s, and Hitachi opened its Software Works in 1969.

### What does Factory add to the software factory idea?

Factory's published framing extends delivery into a continuous feedback loop where bug reports, conversations, customer feedback, and requirements become planned changes that are built, tested, reviewed, secured, and shipped. It names model independence, sovereign intelligence, and continual learning as requirements.

### What is the software factory pattern?

It is the recurring path a change takes through a software factory. A request is scoped, connected to the relevant code, planned, and implemented. Tests, review, and release controls decide whether it ships, and production monitoring supplies the next request.

### Is Factory the same thing as a software factory?

No. Software factory names the concept. Factory is the company and product that implements an agent-native version using software development agents called Droids.

## Related articles

-

### [COBOL modernization with golden files and Droids](/articles/cobol-modernization-deterministic)

COBOL modernization works when every step is checked by something deterministic. Compile with GnuCOBOL, inventory with a real parser, capture golden files from batch inputs, and let Droids handle the residue that translation tools leave behind.

-

### [Recursive self-improvement needs a better measure](/articles/recursive-self-improvement-matan-interview)

Matan Grinberg discusses recursive self-improvement and AI adoption with Sabrina Halper. Separate model improvement, engineering feedback, token spending, and useful outcomes.

-

### [OpenAI dots, Factory, and other agents compared](/articles/openai-dots-vs-factory)

Compare OpenAI dots, Factory, and personal agents like Claude Duet, Grok Bot, and Meta Muse on coding, cloud computers, background work, models, and approvals.

[Browse all articles](/articles)

## Talk with Factory

Discuss your team’s software development, privacy, or deployment requirements.

Contact us
