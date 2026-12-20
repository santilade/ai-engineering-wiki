Question list for the first collaboration meeting between the AI Hub and the Dev team on the software factory. The goal is a shared picture of what exists, what is measured, and what must be built before the factory runs on real work.

Questions marked **(yours)** come from the first draft of the list, some reworded. Each group names the wiki pages behind it. Section 14 gives a short list of ten for a one-hour meeting.

## How to use this list

- Start with a demo: "Show us one run from ticket to pull request." Many answers come from the demo, and the gaps show without a direct question.
- Ask open questions first. Use the detailed ones only where the demo leaves a gap.
- Write down each "we do not know yet". Those answers are the backlog of the joint team, not a failure of the Dev team.
- Both positions are hypotheses until measured: "the factory saves time and reduces bugs" and "the small models are not good enough". Section 15 proposes a way to measure both.

## 1. Goal, status and timeline

- **(yours)** Where does the factory stand now, where do you want it to go, and on what timeline?
- **(yours)** What does "go live" mean in practice: which repositories, which task types, which teams?
- Which problem did you start from, and which problem does the factory solve today?
- What must be true before you call it a success? What result would make you stop or change direction?
- How much of your week goes to the factory now, and how much to product work?

Why: sources agree that no organization starts with a fully autonomous factory; autonomy is added step by step ([[Progressive Autonomy]]). The definition of the term also differs between sources, so "factory" must be defined for this project ([[Software Factory]]).

## 2. Anatomy of a run

- **(yours)** What is the anatomy of one loop or agent? Is it headless OpenCode? What starts it and what ends it?
- **(yours)** Which loops and agents exist today, and what does each one do?
- For each task: what triggers it, what does it read and write, what does it trigger next, where does a human come back in, and what stops duplicate work?
- What is the definition of "done" for a run? Is there a hard limit on steps, time or tokens?
- Does a run wait for a human, or does it end and a later human action starts a new run?
- Where does the state live between runs: files, the ticket, a database?
- Do parallel runs work on separate checkouts?

Why: the five questions per task are Matt Pocock's test for a complete factory design ([[Software Factory]]). End conditions and caps are the core of [[Loop Engineering]]. Separate checkouts are covered in [[Worktree Isolation]]. The harness is described in [[OpenCode]].

## 3. Intake and specification

- How does a request become a task that an agent can do? Who decides that a ticket is ready?
- What does the agent do when the ticket is unclear: ask, guess, or reject?
- Is there a written spec or plan before the implementation? Who approves it?
- How do you size the work so that one task fits in one agent context?

Why: the factory started from an intake loop, so this is its strongest part and a good place to start the discussion ([[Issue Triage]]). Agreement on behavior before the build lowers rework ([[Spec-Driven Development]], [[12-Factor Factories]]). Task size is covered in [[Tracer Bullets]].

## 4. Permissions, sandbox and security

- **(yours)** How do you manage agent permissions? Which tool calls run freely and which need approval?
- **(yours)** Does the agent run in a sandbox (Docker, micro VM)? What can it reach on the filesystem and on the network?
- Which credentials and secrets are on the VM? Can the agent read them?
- Does the agent read text from outside the team (tickets, emails, web pages)? Does the same run have access to private data and a way to send data out?
- Which actions cannot be undone (push to a protected branch, delete data, send a message)? Do those pause for a human?

Why: permissions are the action layer of the harness ([[Agent Permissions]]), and a sandbox holds whatever the model decides ([[Agent Sandboxing]]). An agent with private data, untrusted content and an external channel can be made to leak the data ([[Lethal Trifecta]], [[Prompt Injection]]). Irreversible actions are covered in [[One-Way and Two-Way Doors]].

## 5. Observability

- **(yours)** Do you record tool calls and model calls? Where can a person read the full trace of a run?
- When a run goes wrong, how long does it take to find out what the agent did and why?
- Does the agent record its decisions and the reasons for them?
- Does someone read traces on a schedule, or only after a failure?

Why: reading traces and grouping failures is the first step of evaluation ([[Error Analysis]]). An audit trail of unattended work is described in [[Decision Log]].

## 6. Validation and verification

- **(yours)** Which automatic checks run on agent output before the system uses it?
- How does the agent prove that its change works: test output, a run of the application, screenshots?
- Is the reviewer a different agent from the writer, with a clean context?
- What stops an agent from making a check pass without doing the task (edited tests, stubs)?
- Is there one fixed checklist that every change must clear?
- Which rules are enforced by code (lint, types, CI gates) and which only by the prompt?
- Can each stage stop the pipeline?

Why: [[Validation Engineering]] covers checks on one output; [[Agent Verification]] covers proof from the real artifact; [[Code Review Agents]] covers the independent reviewer; [[Reward Hacking]] covers gamed checks; [[Definition of Done]] covers the fixed checklist. Code-enforced rules hold where prompts do not ([[Deterministic Agent Guardrails]], [[Trust Ladder]]).

## 7. Knowledge, context and ontology

- **(yours)** How is the knowledge base structured? Who writes it and who keeps it current?
- **(yours)** Is there an ontology or a shared glossary, so that each business term has one meaning for every agent?
- What does the agent load at the start of every run, and what does it load only when needed?
- How do you keep the context small enough for the small models?
- What does the agent remember between runs, and who removes memory that is wrong?
- How are the skills organized? How do you know that a skill triggers when it should?

Why: [[Ontology Engineering]] and [[Ubiquitous Language]] cover shared meaning. [[Context Engineering]], [[Progressive Disclosure]] and [[Context Rot]] cover what goes into the window; performance drops as the input grows. [[Memory Engineering]] covers what stays between runs. [[Agent Skills]], [[Agent Instruction Files]] and [[Skill Evals]] cover skills.

