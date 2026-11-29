# Guard rules

Built in: pushes to protected branches, force pushes, `reset --hard`,
`clean -f`, deleting a protected branch, `stash drop`, any merge (git,
glab, gh, HTTP) are blocked; Atlassian writes, `jira ... --apply`, `mr
create`, `mr push --small`, `mr rerequest --extra-round`, `plan publish`, `architecture draft`, `kitchen
grant` and `git branch -D` on another branch ask (the other `mr` commands pass; `--help` on a `plan` subcommand
always passes); revealing a token's value (`env`, `printenv`, echoing a
token variable, reading a `.env` file) is blocked while commands may use
it; `plan approve` and `plan slice done` are the person's decisions: they
ask in a person's session and are blocked for agents in a guarded role
under their own rule; edits to a project's own checks (pre-commit, CI,
conftest, `AGENTS.md`, `.kitchen/KITCHEN.md`) are blocked for agents in a
guarded role and flagged for people.

**What an ask shows.** Every ask explains itself before the person
approves, in the `writing` skill's short sentences
(`kitchen.core.guard.asks`): what the command does, what it changes (the
branch, the Jira issues, the plan or slice) and whether it can be undone,
then the command, cut at 160 characters, and the rule's name. For `jira
start ... --apply` the guard reads the plans' `jira.json` to name each
issue's Story and Epic. Hermes shows the text as the description of its
approval prompt; the OpenCode plugin passes it as the reason. Any ask is a
block in a one-shot run and for agents in a guarded role: no person is
there to answer.

**Code the agent runs.** The same rules judge code, not only shell lines:
Hermes's `execute_code` and `browser_exec` (Python in `code`), text typed
into a background process with `process_manage` (write, submit), and the
code a shell line hands an interpreter (`python3 -c`, `node -e`, a
`python3 - <<'EOF'` heredoc). The guard reads the text, best effort:

- naming a `.env` file, dumping the environment (`dict(os.environ)`,
  `os.environ.items()`, iterating or printing `os.environ` or `process.env`)
  or printing a token variable is a secret reveal and blocked;
  `os.environ.copy()` and `{**os.environ, ...}` for a child process stay
  allowed;
- an HTTP **write** to Jira or Confluence (a method other than GET, HEAD or
  OPTIONS, or a body: `method="PUT"`, `requests.post`, `data=`, `json=`) is
  blocked when the code names `JIRA_URL`, `CONFLUENCE_URL`, their tokens,
  `/rest/api/`, `/wiki/rest/` or the host of `JIRA_URL` or `CONFLUENCE_URL`;
  the message points to the `jira` command for kitchen-managed issues and to
  the Atlassian MCP tools, whose writes go through the person's Atlassian
  write guard, for the rest. `curl`, `wget` and httpie writes there are
  blocked the same way. Reads pass, flagged toward `jira status` and the
  MCP tools;
- reading `GITLAB_TOKEN` or `CI_JOB_TOKEN` (`os.environ[...]`, `getenv`,
  `process.env`), or HTTP code that sends a `PRIVATE-TOKEN` or `JOB-TOKEN`
  header, a `glpat-` token, or a bearer header to `/api/v4/`, is blocked
  (`gitlab-token-by-hand`); the message points to `mr status --thread`,
  `mr status --threads`, `mr logs` and the other `mr` commands. The shell
  rule blocks `curl` with those headers or `$GITLAB_TOKEN`, and `curl`
  reading headers from a file (`-H @file`, `-K`, `--config`) outside a Jira
  or Confluence read. Code run through `uv run python` is judged the same;
- shell lines the code runs (`subprocess`, `os.system`) get the shell
  rules, a merge endpoint is blocked, and a guarded role sends no HTTP
  write;
- a file write, move or removal (`open(..., "w")`, `Path.write_text`,
  `shutil.copy`, `os.remove`, ...) with a kitchen core path among the
  code's string literals is blocked as a core write.

`hermes_tools` calls made from inside `execute_code` reach the guard as tool
calls of their own. The Hermes hook matcher `kitchen setup` writes covers
these tools, and `kitchen doctor` fails when it leaves one out. OpenCode has
no code tool of its own (code runs through `bash`), and its guard plugin
sees every tool call.

Kitchen core is read-only to agents: the chain skills `kitchen setup` copies
to `~/.config/kitchen/skills` (and OpenCode's links to them), the guard
launcher, `~/.config/kitchen/guard.yaml`, the widgets, the OpenCode guard
plugin (in `~/.config/kitchen/opencode` or `~/.config/opencode`) and the
installed package. Writes there are blocked from every tool:
`skill_manage` on a chain skill's name, `write_file`, `patch`, and shell
writes (redirections, `sed -i`, `tee`, `cp`, `mv`, `rm`, ...). What an agent
learns about a chain skill goes in a **wrapper skill** it owns, in
`~/.config/kitchen/local/skills/<skill>-local/SKILL.md`, whose front matter
names the skill it `extends` and the `base` it was written against (the
first 12 hex digits of that `SKILL.md`'s sha256). A wrapper adds guidance;
it never removes or skips a step of the skill it extends (skill
`skill-wrappers`). Setup creates that folder, registers it with Hermes
(`skills.external_dirs`, after the chain skills) and links each wrapper into
OpenCode's skills, and never writes inside it. `kitchen doctor` lists the
wrappers with their base skill and age, warns on a wrapper whose base
changed since, and warns on an installed chain skill that differs from
kitchen's (`kitchen setup` restores it). `kitchen.core.skills.wrappers.find` enumerates
the wrappers for any later reader, such as a retro taking them as lessons.

Owners add rules without touching Python. In a project's `.kitchen/KITCHEN.md`:

```yaml
guard_rules:
  - name: no-jira-delete
    decision: block            # allow | ask | block
    tool: "mcp*jira_delete*"   # globs on tool name, command, path
  - name: docs-need-a-look
    decision: ask
    path: "docs/**"
