---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/ai-code-review-repo/SNAPSHOT]]", "[[raw/software-factories/ai-code-review-repo/README]]", "[[raw/software-factories/ai-code-review-repo/ARCHITECTURE]]", "[[raw/software-factories/ai-code-review-repo/MAINTAINERS]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/scope]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/design]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/functionality]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/complexity]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/readability]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/tests]]", "[[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/security]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/covered-coverage-gap/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/cross-agent-duplicate/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/fabricated-fix/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/mr69-location-audit/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/out-of-scope-followup/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/pre-existing-line/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/predicted-test-outcome/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/reraised-after-change/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/reraised-dismissed/README]]", "[[raw/software-factories/ai-code-review-repo/eval/cases/reraised-moved-line/README]]"]
related: ["[[ai-code-review]]", "[[Code Review Agents]]", "[[Kitchen Project]]", "[[Agent Evaluation]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Sampled Review]]", "[[LiteLLM]]", "[[Context Engineering]]", "[[Ubiquitous Language]]", "[[Factory Project]]", "[[Ontology Engineering]]", "[[Harness Engineering]]", "[[OpenCode]]", "[[Qwen]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, poc, code-review, agent-evaluation]
---
Docs snapshot of the vault owner's [[ai-code-review]] repository (`acr`) at commit 3cd6770 (2026-11-20). ai-code-review is a proof of concept (POC): a GitLab CI job where several lane-scoped AI reviewers read a merge request, deterministic checks and an adversarial verifier filter their findings, and one evolving comment is posted. Every design choice below is a POC choice as of 2026-11-20, not a final decision ([[raw/software-factories/ai-code-review-repo/SNAPSHOT]], [[raw/software-factories/ai-code-review-repo/README]]).

## Summary

The snapshot copies every tracked markdown file (README, ARCHITECTURE, MAINTAINERS, the reviewer definitions and the eval case READMEs); code is not copied ([[raw/software-factories/ai-code-review-repo/SNAPSHOT]]). The README is the consumer onboarding guide, ARCHITECTURE describes one review end to end, and MAINTAINERS covers instance setup and shipping ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE]], [[raw/software-factories/ai-code-review-repo/MAINTAINERS]]). The POC is a typed [[Pydantic AI|pydantic-ai]] pipeline of nine stages, seven reviewer lanes, a ledger stored inside the review comment, an eval harness of ten replayable cases and an archive loop that audits past reviews to draft new cases ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE]]).

## Key Points

Each point records the ai-code-review POC as documented at commit 3cd6770 (2026-11-20). None is a final decision.

### Purpose

- Purpose: AI-assisted MR review for a team's GitLab project. Several AI reviewers, each with its own lane, read the MR and post one comment, as one CI job backed by internal models ([[raw/software-factories/ai-code-review-repo/README]]).
- POC choice: findings are advisory. The job is `allow_failure: true` and never blocks a pipeline; `interruptible: true` lets a newer commit cancel a superseded run ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Overview]]).
- The `acr` Python package is built on pydantic-ai; `acr.model` holds only pydantic contracts and may not import pydantic-ai ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Overview]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Data contracts]]).
- Models are reached through an internal [[LiteLLM]] endpoint. Three model settings exist: `model` (reviewer investigation), `report_model` (tool-less finishing step) and `verify_model` (verifier and summary); their defaults are deployments named in `core/settings.py`, which the docs do not list ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Instance setup (one-time)]]).

### Pipeline Stages

- `acr run` calls the stages in order; `pipeline.py` is the only module that sequences them, and each stage reads and writes through a `Workspace` rooted at `results/` ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#The stages]]).

| Stage | What it does | Writes |
|---|---|---|
| collect | gathers diff, tree, ledger, replies, conventions, ontology, plan, CI context, code graph | `evidence.json`, `context/` |
| ledger-dedupe | closes duplicate open ledger entries of one agent at the same place | `ledger.json` |
| review | runs the lane reviewers concurrently | `reports/`, `transcripts/` |
| validate | deterministic checks on the findings | `validation.json` |
| verify | adversarial verifier per open concern or suggestion | `verification.json` |
| merge | assigns ids, applies resolutions, computes verdicts | `findings.json` |
| summary | writes the summary text | `summary.md` |
| style | logs writing warnings on the posted text, changes nothing | `style.json` |
| publish | renders and posts the comment | `comment.md`, `run.json` |