## 8. Models and capacity

- Which models run on the H200s, and which model does each agent use?
- Which task types do the models complete well, and which do they fail? How do you know?
- If the same task runs ten times, how many runs pass?
- How many runs can work at the same time before the server saturates? What happens then: a queue, failures, timeouts?
- What is the GPU time and token count per merged pull request?
- Which other projects need the same GPUs, and who sets the priority?

Why: public benchmarks do not show how a model does on a team's own work ([[Factory Benchmarks]], [[Agent Benchmarks]]). One source that argues against factories limits that argument to frontier models and says the workflows stay valid for local models ([[Bitter Lesson]]), so structure matters more with small models, not less. The wiki has no source on capacity planning for self-hosted GPUs; those questions come from the saturation seen in the first tests.

## 9. Evidence and metrics

- How did you measure the time saved and the reduction in bugs? What was the baseline?
- What is the merge rate by task size? What is the revert and regression rate, compared with human work?
- How much human review time does one agent pull request need?
- How many human interactions does a run need from start to merge?
- Do you count pull requests, or what shipped and who uses it?

Why: almost no organization publishes incident rate or cost per pull request; the wiki lists what a new factory should measure from the first day ([[Factory Metrics]]). Vendor telemetry from 22,000 developers links higher AI adoption to more throughput and also to longer review time and more incidents per pull request; these are correlations ([[2026-12-06 Faros AI Engineering Report 2026]]).

## 10. Testing and benchmarking the factory

- **(yours)** How easy is it to test or benchmark a change: a different model, harness, tool or skill?
- Is there a fixed set of past tasks that can be replayed?
- Before a prompt or skill change goes in, how do you know it does not make other tasks worse?
- Who grades the results: a person, a model, or tests? If a model grades, who checks the grader?

Why: a factory benchmark replays the team's own past tasks while one thing changes, and compares cost and quality ([[Factory Benchmarks]]). Grading by a model needs calibration against people ([[LLM-as-Judge]], [[Evaluation Engineering]]).

## 11. Autonomy and human review

- Which triggers start work with no person involved?
- Who reviews each pull request? Can an agent merge?
- Is there a throttle (for example one ticket in ten) and a cap on retries before a human takes over?
- What is the plan to give the agents more autonomy, and what must each step prove first?
- Is the target assistance for a developer who stays in the loop, or automation that runs unattended?

Why: triggers without checks make a "slop cannon" ([[Forward Pressure and Back Pressure]], [[Software Factory]]). Throttles, retry caps and earned trust are in [[Progressive Autonomy]]. Review policies are in [[Human-in-the-Loop]] and [[Sampled Review]]. Automation must be more reliable than assistance ([[Assistance vs Automation]]).

## 12. Failure handling and code quality over time

- How do you detect an agent that repeats the same failing step?
- If an agent pull request causes an incident, who owns it?
- What keeps the code quality stable after six months of agent-written code?
- When an agent repeats a mistake, where does the fix go: the prompt, a skill, a lint rule, the architecture?
- Does someone review past sessions to find those lessons?

Why: stuck agents are covered in [[Doom Loop]]. Benchmark data shows that unattended models do not keep codebase quality over long tasks ([[SlopCodeBench]], [[AI Slop]]); one author reports that agent-built codebases start to struggle after 3 to 6 months, from experience, not measurement ([[2026-12-06 Why Software Factories Fail]]). Durable fixes are covered in [[Encode Lessons in Structure]], [[Trust Ladder]] and [[Retrospective Loop]].

## 13. Portability and ownership

- **(yours)** How portable is the factory to other teams? Which parts are general and which are specific to your team?
- Is the factory definition (agents, skills, workflows, configuration) in version control, so that a version can be tested and rolled back?
- Can the model or the harness be replaced without a rewrite?
- Who maintains the factory when you are on product work? Who is on call when it fails?
- Which parts should we build, and which should we buy or reuse?

Why: a factory defined in code can be versioned, tested and copied ([[Factory as Code]]). Warp separates product engineering (work put into the factory) from "factory engineering" (work on the factory itself: skills, context, model mix), done by a platform team or by general engineers ([[2026-11-30 Warp Factories Talk]]). This is one vendor's description, not an industry survey. Verification of a team's own code cannot be bought ([[12-Factor Factories]]).

## 14. Short list for a one-hour meeting

1. Show us one run from ticket to pull request.
2. What does "go live" mean: which repositories, which task types, who reviews?
3. What can the agent reach on the VM, and which actions pause for a human?
4. How does the agent prove that its change works, and who checks that proof?
5. Where can we read the trace of a run that went wrong?
6. How did you measure the time saved and the bug reduction, and against which baseline?
7. Which task types do the current models fail, and how many parallel runs can the server hold?
8. If we change the model or a skill, how do we know the result is better?
9. When an agent repeats a mistake, where does the fix go?
10. Who maintains the factory when you are on product work?

## 15. Proposed first joint work

Build a small benchmark from the Dev team's own past tickets (about 20 to 30, a mix of easy, medium and hard), replay it on the current setup, and record the pass rate, the cost and the GPU time per task.

- It uses the Dev team's knowledge of the real work and the AI Hub's knowledge of evaluation, so both sides contribute from the first day.
- It gives numbers for both open claims: the time saved, and the fit of the small models.
- It gives a capacity figure for the H200s before any go-live decision.
- Each later change (model, skill, harness) can be checked against the same set.

Source for the method: [[Factory Benchmarks]]; the curation advice is to start by hand with a representative set of small, medium and hard tasks ([[2026-11-30 Warp Factories Talk]]).
