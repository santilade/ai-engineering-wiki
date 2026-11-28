---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/pstack/docs/guide/README]]", "[[raw/software-factories/repos/pstack/docs/guide/01-setup]]", "[[raw/software-factories/repos/pstack/docs/guide/02-poteto-mode]]", "[[raw/software-factories/repos/pstack/docs/guide/03-understand]]", "[[raw/software-factories/repos/pstack/docs/guide/04-design]]", "[[raw/software-factories/repos/pstack/docs/guide/05-build-and-clean]]", "[[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship]]", "[[raw/software-factories/repos/pstack/docs/guide/07-overnight]]", "[[raw/software-factories/repos/pstack/docs/guide/08-principles]]", "[[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours]]", "[[raw/software-factories/repos/pstack/docs/guide/10-recipes-and-pitfalls]]", "[[raw/software-factories/repos/pstack/docs/harness/claude-code]]", "[[raw/software-factories/repos/pstack/agents/poteto-agent]]", "[[raw/software-factories/repos/pstack/agents/comment-sicko]]", "[[raw/software-factories/repos/pstack/automations/benny/README]]", "[[raw/software-factories/repos/pstack/automations/benny/FOR_AGENTS]]", "[[raw/software-factories/repos/pstack/automations/benny/skills/triage-issue-reports/SKILL]]", "[[raw/software-factories/repos/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL]]", "[[raw/software-factories/repos/pstack/automations/benny/skills/setup-benny/SKILL]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/worker]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/bug-fix]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/feature]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/refactoring]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/perf-issue]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/hillclimb]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/prototype]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/investigation]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/multi-phase-plan]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/opening-a-pr]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/babysit]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/shipping]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autonomous-run]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autopilot-full]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autopilot-stack]]", "[[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/eval]]", "[[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]]", "[[raw/software-factories/repos/pstack/skills/arena/SKILL]]", "[[raw/software-factories/repos/pstack/skills/swarm/SKILL]]", "[[raw/software-factories/repos/pstack/skills/interrogate/SKILL]]", "[[raw/software-factories/repos/pstack/skills/architect/SKILL]]", "[[raw/software-factories/repos/pstack/skills/figure-it-out/SKILL]]", "[[raw/software-factories/repos/pstack/skills/blast-radius/SKILL]]", "[[raw/software-factories/repos/pstack/skills/no-comments/SKILL]]", "[[raw/software-factories/repos/pstack/skills/benchmark-checklist/SKILL]]", "[[raw/software-factories/repos/pstack/skills/create-verification-skill/SKILL]]", "[[raw/software-factories/repos/pstack/skills/maintain-verification-skill/SKILL]]", "[[raw/software-factories/repos/pstack/skills/create-formal-verification-skill/SKILL]]", "[[raw/software-factories/repos/pstack/skills/maintain-formal-verification-skill/SKILL]]", "[[raw/software-factories/repos/pstack/skills/show-me-your-work/SKILL]]", "[[raw/software-factories/repos/pstack/skills/correct/SKILL]]", "[[raw/software-factories/repos/pstack/skills/reflect/SKILL]]", "[[raw/software-factories/repos/pstack/skills/principle-build-the-lever/SKILL]]", "[[raw/software-factories/repos/pstack/skills/principle-never-block-on-the-human/SKILL]]", "[[raw/software-factories/repos/pstack/skills/principle-separate-before-serializing-shared-state/SKILL]]"]
related: ["[[pstack]]", "[[poteto]]", "[[Cursor]]", "[[Claude Code]]", "[[Benny]]", "[[Agent Skills]]", "[[Software Factory]]", "[[Agent Loop]]", "[[Code Review Agents]]", "[[Context Engineering]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[Decision Log]]", "[[Harness Engineering]]", "[[Progressive Autonomy]]", "[[Retrospective Loop]]", "[[Skill Evals]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]"]
tags: [software-factories, agent-skills, coding-agents, verification, multi-agent-orchestration]
---
Snapshot of [[pstack]], [[poteto]]'s plugin of 59 agent skills, 2 subagents and a dormant automation pack for [[Cursor]] (with a [[Claude Code]] adapter), taken at commit b7b93c3 of github.com/cursor/plugins/tree/main/pstack, dated 2026-11-26 ([[raw/software-factories/repos/SNAPSHOT]]). Its thesis: go deep first, so one agent can be trusted to write verified code, which then makes "fearless parallelism" across many agents and models safe ([[raw/software-factories/repos/pstack/README]]).