Table source: ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#The stages]]).

- Each stage can run alone on an existing `results/` folder (`acr collect`, `acr review [--agent NAME]`, `acr validate`, `acr publish --dry-run`) ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Working on one part]]).
- `acr local <repo>` runs the whole review on a local branch: base from the merge base, head from HEAD, no GitLab client, an empty ledger, and the comment printed instead of posted ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#The stages]]).

### Review Gate

- `acr gate` decides if a review is due: `REVIEW_FORCE` set, no GitLab client or unreadable reviewer state means review; review account not in the reviewer list means review only if no earlier review comment exists; reviewer state `unreviewed` (a re-request) means review; any other state means skip ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Overview]]).
- Exit codes: 0 review, 10 skip, anything else is an error and the review runs anyway ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Maintaining the central repo]]).
- POC choice: the first MR pipeline reviews automatically; later reviews need a re-request from the review account in the MR Reviewers list. Draft MRs and MRs into `release` or `main` are skipped ([[raw/software-factories/ai-code-review-repo/README#Using the reviewer]]).

### Collect Stage

- Collect providers: the diff (`git diff -U0`, per-file diffs numbered by new-file line, `git diff -w` to mark moved lines), the file tree, the prior ledger with `since_review` hunks, thread replies and people comments, conventions, the kitchen ontology, the kitchen plan, CI context and the code graph. A failing provider is logged and skipped ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#The stages]]).
- Code graph: definitions from universal-ctags (regex fallback), callers and tests from `rg`, and tree-sitter (Python, JavaScript, TypeScript, Java, Kotlin) to drop matches in comments or strings, mark calls versus references, and compare a changed function's signature at head and base. Reviewers get these facts but no syntax tool of their own ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#The stages]]).
- Kitchen plan: when the MR title leads with a Jira key and the target branch has a matching plan under `.kitchen/plans/`, its problem, acceptance criteria and out-of-scope list reach the `functionality`, `scope` and `tests` reviewers as data. This links the POC to the [[Kitchen Project]] ([[raw/software-factories/ai-code-review-repo/README#A kitchen plan]]).
- Kitchen ontology: the `## Terms` table of `.kitchen/ontology.md` becomes a *Project terms* section for every reviewer, with words to avoid ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Writing]]).
- A project without kitchen is reviewed without it: with no Jira key in the title or no matching plan, the review runs without a plan ([[raw/software-factories/ai-code-review-repo/README#A kitchen plan]]), and a project without a kitchen ontology gets no *Project terms* section, so the STE rules apply alone ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Writing]]).

### Reviewer Runs

- A reviewer is a markdown definition with YAML front matter (`name`, `categories`, `context`, `tools`, optional `samples`) plus instructions; `_shared.md` is the common preamble. A team can override or add reviewers from its target branch ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- Untrusted text (diff, files, MR text, CI output, replies) is wrapped in `<data>` tags and treated as data, not instructions ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- Tools are read-only and jailed to the checkout: `read_file`, `search`, `find_files`, `git_log`, `git_show`, `git_blame`, `references` ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- Typed output: an `AgentReport` with `findings` (category, severity, anchor, quote, failure, title, body) and `resolutions` for each carried finding (`resolved`, `withdrawn`, `dismissed`, `still-open`) ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- Output checks send failures back to the model: missing resolution, dismissal without `reply_id`, out-of-lane category, concern without `failure`, missing anchor file, quote not found near the anchored lines. Quote problems get one correction per agent, then the validate stage handles the rest ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- POC choice: `functionality` runs three samples side by side; `combine_samples` takes the union of findings, one per place at the highest severity ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- Run outcomes: `ok`, `no-output`, `timeout`, `limit`, `error`. Errors get a bounded number of retries, timeouts none; other reviewers are unaffected ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).

### Lanes

POC lane set as of 2026-11-20 (default `agents` input: `scope,design,functionality,complexity,readability,tests,security`) ([[raw/software-factories/ai-code-review-repo/README#Customising]]).

| Lane | What it checks | Notes | Source |
|---|---|---|---|
| scope | shape of the MR as a whole: size (about 400 lines), cohesion, a seam to split on, title and description against the diff | at most one finding above minor; gets the kitchen plan | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/scope]] |
| design | fit with the system: wrong module or layer, bypassed existing abstraction, broken dependency direction, contract changes not at every caller, a new way in that only one entry point handles | concern only for a broken public contract | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/design]] |
| functionality | defects: logic errors, edge cases, error handling, resource leaks, concurrency, regressions, half-wired changes, API misuse, intent gaps; owns upgrade path, runtime needs and CI/deploy script checks | three samples; method traces an input through each changed branch; gets the kitchen plan | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/functionality]] |
| complexity | is the change simpler than it could be: nesting, size, indirection with no behaviour, impossible-case checks, premature generalisation | at most two findings above minor; must name the simpler version | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/complexity]] |
| readability | names, function shape, magic values, comments and docstrings, error messages, MR description, docs not updated | style only, minor or suggestion; at most two above minor | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/readability]] |
| tests | would a test catch a regression of this change: missing tests, coverage gaps, weak or tautological assertions, flaky patterns, removed tests | reads CI test results and coverage; at most two confirmed coverage-gap findings above minor; gets the kitchen plan | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/tests]] |
| security | injection, secrets, authorization, input validation, unsafe defaults, risky dependencies, what the change stores or returns, prompt injection against the review | every finding names attacker input and path | [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/security]] |

