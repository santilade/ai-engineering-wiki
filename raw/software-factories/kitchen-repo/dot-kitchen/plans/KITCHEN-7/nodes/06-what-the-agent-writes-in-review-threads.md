---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "Post only declines and premise corrections in the bot's thread (address-review's\
  \ rule), no agent marker, resolve only bot threads after the fix is pushed; people's\
  \ comments are left alone and listed in the hand-off report"
---
# What the agent writes in review threads

## Question

What does the agent post in the bot's review threads under the person's token, when, and does it resolve them?

## Answer

Decided with the person, 2026-10-25.

- Each round the agent posts in the bot's thread only its declines and
  premise corrections: no opening line, one short paragraph per declined
  finding with the real reason (scope, trade-off, accepted risk, wrong
  premise), no em dashes. A round where every finding was accepted posts
  nothing; the commit is the reply. The bot reads the thread on its next
  round, so a decline is not raised again.
- Posts carry no marker; they go out under the person's token as theirs,
  since the person approved the loop.
- The agent resolves only the bot's threads, once the round's fix is
  pushed and its declines are answered. It never resolves a thread a person
  started or replied in.
- Comments from people during the loop are not answered or acted on; the
  agent keeps looping on the bot and lists them in the hand-off report.
