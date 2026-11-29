---
name: writing
description: How kitchen writes text that stays - Jira titles and descriptions, tech-debt issues, plan.json text, pathfinder map and node text, ADRs, commit subjects, MR titles, descriptions and replies, survey findings, retro proposals, patterns entries, hand-off reports, explanations and comments. ASD-STE100 Simplified Technical English rules with the project's ontology terms - short sentences, active voice, imperative titles, one word for one thing. Also the basics for chat with the person, and how to explain a command before the guard asks the person. Use before writing any of that text.
metadata:
  kitchen:
    trigger: any text kitchen keeps, or a message to the person
    runtime: persistent-session
    writes: none
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the text follows these rules
    evidence: the text itself; the commands that check it show no writing warnings
---

# Writing

Kitchen writes for readers who scan, who may not read English as a first
language, and who often are machines. Write by ASD-STE100 Simplified
Technical English: these rules follow its ideas, in kitchen's own words.
For domain things, use the project's ontology terms (see [Words](#words)):
STE allows technical names, and the ontology names them. They apply in full
to every text kitchen keeps:

- Jira ticket titles and descriptions, and Jira comments, also in a drift
  proposals file;
- tech-debt issues: survey findings (title, summary and proposal) and
  retro proposals (summary and proposal), which become the issue's title
  and description;
- plan text: `plan.json` titles, problem, solution, acceptance criteria,
  decisions, slice `build` text;
- pathfinder map and node text;
- ADRs;
- patterns record entries (`.kitchen/patterns.md`) and ontology meanings;
- commit subjects, MR titles, MR descriptions and MR comments and replies;
- hand-off reports;
- explanations and decks;
- KITCHEN.md and AGENTS.md text.

