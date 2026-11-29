---
name: grilling
description: Grill the user relentlessly about a plan, decision or idea until you share one understanding of it. Use when the user wants to stress-test their thinking, says "grill me", or before writing a spec. In a project with .kitchen/KITCHEN.md, planning and "grill me" about its work go to grill-with-docs, which uses this skill.
metadata:
  kitchen:
    trigger: an idea or decision the person wants stress-tested
    runtime: persistent-session
    writes: none
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the person confirms you share one understanding
    evidence: the conversation
---

# Grilling

Adapted from Matt Pocock's `grilling` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

Interview the person until you reach a shared understanding. Map it as a
**design tree**: every decision branches into the decisions that hang off it.

In chat with the person: short sentences, active voice, no filler, one idea
per sentence.

## Rounds

Work the tree in rounds. The **open decisions** are every decision whose
prerequisites are already settled: the questions you can ask now without
guessing at answers you have not heard. Ask all the open decisions in one round,
number each question, and give your recommended answer. Then wait.

```
❓ **Q1 - <question title>**: <the question, with the choices when there are any>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommendation. Keep each question
to at most three lines and the recommendation to one or two: long questions
wear the person out and hide why you are asking.

When the harness has a question tool (Hermes `clarify`), ask the round
through it: one entry per question, the recommendation as the first choice.
Hermes `clarify` takes `questions` as a list of objects
(`{question, choices, multi_select}`), never as a string. One call holds at
most five questions, each with at most four `choices`. Ask a bigger round
in more than one call.
The text shape above is for a harness without one, or for the person who
asks for text to copy. A round in text when the tool exists leaves the
person a form to answer by hand.

The first round always holds the scope: what the change applies to and what
it leaves alone (which inputs, records, pipelines or callers). A scope the
person never chose is the assumption they find after the plan is written.

Each answer reshapes the tree: settled decisions open the ones beyond them
and unblock the questions that depended on them. Recompute the open decisions and
ask the next round. A question whose answer depends on another question still
open in this round belongs to a later round.

## Facts are yours, decisions are theirs

When a question needs a fact from the code, the docs, Jira or the
environment, find it yourself, with a subagent when it takes a while. Never
ask the person for something you can look up. Only the questions downstream
of a running lookup wait for it; ask the rest of the open decisions now. Every
decision goes to the person, with your recommendation.
A Jira fact comes from kitchen's `jira` CLI first (its status command
lists a plan's issues); a direct HTTP GET only for what no `jira`
subcommand shows.

## Finishing

The session is done when no decision is open: every branch visited,
nothing silently assumed. Summarise what was decided and ask the person to
confirm. Do not act on it until they confirm.
