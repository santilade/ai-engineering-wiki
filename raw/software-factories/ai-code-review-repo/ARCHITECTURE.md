# ai-code-review: architecture

How a review runs end to end. Consumer onboarding: [README.md](README.md). Instance and admin setup: [MAINTAINERS.md](MAINTAINERS.md).

## Overview

A consumer includes the component in `templates/review/template.yml`. On a merge request pipeline it adds one job, `ai-code-review`, in the `review` stage. The job installs or uses the `acr` Python package (pydantic-ai) and runs it. `allow_failure: true`: findings are advisory. `interruptible: true`: a newer commit cancels a superseded run. Draft MRs and MRs targeting `release` or `main` are skipped by the job rules.

```
before_script                          script
  git fetch (diff base, target branch)   acr run
  install acr if the image lacks it        |
  acr gate --exit 0--> ACR_SKIP unset ---->|  collect -> review -> validate -> verify -> merge -> summary -> publish
           --exit 10-> ACR_SKIP=1 -> script exits 0
           --other --> review anyway
artifacts: results/ (always, one week)
```

`acr gate` decides whether a review is due (`publish.gate`):

- `REVIEW_FORCE` set: review.
- No GitLab client or the reviewer state cannot be read: review.
- The review account is not in the MR's reviewer list: review only if no earlier review comment exists (the first review); otherwise skip.
- The review account is a reviewer with state `unreviewed` (a review was requested): review. Any other state: skip.

After posting, `publish.post` adds the review account to the reviewer list when it is missing.

## The stages

`acr local <repo>` (`src/acr/local.py`) builds the same run handle for the current branch of a repository on the machine: base from the merge base with the target branch, head from HEAD, no GitLab client, so the ledger starts empty and the comment is printed instead of posted. `acr run` calls the stages in order (`src/acr/pipeline.py`). Each stage package reads and writes through `core.workspace.Workspace`, rooted at `results/`.

| Stage | Package | Writes |
|---|---|---|
| collect | `acr.collect` | `evidence.json`, `context/<key>.md`, `context/diffs/` (readable by the reviewer tools as `results/context/diffs/`, or `results/run-<i>/context/diffs/` in evaluation mode), `context/ci_extra/` |
| ledger-dedupe | `acr.validate` (`dedupe_ledger`): open entries of one agent at the same place (as for dedupe) keep the lowest ref and close the rest as `duplicate of <ref>`; applied in `enforce`, only recorded in `shadow` | `ledger.json`, actions in `validation.json` |
| review | `acr.agents` (`run_reviews`) | `reports/<agent>.json`, `transcripts/<agent>.json` |
| validate | `acr.validate` (`validate`) | `validation.json` |
| verify | `acr.agents` (`run_verifier`), `acr.validate` (`apply_verification`) | `verification.json` |
| merge | `acr.lifecycle` (`assign_ids`, `merge`, `verdict_for`) | `findings.json` |
| summary | `acr.agents` (`run_summary`) | `summary.md` |
| style | `acr.validate` (`style_warnings`): writing warnings on the text this run posts, logged only | `style.json` |
| publish | `acr.publish` (`render_comment`, `post`) | `comment.md`, `run.json` |

`pipeline.py` is the only module that sequences stages. Each stage can be run alone on an existing `results/` folder (see "Working on one part").

Collect providers: the diff (`git diff -U0 base...HEAD`, with per-file diffs numbered by new-file line, and `git diff -w` to mark added lines that only moved), the file tree around the changed files (`tree`), the prior ledger (and, when it names a head, the hunks since that head or since the oldest open finding was raised, whichever is earlier, as `since_review`, so a reviewer can tell a fix that landed after its finding from code that was always there), feedback (replies in the review thread) and people comments, the conventions file, the kitchen ontology, the kitchen plan, CI context, and the code graph. The code graph takes the changed files' definitions (name, kind, line, end line, and which of their lines the change touched) from universal-ctags when it is on PATH, and from per-language regex patterns when ctags is missing, fails, times out or finds nothing in a file; callers and tests come from `rg`. The syntax tree of each matched file (tree-sitter, `collect/codegraph/treesitter.py`; Python, JavaScript, TypeScript, Java and Kotlin, grammars shipped inside their wheels) sorts the `rg` matches: a match in a comment or a string is dropped, a call of the name is marked `call` and listed first, an import or a value passed on is `reference`. For a changed function the tree also gives its signature as written, at the head and at the base (`git show base:path`), so `signature_changed` is a comparison and a new function is marked `new`. A file in another language keeps its text matches without a kind, and `signature_changed` then says only that the first line of the symbol is an added line. Reviewers get these facts in the `codegraph` block and through `find_references`; they have no syntax tool of their own. The kitchen plan provider (`collect/plan.py`) takes the Jira key leading the MR title (after any `folder/` segments, so the branch name `acr local` uses as title works too) and looks under `.kitchen/plans/*/` on the target branch for a plan whose `plan.json` `ticket` is that key, or whose `jira.json` maps a story or slice to it; a match adds a `plan` block with the plan's problem, acceptance criteria and out of scope, and anything else (no key, no plans, no match, an unreadable file) adds nothing. A provider that fails is logged and skipped.

