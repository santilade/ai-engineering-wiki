---
type: grilling
status: closed
blocked_by: [1, 3]
claimed_by: ""
gist: "Coordinator writes the slice brief (plan facts, GitNexus context, blockers' reports,\
  \ accepted doubts); non-blocking doubts are triaged after; a blocking question waits\
  \ on the person and resumes the same implementer session; failed attempts retry\
  \ with the failure or a rewritten brief; splits are the person's"
---
# What the Coordinator decides

## Question

What does the Coordinator decide in the implementation loop (each slice's part of the brief, triage of doubts, next step after a failed attempt, when to ask the person), from which inputs, and what does the `implementation-loop` skill tell it to do at each step?

## Answer

Decided with the person, 2026-10-25.

- The slice's part of the brief, kept short: the slice's build text, its ACs
  with their test seams, the plan decisions and exclusions that touch it;
  GitNexus context for the symbols it will touch and the files to read first;
  what its blockers built, from their implementer reports; doubts accepted on
  earlier slices that this one must follow.
- A doubt the implementer can settle with a sensible choice does not stop it:
  it makes the choice, records it as a doubt and goes on. The Coordinator
  triages doubts after the report: accept, send back as rework, or ask the
  person.
- A blocking question ends the implementer's run with a report naming the
  question; the slice goes to waiting. The Coordinator asks the person in the
  session at once and keeps other slices going.
- The answer goes back to the same implementer: `implement` resumes its
  harness session (Hermes `--resume`, OpenCode `--session`) with the answer,
  in the same attempt. If the resume fails, a new attempt starts with the
  answer in the brief; the slice branch keeps the work. Time waiting on the
  person does not count toward the 60-minute limit.
- After a failed attempt the Coordinator starts the next one with the failure
  added to the brief, or rewrites the brief when the implementer misread the
  slice. Splitting a slice changes the plan, so it is a question for the
  person.
- The Coordinator asks the person for plan-changing doubts, doubts it cannot
  settle, blocking questions and stuck slices. It never writes code, edits
  plan.json, approves, dispatches or merges.
