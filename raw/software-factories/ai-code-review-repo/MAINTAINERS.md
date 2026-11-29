# ai-code-review — admin & maintenance

Two audiences: **instance admins** (one-time setup) and **central-repo
maintainers** (the `acr` package, reviewer prompts, template). Consumers read [README.md](README.md).

---

## Instance setup (one-time)

Do this once; afterwards any project onboards via the README's three steps.

**1. Bot identity** — group access token on `ai-hub` (Group → Settings → Access
tokens): name **Automatic Code Review**, role **Developer**, scope **`api`**.
Note the generated `group_<id>_bot` username — consumers need it to invite the bot.

**2. Instance CI/CD variables** (Admin → Settings → CI/CD → Variables; leave
**Protect** off — MR pipelines run on feature branches):

| Variable | Value | Mask |
|---|---|---|
| `AI_CODE_REVIEW_LITELLM_BASE_URL` | `http://ablooltllm01-t.global.cashmgmt.net:4000/v1` | — |
| `AI_CODE_REVIEW_LITELLM_API_KEY` | key for that endpoint | ✅ |
| `AI_CODE_REVIEW_GITLAB_TOKEN` | the bot token from step 1 | ✅ |

The job reads further optional variables, all with defaults:
`AI_CODE_REVIEW_MODEL` (model for the reviewers' investigation),
`AI_CODE_REVIEW_REPORT_MODEL` (model for the tool-less finishing step after a run hits
its budget) and `AI_CODE_REVIEW_VERIFY_MODEL` (model for the verifier and the summary);
their defaults are the three deployments named in `src/acr/core/settings.py`, which is
where a model change for every consumer is made,
`REVIEW_OUTPUT_MODE` (`tool`, `native` or `prompted`: how reviewers return
structured output), `REVIEW_REQUEST_LIMIT` and `REVIEW_TOOL_CALL_LIMIT` (per-agent
model-request and tool-call caps), `REVIEW_VERIFY_MAX` (concerns the verifier
re-checks per run), `REVIEW_SAMPLE_SPLIT_LINES` (added lines from which a sampled
reviewer's samples split the changed files; 0 turns it off) and `REVIEW_FORCE=1` (review regardless of reviewer state).
The full list lives in `src/acr/core/settings.py`. `REVIEW_AGENTS`,
`REVIEW_MAX_CONCURRENCY`, `REVIEW_AGENT_TIMEOUT`, `REVIEW_VALIDATION`,
`REVIEW_VERIFICATION` and `REVIEW_CONTEXT_PATHS` are set from the component inputs.

**3. Visibility** — set this repo **Internal** (Settings → General → Visibility).
Lets any consumer resolve the `include:` and clone the package at runtime.
Nothing here is secret.

**4. Consumer access to this repo** — depends on the consumer's mode:

- **Image mode (recommended)** — consumers pull the runtime image from this
  project's Internal Container Registry with a `read_registry` deploy token,
  distributed as a group `DOCKER_AUTH_CONFIG` variable. Set up once:
  1. **Deploy token** — this repo → Settings → Repository → Deploy tokens, scope
     **`read_registry`**. Copy the username + token (shown once).
  2. **Encode** — `printf '%s:%s' <user> <token> | base64 -w0`.
  3. **Variable** — on the consumer group, add CI/CD variable `DOCKER_AUTH_CONFIG`
     (Protect off), value
     `{"auths":{"git.loomis.com:4567":{"auth":"<base64 from step 2>"}}}` (the host
     is `$CI_REGISTRY`, with the registry port).
- **Clone mode** — the default `python:3.12-slim` image installs git and ripgrep
  when missing, clones the repo and `pip install`s it. Consumers authenticate with
  their `CI_JOB_TOKEN` (add them to the job-token allowlist: Settings → CI/CD →
  Job token permissions) or with a `read_repository` deploy token exposed as
  `AI_CODE_REVIEW_SOURCE_USER` / `AI_CODE_REVIEW_SOURCE_TOKEN`, which needs no
  allowlist entry.

**5. CI/CD Catalog** — Settings → General → toggle **CI/CD Catalog project** on.
Needs ≥1 release to appear (see [Shipping](#shipping)); the listing shows the README.

**Token rotation** — `AI_CODE_REVIEW_GITLAB_TOKEN` expires yearly; when it does,
every consumer breaks at once. Rotate the token and the variable before expiry.

---

## Maintaining the central repo

**Update a reviewer** — reviewer definitions live in the `acr` package under
`src/acr/`. Edit them on a branch and MR into `develop`.

**Self-test** — `.gitlab-ci.yml` includes the template with `source_repo: ""`, so
an MR here runs the **branch's own** template and package (`pip install` from the
checkout), not `main`'s. The pipeline also runs the maintainer-only `pre-commit`
and `test` jobs on the `ai-hub` runner tag; `test` publishes
`junit.xml` and `coverage.xml`.

**Local development** uses [uv](https://docs.astral.sh/uv/):

```sh
uv sync                              # create .venv from uv.lock
uv run pytest                        # tests
uv run coverage run -m pytest        # tests with coverage
uv run lint-imports                  # import-direction contracts
uv run mypy                          # type check
uv run pre-commit install            # run ruff, mypy, uv-lock and lint-imports on commit
uv run pre-commit run --all-files    # the same checks over the whole tree
```

The model endpoint is not needed: tests use pydantic-ai's test and function
models and a fake GitLab client. Each pipeline stage can be run by hand against an
existing `results/` folder (`acr collect`, `acr review`, `acr validate`,
`acr publish --dry-run`), and `acr local <repo>` reviews a branch checked out on
your machine end to end without GitLab; it needs `AI_CODE_REVIEW_LITELLM_BASE_URL`
and `AI_CODE_REVIEW_LITELLM_API_KEY` in the environment.

**Re-runs** — the `ai-code-review` job runs on every MR pipeline and asks
`acr gate` whether a review is due. The first pipeline on an MR reviews it. To get
another review, re-request one from the review account in the MR's Reviewers
field; the next pipeline sees the account in the `unreviewed` state and reviews
again. Otherwise the job exits successfully with a one-line explanation. Set
`REVIEW_FORCE=1` on a pipeline to review regardless. `acr gate` exits 0 when a
review is due, 10 to skip and anything else on an error, in which case the review
runs anyway.

**Verify a change** — branch, add throwaway code that trips the target reviewer
(e.g. a hardcoded key for security), MR into `develop`, read the posted comment.
MRs into `main` skip review. Narrow `inputs.agents` to one agent for fast runs.
`validation` and `verification` default to `enforce`; set them to `shadow` to
record what would change in `results/` and leave the report as is.

How reviews, merge, and the feedback loop actually work: [ARCHITECTURE.md](ARCHITECTURE.md).

---

## Shipping

Consumers track `main`, not versions — every ref (`@~latest`, `@main`, a tag)
clones `source_ref` (default `main`), so they all run current code. A release tag
only registers a Catalog entry; it never freezes behavior.

**Ship = merge `develop → main`:**

1. Branch off `develop`, MR into `develop` (self-test reviews your diff), merge.
2. Merge `develop → main` (skips review by the release-train rule).

On promotion the change reaches **every** consumer on their next run, and
`build-image` republishes the `:latest` image. Announce breaking changes
(removed/renamed reviewer, new required input) before promoting.

**Runtime image** — the `Dockerfile` builds `python:3.12-slim` with git, ripgrep,
universal-ctags and the `acr` package (no node, no opencode); `build-image` (kaniko) pushes to this project's registry:
`:latest` + `:<sha>` on `main`, `:<version>` + `:<sha>` on a semver tag.
Self-publishing; writing to the own registry needs no allowlist. Image-mode
consumers pull it with the `read_registry` deploy token from instance setup step 4.

**Catalog release (optional)** — the Catalog needs ≥1 release, and only the
`release` **CI keyword** publishes (not the Releases UI). Tag `main` with semver:

```sh
git tag -a 1.0.0 -m "release notes" main && git push origin 1.0.0
```

The tag pipeline runs `release` (Catalog entry; notes = the tag annotation) and
`build-image` (`:1.0.0`). Re-tag whenever; cadence is yours. `release` uses
`registry.gitlab.com/gitlab-org/release-cli` — mirror it internally if the
instance can't pull external images.

---

## Layout

See the file map in [ARCHITECTURE.md](ARCHITECTURE.md#file-map). Additions on top
of it: `Dockerfile` and `.dockerignore` (pre-baked runtime image), the
`build-image` job in `.gitlab-ci.yml`, and `ci.yml` (legacy include shim that
forwards the same inputs to the component).
