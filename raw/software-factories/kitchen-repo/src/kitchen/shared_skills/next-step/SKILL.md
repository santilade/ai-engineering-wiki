---
name: next-step
description: Suggest one next step when the person asks what to do next - read kitchen skills and kitchen status, weigh what the person said they are doing and the current branch, and name one skill or command with a one-sentence reason. Use when the person asks "what next?", "where was I?" or "what should I run?". Writes nothing and runs no loop.
metadata:
  kitchen:
    trigger: the person asks what to do next, or where their work stands
    runtime: persistent-session
    writes: none
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: one next step with its reason is in the session, or the person heard that nothing applies
    evidence: the kitchen skills and kitchen status output and the suggestion in the session
---

# Next step

The person decides what runs next. This skill advises: it reads what the
skills offer and where each loop stands, and suggests one step. It writes
nothing, keeps no notes and runs no loop.

In chat with the person: short sentences, active voice, no filler, one idea
per sentence.

## Procedure

1. `kitchen skills` lists every shipped skill with its trigger and, for a
   skill that belongs to a loop, its status command.
2. `kitchen status` runs each status command at the project root and
   prints its output under a header naming the skills. A failed command
   shows its exit code; read its output, since a failure is often the
   state itself (an unapproved plan, a missing token, several plans and no
   `--slug`). Outside a kitchen project it prints one line; then suggest
   `project-init` only when the person wants kitchen here.
3. Take the session's context: what the person said they are doing, the
   current branch (`git branch --show-current`) and anything already done
   in this session.
4. Match the context to one skill's trigger, or to one command a status
   output points at. Prefer the step that unblocks the person's own work
   over cleanup elsewhere.
5. Reply with one step and one sentence of reason:

   ```
   Next: <skill or command>. <one sentence: why, citing the status line or what the person said>
   ```

   When nothing applies, say so, and name what would make a skill apply.

## Rules

- One suggestion. Offer an alternative only when the person asks for one.
- Never run the suggested loop or command until the person asks for it.
- Never write a file, a note or a memory about the suggestion.
- A status command's output is a fact; do not guess at state it does not
  print. When it cannot tell, suggest the command that would.
- A guard block is final: do not retry what it blocked another way.

## Verification

The session shows both outputs and one suggestion with its reason.
