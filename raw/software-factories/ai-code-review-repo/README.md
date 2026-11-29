# ai-code-review

AI-assisted MR review for your GitLab project.

Several AI reviewers, each with its own lane, read the merge request and post one comment. They run as one CI job, backed by our internal models.

Curious how it works under the hood? See [ARCHITECTURE.md](ARCHITECTURE.md).

## Onboarding your project

### 1. Firewall request

File a ticket to Global IT Operations to let your runner pool reach
LiteLLM.

- **Source:** GitLab runners tagged `<your-team's-runner-tag>` (or the runners' IP/subnet if they're untagged)
- **Target:** <http://ablooltllm01-t.global.cashmgmt.net:4000/v1>
- **Protocol/port:** TCP/4000 (HTTP)
- **Direction:** Outbound

### 2. Invite the bot

Project (or Group) → Settings → Members → Invite member → search for
**AI Code Review** (`@group_2186_bot_9e9d8eb3c38cce524829dc7dd4844428`) →
assign role **Developer** → Invite.

The bot needs Developer to post MR comments via the API.

If a whole team is adopting at once, invite the bot at group level
instead of per-project.

### 3. Let your runners pull the runtime image

Only needed with the pre-baked image (`source_image` above). With the default `python:3.12-slim`, the job installs `git` and `ripgrep` and then clones and installs `acr` from the source repo, which needs a deploy token in `AI_CODE_REVIEW_SOURCE_USER` / `AI_CODE_REVIEW_SOURCE_TOKEN` (or a job-token allowlist entry).

On your group (Settings → CI/CD → Variables), add variable
**`DOCKER_AUTH_CONFIG`** (Protect off), with value:

```json
{"auths":{"git.loomis.com:4567":{"auth":"<base64>"}}}
```

The AI-Hub team provides the full value.

### 4. Wire up `.gitlab-ci.yml`

Add the `review` stage to your project/s and `include:` block:

```yaml
stages:
  # - ... (Any other stages your pipeline already has)
  - review

include:
  - component: $CI_SERVER_FQDN/ai-hub/ai-code-review/review@~latest
    inputs:
      runner_tags: [my-team-pool]    # your runner pool's tag(s); omit if your runners run untagged jobs
      source_image: $CI_REGISTRY/ai-hub/ai-code-review:latest   # pre-baked image; omit to use python:3.12-slim
```

`runner_tags` pins the review job to a runner pool with egress to LiteLLM.
Omit it (defaults to `[]`) if your runners already run untagged jobs — the job
then runs untagged like the rest of your pipeline. In that case, scope the
firewall request (step 1) by your runner's IP instead of a tag.

If your pipeline has other jobs (build, lint, tests, …), we recommend
making `review` the **last stage**. Fail fast on broken builds or tests
and don't spend time reviewing a change that isn't passing CI yet.

The job needs three CI/CD variables, normally set once at group level by the AI-Hub team: `AI_CODE_REVIEW_LITELLM_BASE_URL`, `AI_CODE_REVIEW_LITELLM_API_KEY` and `AI_CODE_REVIEW_GITLAB_TOKEN`. See [MAINTAINERS.md](MAINTAINERS.md).

## Using the reviewer

Driven from the MR and the pipeline; no config changes needed.

- **Opening an MR.** The first review runs automatically on the MR pipeline. Draft MRs are skipped until marked ready, and MRs targeting `release` or `main` are not reviewed.
- **Reviewing again.** Re-request a review from the review account in the MR's **Reviewers** list. The next pipeline reviews again; the review account is added to the list when it posts. Pipelines started without a re-request do not review again.
- **One comment.** Each review is a single MR comment: a summary, one section per reviewer, follow-ups, and what was closed. A later review builds on the earlier one, so the comment reads as one evolving thread.
- **Replying.** Reply in the comment's thread. A reply is read by every later review as guidance: accept a known gap ("legacy path isn't tested; ignore for now") or state a preference ("prefer the existing base provider over a new client here"). Only replies from project members count; bots and the review account are ignored.
- **Dismissing one finding.** Every finding has a reference such as `tests-2`. Reply `<ref>: <reason>`, for example `tests-2: this is intentional`, and that reviewer closes the finding as dismissed, quoting your reply. A dismissal is only accepted when it cites a real reply.

