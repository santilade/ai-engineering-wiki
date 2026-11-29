---
name: research
description: Answer one factual question from primary sources and write the findings, each claim cited, to a markdown file in the plan folder. Use for a pathfinder research node, or when the person wants reading done in the background.
metadata:
  kitchen:
    trigger: a fact outside the working directory blocks a decision
    runtime: delegated-subagent
    writes: buffer
    buffer: .kitchen/plans/<slug>/research/
    budget: {turns: 0, minutes: 30}
    exit: the findings file exists and answers the question, or says what could not be found
    evidence: .kitchen/plans/<slug>/research/<name>.md
---

# Research

Adapted from Matt Pocock's `research` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

Run in a subagent, so the reading stays out of the person's session.

1. Read the question. For a pathfinder node it is the node's
   `## Question`; claim the node first with `plan node claim <n>`.
2. Investigate against **primary sources**: official docs, source code,
   specs, first-party APIs, the project's own code and history. Follow every
   claim back to the source that owns it, not a write-up of it.
3. Write `.kitchen/plans/<slug>/research/<node-file-name>.md`:
   - the question, verbatim;
   - the answer in two or three sentences;
   - the findings, each with its source (URL with a date, or a path and
     line);
   - what you could not find or verify.
4. For a pathfinder node, write the short answer under `## Answer` in the
   node with a link to the findings file, then
   `plan node close <n> --gist "<one line>"`.

Once you have written the findings file and the node answer, stop. The same
call with the same arguments twice means the answer is not there: write that
you could not find it, and stop.

Write the findings and the node answer by the `writing` skill. In chat with
the person: short sentences, active voice, no filler, one idea per sentence.

## Pitfalls

- Deciding. Research surfaces facts; the decision belongs to a grilling
  node with the person.
- Citing a blog post for what the vendor's docs say.
- Writing outside the plan folder: on a planning branch the guard blocks it.
- Working around a guard block or a missing variable. A block is final;
  a missing variable goes to the person by name, and a credential other
  than the one the person approved needs asking first, even read-only.