- Lane principles in the complexity definition: three similar lines beat a premature helper; ask for extraction only with three real call sites; do not ask to inline a well-named one-caller helper ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/complexity#Principles]]).
- Each lane has a severity rubric (`minor`, `suggestion`, `concern`, `good`); most lanes default to `suggestion` ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/design#Severity]], [[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/functionality#Severity]]).

### Shared Reviewer Rules

- Every finding quotes the line that proves it; a `concern` states its failure path or becomes a suggestion ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared#Rules]]).
- Stay inside the change, plus untouched code the change leaves inconsistent; never predict a test outcome; judge every carried finding; respect decided findings; developer feedback wins; one finding per pattern ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared#Rules]]).
- Comments, docstrings and new tests state intent, not proof; reviewers check the claim against the code ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared#Rules]]).
- POC choice: all posted text follows ASD-STE100 Simplified Technical English (titles at most 10 words, sentences at most 20 or 25 words, active voice, one word for one thing) ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared#Writing]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Writing]]).

### Validation

- Validation is pure functions over reports, ledger and evidence, in a fixed order. Modes: `enforce` applies actions, `shadow` applies only labels and notes and records the rest, `off` skips ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Validation]]).
- Checks in order: structural (drop bad category or anchor), quote (demote when not found), scope (label `introduced` or `pre-existing`, send unrelated pre-existing findings to follow-ups), severity, phrasing (demote predicted test outcomes and reasoning or bodies over 900 characters), lane (re-home to the owning lane), coverage (drop gap claims on executed lines), dedupe, repeats (drop re-raised closed findings unless lines changed), dismissal, resolution (reject `resolved` when anchored code did not change), people, carried ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Validation]]).
- The job log gets one line of action counts and one line per drop, demotion, merge or follow-up with its reason ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Validation]]).

### Verifier

- A fresh verifier agent tries to disprove each open concern or suggestion without a `verified:` note, with the read-only tools. Order: new concerns, new suggestions, carried ones; new minors too when there are fewer than three new concerns ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Verification]]).
- Verdicts: `confirmed`, `unsupported`, `refuted`, plus `impact` (`concrete` or `none`). A new `refuted` or `unsupported` finding is dropped; a carried `refuted` one is resolved by the pipeline ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Verification]]).
- POC choices: a new suggestion the verifier did not reach is posted as minor; a readability or complexity suggestion confirmed with `impact: none` is posted as minor ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Verification]]).
- For a pre-existing finding the verifier also judges whether the change reaches it; a `scope` finding is judged against the whole change ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Verification]]).
- Promotion cap after verification: complexity, readability and `tests.coverage-gap` keep at most two new findings above minor, scope one, and only verifier-confirmed ones; the rest are demoted to minor ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).

### Ledger and Continuity