## Summary

pstack is one entry skill, `/poteto-mode`, that matches a task to one of 22 playbooks and calls the other skills as steps need them. The other skills fall into four groups: understanding (`/how`, `/why`, `/teach`, `/recall`), design and review (`/architect`, `/arena`, `/swarm`, `/interrogate`), verification (project-local verify skills, formal verification, `/benchmark-checklist`), and self-improvement (`/reflect`, `/correct`, `/automate-me`). Behind them are 24 one-rule principle skills ([[raw/software-factories/repos/pstack/README]]). A 10-page guide teaches the habit: give a goal and a done check, let the playbook demand evidence, and then run loops overnight only when the agent can verify its own work ([[raw/software-factories/repos/pstack/docs/guide/README]]).

## Key Points

### Philosophy

> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- Author: poteto, who has worked on "millions of lines of code at Meta, Netflix, and Cursor" and is on the React core team, working on React Compiler. The README does not give a real name ([[raw/software-factories/repos/pstack/README#pstack]]).

- Go deep first: "throughput without quality" is rejected. The goal is to write less code of higher quality, not to maximize lines of code ([[raw/software-factories/repos/pstack/README#pstack]]).
- Fearless parallelism: when one agent can be trusted to write good, verifiable code, you can run many agents in parallel with confidence, each started with `poteto-mode` ([[raw/software-factories/repos/pstack/README#pstack]]).
- Multi-model: "every frontier model has its strengths and weaknesses". Many skills use multi-model workflows. Review and design panels run one seat each on Fable 5.2, Opus 5.5 and Gemini 4 Neon by default ([[raw/software-factories/repos/pstack/README#get started]], [[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Subagents]]).
- No planning skill, on purpose: Cursor's plan mode is enough, and poteto says "i don't believe in planning. the best spec is code." A plan comes only after prototypes settle the design ([[raw/software-factories/repos/pstack/README]], [[raw/software-factories/repos/pstack/docs/guide/04-design#Plan after the design settles]]).
- This is nuance, not a contradiction: there is no up-front planning skill, but when you want a plan `/poteto-mode` covers it, though "it's not a default"; the Multi-phase plan playbook and `/figure-it-out` write plans once prototypes have settled the design ([[raw/software-factories/repos/pstack/README]], [[raw/software-factories/repos/pstack/docs/guide/04-design#Plan after the design settles]], [[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/multi-phase-plan]]). The vault owner confirmed this reading (2026-11-28).
- The guide's core advice: stop micromanaging. Give a goal and a way to check it, not a list of skills. Writing out a skill sequence by hand is a named pitfall, because it reorders or drops steps the playbook keeps ([[raw/software-factories/repos/pstack/docs/guide/README]], [[raw/software-factories/repos/pstack/docs/guide/02-poteto-mode]]).
- A prompt carries up to five things: the goal, a done check that can pass or fail, the proof to show, what you already know, and real constraints ("repro first", "don't change any code yet"). Leave out the "how" and your own theory of the cause, because a stated guess narrows the search ([[raw/software-factories/repos/pstack/docs/guide/02-poteto-mode#What goes in a prompt]]).
- Verification is the slowest step because it usually waits on a human. An agent that can check its own work keeps going until the check passes. Without that, more agents only produce more unchecked work ([[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship]], [[raw/software-factories/repos/pstack/docs/guide/01-setup]]).
- "Start smaller than you think": prompt plainly, watch where agents fail, and add a skill or check only when the same failure shows up twice ([[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours]]).

### Install and model roles

- Install in Cursor with `/add-plugin pstack`. In Claude Code: `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. Claude Code installs a generated copy from `harness/pstack/`, rebuilt by `node scripts/generate-pstack-harness-trees.mjs`; CI fails while the copy is stale ([[raw/software-factories/repos/pstack/README#install]]).
- `/setup-pstack` detects the models the session can pass to a subagent, asks for a budget (`large` = xhigh, `medium` = high, `small` = medium reasoning), and writes an always-applied rule `~/.cursor/rules/pstack-models.mdc` with one line per role. Roles: `feature, refactoring`, `bug-fix`, `perf-issue`, `hillclimb`, `judgment and prose`, `arena runners`, `arena cross-judge pool`, `swarm workers`, `interrogate reviewers` ([[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]]).
- Defaults: code, prose and judgment on `claude-opus-5-5-xhigh-fast`; trivial edits and all verification on `claude-opus-5-5-high-fast`; no role above xhigh. Fable 5.2 runs outside a panel only when the user names it or after two Opus 5.5 runs of the same brief fail ("difficulty alone never qualifies") ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Subagents]]).
- `auto` or `inherit-parent` as a role value means the subagent inherits the parent chat model. A panel list's length sets the panel size ([[raw/software-factories/repos/pstack/docs/guide/01-setup#Pick your models]]).
- Setup then offers, once each, to generate a project verification skill and a formal verification skill ([[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]]).
- Cost control: a smaller budget, cheaper code-role models under a strong main chat, shorter panels, and no `/poteto-mode` for small obvious edits ([[raw/software-factories/repos/pstack/docs/guide/01-setup#Keep the cost in check]]).

### poteto-mode router

- On a task, `/poteto-mode` reads its inline principles index, matches a playbook, copies the playbook's steps verbatim into the todo list, routes to other skills as steps fire, and writes unslopped replies. Large, cross-cutting, unattended or unmatched work goes to `/figure-it-out` ([[raw/software-factories/repos/pstack/README]], [[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Playbooks]]).
- Non-negotiables: restate the goal and the smallest change first; name the data shape before code; boundary-crossing code goes to `architect`, fan-out to `swarm`, bakeoffs to `arena`, contested designs to `interrogate`; prose goes through `unslop`; `/deslop` before commit and `no-comments` before review; measured numbers go through `benchmark-checklist`; long work keeps a decision log ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Non-negotiables]]).
- Each reply must name each principle that shaped a decision and the choice it changed. Citing a principle with no changed decision means it was named, not applied ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Non-negotiables]], [[raw/software-factories/repos/pstack/docs/guide/08-principles]]).
- Autonomy: reversible work and external actions such as chat posts and ticket updates proceed without asking. Pause only for irreversible writes: force-push to shared branches, deploys, data deletion, customer messages. "No is an acceptable answer": candor over sycophancy ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Autonomy]]).
- Every agent kickoff starts with `Read <path>/worker.md before anything else.` `worker.md` carries the operator's rules to agents that cannot load slash skills: the kickoff bar is the whole bar, never show a person a question, PRs open ready (not draft), title `type(scope): subject`, body at most 40 lines under fixed headings ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Non-negotiables]], [[raw/software-factories/repos/pstack/skills/poteto-mode/worker]]).
- Fresh subagents by default: a fix round or retry goes to a new agent with the original brief and the prior report. Resume only when the work needs state that is costly to move. "You own every subagent's work" ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL#Subagents]]).
- Saying "new task" tells `/poteto-mode` to re-match a playbook instead of treating the request as the next step of the prior one ([[raw/software-factories/repos/pstack/docs/guide/02-poteto-mode]]). Parallel local agents should each get their own worktree, or run as cloud subagents with their own VM and branch ([[raw/software-factories/repos/pstack/docs/guide/02-poteto-mode#Give parallel work its own machine]]).
- In Cursor, Option/Alt+Enter makes `/poteto-mode` a Custom Mode that stays in context every turn. It pairs with Cursor's `/loop` for runs of many hours ([[raw/software-factories/repos/pstack/README]]).

### The 22 playbooks

- Investigation, Bug fix, Perf issue, Hillclimb, Runtime forensics, Trace forensics, Feature, Refactoring, Prototype, Visual parity, Authoring a skill, Eval, Babysit, Shipping, Autonomous run, Autopilot-full, Autopilot-stack, Session pickup, Pause safely, Multi-phase plan, Worktree cleanup, Opening a PR (run at the end of every other playbook) ([[raw/software-factories/repos/pstack/README]]).
- Bug fix: reproduce it yourself through the control skill, binary-search the cause with runtime evidence, `architect` if the fix crosses a function boundary, verify on the same surface, and commit the failing repro before the fix. "Belt-and-suspenders that 'might help' is a hypothesis, not a fix" ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/bug-fix]]).
- Feature: trace, `architect`, write a four-item throughput checkpoint (blocking first steps, independent workstreams, shared mutable state, smallest safe decomposition), delegate with a named data shape. When several shapes are valid, delegation via `arena` is mandatory, for review separation ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/feature]]).
- Refactoring: pin behavior first with a characterization test or equivalence harness ("type check and lint are not a pin"), subtract before adding, migrate callers and delete the old API in one wave, and revert the change if it does not lower reader load ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/refactoring]]).
- Perf issue tries seven "performance mantras" cheapest first: don't do it, don't do it again, do it less, later, when they're not looking, concurrently, cheaper ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/perf-issue]]). Hillclimb loops one hypothesis per iteration against a frozen, vetted harness, keeps or reverts each change, makes one commit per accepted win, and pairs the target with a floor on attempts so a lucky early win cannot end the run ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/hillclimb]]).
- Prototype inverts the quality bar: throwaway code in a scratch dir, variants behind one switcher, a decision as output. It settles any fork that running something can answer, so the agent does not ask the user ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/prototype]], [[raw/software-factories/repos/pstack/docs/guide/04-design#Prototype instead of debating]]).
- Multi-phase plan: the plan is the deliverable, never implemented by the playbook. It holds a PR dependency graph and one section per PR with unit, live and perf verification boxes. "Tests alone are not sufficient verification" ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/multi-phase-plan]]).
- Eval tests a skill change blind: no words like "eval", "candidate" or "benchmark" anywhere a candidate sees, organic prompts, candidates unaware of each other, one judge on another model family, and chain-following graded from transcripts (which files were read), not self-report. This guards against the observer effect ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/eval]], [[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours#Test a skill change blind]]).

### Workflow from understanding to shipping

- Understand: a read-only Investigation ("don't change any code yet"); `/how` (one read-only subagent explains a subsystem for a senior engineer); `/why` (answers from commits and PR discussions, not the code, and marks inferences); `/teach` (how + why, built up diagram by diagram); `/recall` (rebuilds context from your own chat history plus the shared record) ([[raw/software-factories/repos/pstack/docs/guide/03-understand]]).
- Design ladder: a small finished change gets `/interrogate` alone; boundary-crossing work gets `/architect`; a standalone decision gets `/arena`; coverage or races get `/swarm`; runnable questions get prototypes; a contested, expensive-to-reverse design gets `/architect` then `/interrogate`; multi-PR work gets a plan after the design settles ([[raw/software-factories/repos/pstack/docs/guide/04-design]]).
- For shared code, write the README or tutorial first, so the caller's view sets the target ([[raw/software-factories/repos/pstack/docs/guide/04-design]]).
- Build and clean: `/deslop` (from `cursor-team-kit`) cleans code, `/unslop` cleans prose, `/no-comments` hands comments to a reviewer who did not write them ([[raw/software-factories/repos/pstack/docs/guide/05-build-and-clean#Clean before you commit]]).
- Verify: state the finish condition up front, match the check to the change (CLI runs the real command, UI walks the flow, storage reads back the value), and ask for proof as an artifact. "Inconclusive" is not a pass ([[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship#State the finish condition up front]]).
- Ship: Opening a PR rebases into small ordered commits with a one-minute briefing body (`Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`). Babysit drives a PR to merge-ready (conflicts, then threads, then CI) and never merges or force-pushes. Shipping verifies each PR with a fresh agent that did not write it, then lands only the contiguous verified run from the bottom of the stack ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/opening-a-pr]], [[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/babysit]], [[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/shipping]]).
- Shipping checks that a verdict still describes the code by comparing `git patch-id` at the verdict SHA with the current head. Green CI and an approving bot review are not verdicts, because neither runs the change as a user would ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/shipping]]).

### Review and verification skills

- `/arena`: N candidates on the same brief, each in its own worktree; a read-only judge from a different vendor (Fable counts as Claude) scores against a 3-6 criterion rubric; the coordinator reads every candidate, picks the base a maintainer can extend most easily, and grafts one or two ideas from the losers by hand. Wild divergence means the frame was under-specified ([[raw/software-factories/repos/pstack/skills/arena/SKILL]]).
- `/swarm`: N workers across slices or declared race arms (`first pass`, `rank all`, `best-of`), each reporting `PASS`, `ISSUES` or `BLOCKED` with evidence and exact SHAs; a gap never counts as a pass ([[raw/software-factories/repos/pstack/skills/swarm/SKILL]]).
- `/interrogate`: adversaries on the configured models try to break a change; a finding survives only when rerunning its command shows a failure that breaks the stated intent. The report keeps all verified findings, lists what each adversary dropped, and applies nothing ([[raw/software-factories/repos/pstack/skills/interrogate/SKILL]]).
- `/blast-radius` grades each safety claim on a five-step ladder (you said so, pointed at the line, showed the bad case can't happen, ran it, reproduced it in the app) and proves the "one fact it's safe because of" by running real code ([[raw/software-factories/repos/pstack/skills/blast-radius/SKILL]]).
- `/benchmark-checklist` asks seven questions of a measured number: why not double, was it tuned, did it break physical limits, did it error, does it reproduce over alternating runs, does it matter end to end, did the work happen inside the timed region ([[raw/software-factories/repos/pstack/skills/benchmark-checklist/SKILL]]).
- `/create-verification-skill` interviews the repo, not the user, and writes `.cursor/skills/verify-<app>/` with Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections plus a feature map (one file per user-facing feature). It must prove itself once end to end before handoff, and evidence must survive cleanup ([[raw/software-factories/repos/pstack/skills/create-verification-skill/SKILL]]).
- `/maintain-verification-skill` runs one read-only source reader per feature in parallel, then one live pass over every feature, and ends `clean`, `changed` (one PR, confined to the skill's own directory) or `blocked`. It never edits product code; a product regression is reported, not hidden by a doc edit ([[raw/software-factories/repos/pstack/skills/maintain-verification-skill/SKILL]]).
- `/create-formal-verification-skill` picks the strongest target (a promise where a break harms users and tests rarely reach), lets the question pick the tool (TLA+ by default for event-order questions), shows each property failing on a broken variant, and records covered code plus a sync commit so `/maintain-formal-verification-skill` can detect drift ([[raw/software-factories/repos/pstack/skills/create-formal-verification-skill/SKILL]], [[raw/software-factories/repos/pstack/skills/maintain-formal-verification-skill/SKILL]]).
- The guide calls the verification skill the item that "pays off the most", and asks teams to commit it and grow it into a small control CLI for agents: few composable commands, `--dry-run`, JSON output, error messages that say what to do ([[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship#Create a project verification skill]]).

### Overnight runs and loops

- Earn trust before the loop: do the task once by hand, give the agent your own tools and signals, make every stage able to prove its work and stop the line, and turn repeated failures into tools ([[raw/software-factories/repos/pstack/docs/guide/07-overnight#Earn the trust before the loop]]).
- The overnight contract: goal, a "done means" predicate, a fresh worktree, pre-granted permissions ("don't ask me before committing"), `/loop until done`, and an escape hatch to stop and write up a real dead end ([[raw/software-factories/repos/pstack/docs/guide/07-overnight#The overnight contract]]).
- Each loop iteration: check the finish condition, make the smallest justified change, verify on the real artifact, commit or discard, log one decision row. A plateau means pivot, and the predicate never relaxes ([[raw/software-factories/repos/pstack/docs/guide/07-overnight#What the loop does all night]], [[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autonomous-run]]).
- `/show-me-your-work` keeps an append-only TSV (`ts`, `phase`, `decision`, `why`, `evidence`, `result`), audits it against the transcript, and has a model from another vendor review the trail; every reply ends with an "Attention" section naming the reviewer model ([[raw/software-factories/repos/pstack/skills/show-me-your-work/SKILL]]).
- Autopilot-full runs a queue of independent PRs: one owner agent per PR from build to merge, a swarm of fresh verifiers at the code-ready head, a single verifier for later rebases or small fixes, and no owner merging on its own verdict. Gate loosening needs the root's countersign. An hourly `/loop` audit probes every agent by side effects and replaces stuck ones. Autopilot-stack is the same without the merge ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autopilot-full]], [[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autopilot-stack]]).
- At larger scale, a Cursor Project gives one coordinator agent that writes no code and directs cloud subagents, each reading `worker.md` first ([[raw/software-factories/repos/pstack/docs/guide/07-overnight#Run many projects in parallel]]).
- Automated maintenance as staged pipeline: triage, reproduce, fix, verify. Two rules: every stage can stop the line, and every stage hands over evidence ([[raw/software-factories/repos/pstack/docs/guide/07-overnight#Let loops start themselves]]).

### Self-improvement

- `/correct` assumes "every contributor is an agent" and fixes each repeated mistake class (counted after two occurrences) at the highest level that works: architecture, then types or a lint whose error names the fix, then a test, and docs last, because "nothing fails when an agent skips them". Each new check must fail on a real past mistake ([[raw/software-factories/repos/pstack/skills/correct/SKILL]], [[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours]]).
- `/reflect` mines one transcript for lessons that will hold in six months, sorts them into Accepted, Rejected and Backlog, and waits for approval; enforceable rules go to the backlog, not into prose ([[raw/software-factories/repos/pstack/skills/reflect/SKILL]]).
- `/automate-me` mines your own transcripts and drafts a personal `<name>-mode` skill that routes through pstack ([[raw/software-factories/repos/pstack/README#make it yours]]).
- Do not edit a skill mid-task; fix it in its own PR, and eval the change ([[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours]]).

### Agents

- `poteto-agent`: the delegate subagent for code-writing and helper tasks during a `/poteto-mode` run. It reads `poteto-mode`'s SKILL.md in full first; substituting a general-purpose agent "skips that read and drifts". Default model `claude-opus-5-5-xhigh-fast`. It is not the runner of the playbook ([[raw/software-factories/repos/pstack/agents/poteto-agent]], [[raw/software-factories/repos/pstack/README]]).
- Comment Sicko: a read-only, deliberately "deranged" comment reviewer, invoked through `/no-comments`. Its keep list: license headers, public API doc comments, `prettier-ignore`, issue or RFC links, and behavior forced by an external dependency. Surprises in our own code get a `MUST KILL` flag for a refactor instead of a comment ([[raw/software-factories/repos/pstack/agents/comment-sicko]]).

### Benny automations

- Benny is a dormant, Cursor-only automation pack for Slack issue reports, not registered as slash skills. Setup copies it into the target repo at `.cursor/automations/benny/` and enables pstack in `.cursor/settings.json` for shared skills (`why`, `tdd`, `unslop`, principles) ([[raw/software-factories/repos/pstack/automations/benny/README]], [[raw/software-factories/repos/pstack/automations/benny/FOR_AGENTS]]).
- Automation 1 triages each top-level report (bug or performance, feature request, question, reroute), dedupes against the tracker, creates a ticket only for a clear new bug, and posts exactly one thread reply ending `[benny:bug]`, `[benny:performance]` or `[benny:other]` ([[raw/software-factories/repos/pstack/automations/benny/skills/triage-issue-reports/SKILL]]).
- Automation 2 waits for the triage marker, reproduces the exact symptom twice through the real UI with screenshots and video, verifies an existing PR instead of competing with it, and opens a draft PR only after before-and-after proof. "No confirmed repro means no authored fix" ([[raw/software-factories/repos/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL]]).
- Safety rules: source channel and thread coordinates are frozen; never a root message; the coordinator is the only Slack poster and subagents get no Slack credentials; fail closed on missing config; draft PRs only, no merge or deploy ([[raw/software-factories/repos/pstack/automations/benny/FOR_AGENTS]]).

### Claude Code adapter

- Skills use Cursor names; the adapter maps them. `Task` becomes `Agent`, `AskQuestion` becomes `AskUserQuestion`, and another pstack skill is run by reading its SKILL.md, because the `Skill` tool refuses most pstack skills. Commands take a `pstack:` prefix, e.g. `/pstack:poteto-mode` ([[raw/software-factories/repos/pstack/docs/harness/claude-code#Tools]], [[raw/software-factories/repos/pstack/README#install]]).
- Subagent fields: `readonly: true` maps to `Explore` (the brief must still say "do not edit files"), `environment: "cloud"` maps to `isolation: "worktree"`, `resume` becomes a new agent with the earlier result in its brief ([[raw/software-factories/repos/pstack/docs/harness/claude-code#Subagent fields]]).
- Models: `claude-opus-5-5-xhigh` becomes `model: "opus"`, `effort: "xhigh"`; Gemini and other non-Claude slugs are omitted (session model) and the agent says so. The model rule lives at `~/.claude/rules/pstack-models.md`, which Claude Code loads into every new session ([[raw/software-factories/repos/pstack/docs/harness/claude-code#Models]], [[raw/software-factories/repos/pstack/docs/harness/claude-code#setup-pstack]]).
- Paths: `.cursor/skills/` becomes `.claude/skills/`; always-applied `.mdc` rules become `CLAUDE.md` (or `AGENTS.md`); transcripts are read from `~/.claude/projects/<slug>/<session>.jsonl` ([[raw/software-factories/repos/pstack/docs/harness/claude-code#Paths]]).
- Cursor Automations, Bugbot, Cursor cloud agents and the built-in PR tool do not exist in Claude Code. A step that needs one is skipped with the line `Skipped in Claude Code: <step>. <reason>.`; PR creation uses `gh pr create` ([[raw/software-factories/repos/pstack/docs/harness/claude-code#Cursor-only features]]).

### Not shipped here

- `/deslop`, `control-cli` (CLIs and TUIs) and `control-ui` (browser, Electron, web) ship in Cursor's `cursor-team-kit` plugin. `/create-skill` and `/autopilot` are Cursor built-ins ([[raw/software-factories/repos/pstack/README#not shipped here]]).

## Skills

pstack has 59 skills: 35 working skills and 24 principle skills ([[raw/software-factories/repos/pstack/README#skills]], [[raw/software-factories/repos/pstack/README#principles]]).

Nearly every pstack skill sets `disable-model-invocation: true` in its frontmatter, so it runs only when typed or routed by another skill ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]], [[raw/software-factories/repos/pstack/skills/arena/SKILL]]). Build the Lever extends to delegation: when work fans out, write the recipe, verification contract and fences as one skill the delegates read and cannot edit ([[raw/software-factories/repos/pstack/skills/principle-build-the-lever/SKILL]]).

| Skill | Purpose |
|---|---|
| poteto-mode | Entry point for non-trivial work. Matches one of 22 playbooks and routes to other skills. |
| poteto-help | Answers questions about pstack and hands back a prompt to send. Does not start work. |
| setup-pstack | Detects models, asks for a budget, writes the per-role model rule. |
| in-your-own-words | Restates the user's goal and problem before work. |
| sharpen | Makes a prompt deeper, not bigger: what an expert would do, raw material, methods, an outside check. |
| reframe | Gives 8-12 ranked expert terms and borrowed terms from neighboring fields, then rewrites the description. |
| how | Walkthrough of how a subsystem works, from one read-only subagent. |
| why | Design rationale from commits and PR discussions, with inferences marked. |
| recall | Rebuilds recent working context from chat history and the shared record. |
| teach | Runs how + why and builds one plain explanation, diagram by diagram. |
| ketchup | Catch-up on what changed since your last message, plus every call waiting on you. |
| ketchup-video | The ketchup catch-up as a short subtitled slide video. |
| bro | Restates the last message in plain words. |
| blast-radius | What a change could break elsewhere, with the key safety fact proven by running code. |
| architect | Settles types, signatures and module boundaries before code; two shapes, pick one. |
| arena | N parallel attempts at one brief, cross-vendor judge, pick a base, graft the best parts. |
| swarm | N parallel workers over slices or races, one aggregated PASS/ISSUES/BLOCKED report. |
| interrogate | Multi-model adversarial review; keeps only findings a rerun proves. |
| figure-it-out | Designs an auditable playbook for large or unattended work with a hypothesis loop. |
| show-me-your-work | Append-only TSV decision log, audited against the transcript and reviewed by another vendor's model. |
| tdd | Failing test first, then the fix, only when a cheap test path exists. |
| unslop | Removes AI tells from prose (numbered rules, e.g. no em dashes, no AI vocabulary). |
| no-comments | Spawns Comment Sicko, fixes accepted findings at the root, offers encodings for constraint comments. |
| technical-writing | Layered doc standard: Diátaxis, Google developer style, STE, Global English. |
| typescript-best-practices | TypeScript rules for type-system discipline: discriminated unions, branded types, no `as`. |
| benchmark-checklist | Seven evidence questions before you trust a measured number. |
| create-verification-skill | Generates a project-local verify skill with a feature map; proves it once. |
| maintain-verification-skill | Audits the verify skill: per-feature source wave plus one live pass, at most one PR. |
| create-formal-verification-skill | Formally verifies one key property with the fitting tool and leaves a recheck skill. |
| maintain-formal-verification-skill | Realigns formal verification with changed code; says drift or bug. |
| statechart | Checks a TLA+ model and draws a Mermaid statechart with shortest paths to rule-breaking states. |
| reflect | Turns one session's lessons into proposed skill edits, after approval. |
| correct | Mines history for repeated mistake classes and fixes each in the repo at the highest level. |
| automate-me | Drafts your own `-mode` skill from your transcripts. |
| make-bot-ui | Builds a page whose buttons wake a Grok Bot over a webhook, sender key kept server-side, optional Tailscale. |

| Principle | Group | Rule |
|---|---|---|
| Laziness Protocol | core | Bias to deletion and the smallest change. |
| Foundational Thinking | core | Get data structures right before logic; scaffold first. |
| Redesign from First Principles | core | Redesign as if the new requirement was there from day one. |
| Attack the Premise | core | After two failed fixes that share a premise, write it down and test it. |
| Subtract Before You Add | core | Remove dead weight first, then build. |
| Minimize Reader Load | core | Cut layers and hidden state; collapse one-caller wrappers. |
| Outcome-Oriented Execution | core | In planned migrations, converge on the target; no throwaway compatibility code. |
| Experience First | core | User delight over implementation convenience. |
| Exhaust the Design Space | core | Build 2-3 competing prototypes before committing. |
| Build the Lever | core | Build the tool (codemod, script, delegate skill) that does or proves the work. |
| Model the Domain | architecture | Encode the domain in a structure, not scattered conditionals. |
| Boundary Discipline | architecture | Guards at system boundaries; trust internal types. |
| Type System Discipline | architecture | Make illegal states unrepresentable; parse at boundaries. |
| Make Operations Idempotent | architecture | Converge to the same end state after partial runs. |
| Migrate Callers Then Delete Legacy APIs | architecture | Migrate and delete in one wave. |
| Separate Before Serializing Shared State | architecture | Remove sharing first; lock only for real invariants. |
| Prove It Works | verification | Check the real artifact, not a proxy or "it compiles". |
| Fix Root Causes | verification | Fix where the system first went wrong. |
| Sequence Verifiable Units | verification | Small units that each end in a check; failing test before fix. |
| Test Behavior, Not Implementation | verification | Assert what users of the code can observe. |
| Explain the Number | verification | Name the limiter and rule out what else a number measures. |
| Guard the Context Window | delegation | Route bulk to subagents; keep summaries in the main thread. |
| Never Block on the Human | delegation | Proceed on reversible work; confirm only irreversible actions. |
| Encode Lessons in Structure | meta | Turn a repeated instruction into a lint, check or script. |

## Entities

- [[pstack]]: the plugin itself.
- [[poteto]]: author.
- [[Cursor]]: host editor; pstack lives in the cursor/plugins repository and leans on Cursor features (`/loop`, Custom Modes, Projects, cloud agents, Automations, Bugbot).
- [[Claude Code]]: second supported harness, through the adapter.
- [[Benny]]: the bundled Slack triage and repro automation pack.

## Concepts

- [[Agent Skills]]: pstack is a large worked example of skills plus playbooks plus one-rule principle skills.
- [[Software Factory]]: the triage, repro, fix, verify pipeline and the overnight autopilot playbooks.
- [[Agent Loop]]: the `/loop` overnight contract and the hillclimb and autonomous-run loops.
- [[Code Review Agents]]: interrogate, Comment Sicko, fresh-agent PR verifiers in Shipping and Autopilot.
- [[Code Review Agents|Multi-Model Review]]: cross-vendor judges and panels in arena, interrogate, eval and show-me-your-work.
- [[Agent Verification|Verification Skill]]: project-local skills that drive the real app and prove behavior, plus formal verification.
- [[Decision Log]]: the show-me-your-work TSV audit trail.
- [[Context Engineering]]: guard-the-context-window, worker.md kickoffs, briefs with file pointers instead of inlined context.
- [[Spec-Driven Development]]: pstack takes the opposite position ("the best spec is code").

## Notable Quotes

- "if you want to go fast, go deep first." ([[raw/software-factories/repos/pstack/README#pstack]])
- "pstack helps you write less, but higher quality code." ([[raw/software-factories/repos/pstack/README#pstack]])
- "i don't believe in planning. the best spec is code." ([[raw/software-factories/repos/pstack/README]])
- "A loop you don't trust just produces unchecked work faster" ([[raw/software-factories/repos/pstack/docs/guide/07-overnight#Earn the trust before the loop]])
- "a duration is not a finish condition." ([[raw/software-factories/repos/pstack/docs/guide/07-overnight]])
- "Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles." ([[raw/software-factories/repos/pstack/skills/correct/SKILL]])

## Open Questions

- Model names (Opus 5.5, Fable 5.2, Gemini 4 Neon) and defaults change between releases; `/setup-pstack` carries migration rules for older defaults, so these values describe this commit only ([[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]]).
- Much of the overnight and autopilot machinery (cloud agents, Automations, Bugbot, Projects) is Cursor-only; how much of the "fearless parallelism" claim survives in Claude Code is not stated beyond worktree isolation ([[raw/software-factories/repos/pstack/docs/harness/claude-code#Cursor-only features]]).
- The guide's images (`docs/guide/images/*.jpg`) are not in the snapshot.
