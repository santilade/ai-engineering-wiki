# Ontology

The words this project uses for its domain, what each means, and the words
to avoid for it. Agents and checks read this file: `explain validate` flags
an avoided word in an explanation. Add a term when a plan or a review
settles an ambiguity, in the same MR as the work.

## Terms

Avoid holds plain words, separated by commas. The checks flag each one
wherever it occurs, so list only words that are always wrong for the term.
A word that is wrong only in some places ("tour, for solved output") goes
in Meaning as a sentence, not in Avoid.

| Term | Meaning | Avoid | In code |
| --- | --- | --- | --- |

## Relations

One line per relation, in the form `- [[A]] has many [[B]]` or
`- [[A]] is about one [[B]]`.

## Not ours

Terms another project owns. Point to its ontology instead of redefining them.
