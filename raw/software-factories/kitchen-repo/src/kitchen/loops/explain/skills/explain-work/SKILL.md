---
name: explain-work
description: Explain how you solved a ticket to the person who will review it, as a click-through deck - where the work sits in the plan, what and why, the change on the project's own map, the flow, the files, a few code stops with the reason for each line, the decisions, the risk and one question. Use on every ticket once the code passes its checks.
metadata:
  kitchen:
    trigger: code for a ticket passes pre-commit, tests and the code reviewer
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/explain/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: explain validate passes and the deck is rendered
    evidence: .kitchen/explain/<slug>/explain.json and out/deck.html
---

# Explain the work

The reviewer is an expert in this codebase. They trust pre-commit, tests
and the code reviewer for correctness and will not read the diff line by
line. They want to judge the design and the business logic: why this
change, why this shape rather than the obvious one, and what else it can
affect. You produce that as data; `explain deck` renders it. You never
write the deck by hand.

Experts are slowed down by guidance they do not need. So the deck has no
agenda, no overview of the whole system, no closing summary, and never
narrates what a line does. Each click adds one thing and the caption says
why it matters.

Write the explanation and its deck text by the `writing` skill. `explain
validate` prints `warn` lines on its prose. In chat with
the person: short sentences, active voice, no filler, one idea per sentence.

## When to use

After the code passes its checks, before handing the ticket back. One deck
per logical change: if the branch holds two changes, write two decks.

## Procedure

1. `explain init <TICKET> --ticket <TICKET> --title "<the change as an order>" --kind feature|bugfix|refactor|chore`.
   The title is an order ("Retry failed webhook deliveries"), not a topic.
2. Write the claim from the plan, not from the diff. Open the plan this
   work came from (the plan file, the epic, the build order) and set
   `context.plan_ref` to it. Fill `position`: which step of that plan this
   is, and the plan's steps for the strip. Then `claim.what` (one sentence),
   `claim.why` (the reason the plan gives, one or two sentences) and
   `claim.rather_than` (the tempting alternative and why not). Only then
   read your diff and check the claim against it: if the code does more or
   less than the claim, fix one of them.
3. `explain symbols` computes what changed. Give each changed module a
   one-line summary of what it is for now, in the reviewer's words; inner
   symbols of a new module are optional. Generated or mechanical files go
   in `mechanical_files`.
4. `explain impact` asks GitNexus who calls the changed symbols. Read it
   before you write the blast radius; the deck adds the caller count itself.
5. Fill the rest of `explain.json` (`references/explain-json.md`):
   - `architecture`: with a canonical map (`architecture_map` in
     `.kitchen/KITCHEN.md`) list what you `touched`, `added`, `removed` and
     `edges_added`, using the map's labels. Order the reveal in `steps`,
     three to five components per click, with a caption that names the
     plan ("adds an outbox between Orders and the broker"). Without a map,
     a small `mermaid` flowchart. No structural effect: `skip` with a reason.
   - `flow`: only if the order or the participants of an interaction
     changed. One `sequenceDiagram` of the changed path, participants named
     as on the map; group its messages into `steps` and say in each caption
     what is new about them.
   - `shapes`: only if a schema, message, config or state shape changed.
     Data pictures help reviewers more than flow pictures; mark new fields.
   - `tree`: group the changed files the way you would point at them on a
     whiteboard, a caption per group saying why the code is laid out that
     way (layers, which file is pure, which touches the outside). Notes only
     on the files worth naming; the rest fold away.
   - `stops`: the code tour. One stop per coherent unit, riskiest first,
     then in execution order. Real lines copied by range, 4 to 10 visible
     (16 at most), full identifiers, imports and logging left out. One to
     three focus steps per stop; each `why` says why these lines are the
     way they are, never what they do. Name a pattern the team already
     uses instead of walking through it, and show the one deviation.
   - `evidence`: recorded output that shows the behaviour (a run, a hook
     test, a before and after), not test internals.
   - `decisions`: at most three, only deviations from the plan or calls a
     reviewer might overturn, each with what you did `instead` of.
   - `scope`: what it covers, what it leaves out on purpose, the blast
     radius and whether the door is one-way, and what nobody exercised.
   - `question`: the one design or business judgment you need from the
     reviewer, phrased so they must predict or explain ("what breaks if
     ..."). Add `today` with how the code answers it now.
6. `explain validate`, fix every line it prints. It fails on a missing plan
   reference, an empty claim, untoured changed files, non-canonical names,
   map steps over five components, stops longer than 16 lines or showing
   no changed line, focus outside the stop, unparseable Mermaid and
   anything that looks like a secret.
7. `explain deck --open`. Click through once as the reviewer: does every
   click add one thing, and does each caption say why? Fix the data, not
   the deck.

## Pitfalls

- What and why written from the diff. They come from the plan; the diff
  only checks them.
- Captions that narrate ("this function loops over refspecs"). Say why.
- Padding. Leave a conditional slide out rather than fill it.
- Drawing the whole system, or a fresh diagram when the project has a map.
- Long stops. Split the stop or elide; the reviewer must be able to run it
  in their head.
- Inventing component names. Use the map's labels, or declare `added`.
- Decisions as a diary. Three at most, only the ones worth a conversation.
- Editing `explain` or its checks to pass validation.

## Verification

`explain validate` prints `ok`; `out/deck.html` opens offline, every click
reveals one element and changes the caption, the map slide shows the
project's own map with the change lit in steps.