```

Personal rules go in `~/.config/kitchen/guard.yaml` under `rules:`. Order of
precedence: project, then personal, then built-in; first match wins.

How "ask" reaches a person: Hermes routes it to its approval gate, OpenCode keeps its own permission prompt when it
was going to ask anyway and otherwise blocks with a message to run the step by
hand.
No one can answer in a one-shot run (`hermes -z`, `hermes chat -q`), so
there every ask is a block telling you to run the step in an interactive
session; the same holds for guarded roles (`KITCHEN_ROLE=worker`), and
an agent role (any `KITCHEN_ROLE`) may not pass `mr push --small` or `mr
create --small`.

## Grants: asks that run unattended

A **grant** is your pre-approval of named asks, so a cron job or a
one-shot run can do them without you. It names guard rules (the name every
ask ends with, such as `mr-create`, `jira-apply` or `plan-publish`),
an optional plan or branch scope, an expiry (at most 7 days), you and a
reason:

```bash
kitchen grant mr-create jira-apply --for 2h --plan DEMO-7 --reason "nightly MR loop"
kitchen grant mr-create --until 2026-11-03T08:00:00+01:00 --branch "feature/*" --reason "overnight MRs"
kitchen grant --list               # the valid grants with their expiry
kitchen grant --revoke NAME        # remove one
```

Each grant is one JSON file in `.kitchen/grants/<name>.json` of the
checkout, ignored by git (`kitchen.core.formats.grants` documents the format and
how `--plan` and `--branch` match). While it lasts, an ask whose rules it
names, in its scope, is an allow in your session and in one-shot runs; a
line with several asks needs every one granted. A grant never waives a
block, never frees an agent in a guarded role (`worker`),
and can never name `unclassified-subcommand`, `plan-approve` or
`grant-write`; `never_grant: [rule, ...]` in `.kitchen/KITCHEN.md` adds
rules no grant may name. Agents cannot write grants: `kitchen grant` and
writes to `.kitchen/grants/` ask in your session and are blocked for agent
roles. Each waived ask is appended to the signal journal as a
`grant-used` signal naming the grant, the rule and the tool call, and
`kitchen doctor --project` lists every valid grant as a warning.
