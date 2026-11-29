---
name: skill-wrappers
description: Keep what you learn about a kitchen skill in a wrapper skill you own, never in the kitchen skill itself. Use when a kitchen skill (push-gate, mr-loop, gitflow, any skill in ~/.config/kitchen/skills) missed something you had to work out, or when the guard blocks an edit to kitchen core.
metadata:
  kitchen:
    trigger: a lesson about a kitchen skill, or a kitchen-core block from the guard
    runtime: persistent-session
    writes: none
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the lesson is in a wrapper whose base matches the skill it extends
    evidence: the wrapper's SKILL.md; kitchen doctor lists it
---

# Skill wrappers

Kitchen's skills, hooks, guard and rules are core. You read them; you never
change them. The skills in `~/.config/kitchen/skills` are copies `kitchen
setup` makes and restores, and the guard blocks every write there
(`skill_manage`, `write_file`, `patch`, and shell writes) with
`kitchen-core`. Changing what a kitchen skill requires is the person's
decision, made in kitchen's own repository.

What you learn about a kitchen skill goes in a **wrapper**: a skill of your
own in `~/.config/kitchen/local/skills/`. That folder is yours. Setup never
writes, moves or deletes anything in it, the guard lets you write there,
and Hermes and OpenCode load it next to the kitchen skills.

Write the wrapper's description and lessons by the `writing` skill. In
chat with the person: short sentences, active voice, no filler, one idea
per sentence.

## The wrapper

One folder per skill it extends, `<skill>-local`, holding a `SKILL.md`:

```markdown
---
name: push-gate-local
description: Use with push-gate. What this wrapper adds, in one line.
extends: push-gate
base: 3f2a9c81d0e4
---

# push-gate: local notes

- One lesson per bullet: the rule, then why.
```

- `name` is never the kitchen skill's own name, so both stay listed.
- `extends` names the kitchen skill.
- `base` is the first 12 hex digits of the sha256 of the kitchen skill's
  `SKILL.md` when you wrote the wrapper:
  `sha256sum ~/.config/kitchen/skills/push-gate/SKILL.md | cut -c1-12`.
  `kitchen doctor` warns when the kitchen skill has changed since; then
  read both again, drop what the kitchen skill now says itself, and record
  the new base.

A wrapper **adds** guidance: an environment detail, a failure and what it
means, a command that helps. It never removes, reorders, loosens or skips a
step of the skill it extends, and never a safety step: the push gate's
checks, the guard, the secret rules, a person's approval. Where the two
disagree, the kitchen skill wins.

## Procedure

1. Read the kitchen skill and, when there is one, its wrapper.
2. No wrapper yet: create it with `write_file` at
   `~/.config/kitchen/local/skills/<skill>-local/SKILL.md`, with the front
   matter above. Not with `skill_manage create`, which puts a skill in the
   harness's own folder.
3. A wrapper already there: `skill_manage patch` on `<skill>-local`, or
   `patch` the file. When doctor called it stale, update `base` too.
4. When you follow a kitchen skill, read its wrapper with it.

## Pitfalls

- Editing the kitchen skill itself, with any tool. The guard blocks it, and
  setup would overwrite it anyway.
- A wrapper named like the kitchen skill: it would hide the kitchen skill.
- A lesson that is really a change to what kitchen requires (a step that
  is wrong, a check to drop). Tell the person; it belongs in kitchen.
- Secrets in a wrapper. Name the variable, never its value.