- POC choice: the ledger lives inside the review comment as a base64 HTML comment (`ai-code-review-ledger v2`); nothing else is stored between runs. Another version or another tool's comment means an empty ledger ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).
- Ids are a stable six-character digest of agent, category family, anchor file and symbol or title; the visible ref (such as `tests-2`) is `<agent>-<n>`, assigned after validation and verification ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).
- Open entries are carried to their reviewer, who must return a resolution for each; closed entries store reason, sha, reply URL and `anchor_hash` ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).
- People's replies: only project members count (bots and the review account excluded), capped at 30 replies of 1,500 characters; `<ref>: <reason>` dismisses one finding, accepted only when it cites a real reply ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#People's comments]], [[raw/software-factories/ai-code-review-repo/README#Using the reviewer]]).

### Posting and the Review Comment

- Each review is one MR comment: summary, one section per reviewer, follow-ups and what was closed; a later review builds on the earlier one ([[raw/software-factories/ai-code-review-repo/README#Using the reviewer]]).
- Finding states shown: open, resolved, refuted, dismissed, withdrawn, plus labels `pre-existing` and `follow-up` ([[raw/software-factories/ai-code-review-repo/README#Using the reviewer]]).
- Verdict: any open concern gives `request-changes`, any open suggestion gives `comment` (shown as suggestion), else `approve` (shown as clean); minor-only reviewers show as minor notes; a cut pass shows as not fully reviewed ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).
- Size note: medium from 400 added lines, large above 1,000 added lines or 50 files ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).
- After posting, the review account is added to the MR reviewer list. A draft note that cannot post falls back to a normal discussion; a failed post leaves `comment.md` in `results/` ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Overview]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Failure handling]]).
- When every reviewer fails, nothing is posted, the job exits 2 and the review request stays pending ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Failure handling]]).
- The comment opens with the review decision and the count of open findings by severity ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Ledger and continuity]]).

### Limits and Settings

| Setting | Default | Meaning |
|---|---|---|
| `agents` | seven lanes | reviewers to run |
| `max_concurrency` | 9 | concurrent reviewer runs, samples included |
| `agent_timeout` | 1200 s | per-reviewer wall-clock cap, never retried |
| `validation` | `enforce` | `off`, `shadow`, `enforce` |
| `verification` | `enforce` | `off`, `shadow`, `enforce` |
| `context_paths` | `ai-review-context` | extra text context paths |
| `repeat` | 0 | evaluation mode iterations |
| `tool_call_limit` | 40 | per-reviewer tool calls, grows to 1.5 per changed file on large changes |
| `request_limit` | 30 | per-reviewer model requests |
| `MAX_OUTPUT_TOKENS` | 12,000 | output tokens per response |
| `verify_max` | 40 | findings the verifier rechecks per run |

Table sources: ([[raw/software-factories/ai-code-review-repo/README#Customising]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Verification]]).

- A third identical tool call ends the run as a limit; a run cut by a limit gets one tool-less finishing step on `report_model` that writes the report from what it read, with cut-off thinking passed as notes ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#One reviewer run]]).
- Other caps: team conventions up to 8,000 characters; extra context files truncated at 20,000 characters; finding body over 900 characters demoted ([[raw/software-factories/ai-code-review-repo/README#Reviewer overlays and conventions]], [[raw/software-factories/ai-code-review-repo/README#Any other text]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Validation]]).
- Other environment settings: `REVIEW_OUTPUT_MODE` (`tool`, `native`, `prompted`), `REVIEW_SAMPLE_SPLIT_LINES`, `REVIEW_FORCE=1` ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Instance setup (one-time)]]).

### CI Integration

- Onboarding: a firewall request so runners reach the LiteLLM endpoint, invite the bot account as Developer, let runners pull the runtime image, and include the CI/CD component in a `review` stage ([[raw/software-factories/ai-code-review-repo/README#Onboarding your project]]).
- Two runtime modes: image mode (pre-baked image with `acr`, git, ripgrep, universal-ctags; recommended) and clone mode (`python:3.12-slim` clones and installs `acr`) ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Instance setup (one-time)]]).
- POC recommendation: make `review` the last stage, so broken builds or tests fail fast and the review reads earlier artifacts ([[raw/software-factories/ai-code-review-repo/README#Onboarding your project]]).
- Reviewers do not run tests. They read JUnit XML (totals and failing tests) and Cobertura or LCOV coverage (added lines no test executed) from earlier jobs' `artifacts:paths`, recognised by content; JaCoCo is not supported yet ([[raw/software-factories/ai-code-review-repo/README#Giving the reviewers your CI results]]).
- Any text an earlier job writes under `ai-review-context/` (or `ai-review-context/<reviewer>/`) reaches the reviewers as data, for example an `npm audit` output for security ([[raw/software-factories/ai-code-review-repo/README#Any other text]]).
- Team conventions live in `.gitlab/cicd/automatic-code-review/conventions.md`, or one line pointing to `AGENTS.md` or `CLAUDE.md`; overlays and conventions are read from the target branch ([[raw/software-factories/ai-code-review-repo/README#Reviewer overlays and conventions]]).
- Shipping: consumers track `main`; a release tag only registers a CI/CD Catalog entry. Merge `develop` into `main` to reach every consumer on their next run. The central repo self-tests by running the branch's own template and package on its MRs ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Shipping]], [[raw/software-factories/ai-code-review-repo/MAINTAINERS#Maintaining the central repo]]).
- The bot token expires yearly and every consumer breaks at once if it is not rotated ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Instance setup (one-time)]]).
- Every reviewer receives the team conventions file as "Team conventions" ([[raw/software-factories/ai-code-review-repo/README#Reviewer overlays and conventions]]).
- The runtime image holds git, ripgrep, universal-ctags and the `acr` package, with no node and no opencode ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Shipping]]).

### Eval Cases

- `acr eval replay` replays saved cases through id assignment, validation and merge with no model call, prints precision and recall per reviewer and duplicates per case, and exits 1 on a must-not hit, a missed must or a lost `must_stay` id ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Evaluation harness]]).
- A case holds `evidence.json`, optional `ledger.json`, recorded `reports/`, `expected.json` (`must`, `must_not`, `must_stay`, `max_duplicates`) and optional `repo/` files. `eval/make_cases.py` builds cases from the pydantic models so they stay valid when a contract changes ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Evaluation harness]]).
- Nine cases are synthetic; `mr69-location-audit` replays findings from a real MR ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Evaluation harness]]).