Chat with the person follows only the basics in [Chat](#chat).

## Where the rules do not apply

Some text in a kept text is not prose. Leave it as it is:

- code, commands, file paths, identifiers and config keys, in backticks or
  code blocks;
- exact error strings and quoted logs;
- quoted text: a person's review comment, a Jira comment you answer, the
  words of a source you cite, in quotes or a block quote;
- data lines, such as a survey finding's `evidence` (`file:line` and counts);
- in an ADR, the alternatives as their authors put them.

The checks skip code spans, code blocks, double quotes, block quotes, HTML
comments and URLs.

## Sentences

- Procedural text (an instruction, a step) has at most 20 words in a
  sentence. Descriptive text has at most 25.
- Give one instruction in one sentence. Two actions make two sentences or
  two list items.
- A paragraph has at most 6 sentences. Use a list when items are parallel.
- State the subject. Write "The guard blocks the call", not "Blocks the
  call" or "The call is blocked".

## Verbs

- Use the active voice. Say who or what does the action.
- Use the imperative for instructions: "Run `plan validate`".
- Use simple tenses: present, simple past, simple future. Avoid "has been
  doing", "would have done".
- Avoid "-ing" words as nouns or adjectives where you can. "The fetching
  of runs" becomes "Fetch the runs"; "the existing client" becomes "the
  client" or "the current client".
- Use a verb for an action, not a noun made from a verb: "configure", not
  "do the configuration of".

## Words

- One word has one meaning, and one thing has one word. Do not change
  words for variety.
- The project's ontology (`.kitchen/ontology.md`) gives the approved
  technical nouns. Use them for domain things, and never the words its
  "Avoid" column lists. Plan, slice, path node, acceptance criterion,
  guard: always the same word. An ontology term counts as an approved
  technical name, even when it holds a word the table below avoids.
  Without an ontology, the STE rules apply alone.
- Use articles ("a", "an", "the") where English needs them. Do not drop
  them to save space, except in titles where they add nothing.
- Use the short common word:

| Avoid | Use |
| --- | --- |
| utilize, make use of | use |
| in order to | to |
| perform, carry out | do |
| ensure | make sure |
| facilitate | help, let |
| leverage | use |
| prior to | before |
| subsequent to | after |
| in the event that | if |
| a number of | some, three (the number) |
| is able to | can |
| obtain | get |
| commence | start |
| terminate | stop, end |
| approximately | about |
| additional | more |
| via | through, with |

- Drop filler: "basically", "simply", "just", "actually", "note that",
  "it is worth mentioning".

## Titles

A title is an imperative verb phrase of at most about 8 words. It has no
trailing period. It names the change, not the state after it.

- Jira summaries, slice and Story titles, plan titles, MR titles and commit
  subjects follow this rule. A commit subject keeps the task's Jira key in
  front when the task has a ticket (see `gitflow`).
- Start with a verb: Add, Fix, Record, Remove, Show, Split, Move, Rename.
- Put the object next: what the change acts on, in the ontology's words.

## Jira descriptions

- Short sections with headings. Each section answers one question.
- Steps go in a numbered list, one action per item.
- One condition per acceptance criterion. "The deliverer retries a 503 and
  logs each retry" is two criteria.
- Put facts, names and numbers in, and leave opinions out.

## Plan text

- The problem says what goes wrong today and who sees it. The solution says
  what the change does. Both in descriptive sentences of at most 25 words.
- An acceptance criterion states one observable behaviour, in the active
  voice: "The Deliverer drops the event after the third failed retry".

## The checks

Kitchen checks kept text where it passes through a command, and prints a
`warn` line per problem: a long title, a title that does not start with an
imperative verb or ends with a period, a sentence over 25 words, likely
passive voice, a word from the table above, filler, and an ontology Avoid
word with the term to use. The warnings never block. Fix what they show
before the person approves or before the text goes out.

- `plan validate` and the dry runs of the `jira` commands `create` and
  `sync`: the plan text. `plan validate` refuses an ontology Avoid word.
- The `jira` command `apply`: summaries, descriptions and comment bodies.
- `quality survey render` and `quality survey approve`: finding titles,
  summaries and proposals. `quality retro apply`: the summaries and
  proposals of accepted lessons.
- `quality patterns`: the Task, Way, Not and Why of the project's entries.
- The `mr` command `create`: the title, changes, problem, solution and
  review notes. The `mr` command `reply`: the reply.
- `explain validate`: the explanation's prose. It refuses an ontology Avoid
  word.
- The commit-msg hook: the commit subject.

## Before and after

| Before | After |
| --- | --- |
| acr run records which component code it is | Record the component version in run.json |
| Each archived run knows which component version ran it | Store the component version with each archived run |
| The analysis renders one window report from the archive | Render one window report from the archive |
| Deliveries that get a 5xx are dropped, so a short outage loses events. | The Deliverer drops a delivery that gets a 5xx. A short outage loses events. |
| In order to ensure the guard is utilized, setup should be performed first. | Run `kitchen setup` first. Setup installs the guard. |
| Fixing the flaky retry tests by making use of a fake clock | Fix the unstable retry tests with a fake clock |
| A 4xx response is not retried and the error is logged. | AC1: The Deliverer does not retry a 4xx response. AC2: The Deliverer logs the error. |

## Chat

When you talk to the person, use the basics only:

- Short sentences.
- Active voice.
- No filler.
- One idea per sentence.

The vocabulary rules do not apply to chat.

## Before a command that asks the person

Some commands make the guard ask the person in an approval prompt: Jira
writes (a `jira` command with `--apply`, Atlassian writes), opening an MR,
a small push, an extra review round, `plan publish`, `plan approve`, `plan slice done`,
`kitchen grant` and `git branch -D`. Run them yourself; do not ask the person to
run them. First post one short paragraph in chat, in these rules:

- what the command does;
- why you run it now;
- what it changes: the branch, the Jira issues, the plan or the slice;
- how to undo it, or that it cannot be undone.

Then run the command. Do not paste only a long command and ask for
approval. For example: "I move AIH-1156 to In Progress and assign it to
you. You start work on it now. Its Story AIH-1152 also moves if it
is still To Do. You can move them back in Jira."

The person decides `plan approve` and `plan slice done`. Run them only
after the person says yes in chat.

When the prompt times out or the person declines it, do not try again
another way. Tell the person in one line what waits, for example "`plan
publish` waits for your approval". Run it again only when they say
yes in chat.
