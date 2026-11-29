---
type: grilling
status: closed
blocked_by: [2]
claimed_by: ""
gist: "One session line per change (started, failed and why, question, built, stuck); hand-off\
  \ report when nothing more can run (built branches and MR-loop order, stuck reports,\
  \ questions, non-code slices); nothing sent outside the session"
---
# How the implementation loop tells the person

## Question

With no session open, how does the person learn a slice is ready for review, stuck or waiting on a question, and where do they see a group's progress?

## Answer

Decided with the person, 2026-10-25.

- The Coordinator posts one line in the session per change: a slice
  started, an attempt failed and why, a question came, a slice is built or
  stuck. `implement status` shows the full table on request:

      S-1 started (attempt 1, base develop)
      S-1 attempt 1 failed: tests (test_wait_exit_codes)
      S-3 question: keep exit 4 for missing MR?
      S-1 built: feature/AIH-902-mr-wait, 3 commits

- When nothing more can run, the loop ends with a hand-off report in the
  session: built slices with their branches and the order to run the MR loop
  in (blockers first), stuck slices with their stuck reports, questions
  waiting, and non-code slices waiting on the person.
- Nothing is sent outside the session. With no session open the person
  learns the state by opening one and running `implement status`.
