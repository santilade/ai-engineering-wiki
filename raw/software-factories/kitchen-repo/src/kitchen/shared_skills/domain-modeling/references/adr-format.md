# ADR format

Adapted from Matt Pocock's `domain-modeling/ADR-FORMAT.md`
(github.com/mattpocock/skills, MIT).

`docs/adr/0001-slug.md`, numbered by the highest existing number plus one.

```md
# {Short title of the decision}

{One to three sentences: the context, what was decided, and why.}
```

That is the whole record. Its value is that a decision was made and why, not
the sections. Add these only when they carry something:

- **Status** front matter (`proposed`, `accepted`, `deprecated`,
  `superseded by ADR-NNNN`), when decisions get revisited.
- **Considered options**, when the rejected alternatives are worth
  remembering.
- **Consequences**, when non-obvious effects downstream need saying.

What qualifies: architectural shape; how two parts of the system talk;
technology choices with lock-in; boundary and scope decisions, including the
explicit no's; deliberate deviations from the obvious path; constraints not
visible in the code; alternatives rejected for non-obvious reasons.