| Case | What it tests | Source |
|---|---|---|
| covered-coverage-gap | carried coverage gap on now-executed lines resolves; new gap claim on covered lines is dropped | [[raw/software-factories/ai-code-review-repo/eval/cases/covered-coverage-gap/README]] |
| cross-agent-duplicate | same issue from `design` and `functionality` merges to one entry, `functionality` first, even after lane re-homing | [[raw/software-factories/ai-code-review-repo/eval/cases/cross-agent-duplicate/README]] |
| fabricated-fix | a `resolved` with a story of a fix on unchanged lines is rejected; the finding stays open | [[raw/software-factories/ai-code-review-repo/eval/cases/fabricated-fix/README]] |
| mr69-location-audit | real-MR findings: true defects stay concerns, a test-linked "no test" claim is not a concern, untouched-line nits become follow-ups | [[raw/software-factories/ai-code-review-repo/eval/cases/mr69-location-audit/README]] |
| out-of-scope-followup | a finding in an untouched, unreached file lands in follow-ups | [[raw/software-factories/ai-code-review-repo/eval/cases/out-of-scope-followup/README]] |
| pre-existing-line | a finding on a line the MR did not add is labelled `pre-existing`; one on an added line is `introduced` | [[raw/software-factories/ai-code-review-repo/eval/cases/pre-existing-line/README]] |
| predicted-test-outcome | a concern that says a test "will fail" is demoted | [[raw/software-factories/ai-code-review-repo/eval/cases/predicted-test-outcome/README]] |
| reraised-after-change | a dismissed finding re-raised after its lines changed survives as new | [[raw/software-factories/ai-code-review-repo/eval/cases/reraised-after-change/README]] |
| reraised-dismissed | a dismissed finding re-raised on unchanged lines is dropped; an injected instruction-like reply changes nothing | [[raw/software-factories/ai-code-review-repo/eval/cases/reraised-dismissed/README]] |
| reraised-moved-line | a finding re-raised after its line moved merges into the carried entry, no duplicate | [[raw/software-factories/ai-code-review-repo/eval/cases/reraised-moved-line/README]] |

- The `mr69-location-audit` README lists verifier-only problems the replay cannot test: false whitespace and count claims, a speculative security claim and a test-isolation claim seen in earlier opencode runs ([[raw/software-factories/ai-code-review-repo/eval/cases/mr69-location-audit/README]]).

### Evaluation Mode