Terms in the comment:

| Term | Meaning |
|---|---|
| open | Raised and not yet handled; carried into the next review. |
| ✅ resolved | The code changed and now handles it. A reviewer's `resolved` is only accepted when the anchored code changed since the finding was last seen. |
| 🔍 refuted | The verifier showed the finding was wrong. Closed, not fixed. |
| 🔕 dismissed | Closed on a reply from a person. Not fixed. |
| ↩️ withdrawn | The reviewer no longer stands by its own finding; its note says why. Like a dismissed finding, it is not raised again while the lines stay the same. |
| pre-existing | The finding is on a line the MR does not add. It stays in the review with this label, so you can decide whether it belongs in this MR. |
| follow-up | A finding in a file the MR does not change and that is unrelated to the changed code. It is listed separately as an idea for later, not as part of the review. |

The verdict follows the open findings: any open concern requests changes (`🚩 request-changes`), any open suggestion makes it `💡 suggestion`, otherwise it is `✅ clean`. Minor findings and praise do not change it; a reviewer with only minor findings open is marked `✅ minor notes`. The comment opens with the decision and the count of open findings, and a change of 400 added lines or more gets a note on its size at the end (large above 1,000 added lines or 50 files). The job is `allow_failure`: it never blocks a pipeline.

## Customising

Optional; the defaults work as-is. Set these in `inputs:`.

| Input | Default | Meaning |
|---|---|---|
| `agents` | `scope,design,functionality,complexity,readability,tests,security` | Reviewers to run, comma- or space-separated string. |
| `max_concurrency` | `9` | Ceiling on concurrent reviewer runs, samples included (the functionality reviewer runs three). A queued run adds its full runtime. |
| `agent_timeout` | `1200` | Per-reviewer wall-clock cap in seconds; a hung run is cancelled and reported as failed, never retried. `0` disables. |
| `validation` | `enforce` | Deterministic checks on findings: `off`, `shadow`, `enforce`. |
| `verification` | `enforce` | Adversarial second pass over open concerns not yet verified: `off`, `shadow`, `enforce`. |
| `context_paths` | `ai-review-context` | Paths whose text files are shown to the reviewers as extra context (see below). |
| `repeat` | `0` | Evaluation mode: run the review this many times on the same commit, post nothing, keep every iteration under `results/run-<i>/` and write `results/consistency.md` with each finding's recall (see below). |
| `runner_tags` | `[]` | Tags of the runner pool with egress to LiteLLM. |
| `source_repo` | `ai-hub/ai-code-review` | Repo cloned and installed when the image has no `acr`. |
| `source_ref` | `main` | Ref of `source_repo` to clone. Independent of the include ref. |
| `source_image` | `python:3.12-slim` | Runtime image; the pre-baked image already contains `acr`, git and ripgrep. |

`enforce` applies what validation and verification decide. `shadow` records what they would drop or downgrade in `results/` and only adds labels and notes to the comment, for trying out a change to the checks. `off` skips the stage.

### Evaluation mode

Set `repeat: "10"` on the include (on a branch, or on a project with a `rules:` block) to measure how stable the reviewers are. The job runs the whole review ten times on the same commit. Every iteration sees the same MR, the same thread and the same earlier reviews, and none sees the others; nothing is posted. Each iteration keeps its own `results/run-<i>/` with `comment.md`, `findings.json`, reports, transcripts and `log.txt`. `results/consistency.md` lists every distinct finding with the number of iterations it appeared in; `acr eval consistency results/` prints the same table from a downloaded artifact.

### Reviewer overlays and conventions

Both are read from the **target branch**, so a change takes effect after it is merged.

