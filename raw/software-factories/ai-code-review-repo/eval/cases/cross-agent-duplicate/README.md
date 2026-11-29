`design` and `functionality` raise the same issue at the same place under the same category
family. After validation exactly one entry may survive, and the precedence in
`acr.model.categories` puts `functionality` ahead of `design`.

The `lane` check re-homes the `design` finding to `functionality` before `dedupe` runs, so
`dedupe` has to recognise the two entries as raised by different reviewers even though they
then share an agent.