## One reviewer run

`review_one` in `agents/runner.py`; reviewers run concurrently up to `max_concurrency`.

- **Definition.** `agents/definitions/<name>.md` (YAML front matter: `name`, `categories`, `context`, `tools`, optional `samples`; then instructions) plus an overlay from the target branch (`.gitlab/cicd/automatic-code-review/agents/`). `_shared.md` is the preamble every reviewer gets.
- **Prompt.** The system prompt is the shared preamble, the lane's allowed categories, and the instructions. The user prompt holds the context blocks the definition declares (`diff`, `tree`, `codegraph`, `ci_results`, `ci_extra`, `plan`) filtered by audience, the team conventions, the MR title and description, the carried findings that reviewer must judge, and the replies from people. Untrusted text is wrapped in `<data>` tags and the shared rules say it is data, not instructions.
- **Tools** (`agents/tools/`): `read_file`, `search`, `find_files`, `git_log`, `git_show`, `git_blame`, `references`. All are read-only; paths are jailed to the checkout (`jail.py`).
- **Budget.** `Budget` counts tool calls (`tool_call_limit`, default 40; a reviewer's limit grows to one and a half calls per changed file when the change touches more files than that, with the request limit keeping its headroom above it, see `runner.limits_for`). An identical call (same tool, same arguments) is answered with a line that says so and the first call's result instead of being run again, and the third one ends the run as a limit, so the finishing step writes the report: a model that repeats itself that often is looping, and each further turn is a wasted request. Near the limit every result carries a note to write the report. pydantic-ai `UsageLimits` also cap model requests (`request_limit`, default 30). `agent_timeout` caps wall-clock time. A run cut off by a limit gets one tool-less finishing step on `report_model` (default `model`) that writes the report from what it read; when the output-token cap cut a response off while it was thinking, the first `NOTES_CHARS` characters of that thinking go to the step as notes (`factory.cut_notes`), so the investigation is not redone. The output-token cap is 12,000 tokens per response (`MAX_OUTPUT_TOKENS`): a response that runs away re-checks every file in its thinking before the report, and the cap ends it early. When the run had opened every changed file it owns (directly or as a staged diff) before the cap cut it off, only the writing moved to the finishing step and the pass counts as full in the review coverage (`runner.WROTE_AFTER_TOKEN_LIMIT`); otherwise it is cut as `token-limit`. The verifier's investigation and the summary run on `verify_model` (default `model`).
- **Typed output.** The agent returns an `AgentReport`: `findings` (category, severity, anchor, quote, failure, title, body) and `resolutions` (one per carried finding: `resolved`, `withdrawn`, `dismissed` or `still-open`, a note, and a `reply_id` for a dismissal).
- **Output checks** (`agents/validator.py`, `check_report`). Failures are sent back to the model to fix: a carried finding without a resolution; a dismissal without `reply_id`; a category outside the reviewer's lane; a concern without `failure`; an anchor file that does not exist; a quote that is empty (except on `good`), not in the anchored file, or, for an anchor with lines, not in those lines or 2 lines on each side. The match is the one of the validate stage (`core.anchors.quote_found`). A quote problem shows the anchored lines and 2 lines on each side, at most 15 lines, for the first 5 such findings, and asks the model to copy the quote from them or fix the anchor. Quotes are sent back in one correction per agent at most, so a model that cannot fix them still ends. On the last allowed correction the report is accepted as it is, and the validate stage handles what is still wrong.
- **Outcome.** `ReviewOutcome.status` is `ok`, `no-output`, `timeout`, `limit` or `error`. The runner makes a bounded number of attempts after an `error`; a timeout is never retried. The other reviewers are unaffected.
- **Samples.** A definition with `samples` above one (functionality runs three) is run that many times side by side, each sample with its own report and transcript (`reports/<name>.<i>.json`). `combine_samples` merges them into the one outcome the pipeline sees: findings are the union, one per place (same file, category family and title, overlapping lines or symbol) at the highest severity any sample gave, resolutions from the first sample with a report. `sample_findings` in `run.json` records how many findings each sample proposed. The dedupe check and the verifier judge the merged findings like any other.

## Writing

Reviewers, the verifier and the summary write by ASD-STE100 Simplified Technical English. The rules sit in the *Writing* section of `_shared.md` (titles state the problem in at most 10 words; sentences of at most 20 words for an instruction and 25 for a description; active voice; one word for one thing; the short common word; no filler) and, in short form, in the summary and verifier instructions.

The ontology provider (`collect/ontology.py`) reads the `## Terms` table of a kitchen ontology from the target branch: `.kitchen/ontology.md`, or the path the `ontology` key of `.kitchen/KITCHEN.md` front matter names. When it has terms, every reviewer gets a *Project terms* section with each term, its meaning and the words to avoid. A project without kitchen gets no section, and the STE rules apply alone.

After the summary, `validate.style_warnings` checks the text the run posts with `core.writing`: the title, failure and body of each new finding and of a carried finding whose text changed, the note of each finding closed in this run, the verifier's reasons and the summary. It logs `style: <n> warnings` and one line per warning, and writes `style.json`. The warnings never change a finding, and run in every validation mode.

## Data contracts

`acr.model` holds pydantic models only and may not import pydantic-ai.

| Model | Role |
|---|---|
| `Evidence` | base and head SHA, context blocks, conventions, replies, people comments, diff index, CI facts |
| `ContextBlock` | one piece of context: `key`, `title`, `text`, optional `audience` (reviewer names) |
| `ProposedFinding` / `Finding` | a reviewer's finding / the same with id, status, origin, agent |
| `AgentReport`, `ReviewOutcome`, `ReviewedReport` | reviewer output, its run status, and the report with ids assigned |
| `Verification` | verdict on one finding: `confirmed`, `unsupported`, `refuted` |
| `Action` | one validation or verification decision |
| `Ledger`, `LedgerEntry` | every finding raised on the MR |

Severity: `concern`, `suggestion`, `minor`, `good`. Status: `open`, `resolved`, `dismissed`. Origin: `introduced`, `pre-existing`, `unknown`.

## Ledger and continuity

The ledger lives in the review comment itself, as a base64 HTML comment (`<!-- ai-code-review-ledger v2: ... -->`). Collect reads it from the latest review comment of this tool. A block of any other version, earlier or later, or a comment of another tool is ignored and the run starts from an empty ledger. Nothing else is stored between runs.

- **Ids.** `lifecycle.ids` derives a stable six-character digest from agent, category family, anchor file and symbol (or title). A finding re-raised at the same place keeps its id, and the id's agent prefix records the reviewer that raised it. The visible ref, such as `tests-2`, is `<agent>-<n>`; it is assigned after validation and verification, from the finding's final agent, continuing that agent's numbering in the ledger, so a re-homed finding takes a ref of its new owner and a dropped or merged finding takes none.
- **Carrying.** Open entries are shown to their reviewer, who must return a resolution for each. `merge` applies resolutions (a `withdrawn` on a finding that a reply names becomes `dismissed` citing that reply), closes entries (`closed_reason`, `closed_sha`, `reply_url`, `anchor_hash`; the status is `resolved`, `dismissed` or `withdrawn`), stores the `anchor_hash` of every open entry it writes, and builds the per-reviewer views and the follow-ups list.
- **Verdict.** `verdict_for`: `request-changes` with any open concern, `comment` with any open suggestion, else `approve`. The comment shows the verdicts as `✅ clean`, `💡 suggestion` and `🚩 request-changes`. It opens with the review decision and the count of open findings by severity. A reviewer whose only open findings are minor is shown as `✅ minor notes`. When a cut pass, not an open suggestion, makes a verdict or the decision `comment`, it is shown as `⚠️ not fully reviewed`. After the follow-ups, a change of 400 added lines or more gets a note on what its size means for the review: medium from 400 added lines, large above 1,000 added lines or 50 files (`render.note_size`).
- **Promotion cap.** `validate.cap_promoted` runs after verification. The complexity and readability families and the `tests.coverage-gap` category keep at most two new findings above minor in one review, the scope family one (`PROMOTED_CAP`), and only findings the verifier confirmed; the rest are demoted to minor with the reason as a note. Open carried findings above minor hold their places. The other families have no cap.

## Validation

Pure functions over the reports, ledger and evidence (`validate/base.py`). The checks run in this order, each on the output of the previous one. `enforce` applies the actions; `shadow` applies only the non-destructive `label` and `annotate` actions and records the rest in `validation.json` without applying them; `off` skips the stage.

| Check | What it compares | Effect |
|---|---|---|
| structural | category against known categories; anchor file and line range against the checkout | drop |
| quote | finding quote against the anchored file | demote one level and note it when the quote is missing or not found |
| scope | anchor against the diff and the code graph | label `introduced` (on added lines, or context lines inside a changed symbol) or `pre-existing` (lines that only moved or changed indentation count as pre-existing); a new `pre-existing` finding becomes a follow-up when it is `minor` or style, or when its file is outside the diff and not a caller or test of a changed symbol; a carried finding is only labelled, and only while its origin is `unknown` |
| severity | severity against category family, stated failure and praise wording in the title | praise without a failure becomes `good`; cap style families at suggestion; concern without a failure becomes suggestion (a reviewer's own report is refused and retried when a concern lacks one, so this catches only findings the pipeline re-severs) |
| phrasing | wording that predicts test outcomes nobody ran; a new body with think-aloud markers (outside code spans and quotes) or longer than 900 characters | demote a concern to suggestion; otherwise note it; demote a reasoning or overlong body one level and note it |
| lane | category owner against the reporting agent | re-home to the owner when it ran |
| coverage | coverage-gap claims against coverage data; missing-test claims against test references in the code graph | drop a gap claim whose lines are executed; demote a missing-test claim and note the tests found |
| dedupe | findings raised by different reviewers at the same place, and new findings against open ledger entries; the same place is the same file and category family with the same or a similar title, or with overlapping lines, or adjacent lines and titles that share two words in five (or the same symbol); across files and families, a shared named symbol with closely similar titles | merge (by agent precedence; into the open entry) |
| repeats | new findings against closed ledger entries at the same place | drop, unless the anchored lines changed after the entry closed |
| dismissal | a dismissal's `reply_id` against real replies | keep open when the reply does not exist |
| resolution | a reviewer's `resolved` for a carried finding against the anchored code: the hash stored on the open entry, else `git diff` of the file since `last_seen_sha`; for a tests-family finding, a test file changed since `last_seen_sha` counts as well | keep open and note it when the anchored code did not change; pipeline resolutions and `withdrawn` are not judged |
| people | findings against people's comments at the same place | note |
| carried | carried coverage-gap findings against coverage data | resolve when every cited line is executed; keep open when a reviewer said resolved but lines are still uncovered |

After validation the job log carries one line with the count of actions per kind (`validate: demote 1, label 4`) and one line per drop, demotion, merge or follow-up with its reason; after verification, one line per finding the verifier did not confirm, with its title and the verifier's reason. The full record stays in `validation.json` and `verification.json`.

## Verification

`agents/verifier.py` starts a fresh agent for each open concern or suggestion that has no `verified:` note: new concerns first, then new suggestions, then carried ones, the new findings of one severity taken round-robin across reviewers in dedupe precedence; when the run has fewer than three new concerns, every new minor follows, round-robin across reviewers (at most `verify_max`, default 40, and at most `max_concurrency` at a time). A new suggestion the verifier did not reach is posted as minor (`validate.lower_unverified`). With each verdict the verifier answers `impact`: `concrete` when it can name what goes wrong if the finding is not fixed, `none` when the claim is true but a preference (changed code that no test covers is `concrete`); a new readability or complexity suggestion confirmed with `none` is posted as minor (`NO_IMPACT_FAMILIES`), and every other family keeps its severity. The finding goes to the verifier with the code graph facts of the changed symbols it is about (those its anchor lies in or its text names): signature at head and base, and call sites. The finding is sent with its origin, whether this change added its lines and the size of the change (files and added lines); for a pre-existing finding the verifier also judges whether the change reaches it, and answers `unsupported` when it does not; a `scope` finding is judged against the change as a whole, not its anchored file. It tries to disprove the finding with the read-only tools and returns `confirmed`, `unsupported` or `refuted`. `apply_verification`: a new `refuted` or `unsupported` finding is dropped (the drop and the verifier's reason stay in `verification.json`); a carried finding keeps its severity, and is resolved by the pipeline with the reason when `refuted`, or annotated with the reason when `unsupported`. Every finding that stays gets a `verified: <verdict>` note (a confirmation carries the verifier's reason), kept in the ledger (also for a carried finding no reviewer re-raised, through `update_ledger`) and left out of the comment, so it is not checked again. Pipeline resolutions apply even when the owning reviewer failed. Modes behave as for validation: in `shadow`, the notes are applied and drops, demotions and resolutions are recorded.

## People's comments

- **Replies in the review thread** (`collect/feedback.py`): replies after the review comment are collected from project members only (`Humans.accepts`; bots and the review account are excluded), deduplicated, capped (30 replies, 1,500 characters each). References like `tests-2` are extracted with a regex restricted to configured agent names and attached to the reply.
- **Inline comments elsewhere** become `PersonComment`s (file, line range); the `people` check notes overlaps.
- **Guards.** Reply text is passed inside `<data>` tags. A reviewer may dismiss a finding only with a `reply_id`; the output check and the `dismissal` check both require it to cite a real reply.

## Failure handling

| Situation | Behaviour |
|---|---|
| `acr gate` exits other than 0 or 10 | review runs anyway |
| GitLab reviewer state unreadable | review runs |
| A collect provider raises | logged, skipped; others continue |
| Reviewer timeout, limit, error, no output | recorded in its `ReviewOutcome`; the other reviewers continue |
| Every reviewer fails (endpoint down, wrong model) | nothing is posted, the job exits 2 and the review request stays pending for the next pipeline |
| Output check fails | problems returned to the model to correct |
| Draft note cannot be posted | falls back to a normal discussion |
| Posting fails | logged; `comment.md` remains in `results/` |
| Review account cannot be added as reviewer | warning only |

## Package layout

```
src/acr/
  cli.py        argument parsing, exit codes
  pipeline.py   ordered stage calls
  evaluation/   replay and scoring over saved cases
  fetch/        the local review archive and `fetch-reviews` (sits with evaluation, below pipeline)
  collect/  agents/  validate/  lifecycle/  publish/    stage packages
  core/         settings, workspace, git, gitlab client, logging, ReviewRun
  model/        contracts only
```

Import rule, enforced by import-linter (`pyproject.toml`, test `tests/test_import_direction.py`): layers from top to bottom are `cli`, `pipeline`, `evaluation`, the five stage packages together, `core`, `model`. A package may import only from layers below it, and the stage packages never import each other. `model` never imports `pydantic_ai`.

Settings are read once by `Settings.from_env()`: `REVIEW_AGENTS`, `REVIEW_MAX_CONCURRENCY`, `REVIEW_AGENT_TIMEOUT`, `REVIEW_VALIDATION`, `REVIEW_VERIFICATION`, `REVIEW_CONTEXT_PATHS`, `REVIEW_FORCE`, `REVIEW_REPEAT` and the `AI_CODE_REVIEW_*` credentials.

## Evaluation mode
`REVIEW_REPEAT=<n>` (the `repeat` input) makes `acr run` call `pipeline.repeat`: the pipeline runs `n` times with `post=False`, each iteration in `results/run-<i>/` with every log line copied to its `log.txt`. Iterations share the MR, thread and prior ledger and never see each other. `evaluation.consistency` then matches the open findings of every iteration by place (file, category family, and title, overlapping lines or symbol) and writes `consistency.json` and `consistency.md`: per finding, the iterations it appeared in and its recall; per iteration, the open counts by severity. `acr gate` always reviews in this mode.

## Evaluation harness

`acr eval replay [CASES]` replays saved cases through id assignment, validation and merge, with no model call. `acr.evaluation` sits above the stage packages in the import layers so it can drive them.

A case is a folder under `eval/cases/`:

| File | Content |
|---|---|
| `evidence.json` | an `Evidence` |
| `ledger.json` | optional prior `Ledger` |
| `reports/<agent>.json` | recorded `ReviewOutcome`s |
| `expected.json` | `must` and `must_not` findings, matched on file, category family (any when absent) and overlapping lines or symbol; optional `must_stay` ids and `max_duplicates` |
| `repo/` | optional source files used as the checkout |

`eval/make_cases.py` builds the cases from the pydantic models, so they stay valid when a contract changes; run it after changing a model. Nine cases are synthetic; `mr69-location-audit` replays findings seen on a real MR, with the real line numbers and quotes, as the must and must-not list for the checks. The command prints precision and recall per reviewer and the duplicate count for each case, and exits 1 on a must-not hit, a missed must or a lost `must_stay` id. `tests/evaluation/` replays every case in the test suite.

The review archive loop finds what the live review missed, one window at a time:

1. **Fetch.** `acr fetch-reviews` archives each review job's artifacts under `reviews/<project>/<mr>/<job>/`.
2. **Snapshot.** The same fetch stores the code at each run's head sha once, at `reviews/<project>/snapshots/<head_sha>/tree/` (`acr.fetch.archive.snapshot_tree`), capped by `AI_CODE_REVIEW_SNAPSHOT_MAX_BYTES`.
3. **Analyze.** `acr analyze-reviews` renders the window report.
4. **Audit and judge.** `--audit N` picks up to N runs, the soft decisions first. The blind audit reviews each from its snapshot, or from its staged diffs when there is none, without acr's findings, then labels each defect against them. The verifier audit then rechecks each dropped concern and suggestion. Both write their key of the run's `audit.json` and use the `audit` model. `--judge` scores each run's findings from its artifacts.
5. **Cases.** `acr eval cases-from-audit` drafts eval cases from the audits; a person reviews each one.

`acr eval cases-from-audit [ARCHIVE] --out eval/drafts [--dry-run] [--force]` drafts one case per archived run from its `audit.json`: the blind auditor's `missed`, `under-rated` and `dropped` defects of high or medium confidence and concern or suggestion severity, and the verifier drops labelled `wrong`, become the `must` list, with `decision` request-changes when any is a concern, else comment. The case holds the run's lane reports, its trimmed evidence, a `judge/` folder with the staged diffs of the expected files, and a README with the audit's labels, reasons and confidence. Every file is redacted (tokens, keys, JWTs, credentialed URLs, pre-signed query values) and the output counts the redactions. An existing case is skipped without `--force`; the command never commits, and a person reviews each case before committing it.

## Working on one part

The stage commands work on an existing `results/` folder.

| Command | Does |
|---|---|
| `acr gate` | exit 0 review, 10 skip |
| `acr run` | all stages |
| `acr collect` | collect only |
| `acr review [--agent NAME]` | reviewers, or one |
| `acr validate` | validation on saved reports |
| `acr publish --dry-run` | render the comment without posting |
| `acr eval replay [CASES]` | replay saved cases |
| `acr eval judge [CASES]` | score the judge's misses against the cases with a `judge/` folder |
| `acr eval verifier-audit FOLDER...` | audit the verifier's drops in archived run folders |
| `acr eval cases-from-audit [ARCHIVE] [--out D] [--dry-run] [--force]` | draft eval cases from the archive's `audit.json` files |
| `acr eval consistency [RESULTS]` | recall per finding over a repeat run's `run-<i>/` folders |
| `acr local [REPO] [--target B] [--agents A,B] [--repeat N]` | the whole review of a repository's current branch here, nothing posted; asks which repo under `--repos-dir` (default `..`) when none is given |
| `acr fetch-reviews [--since D] [--until D] [--force]` | archive recent review runs of the instance into the local `reviews/` folder |
| `acr analyze-reviews [--archive-dir D] [--out F] [--judge] [--audit N [--force-audit]]` | render one markdown report for the archived window; `--judge` runs one heavier-model judge pass per run over its archived artifacts (value verdicts and misses in the `## Judge` section); `--audit N` audits up to N runs (the `## Audit` section), and `--force-audit` audits a run again |

Tests: `uv run pytest`; layering: `uv run lint-imports`; hooks: `pre-commit`. Use `set_model_factory` in `acr.agents` to substitute a model in tests.