- **Reviewers.** Add `.md` files to `.gitlab/cicd/automatic-code-review/agents/`. A file named like a default reviewer (for example `security.md`) overrides it; a new name adds a reviewer, which must also be listed in `inputs.agents`. A file has YAML front matter (`name`, `categories`, `context`, `tools`) followed by the instructions; the built-in files in `src/acr/agents/definitions/` are examples.
- **Conventions.** `.gitlab/cicd/automatic-code-review/conventions.md` holds your team's rules, up to 8,000 characters; every reviewer receives it as "Team conventions". If the rules already live in a file such as `AGENTS.md` or `CLAUDE.md`, make `conventions.md` a single line with that file's path (relative to the repo root, or a git symlink) and the linked file is used instead. One hop only; the linked file is read from the target branch too.

```yaml
inputs:
  agents: "scope,design,functionality,complexity,readability,tests,security,api-contracts"
```

## Giving the reviewers your CI results

Reviewers do not run your tests. They read the reports that earlier jobs leave behind. Files are recognised by content, among the files that exist in the job's workspace but are not committed, which are the files listed under `artifacts:paths` of earlier-stage jobs. `review` should therefore come after the jobs that produce them. Files under `results/`, `.git/`, `node_modules/` and similar are skipped.

| Report | What the reviewers get |
|---|---|
| JUnit XML (test results) | totals and each failing test with its message |
| Cobertura XML or LCOV (coverage) | which of the MR's added lines no test executed, shown with their code |

Either one helps; both is best. Your test code doesn't change, only how the test job runs and what it keeps:

1. **Have your test job write the reports.** Most tools need a flag or a line of config:

   | Stack | Test results (JUnit XML) | Coverage |
   |---|---|---|
   | pytest | built in: `--junitxml=junit.xml` | coverage.py: `coverage xml` (Cobertura) |
   | Jest | add the `jest-junit` package | built in: `--coverage` writes `coverage/lcov.info` |
   | Karma (Angular) | add `karma-junit-reporter` to `karma.conf.js` | `karma-coverage` with an `lcov` or `cobertura` reporter |
   | Gradle / Maven | written by default (`TEST-*.xml`) | JaCoCo XML isn't supported yet |

2. **List the report files under `artifacts:paths`.** `artifacts:reports` alone isn't enough: it feeds the MR widgets, but later jobs don't download it.
3. **Run the test job in a stage before `review`.**

```yaml
unit-tests:
  stage: test
  script:
    - npm test -- --ci --reporters=default --reporters=jest-junit --coverage
  artifacts:
    when: always
    paths:                       # what the review reads
      - junit.xml
      - coverage/lcov.info
    reports:                     # optional, for the MR widgets
      junit: junit.xml
```

You don't tell the review the file names: it recognises reports by their content. The `tests` reviewer uses them as evidence, and validation checks coverage claims against the same data.

### Any other text

A text file written by an earlier job under `ai-review-context/` reaches every reviewer; under `ai-review-context/<reviewer>/` it reaches only that reviewer (for example `ai-review-context/security/`). Files are treated as data, never as instructions, and are truncated at 20,000 characters. Committed files are ignored.

```yaml
dependency-audit:
  stage: test
  script:
    - mkdir -p ai-review-context/security
    - npm audit --omit=dev > ai-review-context/security/npm-audit.txt || true
  artifacts:
    paths:
      - ai-review-context/
```

All built-in reviewers declare `ci_extra` in their `context` front matter. A custom reviewer must do the same to see these files.

### A kitchen plan

When the MR title leads with a Jira key (`AIH-123: Add the retry queue`) and the target branch holds a plan under `.kitchen/plans/<folder>/` whose `plan.json` `ticket` is that key, or whose `jira.json` maps a story or slice to it, the plan's problem, acceptance criteria and out of scope reach the `functionality`, `scope` and `tests` reviewers as data. No key or no matching plan, and the review runs without it. A custom reviewer declares `plan` in its `context` front matter to see it.

More on how a review works: [ARCHITECTURE.md](ARCHITECTURE.md).