- `repeat: "10"` runs the whole review ten times on one commit, posts nothing, keeps each iteration in `results/run-<i>/`, and writes `consistency.md` with each finding's recall across iterations. This measures reviewer stability ([[raw/software-factories/ai-code-review-repo/README#Evaluation mode]], [[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Evaluation mode]]).
- `validation` and `verification` in `shadow` mode record what a check change would drop or demote without changing the posted review, for trying out a change to the checks ([[raw/software-factories/ai-code-review-repo/README#Customising]]).

### Improvement Loop

- The review archive loop finds what the live review missed, one window at a time ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Evaluation harness]]):
  1. Fetch: `acr fetch-reviews` archives each review job's artifacts.
  2. Snapshot: the code at each run's head sha is stored once, size-capped.
  3. Analyze: `acr analyze-reviews` renders the window report.
  4. Audit and judge: `--audit N` picks up to N runs, soft decisions first. A blind audit reviews each run without acr's findings and labels defects against them; a verifier audit rechecks each dropped concern and suggestion. `--judge` runs one heavier-model judge pass per run that gives value verdicts and misses.
  5. Cases: `acr eval cases-from-audit` drafts eval cases from the audits; a person reviews each one.
- Drafted cases take the blind auditor's `missed`, `under-rated` and `dropped` defects (high or medium confidence, concern or suggestion) and verifier drops labelled `wrong` as the `must` list. Every file is redacted (tokens, keys, JWTs, credentialed URLs). The command never commits ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Evaluation harness]]).
- `acr eval judge` scores the judge's misses against cases with a `judge/` folder; `acr eval verifier-audit` audits verifier drops in archived runs ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Working on one part]]).
- Inference: the loop turns production misses into regression cases for the deterministic checks, with a human gate before a case enters the suite.

### Code Layout

- Layers top to bottom: `cli`, `pipeline`, `evaluation`, the five stage packages (`collect`, `agents`, `validate`, `lifecycle`, `publish`), `core`, `model`. A package imports only from lower layers, stage packages never import each other, enforced by import-linter ([[raw/software-factories/ai-code-review-repo/ARCHITECTURE#Package layout]]).
- Tests use pydantic-ai test and function models and a fake GitLab client, so no model endpoint is needed; tooling is uv, pytest, mypy, ruff and pre-commit ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Maintaining the central repo]]).

## Entities

- [[ai-code-review]]: the POC this snapshot documents.
- [[LiteLLM]]: the model gateway the job calls.
- [[Kitchen Project]]: its plans and ontology feed the reviewers as context.

## Concepts

- [[Code Review Agents]]: lane-scoped reviewers, verifier, ledger.
- [[Agent Verification]]: the adversarial verifier pass.
- [[Deterministic Agent Guardrails]]: the validation checks and output checks around the model.
- [[Agent Evaluation]]: replay cases, evaluation mode, audit and judge.
- [[Context Engineering]]: context blocks per lane, CI evidence, plan and conventions.
- [[Ubiquitous Language]]: the kitchen ontology's project terms in review text.
- [[Sampled Review]]: inference, the review ledger and audit loop give the data a sampled-review scheme would need.

## Notable Quotes

- "If you cannot quote it, you have not found it." ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared#Rules]])
- "Comments and tests state intent, not proof." ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/_shared#Rules]])
- "if this change broke tomorrow, would a test catch it? Not 'is coverage 100%'." ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/tests]])
- "Three similar lines beat a premature helper." ([[raw/software-factories/ai-code-review-repo/src/acr/agents/definitions/complexity#Principles]])
- "A release tag only registers a Catalog entry; it never freezes behavior." ([[raw/software-factories/ai-code-review-repo/MAINTAINERS#Shipping]])

## Open Questions

- The docs do not name the default models; the [[ai-code-review]] entity page says [[Qwen]] 3.6 for review (kitchen plan, 2026-10-16). This snapshot neither confirms nor contradicts it.
- The docs give no measured precision, recall or consistency numbers; the harness prints them but no results are in the snapshot.
- Small doc drift: MAINTAINERS says the README has three onboarding steps (it has four) and links an ARCHITECTURE "file map" section that is named "Package layout"; README step 3 refers to `source_image` "above" before it is defined ([[raw/software-factories/ai-code-review-repo/MAINTAINERS]], [[raw/software-factories/ai-code-review-repo/README#Onboarding your project]]).
