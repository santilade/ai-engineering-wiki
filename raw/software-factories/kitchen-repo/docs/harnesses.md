# Harnesses

How kitchen keeps its own setup in each harness, apart from your usual one.

## Hermes: the kitchen profile

In Hermes, kitchen lives in its own profile, `kitchen`, at
`~/.hermes/profiles/kitchen`; your default Hermes stays as it was. Start
kitchen sessions with:

```bash
hermes -p kitchen --accept-hooks   # once, to approve the guard hook
hermes -p kitchen                  # every session after that
```

`hermes profile alias kitchen --name <name>` adds a shorter command for it.
Setup passes `--no-alias` when it makes the profile because the alias
`kitchen` would shadow the kitchen CLI.

The profile has its own config.yaml, .env, skills, memory, sessions and
hooks. Tokens for kitchen sessions go in its `.env`. A token you add to
`~/.hermes/.env` later does not reach the profile.

When the profile is missing, `kitchen setup --harness hermes` makes it with
`hermes profile create kitchen --clone-from default --no-alias`, so it starts
with your model, providers, tokens, other hooks and SOUL.md. Then, in the
profile only:

- your own and hub-installed skills are removed (the default keeps them),
  and bundled skills you edited are reset to stock;
- every bundled skill that is not on the keep list in
  `src/kitchen/core/templates/harness/hermes-profile.yaml` is disabled;
- `skills.external_dirs` keeps only kitchen's folders;
- `memories/USER.md` is emptied, and `memories/MEMORY.md` (facts about this
  machine) is kept. `--fresh-memory` empties it too.

After that it installs kitchen into the profile. If the default profile
still holds kitchen pieces (kitchen's `skills.external_dirs` entries, the
kitchen-guard hook, the widget links), setup removes those and nothing else,
and prints each removal. Before each config.yaml edit it saves a copy in
that home's `backups/config/`. A later run does not clone again or remove
skills, so skills the agent wrote in the profile stay. It disables only
bundled skills that are new since the last run, as recorded in
`.kitchen-bundled-seen`, so a skill you enabled again stays enabled.
`--dry-run` prints all of this and changes nothing.

Setup needs the `hermes` CLI to create the profile. If `HERMES_HOME` names a
profile (`.../profiles/<name>`, which is what a `hermes -p` session sets),
setup and doctor use that profile. For any profile other than `kitchen`,
setup installs into it as it is, creates nothing and leaves the default
alone. `kitchen doctor` checks the kitchen profile, also from inside a
default-profile session, and warns about kitchen pieces left in the
default.

## OpenCode: the kitchen config

OpenCode has no profiles, so kitchen keeps its OpenCode pieces in a config
folder of its own, `~/.config/kitchen/opencode`, and a launcher points
OpenCode at it. Start kitchen sessions with:

```bash
opencode-kitchen                 # takes the same arguments as opencode
```

`opencode-kitchen` is installed with the kitchen package, next to `kitchen`
on PATH. It runs `opencode` with:

- `OPENCODE_CONFIG_DIR=~/.config/kitchen/opencode`, which OpenCode loads
  after `~/.config/opencode`, the project's `.opencode` folders and
  `~/.opencode`;
- `OPENCODE_DB=opencode-kitchen.db`, so kitchen sessions live in their own
  database in OpenCode's data folder and `opencode` alone does not list them;
- `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1`, which hides the skills in
  `~/.claude/skills` and a project's `.claude/skills`.
  `OPENCODE_DISABLE_EXTERNAL_SKILLS` stays unset, since it would also hide a
  project's `.agents/skills`, so skills in `~/.agents/skills` still load.

What is kitchen's alone: the kitchen-guard plugin, the links to the chain
and wrapper skills, the map plugin in that folder's `tui.json`, and the
session database. What is shared: `OPENCODE_CONFIG_DIR` adds a folder and
replaces none, so your `~/.config/opencode` (opencode.json, plugins, skills,
agents, AGENTS.md, tui.json) still loads in kitchen sessions, credentials
are the same, and the environment is the shell's, so tokens kitchen's skills
need go in your shell profile. OpenCode keeps no agent memory to separate.

`kitchen setup --harness opencode` writes the folder, then removes from
`~/.config/opencode` exactly what kitchen put there: `plugins/kitchen-guard.js`
when its first line is kitchen's, the skill links that point into
`~/.config/kitchen/skills` or `~/.config/kitchen/local/skills`, and the map
plugin entry in `tui.json`, which it backs up first as
`tui.json.kitchen-bak.<YYYYMMDD-HHMMSS>`. Every removal is printed; nothing
else is touched. A `tui.jsonc` is never rewritten: setup names the entry to
remove by hand. Re-runs change nothing that is already in place, and
`--dry-run` prints all of it and changes nothing.

The separate folder needs OpenCode 1.18.32 or later (`harnesses.opencode`
in `src/kitchen/core/templates/tools.yaml`, read from `opencode --version`). With
an older OpenCode, or one whose version cannot be read, setup installs
kitchen into `~/.config/opencode` as before and prints a note saying so.
If `OPENCODE_CONFIG_DIR` is set, as inside an `opencode-kitchen` session,
setup and doctor use that folder. `kitchen doctor` checks the folder, the
launcher, and warns about kitchen pieces left in `~/.config/opencode`, which
every OpenCode session would still load.
