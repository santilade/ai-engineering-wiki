---
name: domain-modeling
description: Build and sharpen the project's domain language while designing - challenge terms against the ontology, sharpen fuzzy words, test relations with concrete scenarios, and record terms and hard decisions the moment they settle. Use when terminology comes up, when editing .kitchen/ontology.md, or when recording an ADR.
metadata:
  kitchen:
    trigger: a design conversation that touches the project's terms or a hard-to-reverse decision
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: settled terms are in the ontology and qualifying decisions are ADRs
    evidence: .kitchen/ontology.md and docs/adr/ in the same MR as the work
---

# Domain modeling

Adapted from Matt Pocock's `domain-modeling` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

This is the active discipline: changing the model, not just reading it.
Reading the ontology for vocabulary is something every skill does; this
skill is for when the words themselves are being decided.

Write ontology entries and ADRs by the `writing` skill. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

## Files

- **The ontology** is the file named by `ontology` in `.kitchen/KITCHEN.md`, by
  default `.kitchen/ontology.md`. It has a `## Terms` table (Term, Meaning,
  Avoid, In code), a `## Relations` list in the form
  `- [[Customer]] has many [[Order]]`, and a `## Not ours` list pointing to
  other projects' ontologies. Checks parse it, so keep that shape.
- **Decision records** live in `docs/adr/` as `0001-slug.md`, numbered by
  the highest existing number plus one. Create the folder with the first
  record. Format: `references/adr-format.md`.

## During the session

- **Challenge against the ontology.** When the person uses a word that
  conflicts with it, say so at once: "The ontology defines 'cancellation'
  as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy words.** For a vague or overloaded term, propose a
  precise one: "You say 'account': the Customer or the User? Those are
  different things here."
- **Test relations with scenarios.** Invent concrete edge cases that force
  the boundaries between concepts to be exact.
- **Check the code.** When the person states how something works, check
  whether the code agrees, and surface any contradiction.
- **Write terms down when they settle,** not at the end. One row per term:
  what it is, in one or two sentences; the words to avoid for it; its name
  in code. Pick one word when several exist and list the others under
  Avoid. Avoid holds plain words only: the checks flag each one everywhere.
  A word that is wrong only in some places ("job, for a task") goes in
  Meaning as a sentence. No notes in brackets in Avoid. Only terms specific to this project: general programming concepts
  do not belong. No implementation details: the ontology is not a spec.
- **A term another project owns** goes under Not ours with a pointer to
  that project's ontology, never a second definition.

## Offer an ADR only when all three hold

1. **Hard to reverse:** changing your mind later costs something real.
2. **Surprising without context:** a future reader would wonder why.
3. **A real trade-off:** there were genuine alternatives and one was chosen
   for specific reasons.

If any is missing, skip it. Plans list the ADRs they created under `adrs`,
and the explanation's decisions slide points to them.
